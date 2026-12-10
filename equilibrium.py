# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.8.0: overall equilibrium focus.

Ports the self-observing calibrator's stabilization formula
(~/workspace/self-observing-calibrator/calibrator.py v0.2.0,
PREREG_LEVER.md, results_lever.md) into the symmetric wormhole
(v0.5.0 throat), so the self-determination factor D converges to
equilibrium — with the sound frequency (v0.7.0's emergent
collective frequency / beat) as an option.

The ported formula (calibrator, verbatim structure):
    D(t)      = geometric overlap with the stored pattern
    D_obs     = D + N(0, SIGMA_OBS)      (fine observer, own RNG stream)
    delta     = clip(GAIN * (D* - D_obs), -DELTA_MAX, +DELTA_MAX)
    kp_eff    = KP * (1 + delta)         (anchor lever)
    kappa_eff = KAPPA * (1 + delta)      (coupling lever)
    "both"    = the same delta on both levers
Calibrator operating point: GAIN 4.0, DELTA_MAX 0.05, SIGMA_OBS 0.02,
KP 0.03, KAPPA 0.5. Measured there: anchor alone 0.956, coupling
alone 0.958, both 0.916 — two levers stabilize by 8.4%
multiplicatively (0.956 x 0.958 = 0.9158 ~= 0.9159 measured),
not superadditively.

