"""Deterministic splits for Level 4B-1. All derive from SHA-256.

Changed from 4B-0 after GPT's audit:
  half_rank now hashes the BARE cell field with the source row as tie-break, which is
  the rule in ../level-4/DATA.md. 4B-0 prefixed the hash with "cell:", which moved
  about half the nuclei between A and B while the README still cited DATA.md as the
  source. Matching DATA.md also makes B1 here comparable with the 0.195 split-half
  figure reported there.
"""
import hashlib

# The 17 single-gene challenge targets at 36 hpf (../level-4/challenge.csv).
CHALLENGE_TARGET_IDS = (
    "ENSDARG00000036292", "ENSDARG00000021032", "ENSDARG00000008305",
    "ENSDARG00000007406", "ENSDARG00000101576", "ENSDARG00000015314",
    "ENSDARG00000008174", "ENSDARG00000070903", "ENSDARG00000059279",
    "ENSDARG00000042826", "ENSDARG00000054454", "ENSDARG00000021201",
    "ENSDARG00000002952", "ENSDARG00000007329", "ENSDARG00000017121",
    "ENSDARG00000031891", "ENSDARG00000045544",
)


def _sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def gene_split(gene_ids):
    """Panel -> (visible, hidden): balanced, disjoint, challenge targets removed."""
    pool = sorted(set(gene_ids) - set(CHALLENGE_TARGET_IDS))
    pool.sort(key=lambda g: _sha("gene:" + g))
    cut = len(pool) // 2
    return pool[:cut], pool[cut:]


def embryo_split(embryo_ids, frac=0.75):
    """Embryos -> (train, test) by hash threshold, so adding one embryo leaves the
    others where they were. The realised fraction is near `frac`, not exactly it."""
    train, test = [], []
    for e in sorted(set(embryo_ids)):
        u = int(_sha("embryo:" + e)[:16], 16) / float(1 << 64)
        (train if u < frac else test).append(e)
    return train, test


def half_rank(cell_names):
    """Nuclei of one embryo, IN SOURCE ORDER -> {cell: 0 for half A, 1 for half B}.

    DATA.md's rule exactly: sort by SHA-256 of the exact cell field, source row as
    tie-break, then alternate starting with A.
    """
    order = sorted(range(len(cell_names)), key=lambda i: (_sha(cell_names[i]), i))
    return {cell_names[i]: r % 2 for r, i in enumerate(order)}
