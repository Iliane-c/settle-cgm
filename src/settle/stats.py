"""The two measures used everywhere, with bootstrap intervals.

All functions work on one sample (1D) or on many resamples at once (2D, one per row),
so the bootstrap needs no Python loop.
"""
import numpy as np
from scipy.stats import rankdata

from .config import N_BOOTSTRAP, SEED, SENSITIVE_LEFT_ALONE


def auroc(resistant_scores, sensitive_scores):
    """Chance that a resistant person scores higher than a sensitive one (ties count half)."""
    n_res = resistant_scores.shape[-1]
    n_sen = sensitive_scores.shape[-1]
    ranks = rankdata(np.concatenate([resistant_scores, sensitive_scores], axis=-1), axis=-1)
    return (ranks[..., :n_res].sum(axis=-1) - n_res * (n_res + 1) / 2) / (n_res * n_sen)


def alerts(scores, sensitive_scores):
    """True where a score is above the threshold that leaves most sensitive people alone."""
    threshold = np.quantile(sensitive_scores, SENSITIVE_LEFT_ALONE, axis=-1, keepdims=True)
    return scores > threshold


def compare(table, score, reference, is_resistant):
    """Evaluate `score` against `reference` on the people who have both values."""
    both = table[[score, reference]].notna().all(axis=1)
    resistant, sensitive = table[both & is_resistant], table[both & ~is_resistant]
    rng = np.random.default_rng(SEED)
    # same resampled people for both measures, so their difference is paired
    i = rng.integers(len(resistant), size=(N_BOOTSTRAP, len(resistant)))
    j = rng.integers(len(sensitive), size=(N_BOOTSTRAP, len(sensitive)))

    point, boot, found = {}, {}, {}
    for name in (score, reference):
        r, s = resistant[name].to_numpy(), sensitive[name].to_numpy()
        point[name] = auroc(r, s)
        boot[name] = auroc(r[i], s[j])
        found[name] = int(alerts(r, s).sum())

    low, high = np.percentile(boot[score], [2.5, 97.5])
    diff_low, diff_high = np.percentile(boot[score] - boot[reference], [2.5, 97.5])
    return {
        "measure": score, "people": int(both.sum()), "resistant": len(resistant),
        "auroc": point[score], "ci_low": low, "ci_high": high,
        "found": found[score], "reference_auroc": point[reference], "reference_found": found[reference],
        "difference_ci_low": diff_low, "difference_ci_high": diff_high,
    }
