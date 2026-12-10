# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.11.0 (twist_width.py).

Covers the v0.10.0 pilot bug (twisting a non-bridge site must
raise), the builder's offsets, the width-2 regression against
the v0.6.0 builder, and the ceiling / amplification helpers.
"""
import math

import pytest

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import twist_width as tw

N = 48


def test_twist_site_for_width():
    assert tw.twist_site_for_width(1) == 0
    for w in (2, 4, 8):
        assert tw.twist_site_for_width(w) == 2
    with pytest.raises(ValueError):
        tw.twist_site_for_width(3)


def test_twisted_site_is_a_bridge_and_offsets():
    for w in (1, 2, 4, 8):
        adj = tw.build_one_bridge_twist_width(N, width=w)
        site = tw.twist_site_for_width(w)
        assert site in sym.bridge_sites(w, N, 1)
        assert tw.bridge_offset(adj, site) == math.pi
        for s in sym.bridge_sites(w, N, 1):
            if s != site:
                assert tw.bridge_offset(adj, s) == 0.0


def test_width1_site2_raises_the_v0100_bug():
    # v0.10.0's pilot twisted site 2 at width 1, which is not a
    # bridge there, and silently built a straight throat. That
    # construction must be unbuildable here.
    with pytest.raises(ValueError):
        tw.build_one_bridge_twist_width(N, width=1, twisted_site=2)


def test_width2_graph_matches_v060_builder():
    a_old = bee.build_one_bridge_twist(N, twisted_site=2)
    a_new = tw.build_one_bridge_twist_width(N, width=2,
                                            twisted_site=2)
    assert [sorted(x) for x in a_old] == [sorted(x) for x in a_new]


def test_ceiling():
    assert tw.ceiling([1.404, 0.341, 1.405]) == pytest.approx(1.4045)
    assert tw.ceiling([1.027, 0.260, 1.027]) == pytest.approx(1.027)
    assert tw.ceiling([0.992, 0.249, 0.992]) == pytest.approx(0.992)
    # Width-1 pilot case: only one seed above threshold -> None.
    assert tw.ceiling([0.478, 2.273, 0.311]) is None
    # Median is robust to one intermediate value in the cluster.
    assert tw.ceiling([1.027, 1.027, 1.027, 0.95]) == \
        pytest.approx(1.027)
    assert tw.ceiling([0.3, 0.4]) is None


def test_amplification():
    assert tw.amplification([1.404, 0.341, 1.405],
                            [0.0694, 0.0694, 0.0694]) == \
        pytest.approx(15.14, rel=1e-2)


def test_twist_peak_regression_width2_seed0():
    # v0.6.0 scored peak on seed 0 (and the v0.10.0 pilot): 1.404.
    adj = tw.build_one_bridge_twist_width(N, width=2)
    om = wh.omegas(2 * N, seed=0)
    _t, dev = bee.two_site_dev(adj, om, [1], [1.0], 49,
                               dt=0.05, T=20.0, seed=0)
    assert max(abs(d) for d in dev) == pytest.approx(1.4039, abs=1e-3)
