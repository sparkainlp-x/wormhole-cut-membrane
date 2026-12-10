# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.3.0: independent-noise twin runs.

The v0.2.0 twin runs shared ONE noise path between the kicked and
unkicked runs (same rng seed), so the noise cancelled to first order
and the pulse looked immune to junction heat. Here the two runs draw
INDEPENDENT noise paths (different rng seeds), which is the realistic
setting: two separate physical runs cannot share their thermal noise.

Because the deviation is now the difference of two independently
noisy trajectories, a per-seed peak measures noise, not signal. The
signal statistic is therefore the peak of the ENSEMBLE-MEAN deviation
series (the coherent pulse survives averaging; the independent noise
differences average toward zero), with a kick=0 null control run under
the same seeds and noise to measure the residual floor.

Classical toy only. Stdlib only. Reuses wormhole.py (v0.1.0, frozen)
and junction_heat.py (v0.2.0, frozen) for graphs, site sets, dynamics.
"""
import math

import wormhole as wh


def kick_pair_dev(adj, omega, inject, read, kick, dt, T, seed, noise,
                  noise_offset=10000):
    """One independent-noise twin pair.

    Base run: noise rng seed `seed`. Kicked run: noise rng seed
    `seed + noise_offset`. Same omega, same init except the kick.
    run_trajectory draws its rng only for noise (init is given), so
    different seeds mean independent noise paths and nothing else.
    Returns (times, dev series at the read site).
    """
    steps = int(T / dt)
    n = len(adj)
    init = [0.0] * n
    base = wh.run_trajectory(adj, omega, steps, dt, noise, seed,
                             init=init)
    kicked_init = list(init)
    kicked_init[inject] += kick
    kick_traj = wh.run_trajectory(adj, omega, steps, dt, noise,
                                  seed + noise_offset, init=kicked_init)
    dev = [wh.wrap(kick_traj[t][read] - base[t][read])
           for t in range(steps + 1)]
    times = [t * dt for t in range(steps + 1)]
    return times, dev


def ensemble_kick(adj, inject, read, kick, dt, T, seeds, noise,
                  noise_offset=10000, window=1.0):
    """Run one independent-noise twin pair per seed and average the
    deviation series. Omega is per-seed, exactly as in v0.2.0
    (wh.omegas(n, seed)). Returns a dict of measured statistics.

    - peak_mean_dev / signed_mean_dev: peak and signed extremum of the
      ensemble-mean deviation series over t in [0, window].
    - peak_perseed_mean: mean over seeds of the per-seed windowed peak
      (the v0.2.0 statistic, reported for comparison; under
      independent noise it measures the noise floor, not the pulse).
    - late_max_perseed_mean: mean over seeds of max |dev| over
      (window, T] (chaotic divergence diagnostic, v0.2.0 style).
    - late_max_mean_dev: max |mean dev| over (window, T] — if the
      divergence is incoherent noise it averages down; if it is a
      coherent late signal it does not.
    - late_mean_abs_mean_dev: mean |mean dev| over (window, T].
    - transit_0.05 / transit_0.10: first time |mean dev| crosses the
      threshold inside the window, else None.
    - near_wrap_frac: fraction of per-seed dev samples with |dev| >
      2.5 rad (wrapping regime; the mean of wrapped values is only
      trusted while this is small).
    """
    steps = int(T / dt)
    n = len(adj)
    wsteps = int(window / dt)
    n_seeds = len(seeds)
    mean_dev = [0.0] * (steps + 1)
    per_seed_peaks = []
    per_seed_lates = []
    near_wrap = 0
    total_samples = 0
    for s in seeds:
        om = wh.omegas(n, seed=s)
        _times, dev = kick_pair_dev(adj, om, inject, read, kick, dt, T,
                                    s, noise, noise_offset)
        for t in range(steps + 1):
            mean_dev[t] += dev[t] / n_seeds
            if abs(dev[t]) > 2.5:
                near_wrap += 1
            total_samples += 1
        win = dev[:wsteps + 1]
        if kick == 0.0:
            per_seed_peaks.append(0.0)
            per_seed_lates.append(0.0)
        else:
            per_seed_peaks.append(max(abs(d) for d in win) / kick)
            per_seed_lates.append(
                max(abs(d) for d in dev[wsteps + 1:]) / kick
                if len(dev) > wsteps + 1 else 0.0)
    win_mean = mean_dev[:wsteps + 1]
    if kick == 0.0:
        peak_mean = max(abs(d) for d in win_mean)
        signed_mean = max(win_mean, key=lambda d: abs(d))
    else:
        peak_mean = max(abs(d) for d in win_mean) / kick
        signed_mean = max(win_mean, key=lambda d: abs(d)) / kick
    late_mean = mean_dev[wsteps + 1:]
    if kick == 0.0:
        late_max_mean = max(abs(d) for d in late_mean) if late_mean else 0.0
        late_mean_abs = (sum(abs(d) for d in late_mean) / len(late_mean)
                         if late_mean else 0.0)
    else:
        late_max_mean = (max(abs(d) for d in late_mean) / kick
                         if late_mean else 0.0)
        late_mean_abs = ((sum(abs(d) for d in late_mean) / len(late_mean))
                         / kick if late_mean else 0.0)
    times = [t * dt for t in range(steps + 1)]
    t05 = wh.transit_time(times[:wsteps + 1], win_mean, 0.05 * kick
                          if kick != 0.0 else 0.05)
    t10 = wh.transit_time(times[:wsteps + 1], win_mean, 0.10 * kick
                          if kick != 0.0 else 0.10)
    return {
        "peak_mean_dev": peak_mean,
        "signed_mean_dev": signed_mean,
        "peak_perseed_mean": (sum(per_seed_peaks) / len(per_seed_peaks)
                              if per_seed_peaks else 0.0),
        "per_seed_peaks": per_seed_peaks,
        "late_max_perseed_mean": (sum(per_seed_lates)
                                  / len(per_seed_lates)
                                  if per_seed_lates else 0.0),
        "late_max_mean_dev": late_max_mean,
        "late_mean_abs_mean_dev": late_mean_abs,
        "transit_0.05": t05,
        "transit_0.10": t10,
        "near_wrap_frac": near_wrap / total_samples if total_samples else 0.0,
        "mean_dev": mean_dev,
        "times": times,
    }


def plateau_mean(mean_dev, times, t0=0.5, t1=1.0):
    """Mean of a deviation series over t in [t0, t1]. The noiseless
    pulse is a persistent phase shift (it plateaus, it does not decay),
    so the plateau mean is the stable signal statistic: it averages
    the coherent pulse over time as well as over seeds."""
    seg = [d for d, t in zip(mean_dev, times) if t0 <= t <= t1]
    return sum(seg) / len(seg) if seg else 0.0


def noiseless_template(adj, omega_seed, inject, read, kick=1.0, dt=0.05,
                       T=1.0):
    """The noiseless pulse shape (v0.1.0 kick_response, zero noise),
    as a template for the exploratory amplitude statistic."""
    n = len(adj)
    om = wh.omegas(n, seed=omega_seed)
    times, dev = wh.kick_response(adj, om, inject, read, kick, dt,
                                  T, seed=omega_seed)
    return times, dev


def template_amplitude(mean_dev, template, kick=1.0):
    """Least-squares amplitude of `template` in `mean_dev` over the
    template's grid: <mean_dev, template> / <template, template>,
    divided by the kick. Exploratory only, unscored."""
    num = sum(m * t for m, t in zip(mean_dev, template))
    den = sum(t * t for t in template)
    if den <= 0.0:
        return 0.0
    return (num / den) / kick
