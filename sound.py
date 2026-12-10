# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.7.0: the membrane's sound.

The rings move perpetually, so the membrane has a sound: each
ring's collective frequency (mean phase velocity) is its tone,
and two rings with different tones make a BEAT (the binaural
analog). D, the self-knowing factor (geometric overlap / order
parameter), carries the beat in its time evolution. A resonant
drive -- an oscillatory forcing at the beat frequency, applied
at the bee-superposition bridge sites -- is tested against
off-resonance and no-drive controls on peak fidelity, order
(crystallize) and detection cost S_needed: does resonance give
more PASS, less FAIL?

Classical toy only. "Sound" = an oscillatory drive at frequency
f in toy time units (rad/time) -- NOT real acoustic sound. No
claims about real hearing, real brains, healing, consciousness,
or self-awareness. D is geometric overlap. No Phi. Stdlib only.
Reuses wormhole.py (v0.1.0, frozen), symmetric.py (v0.5.0),
junction_heat.py (v0.2.0), detection.py (v0.4.0) and
bee_superposition.py (v0.6.0). No scored function in those
modules is edited.
"""
import math
import random

import wormhole as wh
import symmetric as sym
import independent_noise as ino

N_DEFAULT = 48
AXIS = 1
WA_DEFAULT = 0.6      # ring A tone centre (rad/time)
WB_DEFAULT = 0.4      # ring B tone centre (rad/time)
SPREAD_DEFAULT = 0.05


def detuned_omegas(n, seed, wA=WA_DEFAULT, wB=WB_DEFAULT,
                   spread=SPREAD_DEFAULT):
    """Natural frequencies: ring A ~ U(wA-spread, wA+spread),
    ring B ~ U(wB-spread, wB+spread), one rng stream.

    With wA == wB == 0 this reproduces wh.omegas(n, seed, spread)
    exactly (same 2n draws in the same order)."""
    rng = random.Random(seed)
    out = [rng.uniform(wA - spread, wA + spread) for _ in range(n)]
    out += [rng.uniform(wB - spread, wB + spread) for _ in range(n)]
    return out


# ----------------------------------------------------------------------
# Driven dynamics. The drive is an explicit function of time, so the
# step needs the current time t. Two drive implementations:
#   additive: dphi_i/dt += A * sin(w_d * (t - t_ref) + chi)
#             at the drive sites (the bee bridge sites A0, A2).
#   bridge modulation: kappa on the bridge edges is multiplied by
#             (1 + a * sin(w_d * (t - t_ref) + chi)).
# A drive dict is {"kind": "additive"|"bridge", "sites"|"edges": ...,
# "amp": float, "w": float, "t_ref": float, "chi": float}.
# ----------------------------------------------------------------------

def drive_value(drive, t):
    """The drive's sinusoidal factor at time t."""
    return math.sin(drive["w"] * (t - drive["t_ref"]) + drive["chi"])


def step_driven(phases, adj, omega, dt, t, drive=None, noise_sigma=0.0,
                rng=None):
    """One Euler step with an optional time-dependent drive.

    `drive` may be None (plain Kuramoto step, identical to
    wormhole.step). `t` is the time at the START of the step.
    Bridge modulation multiplies kappa on the edges listed in
    drive["edges"] (pairs (i, j) with i < j)."""
    n = len(phases)
    per_site = isinstance(noise_sigma, (list, tuple))
    new = [0.0] * n
    if drive is None:
        dv = 0.0
        mod = None
    elif drive["kind"] == "additive":
        dv = drive["amp"] * drive_value(drive, t)
        mod = None
    elif drive["kind"] == "bridge":
        dv = 0.0
        mod = (1.0 + drive["amp"] * drive_value(drive, t))
    else:
        raise ValueError("unknown drive kind %r" % drive["kind"])
    drive_sites = (set(drive["sites"]) if drive is not None
                   and drive["kind"] == "additive" else None)
    mod_edges = (drive["edges"] if drive is not None
                 and drive["kind"] == "bridge" else None)
    for i in range(n):
        s = 0.0
        pi = phases[i]
        for (j, k, off) in adj[i]:
            kk = k
            if mod is not None and mod_edges is not None:
                e = (i, j) if i < j else (j, i)
                if e in mod_edges:
                    kk = k * mod
            s += kk * math.sin(phases[j] - pi + off)
        v = omega[i] + s
        if drive_sites is not None and i in drive_sites:
            v += dv
        ns = noise_sigma[i] if per_site else noise_sigma
        if ns > 0.0:
            v += ns * rng.gauss(0.0, 1.0) / math.sqrt(dt)
        new[i] = pi + dt * v
    return new


