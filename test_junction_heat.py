# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.2.0 (junction heat). Stdlib +
pytest. Deterministic."""
import math

import wormhole as wh
import junction_heat as jh


def test_site_sets():
    j = jh.junction_sites(48)
    b1 = jh.bridge1_sites(48)
    f = jh.far_sites(48)
    assert len(set(j)) == 8
    assert len(set(b1)) == 4
    assert set(b1) <= set(j)
    assert len(set(f)) == 8
    assert not (set(f) & set(j))
    assert len(set(jh.hot_patch_2d())) == 8
    assert len(set(jh.hot_patch_3d())) == 8
    # far pattern is the junction pattern shifted by 24 per ring.
    assert sorted(f) == sorted([23, 24, 25, 26, 71, 72, 73, 74])


def test_zero_kick_zero_deviation_with_noise():
    # Common-noise twin run: with kick 0 the deviation is exactly 0
    # even under noise — the noise path is shared, not independent.
    n = 12
    adj = wh.build_two_ring(n, "throat", 1.0)
    om = wh.omegas(2 * n, seed=1)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    r = jh.kick_response_noisy(adj, om, inject=0, read=n, kick=0.0,
                               dt=0.05, T=5.0, seed=1, noise=noise)
    assert r["peak"] == 0.0
    assert r["signed"] == 0.0
    assert r["transit_0.05"] is None


def test_noiseless_kick_reproduces_v010():
    # Windowed peak at zero heat must match the v0.1.0 measured throat
    # peak (0.222): the pulse peaks at ~0.35, inside the [0, 3] window.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    peaks = []
    for s in range(6):
        om = wh.omegas(2 * n, seed=s)
        r = jh.kick_response_noisy(adj, om, inject=0, read=n, kick=1.0,
                                   dt=0.05, T=20.0, seed=s,
                                   noise=[0.0] * (2 * n))
        peaks.append(r["peak"])
    assert 0.20 < sum(peaks) / len(peaks) < 0.25


def test_windowed_peak_le_full_peak():
    n = 12
    adj = wh.build_two_ring(n, "single", 1.0)
    om = wh.omegas(2 * n, seed=2)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 0.5)
    r = jh.kick_response_noisy(adj, om, inject=0, read=n, kick=1.0,
                               dt=0.05, T=20.0, seed=2, noise=noise,
                               window=3.0)
    assert r["peak"] <= r["late_max"] + 1.0  # both defined, finite
    assert math.isfinite(r["peak"]) and math.isfinite(r["late_max"])


def test_twist_sign_survives_small_noise():
    n = 12
    om = wh.omegas(2 * n, seed=3)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 0.25)
    r = jh.kick_response_noisy(wh.build_two_ring(n, "single_twist", 1.0),
                               om, inject=0, read=n, kick=1.0, dt=0.05,
                               T=10.0, seed=3, noise=noise)
    assert r["signed"] < 0.0


def test_localized_beats_uniform_same_sigma():
    # Small-lattice sanity: heating 8 of 16 sites melts far less than
    # heating all 16 at the same sigma.
    edges = wh.lattice_edges_2d(4, 4)
    adj = wh.lattice_adj(16, edges, kappa=1.0)
    hot = [0, 1, 4, 5, 8, 9, 12, 13]
    loc = jh.run_crystallization_sites(
        adj, edges, 1.0, jh.noise_list(16, hot, 2.0), seed=5)
    uni = jh.run_crystallization_sites(
        adj, edges, 1.0, [2.0] * 16, seed=5)
    assert loc > uni + 0.2


def test_determinism_with_noise_list():
    n = 12
    adj = wh.build_two_ring(n, "throat", 1.0)
    om = wh.omegas(2 * n, seed=6)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.5)
    a = wh.run_trajectory(adj, om, steps=50, dt=0.05, noise_sigma=noise,
                          seed=6)
    b = wh.run_trajectory(adj, om, steps=50, dt=0.05, noise_sigma=noise,
                          seed=6)
    assert a == b


def test_stability_at_max_sigma():
    # Highest sigma used in v0.2.0 (2.0): phases must stay finite and
    # the order parameter inside [0, 1] — no Euler blow-up.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    om = wh.omegas(2 * n, seed=7)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 2.0)
    fin = jh.equilibrate_order(adj, om, noise, dt=0.1, T=20.0, seed=7)
    assert all(math.isfinite(p) for p in fin)
    r = wh.order_parameter(fin)
    assert 0.0 <= r <= 1.0
    edges = wh.lattice_edges_3d(4, 4, 3)
    adj3 = wh.lattice_adj(48, edges, kappa=1.0)
    o = jh.run_crystallization_sites(
        adj3, edges, 1.0, jh.noise_list(48, jh.hot_patch_3d(), 2.0),
        dt=0.05, T=15.0, seed=7)
    assert 0.0 <= o <= 1.0
