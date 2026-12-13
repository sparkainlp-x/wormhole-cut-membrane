# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.14.0: near-threshold resolution
+ width-4 screen.

v0.13.0 measured the w2 gap screen (gap > 1.04 exact, AUC
1.000, 174 cells). External review: sharp boundary or
small-sample artifact, and does any screen exist at width 4
where the gate law reverses? This module supplies the frozen
v0.14.0 machinery (prereg_v0.14.0.md): gap bins aligned to
1.04, empirical transition width, AUPRC (average precision),
label-shuffled nulls, w4 failure-analog / atypical labels,
and fit-half threshold estimation for w4. The 1.04 rule is
never re-fit here. Cell protocol is failure_predict.cell
exactly, at width 2 (Arm A) or 4 (Arm B).

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi. Stdlib only.
"""
import math
import random

import failure_predict as fp

GAP_THRESHOLD = 1.04          # frozen in v0.13.0, never re-fit
BIN_LO = 0.94
BIN_HI = 1.16
BIN_W = 0.02
W4_ATYPICAL_DIFF = -0.004     # frozen from v0.12.0 pilot band
W4_FAIL_LOW = -0.020          # failure-analog detonation bound
NULL_PERMUTATIONS = 200
NULL_SEED = 1400


def auprc(scores, labels):
    """Average precision (step form): mean of precision at
    each positive's rank, scores descending, ties broken by
    original order (stable). None if no positives."""
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    n_pos = sum(1 for lab in labels if lab)
    if n_pos == 0:
        return None
    hits = 0
    total = 0.0
    for rank, i in enumerate(order, start=1):
        if labels[i]:
            hits += 1
            total += hits / rank
    return total / n_pos


def shuffled_null(scores, labels, n_perm=NULL_PERMUTATIONS,
                  seed=NULL_SEED):
    """Label-shuffled null: permute labels, scores fixed.
    Returns mean AUC / mean AUPRC over deterministic
    permutations."""
    rng = random.Random(seed)
    labs = list(labels)
    aucs, aps = [], []
    for _ in range(n_perm):
        rng.shuffle(labs)
        a = fp.auc(scores, labs)
        p = auprc(scores, labs)
        if a is not None:
            aucs.append(a)
        if p is not None:
            aps.append(p)
    return {
        "n_perm": n_perm,
        "null_auc_mean": sum(aucs) / len(aucs) if aucs else None,
        "null_auprc_mean": sum(aps) / len(aps) if aps else None,
    }


def gap_bins(cells):
    """Failure-rate table over 0.02 gap bins [0.94, 1.16),
    edges aligned to 1.04. Yielding cells only. Each bin:
    lo, hi, n, failures, rate (None if n = 0), Wilson 95%
    interval for the rate."""
    out = []
    n_bins = int(round((BIN_HI - BIN_LO) / BIN_W))
    for b in range(n_bins):
        lo = BIN_LO + b * BIN_W
        hi = lo + BIN_W
        sel = [c for c in cells if c["yield"]
               and lo <= c["gap"] < hi]
        n = len(sel)
        k = sum(1 for c in sel if c["failure"])
        rate = k / n if n else None
        out.append({"lo": round(lo, 2), "hi": round(hi, 2),
                    "n": n, "failures": k, "rate": rate,
                    "wilson95": wilson(k, n)})
    return out


def wilson(k, n, z=1.959964):
    """Wilson score interval for a binomial rate."""
    if n == 0:
        return None
    p = k / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * math.sqrt(p * (1.0 - p) / n
                         + z * z / (4.0 * n * n)) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def transition_width(bins):
    """Empirical transition width from a gap_bins table
    (frozen definition, prereg_v0.14.0.md): span from the
    lower edge of the lowest bin (n >= 5) with rate > 0.10
    to the upper edge of the highest bin (n >= 5) with rate
    < 0.90, floored at 0. A perfect step at 1.04 (rates 0
    below, 1 above) gives width 0: lowest >0.10 bin is
    [1.04,1.06), highest <0.90 bin is [1.02,1.04), span
    1.04 - 1.04 = 0."""
    lo_edge = None
    hi_edge = None
    for b in bins:
        if b["n"] >= 5 and b["rate"] is not None \
                and b["rate"] > 0.10 and lo_edge is None:
            lo_edge = b["lo"]
        if b["n"] >= 5 and b["rate"] is not None \
                and b["rate"] < 0.90:
            hi_edge = b["hi"]
    if lo_edge is None or hi_edge is None:
        return None
    return max(0.0, hi_edge - lo_edge)


def w4_failure_analog(diff):
    """Frozen w4 failure-analog: sign break (diff > 0) or
    detonation magnitude (diff < -0.020)."""
    return diff > 0.0 or diff < W4_FAIL_LOW


def w4_atypical(diff):
    """Frozen w4 atypical label: extended-law extreme,
    diff <= -0.004. A magnitude extreme of the reversed
    law, not a failure."""
    return diff <= W4_ATYPICAL_DIFF


def estimate_threshold(fit_cells):
    """W4 threshold from the fit half only (frozen rule):
    midpoint between max gap among non-atypical and min gap
    among atypical if separable; else Youden-J maximizer
    over midpoints of sorted fit gaps, ties toward the
    smaller threshold. Rule form: gap > threshold flags
    atypical. Returns None if either class is empty."""
    pos = [c["gap"] for c in fit_cells if c["atypical"]]
    neg = [c["gap"] for c in fit_cells if not c["atypical"]]
    if not pos or not neg:
        return None
    if max(neg) < min(pos):
        return 0.5 * (max(neg) + min(pos))
    gaps = sorted(set(pos + neg))
    candidates = [0.5 * (gaps[i] + gaps[i + 1])
                  for i in range(len(gaps) - 1)]
    best_t, best_j = None, None
    for t in candidates:
        tp = sum(1 for g in pos if g > t)
        fp_ = sum(1 for g in neg if g > t)
        j = tp / len(pos) - fp_ / len(neg)
        if best_j is None or j > best_j:
            best_t, best_j = t, j
    return best_t


def threshold_metrics_generic(cells, threshold, label_key):
    """Recall/precision of gap > threshold against a boolean
    label key, yielding cells only."""
    sel = [c for c in cells if c["yield"]]
    tp = sum(1 for c in sel
             if c["gap"] > threshold and c[label_key])
    fp_ = sum(1 for c in sel
              if c["gap"] > threshold and not c[label_key])
    fn = sum(1 for c in sel
             if c["gap"] <= threshold and c[label_key])
    tn = sum(1 for c in sel
             if c["gap"] <= threshold and not c[label_key])
    return {
        "tp": tp, "fp": fp_, "fn": fn, "tn": tn,
        "recall": tp / (tp + fn) if (tp + fn) else None,
        "precision": tp / (tp + fp_) if (tp + fp_) else None,
    }


def spearman(xs, ys):
    """Spearman rho with average ranks for ties."""
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx)
                    * sum((b - my) ** 2 for b in ry))
    return num / den if den else None
