# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.5.0 (symmetric throat).
Deterministic, pytest. Stdlib only.
"""
import math

import wormhole as wh
import symmetric as sym

N = 48


def test_bridge_sites_widths():
    assert sym.bridge_sites(1) == [0]
    assert sym.bridge_sites(2) == [0, 2]
    assert sym.bridge_sites(4) == [0, 2, 47, 3]
    assert sym.bridge_sites(8) == [0, 2, 47, 3, 46, 4, 45, 5]


def test_bridge_sites_bad_width():
    for bad in (0, 3, 5, 16):
        try:
            sym.bridge_sites(bad)
        except ValueError:
            continue
        raise AssertionError("width %r should raise" % (bad,))


def test_mirror_pairs_are_mirrors_with_equal_channels():
    for w in (2, 4, 8):
        sites = sym.bridge_sites(w)
        assert len(sites) == w
        assert len(set(sites)) == w
        for s in sites:
            assert sym.mirror_of(s) in sites
            assert sym.mirror_of(sym.mirror_of(s)) == s
        # both bridges of each pair have the same channel length
        pairs = sym.mirror_pairs()[:w // 2]
        for (a, b) in pairs:
            assert sym.channel_length(a) == sym.channel_length(b)
        # pairs are added nearest-first: channel lengths non-decreasing
        lens = [sym.channel_length(a) for (a, _b) in pairs]
        assert lens == sorted(lens)


def test_channel_lengths_axis1():
    assert sym.channel_length(0) == 3
    assert sym.channel_length(2) == 3
    assert sym.channel_length(47) == 5
    assert sym.channel_length(3) == 5
    assert sym.channel_length(46) == 7


def test_build_symmetric_connected():
    for w in (1, 2, 4, 8):
        assert wh.is_connected(sym.build_symmetric(N, width=w))
        assert wh.is_connected(sym.build_symmetric(N, width=w,
                                                   twist=True))
    assert wh.is_connected(sym.build_symmetric_sites(N, [0, 24]))


def test_cuts_disconnect_the_inject_read_pocket():
    """Cuts at (0,1) and (2,3) on both rings isolate the 4-node
    pocket {A1, A2, B1, B2} holding the inject/read sites: all four
    of its external ring edges are cut, and the only bridges touch
    A0/A2 and B0/B2. The pocket is a separate component, so the
    kick's phase is conserved inside it (peak -> 1/4). This is the
    mechanism behind the pilot's w2+cuts peak of 0.25."""
    adj = sym.build_symmetric(N, width=2, cuts=True)
    assert not wh.is_connected(adj)
    seen = {1}
    stack = [1]
    while stack:
        i = stack.pop()
        for (j, _k, _o) in adj[i]:
            if j not in seen:
                seen.add(j)
                stack.append(j)
    assert seen == {1, 2, 49, 50}


def test_twist_offsets_all_bridges():
    adj = sym.build_symmetric(N, width=4, twist=True)
    for s in sym.bridge_sites(4):
        offs = [o for (j, _k, o) in adj[s] if j == N + s]
        assert offs == [math.pi]
        offs_b = [o for (j, _k, o) in adj[N + s] if j == s]
        assert offs_b == [math.pi]
    adj0 = sym.build_symmetric(N, width=4, twist=False)
    for s in sym.bridge_sites(4):
        offs = [o for (j, _k, o) in adj0[s] if j == N + s]
        assert offs == [0.0]


def test_cuts_remove_ring_edges_at_bridge_sites():
    adj = sym.build_symmetric(N, width=2, cuts=True)
    # cut (0,1) and (2,3) on ring A, (48,49) and (50,51) on ring B
    for (i, j) in ((0, 1), (2, 3), (48, 49), (50, 51)):
        assert all(x != j for (x, _k, _o) in adj[i])
        assert all(x != i for (x, _k, _o) in adj[j])
    # neighbouring ring edges survive: (1,2) on A, (49,50) on B
    assert any(x == 2 for (x, _k, _o) in adj[1])
    assert any(x == 50 for (x, _k, _o) in adj[49])
    # bridges survive the cuts
    for s in (0, 2):
        assert any(x == N + s for (x, _k, _o) in adj[s])


def test_junction_sites_cover_bridges_and_neighbours():
    sites = sym.symmetric_junction_sites(N, width=2)
    for s in (0, 2):
        for ds in (-1, 0, 1):
            assert (s + ds) % N in sites
            assert N + ((s + ds) % N) in sites
    # symmetric across the two rings
    assert sorted(x % N for x in sites if x >= N) == \
        sorted(x for x in sites if x < N)


def test_kick_response_deterministic():
    adj = sym.build_symmetric(N, width=2)
    om = wh.omegas(2 * N, seed=0)
    t1, d1 = wh.kick_response(adj, om, inject=1, read=49, kick=1.0,
                              dt=0.05, T=2.0, seed=0)
    t2, d2 = wh.kick_response(adj, om, inject=1, read=49, kick=1.0,
                              dt=0.05, T=2.0, seed=0)
    assert t1 == t2
    assert d1 == d2


def test_symmetric_throat_beats_single_bridge_pilot_seeds():
    """Headline guard (pilot seeds 100-101, prereg pilot B/C):
    peak(w2) / peak(w1) = 1.689, transit ratio 0.667."""
    peaks = {}
    for w in (1, 2):
        adj = sym.build_symmetric(N, width=w)
        vals = []
        for s in (100, 101):
            om = wh.omegas(2 * N, seed=s)
            _t, dev = wh.kick_response(adj, om, inject=1, read=49,
                                       kick=1.0, dt=0.05, T=20.0,
                                       seed=s)
            vals.append(max(abs(d) for d in dev))
        peaks[w] = sum(vals) / len(vals)
    assert peaks[2] >= 1.5 * peaks[1]
    assert peaks[1] > 0.0


def test_antipodal_sites():
    adj = sym.build_symmetric_sites(N, [0, 24])
    assert any(x == N for (x, _k, _o) in adj[0])
    assert any(x == N + 24 for (x, _k, _o) in adj[24])
    assert sym.channel_length(0, n=48, axis=12) == 25
    assert sym.channel_length(24, n=48, axis=12) == 25
