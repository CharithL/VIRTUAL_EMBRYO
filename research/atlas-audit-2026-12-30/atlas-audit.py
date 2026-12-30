"""Compare two Spateo v2 whole embryos with the two Flysta3D-v2 matrices.
Run python atlas-audit.py EARLY_SPATEO LATER_SPATEO FLYSTA_07.62 FLYSTA_08.84
Requires Python 3, h5py and numpy. Inputs are the four named files in this report.
"""
import sys, json, hashlib, h5py, numpy as np

def compare(old, new):
    with h5py.File(old, "r") as a, h5py.File(new, "r") as b:
        u = a["obs/_index"][:]
        v = b["obs/_index"][:]
        assert len(set(u)) == len(u) and len(set(v)) == len(v)
        idx = {s:i for i,s in enumerate(v)}
        keep = np.array([s in idx for s in u])
        j = np.array([idx[s] for s in u[keep]])
        cns = a["obs/__categories/anno_tissue"][:][a["obs/anno_tissue"][:]] == b"CNS"
        code = b["obs/Annotation_2_tissue/codes"][:]
        assert (code >= 0).all()
        cns2 = b["obs/Annotation_2_tissue/categories"][:][code] == b"CNS"
        oldtype = a["obs/__categories/anno_cell_type"][:][a["obs/anno_cell_type"][:]][keep]
        newtype = b["obs/Annotation_2_tissue/categories"][:][code[j]]
        reassigned = (oldtype == b"head sensory complex") & (newtype == b"PNS")
        coords = (a["obsm/align_spatial"][:][keep] == b["obsm/align_spatial"][:][j]).all(axis=1)
        counts = a["obs/nCounts"][:][keep] == b["obs/nCounts"][:][j]
        area = a["obs/area"][:][keep] == b["obs/area"][:][j]
        with open(new, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        return dict(age_label=b["obs/IA/categories"][0].decode(), spateo_bins=len(u),
            flysta_bins=len(v), exact_ids=int(keep.sum()), exact_section_xyz=int(coords.sum()),
            matching_ids_counts_area_xyz=int((coords & counts & area).sum()),
            spateo_cns_bins=int(cns.sum()), shared_spateo_cns_ids=int(cns[keep].sum()),
            shared_spateo_cns_ids_and_xyz=int((cns[keep] & coords).sum()),
            shared_ids_labelled_cns_in_both=int((cns[keep] & cns2[j]).sum()),
            head_sensory_to_PNS=int(reassigned.sum()), flysta_file_sha256=sha)

if __name__=="__main__":
    if len(sys.argv)!=5:
        raise SystemExit(__doc__)
    a,b,c,d=sys.argv[1:]
    print(json.dumps([compare(a,c),compare(b,d)],indent=2))
