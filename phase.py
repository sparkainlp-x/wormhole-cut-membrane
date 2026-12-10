# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.10.0: phase at the throat.

Two phase questions, one system (the detuned symmetric throat):

Group G — the phase gate x width. v0.9.0 found the kick's
arrival phase gates transmission at width 2 (peak 5.9% higher
at the beat's peak phase than at its trough, tight, 6/6
seeds). The pilots found the gate is NON-MONOTONE in width:
chaotic at width 1 (one seed explodes to -1.56, dt = 0.025
confirms real dynamics), present at width 2, REVERSED at
width 4 (all pilot seeds negative, tight), DEAD at width 8
(diffs ~1e-6 at t_end = 700). The beat and the throat
phase-difference gap both shrink with width — the throat
locks as it widens.

Group C — the sustained drive's phase on the crystal. v0.6.0
C1 showed the TRANSIENT kick's crystallize dip is
phase-blind. The pilots show the PERSISTENT drive's phase
is not: Delta = 0 heals the throat frustration zone (near
order up, monotone in amplitude, no saturation to A = 1.0),
Delta = pi ANTI-heals (near order down on 6/6 seed x
amplitude cells, far untouched). Transient vs persistent is
the distinction.

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units -- NOT real acoustic sound.
"Crystallization" = order formation in the Kuramoto graph --
NOT real crystal growth. No claims about real hearing, real
brains, healing, consciousness, or self-awareness. D is
geometric overlap. No Phi. Stdlib only. Reuses wormhole.py
(v0.1.0, frozen), symmetric.py (v0.5.0), bee_superposition.py
(v0.6.0), sound.py (v0.7.0) and pattern.py (v0.9.0). No scored
function in those modules is edited.
"""
import math
import random

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import sound as snd
import pattern as pat

N_DEFAULT = 48
AXIS = 1
WA_DEFAULT = 0.55
WB_DEFAULT = 0.45


def mean(xs):
    return sum(xs) / len(xs)


def sample_sd(xs):
    """Sample standard deviation (ddof=1). 0.0 for < 2 samples."""
    n = len(xs)
    if n < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


# ----------------------------------------------------------------------
# The phase gate, generalized to any symmetric width.
# Protocol: pat.phase_gate_peaks (v0.9.0), with the throat phase
# difference averaged over ALL bridge sites of this width.
# At width 2 and t_end = 400 this reproduces phase_gate_peaks
# exactly (see test_phase.py).
# ----------------------------------------------------------------------

def beat_of_seed_width(seed, width, n=N_DEFAULT):
    """Per-seed noiseless beat (v0.7.0 / v0.9.0 protocol) for a
    symmetric throat of `width`: equilibrate to t = 100, then the
    collective-frequency difference over [100, 200]."""
    om = snd.detuned_omegas(n, seed, wA=WA_DEFAULT, wB=WB_DEFAULT)
    adj = sym.build_symmetric(n, width=width)
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=seed)
    _t, traj = snd.run_driven(adj, om, 2000, 0.05, seed=seed,
                              init=eq, stride=2000)
    fA, fB = snd.collective_frequencies(traj[0], traj[1], 100.0, 200.0)
    return fA - fB


def gate_width(seed, width, t_end=700.0, dt=0.05, n=N_DEFAULT):
    """Phase-gated transmission for a symmetric throat of `width`.

    Noiseless equilibration to t = 100, run to t_end with snapshots
    every 1.0; D series smoothed (half-width 10); first local max
    after t = 150 (beat peak phase), first local min after it (beat
    trough phase); Delta = 0 kick at each (injects [0, 2], +1.0 rad
    each — the same injection at every width, so width is the only
    variable), read B1, T = 20, dt = 0.05. Returns kick times,
    smoothed D values, throat phase differences (mean over the
    width's bridge sites of wrap(theta_B - theta_A)), peak
    deviations, and the smoothed-D breathing size over [150, t_end].
    Raises ValueError if no adjacent extrema exist in the window.
    """
    om = snd.detuned_omegas(n, seed, wA=WA_DEFAULT, wB=WB_DEFAULT)
    adj = sym.build_symmetric(n, width=width)
    sites = sym.bridge_sites(width, n, AXIS)
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=seed)
    cur = list(eq)
    traj = [list(cur)]
    t_eq = 100.0
    steps = int(round((t_end - t_eq) / dt))
    snap_every = int(round(1.0 / dt))
    for st in range(1, steps + 1):
        cur = snd.step_driven(cur, adj, om, dt, t_eq + (st - 1) * dt)
        if st % snap_every == 0:
            traj.append(list(cur))
    times = [t_eq + i for i in range(len(traj))]
    dser = snd.d_series(traj)
    sm = pat.smooth_series(dser, half=10)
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
                   for bs in sites) / len(sites)

    out = {}
    for label, idx in (("dmax", i_max), ("dmin", i_min)):
        tk = times[idx]
        _t, dev = snd.kick_dev_at(adj, om, traj[idx], tk,
                                  [0, 2], [1.0, 1.0], n + AXIS,
                                  dt=0.05, T=20.0, seed=seed)
        out[label] = {
            "t": tk,
            "d_smooth": sm[idx],
            "throat_diff": throat_diff(traj[idx]),
            "peak": max(abs(d) for d in dev),
        }
    tail_sm = [v for t, v in zip(times, sm) if t >= 150.0]
    m = mean(tail_sm)
    d_sd = math.sqrt(sum((v - m) ** 2 for v in tail_sm) / len(tail_sm))
    return {
        "t_max": out["dmax"]["t"],
        "t_min": out["dmin"]["t"],
        "dmax_d": out["dmax"]["d_smooth"],
        "dmin_d": out["dmin"]["d_smooth"],
        "dmax_throat": out["dmax"]["throat_diff"],
        "dmin_throat": out["dmin"]["throat_diff"],
        "peak_dmax": out["dmax"]["peak"],
        "peak_dmin": out["dmin"]["peak"],
        "peak_diff": out["dmax"]["peak"] - out["dmin"]["peak"],
        "peak_ratio": out["dmax"]["peak"] / out["dmin"]["peak"],
        "d_smooth_sd": d_sd,
        "d_smooth_range": max(tail_sm) - min(tail_sm),
    }


# ----------------------------------------------------------------------
# Sustained dual-phase drive on the thermal crystal.
# sound.step_driven supports one drive dict with a single phase,
# so the two-site drive with relative phase Delta needs its own
# step here (same Kuramoto core and noise convention as
# sound.step_driven; sound.py is NOT edited).
# drive_map: {site: (amp, w, chi)}, value amp*sin(w*t + chi).
# ----------------------------------------------------------------------

def run_dual(adj, omega, steps, dt, seed, init, drive_map, noise,
             stride=1):
    """Trajectory with a per-site sinusoidal drive map. Mirrors
    snd.run_driven (same noise convention: one rng stream, gauss
    draws in site order per step). Returns (times, traj) with
    snapshots every `stride` steps."""
    rng = random.Random(seed)
    n = len(adj)
    phases = list(init)
    times = [0.0]
    traj = [list(phases)]
    per_site = isinstance(noise, (list, tuple))
    for st in range(1, steps + 1):
        t = (st - 1) * dt
        new = [0.0] * n
        for i in range(n):
            s = 0.0
            pi = phases[i]
            for (j, k, off) in adj[i]:
                s += k * math.sin(phases[j] - pi + off)
            v = omega[i] + s
            if i in drive_map:
                amp, w, chi = drive_map[i]
                v += amp * math.sin(w * t + chi)
            ns = noise[i] if per_site else noise
            if ns > 0.0:
                v += ns * rng.gauss(0.0, 1.0) / math.sqrt(dt)
            new[i] = pi + dt * v
        phases = new
        if st % stride == 0:
            times.append(st * dt)
            traj.append(list(phases))
    return times, traj


def dual_drive_map(amp, beat, delta, sites=(0, 2)):
    """Two-site drive map with relative phase Delta: site 0 at
    phase 0, site 2 at phase Delta. Delta = 0 is the v0.9.0 beat
    drive; Delta = pi is the anti-phase drive."""
    return {sites[0]: (amp, beat, 0.0),
            sites[1]: (amp, beat, delta)}


def thermal_dual(adj, omega, seed, drive_map, noise=0.5, dt=0.1,
                 T=400.0, t_tail=100.0, n=N_DEFAULT, axis=AXIS):
    """Thermal crystal with a dual-phase drive; returns near/mid/far
    time-averaged order (same edge sets, threshold and tail as
    v0.9.0's run_thermal_pattern). With an empty drive_map this
    reproduces run_thermal_pattern's no-drive arm exactly."""
    edges = bee.throat_edges(n)
    near, mid, far = pat.throat_edge_sets(n, axis)
    rng = random.Random(seed)
    init = [rng.uniform(-math.pi, math.pi) for _ in range(2 * n)]
    steps = int(round(T / dt))
    stride = int(round(1.0 / dt))
    times, traj = run_dual(adj, omega, steps, dt, seed, init,
                           drive_map, noise, stride=stride)
    tail = [(t, p) for t, p in zip(times, traj) if t >= t_tail]
    n_snap = len(tail)
    e_ord = [0.0] * len(edges)
    for _t2, p in tail:
        for idx, (i, j) in enumerate(edges):
            if abs(wh.wrap(p[j] - p[i])) <= 0.3:
                e_ord[idx] += 1.0 / n_snap

    def avg(idxs):
        return sum(e_ord[i] for i in idxs) / len(idxs)

    return {"p_near": avg(near), "p_mid": avg(mid), "p_far": avg(far),
            "contrast": avg(near) - avg(far)}
