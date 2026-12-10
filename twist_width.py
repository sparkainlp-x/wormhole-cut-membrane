# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.11.0: throat-width sweep at the twist.

The one-bridge twist (v0.6.0) is the arc's strongest amplifier:
a pi offset on ONE bridge coupling flips the kick's sign AND
amplifies it 7.22x at width 2, with per-seed peaks bimodal — four
seeds saturate at ~1.405, two stay small. v0.10.0's Pilot B swept
the twist over widths 1/2/4/8 and found the saturation ceiling
moves (1.405 -> 1.027 -> 0.992) and the w=1 twist amplifies ~25x
and detects cheapest in an S=64 pilot (S_needed 154 vs 993 / 1064
/ 457) — but that pilot also found a construction BUG: at width 1
it twisted site 2, which is NOT a bridge at width 1, so the w=1
"twist" arm was actually straight. The fixed convention (verified
in v0.10.0 V3): twist site 0 at width 1, site 2 at widths 2/4/8.

This module generalizes bee.build_one_bridge_twist (which only
handles width 2 with hardcoded sites) to any symmetric width,
with the twisted site GUARDED: it must be a real bridge site at
that width, or the builder raises. The v0.10.0 bug is
unbuildable here by construction.

Classical toy only. "Wormhole", "twist" are model metaphors. No
claims about real wormholes, spacetime, gravity, quantum
mechanics, brains, or living systems. Stdlib only. Reuses
wormhole.py (v0.1.0, frozen) and symmetric.py (v0.5.0, frozen)
for dynamics and bridge geometry. No scored function in those
modules is edited.
"""
import math

import wormhole as wh
import symmetric as sym


def twist_site_for_width(width):
    """The twisted bridge site at a given symmetric throat width.

    Width 1 has a single bridge, at site 0 (the axis-1 site).
    Widths 2/4/8 all contain bridge site 2 (the axis+1 site), the
    same site v0.6.0 twisted at width 2. Any other choice would
    change which channel carries the twist; this convention keeps
    the twisted channel fixed across widths.
    """
    if width == 1:
        return 0
    if width in (2, 4, 8):
        return 2
    raise ValueError("symmetric width must be 1, 2, 4 or 8, got %r"
                     % (width,))


def build_one_bridge_twist_width(n=48, width=2, twisted_site=None,
                                 axis=1, kappa=1.0):
    """Symmetric throat of `width` with a pi offset on ONE bridge.

    `twisted_site` defaults to twist_site_for_width(width). The
    site MUST be a bridge site of the width-w throat (checked —
    twisting a non-bridge site silently builds a straight throat,
    the v0.10.0 pilot bug). All other bridges are straight.
    """
    if twisted_site is None:
        twisted_site = twist_site_for_width(width)
    sites = sym.bridge_sites(width, n, axis)
    if twisted_site not in sites:
        raise ValueError(
            "twisted site %r is not a bridge at width %r "
            "(bridges: %r) — refusing to build a straight throat "
            "labelled as a twist" % (twisted_site, width, sites))
    adj = [[] for _ in range(2 * n)]

    def add(i, j, k, off=0.0):
        adj[i].append((j, k, off))
        adj[j].append((i, k, off))

    for a, b in wh.ring_edges(n):
        add(a, b, kappa)            # ring A
        add(a + n, b + n, kappa)    # ring B
    for s in sites:
        off = math.pi if s == twisted_site else 0.0
        add(s, n + s, kappa, off=off)
    return adj


def bridge_offset(adj, site, n=48):
    """The phase offset on the bridge edge (site, site+n)."""
    for (j, _k, off) in adj[site]:
        if j == site + n:
            return off
    raise ValueError("no bridge edge at site %r" % (site,))


def ceiling(peaks, threshold=0.9):
    """Saturation ceiling: MEDIAN of per-seed peaks above `threshold`.

    The twist's per-seed peaks are bimodal — saturating seeds
    cluster tightly at a ceiling value, small seeds stay ~0.2-0.35.
    The ceiling is the median of the saturating cluster: the
    median (not the mean) is robust to a single intermediate
    value landing just above the threshold. Returns None when
    fewer than 2 seeds exceed the threshold: no cluster exists
    (the width-1 pilot case, where peaks spread 0.31-2.27 with
    no two seeds agreeing).
    """
    sat = sorted(p for p in peaks if p > threshold)
    if len(sat) < 2:
        return None
    m = len(sat) // 2
    if len(sat) % 2 == 1:
        return sat[m]
    return (sat[m - 1] + sat[m]) / 2.0


def amplification(twist_peaks, straight_peaks):
    """Mean twist peak / mean straight peak (the v0.6.0 ratio)."""
    mt = sum(twist_peaks) / len(twist_peaks)
    ms = sum(straight_peaks) / len(straight_peaks)
    return mt / ms