def run_driven(adj, omega, steps, dt, seed=0, init=None, drive=None,
               noise_sigma=0.0, stride=1):
    """Trajectory with an optional drive. Returns (times, traj) with
    snapshots every `stride` steps (stride=1 keeps every step).
    The rng is used only for noise (init is given or zero)."""
    rng = random.Random(seed)
    n = len(adj)
    if init is None:
        phases = [0.0] * n
    else:
        phases = list(init)
    times = [0.0]
    traj = [list(phases)]
    for st in range(1, steps + 1):
        phases = step_driven(phases, adj, omega, dt, (st - 1) * dt,
                             drive=drive, noise_sigma=noise_sigma,
                             rng=rng)
        if st % stride == 0:
            times.append(st * dt)
            traj.append(list(phases))
    return times, traj


def equilibrate(adj, omega, t_eq, dt=0.1, seed=0, drive=None,
                init=None):
    """Noiseless equilibration from `init` (default all zero) to
    t_eq. Returns the final phases (unwrapped)."""
    steps = int(round(t_eq / dt))
    _t, traj = run_driven(adj, omega, steps, dt, seed=seed, init=init,
                          drive=drive, noise_sigma=0.0, stride=steps)
    return traj[-1]


# ----------------------------------------------------------------------
# The tone and the beat.
# ----------------------------------------------------------------------

def collective_frequencies(phases_t1, phases_t2, t1, t2, n=N_DEFAULT):
    """Mean phase velocity (rad/time) of ring A (sites 0..n-1) and
    ring B (sites n..2n-1) between two unwrapped snapshots."""
    dt = t2 - t1
    fA = sum((phases_t2[i] - phases_t1[i]) / dt
             for i in range(n)) / n
    fB = sum((phases_t2[i] - phases_t1[i]) / dt
             for i in range(n, 2 * n)) / n
    return fA, fB


def d_series(traj, n=N_DEFAULT):
    """D_total(t) = |mean exp(i phi)| over all 2n phases, per
    snapshot. D is geometric overlap only."""
    return [wh.order_parameter(p) for p in traj]


def ring_orders(phases, n=N_DEFAULT):
    """(r_A, r_B): order parameter of each ring separately."""
    return (wh.order_parameter(phases[:n]),
            wh.order_parameter(phases[n:]))


def fit_sin_cos(times, ys, w):
    """Least-squares fit y ~ m + a*cos(w t) + b*sin(w t).
    Returns (m, amp, phase) with amp = hypot(a, b) and
    y ~ m + amp*cos(w t - phase)."""
    n = len(times)
    sc = ss = scc = sss = scs = sy = scy = ssy = 0.0
    for t, y in zip(times, ys):
        c = math.cos(w * t)
        s = math.sin(w * t)
        sc += c
        ss += s
        scc += c * c
        sss += s * s
        scs += c * s
        sy += y
        scy += c * y
        ssy += s * y
    M = [[float(n), sc, ss],
         [sc, scc, scs],
         [ss, scs, sss]]
    r = [sy, scy, ssy]
    for col in range(3):
        piv = max(range(col, 3), key=lambda rr: abs(M[rr][col]))
        M[col], M[piv] = M[piv], M[col]
        r[col], r[piv] = r[piv], r[col]
        for rr in range(col + 1, 3):
            f = M[rr][col] / M[col][col]
            for cc in range(col, 3):
                M[rr][cc] -= f * M[col][cc]
            r[rr] -= f * r[col]
    x = [0.0, 0.0, 0.0]
    for rr in (2, 1, 0):
        x[rr] = (r[rr] - sum(M[rr][cc] * x[cc]
                             for cc in range(rr + 1, 3))) / M[rr][rr]
    m, a, b = x
    return m, math.hypot(a, b), math.atan2(b, a)


def best_frequency(times, ys, w_lo=0.02, w_hi=1.0, dw=0.005):
    """Grid search for the frequency with the largest fitted
    amplitude. Returns (w_best, amp_best)."""
    best_w, best_amp = w_lo, -1.0
    w = w_lo
    while w <= w_hi + 1e-12:
        _m, amp, _p = fit_sin_cos(times, ys, w)
        if amp > best_amp:
            best_w, best_amp = w, amp
        w += dw
    return best_w, best_amp


def periodogram_peak(times, ys, w_lo=0.01, w_hi=0.12, dw=0.002):
    """Naive DFT power spectrum (mean-removed) over [w_lo, w_hi].
    Returns (w_peak, power_peak): the frequency carrying the most
    power. A quasi-periodic signal (phase diffusion, slips) shows
    a BROAD hump here, not a sharp line -- the peak is the
    characteristic frequency, and the hump's width is part of
    the measurement (see prereg v0.7.0)."""
    n = len(ys)
    m = sum(ys) / n
    best_w, best_p = w_lo, -1.0
    w = w_lo
    while w <= w_hi + 1e-12:
        re = sum((y - m) * math.cos(w * t) for t, y in zip(times, ys))
        im = sum((y - m) * math.sin(w * t) for t, y in zip(times, ys))
        p = (re * re + im * im) / (n * n)
        if p > best_p:
            best_w, best_p = w, p
        w += dw
    return best_w, best_p


def series_sd(ys):
    """Standard deviation (population) of a time series."""
    n = len(ys)
    m = sum(ys) / n
    return math.sqrt(sum((y - m) ** 2 for y in ys) / n)


