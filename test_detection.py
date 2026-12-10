# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.4.0 (detection threshold +
independent omega/noise seeding). Stdlib + pytest. Deterministic."""
import math

import wormhole as wh
import junction_heat as jh
import independent_noise as ino
import detection as det


def test_s_needed_known_variance():
    # var_sig = var_null = 1, diff = 1 -> ceil(9*2/1) = 18.
    assert det.s_needed(1.0, 1.0, 0.0, 1.0) == 18
    # diff = 3 -> ceil(9*2/9) = 2.
    assert det.s_needed(3.0, 1.0, 0.0, 1.0) == 2
    # diff = 0 -> no finite batch ever detects.
    assert det.s_needed(1.0, 1.0, 1.0, 1.0) == math.inf
    # Sign of the difference does not matter (twist is negative).
    assert det.s_needed(-0.5, 0.25, 0.0, 0.25) == \
        det.s_needed(0.5, 0.25, 0.0, 0.25)
    # z = 2 bar: ceil(4*2/1) = 8.
    assert det.s_needed(1.0, 1.0, 0.0, 1.0, z=2.0) == 8


def test_z_at_s_known():
    # diff 1, var sum 2, S = 8 -> z = 1/sqrt(2/8) = 2.
    assert abs(det.z_at_s(1.0, 1.0, 0.0, 1.0, 8) - 2.0) < 1e-9
    # At S = S_needed the z is (just above) 3 by construction.
    s = det.s_needed(0.22, 0.61, 0.0, 0.61)
    assert det.z_at_s(0.22, 0.61, 0.0, 0.61, s) >= 3.0
    assert det.z_at_s(0.22, 0.61, 0.0, 0.61, max(1, s - 1)) < 3.0 \
        or s == 1


def test_detection_stats_synthetic():
    # Two synthetic arms with known separation: signal ~ N(0.22, 0.5),
    # null ~ N(0, 0.5), built deterministically (no rng).
    import random as _r
    rng = _r.Random(7)
    sig = [0.22 + 0.7 * rng.gauss(0, 1) for _ in range(256)]
    nul = [0.0 + 0.7 * rng.gauss(0, 1) for _ in range(256)]
    st = det.detection_stats(sig, nul)
    assert abs(st["mean_sig"] - 0.22) < 0.15
    assert abs(st["mean_null"]) < 0.15
    assert st["diff"] > 0.05
    # S_needed from the formula on these samples is finite and modest.
    assert 1 <= st["s_needed"] <= 512
    # Cross-check: recomputing from the returned moments agrees.
    assert st["s_needed"] == det.s_needed(
        st["mean_sig"], st["var_sig"], st["mean_null"], st["var_null"])
    assert st["n"] == 256


def test_bootstrap_fraction_near_half_at_s_needed():
    # Gaussian synthetic arms: at S = S_needed the clear fraction
    # should be near 0.5 (gate [0.30, 0.70] in the prereg).
    import random as _r
    rng = _r.Random(11)
    sig = [0.22 + 0.7 * rng.gauss(0, 1) for _ in range(256)]
    nul = [0.0 + 0.7 * rng.gauss(0, 1) for _ in range(256)]
    st = det.detection_stats(sig, nul)
    frac = det.bootstrap_clear_fraction(sig, nul, st["s_needed"],
                                        n_boot=200, seed=12345)
    assert 0.30 <= frac <= 0.70
    # Fraction grows with S and is ~1 at S = 256.
    assert det.bootstrap_clear_fraction(sig, nul, 256, n_boot=50,
                                        seed=12345) > 0.9


def test_per_seed_plateau_noiseless_reproduces_v010():
    # Zero noise, fixed omega path: plateau must reproduce the v0.1.0
    # throat pulse (0.219) — the seeding fix changes nothing when
    # there is no noise.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    per = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0,
                                list(range(6)), [0.0] * (2 * n),
                                omega_offset=det.OMEGA_OFFSET)
    assert abs(det.mean(per) - 0.219) < 0.02
    # Noiseless per-seed plateaus are nearly identical across seeds
    # (omega spread 0.05 only): sd small.
    assert det.sample_var(per) ** 0.5 < 0.05


def test_per_seed_mean_equals_ensemble():
    # Mean of per-seed plateaus equals the frozen v0.3.0 ensemble
    # plateau exactly (linear operations commute), old path.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    seeds = list(range(8))
    ens = ino.ensemble_kick(adj, 0, n, 1.0, 0.05, 1.0, seeds, noise,
                            window=1.0)
    plat_ens = ino.plateau_mean(ens["mean_dev"], ens["times"], 0.5, 1.0)
    per = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, seeds,
                                noise, omega_offset=None)
    assert abs(det.mean(per) - plat_ens) < 1e-12


def test_omega_offset_changes_omega_and_pair():
    # The fix draws omega from a different stream: omegas differ,
    # and under noise the per-seed plateaus differ from the old path
    # (while agreeing exactly at zero noise).
    n = 48
    om_old = wh.omegas(2 * n, seed=5)
    om_new = wh.omegas(2 * n, seed=5 + det.OMEGA_OFFSET)
    assert om_old != om_new
    adj = wh.build_two_ring(n, "throat", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    seeds = list(range(8))
    old = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, seeds,
                                noise, omega_offset=None)
    new = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, seeds,
                                noise, omega_offset=det.OMEGA_OFFSET)
    assert old != new
    # Zero noise: the two paths agree closely (omega spread 0.05
    # perturbs the pulse slightly; both stay at the v0.1.0 0.219).
    # They are NOT exactly equal — omega genuinely enters the
    # dynamics — which is why the seeding fix matters at all.
    old0 = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, seeds,
                                 [0.0] * (2 * n), omega_offset=None)
    new0 = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, seeds,
                                 [0.0] * (2 * n),
                                 omega_offset=det.OMEGA_OFFSET)
    assert abs(det.mean(old0) - det.mean(new0)) < 0.01
    assert abs(det.mean(new0) - 0.219) < 0.02


def test_distribution_stats_known():
    # Symmetric samples: skew ~ 0; a single outlier inflates kurtosis.
    xs = [-2.0, -1.0, 0.0, 1.0, 2.0]
    d = det.distribution_stats(xs)
    assert abs(d["skew"]) < 1e-9
    assert abs(d["mean"]) < 1e-9
    assert d["min"] == -2.0 and d["max"] == 2.0
    assert d["frac_abs_gt_2.5"] == 0.0
    ys = [0.0] * 9 + [10.0]
    d2 = det.distribution_stats(ys)
    assert d2["excess_kurtosis"] > 2.0
    assert d2["frac_abs_gt_2.5"] == 0.1
    # Constant sample: sd 0, no crash.
    d3 = det.distribution_stats([0.5] * 5)
    assert d3["sd"] == 0.0 and d3["skew"] == 0.0


def test_loglog_slope_exact_power():
    # S = sigma^2 exactly -> slope 2.
    assert abs(det.loglog_slope([0.25, 0.5, 1.0], [1, 4, 16]) - 2.0) \
        < 1e-9
    # S flat -> slope 0.
    assert abs(det.loglog_slope([0.25, 0.5, 1.0], [5, 5, 5])) < 1e-9


def test_detection_determinism():
    n = 12
    adj = wh.build_two_ring(n, "single", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 1.0)
    a = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, list(range(8)),
                              noise, omega_offset=det.OMEGA_OFFSET)
    b = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0, list(range(8)),
                              noise, omega_offset=det.OMEGA_OFFSET)
    assert a == b
    assert det.bootstrap_clear_fraction(a, [0.0] * 8, 4, n_boot=20,
                                        seed=1) == \
        det.bootstrap_clear_fraction(a, [0.0] * 8, 4, n_boot=20, seed=1)


def test_stability_at_max_sigma():
    # Highest sigma used in v0.4.0 (2.0, junction heat): all per-seed
    # plateaus finite, S_needed finite or inf, diagnostics in range.
    n = 48
    adj = wh.build_two_ring(n, "throat", 1.0)
    noise = jh.noise_list(2 * n, jh.junction_sites(n), 2.0)
    sig = det.per_seed_plateaus(adj, 0, n, 1.0, 0.05, 1.0,
                                list(range(8)), noise,
                                omega_offset=det.OMEGA_OFFSET)
    nul = det.per_seed_plateaus(adj, 0, n, 0.0, 0.05, 1.0,
                                list(range(8)), noise,
                                omega_offset=det.OMEGA_OFFSET)
    assert all(math.isfinite(x) for x in sig + nul)
    st = det.detection_stats(sig, nul)
    assert math.isfinite(st["z_at_full_s"]) or st["z_at_full_s"] == math.inf
    d = det.distribution_stats(sig)
    assert 0.0 <= d["frac_abs_gt_2.5"] <= 1.0
