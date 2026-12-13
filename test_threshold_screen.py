# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for threshold_screen.py (v0.14.0). Deterministic."""
import failure_predict as fp
import threshold_screen as ts


def test_auprc_perfect_and_worst():
    assert ts.auprc([3, 2, 1], [True, True, False]) == 1.0
    # positives ranked last: precision 1/3 then 2/4... AP form
    ap = ts.auprc([3, 2, 1, 0], [False, False, True, True])
    assert abs(ap - (1 / 3 + 2 / 4) / 2) < 1e-12
    assert ts.auprc([1, 2], [False, False]) is None


def test_shuffled_null_near_chance():
    scores = list(range(100))
    labels = [i % 5 == 0 for i in range(100)]
    null = ts.shuffled_null(scores, labels)
    assert abs(null["null_auc_mean"] - 0.5) < 0.05
    assert abs(null["null_auprc_mean"] - 0.2) < 0.05


def _bin(lo, n, k):
    return {"lo": lo, "hi": round(lo + 0.02, 2), "n": n,
            "failures": k, "rate": k / n if n else None,
            "wilson95": ts.wilson(k, n)}


def test_transition_width_step_is_zero():
    bins = [_bin(1.00, 10, 0), _bin(1.02, 10, 0),
            _bin(1.04, 10, 10), _bin(1.06, 10, 10)]
    assert ts.transition_width(bins) == 0.0


def test_transition_width_graded():
    bins = [_bin(1.00, 10, 0), _bin(1.02, 10, 5),
            _bin(1.04, 10, 8), _bin(1.06, 10, 10)]
    # lowest >0.10 bin lo=1.02; highest <0.90 bin hi=1.06
    assert abs(ts.transition_width(bins) - 0.04) < 1e-9


def test_gap_bins_alignment_and_counts():
    cells = [
        {"yield": True, "gap": 1.039, "failure": None},
        {"yield": True, "gap": 1.040, "failure": "amplified"},
        {"yield": True, "gap": 0.50, "failure": None},
        {"yield": False, "failure": "non_yield"},
    ]
    bins = ts.gap_bins(cells)
    by_lo = {b["lo"]: b for b in bins}
    assert by_lo[1.02]["n"] == 1 and by_lo[1.02]["failures"] == 0
    assert by_lo[1.04]["n"] == 1 and by_lo[1.04]["failures"] == 1
    assert sum(b["n"] for b in bins) == 2


def test_w4_labels():
    assert ts.w4_failure_analog(0.001)
    assert ts.w4_failure_analog(-0.021)
    assert not ts.w4_failure_analog(-0.005)
    assert ts.w4_atypical(-0.004)
    assert not ts.w4_atypical(-0.0039)


def test_estimate_threshold_separable_and_youden():
    fit = [{"yield": True, "gap": g, "atypical": a}
           for g, a in [(0.3, False), (0.4, False),
                        (0.6, True), (0.7, True)]]
    assert ts.estimate_threshold(fit) == 0.5
    fit2 = [{"yield": True, "gap": g, "atypical": a}
            for g, a in [(0.3, False), (0.55, False),
                         (0.5, True), (0.7, True)]]
    t = ts.estimate_threshold(fit2)
    assert t is not None and 0.3 < t < 0.7
    assert ts.estimate_threshold(fit[:2]) is None


def test_spearman_monotone_and_ties():
    assert ts.spearman([1, 2, 3], [10, 20, 30]) == 1.0
    assert ts.spearman([1, 2, 3], [30, 20, 10]) == -1.0
    assert abs(ts.spearman([1, 1, 2], [1, 2, 3])) < 1.0


def test_w2_cell_matches_failure_predict():
    # seed 300 is the disclosed timing probe, excluded from
    # all scored blocks (prereg_v0.14.0.md)
    c = fp.cell(300, detuning=0.10, t_end=700.0, width=2)
    assert c["yield"] and "gap" in c and "peak_diff" in c
    c4 = fp.cell(300, detuning=0.10, t_end=700.0, width=4)
    assert c4["yield"] and ts.w4_atypical(c4["peak_diff"])


def test_wilson_bounds():
    lo, hi = ts.wilson(0, 12)
    assert lo == 0.0 and 0.15 < hi < 0.30
    assert ts.wilson(0, 0) is None
