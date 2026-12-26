"""Deterministic splits for Level 4B-0. All derive from SHA-256, so they are fixed
before any data is seen and reproduce exactly on any machine.

Three splits, described in README.md:
  gene_split    panel -> visible V (model input) and hidden H (model target)
  embryo_split  the 392 development embryos -> train and test
  half_rank     nuclei within one embryo -> half A and half B
"""
import hashlib

# The 17 single-gene challenge targets at 36 hpf (../level-4/challenge.csv).
# Excluded from both V and H so this diagnostic cannot inform target selection.
CHALLENGE_TARGET_IDS = (
    "ENSDARG00000036292",  # cdx4
    "ENSDARG00000021032",  # foxd3
    "ENSDARG00000008305",  # hand2
    "ENSDARG00000007406",  # phox2a
    "ENSDARG00000101576",  # tbxta
    "ENSDARG00000015314",  # zc4h2
    "ENSDARG00000008174",  # hoxb1a
    "ENSDARG00000070903",  # met
    "ENSDARG00000059279",  # tfap2a
    "ENSDARG00000042826",  # egr2b
    "ENSDARG00000054454",  # epha4a
    "ENSDARG00000021201",  # noto
    "ENSDARG00000002952",  # smo
    "ENSDARG00000007329",  # tbx16
    "ENSDARG00000017121",  # mafba
    "ENSDARG00000031891",  # tbx1
    "ENSDARG00000045544",  # hgfa
)


def _h(prefix, s):
    return hashlib.sha256((prefix + s).encode("utf-8")).hexdigest()


def _unit(prefix, s):
    """Hash to a float in [0, 1)."""
    return int(_h(prefix, s)[:16], 16) / float(1 << 64)


def gene_split(gene_ids):
    """Panel -> (visible, hidden), balanced, disjoint, challenge targets dropped.

    Sort by hash and halve, so the result does not depend on input order and the
    two sides are equal to within one gene.
    """
    pool = sorted(set(gene_ids) - set(CHALLENGE_TARGET_IDS))
    pool.sort(key=lambda g: _h("gene:", g))
    cut = len(pool) // 2
    return pool[:cut], pool[cut:]


def embryo_split(embryo_ids, frac=0.75):
    """Embryos -> (train, test) by hash threshold.

    A threshold rather than sort-and-take-first-N, so adding or removing one embryo
    leaves every other embryo on the side it was already on. The realised fraction is
    therefore close to `frac` rather than exactly it.
    """
    train, test = [], []
    for e in sorted(set(embryo_ids)):
        (train if _unit("embryo:", e) < frac else test).append(e)
    return train, test


def half_rank(cell_names):
    """Nuclei of one embryo -> {cell: 0 for half A, 1 for half B}.

    Hash-sort then alternate, which is the rule already used in ../level-4/DATA.md.
    Alternating after the hash sort keeps the halves equal in size and uncorrelated
    with the original row order.
    """
    ordered = sorted(set(cell_names), key=lambda c: _h("cell:", c))
    return {c: i % 2 for i, c in enumerate(ordered)}
