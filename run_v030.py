# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.3.0 measurements (prereg_v0.3.0.md
frozen bars). Writes results_v0.3.0.json and prints a summary.
Stdlib only.
"""
import json
import math
import time

import wormhole as wh
import junction_heat as jh
import independent_noise as ino

N = 48
KAPPA = 1.0
SEEDS = list(range(20000, 20256))      # S = 256, groups 1-2
SEEDS3 = list(range(20000, 20064))     # S = 64, group 3
CELL_SEEDS = list(range(6))            # group 4
OUT = "results_v0.3.0.json"
SQ12 = math.sqrt(12.0)
NOISE_OFFSET = 10000


def mean(xs):
    return sum(xs) / len(xs)


def kick_arm(mode, noise, label, T=1.0, seeds=None, window=1.0):
    """Signal + null independent-noise ensemble. Returns dict with
    plateau, plateau excess, peak of |mean dev|, per-seed peak mean,
    late diagnostics, transit, near-wrap fraction."""
    if seeds is None:
        seeds = SEEDS
    adj = wh.build_two_ring(N, mode, KAPPA)
    sig = ino.ensemble_kick(adj, inject=0, read=N, kick=1.0, dt=0.05,
                            T=T, seeds=seeds, noise=noise,
                            noise_offset=NOISE_OFFSET, window=window)
    nul = ino.ensemble_kick(adj, inject=0, read=N, kick=0.0, dt=0.05,
                            T=T, seeds=seeds, noise=noise,
                            noise_offset=NOISE_OFFSET, window=window)
    assert all(math.isfinite(d) for d in sig["mean_dev"])
    assert all(math.isfinite(d) for d in nul["mean_dev"])
    plat_sig = ino.plateau_mean(sig["mean_dev"], sig["times"], 0.5, 1.0)
    plat_nul = ino.plateau_mean(nul["mean_dev"], nul["times"], 0.5, 1.0)
    out = {
        "plateau_signal": round(plat_sig, 4),
        "plateau_null": round(plat_nul, 4),
        "plateau_excess": round(plat_sig - plat_nul, 4),
        "peak_mean_dev": round(sig["peak_mean_dev"], 4),
        "signed_mean_dev": round(sig["signed_mean_dev"], 4),
        "null_peak_mean_dev": round(nul["peak_mean_dev"], 4),
        "peak_perseed_mean": round(sig["peak_perseed_mean"], 4),
        "late_max_perseed_mean": round(sig["late_max_perseed_mean"], 4),
        "late_max_mean_dev": round(sig["late_max_mean_dev"], 4),
        "late_mean_abs_mean_dev": round(sig["late_mean_abs_mean_dev"], 4),
        "transit_0.05": sig["transit_0.05"],
        "transit_0.10": sig["transit_0.10"],
        "near_wrap_frac": round(sig["near_wrap_frac"], 4),
    }
    print("  %-22s excess=%+.3f (sig=%+.3f nul=%+.3f) "
          "peak=%.3f perseed=%.3f late=%.3f wrap=%.3f" % (
              label, out["plateau_excess"], out["plateau_signal"],
              out["plateau_null"], out["peak_mean_dev"],
              out["peak_perseed_mean"], out["late_max_perseed_mean"],
              out["near_wrap_frac"]), flush=True)
    return out


def main():
    t0 = time.time()
    res = {}
    junc = jh.junction_sites(N)
    b1 = jh.bridge1_sites(N)
    far = jh.far_sites(N)

    # ------------------------------------------------------------------
    # Group 1 — is the immunity real? (throat, T = 1.0)
    # ------------------------------------------------------------------
    print("group 1: transmission, independent noise (throat) ...",
          flush=True)
    g1 = {}
    for sj in (0.25, 0.5, 1.0, 1.5, 2.0):
        g1["junction_%.2f" % sj] = kick_arm(
            "throat", jh.noise_list(2 * N, junc, sj),
            "junction %.2f" % sj)
    for sj in (0.5, 1.0, 2.0):
        g1["onehot_%.2f" % sj] = kick_arm(
            "throat", jh.noise_list(2 * N, b1, sj), "one-hot %.2f" % sj)
    for sj in (0.5, 1.0, 2.0):
        g1["uniform_matched_%.2f" % sj] = kick_arm(
            "throat", [sj / SQ12] * (2 * N), "unif-matched %.2f" % sj)
    for sj in (0.5, 1.0):
        g1["uniform_same_%.2f" % sj] = kick_arm(
            "throat", [sj] * (2 * N), "unif-same %.2f" % sj)
    g1["far_1.00"] = kick_arm("throat", jh.noise_list(2 * N, far, 1.0),
                              "far 1.00")
    res["group1_transmission"] = g1

    # ------------------------------------------------------------------
    # Group 2 — twist under independent noise (single_twist, T = 1.0)
    # ------------------------------------------------------------------
    print("group 2: twist, independent noise ...", flush=True)
    g2 = {}
    for sj in (0.25, 0.5, 1.0, 1.5, 2.0):
        g2["twist_%.2f" % sj] = kick_arm(
            "single_twist", jh.noise_list(2 * N, junc, sj),
            "twist %.2f" % sj)
    res["group2_twist"] = g2

    # ------------------------------------------------------------------
    # Group 3 — divergence check (throat, T = 20, window [0, 3])
    # ------------------------------------------------------------------
    print("group 3: divergence, independent noise (T=20) ...", flush=True)
    g3 = {}
    for sj in (1.0, 1.5, 2.0):
        g3["junction_%.2f" % sj] = kick_arm(
            "throat", jh.noise_list(2 * N, junc, sj),
            "junction %.2f" % sj, T=20.0, seeds=SEEDS3, window=3.0)
    res["group3_divergence"] = g3

    # ------------------------------------------------------------------
    # Group 4 — 2D cell finer grid (motional narrowing)
    # ------------------------------------------------------------------
    print("group 4: 2D cell finer sigma grid ...", flush=True)
    g4 = {}
    edges = wh.lattice_edges_2d(6, 8)
    adj_c = wh.lattice_adj(N, edges, kappa=KAPPA)
    patch = jh.hot_patch_2d()
    for sj in (1.5, 2.0, 2.5, 3.0):
        vals = [jh.run_crystallization_sites(
            adj_c, edges, KAPPA, jh.noise_list(N, patch, sj),
            dt=0.05, T=15.0, seed=s) for s in CELL_SEEDS]
        assert all(0.0 <= v <= 1.0 for v in vals)
        g4["local_%.2f" % sj] = round(mean(vals), 4)
        print("  local %.2f order=%.4f" % (sj, g4["local_%.2f" % sj]),
              flush=True)
    res["group4_cells_2d"] = g4

    res["meta"] = {
        "n": N, "kappa": KAPPA, "seeds_groups12": [20000, 20255],
        "seeds_group3": [20000, 20063], "cell_seeds": CELL_SEEDS,
        "noise_offset": NOISE_OFFSET,
        "noiseless_plateau_throat": 0.2191,
        "noiseless_plateau_twist": -0.5371,
        "elapsed_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2)
    print("elapsed %.1fs -> %s" % (time.time() - t0, OUT))


if __name__ == "__main__":
    main()
