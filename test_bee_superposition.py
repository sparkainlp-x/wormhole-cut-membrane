# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.6.0 (bee superposition).

Structural and replication tests: the interference curve is exact
in the linear regime, the twist builder puts pi on exactly one
bridge, the two-site detection path reproduces the one-site path
when the second kick is zero, and the single-kick peak at A1
replicates the v0.5.0 published value 0.0694.
"""
import math

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import detection as det
import bee_superposition as bee

N = 48
SEEDS = list(range(6))


def mean(xs):
    return sum(xs) / len(xs)


def test_superposed_kicks_cos():
    inj, k = bee.superposed_kicks(0.0)
    assert inj == [0, 2] and k == [1.0, 1.0]
    _i, k = bee.superposed_kicks(math.pi)
    assert k == [1.0, -1.0]
    _i, k = bee.superposed_kicks(math.pi / 2)
    assert abs(k[1]) < 1e-15
    _i, k = bee.superposed_kicks(2 * math.pi)
    assert abs(k[0] - 1.0) < 1e-15 and abs(k[1] - 1.0) < 1e-15


def test_throat_edges():
    edges = bee.throat_edges(N)
    assert len(edges) == 98
    assert (0, 48) in edges and (2, 50) in edges
    assert len(set(edges)) == 98


def test_one_bridge_twist_builder():
    adj = bee.build_one_bridge_twist(N, twisted_site=2)
    base = sym.build_symmetric(N, width=2)
    # Ring edges identical to the straight throat.
    for i in range(2 * N):
        ring = [(j, k) for (j, k, o) in adj[i] if abs(o) < 1e-12]
        ring_b = [(j, k) for (j, k, o) in base[i] if abs(o) < 1e-12]
        assert sorted(ring) == sorted(ring_b) or i in (2, 50)
    pi_edges = []
    for i in range(2 * N):
        for (j, k, o) in adj[i]:
            if abs(abs(o) - math.pi) < 1e-12:
                pi_edges.append((i, j))
    # Exactly one undirected bridge carries pi (stored both ways).
    assert sorted(pi_edges) == [(2, 50), (50, 2)]
    # The other bridge is straight.
    offs = [o for (j, k, o) in adj[0] if j == 48]
    assert offs == [0.0]


def test_two_site_dev_reproduces_one_site():
    adj = sym.build_symmetric(N, width=2)
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        t1, d1 = bee.two_site_dev(adj, om, [0], [1.0], 49, seed=s)
        _t2, d2 = wh.kick_response(adj, om, inject=0, read=49,
                                   kick=1.0, dt=0.05, T=20.0, seed=s)
        assert len(d1) == len(d2)
        assert max(abs(a - b) for a, b in zip(d1, d2)) < 1e-12


def test_interference_curve_noiseless():
    """Delta = 0 doubles the single kick; Delta = pi cancels;
    Delta = pi/2 is the single kick; Delta = 2pi returns."""
    adj = sym.build_symmetric(N, width=2)
    peaks = {}
    for label, delta in (("d0", 0.0), ("d_pi2", math.pi / 2),
                         ("d_pi", math.pi), ("d_2pi", 2 * math.pi)):
        inj, k = bee.superposed_kicks(delta)
        vals = []
        for s in SEEDS:
            om = wh.omegas(2 * N, seed=s)
            _t, dev = bee.two_site_dev(adj, om, inj, k, 49, seed=s)
            vals.append(max(abs(d) for d in dev))
        peaks[label] = mean(vals)
    single = []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        _t, dev = bee.two_site_dev(adj, om, [0], [1.0], 49, seed=s)
        single.append(max(abs(d) for d in dev))
    single = mean(single)
    assert 0.14 < peaks["d0"] < 0.15
    assert abs(peaks["d0"] / single - 2.0) < 0.01
    assert abs(peaks["d_pi2"] / single - 1.0) < 0.01
    assert peaks["d_pi"] < 0.001
    assert abs(peaks["d_2pi"] / peaks["d0"] - 1.0) < 0.01


def test_single_a1_replicates_v050():
    """Single kick at A1 on the symmetric throat: v0.5.0 scored
    peak 0.0694 on seeds 0-5. The module must reproduce it."""
    adj = sym.build_symmetric(N, width=2)
    vals = []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        _t, dev = bee.two_site_dev(adj, om, [1], [1.0], 49, seed=s)
        vals.append(max(abs(d) for d in dev))
    assert abs(mean(vals) - 0.0694) < 1e-4


def test_order_dip_counts_kicks_at_t0():
    """At t = 0 the kicked init flips exactly 6 edges (double) and
    3 edges (single) out of 98: Delta-order = -6/98 and -3/98."""
    adj = sym.build_symmetric(N, width=2)
    edges = bee.throat_edges(N)
    om = [0.0] * (2 * N)
    for inj, k, expect in (([0, 2], [1.0, 1.0], -6 / 98),
                           ([0, 2], [1.0, -1.0], -6 / 98),
                           ([0], [1.0], -3 / 98)):
        times, dord = bee.order_deviation_traj(adj, om, inj, k,
                                               edges, seed=0)
        assert abs(dord[0] - expect) < 1e-12


def test_detection_2site_reproduces_1site():
    """With the second kick zero, the two-site detection path must
    reproduce det.per_seed_plateaus exactly (same seeds, same
    junction noise list, same offsets)."""
    adj = sym.build_symmetric(N, width=2)
    sites = sym.symmetric_junction_sites(N, width=2)
    noise = jh.noise_list(2 * N, sites, 0.5)
    seeds = list(range(40000, 40006))
    sig1 = det.per_seed_plateaus(adj, 0, 49, 1.0, 0.05, 6.0, seeds,
                                 noise, omega_offset=det.OMEGA_OFFSET,
                                 t0=2.0, t1=5.0)
    nul1 = det.per_seed_plateaus(adj, 0, 49, 0.0, 0.05, 6.0, seeds,
                                 noise, omega_offset=det.OMEGA_OFFSET,
                                 t0=2.0, t1=5.0)
    sig2, nul2 = bee.per_seed_plateaus_2site(adj, [0, 2], [1.0, 0.0],
                                             49, seeds, noise=noise)
    assert max(abs(a - b) for a, b in zip(sig1, sig2)) < 1e-12
    assert max(abs(a - b) for a, b in zip(nul1, nul2)) < 1e-12
