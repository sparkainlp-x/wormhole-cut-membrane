# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Bee superposition injection into the symmetric wormhole (v0.6.0).

The bee superposition is a CLASSICAL mixture of two wirings: two
paths through the geometry contribute amplitudes that interfere.
Here the two paths are the two equal 3-hop channels of the v0.5.0
symmetric throat (bridges {0, 2}, axis 1), and the injection is
two simultaneous kicks at the mirror bridge sites A0 = 0 and
A2 = 2 with a relative phase offset Delta:

    kick(A0) = +1.0 rad,  kick(A2) = +cos(Delta) * 1.0 rad.

Delta = 0: constructive (both waves in phase, add).
Delta = pi: destructive (the geometric-interference minimum).
Delta = pi/2, 3pi/2: the second kick vanishes (single kick at A0).
Delta = 2pi: return to constructive (phase wrap).

The crystallize observable is the frozen one (v0.1.0): order =
fraction of edges with wrapped |dphi| <= 0.3 rad.

Classical toy only. "Bee superposition", "wormhole", "symmetry",
"crystallize" are model metaphors. No claims about real bees,
real microtubules, real quantum superposition, real wormholes,
spacetime, gravity, quantum mechanics, brains, or living systems.
"""

import math

import wormhole as wh
import symmetric as sym
import independent_noise as ino


def superposed_kicks(delta, kick=1.0):
    """(injects, kicks) for a two-kick injection with phase Delta."""
    return [0, 2], [kick, kick * math.cos(delta)]


def build_one_bridge_twist(n, twisted_site, width=2, axis=1, kappa=1.0):
    """Symmetric throat with a pi offset on ONE bridge coupling.

    Bridges are (axis - 1, axis - 1 + n) and (axis + 1, axis + 1 +
    n). Only the bridge through `twisted_site` carries the pi
    offset; the other bridge is straight. A pi offset on a
    coupling is a repulsive bridge (kappa * sin(dphi + pi) =
    -kappa * sin(dphi)); it drives the read site, it does not
    rotate the transmitted wave's phase (see prereg v0.6.0).
    """
    a = sym.build_symmetric(n, width=width, axis=axis)
    a = [list(lst) for lst in a]
    b0 = axis - 1
    b1 = axis + 1
    for site in (b0, b1):
        off = math.pi if site == twisted_site else 0.0
        i, j = site, site + n
        a[i] = [(jj, kk, off) if jj == j else (jj, kk, oo)
                for (jj, kk, oo) in a[i]]
        a[j] = [(ii, kk, off) if ii == i else (ii, kk, oo)
                for (ii, kk, oo) in a[j]]
    return [tuple(lst) for lst in a]


def throat_edges(n, width=2, axis=1):
    """All edges of the two-ring graph: 2*n ring edges + 2 bridges."""
    edges = wh.ring_edges(n)
    edges += [(i + n, ((i + 1) % n) + n) for i in range(n)]
    edges += [(axis - 1, axis - 1 + n), (axis + 1, axis + 1 + n)]
    return edges


def order_of(phases, edges, thr=0.3):
    """Fraction of edges with wrapped |dphi| <= thr."""
    good = 0
    for (i, j) in edges:
        if abs(wh.wrap(phases[j] - phases[i])) <= thr:
            good += 1
    return good / len(edges)


def order_deviation_traj(adj, omega, injects, kicks, edges, dt=0.05,
                         T=20.0, seed=0, noise=0.0, init=None,
                         thr=0.3):
    """Delta-order(t) = order(kicked) - order(unkicked), twin runs.

    Common noise: the same noise seed drives both runs, so the
    difference isolates the kick's defect. Returns (times, dord).
    """
    steps = int(T / dt)
    n = len(adj)
    if init is None:
        init = [0.0] * n
    base = wh.run_trajectory(adj, omega, steps, dt, noise, seed,
                             init=init)
    ki = list(init)
    for inj, k in zip(injects, kicks):
        ki[inj] += k
    kt = wh.run_trajectory(adj, omega, steps, dt, noise, seed,
                           init=ki)
    dord = [order_of(kt[t], edges, thr)
            - order_of(base[t], edges, thr) for t in range(steps + 1)]
    return [t * dt for t in range(steps + 1)], dord


def min_dorder(times, dord, t0=0.0, t1=5.0):
    """Minimum Delta-order over the window [t0, t1]."""
    seg = [d for d, t in zip(dord, times) if t0 <= t <= t1]
    return min(seg)


def dev_at(times, dev, t):
    i = min(range(len(times)), key=lambda k: abs(times[k] - t))
    return dev[i]


def two_site_dev(adj, omega, injects, kicks, read, dt=0.05, T=20.0,
                 seed=0):
    """Read-site deviation trajectory for a two-kick injection.

    Twin runs (kicked vs unkicked, same omega and seed) from the
    zero init, exactly as in wormhole.kick_pair_dev, generalised
    to two inject sites.
    """
    steps = int(T / dt)
    n = len(adj)
    init = [0.0] * n
    base = wh.run_trajectory(adj, omega, steps, dt, 0.0, seed,
                             init=init)
    ki = list(init)
    for inj, k in zip(injects, kicks):
        ki[inj] += k
    kt = wh.run_trajectory(adj, omega, steps, dt, 0.0, seed, init=ki)
    return [t * dt for t in range(steps + 1)], \
        [wh.wrap(kt[t][read] - base[t][read]) for t in range(steps + 1)]


def kick_pair_dev_2site(adj, injects, kicks, read, dt=0.05,
                        T=6.0, base_seed=0, omega_offset=777777,
                        noise_offset=10000, noise=None):
    """One independent-noise twin pair for a two-kick injection.

    Same design as independent_noise.kick_pair_dev (v0.4.0 fix):
    base noise seed s, kicked noise seed s + noise_offset, omega
    seed s + omega_offset, so the omega and the base-run noise do
    not share a seed. `noise` is the per-site sigma list (e.g.
    junction_heat.noise_list) or a scalar. Returns (sig_plateau,
    null_plateau), plateau = mean dev over t in [2, 5] (the
    v0.5.0 window).
    """
    n = len(adj)
    steps = int(T / dt)
    om = wh.omegas(n, seed=base_seed + omega_offset)
    init = [0.0] * n
    base = wh.run_trajectory(adj, om, steps, dt, noise, base_seed,
                             init=init)
    ki = list(init)
    for inj, k in zip(injects, kicks):
        ki[inj] += k
    kt = wh.run_trajectory(adj, om, steps, dt, noise,
                           base_seed + noise_offset, init=ki)
    sig = [wh.wrap(kt[t][read] - base[t][read])
           for t in range(steps + 1)]
    times = [t * dt for t in range(steps + 1)]
    return (ino.plateau_mean(sig, times, 2.0, 5.0),
            _null_plateau(adj, om, read, dt, T, base_seed,
                          noise_offset, noise))


def _null_plateau(adj, om, read, dt, T, base_seed, noise_offset,
                  noise):
    """Kick=0 null plateau: same two noise seeds, no kick."""
    n = len(adj)
    steps = int(T / dt)
    init = [0.0] * n
    base = wh.run_trajectory(adj, om, steps, dt, noise, base_seed,
                             init=init)
    kt = wh.run_trajectory(adj, om, steps, dt, noise,
                           base_seed + noise_offset, init=init)
    dev = [wh.wrap(kt[t][read] - base[t][read])
           for t in range(steps + 1)]
    times = [t * dt for t in range(steps + 1)]
    return ino.plateau_mean(dev, times, 2.0, 5.0)


def per_seed_plateaus_2site(adj, injects, kicks, read, seeds,
                            dt=0.05, T=6.0, omega_offset=777777,
                            noise_offset=10000, noise=None):
    """Per-seed (sig, null) plateaus for a two-kick injection."""
    sig = []
    nul = []
    for s in seeds:
        pv, nv = kick_pair_dev_2site(adj, injects, kicks, read,
                                     dt=dt, T=T,
                                     base_seed=s,
                                     omega_offset=omega_offset,
                                     noise_offset=noise_offset,
                                     noise=noise)
        sig.append(pv)
        nul.append(nv)
    return sig, nul
