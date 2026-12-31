"""Read-only exporter from the original Flysta3D-v2 archive to the input contract in PROTOCOL.md, section 2.

  python adapter.py train  --archive ZIP --out DIR --log LOG.json
  python adapter.py target --archive ZIP --out DIR --log LOG.json --lock LOCK.json --lock-commit SHA

train   opens only the eight registered early members. Writes id, bin_id, xyz, counts and genes.
target  opens only the nine registered outcome members, and only with a published prediction lock.
        Writes id, bin_id and xyz. It never opens a gene or count field.

Every read passes through Gate, which refuses any field that is not listed here. Cross-stage registrations
(obsm/3d_align_spatial, uns/latter_models_align, ...), trajectories, embeddings and neighbour graphs are
therefore unreachable. Works on Python 3.10 or later with numpy and h5py.
"""
import argparse
import csv
import hashlib
import json
import platform
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

import h5py
import numpy as np

HERE = Path(__file__).resolve().parent
SPLIT = HERE / "split.csv"
ARCHIVE = HERE / "provenance" / "archive.json"
ROLES = {"train": ("early", "anchor"), "target": ("target",)}

CNS = "CNS"              # exact category of obs/Annotation_2_tissue. PNS is a separate category and stays out.
MIN_CNS = 1000           # contract, PROTOCOL.md section 2
MIN_LANDMARK = 30        # labelled bins needed before a tissue may orient a specimen
PIXEL_UM = 0.5           # native in-plane unit, checked in every file
SECTION_PX = 14.0        # native spacing of neighbouring sections, 7 um
AP_MARGIN_UM = 20.0      # smallest head-to-gut separation that may decide which end is the head
DV_MARGIN_UM = 10.0      # smallest separation that may decide belly and back without RNA support
RNA_Z = 3.0              # marker evidence at least this strong can confirm or contradict a pose

GEOMETRY = ("obs/_index", "obs/slices", "obs/Annotation_2_tissue", "obs/Annotation_1_cell_type",
            "obs/align_x", "obs/align_y", "obs/align_z", "obs/pass_basic_filter", "obsm/align_spatial",
            "uns/spatial/binsize", "uns/spatial/scale", "uns/spatial/scale_unit")
MOLECULAR = ("var/_index", "layers/counts_X", "obs/nCounts", "obs/nGenes")

# Used only to check the pose of early specimens. Gnathal/first thoracic segments and salivary glands lie at the
# front and on the belly side at every stage here. Dorsal ectoderm, amnioserosa and heart lie on the back.
HEAD_GENES = ("Dfd", "Scr", "sage", "PH4alphaSG1", "PH4alphaSG2")
BACK_GENES = ("Doc1", "Doc2", "Doc3", "pnr", "tin")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def panel(role):
    with SPLIT.open(encoding="utf-8", newline="") as f:
        return [(r["id"], float(r["age_h"])) for r in csv.DictReader(f) if r["role"] in ROLES[role]]


def member_for(names, name, age):
    pattern = re.compile(r"(?:.*/)?(\d\d\.\d\d)h_" + re.escape(name) + r"_(?:new|all)_final\.h5ad")
    found = [(n, m) for n in names if "low-quality" not in n for m in [pattern.fullmatch(n)] if m]
    if len(found) != 1 or float(found[0][1].group(1)) != age:
        raise ValueError(f"{name}: no unique archive member with the registered age")
    return found[0][0]


class Gate:
    """The only way to read a specimen file. Keeps a list of every field that was opened."""

    def __init__(self, h5, allowed):
        self.h5, self.allowed, self.opened = h5, frozenset(allowed), []

    def __call__(self, path):
        if path not in self.allowed:
            raise PermissionError(f"Field not permitted for this role: {path}")
        self.opened.append(path)
        return self.h5[path]

    def array(self, path):
        return self(path)[()]

    def text(self, path):
        return np.array([v.decode() if isinstance(v, bytes) else str(v) for v in self.array(path)], dtype="U")

    def category(self, path):
        g = self(path)
        names = np.array([v.decode() if isinstance(v, bytes) else str(v) for v in g["categories"][()]] + [""],
                         dtype="U")
        codes = g["codes"][()].astype(int)
        if codes.min() < -1 or codes.max() >= len(names) - 1:
            raise ValueError(f"Invalid category codes in {path}")
        return names[codes]     # -1 (missing) becomes an empty label

    def boolean(self, path):
        """Quality flag, stored as a plain array or as categories."""
        if isinstance(self(path), h5py.Group):
            return np.isin(self.category(path), ("True", "true", "1", "1.0"))
        return self.array(path).astype(bool)


