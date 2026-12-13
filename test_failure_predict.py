# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.13.0 (predicting the
failure-mode seeds). Deterministic.
Run: python3 -m pytest test_failure_predict.py -q
"""
import math

import gate_law as gl
import failure_predict as fp


def test_cell_reproduces_gate_law():
    """cell() must reproduce gate_law.gate_law exactly at w2,
    detuning 0.10 (same protocol): diff, gap, swing, beat."""
    ref = gl.gate_law(0, 2, detuning=0.10, t_end=700.0)
    got = fp.cell(0, detuning=0.10, t_end=700.0)
    assert got["peak_diff"] == ref["peak_diff"]
    assert got["gap"] == ref["gap"]
    assert got["gap_dmin"] == ref["gap_dmin"]
    assert got["swing"] == ref["swing"]
    assert got["beat"] == ref["beat"]
    assert got["t_max"] == ref["t_max"]
    assert got["t_min"] == ref["t_min"]


def test_failure_label_frozen_bands():
    assert fp.failure_label(-2.529) == "negative"
    assert fp.failure_label(-0.0001) == "negative"
    assert fp.failure_label(0.0) is None
    assert fp.failure_label(0.0176) is None
    assert fp.failure_label(0.020) is None
    assert fp.failure_label(0.0201) == "amplified"
    assert fp.failure_label(0.0538) == "amplified"


def test_predictors_present_and_finite():
    c = fp.cell(1, detuning=0.10, t_end=700.0)
    for k in fp.PREDICTORS:
        assert k in c and math.isfinite(c[k]), k
    assert 0.0 <= c["coh_max"] <= 1.0
    assert c["neg_d_amp"] < 0.0
    assert c["t_min"] > c["t_max"] >= 150.0


def test_realized_detuning_near_nominal():
    c = fp.cell(2, detuning=0.10, t_end=700.0)
    # Mean of 48 U(+-0.05) draws per ring: sd ~0.006; 0.03 is 5 sd.
    assert abs(c["realized_detuning"] - 0.10) < 0.03


def test_auc_perfect_reversed_ties():
    assert fp.auc([3.0, 4.0, 1.0, 2.0],
                  [True, True, False, False]) == 1.0
    assert fp.auc([1.0, 2.0, 3.0, 4.0],
                  [True, True, False, False]) == 0.0
    assert fp.auc([1.0, 1.0], [True, False]) == 0.5
    assert fp.auc([1.0, 2.0], [True, True]) is None
    assert fp.auc([1.0, 2.0], [False, False]) is None


def test_swing_atypicality_uses_fit_median():
    fit = [{"swing": 0.14}, {"swing": 0.16}, {"swing": 0.18}]
    cells = [{"swing": 0.16}, {"swing": -1.10}, {"swing": 0.23}]
    got = fp.swing_atypicality(cells, fit)
    assert got[0] == 0.0
    assert abs(got[1] - 1.26) < 1e-12
    assert abs(got[2] - 0.07) < 1e-12


def test_composite_standardizes_on_fit():
    fit = [{k: float(i) for k in fp.COMPOSITE_PARTS}
           for i in (0, 2)]
    stats = fp.composite_fit(fit)
    scores = fp.composite_scores(fit, stats)
    # z of 0 and 2 around mean 1, sd 1: -1 and +1 for every part.
    assert scores == [-1.0, 1.0]


def test_threshold_metrics_counts():
    cells = [
        {"gap": 1.20, "failure": "negative"},
        {"gap": 1.10, "failure": None},
        {"gap": 0.80, "failure": "amplified"},
        {"gap": 0.70, "failure": None},
    ]
    m = fp.threshold_metrics(cells)
    assert (m["tp"], m["fp"], m["fn"]) == (1, 1, 1)
    assert m["recall"] == 0.5 and m["precision"] == 0.5
