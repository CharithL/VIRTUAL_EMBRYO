"""GPT Level 4B design reference only. No data loader, fit, or evaluation entry point.

This file is unexecuted. The custodian must slice counts to one panel before
calling panel_ranks. Never normalize a visible panel using the hidden panel.
"""
import math

import numpy as np
from scipy.stats import rankdata
import torch
from torch import nn

GENES = 25_194
PANEL = GENES // 2
WIDTH = 16


def panel_ranks(panel_counts):
    """Rows are individual specimens. Columns are exactly one selected panel."""
    x = np.asarray(panel_counts)
    if x.ndim != 2 or x.shape[1] != PANEL:
        raise ValueError("Expected one complete half-panel per specimen")
    if not np.isfinite(x).all() or (x < 0).any():
        raise ValueError("Missing or invalid values are not observed zeros")
    r = (rankdata(x, axis=1, method="average") - (PANEL + 1) / 2) / PANEL
    return torch.from_numpy(r.astype(np.float32))


class PairedRankEncoder(nn.Module):
    """A shared encoder with a tied expression decoder. Only visible ranks enter."""

    def __init__(self):
        super().__init__()
        self.expression = nn.Parameter(torch.empty(GENES, WIDTH))
        self.visibility = nn.Parameter(torch.zeros(GENES, WIDTH))
        self.bias = nn.Parameter(torch.zeros(WIDTH))
        nn.init.normal_(self.expression, std=1 / math.sqrt(GENES))

    def forward(self, visible_ranks, visible_ids, readout_ids):
        # IDs are integer indexes into a single anonymous vocabulary shared
        # by all studies. The same ordered panels apply to both specimens.
        if visible_ranks.ndim != 2 or visible_ranks.shape[1] != PANEL:
            raise ValueError("Incomplete visible panel")
        for ids in (visible_ids, readout_ids):
            if ids.dtype != torch.long or ids.shape != (PANEL,):
                raise ValueError("Expected one ordered int64 index vector per panel")
        both = torch.cat([visible_ids, readout_ids])
        if not torch.equal(both.sort().values, torch.arange(GENES, device=both.device)):
            raise ValueError("Panels must partition the entire vocabulary")
        # Equivalent to multiplying the centered binary mask by visibility.
        offset = 0.5 * (self.visibility[visible_ids].sum(0)
                        - self.visibility[readout_ids].sum(0))
        state = torch.tanh(visible_ranks @ self.expression[visible_ids] + offset + self.bias)
        scores = state @ self.expression[readout_ids].T
        return state, scores


def paired_loss(scores_i, scores_j, observed_i, observed_j):
    """Each row is a pair. Observations come from separate material where available."""
    if not (scores_i.shape == scores_j.shape == observed_i.shape == observed_j.shape):
        raise ValueError("Paired outputs must share ordered readout coordinates")
    if scores_i.ndim != 2 or scores_i.shape[1] != PANEL:
        raise ValueError("Expected [pairs, readout genes]")
    observed_delta = (observed_i - observed_j).detach()
    return ((scores_i - scores_j - observed_delta) ** 2).mean()
