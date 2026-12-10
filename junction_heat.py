# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.2.0: heating junction.

Localized phase noise ("heat") applied at the throat junction — the
bridge sites and their immediate neighbours — versus uniform heat and
heat far from the junction. Classical toy only. Stdlib only.

Reuses wormhole.py (v0.1.0, frozen) for graphs, dynamics, observers.
"""
import math
import random

import wormhole as wh

TWO_PI = 2.0 * math.pi


# ----------------------------------------------------------------------
# Site sets (frozen in prereg_v0.2.0.md).
# Ring A = sites 0..n-1, ring B = sites n..2n-1.
# ----------------------------------------------------------------------

def junction_sites(n=48):
    """8 sites: bridge endpoints {A0, B0, A1, B1} + ring neighbours."""
    return [0, 1, 2, n - 1, n, n + 1, n + 2, 2 * n - 1]


def bridge1_sites(n=48):
    """4 sites: the A0-B0 bridge neighbourhood."""
    return [0, n - 1, n, 2 * n - 1]


def far_sites(n=48):
    """8 sites: the junction pattern translated by +24 per ring."""
    return [(23 + k) % n for k in (0, 1, 2, 3)] + \
           [n + ((23 + k) % n) for k in (0, 1, 2, 3)]


def hot_patch_2d():
    """8 sites of the 6x8 lattice: x in {0,1}, y in {0,1,2,3}."""
    ny = 8
    return [x * ny + y for x in (0, 1) for y in (0, 1, 2, 3)]


def hot_patch_3d():
    """8 sites of the 4x4x3 lattice: x in {0,1}, y in {0,1}, z in {0,1}."""
    ny, nz = 4, 3
    return [(x * ny + y) * nz + z
            for x in (0, 1) for y in (0, 1) for z in (0, 1)]


def noise_list(n_total, hot, sigma, base=0.0):
    """Per-site sigma list: `base` everywhere, `sigma` on `hot` sites."""
    out = [base] * n_total
    for i in hot:
        out[i] = sigma
    return out


def noise_list_max(base_list, hot, sigma):
    """Per-site sigma = max(background, sigma) on hot sites."""
    out = list(base_list)
    for i in hot:
        out[i] = max(out[i], sigma)
    return out


# ----------------------------------------------------------------------
# Noisy kick: twin runs sharing the SAME noise path (common random
# numbers). Both runs use the same seed, so run_trajectory draws the
# identical gauss sequence in both; the deviation is the kick's effect
# propagating through a noisy medium.
# ----------------------------------------------------------------------

def kick_response_noisy(adj, omega, inject, read, kick=1.0, dt=0.05,
                        T=20.0, seed=0, noise=None, window=3.0):
    """Returns dict with windowed peak/signed fidelity, transit times
    (within the window, else None), and the late-window diagnostic
    max |dev| over (window, T]."""
    steps = int(T / dt)
    n = len(adj)
    init = [0.0] * n
    base = wh.run_trajectory(adj, omega, steps, dt, noise, seed, init=init)
    kicked_init = list(init)
    kicked_init[inject] += kick
    kick_traj = wh.run_trajectory(adj, omega, steps, dt, noise, seed,
                                  init=kicked_init)
    dev = [wh.wrap(kick_traj[t][read] - base[t][read])
           for t in range(steps + 1)]
    times = [t * dt for t in range(steps + 1)]
    wsteps = int(window / dt)
    win_dev = dev[:wsteps + 1]
    if kick == 0.0:
        peak = signed = late_max = 0.0
    else:
        peak = max(abs(d) for d in win_dev) / kick
        signed = max(win_dev, key=lambda d: abs(d)) / kick
        late_max = (max(abs(d) for d in dev[wsteps + 1:]) / kick
                    if len(dev) > wsteps + 1 else 0.0)
    return {
        "transit_0.05": wh.transit_time(times[:wsteps + 1], win_dev, 0.05),
        "transit_0.10": wh.transit_time(times[:wsteps + 1], win_dev, 0.10),
        "peak": peak,
        "signed": signed,
        "late_max": late_max,
    }


# ----------------------------------------------------------------------
# Crystallization with per-site noise.
# ----------------------------------------------------------------------

def run_crystallization_sites(adj, edges, kappa, noise, dt=0.05, T=15.0,
                              seed=0):
    """Equilibrate from random phases at per-site noise; return the mean
    crystallization order over the last quarter of the run."""
    steps = int(T / dt)
    omega = [0.0] * len(adj)
    traj = wh.run_trajectory(adj, omega, steps, dt, noise, seed)
    tail = traj[3 * steps // 4:]
    return sum(wh.crystallization_order(p, edges) for p in tail) / len(tail)


def equilibrate_order(adj, omega, noise, dt=0.1, T=20.0, seed=0):
    """Equilibrate from random init; return final phases."""
    steps = int(T / dt)
    traj = wh.run_trajectory(adj, omega, steps, dt, noise, seed)
    return traj[-1]
