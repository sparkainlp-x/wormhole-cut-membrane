# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.12.0 (the gate-size law).
Deterministic. Run: python3 -m pytest test_gate_law.py -q
"""
import math

import symmetric as sym
import phase as ph
import gate_law as gl


def test_bridge_sites_law_widths():
    assert gl.bridge_sites_law(1) == [0]
    assert gl.bridge_sites_law(2) == [0, 2]
    assert gl.bridge_sites_law(4) == [0, 2, 47, 3]
    assert gl.bridge_sites_law(6) == [0, 2, 47, 3, 46, 4]
    assert gl.bridge_sites_law(8) == [0, 2, 47, 3, 46, 4, 45, 5]
    for w in (1, 2, 4, 8):
        assert gl.bridge_sites_law(w) == sym.bridge_sites(w, 48, 1)


def test_bridge_sites_law_rejects_other_widths():
    for w in (0, 3, 5, 7, 10):
        try:
            gl.bridge_sites_law(w)
        except ValueError:
            pass
        else:
            raise AssertionError("width %r must raise" % (w,))


def test_gate_law_reproduces_v0100_at_detuning_010():
    """gate_law(seed, w, detuning=0.10) must reproduce
    phase.gate_width(seed, w) exactly at widths 2 and 4 (same
    protocol, same omegas: 0.5 +- 0.05 = v0.10.0's 0.55/0.45)."""
    for w in (2, 4):
        ref = ph.gate_width(0, w, t_end=700.0)
        got = gl.gate_law(0, w, detuning=0.10, t_end=700.0)
        assert got["t_max"] == ref["t_max"]
        assert got["t_min"] == ref["t_min"]
        assert got["peak_dmax"] == ref["peak_dmax"]
        assert got["peak_dmin"] == ref["peak_dmin"]
        assert got["peak_diff"] == ref["peak_diff"]
        assert got["dmax_throat"] == ref["dmax_throat"]
        assert got["dmin_throat"] == ref["dmin_throat"]


def test_gate_law_beat_matches_phase():
    """The beat read off the gate trajectory equals
    phase.beat_of_seed_width (same equilibration, same stepping)."""
    got = gl.gate_law(0, 2, detuning=0.10, t_end=700.0)
    assert abs(got["beat"] - ph.beat_of_seed_width(0, 2)) < 1e-12


def test_gate_law_gap_definitions():
    g = gl.gate_law(0, 6, detuning=0.10, t_end=700.0)
    assert g["gap"] == abs(g["dmax_throat"])
    assert g["gap_dmin"] == abs(g["dmin_throat"])
    assert abs(g["swing"] - (g["gap_dmin"] - g["gap"])) < 1e-15
    assert math.isfinite(g["peak_diff"])
    assert -math.pi <= g["dmax_throat"] <= math.pi
    assert g["t_min"] > g["t_max"]


def test_gate_law_detuning_moves_gap_down():
    """Pilot fact, sanity level: at w2 seed 0, halving the
    detuning shrinks the gap and the (positive) gate."""
    lo = gl.gate_law(0, 2, detuning=0.050, t_end=1400.0)
    hi = gl.gate_law(0, 2, detuning=0.10, t_end=700.0)
    assert lo["gap"] < hi["gap"]
    assert 0.0 < lo["peak_diff"] < hi["peak_diff"]


def test_spearman_perfect_and_reversed():
    xs = [1.0, 2.0, 3.0, 4.0, 5.0]
    assert gl.spearman(xs, [2.0, 4.0, 6.0, 8.0, 10.0]) == 1.0
    assert gl.spearman(xs, [10.0, 8.0, 6.0, 4.0, 2.0]) == -1.0


def test_spearman_ties_average_ranks():
    # One tie in ys: ranks 1, 2.5, 2.5, 4 -> rho = 0.94868...
    rho = gl.spearman([1.0, 2.0, 3.0, 4.0], [1.0, 2.0, 2.0, 4.0])
    assert abs(rho - 0.9486832980505138) < 1e-12


def test_ols_exact_line():
    slope, intercept = gl.ols([0.0, 1.0, 2.0, 3.0],
                              [1.0, 3.0, 5.0, 7.0])
    assert slope == 2.0 and intercept == 1.0


def test_law_stats_on_synthetic_cells():
    cells = [{"peak_diff": 0.01 * i, "gap": 0.1 * i}
             for i in range(1, 7)]
    st = gl.law_stats(cells)
    assert st["n"] == 6
    assert abs(st["spearman"] - 1.0) < 1e-12
    assert abs(st["pearson"] - 1.0) < 1e-12
    assert abs(st["slope"] - 0.1) < 1e-12
    assert abs(st["zero_crossing_gap"]) < 1e-9
