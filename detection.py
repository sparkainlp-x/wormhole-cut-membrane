# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.4.0: single-shot detection threshold.

v0.3.0 showed the throat pulse survives independent noise exactly in
the 256-seed ensemble mean (97% at sigma_j = 1.0) while a single noisy
run is blind (per-seed peak 1.28). This module turns that qualitative
lesson into a quantitative detection law: how many independent runs
S_needed must be averaged for the pulse (or the twist flip) to clear
a 3-sigma bar against the kick=0 null, at each junction-heat sigma_j.

It also carries the v0.3.0 methods fix: omega must NOT share its rng
stream with the base run's noise. In v0.3.0 `wh.omegas(n, seed=s)` and
`run_trajectory(seed=s)` drew from the same seed, so the base noise
correlated with omega and the kick=0 null plateau sat at +0.01..+0.04
instead of zero. Here omega is seeded from s + OMEGA_OFFSET (a large
constant disjoint from the noise seeds s and s + 10000), so omega,
base noise, and kicked noise are three independent streams. The old
path (omega seed s) is kept, untouched, for the replication check in
claim D6 — it must reproduce the v0.3.0 excesses exactly.

Classical toy only. Stdlib only. Reuses wormhole.py (v0.1.0, frozen),
junction_heat.py (v0.2.0, frozen) and independent_noise.py (v0.3.0,
frozen) for graphs, site sets, dynamics and the twin-pair primitive.
No scored function in those modules is edited.
"""
import math
import random

import wormhole as wh
import independent_noise as ino

# Omega stream offset. Noise seeds are s (base) and s + 10000 (kicked);
# omega seeds are s + 777777, disjoint from both, so the three streams
# are independent. 777777 is far outside every seed block used
# (0..5, 20000..20255, 30000..30031 pilot) and far from the 10000
# noise offset, so no stream can collide with another.
OMEGA_OFFSET = 777777
NOISE_OFFSET = 10000


def per_seed_plateaus(adj, inject, read, kick, dt, T, seeds, noise,
                      noise_offset=NOISE_OFFSET, omega_offset=None,
                      t0=0.5, t1=1.0):
    """Per-seed plateau values of the read-site deviation.

    One independent-noise twin pair per seed (base noise seed s,
    kicked noise seed s + noise_offset), exactly as in v0.3.0, but
    returning the plateau of EACH seed's deviation series instead of
    only the ensemble mean. Plateau = mean dev over t in [t0, t1].

    omega_offset=None reproduces the v0.3.0 path exactly (omega seed
    s, shared with the base noise stream). omega_offset=OMEGA_OFFSET
    is the v0.4.0 fix (omega seed s + OMEGA_OFFSET, independent of
    both noise streams). Returns a list of floats, one per seed.
    """
    n = len(adj)
    out = []
    for s in seeds:
        om_seed = s if omega_offset is None else s + omega_offset
        om = wh.omegas(n, seed=om_seed)
        times, dev = ino.kick_pair_dev(adj, om, inject, read, kick,
                                       dt, T, s, noise, noise_offset)
        out.append(ino.plateau_mean(dev, times, t0, t1))
    return out


def mean(xs):
    return sum(xs) / len(xs)


def sample_var(xs):
    """Sample variance (ddof=1). 0.0 for a single sample."""
    n = len(xs)
    if n < 2:
        return 0.0
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (n - 1)


def s_needed(mean_sig, var_sig, mean_null, var_null, z=3.0):
    """Batch size S at which the signal clears a z-sigma bar.

    Detection at batch size S when
        |mean_sig - mean_null| >= z * sqrt(var_sig/S + var_null/S),
    so S_needed = ceil(z^2 * (var_sig + var_null)
                       / (mean_sig - mean_null)^2).
    Returns math.inf when the means coincide (no finite batch ever
    detects) and 1 when the formula gives < 1.
    """
    diff = abs(mean_sig - mean_null)
    if diff <= 0.0:
        return math.inf
    val = (z * z) * (var_sig + var_null) / (diff * diff)
    return max(1, math.ceil(val))


def z_at_s(mean_sig, var_sig, mean_null, var_null, s):
    """Detection significance (in sigma) of the mean difference at
    batch size S: |diff| / sqrt(var_sig/S + var_null/S)."""
    if s <= 0:
        return 0.0
    se = math.sqrt((var_sig + var_null) / s)
    if se <= 0.0:
        return math.inf if mean_sig != mean_null else 0.0
    return abs(mean_sig - mean_null) / se


def detection_stats(sig_samples, null_samples, z=3.0):
    """Full detection summary for one arm pair.

    sig_samples / null_samples: per-seed plateau lists (same seeds).
    Returns means, sample variances, mean difference, S_needed
    (unpaired formula, the scored statistic), z at S = len(samples),
    and the PAIRED excess (per-seed sig - null, same seed) as a
    diagnostic: the paired samples share the base trajectory, so
    their variance is smaller — the unpaired formula is conservative
    against it, and the paired number is reported, never scored.
    """
    ms = mean(sig_samples)
    mn = mean(null_samples)
    vs = sample_var(sig_samples)
    vn = sample_var(null_samples)
    paired = [a - b for a, b in zip(sig_samples, null_samples)]
    return {
        "mean_sig": ms,
        "mean_null": mn,
        "var_sig": vs,
        "var_null": vn,
        "sd_sig": math.sqrt(vs),
        "sd_null": math.sqrt(vn),
        "diff": ms - mn,
        "s_needed": s_needed(ms, vs, mn, vn, z),
        "z_at_full_s": z_at_s(ms, vs, mn, vn, len(sig_samples)),
        "paired_mean": mean(paired),
        "paired_var": sample_var(paired),
        "paired_s_needed": s_needed(mean(paired), sample_var(paired),
                                    0.0, 0.0, z),
        "n": len(sig_samples),
    }


def bootstrap_clear_fraction(sig_samples, null_samples, s, n_boot=200,
                             seed=12345):
    """Empirical check of the analytic S_needed.

    Draw n_boot random subsets of size s (without replacement) from
    each arm's per-seed plateaus, and report the fraction whose mean
    difference clears the 3-sigma bar
        |mean_sig_sub - mean_null_sub|
            >= 3 * sqrt((var_sig + var_null) / s),
    with var_sig / var_null the FULL-sample variances. At
    s = S_needed the analytic bar sits exactly at the true
    difference, so the fraction should be ~0.5 for near-Gaussian
    samples (the subset difference is centred on the true
    difference with sd equal to the bar / 3). A fraction far from
    0.5 at s = S_needed, or a non-monotone fraction vs s, flags the
    analytic formula as approximate (e.g. heavy-tailed samples) and
    the bootstrap becomes the real test.
    """
    if s <= 0 or s > min(len(sig_samples), len(null_samples)):
        return 0.0
    vs = sample_var(sig_samples)
    vn = sample_var(null_samples)
    bar = 3.0 * math.sqrt((vs + vn) / s)
    rng = random.Random(seed)
    hits = 0
    for _ in range(n_boot):
        sub_s = rng.sample(sig_samples, s)
        sub_n = rng.sample(null_samples, s)
        if abs(mean(sub_s) - mean(sub_n)) >= bar:
            hits += 1
    return hits / n_boot


def empirical_s_needed(sig_samples, null_samples, s_grid, n_boot=200,
                       seed=12345, frac=0.8):
    """Smallest S in s_grid whose bootstrap clear fraction reaches
    `frac` (default 0.8). Diagnostic only — the scored S_needed is
    the analytic formula. Returns None if no grid value reaches it."""
    for s in sorted(s_grid):
        if bootstrap_clear_fraction(sig_samples, null_samples, s,
                                    n_boot, seed) >= frac:
            return s
    return None


def distribution_stats(xs):
    """Shape diagnostics for a per-seed plateau sample: skew and
    excess kurtosis (0 for Gaussian), min/max, and the fraction of
    samples with |x| > 2.5 rad (near-wrap territory for a plateau).
    Heavy tails / large kurtosis at high sigma mean the 3-sigma
    formula (which assumes the subset mean is near-Gaussian) is
    approximate there and the bootstrap is the real test.
    """
    n = len(xs)
    m = mean(xs)
    var = sample_var(xs)
    sd = math.sqrt(var) if var > 0.0 else 0.0
    if sd <= 0.0:
        return {"mean": m, "sd": 0.0, "skew": 0.0, "excess_kurtosis": 0.0,
                "min": m, "max": m, "frac_abs_gt_2.5": 0.0}
    m3 = sum(((x - m) / sd) ** 3 for x in xs) / n
    m4 = sum(((x - m) / sd) ** 4 for x in xs) / n
    return {
        "mean": m,
        "sd": sd,
        "skew": m3,
        "excess_kurtosis": m4 - 3.0,
        "min": min(xs),
        "max": max(xs),
        "frac_abs_gt_2.5": sum(1 for x in xs if abs(x) > 2.5) / n,
    }


def loglog_slope(sigmas, s_values):
    """Least-squares slope of log(S_needed) vs log(sigma_j): the
    power-law exponent if S_needed ~ sigma^p. Needs >= 2 points."""
    if len(sigmas) < 2:
        return 0.0
    lx = [math.log(s) for s in sigmas]
    ly = [math.log(v) for v in s_values]
    mx = mean(lx)
    my = mean(ly)
    sxx = sum((x - mx) ** 2 for x in lx)
    if sxx <= 0.0:
        return 0.0
    return (sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / sxx)
