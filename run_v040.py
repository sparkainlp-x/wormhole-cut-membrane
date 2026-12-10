# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.4.0 measurements (prereg_v0.4.0.md
frozen bars). Writes results_v0.4.0.json and prints a summary.
Stdlib only. Local only — do NOT push to GitHub.
"""
import json
import math
import time

import wormhole as wh
import junction_heat as jh
import independent_noise as ino
import detection as det

N = 48
KAPPA = 1.0
SEEDS = list(range(20000, 20256))      # S = 256, scored block (v0.3.0)
OUT = "results_v0.4.0.json"
BOOT_GRID = [1, 2, 4, 8, 16, 32, 64, 128, 256]
N_BOOT = 200
BOOT_SEED = 12345


def near_wrap_frac(adj, inject, read, kick, dt, T, seeds, noise,
                   omega_offset):
    """Fraction of per-seed dev samples with |dev| > 2.5 rad, same
    fixed-omega twin pairs as the plateau arms (wrapping diagnostic).
    """
    n = len(adj)
    near = 0
    total = 0
    for s in seeds:
        om_seed = s if omega_offset is None else s + omega_offset
        om = wh.omegas(n, seed=om_seed)
        _t, dev = ino.kick_pair_dev(adj, om, inject, read, kick, dt,
                                    T, s, noise)
        for d in dev:
            if abs(d) > 2.5:
                near += 1
            total += 1
    return near / total if total else 0.0


def arm(mode, sj, omega_offset, label):
    """Signal + null per-seed plateaus, detection stats, bootstrap
    verification, distribution diagnostics. Returns dict."""
    adj = wh.build_two_ring(N, mode, KAPPA)
    noise = jh.noise_list(2 * N, jh.junction_sites(N), sj)
    sig = det.per_seed_plateaus(adj, 0, N, 1.0, 0.05, 1.0, SEEDS,
                                noise, omega_offset=omega_offset)
    nul = det.per_seed_plateaus(adj, 0, N, 0.0, 0.05, 1.0, SEEDS,
                                noise, omega_offset=omega_offset)
    assert all(math.isfinite(x) for x in sig + nul)
    st = det.detection_stats(sig, nul)
    dist = det.distribution_stats(sig)
    dist_n = det.distribution_stats(nul)
    sn = st["s_needed"]
    frac_at_sn = (det.bootstrap_clear_fraction(sig, nul, sn, N_BOOT,
                                               BOOT_SEED)
                  if (isinstance(sn, int) and sn <= 256) else None)
    frac_at_256 = det.bootstrap_clear_fraction(sig, nul, 256, N_BOOT,
                                               BOOT_SEED)
    emp80 = det.empirical_s_needed(sig, nul, BOOT_GRID, N_BOOT, BOOT_SEED)
    wrap = near_wrap_frac(adj, 0, N, 1.0, 0.05, 1.0, SEEDS, noise,
                          omega_offset)
    se_null = st["sd_null"] / math.sqrt(256)
    out = {
        "mean_sig": round(st["mean_sig"], 4),
        "mean_null": round(st["mean_null"], 4),
        "var_sig": round(st["var_sig"], 4),
        "var_null": round(st["var_null"], 4),
        "sd_sig": round(st["sd_sig"], 4),
        "sd_null": round(st["sd_null"], 4),
        "diff_excess": round(st["diff"], 4),
        "s_needed": sn if math.isfinite(sn) else None,
        "z_at_256": round(st["z_at_full_s"], 4)
                    if math.isfinite(st["z_at_full_s"]) else None,
        "null_z": round(abs(st["mean_null"]) / se_null, 4)
                  if se_null > 0 else None,
        "paired_mean": round(st["paired_mean"], 4),
        "paired_var": round(st["paired_var"], 4),
        "paired_s_needed": (st["paired_s_needed"]
                            if math.isfinite(st["paired_s_needed"])
                            else None),
        "bootstrap_frac_at_s_needed": (round(frac_at_sn, 3)
                                       if frac_at_sn is not None
                                       else None),
        "bootstrap_frac_at_256": round(frac_at_256, 3),
        "bootstrap_s_needed_80": emp80,
        "dist_sig_skew": round(dist["skew"], 3),
        "dist_sig_kurtosis": round(dist["excess_kurtosis"], 3),
        "dist_sig_min": round(dist["min"], 3),
        "dist_sig_max": round(dist["max"], 3),
        "dist_sig_frac_abs_gt_2.5": round(dist["frac_abs_gt_2.5"], 4),
        "dist_null_skew": round(dist_n["skew"], 3),
        "dist_null_kurtosis": round(dist_n["excess_kurtosis"], 3),
        "near_wrap_frac": round(wrap, 4),
    }
    print("  %-18s diff=%+.3f sd_sig=%.3f sd_null=%.3f S_needed=%s "
          "z256=%.2f boot@S=%s boot@256=%.2f emp80=%s kurt=%.2f "
          "wrap=%.3f" % (
              label, out["diff_excess"], out["sd_sig"], out["sd_null"],
              out["s_needed"], out["z_at_256"],
              out["bootstrap_frac_at_s_needed"],
              out["bootstrap_frac_at_256"], out["bootstrap_s_needed_80"],
              out["dist_sig_kurtosis"], out["near_wrap_frac"]),
          flush=True)
    return out


def main():
    t0 = time.time()
    res = {}

    # ------------------------------------------------------------------
    # Group 1 — pulse detection law (throat, fixed omega seeding)
    # ------------------------------------------------------------------
    print("group 1: pulse detection law (throat, fixed seeding) ...",
          flush=True)
    g1 = {}
    for sj in (0.25, 0.5, 1.0, 1.5, 2.0):
        g1["junction_%.2f" % sj] = arm(
            "throat", sj, det.OMEGA_OFFSET, "pulse %.2f" % sj)
    res["group1_pulse"] = g1

    # ------------------------------------------------------------------
    # Group 2 — twist detection law (single_twist, fixed seeding)
    # ------------------------------------------------------------------
    print("group 2: twist detection law (single_twist, fixed) ...",
          flush=True)
    g2 = {}
    for sj in (0.25, 0.5, 1.0, 1.5, 2.0):
        g2["twist_%.2f" % sj] = arm(
            "single_twist", sj, det.OMEGA_OFFSET, "twist %.2f" % sj)
    res["group2_twist"] = g2

    # ------------------------------------------------------------------
    # Group 3 — D6 replication: old omega seeding, sigma_j = 1.0
    # ------------------------------------------------------------------
    print("group 3: replication, old omega seeding (sigma_j = 1.0) ...",
          flush=True)
    g3 = {}
    g3["throat_1.00"] = arm("throat", 1.0, None, "old-path pulse 1.0")
    g3["twist_1.00"] = arm("single_twist", 1.0, None,
                           "old-path twist 1.0")
    res["group3_replication_old_path"] = g3

    res["meta"] = {
        "n": N, "kappa": KAPPA, "seeds": [20000, 20255],
        "omega_offset": det.OMEGA_OFFSET,
        "noise_offset": det.NOISE_OFFSET,
        "noiseless_plateau_throat": 0.2191,
        "noiseless_plateau_twist": -0.5371,
        "v030_excess_throat_1.0": 0.2125,
        "v030_excess_twist_1.0": -0.3560,
        "v030_null_throat_1.0": 0.0387,
        "bootstrap_n": N_BOOT, "bootstrap_seed": BOOT_SEED,
        "bootstrap_grid": BOOT_GRID,
        "elapsed_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2)
    print("elapsed %.1fs -> %s" % (time.time() - t0, OUT))


if __name__ == "__main__":
    main()
