# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.5.0 measurements (prereg_v0.5.0.md
frozen bars). Writes results_v0.5.0.json and prints a summary.
Stdlib only. Local only — do NOT push to GitHub.
"""
import json
import math
import time

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import detection as det

N = 48
KAPPA = 1.0
SEEDS = list(range(6))                 # scored noiseless block (v0.1.0)
DET_SEEDS = list(range(40000, 40256))  # scored detection block, S = 256
OUT = "results_v0.5.0.json"
BOOT_GRID = [1, 2, 4, 8, 16, 32, 64, 128, 256]
N_BOOT = 200
BOOT_SEED = 12345


def mean(xs):
    return sum(xs) / len(xs)


def dev_at(times, dev, t):
    i = min(range(len(times)), key=lambda k: abs(times[k] - t))
    return dev[i]


def noiseless_arm(adj, inject, read, label, T=20.0, dt=0.05):
    """Per-seed peak / signed[0,5] / signed[0,20] / dev(2.0) /
    transit 0.02 / transit 0.05. Returns dict of means + per-seed."""
    peaks, s5, s20, d2, t02, t05 = [], [], [], [], [], []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dev = wh.kick_response(adj, om, inject=inject, read=read,
                                      kick=1.0, dt=dt, T=T, seed=s)
        peaks.append(max(abs(d) for d in dev))
        win5 = [d for d, t in zip(dev, times) if t <= 5.0]
        s5.append(max(win5, key=lambda d: abs(d)))
        s20.append(max(dev, key=lambda d: abs(d)))
        d2.append(dev_at(times, dev, 2.0))
        t02.append(wh.transit_time(times, dev, 0.02))
        t05.append(wh.transit_time(times, dev, 0.05))
    out = {
        "peak_mean": round(mean(peaks), 5),
        "peak_values": [round(v, 5) for v in peaks],
        "signed_5_mean": round(mean(s5), 5),
        "signed_5_values": [round(v, 5) for v in s5],
        "signed_20_mean": round(mean(s20), 5),
        "signed_20_values": [round(v, 5) for v in s20],
        "dev_2.0_mean": round(mean(d2), 5),
        "dev_2.0_values": [round(v, 5) for v in d2],
        "transit_0.02_mean": (round(mean([t for t in t02 if t]), 4)
                              if any(t02) else None),
        "transit_0.02_values": t02,
        "transit_0.05_mean": (round(mean([t for t in t05 if t]), 4)
                              if any(t05) else None),
        "transit_0.05_values": t05,
    }
    print("  %-12s peak=%.4f s5=%+.4f s20=%+.4f d2=%+.4f t02=%s t05=%s"
          % (label, out["peak_mean"], out["signed_5_mean"],
             out["signed_20_mean"], out["dev_2.0_mean"],
             out["transit_0.02_mean"], out["transit_0.05_mean"]),
          flush=True)
    return out


def antipodal_arm(adj, label):
    """Long-range symmetric geometry: T=400, inject A12, read B12."""
    peaks, t005, t008, d100, d200, d400 = [], [], [], [], [], []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dev = wh.kick_response(adj, om, inject=12, read=60,
                                      kick=1.0, dt=0.05, T=400.0,
                                      seed=s)
        peaks.append(max(abs(d) for d in dev))
        t005.append(wh.transit_time(times, dev, 0.005))
        t008.append(wh.transit_time(times, dev, 0.008))
        d100.append(dev_at(times, dev, 100.0))
        d200.append(dev_at(times, dev, 200.0))
        d400.append(dev_at(times, dev, 400.0))
    out = {
        "peak_mean": round(mean(peaks), 5),
        "transit_0.005_mean": round(mean([t for t in t005 if t]), 2)
                              if any(t005) else None,
        "transit_0.008_mean": round(mean([t for t in t008 if t]), 2)
                              if any(t008) else None,
        "dev_100_mean": round(mean(d100), 5),
        "dev_200_mean": round(mean(d200), 5),
        "dev_400_mean": round(mean(d400), 5),
    }
    print("  %-16s peak=%.5f t005=%s t008=%s d100=%.5f d200=%.5f "
          "d400=%.5f" % (label, out["peak_mean"], out["transit_0.005_mean"],
                         out["transit_0.008_mean"], out["dev_100_mean"],
                         out["dev_200_mean"], out["dev_400_mean"]),
          flush=True)
    return out


def bridge_phase_gap(adj, label):
    """Mean |wrap(phi_B0 - phi_A0)| over a no-kick base trajectory
    (T=20, dt=0.1): how far the bridge endpoints drift apart.
    Mechanism check for the cut old-single's weak transmission."""
    gaps = []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        traj = wh.run_trajectory(adj, om, steps=200, dt=0.1, seed=s,
                                 init=[0.0] * (2 * N))
        gaps.append(mean([abs(wh.wrap(p[N] - p[0])) for p in traj]))
    print("  %-16s mean |dphi| across A0-B0 = %.4f" % (label, mean(gaps)),
          flush=True)
    return {"mean_bridge_phase_gap": round(mean(gaps), 4)}


