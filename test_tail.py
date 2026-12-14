# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for tail.py (v0.16.0)."""
import failure_predict as fp
import tail


def test_cell_equivalence_with_fp():
    for seed, det in ((999002, 0.10), (999003, 0.09),
                      (999004, 0.11)):
        a = fp.cell(seed, detuning=det, t_end=700.0, width=2)
        b = tail.cell(seed, detuning=det, t_end=700.0, width=2)
        assert abs(a["gap"] - b["gap"]) < 1e-9
        assert abs(a["peak_diff"] - b["peak_diff"]) < 1e-9
        assert a["failure"] == b["failure"]
        assert abs(a["swing"] - b["swing"]) < 1e-9
        assert abs(a["coh_max"] - b["coh_max"]) < 1e-9


def test_window_and_labels():
    cells = [
        {"yield": True, "gap": 0.95, "failure": "negative"},
        {"yield": True, "gap": 1.08, "failure": None},
        {"yield": True, "gap": 1.09, "failure": "negative"},
        {"yield": True, "gap": 0.93, "failure": "negative"},
        {"yield": False, "gap": 1.00, "failure": "non_yield"},
    ]
    win = tail.window_cells(cells)
    assert [c["gap"] for c in win] == [0.95, 1.08]
    assert tail.detonation_labels(win) == [True, False]


def test_composite_direction():
    base = {"swing": 0.187308, "coh_max": 0.999415,
            "early_gap_max": 1.050984}
    assert abs(tail.composite(base)) < 1e-9
    low = dict(base, swing=0.15, coh_max=0.997,
               early_gap_max=1.00)
    assert tail.composite(low) > 0.5


def test_gap_scales_synthetic():
    cells = []
    for i in range(200):
        gap = 0.90 + 0.34 * i / 199.0
        fail = "negative" if gap > 1.12 else (
            "amplified" if gap > 1.03 else None)
        cells.append({"yield": True, "gap": gap,
                      "failure": fail})
    sc = tail.gap_scales(cells)
    assert sc["m_amp"]["midpoint"] is not None
    assert 1.00 < sc["m_amp"]["midpoint"] < 1.06
    assert sc["m_det"]["midpoint"] is not None
    assert 1.09 < sc["m_det"]["midpoint"] < 1.15
    assert sc["separation"] > 0.04


def test_cells_batch_equivalence():
    seeds = [999010, 999014, 999021]
    batch = tail.cells_batch(seeds, detuning=0.10)
    for s, b in zip(seeds, batch):
        a = fp.cell(s, detuning=0.10, t_end=700.0, width=2)
        assert abs(a["gap"] - b["gap"]) < 1e-9
        assert abs(a["peak_diff"] - b["peak_diff"]) < 1e-9
        assert a["failure"] == b["failure"]