def read_geometry(gate, name, strict):
    """Native rows of one specimen in micrometres, after identity, unit and section checks.

    Wrong units, duplicate or contradictory IDs, bad values and broken sections stop either role. Two softer doubts
    stop an early specimen, which can still be corrected before the lock. In an outcome specimen they are logged
    instead, because obsm/align_spatial alone is the registered coordinate source.
    """
    doubts = []

    def doubt(text):
        if strict:
            raise ValueError(f"{name}: {text}")
        doubts.append(text)
    unit = gate.array("uns/spatial/scale_unit")
    unit = unit.decode() if isinstance(unit, bytes) else str(unit)
    if (int(gate.array("uns/spatial/binsize")) != 1 or unit != "um"
            or abs(float(gate.array("uns/spatial/scale")) - PIXEL_UM) > 1e-12):
        raise ValueError(f"{name}: unexpected coordinate unit")
    ids = gate.text("obs/_index")
    section, tissue = gate.category("obs/slices"), gate.category("obs/Annotation_2_tissue")
    kind = gate.category("obs/Annotation_1_cell_type")
    native = np.asarray(gate.array("obsm/align_spatial"), dtype=float)
    copy = np.column_stack([gate.array("obs/align_" + a) for a in "xyz"]).astype(float)
    passed = gate.boolean("obs/pass_basic_filter")
    n = len(ids)
    if native.shape != (n, 3) or not np.isfinite(native).all() or {len(section), len(tissue), len(kind),
                                                                  len(copy), len(passed)} != {n}:
        raise ValueError(f"{name}: malformed or misaligned rows")
    if len(np.unique(ids)) != n or np.any(ids == ""):
        raise ValueError(f"{name}: bin IDs are not unique")
    if not np.abs(native - copy).max() <= 1e-3:
        doubt("obs/align_x, align_y and align_z differ from obsm/align_spatial")
    named = np.array([i.split("-", 1)[-1] for i in ids])
    known = np.isin(named, np.unique(section))
    if np.any(named[known] != section[known]):
        raise ValueError(f"{name}: a bin ID names another section")
    if not known.all():
        doubt("some bin IDs do not name a section")
    plain = lambda s: s.replace("h_", "_")
    if {plain(s.rsplit("_S", 1)[0]) for s in np.unique(section)} != {plain(name)}:
        raise ValueError(f"{name}: sections belong to another specimen")
    levels = []
    for s in np.unique(section):
        z = np.unique(native[section == s, 2])
        if len(z) != 1:
            raise ValueError(f"{name}: a section has more than one depth")
        levels.append(float(z[0]))
    levels = np.sort(levels)
    steps = np.diff(levels) / SECTION_PX
    if len(steps) == 0 or np.abs(steps - np.rint(steps)).max() > 1e-3 or np.rint(steps).min() < 1:
        raise ValueError(f"{name}: section depths are not whole 7 um steps")
    return dict(ids=ids, section=section, tissue=tissue, kind=kind, xyz=native * PIXEL_UM, passed=passed,
                gaps=[int(v) for v in np.rint(steps) if v > 1], n_sections=len(levels), doubts=doubts)


