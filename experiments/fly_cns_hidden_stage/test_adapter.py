"""Adapter QA on invented archives only. Run after verifying the code commit on GitHub. Needs h5py."""
import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import h5py
import numpy as np

import adapter
import run

GENES = ["Dfd", "Scr", "Doc1", "pnr"] + [f"g{i:02d}" for i in range(26)]


def truth(rng):
    """An invented body in the output convention: x to the tail, y to the back, z = x cross y. Micrometres."""
    def blob(n, centre, sd):
        return centre + rng.normal(size=(n, 3)) * sd
    u = rng.normal(size=(700, 3))
    skin = u / np.linalg.norm(u, axis=1)[:, None] * [230, 85, 60]
    cns = np.column_stack((rng.uniform(-190, 150, 1100), -55 + rng.normal(0, 8, 1100), rng.normal(0, 14, 1100)))
    parts = {"CNS": cns, "salivary gland": blob(60, [-110, -40, 0], [9, 6, 12]), "midgut": blob(220, [45, 0, 0], [40, 18, 20]),
             "amnioserosa": blob(70, [0, 74, 0], [35, 4, 14]), "PNS": blob(90, [0, 0, 0], [110, 40, 25]), "epidermis": skin}
    xyz = np.vstack(list(parts.values()))
    tissue = np.repeat(list(parts), [len(v) for v in parts.values()])
    xyz[:, 2] = 7. * np.rint(xyz[:, 2] / 7.)        # 7 um sections
    counts = rng.poisson(1.2, (len(xyz), len(GENES))) + rng.poisson(.4, (len(xyz), 1))
    counts[:, :4] = 0
    counts[:, :2] = rng.poisson(np.where(tissue == "salivary gland", 4., .01)[:, None], (len(xyz), 2))
    counts[:, 2:4] = rng.poisson(np.where(tissue == "amnioserosa", 4., .01)[:, None], (len(xyz), 2))
    return xyz, tissue, counts


def text(group, key, values):
    group.create_dataset(key, data=[str(v).encode() for v in values], dtype=h5py.string_dtype())


def category(group, key, values):
    names, codes = np.unique(np.asarray(values, dtype="U"), return_inverse=True)
    g = group.create_group(key)
    text(g, "categories", names)
    g.create_dataset("codes", data=codes.astype("i1"))


def write_member(path, name, rng, edit=None, shuffle=None, genes=GENES):
    """Same layout as the real files, including fields that must never be read."""
    xyz, tissue, counts = truth(rng)
    theta, s = rng.uniform(0, 2 * np.pi), rng.choice([-1., 1.])
    c, d = np.cos(theta), np.sin(theta)
    # diag(1, s, s) followed by an in-plane turn is always a proper rotation of the body.
    native = (xyz * [1, s, s]) @ np.array([[c, d, 0], [-d, c, 0], [0, 0, 1.]])
    native = native / .5 + [rng.uniform(400, 900), rng.uniform(400, 900), 0]
    k = np.rint(native[:, 2] / 14.).astype(int)
    native[:, 2] = 14. * (k - k.min())
    prefix = name.replace("h_", "_")
    section = np.array([f"{prefix}_S{v - k.min() + 5:02d}" for v in k])
    ids = np.array([f"{i + 1}-{v}" for i, v in enumerate(section)])
    data = dict(ids=ids, section=section, tissue=tissue, native=native, counts=counts.astype(float), genes=list(genes),
                scale=.5, unit="um", total=None, copy=None)
    if edit:
        edit(data)
    order = np.arange(len(ids)) if shuffle is None else shuffle.permutation(len(ids))
    for key in ("ids", "section", "tissue", "native", "counts"):
        data[key] = np.asarray(data[key])[order]
    copy = data["native"] if data["copy"] is None else data["copy"]
    counts = data["counts"]
    with h5py.File(path, "w") as h:
        obs = h.create_group("obs")
        text(obs, "_index", data["ids"])
        category(obs, "slices", data["section"])
        category(obs, "Annotation_2_tissue", data["tissue"])
        category(obs, "Annotation_1_cell_type", data["tissue"])
        for a, axis in enumerate("xyz"):
            obs["align_" + axis] = copy[:, a]
        obs["pass_basic_filter"] = np.ones(len(ids), bool)
        obs["nCounts"] = counts.sum(1) if data["total"] is None else data["total"]
        obs["nGenes"] = (counts > 0).sum(1)
        h["obsm/align_spatial"] = data["native"]
        h["uns/spatial/binsize"], h["uns/spatial/scale"] = 1, data["scale"]
        h["uns/spatial/scale_unit"] = data["unit"]
        text(h.create_group("var"), "_index", data["genes"])
        col, row = np.nonzero(counts.T)
        g = h.create_group("layers/counts_X")
        g.attrs["encoding-type"], g.attrs["shape"] = "csc_matrix", counts.shape
        g["data"], g["indices"] = counts[row, col].astype("f4"), row.astype("i4")
        g["indptr"] = np.r_[0, np.bincount(col, minlength=counts.shape[1]).cumsum()].astype("i4")
        h["obsm/3d_align_spatial"] = np.full((len(ids), 3), np.nan)              # cross-stage, forbidden
        h["uns/latter_models_align/raw_Y"] = np.full((5, 3), np.nan)             # later embryo, forbidden
    return xyz, tissue, truth_order(ids, order)