Translation into this membrane:
  - Stored pattern psi = uniform (all phases 0), so
    D(t) = (1/2N) sum_i cos(theta_i) — the signed cosine overlap
    with the uniform pattern. (The calibrator's D is the same
    cosine overlap; the membrane's r = |mean exp(i theta)| is the
    unsigned amplitude, reported as a diagnostic only.)
  - D* = the frozen equilibrium D of the OBS membrane at the same
    noise sigma, measured in Phase 1 (pilot) and frozen in the
    prereg — exactly the calibrator's frozen v0.1.0 Phase 1
    reference, never re-measured.
  - Anchor: the membrane's Kuramoto step has no anchor term, so
    the port ADDS one: drift gets kp_eff * sin(0 - theta_i) =
    -kp_eff * sin(theta_i). kp0 = 0.06 keeps the calibrator's
    KP/KAPPA ratio (0.03/0.5) at this membrane's kappa = 1.0.
    The anchor is ON in OBS too (constant kp0, delta = 0) —
    faithful to the calibrator, where OBS keeps the anchor and
    only the correction is off. The loop trims the residual
    fluctuation around D*; it does not create the equilibrium.
  - Coupling lever: kappa_eff = kappa * (1 + delta) on ALL edges.
  - Sound (option): the bridge (throat) coupling breathes at the
    emergent beat frequency omega_b of the free membrane's own
    motion: kappa_bridge(t) = kappa * (1 + A * sin(omega_b * t)),
    A = 0.05 (the same 5% authority as the calibrator's bound).
    Resonant = omega_b measured per seed from the free membrane;
    off-resonance = 2 * omega_b. The sound acts ONLY on the two
    bridge edges; the loop acts on all edges plus the anchor.

Equilibrium criterion (frozen in the prereg): over a late window
[T1, T2], mean |D - D*| <= band_mean and std(D) <= band_std, and
D first enters the band |D - D*| <= band and stays there for 2
time units (time-to-band).

Classical toy only. "Sound" = an oscillatory drive at frequency f
in toy time units — NOT real acoustic sound. No claims about real
hearing, real brains, healing, consciousness, or self-awareness.
D is geometric overlap. No Phi. Stdlib only.
"""
import math
import random

import wormhole as wh
import symmetric as sym

# --- Ported calibrator constants (calibrator.py v0.2.0) ---------------
GAIN = 4.0
DELTA_MAX = 0.05
SIGMA_OBS = 0.02
# Calibrator KP/KAPPA = 0.03/0.5 = 0.06; scaled to this membrane's
# kappa = 1.0.
KP0 = 0.06
KAPPA0 = 1.0
# Sound amplitude: the same 5% authority as the calibrator bound.
SOUND_AMP = 0.05
# Detuning of the two rings' mean omega (the two "tones" whose beat
# is the emergent sound frequency). Spread matches wh.omegas (0.05).
DETUNE = 0.01
OMEGA_SPREAD = 0.05


def d_overlap(phases):
    """D(t) = (1/M) sum_i cos(theta_i): signed overlap with the
    uniform pattern psi = 0. M = number of sites."""
    return sum(math.cos(p) for p in phases) / len(phases)


def detuned_omegas(n=48, seed=0, detune=DETUNE, spread=OMEGA_SPREAD):
    """96 omegas: ring A mean +detune, ring B mean -detune, uniform
    spread around each mean. The two rings are the two tones; their
    difference is the beat."""
    rng = random.Random(seed)
    om = [rng.uniform(detune - spread, detune + spread)
          for _ in range(n)]
    om += [rng.uniform(-detune - spread, -detune + spread)
           for _ in range(n)]
    return om


def _flagged_edges(adj, bridge_pairs):
    """Per-node edge lists (j, k, off, is_bridge)."""
    bridges = set()
    for (i, j) in bridge_pairs:
        bridges.add((i, j))
        bridges.add((j, i))
    out = []
    for i, lst in enumerate(adj):
        out.append([(j, k, off, (i, j) in bridges)
                    for (j, k, off) in lst])
    return out


def step_eq(phases, edges, omega, dt, kp_eff, kappa_scale,
            sound_amp, sound_w, t, noise_sigma=0.0, rng=None):
    """One Euler step with anchor, loop coupling scale, and sound.

    drift_i = omega_i + kappa_scale * sum_j k_ij * (1 + sound on
    bridges) * sin(ph_j - ph_i + off_j) - kp_eff * sin(ph_i)
    plus Gaussian noise: noise_sigma may be a float (all sites) or
    a per-site list (a gauss is drawn only where the site sigma is
    > 0, mirroring wormhole.step); the term is
    ns * gauss / sqrt(dt).
    `edges` is the flagged list from _flagged_edges."""
    n = len(phases)
    new = [0.0] * n
    snd = 1.0 + sound_amp * math.sin(sound_w * t) if sound_amp else 1.0
    per_site = isinstance(noise_sigma, (list, tuple))
    for i in range(n):
        s = 0.0
        pi = phases[i]
        for (j, k, off, is_bridge) in edges[i]:
            kk = k * kappa_scale
            if is_bridge:
                kk *= snd
            s += kk * math.sin(phases[j] - pi + off)
        v = omega[i] + s - kp_eff * math.sin(pi)
        ns = noise_sigma[i] if per_site else noise_sigma
        if ns > 0.0:
            v += ns * rng.gauss(0.0, 1.0) / math.sqrt(dt)
        new[i] = pi + dt * v
    return new


def run_equilibrium(adj, omega, bridge_pairs, steps, dt, mode="OBS",
                    d_star=None, gain=GAIN, lever="both", kp0=KP0,
                    kappa=KAPPA0, sound_amp=0.0, sound_w=0.0,
                    noise_sigma=0.0, seed=0, init=None,
                    obs_seed=None, track_rings=False, n_ring=48):
    """Run the membrane with the ported calibrator loop.

    mode "OBS": delta = 0 always (anchor constant kp0, kappa
    constant). mode "SELF": delta = clip(gain * (D* - D_obs),
    +-DELTA_MAX) every tick, D_obs from a separate observer RNG
    stream (calibrator convention: seed*1000 + 99).
    lever: "anchor" (delta on kp only), "coupling" (delta on kappa
    only), "both" (same delta on both).
    noise_sigma: float (all sites) or per-site list.
    track_rings: also record per-tick (mean phase ring A, ring B).
    Returns dict with d_series, times, deltas, saturation fraction,
    the delta-vs-error correlation (SELF only), and ring_phases
    when tracked.
    """
    edges = _flagged_edges(adj, bridge_pairs)
    rng = random.Random(seed)
    obs_rng = random.Random((seed * 1000 + 99) if obs_seed is None
                            else obs_seed)
    n = len(adj)
    if init is None:
        init = [0.0] * n
    phases = list(init)
    d_series = []
    deltas = []
    errs = []
    times = []
    ring_phases = []
    sat = 0
    for t in range(steps + 1):
        d = d_overlap(phases)
        if mode == "SELF":
            d_obs = d + obs_rng.gauss(0.0, SIGMA_OBS)
            delta = gain * (d_star - d_obs)
            if delta > DELTA_MAX:
                delta = DELTA_MAX
            elif delta < -DELTA_MAX:
                delta = -DELTA_MAX
        else:
            d_obs = d
            delta = 0.0
        kp_eff = kp0 * (1.0 + delta) if lever in ("anchor", "both") \
            else kp0
        kappa_scale = (1.0 + delta) if lever in ("coupling", "both") \
            else 1.0
        d_series.append(d)
        deltas.append(delta)
        errs.append(d_star - d_obs if d_star is not None else 0.0)
        times.append(t * dt)
        if track_rings:
            ring_phases.append((ring_mean_phase(phases, n_ring, 0),
                                ring_mean_phase(phases, n_ring, 1)))
        if abs(delta) >= DELTA_MAX - 1e-9:
            sat += 1
        if t < steps:
            noise = noise_sigma
            phases = step_eq(phases, edges, omega, dt, kp_eff,
                             kappa_scale, sound_amp, sound_w, t * dt,
                             noise, rng)
    m = len(d_series)
    mean = sum(d_series) / m
    var = sum((x - mean) ** 2 for x in d_series) / m
    corr = None
    if mode == "SELF":
        me = sum(errs) / m
        md = sum(deltas) / m
        num = sum((errs[k] - me) * (deltas[k] - md)
                  for k in range(m))
        den = math.sqrt(sum((e - me) ** 2 for e in errs)
                        * sum((x - md) ** 2 for x in deltas))
        corr = num / den if den > 0 else 0.0
    return {"d_series": d_series, "times": times, "deltas": deltas,
            "mean": mean, "var": var, "sat": sat / m, "corr": corr,
            "ring_phases": ring_phases if track_rings else None}


def late_stats(d_series, times, t0, t1):
    """(mean, std, mean |D - D*| is computed by caller) over the
    window [t0, t1]. Returns (mean, std)."""
    seg = [d for d, t in zip(d_series, times) if t0 <= t <= t1]
    m = sum(seg) / len(seg)
    v = sum((x - m) ** 2 for x in seg) / len(seg)
    return m, math.sqrt(v)


def time_to_band(d_series, times, d_star, band, hold=2.0):
    """First t such that |D(s) - D*| <= band for all s in
    [t, t + hold]. None if never."""
    n = len(times)
    for i in range(n):
        if abs(d_series[i] - d_star) > band:
            continue
        t_end = times[i] + hold
        ok = True
        for j in range(i, n):
            if times[j] > t_end:
                break
            if abs(d_series[j] - d_star) > band:
                ok = False
                break
        if ok:
            return times[i]
    return None


def _unwrap_slope(times, wrapped):
    """Least-squares slope of the unwrapped angle series."""
    unw = [wrapped[0]]
    for k in range(1, len(wrapped)):
        step = wh.wrap(wrapped[k] - wrapped[k - 1])
        unw.append(unw[-1] + step)
    n = len(times)
    mt = sum(times) / n
    mu = sum(unw) / n
    num = sum((times[k] - mt) * (unw[k] - mu) for k in range(n))
    den = sum((t - mt) ** 2 for t in times)
    return num / den if den > 0 else 0.0


def ring_mean_phase(phases, n=48, ring=0):
    """Mean phase (atan2 of mean exp(i phi)) of one ring."""
    seg = phases[ring * n:(ring + 1) * n]
    s = sum(math.sin(p) for p in seg)
    c = sum(math.cos(p) for p in seg)
    return math.atan2(s, c)


def measure_beat(n=48, seed=0, dt=0.05, T=30.0, t0=15.0, t1=30.0,
                 detune=DETUNE, spread=OMEGA_SPREAD):
    """Emergent beat frequency of the FREE membrane (no anchor, no
    loop, no sound): each ring's mean phase velocity from the
    unwrapped mean-phase slope over [t0, t1]. Returns
    (omega_A, omega_B, beat)."""
    adj = sym.build_symmetric(n, width=2, axis=1)
    omega = detuned_omegas(n, seed, detune, spread)
    steps = int(T / dt)
    phases = [0.0] * (2 * n)
    edges = _flagged_edges(adj, [(0, n), (2, n + 2)])
    times = []
    ph_a = []
    ph_b = []
    for t in range(steps + 1):
        times.append(t * dt)
        ph_a.append(ring_mean_phase(phases, n, 0))
        ph_b.append(ring_mean_phase(phases, n, 1))
        if t < steps:
            phases = step_eq(phases, edges, omega, dt, 0.0, 1.0,
                             0.0, 0.0, t * dt, 0.0, None)
    idx = [k for k, t in enumerate(times) if t0 <= t <= t1]
    w_a = _unwrap_slope([times[k] for k in idx],
                        [ph_a[k] for k in idx])
    w_b = _unwrap_slope([times[k] for k in idx],
                        [ph_b[k] for k in idx])
    return w_a, w_b, w_a - w_b


def symmetric_bridge_pairs(n=48, axis=1):
    """The two bridge edges of the symmetric throat."""
    return [(axis - 1, n + axis - 1), (axis + 1, n + axis + 1)]
