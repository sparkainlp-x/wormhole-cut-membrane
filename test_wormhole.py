# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane. Stdlib + pytest. Deterministic."""
import math

import wormhole as wh


def test_ring_locks():
    n = 12
    adj = wh.build_single_ring(n, kappa=1.0)
    om = wh.omegas(n, seed=1)
    traj = wh.run_trajectory(adj, om, steps=200, dt=0.1, seed=1)
    assert wh.order_parameter(traj[-1]) > 0.95


def test_kick_reaches_neighbour():
    n = 12
    adj = wh.build_single_ring(n, kappa=1.0)
    om = wh.omegas(n, seed=2)
    _t, dev = wh.kick_response(adj, om, inject=0, read=1, dt=0.05, T=5.0,
                               seed=2)
    assert max(abs(d) for d in dev) > 0.05


def test_throat_is_one_component_and_uncut_is_two():
    n = 8
    assert wh.is_connected(wh.build_two_ring(n, "throat"))
    assert not wh.is_connected(wh.build_two_ring(n, "uncut"))
    assert wh.is_connected(wh.build_two_ring(n, "single"))


def test_twisted_bridge_flips_sign():
    # Pilot of the W4 mechanism on a small ring: the twisted bridge must
    # drive the read site in the opposite direction to the normal bridge.
    n = 12
    om = wh.omegas(2 * n, seed=3)
    _t, dev_n = wh.kick_response(wh.build_two_ring(n, "single_twist"),
                                 om, inject=0, read=n, dt=0.05, T=10.0,
                                 seed=3)
    _t, dev_p = wh.kick_response(wh.build_two_ring(n, "single"),
                                 om, inject=0, read=n, dt=0.05, T=10.0,
                                 seed=3)
    assert wh.signed_fidelity(dev_p) > 0.0
    assert wh.signed_fidelity(dev_n) < 0.0


def test_quantize_error_bound():
    for p in [0.5, -1.2, 2.9, -2.9]:
        q = wh.quantize([p], 3)[0]
        assert abs(wh.wrap(q - p)) <= math.pi / 8 + 1e-9


def test_observer_estimate_in_range():
    phases = wh.mixed_state(48, 0.5, seed=4)
    rng = __import__("random").Random(0)
    obs1 = wh.observe(phases, list(range(48)), 3, 0.05, rng)
    obs2 = wh.observe(phases, list(range(24)), 12, 0.02, rng)
    pooled = dict(obs1)
    pooled.update(obs2)
    for est in (wh.estimate_d_from_obs(obs1, 48),
                wh.estimate_d_from_obs(obs2, 48),
                wh.estimate_d_from_obs(pooled, 48)):
        assert 0.0 <= est <= 1.0
    assert len(pooled) == 48


def test_crystallization_order_extremes():
    edges = wh.lattice_edges_2d(4, 4)
    adj = wh.lattice_adj(16, edges, kappa=1.0)
    o_quiet = wh.run_crystallization(adj, edges, 1.0, 0.0, seed=5)
    o_noisy = wh.run_crystallization(adj, edges, 1.0, 3.0, seed=5)
    assert o_quiet > 0.9
    assert o_noisy < 0.3


def test_determinism():
    n = 8
    adj = wh.build_single_ring(n, kappa=1.0)
    om = wh.omegas(n, seed=6)
    a = wh.run_trajectory(adj, om, steps=50, dt=0.1, seed=6)
    b = wh.run_trajectory(adj, om, steps=50, dt=0.1, seed=6)
    assert a == b


def test_sigma_star_interpolation():
    assert abs(wh.sigma_star([0.0, 1.0, 2.0], [0.9, 0.5, 0.1]) - 1.0) < 1e-9
    assert wh.sigma_star([0.0, 1.0], [0.9, 0.8]) is None
