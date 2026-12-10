# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.9.0: sound crystallization patterns.

The sound failed as a global drive (v0.7.0: peak 1.002, order
+0.007, S_needed 192 vs 193; v0.8.0: D variance 0.1%). This
version asks the SPATIAL question: does sound shape WHERE
and HOW the membrane crystallizes -- a pattern, not an
average?

The pattern is the spatial order field of the frozen
crystallize observable (order = fraction of the 98 graph
edges with wrapped |dphi| <= 0.3 rad): which edges are
ordered, as a function of graph distance from the throat.
The pilots found the pattern is real and its sign is
surprising: undriven, the throat-near region is LESS
ordered than far (the bridges couple two detuned rings, so
the two tones fight at the throat) -- the throat is a
frustration zone. The resonant (beat) drive heals that
frustration locally (near order +0.040, far +0.003). The
phase-gated transmission arm (the v0.7.0/v0.8.0 follow-on)
kicks at the beat's peak phase vs its trough phase.

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units -- NOT real acoustic sound.
"Crystallization" = order formation in the Kuramoto graph
-- NOT real crystal growth. No claims about real hearing,
real brains, healing, consciousness, or self-awareness.
D is geometric overlap. No Phi. Stdlib only. Reuses
wormhole.py (v0.1.0, frozen), symmetric.py (v0.5.0),
bee_superposition.py (v0.6.0) and sound.py (v0.7.0). No
scored function in those modules is edited.
"""
import math
import random

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import sound as snd

N_DEFAULT = 48
AXIS = 1


def throat_edge_sets(n=N_DEFAULT, axis=AXIS):
    """(near, mid, far) edge index lists for the symmetric
    throat, by BFS graph distance from the bridge sites
    {axis-1, axis+1} on both rings: near <= 2 hops, far >= 10
    hops, mid the rest. Edge list is bee.throat_edges(n)."""
    adj = sym.build_symmetric(n, width=2, axis=axis)
    sources = [axis - 1, axis + 1, n + axis - 1, n + axis + 1]
    dist = {s: 0 for s in sources}
    frontier = list(sources)
    while frontier:
        nxt = []
        for i in frontier:
            for (j, _k, _o) in adj[i]:
                if j not in dist:
                    dist[j] = dist[i] + 1
                    nxt.append(j)
        frontier = nxt
    edges = bee.throat_edges(n)
    near, mid, far = [], [], []
    for idx, (i, j) in enumerate(edges):
        de = min(dist[i], dist[j])
        if de <= 2:
            near.append(idx)
        elif de >= 10:
            far.append(idx)
        else:
            mid.append(idx)
    return near, mid, far


def mirror_site(i, n=N_DEFAULT, axis=AXIS):
    """Mirror about `axis`: ring A s -> (2*axis - s) mod n;
    ring B  n + s -> n + ((2*axis - s) mod n)."""
    if i < n:
        return (2 * axis - i) % n
    return n + ((2 * axis - (i - n)) % n)


def mirror_edge_index(n=N_DEFAULT, axis=AXIS):
    """Map edge index -> mirror edge index (unordered pairs)
    for bee.throat_edges(n)."""
    edges = bee.throat_edges(n)
    pos = {}
    for idx, (i, j) in enumerate(edges):
        pos[frozenset((i, j))] = idx
    out = {}
    for idx, (i, j) in enumerate(edges):
        mi = mirror_site(i, n, axis)
        mj = mirror_site(j, n, axis)
        out[idx] = pos[frozenset((mi, mj))]
    return out


def run_thermal_pattern(adj, omega, seed, drive, noise,
                        dt=0.1, T=400.0, t_tail=100.0,
                        n=N_DEFAULT, axis=AXIS, init=None):
    """One thermal-crystal arm. Random init (random.Random
    seed) unless `init` is given, noise `noise` (scalar or
    per-site list), snapshots every 1.0 time unit, tail
    [t_tail, T]. Returns the pattern aggregates: time-averaged
    order of near / mid / far edges, mean |dphi| of near /
    far edges, mirror asymmetry over near ring edges, and the
    near/far order time series (for the beat fit)."""
    edges = bee.throat_edges(n)
    near, mid, far = throat_edge_sets(n, axis)
    mir = mirror_edge_index(n, axis)
    near_ring = [i for i in near if i < 2 * n]
    if init is None:
        rng = random.Random(seed)
        init = [rng.uniform(-math.pi, math.pi)
                for _ in range(2 * n)]
    steps = int(round(T / dt))
    stride = int(round(1.0 / dt))
    _t, traj = snd.run_driven(adj, omega, steps, dt, seed=seed,
                              init=init, drive=drive,
                              noise_sigma=noise, stride=stride)
    times = [k * 1.0 for k in range(len(traj))]
    tail = [(t, p) for t, p in zip(times, traj) if t >= t_tail]
    n_snap = len(tail)
    e_ord = [0.0] * len(edges)
    e_abs = [0.0] * len(edges)
    near_series = []
    far_series = []
    for _t2, p in tail:
        no = 0.0
        fo = 0.0
        for idx, (i, j) in enumerate(edges):
            a = abs(wh.wrap(p[j] - p[i]))
            e_abs[idx] += a / n_snap
            if a <= 0.3:
                e_ord[idx] += 1.0 / n_snap
        for idx in near:
            i, j = edges[idx]
            if abs(wh.wrap(p[j] - p[i])) <= 0.3:
                no += 1.0 / len(near)
        for idx in far:
            i, j = edges[idx]
            if abs(wh.wrap(p[j] - p[i])) <= 0.3:
                fo += 1.0 / len(far)
        near_series.append(no)
        far_series.append(fo)
    tail_times = [t for t, _p in tail]

    def avg(idxs, arr):
        return sum(arr[i] for i in idxs) / len(idxs)

    return {
        "p_near": avg(near, e_ord),
        "p_mid": avg(mid, e_ord),
        "p_far": avg(far, e_ord),
        "a_near": avg(near, e_abs),
        "a_far": avg(far, e_abs),
        "contrast": avg(near, e_ord) - avg(far, e_ord),
        "a_contrast": avg(far, e_abs) - avg(near, e_abs),
        "masym": sum(abs(e_ord[i] - e_ord[mir[i]])
                     for i in near_ring) / len(near_ring),
        "near_series": near_series,
        "far_series": far_series,
        "times": tail_times,
    }


def beat_fit_amp(times, series, w):
    """Least-squares amplitude of `series` at frequency w."""
    _m, amp, _p = snd.fit_sin_cos(times, series, w)
    return amp


def smooth_series(ys, half=10):
    """Moving average, half-width `half` (inclusive)."""
    out = []
    n = len(ys)
    for i in range(n):
        lo = max(0, i - half)
        hi = min(n, i + half + 1)
        out.append(sum(ys[lo:hi]) / (hi - lo))
    return out


def phase_gate_peaks(adj, omega, seed, injects, kicks, read,
                     t_eq=100.0, t_end=400.0, dt=0.05,
                     n=N_DEFAULT):
    """Phase-gated transmission (the v0.7.0/v0.8.0 follow-on).

    Noiseless equilibration to t_eq, run to t_end with
    snapshots every 1.0; D series smoothed (half-width 10);
    first local max after t = 150 (beat peak phase), first
    local min after it (beat trough phase); Delta = 0 kick
    at each, peak deviation at the read site over T = 20
    (twin runs from the snapshot state). Returns the two
    kick times, smoothed D values, throat phase differences
    (mean over the two bridges of wrap(theta_B - theta_A)),
    and peak deviations. Raises ValueError if no adjacent
    extrema exist in the window."""
    eq = snd.equilibrate(adj, omega, t_eq, dt=0.1, seed=seed)
    cur = list(eq)
    traj = [list(cur)]
    steps = int(round((t_end - t_eq) / dt))
    snap_every = int(round(1.0 / dt))
    for st in range(1, steps + 1):
        cur = snd.step_driven(cur, adj, omega, dt,
                              t_eq + (st - 1) * dt)
        if st % snap_every == 0:
            traj.append(list(cur))
    times = [t_eq + i for i in range(len(traj))]
    dser = snd.d_series(traj)
    sm = smooth_series(dser, half=10)
    i_max = None
    for i in range(1, len(times) - 1):
        if times[i] >= 150.0 and sm[i] >= sm[i - 1] \
                and sm[i] >= sm[i + 1]:
            i_max = i
            break
    if i_max is None:
        raise ValueError("no D local max after t=150")
    i_min = None
    for i in range(i_max + 1, len(times) - 1):
        if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1]:
            i_min = i
            break
    if i_min is None:
        raise ValueError("no D local min after the D max")

    def throat_diff(state):
        return sum(wh.wrap(state[n + bs] - state[bs])
                   for bs in (0, 2)) / 2.0

    out = {}
    for label, idx in (("dmax", i_max), ("dmin", i_min)):
        tk = times[idx]
        _t, dev = snd.kick_dev_at(adj, omega, traj[idx], tk,
                                  injects, kicks, read, dt=0.05,
                                  T=20.0, seed=seed)
        out[label] = {
            "t": tk,
            "d_smooth": sm[idx],
            "throat_diff": throat_diff(traj[idx]),
            "peak": max(abs(d) for d in dev),
        }
    out["t_max"] = out["dmax"]["t"]
    out["t_min"] = out["dmin"]["t"]
    return out


def junction_heat_noise(n_sites, sigma_uniform, sigma_j,
                        n=N_DEFAULT, axis=AXIS):
    """Per-site noise list: sigma_uniform everywhere, plus
    sigma_j in quadrature at the symmetric junction sites
    (sqrt(sigma_uniform^2 + sigma_j^2) there)."""
    sites = sym.symmetric_junction_sites(n, width=2, axis=axis)
    hot = math.sqrt(sigma_uniform ** 2 + sigma_j ** 2)
    noise = [sigma_uniform] * n_sites
    for i in sites:
        noise[i] = hot
    return noise
