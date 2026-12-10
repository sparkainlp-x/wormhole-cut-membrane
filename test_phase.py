# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.10.0 (phase at the throat).
Deterministic. Run: python3 -m pytest test_phase.py -q
"""
import math

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import sound as snd
import pattern as pat
import phase as ph


def test_bridge_sites_per_width():
    assert sym.bridge_sites(1, 48, 1) == [0]
    assert sym.bridge_sites(2, 48, 1) == [0, 2]
    assert sym.bridge_sites(4, 48, 1) == [0, 2, 47, 3]
    assert sym.bridge_sites(8, 48, 1) == [0, 2, 47, 3, 46, 4, 45, 5]


def test_gate_width_reproduces_v090_at_width2():
    """gate_width(seed, 2, t_end=400) must reproduce
    pat.phase_gate_peaks exactly (same protocol, same code path
    for the width-2 throat)."""
    adj = sym.build_symmetric(48, width=2)
    om = snd.detuned_omegas(48, 0, wA=0.55, wB=0.45)
    inj, k = bee.superposed_kicks(0.0)
    ref = pat.phase_gate_peaks(adj, om, 0, inj, k, 49)
    got = ph.gate_width(0, 2, t_end=400.0)
    assert got["t_max"] == ref["t_max"]
    assert got["t_min"] == ref["t_min"]
    assert got["peak_dmax"] == ref["dmax"]["peak"]
    assert got["peak_dmin"] == ref["dmin"]["peak"]
    assert got["dmax_throat"] == ref["dmax"]["throat_diff"]
    assert got["dmin_throat"] == ref["dmin"]["throat_diff"]


def test_beat_of_seed_width_matches_v090_json():
    """Seed 10, width 2: the published v0.9.0 beat is 0.0452."""
    b = ph.beat_of_seed_width(10, 2)
    assert abs(b - 0.0452) < 1e-4


def test_beat_shrinks_with_width():
    assert ph.beat_of_seed_width(0, 8) < ph.beat_of_seed_width(0, 2)


def test_gate_width_finite_and_bounded():
    g = ph.gate_width(0, 4, t_end=400.0)
    assert math.isfinite(g["peak_diff"])
    assert math.isfinite(g["peak_ratio"])
    assert -math.pi <= g["dmax_throat"] <= math.pi
    assert -math.pi <= g["dmin_throat"] <= math.pi
    assert g["t_min"] > g["t_max"]


def test_run_dual_delta0_equals_additive_drive():
    """A dual drive with Delta = 0 must reproduce snd.run_driven
    with a single additive drive exactly (same rng streams)."""
    adj = sym.build_symmetric(48, width=2)
    om = snd.detuned_omegas(48, 3, wA=0.55, wB=0.45)
    init = [0.0] * 96
    beat = 0.04
    _t1, traj1 = snd.run_driven(
        adj, om, 100, 0.05, seed=3, init=init,
        drive=snd.additive_drive(0.5, beat, 0.0),
        noise_sigma=0.1, stride=1)
    _t2, traj2 = ph.run_dual(
        adj, om, 100, 0.05, 3, init,
        {0: (0.5, beat, 0.0), 2: (0.5, beat, 0.0)}, 0.1, stride=1)
    assert len(traj1) == len(traj2)
    for p1, p2 in zip(traj1, traj2):
        for a, b in zip(p1, p2):
            assert a == b


def test_thermal_dual_nodrive_equals_v090():
    """Empty drive map reproduces v0.9.0's no-drive thermal arm."""
    adj = sym.build_symmetric(48, width=2)
    om = snd.detuned_omegas(48, 0, wA=0.55, wB=0.45)
    ref = pat.run_thermal_pattern(adj, om, 0, None, 0.5)
    got = ph.thermal_dual(adj, om, 0, {})
    assert abs(got["p_near"] - ref["p_near"]) < 1e-12
    assert abs(got["p_far"] - ref["p_far"]) < 1e-12
    assert abs(got["p_mid"] - ref["p_mid"]) < 1e-12


def test_thermal_dual_phase_matters():
    """Delta = pi sustained drive must differ from Delta = 0 on the
    near order (the pilot's anti-healing, sanity-level)."""
    adj = sym.build_symmetric(48, width=2)
    om = snd.detuned_omegas(48, 0, wA=0.55, wB=0.45)
    beat = ph.beat_of_seed_width(0, 2)
    d0 = ph.thermal_dual(adj, om, 0, ph.dual_drive_map(0.5, beat, 0.0))
    dpi = ph.thermal_dual(adj, om, 0,
                          ph.dual_drive_map(0.5, beat, math.pi))
    assert abs(d0["p_near"] - dpi["p_near"]) > 0.001
    assert d0["p_near"] > dpi["p_near"]