def pose(xyz, tissue):
    """Within-specimen body frame. No other embryo, no age, no stretching, no reflection.

    Sections are sagittal, so the section normal is the left/right axis. The head-tail axis is the main axis of all
    segmented bins inside the section plane. Tissue landmarks decide only the two signs. Columns returned:
    1 anterior to posterior, 2 ventral to dorsal, 3 their cross product (left/right). The rotation is always proper,
    so native handedness is kept. Which side is the animal's left is not recorded in the archive.
    """
    centre = xyz.mean(0)
    p = xyz - centre
    axes = np.linalg.eigh(np.cov(p[:, :2], rowvar=False))[1]
    long = np.array([axes[0, 1], axes[1, 1], 0.])
    short = np.array([-long[1], long[0], 0.])
    seen = {}

    def mean(axis, *names):
        m = np.isin(tissue, names)
        key = "+".join(names)
        seen[key] = dict(bins=int(m.sum()), ap=float((p[m] @ long).mean()) if m.any() else None,
                         dv=float((p[m] @ short).mean()) if m.any() else None)
        return float((p[m] @ axis).mean()) if m.sum() >= MIN_LANDMARK else None

    gut, head, ap_rule = mean(long, "midgut"), mean(long, "salivary gland", "foregut"), "salivary gland+foregut vs midgut"
    if head is None:
        head, ap_rule = mean(long, CNS), "CNS vs midgut"
    if gut is None or head is None or abs(head - gut) < AP_MARGIN_UM:
        raise ValueError("no reliable head-tail landmark")
    back, dv_rule = mean(short, "amnioserosa"), "amnioserosa vs body centre"
    if back is None:
        belly, ref, dv_rule = mean(short, CNS), mean(short, "fat body"), "fat body vs CNS"
        if ref is None:
            ref, dv_rule = mean(short, "midgut"), "midgut vs CNS"
        if belly is None or ref is None:
            raise ValueError("no belly-back landmark")
        back = ref - belly
    e1 = long * (-1. if head > gut else 1.)
    e2 = short * (1. if back > 0 else -1.)
    rot = np.stack([e1, e2, np.cross(e1, e2)])
    if abs(np.linalg.det(rot) - 1) > 1e-9:
        raise ValueError("improper rotation")
    return p @ rot.T, dict(rotation=rot.tolist(), centre_native_um=centre.tolist(), ap_rule=ap_rule,
                           ap_margin_um=abs(head - gut), dv_rule=dv_rule, dv_margin_um=abs(back),
                           landmarks_native_axes=seen)


def read_counts(gate, n):
    """Raw counts of the very same rows. Refuses anything that is not a nonnegative integer matrix."""
    genes, g = gate.text("var/_index"), gate("layers/counts_X")
    if len(np.unique(genes)) != len(genes) or np.any(genes == ""):
        raise ValueError("gene names are not unique")
    if str(g.attrs["encoding-type"]) != "csc_matrix" or tuple(int(v) for v in g.attrs["shape"]) != (n, len(genes)):
        raise ValueError("unexpected count matrix")
    val = g["data"][()]
    row, ptr = g["indices"][()].astype(np.int64), g["indptr"][()].astype(np.int64)
    if (len(ptr) != len(genes) + 1 or ptr[0] != 0 or ptr[-1] != len(val) or len(row) != len(val)
            or np.any(np.diff(ptr) < 0) or row.min() < 0 or row.max() >= n):
        raise ValueError("corrupt count matrix")
    if not np.isfinite(val).all() or np.any(val < 0) or np.any(val != np.rint(val)):
        raise ValueError("counts are not raw nonnegative integers")
    col = np.repeat(np.arange(len(genes)), np.diff(ptr))
    if len(np.unique(row * len(genes) + col)) != len(val):
        raise ValueError("repeated count entries")
    total = np.bincount(row, weights=val, minlength=n)
    found = np.bincount(row[val > 0], minlength=n)
    n_counts, n_genes = (gate.array("obs/" + k).astype(float) for k in ("nCounts", "nGenes"))
    r = [float(np.corrcoef(a, b)[0, 1]) for a, b in ((total, n_counts), (found, n_genes))]
    if not min(r) >= .99:
        raise ValueError("count rows do not match the bin table")
    checks = dict(r_total=r[0], r_detected=r[1], equal_total=float(np.mean(total == n_counts)),
                  equal_detected=float(np.mean(found == n_genes)), max_count=int(val.max()), genes=len(genes))
    return genes, row, col, val, checks