def detection_arm(adj, sites, sj, label):
    """Signal + null per-seed plateaus (window [2,5], T=6),
    detection stats, bootstrap verification, distribution
    diagnostics. Returns dict."""
    noise = jh.noise_list(2 * N, sites, sj)
    sig = det.per_seed_plateaus(adj, 1, 49, 1.0, 0.05, 6.0, DET_SEEDS,
                                noise, omega_offset=det.OMEGA_OFFSET,
                                t0=2.0, t1=5.0)
    nul = det.per_seed_plateaus(adj, 1, 49, 0.0, 0.05, 6.0, DET_SEEDS,
                                noise, omega_offset=det.OMEGA_OFFSET,
                                t0=2.0, t1=5.0)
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
    }
    print("  %-18s diff=%+.4f sd=%.3f/%.3f S_needed=%s z256=%.2f "
          "boot@S=%s boot@256=%.2f emp80=%s" % (
              label, out["diff_excess"], out["sd_sig"], out["sd_null"],
              out["s_needed"], out["z_at_256"],
              out["bootstrap_frac_at_s_needed"],
              out["bootstrap_frac_at_256"], out["bootstrap_s_needed_80"]),
          flush=True)
    return out


def main():
    t0 = time.time()
    res = {}

    # ------------------------------------------------------------------
    # Group 1 — noiseless symmetric throat, axis 1 (S1-S6).
    # ------------------------------------------------------------------
    print("group 1: noiseless symmetric throat, axis 1 ...", flush=True)
    g1 = {}
    for label, adj in (
            ("w1", sym.build_symmetric(N, width=1)),
            ("w2", sym.build_symmetric(N, width=2)),
            ("w4", sym.build_symmetric(N, width=4)),
            ("w8", sym.build_symmetric(N, width=8)),
            ("w1_twist", sym.build_symmetric(N, width=1, twist=True)),
            ("w2_twist", sym.build_symmetric(N, width=2, twist=True)),
            ("w4_twist", sym.build_symmetric(N, width=4, twist=True)),
            ("w1_2k", sym.build_symmetric(N, width=1, kappa=2.0)),
            ("w2_cuts", sym.build_symmetric(N, width=2, cuts=True))):
        g1[label] = noiseless_arm(adj, 1, 49, label)
    res["group1_noiseless_axis1"] = g1

    # E3: dt confirmation on the w1-twist growth (seeds 0-1).
    print("group 1: E3 dt check, w1 twist ...", flush=True)
    dtc = {}
    adj = sym.build_symmetric(N, width=1, twist=True)
    for dt in (0.05, 0.025):
        vals = []
        for s in (0, 1):
            om = wh.omegas(2 * N, seed=s)
            times, dev = wh.kick_response(adj, om, inject=1, read=49,
                                          kick=1.0, dt=dt, T=20.0,
                                          seed=s)
            vals.append((round(dev_at(times, dev, 10.0), 4),
                         round(dev_at(times, dev, 20.0), 4)))
        dtc["dt_%.3f" % dt] = vals
        print("  dt=%.3f dev(10)/dev(20) per seed: %s" % (dt, vals),
              flush=True)
    res["dt_check_w1_twist"] = dtc

    # ------------------------------------------------------------------
    # Group 2 — antipodal geometry, axis 12 (exploratory E4).
    # ------------------------------------------------------------------
    print("group 2: antipodal geometry, axis 12 ...", flush=True)
    g2 = {}
    g2["sym_w1"] = antipodal_arm(
        sym.build_symmetric_sites(N, [0]), "sym w1")
    g2["sym_w2"] = antipodal_arm(
        sym.build_symmetric_sites(N, [0, 24]), "sym w2")
    g2["old_throat"] = antipodal_arm(
        wh.build_two_ring(N, "throat", KAPPA), "old throat")
    g2["old_single"] = antipodal_arm(
        wh.build_two_ring(N, "single", KAPPA), "old single")
    g2["bridge_gap_sym_w1"] = bridge_phase_gap(
        sym.build_symmetric_sites(N, [0]), "gap sym w1")
    g2["bridge_gap_old_single"] = bridge_phase_gap(
        wh.build_two_ring(N, "single", KAPPA), "gap old single")
    res["group2_antipodal"] = g2

    # ------------------------------------------------------------------
    # Group 3 — detection, sigma_j = 0.5 (S7, S8 scored).
    # ------------------------------------------------------------------
    print("group 3: detection, sigma_j = 0.5 ...", flush=True)
    g3 = {}
    for label, width, twist in (("w2_twist", 2, True),
                                ("w2", 2, False),
                                ("w1", 1, False),
                                ("w4", 4, False),
                                ("w1_twist", 1, True)):
        adj = sym.build_symmetric(N, width=width, twist=twist)
        sites = sym.symmetric_junction_sites(N, width=width)
        g3[label] = detection_arm(adj, sites, 0.5, label + " 0.5")
    res["group3_detection_0.5"] = g3

    # ------------------------------------------------------------------
    # Group 4 — detection, sigma_j = 1.0 (exploratory E5).
    # ------------------------------------------------------------------
    print("group 4: detection, sigma_j = 1.0 ...", flush=True)
    g4 = {}
    for label, width, twist in (("w2_twist", 2, True),
                                ("w2", 2, False),
                                ("w4", 4, False),
                                ("w1_twist", 1, True)):
        adj = sym.build_symmetric(N, width=width, twist=twist)
        sites = sym.symmetric_junction_sites(N, width=width)
        g4[label] = detection_arm(adj, sites, 1.0, label + " 1.0")
    res["group4_detection_1.0"] = g4

    res["meta"] = {
        "n": N, "kappa": KAPPA, "seeds": SEEDS,
        "det_seeds": [40000, 40255],
        "omega_offset": det.OMEGA_OFFSET,
        "noise_offset": det.NOISE_OFFSET,
        "plateau_window": [2.0, 5.0], "det_T": 6.0,
        "bootstrap_n": N_BOOT, "bootstrap_seed": BOOT_SEED,
        "bootstrap_grid": BOOT_GRID,
        "elapsed_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2)
    print("elapsed %.1fs -> %s" % (time.time() - t0, OUT))


if __name__ == "__main__":
    main()
