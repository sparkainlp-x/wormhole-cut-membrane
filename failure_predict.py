# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.13.0: predicting the failure-mode seeds.

v0.12.0 measured the gate-size law and its failure mode: at
width 2, detuning 0.10 the typical seed obeys the law tightly,
but ~1-2 seeds in 12 mislabel the beat extrema or detonate,
and the all-seeds law (L1/L7) failed both seed blocks. This
module tests whether those failure seeds are predictable BEFORE
the gate is measured, from the pre-gate state alone: the seed's
omega draw and the pre-kick trajectory. Pilot on the 30
already-measured cells (prereg_v0.13.0.md): failures are the
high-realized-detuning draws -- gap AUC 1.000, beat and
realized detuning AUC 0.981, swing outside the typical band on
both sides. Scored out-of-sample on fresh seeds 60-155 (fit
60-107, test 108-155), plus a paired detuning-boundary arm.

Failure label (frozen): peak_diff < 0 (negative) or
peak_diff > 0.020 (amplified); non-yield counts as failure in
rates, excluded from AUC. No predictor uses any kick/peak
quantity. The cell protocol is gate_law.gate_law exactly
(test-enforced against it at detuning 0.10).

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. D is geometric overlap/order only. No Phi. Stdlib only.
Reuses wormhole.py, symmetric.py, sound.py, pattern.py and
gate_law.py. No scored function in those modules is edited.
"""
import math

import wormhole as wh
import symmetric as sym
import sound as snd
import pattern as pat
import gate_law as gl

N_DEFAULT = 48
AXIS = 1
WIDTH = 2
FAIL_HIGH = 0.020          # amplified threshold (frozen)
GAP_THRESHOLD = 1.04       # frozen from pilot separation
PREDICTORS = ("gap", "beat", "realized_detuning", "early_gap_max",
              "neg_d_amp", "neg_r_min", "t_max", "swing",
              "neg_sharp_max", "coh_max")
COMPOSITE_PARTS = ("gap", "beat", "realized_detuning", "neg_d_amp")


def failure_label(diff):
    """Frozen failure label: 'negative' (diff < 0), 'amplified'
    (diff > 0.020), else None (typical)."""
    if diff < 0.0:
        return "negative"
    if diff > FAIL_HIGH:
        return "amplified"
    return None


def cell(seed, detuning=0.10, t_end=700.0, width=WIDTH, dt=0.05,
         n=N_DEFAULT):
    """One w2 gate cell with pre-gate predictors. Identical
    protocol to gate_law.gate_law (equilibration t=100, snapshots
    every 1.0, D smoothed half-width 10, first max after t=150,
    first min after it, Delta=0 kick at each, read B1=49, T=20).
    Predictors come from the omega draw and the pre-kick
    trajectory only. Raises ValueError if no adjacent extrema
    exist in the window (non-yield)."""
    om = snd.detuned_omegas(n, seed, wA=gl.MEAN_TONE + detuning / 2.0,
                            wB=gl.MEAN_TONE - detuning / 2.0)
    sites = gl.bridge_sites_law(width, n, AXIS)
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
                                  [0, 2], [1.0, 1.0], n + AXIS,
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
    coh_max = abs(sum(complex(math.cos(x), math.sin(x))
                      for x in diffs_max) / len(diffs_max))
    diff = peaks["dmax"] - peaks["dmin"]
    return {
        "seed": seed,
        "detuning": detuning,
        "yield": True,
        "peak_dmax": peaks["dmax"],
        "peak_dmin": peaks["dmin"],
        "peak_diff": diff,
        "failure": failure_label(diff),
        # --- frozen predictors (pre-kick only) ---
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
        "coh_max": coh_max,
    }


def auc(scores, labels):
    """Mann-Whitney AUC: P(score_pos > score_neg), ties 1/2.
    labels are booleans (True = failure). Returns None if either
    class is empty."""
    pos = [s for s, lab in zip(scores, labels) if lab]
    neg = [s for s, lab in zip(scores, labels) if not lab]
    if not pos or not neg:
        return None
    wins = 0.0
    for p in pos:
        for q in neg:
            if p > q:
                wins += 1.0
            elif p == q:
                wins += 0.5
    return wins / (len(pos) * len(neg))


def median(xs):
    s = sorted(xs)
    m = len(s) // 2
    return s[m] if len(s) % 2 else 0.5 * (s[m - 1] + s[m])


def swing_atypicality(cells, fit_cells):
    """|swing - median_fit(swing)| per cell (fit median frozen
    by the split, per prereg)."""
    med = median([c["swing"] for c in fit_cells])
    return [abs(c["swing"] - med) for c in cells]


def composite_fit(fit_cells):
    """Fit-half mean/population-sd per composite part."""
    stats = {}
    for k in COMPOSITE_PARTS:
        xs = [c[k] for c in fit_cells]
        mu = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs))
        stats[k] = (mu, sd if sd > 0.0 else 1.0)
    return stats


def composite_scores(cells, stats):
    """Mean of z-scores over the frozen composite parts."""
    out = []
    for c in cells:
        out.append(sum((c[k] - stats[k][0]) / stats[k][1]
                       for k in COMPOSITE_PARTS)
                   / len(COMPOSITE_PARTS))
    return out


def threshold_metrics(cells, threshold=GAP_THRESHOLD):
    """Recall/precision of the frozen rule gap > threshold on
    yielding cells. Precision is None if nothing is flagged."""
    tp = sum(1 for c in cells
             if c["gap"] > threshold and c["failure"])
    fp = sum(1 for c in cells
             if c["gap"] > threshold and not c["failure"])
    fn = sum(1 for c in cells
             if c["gap"] <= threshold and c["failure"])
    return {
        "tp": tp, "fp": fp, "fn": fn,
        "recall": tp / (tp + fn) if (tp + fn) else None,
        "precision": tp / (tp + fp) if (tp + fp) else None,
    }
