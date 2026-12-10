# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.5.0: the symmetric throat.

v0.1.0's central failure (W1/W2): the two-bridge throat never beats a
single bridge on transit or peak fidelity (both 0.222). Diagnosis: the
inject/read sites (A0/B0) sit ON the first bridge, so the direct path
is 1 hop and the second path (via the bridge at site 1) is 3 hops —
the direct bridge sets the peak before the second path arrives.

The symmetry fix: put the inject and read sites ON THE MIRROR AXIS
between two bridges placed as a mirror pair, so BOTH channels are
exactly equal length and arrive together. Axis site `axis` on each
ring; bridge site s pairs with (2*axis - s) mod n; the channel via
bridge s is 2*dist(axis, s) + 1 hops on both sides. Inject at the
axis on ring A, read at the axis on ring B.

The scored geometry is the minimal radius, axis = 1: bridges {0, 2},
two exactly-equal 3-hop channels — the symmetric version of the
v0.1.0 throat itself, on v0.1.0's fast timescale. Width 1 = the
single bridge at site 0, the exact "throat minus one channel"
control: same intact rings, same inject/read, one 3-hop channel —
so width 1 vs 2 differs ONLY by the second equal channel. Width 4
adds the next mirror pair {47, 3} (5-hop channels); width 8 adds
{46, 4} and {45, 5} (7- and 9-hop channels).

The antipodal geometry (axis = 12, bridges {0, 24}, 25-hop
channels) is kept as an EXPLORATORY arm: the calibration pilot
showed the kick's total phase is conserved and spreads over all
96 sites, so every width converges to the same long-time limit
1/96 and a peak-ratio claim is unpassable by construction there —
the throat's advantage at long range can only show in transit
time, and the twist's sign flip is a transient that diffusion
washes out before the conserved limit dominates. That pilot
finding is itself a result (see prereg_v0.5.0.md).

No cuts: unlike v0.1.0's surgery the rings stay intact and the
bridges are added as inter-ring edges. The cut is not the active
ingredient (the v0.1.0 diagnosis was path length and arrival time,
not the cut). A `cuts=True` exploratory variant keeps the
v0.1.0-style surgery (cut the within-ring edge (s, s+1) at each
bridge site) to check the headline ratio is robust to it.

Classical toy only. Stdlib only. Reuses wormhole.py (v0.1.0,
frozen) for dynamics. No scored function in wormhole.py,
junction_heat.py, independent_noise.py or detection.py is edited.
"""
import math

import wormhole as wh

AXIS = 1           # scored axis: inject A1, read B1 (mirror axis)
N_DEFAULT = 48


def mirror_pairs(n=48, axis=1):
    """Mirror pairs about `axis`, nearest first: pair k is
    (axis - 1 - k, axis + 1 + k) mod n. Each pair's two bridges are
    mirror images, so their channels from the axis are exactly
    equal length."""
    pairs = []
    for k in range(n // 2 - 1):
        pairs.append(((axis - 1 - k) % n, (axis + 1 + k) % n))
    return pairs


def bridge_sites(width, n=48, axis=1):
    """Bridge sites on one ring for a symmetric throat of `width`.

    width 1: [axis - 1]. width 2: the first mirror pair.
    width 4: the first two pairs. width 8: the first four pairs.
    Other widths raise.
    """
    if width == 1:
        return [(axis - 1) % n]
    if width in (2, 4, 8):
        out = []
        for pair in mirror_pairs(n, axis)[:width // 2]:
            out.extend(pair)
        return out
    raise ValueError("symmetric width must be 1, 2, 4 or 8, got %r"
                     % (width,))


def channel_length(site, n=48, axis=1):
    """Hops from the axis inject site to the axis read site via the
    bridge at `site`: dist(axis, site) hops on ring A, 1 bridge hop,
    dist(axis, site) hops on ring B."""
    d = min((site - axis) % n, (axis - site) % n)
    return 2 * d + 1


def build_symmetric_sites(n, sites, twist=False, kappa=1.0, cuts=False):
    """Two intact rings A (0..n-1) and B (n..2n-1) joined by a bridge
    at each site in `sites` (A_s - B_s). `twist=True` puts a pi phase
    offset on EVERY bridge (the symmetric repulsive throat).
    `cuts=True` additionally removes the within-ring edge (s, s+1)
    at each bridge site s on both rings (v0.1.0-style surgery,
    exploratory)."""
    adj = [[] for _ in range(2 * n)]

    def add(i, j, k, off=0.0):
        adj[i].append((j, k, off))
        adj[j].append((i, k, off))

    for a, b in wh.ring_edges(n):
        add(a, b, kappa)            # ring A
        add(a + n, b + n, kappa)    # ring B

    if cuts:
        def cut(ring_offset, s):
            i, j = ring_offset + s, ring_offset + (s + 1) % n
            adj[i] = [(x, k, o) for (x, k, o) in adj[i] if x != j]
            adj[j] = [(x, k, o) for (x, k, o) in adj[j] if x != i]
        for s in sites:
            cut(0, s)
            cut(n, s)

    off = math.pi if twist else 0.0
    for s in sites:
        add(s, n + s, kappa, off=off)
    return adj


def build_symmetric(n=48, width=2, twist=False, kappa=1.0, cuts=False,
                    axis=1):
    """Symmetric throat of `width` about `axis` (see bridge_sites)."""
    return build_symmetric_sites(n, bridge_sites(width, n, axis),
                                 twist=twist, kappa=kappa, cuts=cuts)


def symmetric_junction_sites(n=48, width=2, axis=1, sites=None):
    """Junction ("hot") sites for a symmetric throat: every bridge
    endpoint plus its two ring neighbours, on both rings. The v0.2.0
    junction pattern, translated to each bridge site."""
    if sites is None:
        sites = bridge_sites(width, n, axis)
    out = []
    for s in sites:
        for ds in (-1, 0, 1):
            out.append((s + ds) % n)
            out.append(n + ((s + ds) % n))
    return sorted(set(out))


def mirror_of(site, n=48, axis=1):
    """The mirror image of `site` under reflection about the axis:
    s -> (2*axis - s) mod n."""
    return (2 * axis - site) % n