def rna_pose(coords, genes, row, col, val):
    """Independent check of head and back in early specimens, from genes instead of tissue labels."""
    def centre(names):
        m = np.isin(col, np.flatnonzero(np.isin(genes, names)))
        w = np.bincount(row[m], weights=val[m], minlength=len(coords))
        if w.sum() < 30:
            return None, None, int(w.sum())
        mu = (coords[:, :2] * w[:, None]).sum(0) / w.sum()
        var = ((coords[:, :2] - mu) ** 2 * w[:, None]).sum(0) / w.sum()
        return mu, np.sqrt(var / w.sum()), int(w.sum())
    all_counts = np.bincount(row, weights=val, minlength=len(coords))
    base = (coords[:, :2] * all_counts[:, None]).sum(0) / all_counts.sum()
    head, head_se, n_head = centre(HEAD_GENES)
    back, back_se, n_back = centre(BACK_GENES)
    out = dict(head_umis=n_head, back_umis=n_back, head_minus_all_ap_um=None, ap_z=None,
               back_minus_head_dv_um=None, dv_z=None)
    if head is not None:       # expected below zero
        out["head_minus_all_ap_um"] = float(head[0] - base[0])
        out["ap_z"] = float((head[0] - base[0]) / head_se[0])
    if head is not None and back is not None:      # expected above zero
        out["back_minus_head_dv_um"] = float(back[1] - head[1])
        out["dv_z"] = float((back[1] - head[1]) / np.hypot(head_se[1], back_se[1]))
    return out


def pose_problem(info, rna):
    """None if head and back are settled, otherwise the reason to stop."""
    ap, dv = (rna["ap_z"], rna["dv_z"]) if rna else (None, None)
    if ap is not None and ap >= RNA_Z:
        return f"marker genes put the head at the other end (z={ap:.1f})"
    if dv is not None and dv <= -RNA_Z:
        return f"marker genes put the back on the other side (z={dv:.1f})"
    if info["dv_margin_um"] < DV_MARGIN_UM and not (dv is not None and dv >= RNA_Z):
        return f"belly-back landmark is ambiguous ({info['dv_margin_um']:.1f} um) and no gene evidence settles it"
    return None


def widths(a, lo, hi):
    return (np.percentile(a, hi, axis=0) - np.percentile(a, lo, axis=0)).round(3).tolist()


def tally(labels):
    names, n = np.unique(labels, return_counts=True)
    return {str(k): int(v) for k, v in zip(names, n)}


def named(name, step, *args):
    """Every refusal names the responsible specimen."""
    try:
        return step(*args)
    except ValueError as e:
        raise ValueError(f"{name}: {e}") from e


def check_lock(path, commit):
    lock = json.loads(Path(path).read_text(encoding="utf-8")) if path else {}
    sha = re.compile("[a-f0-9]{40}")
    if (not sha.fullmatch(lock.get("code_sha", "")) or not sha.fullmatch(commit or "")
            or commit == lock["code_sha"] or not lock.get("prediction_sha256")
            or lock.get("split_sha256") != digest(SPLIT)):
        raise PermissionError("Outcome files open only after a published prediction lock")
    return dict(lock_sha256=digest(path), lock_commit=commit, code_sha=lock["code_sha"])


