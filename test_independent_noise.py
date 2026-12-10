# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.3.0 (independent-noise twin
runs). Stdlib + pytest. Deterministic."""
import math

import wormhole as wh
import junction_heat as jh
import independent_noise as ino


def test_independent_pair_differs_from_common():
    # Same seeds, same noise: the independent pair (different rng
    # seeds per run) must NOT reproduce the common-noise pair.
    n = 12
    adj = wh.build_two_ring(n, "throat", 1.0)
    om = wh.omegas(2 * n, seed=1)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    _t, dev_ind = ino.kick_pair_dev(adj, om, 0, n, 1.0, 0.05, 5.0, 1,
                                    noise)
    # Common-noise dev series, built the same way v0.2.0 did it:
    # both runs share rng seed 1.
    steps = int(5.0 / 0.05)
    init = [0.0] * (2 * n)
    base = wh.run_trajectory(adj, om, steps, 0.05, noise, 1, init=init)
    kicked_init = list(init)
    kicked_init[0] += 1.0
    kick_traj = wh.run_trajectory(adj, om, steps, 0.05, noise, 1,
                                  init=kicked_init)
    dev_com = [wh.wrap(kick_traj[t][n] - base[t][n])
               for t in range(steps + 1)]
    assert dev_ind != dev_com
    # The two designs genuinely diverge by late times.
    assert max(abs(a - b) for a, b in zip(dev_ind, dev_com)) > 0.5


def test_noise_offset_changes_pair():
    # Two different noise offsets give different deviation series
    # under noise (the offset selects the kicked run's noise path).
    n = 12
    adj = wh.build_two_ring(n, "throat", 1.0)
    om = wh.omegas(2 * n, seed=2)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    _t, a = ino.kick_pair_dev(adj, om, 0, n, 1.0, 0.05, 5.0, 2, noise,
                              noise_offset=10000)
    _t, b = ino.kick_pair_dev(adj, om, 0, n, 1.0, 0.05, 5.0, 2, noise,
                              noise_offset=20000)
    assert a != b


def test_zero_kick_null_plateau_small():
    # Kick=0 null: the plateau of the ensemble-mean deviation is near
    # zero (small systematic offset only), at S=32, sigma 0.5.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 0.5)
    r = ino.ensemble_kick(adj, 0, n, 0.0, 0.05, 1.0,
                          list(range(32)), noise, window=1.0)
    plat = ino.plateau_mean(r["mean_dev"], r["times"], 0.5, 1.0)
    assert abs(plat) < 0.05
    assert all(math.isfinite(d) for d in r["mean_dev"])


def test_noiseless_ensemble_reproduces_v010():
    # Zero noise: independent vs common makes no difference — the
    # ensemble must reproduce the v0.1.0 throat pulse (plateau 0.219,
    # peak 0.222).
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    r = ino.ensemble_kick(adj, 0, n, 1.0, 0.05, 1.0, list(range(6)),
                          [0.0] * (2 * n), window=1.0)
    plat = ino.plateau_mean(r["mean_dev"], r["times"], 0.5, 1.0)
    assert 0.20 < plat < 0.24
    assert 0.20 < r["peak_mean_dev"] < 0.25


def test_plateau_mean_known_series():
    times = [i * 0.05 for i in range(21)]
    dev = [0.05 * i for i in range(21)]  # 0.0 .. 1.0 over [0, 1]
    # plateau over [0.5, 1.0]: values 0.5..1.0, mean 0.75
    assert abs(ino.plateau_mean(dev, times, 0.5, 1.0) - 0.75) < 1e-9


def test_template_amplitude():
    tmpl = [0.0, 0.1, 0.2, 0.2, 0.2]
    assert abs(ino.template_amplitude(tmpl, tmpl) - 1.0) < 1e-9
    assert abs(ino.template_amplitude([0.0] * 5, tmpl)) < 1e-9
    half = [0.5 * v for v in tmpl]
    assert abs(ino.template_amplitude(half, tmpl) - 0.5) < 1e-9


def test_ensemble_determinism():
    n = 12
    adj = wh.build_two_ring(n, "single", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    a = ino.ensemble_kick(adj, 0, n, 1.0, 0.05, 1.0, list(range(8)),
                          noise, window=1.0)
    b = ino.ensemble_kick(adj, 0, n, 1.0, 0.05, 1.0, list(range(8)),
                          noise, window=1.0)
    assert a["mean_dev"] == b["mean_dev"]
    assert a["peak_mean_dev"] == b["peak_mean_dev"]


def test_stability_at_max_sigma():
    # Highest sigma used in v0.3.0 (2.0, junction heat): all ensemble
    # values finite, near-wrap fraction in [0, 1].
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 2.0)
    r = ino.ensemble_kick(adj, 0, n, 1.0, 0.05, 1.0, list(range(8)),
                          noise, window=1.0)
    assert all(math.isfinite(d) for d in r["mean_dev"])
    assert math.isfinite(r["peak_mean_dev"])
    assert 0.0 <= r["near_wrap_frac"] <= 1.0
    edges = wh.lattice_edges_2d(6, 8)
    adj2 = wh.lattice_adj(48, edges, kappa=1.0)
    o = jh.run_crystallization_sites(
        adj2, edges, 1.0, jh.noise_list(48, jh.hot_patch_2d(), 3.0),
        dt=0.05, T=15.0, seed=0)
    assert 0.0 <= o <= 1.0
