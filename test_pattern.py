# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for pattern.py (wormhole-cut-membrane v0.9.0).
Fast, deterministic, stdlib only. No scored function in
wormhole.py, symmetric.py, bee_superposition.py or sound.py
is edited by this module.
"""
import math

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import sound as snd
import pattern as pat

N = 48


def test_edge_sets_partition():
    near, mid, far = pat.throat_edge_sets()
    edges = bee.throat_edges(N)
    assert len(edges) == 98
    assert sorted(near + mid + far) == list(range(98))
    assert len(near) == 18 and len(mid) == 28 and len(far) == 52
    # The two bridge edges are near (distance 0).
    assert 96 in near and 97 in near
    # Antipodal ring edges are far.
    assert 24 in far and 72 in far


def test_mirror_is_involution():
    for i in list(range(N)) + [N, N + 1, N + 24, 2 * N - 1]:
        assert pat.mirror_site(pat.mirror_site(i)) == i
    mir = pat.mirror_edge_index()
    assert len(mir) == 98
    for idx, midx in mir.items():
        assert mir[midx] == idx
    # Bridge edges mirror into each other (0 <-> 2).
    assert mir[96] == 97 and mir[97] == 96


def test_zero_state_full_order():
    """All-zero phases: every edge is ordered; the pattern
    aggregates are all 1.0 and the mirror asymmetry is 0."""
    adj = sym.build_symmetric(N, width=2)
    om = [0.0] * (2 * N)
    out = pat.run_thermal_pattern(adj, om, seed=0, drive=None,
                                  noise=0.0, dt=0.1, T=20.0,
                                  t_tail=10.0,
                                  init=[0.0] * (2 * N))
    assert abs(out["p_near"] - 1.0) < 1e-9
    assert abs(out["p_far"] - 1.0) < 1e-9
    assert abs(out["contrast"]) < 1e-9
    assert abs(out["masym"]) < 1e-9
    assert abs(out["a_near"]) < 1e-9 and abs(out["a_far"]) < 1e-9


def test_beat_fit_recovers_sine():
    times = [k * 1.0 for k in range(301)]
    w = 2.0 * math.pi / 150.0
    series = [0.5 + 0.04 * math.cos(w * t - 1.0)
              for t in times]
    amp = pat.beat_fit_amp(times, series, w)
    assert abs(amp - 0.04) < 1e-9
    # A far frequency fits (near) nothing.
    assert pat.beat_fit_amp(times, series, 2.0 * w) < 0.005


def test_smooth_series():
    ys = [0.0, 1.0, 0.0, 1.0, 0.0]
    sm = pat.smooth_series(ys, half=1)
    assert sm[1] == (0.0 + 1.0 + 0.0) / 3.0
    assert sm[0] == (0.0 + 1.0) / 2.0


def test_junction_heat_noise():
    noise = pat.junction_heat_noise(2 * N, 0.5, 0.5)
    assert len(noise) == 2 * N
    hot = math.sqrt(0.5 ** 2 + 0.5 ** 2)
    sites = sym.symmetric_junction_sites(N, width=2)
    for i in range(2 * N):
        if i in sites:
            assert abs(noise[i] - hot) < 1e-12
        else:
            assert noise[i] == 0.5


def test_phase_gate_returns_adjacent_extrema():
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 0, wA=0.55, wB=0.45)
    inj, k = bee.superposed_kicks(0.0)
    out = pat.phase_gate_peaks(adj, om, 0, inj, k, 49)
    assert out["t_min"] > out["t_max"]
    assert out["t_max"] >= 150.0
    # Half a beat period apart (beat ~0.04, period ~150).
    assert out["t_min"] - out["t_max"] < 150.0
    assert out["dmax"]["d_smooth"] > out["dmin"]["d_smooth"]
    for label in ("dmax", "dmin"):
        assert 0.0 < out[label]["peak"] < 1.0
        assert -math.pi <= out[label]["throat_diff"] <= math.pi


def test_thermal_pattern_sane_bounds():
    """One short noisy arm: orders in [0, 1], series lengths
    consistent, contrast finite."""
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 1, wA=0.55, wB=0.45)
    out = pat.run_thermal_pattern(adj, om, seed=1, drive=None,
                                  noise=0.5, dt=0.1, T=30.0,
                                  t_tail=10.0)
    for key in ("p_near", "p_mid", "p_far"):
        assert 0.0 <= out[key] <= 1.0
    assert -1.0 <= out["contrast"] <= 1.0
    assert 0.0 <= out["masym"] <= 1.0
    assert len(out["near_series"]) == len(out["times"])
    assert len(out["near_series"]) == 21  # [10, 30] at 1.0/unit