def export(archive, role, out, log, expected, lock=None, lock_commit=None, min_genes=1000):
    out, log, spec = Path(out), Path(log), panel(role)
    seal = check_lock(lock, lock_commit) if role == "target" else None
    if out.exists() or log.exists():
        raise FileExistsError("Use a new output directory and log")
    if digest(archive) != expected["sha256"]:
        raise ValueError("Archive hash differs from the published record")
    allowed = GEOMETRY + (MOLECULAR if role == "train" else ())
    report = dict(role=role, archive_sha256=expected["sha256"], adapter_sha256=digest(__file__),
                  split_sha256=digest(SPLIT), lock=seal, specimens={},
                  software=dict(python=platform.python_version(), numpy=np.__version__, h5py=h5py.__version__),
                  convention="x anterior to posterior, y ventral to dorsal, z = x cross y (left/right), micrometres, "
                             "origin at the centroid of all segmented bins, proper rotation only")
    problems, common = [], None
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(archive) as zf:
        files = {}
        for name, age in spec:         # no other member is opened
            member = member_for(zf.namelist(), name, age)
            files[name] = Path(tmp) / (name + ".h5ad"), member
            with zf.open(member) as src, files[name][0].open("wb") as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
            if digest(files[name][0]) != expected["members"][member]:
                raise ValueError(f"{name}: member hash differs from the recorded archive")
        if role == "train":
            shared = []
            for path, _ in files.values():
                with h5py.File(path, "r") as h:
                    shared.append(set(Gate(h, MOLECULAR).text("var/_index").tolist()))
            common = np.array(sorted(set.intersection(*shared)), dtype="U")
            if len(common) < min_genes:
                raise ValueError("Common gene panel is too small")
            report["common_genes"] = len(common)
        staged = Path(tmp) / "staged"
        staged.mkdir()
        for name, age in spec:
            path, member = files[name]
            with h5py.File(path, "r") as h:
                gate = Gate(h, allowed)
                g = read_geometry(gate, name, role == "train")
                coords, info = named(name, pose, g["xyz"], g["tissue"])
                keep = np.flatnonzero(g["tissue"] == CNS)
                if len(keep) < MIN_CNS:
                    raise ValueError(f"{name}: fewer than {MIN_CNS} CNS bins")
                keep = keep[g["ids"][keep].argsort(kind="stable")]
                arrays = dict(id=np.array(name), bin_id=g["ids"][keep], xyz=coords[keep])
                qc = dict(member=member, member_sha256=expected["members"][member], file_age_h=age, doubts=g["doubts"],
                          bins=len(g["ids"]), cns_bins=len(keep), cns_fraction=len(keep) / len(g["ids"]),
                          tissues=tally(g["tissue"]), cns_cell_types=tally(g["kind"][keep]),
                          cns_failing_basic_filter=int((~g["passed"][keep]).sum()),
                          cns_repeated_coordinates=len(keep) - len(np.unique(g["xyz"][keep], axis=0)),
                          sections=g["n_sections"], section_steps_above_one=g["gaps"],
                          cns_per_section=tally(g["section"][keep]),
                          body_width_um_0_5_to_99_5=widths(coords, .5, 99.5), cns_width_um_5_to_95=widths(coords[keep], 5, 95),
                          pose=info, rna_pose=None, counts=None)
                if role == "train":
                    genes, row, col, val, qc["counts"] = named(name, read_counts, gate, len(g["ids"]))
                    qc["rna_pose"] = rna_pose(coords, genes, row, col, val)
                    to_row = np.full(len(g["ids"]), -1)
                    to_row[keep] = np.arange(len(keep))
                    place = {v: i for i, v in enumerate(common.tolist())}
                    to_col = np.array([place.get(v, -1) for v in genes.tolist()])
                    r, c = to_row[row], to_col[col]
                    m = (r >= 0) & (c >= 0)
                    dense = np.zeros((len(keep), len(common)), np.uint16 if val.max() < 65536 else np.uint32)
                    dense[r[m], c[m]] = val[m].astype(dense.dtype)
                    arrays.update(counts=dense, genes=common)
                qc["fields_opened"] = sorted(set(gate.opened))
            why = pose_problem(info, qc["rna_pose"])
            if why:
                problems.append(f"{name}: {why}")
            np.savez_compressed(staged / (name + ".npz"), **arrays)
            report["specimens"][name] = qc
        report["status"], report["problems"] = "halted" if problems else "complete", problems
        if not problems:
            out.mkdir(parents=True)
            for name, _ in spec:
                shutil.copyfile(staged / (name + ".npz"), out / (name + ".npz"))
            report["output_sha256"] = {name: digest(out / (name + ".npz")) for name, _ in spec}
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("x", encoding="utf-8") as f:
        json.dump(report, f, indent=1, sort_keys=True)
        f.write("\n")
    if problems:
        raise RuntimeError("Export halted, nothing written. " + "; ".join(problems))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("role", choices=sorted(ROLES))
    for key in ("archive", "out", "log"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--lock", type=Path)
    parser.add_argument("--lock-commit")
    a = parser.parse_args()
    record = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    expected = dict(sha256=record["sha256"], members={m["member"]: m["sha256"] for m in record["members"]})
    r = export(a.archive, a.role, a.out, a.log, expected, a.lock, a.lock_commit)
    # Nothing about an outcome specimen is printed. Its log stays closed until the scores exist.
    print(f"{r['role']}: {len(r['specimens'])} specimens exported, status {r['status']}, log {a.log}")


if __name__ == "__main__":
    main()