# ----------------------------------------------------------------------
# Kick at time t_kick from an equilibrated state (twin runs).
# ----------------------------------------------------------------------

def kick_dev_at(adj, omega, eq_state, t_kick, injects, kicks, read,
                dt=0.05, T=20.0, seed=0, drive=None, noise=0.0):
    """Twin runs branched from `eq_state` at time t_kick.

    Base and kicked runs share omega, drive and the equilibrated
    state; they differ only by the kicks and by their noise
    streams (base noise seed `seed`, kicked noise seed
    `seed + 10000` -- the independent-noise twin design). The
    drive (if any) is referenced to t_kick through
    drive["t_ref"], so its phase at the kick is drive["chi"].
    Returns (times_after_kick, dev series at the read site)."""
    steps = int(round(T / dt))
    n = len(adj)
    rng_b = random.Random(seed)
    base = list(eq_state)
    kt = list(eq_state)
    for inj, k in zip(injects, kicks):
        kt[inj] += k
    dev = []
    times = []
    per_site = isinstance(noise, (list, tuple))
    # Two independent rng streams only if noise is on; the base and
    # kicked runs must draw DIFFERENT noise (independent-noise twin
    # design) -- the kicked run gets its own rng.
    rng_k = random.Random(seed + 10000)
    for st in range(steps + 1):
        t = t_kick + st * dt
        dev.append(wh.wrap(kt[read] - base[read]))
        times.append(st * dt)
        if st == steps:
            break
        base = step_driven(base, adj, omega, dt, t, drive=drive,
                           noise_sigma=noise, rng=rng_b)
        kt = step_driven(kt, adj, omega, dt, t, drive=drive,
                         noise_sigma=noise, rng=rng_k)
    return times, dev


def kick_dev_noisy_pair(adj, omega, eq_state, t_kick, injects, kicks,
                        read, dt=0.05, T=6.0, base_seed=0,
                        drive=None, noise=None,
                        noise_offset=10000, t0=2.0, t1=5.0):
    """One independent-noise twin pair for a kick at t_kick.

    Shared equilibrated state (noiseless equilibration); base noise
    seed `base_seed`, kicked noise seed base_seed + noise_offset;
    omega is passed in (seeded by the caller, s + 777777). The
    drive (if any) is shared. Returns the plateau mean of the
    read-site deviation over [t0, t1] after the kick, for the
    signal pair, plus the kick=0 null plateau under the same
    seeds. Mirrors bee_superposition.kick_pair_dev_2site."""
    steps = int(round(T / dt))
    n = len(adj)
    rng_b = random.Random(base_seed)
    rng_k = random.Random(base_seed + noise_offset)
    base = list(eq_state)
    kt = list(eq_state)
    for inj, k in zip(injects, kicks):
        kt[inj] += k
    sig = []
    for st in range(steps + 1):
        t = t_kick + st * dt
        sig.append(wh.wrap(kt[read] - base[read]))
        if st == steps:
            break
        base = step_driven(base, adj, omega, dt, t, drive=drive,
                           noise_sigma=noise, rng=rng_b)
        kt = step_driven(kt, adj, omega, dt, t, drive=drive,
                         noise_sigma=noise, rng=rng_k)
    times = [st * dt for st in range(steps + 1)]
    sig_plateau = ino.plateau_mean(sig, times, t0, t1)
    # Null: same two noise seeds, no kick.
    rng_b = random.Random(base_seed)
    rng_k = random.Random(base_seed + noise_offset)
    base = list(eq_state)
    kt = list(eq_state)
    nul = []
    for st in range(steps + 1):
        t = t_kick + st * dt
        nul.append(wh.wrap(kt[read] - base[read]))
        if st == steps:
            break
        base = step_driven(base, adj, omega, dt, t, drive=drive,
                           noise_sigma=noise, rng=rng_b)
        kt = step_driven(kt, adj, omega, dt, t, drive=drive,
                         noise_sigma=noise, rng=rng_k)
    null_plateau = ino.plateau_mean(nul, times, t0, t1)
    return sig_plateau, null_plateau


def bridge_edges(n=N_DEFAULT, axis=AXIS):
    """The two bridge edges of the symmetric throat, as (i, j)
    pairs with i < j: (axis-1, axis-1+n) and (axis+1, axis+1+n)."""
    return [(axis - 1, axis - 1 + n), (axis + 1, axis + 1 + n)]


def additive_drive(amp, w, t_ref, chi=0.0, sites=(0, 2)):
    """Additive drive at the bee bridge sites (A0, A2 by default)."""
    return {"kind": "additive", "sites": tuple(sites), "amp": amp,
            "w": w, "t_ref": t_ref, "chi": chi}


def bridge_drive(amp, w, t_ref, chi=0.0, n=N_DEFAULT, axis=AXIS):
    """Bridge-coupling modulation drive on the two throat bridges."""
    return {"kind": "bridge", "edges": set(bridge_edges(n, axis)),
            "amp": amp, "w": w, "t_ref": t_ref, "chi": chi}
