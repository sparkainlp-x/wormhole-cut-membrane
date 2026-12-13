# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for second_stage.py (v0.15.0). Deterministic."""
import math

import second_stage as ss


def _cell(gap, failure, yield_=True):
    return {"yield": yield_, "gap": gap, "failure": failure,
            "swing": 0.2, "realized_detuning": 0.1,
            "coh_max": 0.99, "early_gap_max": 1.0,
            "beat": 0.05, "gap_dmin": 1.3}


def test_failure_class_selection():
    cells = [
        _cell(1.10, "negative"),
        _cell(1.05, "amplified"),
        _cell(1.20, None),            # typical: excluded
        _cell(1.03, "amplified"),     # gap <= 1.04: excluded
        _cell(1.30, "negative", yield_=False),
    ]
    fc = ss.failure_class(cells)
    assert len(fc) == 2
    assert ss.second_stage_labels(fc) == [True, False]


def test_predictor_directions_frozen():
    c = _cell(1.10, "negative")
    assert ss.PREDICTORS["gap"](c) == 1.10
    assert ss.PREDICTORS["neg_coh_max"](c) == -0.99
    assert set(ss.PREDICTORS) == {
        "gap", "swing", "realized_detuning", "neg_coh_max"}


def test_logistic_recovers_known_boundary():
    # Deterministic synthetic: p = sigmoid((x-1.03)/0.005),
    # labels by fixed quantile rule, no RNG.
    xs, ys = [], []
    for i in range(400):
        x = 0.98 + 0.10 * i / 399.0
        p = 1.0 / (1.0 + math.exp(-(x - 1.03) / 0.005))
        xs.append(x)
        ys.append(1.0 if (i * 37 % 100) / 100.0 < p else 0.0)
    fit = ss.fit_logistic(xs, ys)
    assert fit["slope"] > 0
    assert abs(fit["midpoint"] - 1.03) < 0.005
    # true width = 2 ln9 * 0.005 = 0.0220
    assert abs(fit["width10_90"] - 0.0220) < 0.008


def test_logistic_flat_labels_no_midpoint():
    fit = ss.fit_logistic([1.0, 1.01, 1.02, 1.03],
                          [0.0, 0.0, 0.0, 0.0])
    assert fit["midpoint"] is None or fit["slope"] <= 0


def test_bootstrap_ci_deterministic_and_brackets():
    xs = [0.98 + 0.10 * i / 199.0 for i in range(200)]
    ys = [1.0 if x > 1.03 else 0.0 for x in xs]
    # soften the step so resamples stay fittable
    ys = [y if i % 10 else 1.0 - y for i, y in enumerate(ys)]
    ci1 = ss.logistic_bootstrap_ci(xs, ys, n_boot=50)
    ci2 = ss.logistic_bootstrap_ci(xs, ys, n_boot=50)
    assert ci1 == ci2
    lo, hi = ci1["midpoint_ci95"]
    assert lo <= 1.03 <= hi


def test_rate_bins_counts_and_edges():
    cells = [
        _cell(1.001, "amplified"),
        _cell(1.009, None),
        _cell(1.010, "negative"),
        _cell(1.055, "amplified"),
        _cell(1.060, "negative"),     # outside [1.00,1.06)
        _cell(1.020, "negative", yield_=False),
    ]
    bins = ss.rate_bins(cells, 1.00, 1.06, 0.01)
    assert len(bins) == 6
    assert bins[0]["n"] == 2 and bins[0]["amplified"] == 1
    assert bins[0]["failure_rate"] == 0.5
    assert bins[1]["n"] == 1 and bins[1]["detonations"] == 1
    assert bins[5]["n"] == 1 and bins[5]["amplified_rate"] == 1.0
    assert sum(b["n"] for b in bins) == 4


def test_frozen_bounds():
    assert ss.GAP_THRESHOLD == 1.04
    assert ss.DETONATION_FLOOR == 1.09
    assert ss.DOMINANCE_GAP == 1.12
