# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.12.0: the gate-size law.

v0.10.0 E1 (exploratory, 6 seeds) found the width-2 phase-gate
difference tracks the throat phase gap essentially monotonically:
the more misaligned the throat at the D-max kick, the bigger the
gate. v0.10.0 also found the gate reverses at width 4 and dies at
width 8, while the gap shrinks with width -- so width and gap
covary, and the width sweep alone cannot say whether the gap
explains the reversal. The pilots for this version (prereg) add
the decisive arm: move the gap at FIXED width by detuning. At
matched gap (~0.36) the w2 gate (detuning 0.050) is positive and
the w4 gate (detuning 0.075) is negative -- the gap sets the size
within a width, the width sets the sign. This module measures
that law on fresh seeds.

Definitions (frozen in prereg_v0.12.0.md): diff = peak_dmax -
peak_dmin under the exact v0.10.0 gate protocol; gap =
|dmax_throat|, the mean bridge phase difference magnitude at the
D-max kick. Width 6 (first three mirror pairs) is new here; the
generalized gate reproduces phase.gate_width exactly at widths
1/2/4/8 and detuning 0.10 (test-enforced).

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. D is geometric overlap/order only. No Phi. Stdlib only.
Reuses wormhole.py (v0.1.0, frozen), symmetric.py (v0.5.0),
sound.py (v0.7.0), pattern.py (v0.9.0) and phase.py (v0.10.0).
No scored function in those modules is edited.
"""
import math

import wormhole as wh
import symmetric as sym
import sound as snd
import pattern as pat

N_DEFAULT = 48
AXIS = 1
MEAN_TONE = 0.5
DETUNING_DEFAULT = 0.10     # the v0.10.0 protocol (wA .55, wB .45)
WIDTHS = (1, 2, 4, 6, 8)


def mean(xs):
    return sum(xs) / len(xs)


def sample_sd(xs):
    """Sample standard deviation (ddof=1). 0.0 for < 2 samples."""
    n = len(xs)
    if n < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def bridge_sites_law(width, n=N_DEFAULT, axis=AXIS):
    """Bridge sites for widths 1/2/4/6/8: width 1 is the single
    bridge at axis-1; even widths take the first width//2 mirror
    pairs. Widths 1/2/4/8 agree with sym.bridge_sites exactly;
    width 6 is the new interpolation between the reversal (4)
    and the death (8). Other widths raise."""
    if width == 1:
        return [(axis - 1) % n]
    if width in (2, 4, 6, 8):
        out = []
        for pair in sym.mirror_pairs(n, axis)[:width // 2]:
            out.extend(pair)
        return out
    raise ValueError("gate-law width must be 1, 2, 4, 6 or 8, "
                     "got %r" % (width,))


def gate_law(seed, width, detuning=DETUNING_DEFAULT, t_end=700.0,
             dt=0.05, n=N_DEFAULT):
    """Phase-gated transmission, generalized over width (incl. 6)
    and detuning. Identical protocol to phase.gate_width (v0.10.0)
    at detuning 0.10 and widths 1/2/4/8: noiseless equilibration
    to t = 100, snapshots every 1.0, D smoothed (half-width 10),
    first local max after t = 150, first local min after it,
    Delta = 0 kick at each (injects [0, 2], +1.0 rad each), read
    B1, T = 20, dt = 0.05. Omegas: ring A centre 0.5+detuning/2,
    ring B centre 0.5-detuning/2, spread 0.05 (detuning 0.10 is
    exactly v0.10.0's wA = 0.55, wB = 0.45). Returns kick times,
    throat phase differences, peaks, diff, gap = |dmax_throat|,
    swing, and the beat (collective-frequency difference over
    [100, 200] of the same run's snapshots). Raises ValueError if
    no adjacent extrema exist in the window (locked throat)."""
    w_a = MEAN_TONE + detuning / 2.0
    w_b = MEAN_TONE - detuning / 2.0
    om = snd.detuned_omegas(n, seed, wA=w_a, wB=w_b)
    sites = bridge_sites_law(width, n, AXIS)
    adj = sym.build_symmetric_sites(n, sites)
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
    # Beat from the same trajectory: snapshots at t=100 and t=200
    # are traj[0] and traj[100] (1.0 spacing from t_eq = 100).
    f_a, f_b = snd.collective_frequencies(traj[0], traj[100],
                                          100.0, 200.0)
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
        "gap": abs(out["dmax"]["throat_diff"]),
        "gap_dmin": abs(out["dmin"]["throat_diff"]),
        "swing": abs(out["dmin"]["throat_diff"])
                 - abs(out["dmax"]["throat_diff"]),
        "beat": f_a - f_b,
        "d_smooth_sd": d_sd,
    }


# ----------------------------------------------------------------------
# Law statistics: Pearson, Spearman (average ranks for ties), OLS.
# ----------------------------------------------------------------------

def pearson(xs, ys):
    """Pearson correlation. 0.0 if either side has zero variance."""
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs)
                    * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0.0 else 0.0


def _ranks(xs):
    """Average ranks (1-based), ties share the mean rank."""
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    """Spearman rank correlation (Pearson on average ranks)."""
    return pearson(_ranks(xs), _ranks(ys))


def ols(xs, ys):
    """Least-squares (slope, intercept) of ys on xs."""
    mx, my = mean(xs), mean(ys)
    den = sum((x - mx) ** 2 for x in xs)
    slope = (sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den
             if den > 0.0 else 0.0)
    return slope, my - slope * mx


def law_stats(cells):
    """Law summary for a list of gate cells (dicts with peak_diff
    and gap, yielding cells only): n, mean diff/gap, sd diff,
    Pearson, Spearman, OLS slope/intercept, zero-crossing gap."""
    diffs = [c["peak_diff"] for c in cells]
    gaps = [c["gap"] for c in cells]
    slope, intercept = ols(gaps, diffs)
    return {
        "n": len(cells),
        "mean_diff": mean(diffs),
        "sd_diff": sample_sd(diffs),
        "mean_gap": mean(gaps),
        "pearson": pearson(gaps, diffs),
        "spearman": spearman(gaps, diffs),
        "slope": slope,
        "intercept": intercept,
        "zero_crossing_gap": (-intercept / slope
                              if slope != 0.0 else None),
    }
