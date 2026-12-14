# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.16.0: sub-floor detonation
tail + detuning-dependence of the gap scales.

v0.15.0 falsified the clean detonation floor (5/1789
cells below gap 1.09 detonate). This module supplies the
frozen v0.16.0 machinery (prereg_v0.16.0.md): the cell
protocol of failure_predict.cell re-implemented with
extra pre-kick channel observables (per-bridge-site
diffs, coh_min, ring orders, D extrema), equivalence to
fp.cell test-enforced; the low-gap window W, frozen tail
features/composite, and identical gap-scale estimators
(M_amp, M_det) for every detuning arm. The 1.04 / 1.09 /
1.12 bounds are never re-fit here.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi. Stdlib only.
"""
import math

import wormhole as wh
import symmetric as sym
import sound as snd
import pattern as pat
import gate_law as gl
import failure_predict as fp
import second_stage as ss

WINDOW = (0.94, 1.09)          # frozen in prereg_v0.16.0.md
AMP_WINDOW = (0.90, 1.16)
DET_WINDOW = (1.00, 1.24)
NULL_SEED = 1600

# Pilot (v0.15.0 window controls) mean/sd, frozen composite.
PILOT_CTRL = {
    "swing": (0.187308, 0.014216),
    "coh_max": (0.999415, 0.000759),
    "early_gap_max": (1.050984, 0.045950),
}

# Frozen tail features: name -> score extractor (directions
# frozen from pilot, prereg_v0.16.0.md).
FEATURES = {
    "neg_swing": lambda c: -c["swing"],
    "neg_coh_max": lambda c: -c["coh_max"],
    "neg_gap_dmin": lambda c: -c["gap_dmin"],
    "neg_early_gap_max": lambda c: -c["early_gap_max"],
    "realized_detuning": lambda c: c["realized_detuning"],
    "gap": lambda c: c["gap"],
}
EXPLORATORY_FEATURES = {
    "beat": lambda c: c["beat"],
    "t_max": lambda c: c["t_max"],
    "bridge_disagree_max": lambda c: c["bridge_disagree_max"],
    "bridge_disagree_min": lambda c: c["bridge_disagree_min"],
    "neg_coh_min": lambda c: -c["coh_min"],
    "neg_r_min": lambda c: c["neg_r_min"],
    "neg_d_amp": lambda c: c["neg_d_amp"],
    "neg_sharp_max": lambda c: c["neg_sharp_max"],
}


def composite(c):
    """Frozen composite: mean z of (-swing, -coh_max,
    -early_gap_max) under pilot control stats."""
    return sum(-(c[k] - mu) / sd
               for k, (mu, sd) in PILOT_CTRL.items()) / 3.0


def cell(seed, detuning=0.10, t_end=700.0, width=2, dt=0.05,
         n=fp.N_DEFAULT):
    """fp.cell protocol exactly, plus channel observables.
    Equivalence test-enforced against fp.cell."""
    om = snd.detuned_omegas(n, seed, wA=gl.MEAN_TONE + detuning / 2.0,
                            wB=gl.MEAN_TONE - detuning / 2.0)
    sites = gl.bridge_sites_law(width, n, fp.AXIS)
    adj = sym.build_symmetric_sites(n, sites)
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=seed)
    cur = list(eq)
    traj = [list(cur)]
    steps = int(round((t_end - 100.0) / dt))
    snap_every = int(round(1.0 / dt))
    for st in range(1, steps + 1):
        cur = snd.step_driven(cur, adj, om, dt, 100.0 + (st - 1) * dt)
        if st % snap_every == 0:
            traj.append(list(cur))
    times = [100.0 + i for i in range(len(traj))]
    sm = pat.smooth_series(snd.d_series(traj), half=10)
    i_max = i_min = None
    for i in range(1, len(times) - 1):
        if times[i] >= 150.0 and sm[i] >= sm[i - 1] \
                and sm[i] >= sm[i + 1]:
            i_max = i
            break
    if i_max is not None:
        for i in range(i_max + 1, len(times) - 1):
            if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1]:
                i_min = i
                break
    if i_max is None:
        raise ValueError("no D local max after t=150")
    if i_min is None:
        raise ValueError("no D local min after the D max")

    def bridge_diffs(state):
        return [wh.wrap(state[n + bs] - state[bs]) for bs in sites]

    def throat_diff(state):
        return sum(bridge_diffs(state)) / len(sites)

    peaks = {}
    for label, idx in (("dmax", i_max), ("dmin", i_min)):
        _t, dev = snd.kick_dev_at(adj, om, traj[idx], times[idx],
                                  [0, 2], [1.0, 1.0], n + fp.AXIS,
                                  dt=0.05, T=20.0, seed=seed)
        peaks[label] = max(abs(d) for d in dev)
    td_max = throat_diff(traj[i_max])
    td_min = throat_diff(traj[i_min])
    f_a, f_b = snd.collective_frequencies(traj[0], traj[100],
                                          100.0, 200.0)
    early = [abs(throat_diff(traj[i]))
             for i, t in enumerate(times) if 150.0 <= t <= 250.0]
    r_a, r_b = snd.ring_orders(traj[i_max])
    diffs_max = bridge_diffs(traj[i_max])
    diffs_min = bridge_diffs(traj[i_min])

    def coh(diffs):
        return abs(sum(complex(math.cos(x), math.sin(x))
                       for x in diffs) / len(diffs))

    def disagree(diffs):
        if len(diffs) < 2:
            return 0.0
        return max(abs(wh.wrap(diffs[i] - diffs[j]))
                   for i in range(len(diffs))
                   for j in range(i + 1, len(diffs)))

    diff = peaks["dmax"] - peaks["dmin"]
    return {
        "seed": seed,
        "detuning": detuning,
        "yield": True,
        "peak_dmax": peaks["dmax"],
        "peak_dmin": peaks["dmin"],
        "peak_diff": diff,
        "failure": fp.failure_label(diff),
        "gap": abs(td_max),
        "gap_dmin": abs(td_min),
        "swing": abs(td_min) - abs(td_max),
        "beat": f_a - f_b,
        "realized_detuning": sum(om[:n]) / n - sum(om[n:]) / n,
        "early_gap_max": max(early) if early else None,
        "neg_d_amp": -(sm[i_max] - sm[i_min]),
        "neg_r_min": -min(r_a, r_b),
        "t_max": times[i_max],
        "t_min": times[i_min],
        "neg_sharp_max": -abs(sm[i_max - 1] - 2.0 * sm[i_max]
                              + sm[i_max + 1]),
        "coh_max": coh(diffs_max),
        # --- channel observables (v0.16.0 extras) ---
        "coh_min": coh(diffs_min),
        "bridge_diffs_max": diffs_max,
        "bridge_diffs_min": diffs_min,
        "bridge_disagree_max": disagree(diffs_max),
        "bridge_disagree_min": disagree(diffs_min),
        "r_a_max": r_a,
        "r_b_max": r_b,
        "d_at_max": sm[i_max],
        "d_at_min": sm[i_min],
    }


def window_cells(cells):
    lo, hi = WINDOW
    return [c for c in cells if c["yield"]
            and lo <= c["gap"] < hi]


def detonation_labels(cells):
    return [c["failure"] == "negative" for c in cells]


def gap_scales(cells):
    """M_amp / M_det / separation under the frozen
    estimators (prereg_v0.16.0.md), with bootstrap CIs."""
    sel = [c for c in cells if c["yield"]]
    out = {}
    for name, (lo, hi), centre, lab in (
            ("m_amp", AMP_WINDOW, 1.03,
             lambda c: 1.0 if c["failure"] else 0.0),
            ("m_det", DET_WINDOW, 1.11,
             lambda c: 1.0 if c["failure"] == "negative" else 0.0)):
        win = [c for c in sel if lo <= c["gap"] < hi]
        xs = [c["gap"] for c in win]
        ys = [lab(c) for c in win]
        fit = ss.fit_logistic(xs, ys, centre=centre)
        ci = ss.logistic_bootstrap_ci(xs, ys, centre=centre,
                                      seed=NULL_SEED)
        out[name] = {
            "window": [lo, hi], "n": len(win),
            "positives": int(sum(ys)),
            "slope": fit["slope"],
            "midpoint": fit["midpoint"],
            "width10_90": fit["width10_90"],
            "midpoint_ci95": ci["midpoint_ci95"],
            "width_ci95": ci["width_ci95"],
            "bootstrap_skipped": ci["skipped"],
        }
    ma, md = out["m_amp"]["midpoint"], out["m_det"]["midpoint"]
    out["separation"] = (md - ma) if (ma is not None
                                      and md is not None) else None
    return out


# ----------------------------------------------------------------------
# Vectorized batch replica of cell() (numpy, float64). Identical
# protocol/math; summation order differs from the pure-Python loop,
# so equivalence is validated numerically against fp.cell on probe
# seeds (test_tail.py) and disclosed in prereg_v0.16.0.md amendment.
# Added after CPU contention made the pure-Python cell impractical
# at n=5000; no scored result had been seen when it was adopted.
# ----------------------------------------------------------------------

def _adj_arrays(width=2, n=fp.N_DEFAULT):
    import numpy as np
    sites = gl.bridge_sites_law(width, n, fp.AXIS)
    adj = sym.build_symmetric_sites(n, sites)
    deg = max(len(a) for a in adj)
    nbr = np.zeros((len(adj), deg), dtype=int)
    kap = np.zeros((len(adj), deg))
    off = np.zeros((len(adj), deg))
    for i, lst in enumerate(adj):
        for k, (j, kk, o) in enumerate(lst):
            nbr[i, k] = j
            kap[i, k] = kk
            off[i, k] = o
    return sites, nbr, kap, off


def _step_batch(phases, omega, nbr, kap, off, dt):
    import numpy as np
    diff = phases[:, nbr] - phases[:, :, None] + off[None]
    return phases + dt * (omega + np.sum(kap[None] * np.sin(diff),
                                         axis=2))


def cells_batch(seeds, detuning=0.10, t_end=700.0, width=2,
                dt=0.05, n=fp.N_DEFAULT):
    """Batch replica of cell() for a list of seeds at one
    detuning. Returns list of cell dicts (same keys), with
    yield=False entries for non-yield seeds."""
    import numpy as np
    seeds = list(seeds)
    sites, nbr, kap, off = _adj_arrays(width, n)
    omega = np.array([
        snd.detuned_omegas(n, s, wA=gl.MEAN_TONE + detuning / 2.0,
                           wB=gl.MEAN_TONE - detuning / 2.0)
        for s in seeds])
    phases = np.zeros((len(seeds), 2 * n))
    for _ in range(int(round(100.0 / 0.1))):
        phases = _step_batch(phases, omega, nbr, kap, off, 0.1)
    traj = [phases.copy()]
    steps = int(round((t_end - 100.0) / dt))
    snap_every = int(round(1.0 / dt))
    for st in range(1, steps + 1):
        phases = _step_batch(phases, omega, nbr, kap, off, dt)
        if st % snap_every == 0:
            traj.append(phases.copy())
    traj = np.array(traj)                    # (T, B, 2n)
    times = 100.0 + np.arange(len(traj), dtype=float)
    dser = np.abs(np.mean(np.exp(1j * traj), axis=2))   # (T, B)
    sm = np.empty_like(dser)
    csum = np.vstack([np.zeros((1, dser.shape[1])),
                      np.cumsum(dser, axis=0)])
    for i in range(len(dser)):
        lo, hi = max(0, i - 10), min(len(dser), i + 11)
        sm[i] = (csum[hi] - csum[lo]) / (hi - lo)

    def wrap(x):
        return (x + math.pi) % (2.0 * math.pi) - math.pi

    def bridge_diffs(state):                # state (B, 2n)
        return wrap(state[:, [n + bs for bs in sites]]
                    - state[:, list(sites)])

    extrema = []
    for b in range(len(seeds)):
        s = sm[:, b]
        i_max = i_min = None
        for i in range(1, len(times) - 1):
            if times[i] >= 150.0 and s[i] >= s[i - 1] \
                    and s[i] >= s[i + 1]:
                i_max = i
                break
        if i_max is not None:
            for i in range(i_max + 1, len(times) - 1):
                if s[i] <= s[i - 1] and s[i] <= s[i + 1]:
                    i_min = i
                    break
        extrema.append((i_max, i_min))

    # Batched kick twins per extremum.
    peaks = {}
    read = n + fp.AXIS
    kick_steps = int(round(20.0 / 0.05))
    for label, which in (("dmax", 0), ("dmin", 1)):
        base = np.array([traj[extrema[b][which], b]
                         if extrema[b][which] is not None
                         else traj[0, b]
                         for b in range(len(seeds))])
        kt = base.copy()
        kt[:, 0] += 1.0
        kt[:, 2] += 1.0
        peak = np.zeros(len(seeds))
        for st in range(kick_steps + 1):
            dev = np.abs(wrap(kt[:, read] - base[:, read]))
            peak = np.maximum(peak, dev)
            if st == kick_steps:
                break
            base = _step_batch(base, omega, nbr, kap, off, 0.05)
            kt = _step_batch(kt, omega, nbr, kap, off, 0.05)
        peaks[label] = peak

    # Early throat-gap max, vectorized over snapshots 50..150
    # (times 150..250).
    early_diffs = bridge_diffs(
        traj[50:151].reshape(-1, 2 * n)).reshape(
            101, len(seeds), len(sites))
    early_max = np.max(np.abs(np.mean(early_diffs, axis=2)),
                       axis=0)

    out = []
    for b, seed in enumerate(seeds):
        i_max, i_min = extrema[b]
        if i_max is None or i_min is None:
            out.append({"seed": seed, "yield": False,
                        "failure": "non_yield",
                        "error": "no extrema"})
            continue
        s = sm[:, b]
        diffs_max = bridge_diffs(traj[i_max, b:b + 1])[0]
        diffs_min = bridge_diffs(traj[i_min, b:b + 1])[0]
        td_max = float(np.mean(diffs_max))
        td_min = float(np.mean(diffs_min))
        f_a = float(np.mean((traj[100, b, :n] - traj[0, b, :n])
                            / 100.0))
        f_b = float(np.mean((traj[100, b, n:] - traj[0, b, n:])
                            / 100.0))
        r_a = float(abs(np.mean(np.exp(1j * traj[i_max, b, :n]))))
        r_b = float(abs(np.mean(np.exp(1j * traj[i_max, b, n:]))))

        def coh(diffs):
            return float(abs(np.mean(np.exp(1j * diffs))))

        def disagree(diffs):
            if len(diffs) < 2:
                return 0.0
            return max(abs(wrap(diffs[i] - diffs[j]))
                       for i in range(len(diffs))
                       for j in range(i + 1, len(diffs)))

        diff = float(peaks["dmax"][b] - peaks["dmin"][b])
        om = omega[b]
        out.append({
            "seed": seed, "detuning": detuning, "yield": True,
            "peak_dmax": float(peaks["dmax"][b]),
            "peak_dmin": float(peaks["dmin"][b]),
            "peak_diff": diff,
            "failure": fp.failure_label(diff),
            "gap": abs(td_max), "gap_dmin": abs(td_min),
            "swing": abs(td_min) - abs(td_max),
            "beat": f_a - f_b,
            "realized_detuning": float(np.mean(om[:n])
                                       - np.mean(om[n:])),
            "early_gap_max": float(early_max[b]),
            "neg_d_amp": -(float(s[i_max]) - float(s[i_min])),
            "neg_r_min": -min(r_a, r_b),
            "t_max": float(times[i_max]),
            "t_min": float(times[i_min]),
            "neg_sharp_max": -abs(float(s[i_max - 1])
                                  - 2.0 * float(s[i_max])
                                  + float(s[i_max + 1])),
            "coh_max": coh(diffs_max),
            "coh_min": coh(diffs_min),
            "bridge_diffs_max": [float(x) for x in diffs_max],
            "bridge_diffs_min": [float(x) for x in diffs_min],
            "bridge_disagree_max": disagree(diffs_max),
            "bridge_disagree_min": disagree(diffs_min),
            "r_a_max": r_a, "r_b_max": r_b,
            "d_at_max": float(s[i_max]),
            "d_at_min": float(s[i_min]),
        })
    return out