def truth_order(ids, order):
    return {str(i): n for n, i in enumerate(ids)}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Archive:
    """Builds one invented zip. Early members are readable, target members are garbage unless asked for."""

    def __init__(self, root, targets=False, edit=None, shuffle=None, genes=None):
        self.zip, self.truth, members = root / "a.zip", {}, {}
        with zipfile.ZipFile(self.zip, "w") as z:
            for role in ("train", "target"):
                for n, (name, age) in enumerate(adapter.panel(role)):
                    p, m = root / "m.h5ad", f"01.Embryo_v2/{age:05.2f}h_{name}_new_final.h5ad"
                    if role == "target" and not targets:
                        p.write_bytes(b"this outcome file must stay closed " + name.encode())
                    else:
                        rng = np.random.default_rng(1000 * (role == "target") + n)
                        self.truth[name] = write_member(p, name, rng, edit.get(name) if edit else None,
                                                        np.random.default_rng(shuffle) if shuffle else None,
                                                        genes(n) if genes else GENES)
                    members[m] = sha(p)
                    z.write(p, m)
        self.expected = dict(sha256=sha(self.zip), members=members)


class AdapterChecks(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)

    def go(self, archive, role="train", tag="x", **kw):
        out = self.root / f"out_{tag}"
        r = adapter.export(archive.zip, role, out, self.root / f"log_{tag}.json", archive.expected, min_genes=10, **kw)
        return out, r

    def test_pose_units_labels_and_joins(self):
        a = Archive(self.root)
        out, report = self.go(a)
        self.assertEqual(report["status"], "complete")
        self.assertEqual({p.name for p in out.iterdir()}, {n + ".npz" for n, _ in adapter.panel("train")})
        for name, _ in adapter.panel("train"):
            xyz, tissue, place = a.truth[name]
            z = np.load(out / (name + ".npz"), allow_pickle=False)
            rows = np.array([place[i] for i in z["bin_id"]])
            self.assertEqual(set(rows), set(np.flatnonzero(tissue == "CNS")))        # CNS only, no PNS
            self.assertTrue(np.all(z["bin_id"][:-1] < z["bin_id"][1:]))
            t, got = xyz[rows], z["xyz"]
            # Rigid copy in micrometres, tolerance 1e-6 um.
            i, j = np.random.default_rng(1).integers(0, len(t), (2, 4000))
            np.testing.assert_allclose(np.linalg.norm(got[i] - got[j], axis=1), np.linalg.norm(t[i] - t[j], axis=1), atol=1e-6)
            # Head, back and handedness recovered for every random native pose.
            r = [np.corrcoef(got[:, k], t[:, k])[0, 1] for k in range(3)]
            self.assertGreater(r[0], .99)
            self.assertGreater(r[1], .3)
            self.assertGreater(r[2], .999)
            q = report["specimens"][name]
            self.assertAlmostEqual(np.linalg.det(q["pose"]["rotation"]), 1.)
            self.assertGreater(q["rna_pose"]["dv_z"], 3)
            self.assertLess(q["rna_pose"]["ap_z"], -3)
            self.assertEqual(z["counts"].dtype.kind, "u")

    def test_counts_belong_to_their_bins(self):
        genes = lambda n: GENES if n % 2 else [g if g != "g07" else "only_here" for g in GENES]
        kept = {}

        def keep(d):
            kept.update(zip(d["ids"].tolist(), d["counts"].copy()))
        a = Archive(self.root, edit={"E10-12h_d": keep}, genes=genes)
        out, _ = self.go(a)
        z = np.load(out / "E10-12h_d.npz", allow_pickle=False)
        self.assertNotIn("g07", z["genes"].tolist())             # shared panel only
        self.assertEqual(z["genes"].tolist(), sorted(set(GENES) - {"g07"}))
        index = [GENES.index(g) for g in z["genes"]]
        want = np.array([kept[i][index] for i in z["bin_id"]])
        np.testing.assert_array_equal(z["counts"], want)

    def test_row_order_does_not_matter(self):
        (self.root / "p").mkdir()
        (self.root / "q").mkdir()
        one, _ = self.go(Archive(self.root / "p"), tag="p")
        two, _ = self.go(Archive(self.root / "q", shuffle=5), tag="q")
        for name, _ in adapter.panel("train"):
            a, b = (np.load(d / (name + ".npz"), allow_pickle=False) for d in (one, two))
            np.testing.assert_array_equal(a["bin_id"], b["bin_id"])
            np.testing.assert_array_equal(a["counts"], b["counts"])
            np.testing.assert_allclose(a["xyz"], b["xyz"], atol=1e-6)

    def test_forbidden_fields_are_unreachable(self):
        a = Archive(self.root)
        _, report = self.go(a)
        for q in report["specimens"].values():
            self.assertLessEqual(set(q["fields_opened"]), set(adapter.GEOMETRY + adapter.MOLECULAR))
        write_member(self.root / "m.h5ad", "E8-10h_b", np.random.default_rng(0))
        with h5py.File(self.root / "m.h5ad", "r") as h:
            for path in ("obsm/3d_align_spatial", "uns/latter_models_align/raw_Y", "uns", "obsm", "X"):
                with self.assertRaises(PermissionError):
                    adapter.Gate(h, adapter.GEOMETRY + adapter.MOLECULAR)(path)
            for path in adapter.MOLECULAR:
                with self.assertRaises(PermissionError):
                    adapter.Gate(h, adapter.GEOMETRY)(path)

    def test_outcomes_need_a_lock_and_stay_geometry_only(self):
        a = Archive(self.root, targets=True)
        lock = self.root / "lock.json"
        with self.assertRaises(PermissionError):
            self.go(a, "target", "none")
        lock.write_text(json.dumps(dict(code_sha="a" * 40, split_sha256=adapter.digest(adapter.SPLIT), prediction_sha256={"M0": "x"})))
        with self.assertRaises(PermissionError):
            self.go(a, "target", "same", lock=lock, lock_commit="a" * 40)
        out, report = self.go(a, "target", "ok", lock=lock, lock_commit="b" * 40)
        self.assertEqual({p.stem for p in out.iterdir()}, {n for n, _ in run.panel("target")})
        for q in report["specimens"].values():
            self.assertFalse(set(q["fields_opened"]) & set(adapter.MOLECULAR))
        self.assertEqual(set(np.load(next(out.iterdir())).files), {"id", "bin_id", "xyz"})
        run.read_panel(out, run.panel("target"), False)

    def test_outcome_doubts_are_logged_not_blocking(self):
        def odd(d):
            d["ids"] = np.array([f"bin{i}" for i in range(len(d["ids"]))])
            d["copy"] = d["native"] + [0, 4, 0]
        lock = self.root / "lock.json"
        lock.write_text(json.dumps(dict(code_sha="a" * 40, split_sha256=adapter.digest(adapter.SPLIT), prediction_sha256={"M0": "x"})))
        out, report = self.go(Archive(self.root, targets=True, edit={"E14-16h_c": odd}), "target", "odd", lock=lock, lock_commit="b" * 40)
        self.assertEqual(len(report["specimens"]["E14-16h_c"]["doubts"]), 2)
        self.assertEqual(report["specimens"]["E14-16h_d"]["doubts"], [])
        run.read_panel(out, run.panel("target"), False)

    def test_output_fits_the_runner(self):
        out, _ = self.go(Archive(self.root))
        stores, _ = run.read_panel(out, run.panel("early", "anchor"), True)
        self.assertEqual(len(stores), 8)

    def test_bad_inputs_are_refused(self):
        def put(key, value):
            return lambda d: d.__setitem__(key, value)

        def repeat(d):
            d["ids"][1] = d["ids"][0]

        def wrong_section(d):
            d["ids"][3] = "4-" + next(v for v in np.unique(d["section"]) if v != d["section"][3])

        def nameless(d):
            d["ids"] = np.array([f"bin{i}" for i in range(len(d["ids"]))])

        def other_animal(d):
            d["section"] = np.array([s.replace("E10-12_d", "E10-12_e") for s in d["section"]])
            d["ids"] = np.array([f"{i + 1}-{s}" for i, s in enumerate(d["section"])])

        def fraction(d):
            d["counts"][0, 9] = 1.5

        def negative(d):
            d["counts"][0, 9] = -1

        def off_grid(d):
            d["native"][d["section"] == d["section"][0], 2] += 5

        def few(d):
            d["tissue"][np.flatnonzero(d["tissue"] == "CNS")[:200]] = "PNS"

        def not_finite(d):
            d["native"][0, 0] = np.nan

        def shifted_rows(d):
            d["total"] = np.roll(d["counts"].sum(1), 1)

        def shifted_copy(d):
            d["copy"] = d["native"] + [0, 4, 0]

        for n, edit in enumerate([put("scale", .7), put("unit", "px"), repeat, wrong_section, nameless, other_animal, fraction, negative,
                                  off_grid, few, not_finite, shifted_rows, shifted_copy]):
            with self.subTest(edit=n):
                folder = self.root / f"bad{n}"
                folder.mkdir()
                with self.assertRaises(ValueError):
                    self.go(Archive(folder, edit={"E10-12h_d": edit}), tag=f"bad{n}")
                self.assertFalse((self.root / f"out_bad{n}").exists())

    def test_wrong_archive_is_refused(self):
        a = Archive(self.root)
        a.expected["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.go(a)

    def test_contradicted_or_ambiguous_pose_halts(self):
        def swapped(d):          # labels say one thing, genes the opposite
            c = d["counts"][:, [2, 3, 0, 1]].copy()
            d["counts"][:, :4] = c

        def weak(d):             # back label sits at mid height and no marker gene is present
            m = d["tissue"] == "amnioserosa"
            body = d["native"].mean(0)
            d["native"][m, :2] = body[:2] + (d["native"][m, :2] - body[:2]) * .02
            d["counts"][:, :4] = 0
        for n, edit in enumerate((swapped, weak)):
            with self.subTest(edit=n):
                folder = self.root / f"pose{n}"
                folder.mkdir()
                with self.assertRaisesRegex(RuntimeError, "E10-12h_d"):
                    self.go(Archive(folder, edit={"E10-12h_d": edit}), tag=f"pose{n}")
                log = json.loads((self.root / f"log_pose{n}.json").read_text())
                self.assertEqual(log["status"], "halted")
                self.assertFalse((self.root / f"out_pose{n}").exists())


if __name__ == "__main__":
    unittest.main()
