# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.2.0 measurements (prereg_v0.2.0.md
frozen bars). Writes results_v0.2.0.json and prints a summary.
Stdlib only.
"""
import json
import math
import random
import time

import wormhole as wh
import junction_heat as jh

N = 48
KAPPA = 1.0
SEEDS = list(range(6))
OUT = "results_v0.2.0.json"
SQ12 = math.sqrt(12.0)


def mean(xs):
    return sum(xs) / len(xs)


def kick_arm(mode, noise, label):
    """6 seeds, twin-run common noise, windowed [0, 3]."""
    adj = wh.build_two_ring(N, mode, KAPPA)
    peaks, signeds, lates = [], [], []
    t05, t10, n05, n10 = [], [], 0, 0
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        r = jh.kick_response_noisy(adj, om, inject=0, read=N, kick=1.0,
                                   dt=0.05, T=20.0, seed=s, noise=noise)
        peaks.append(r["peak"])
        signeds.append(r["signed"])
        lates.append(r["late_max"])
        if r["transit_0.05"] is None:
            n05 += 1
        else:
            t05.append(r["transit_0.05"])
        if r["transit_0.10"] is None:
            n10 += 1
        else:
            t10.append(r["transit_0.10"])
    out = {
        "peak_mean": round(mean(peaks), 4),
        "peak_values": [round(v, 4) for v in peaks],
        "signed_mean": round(mean(signeds), 4),
        "signed_values": [round(v, 4) for v in signeds],
        "late_max_mean": round(mean(lates), 4),
        "transit_0.05_mean": round(mean(t05), 4) if t05 else None,
        "transit_0.05_nonarrivals": n05,
        "transit_0.10_mean": round(mean(t10), 4) if t10 else None,
        "transit_0.10_nonarrivals": n10,
    }
    print("  %-22s peak=%.3f signed=%+.3f late=%.3f t05=%s t10=%s" % (
        label, out["peak_mean"], out["signed_mean"], out["late_max_mean"],
        out["transit_0.05_mean"], out["transit_0.10_mean"]), flush=True)
    return out


def main():
    t0 = time.time()
    res = {}
    junc = jh.junction_sites(N)
    b1 = jh.bridge1_sites(N)
    far = jh.far_sites(N)

    # ------------------------------------------------------------------
    # Group 1 — junction melting of transmission (throat).
    # ------------------------------------------------------------------
    print("group 1: transmission vs junction heat ...", flush=True)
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
    # Group 2 — junction heat vs ring order.
    # ------------------------------------------------------------------
    print("group 2: ring order ...", flush=True)
    g2 = {}
    adj = wh.build_two_ring(N, "throat", KAPPA)
    for label, noise in (
            ("junction_0.50", jh.noise_list(2 * N, junc, 0.5)),
            ("junction_1.00", jh.noise_list(2 * N, junc, 1.0)),
            ("junction_2.00", jh.noise_list(2 * N, junc, 2.0)),
            ("uniform_matched_0.50", [0.5 / SQ12] * (2 * N)),
            ("uniform_matched_1.00", [1.0 / SQ12] * (2 * N)),
            ("uniform_matched_2.00", [2.0 / SQ12] * (2 * N)),
            ("uniform_same_2.00", [2.0] * (2 * N))):
        r_a, r_b = [], []
        for s in SEEDS:
            om = wh.omegas(2 * N, seed=s)
            fin = jh.equilibrate_order(adj, om, noise, dt=0.1, T=20.0,
                                       seed=s)
            r_a.append(wh.order_parameter(fin[:N]))
            r_b.append(wh.order_parameter(fin[N:]))
        g2[label] = {"r_A_mean": round(mean(r_a), 4),
                     "r_B_mean": round(mean(r_b), 4),
                     "r_mean": round((mean(r_a) + mean(r_b)) / 2.0, 4)}
        print("  %-22s r=%.3f (A=%.3f B=%.3f)" % (
            label, g2[label]["r_mean"], g2[label]["r_A_mean"],
            g2[label]["r_B_mean"]), flush=True)
    res["group2_ring_order"] = g2

    # ------------------------------------------------------------------
    # Group 3 — twist under heat (single_twist).
    # ------------------------------------------------------------------
    print("group 3: twist under heat ...", flush=True)
    g3 = {}
    for sj in (0.25, 0.5, 1.0, 1.5, 2.0):
        g3["twist_%.2f" % sj] = kick_arm(
            "single_twist", jh.noise_list(2 * N, junc, sj),
            "twist %.2f" % sj)
    res["group3_twist"] = g3

    # ------------------------------------------------------------------
    # Group 4 — crystallize cell at the junction.
    # ------------------------------------------------------------------
    print("group 4: cells at the junction ...", flush=True)
    g4 = {}
    for name, edges, patch in (
            ("2d", wh.lattice_edges_2d(6, 8), jh.hot_patch_2d()),
            ("3d", wh.lattice_edges_3d(4, 4, 3), jh.hot_patch_3d())):
        adj_c = wh.lattice_adj(N, edges, kappa=KAPPA)
        for label, noise in (
                ("local_0.50", jh.noise_list(N, patch, 0.5)),
                ("local_1.00", jh.noise_list(N, patch, 1.0)),
                ("local_1.50", jh.noise_list(N, patch, 1.5)),
                ("local_2.00", jh.noise_list(N, patch, 2.0)),
                ("uniform_0.50", [0.5] * N),
                ("uniform_1.00", [1.0] * N),
                ("uniform_2.00", [2.0] * N)):
            vals = [jh.run_crystallization_sites(
                adj_c, edges, KAPPA, noise, dt=0.05, T=15.0, seed=s)
                for s in SEEDS]
            g4["%s_%s" % (name, label)] = round(mean(vals), 4)
        print("  %s local=%s uniform=%s" % (
            name,
            [g4["%s_local_%.2f" % (name, v)] for v in (0.5, 1.0, 1.5, 2.0)],
            [g4["%s_uniform_%.2f" % (name, v)] for v in (0.5, 1.0, 2.0)]),
            flush=True)
    res["group4_cells"] = g4

    # ------------------------------------------------------------------
    # Group 5 — observers under junction heat.
    # ------------------------------------------------------------------
    print("group 5: observers under junction heat ...", flush=True)
    g5 = {}
    sigma_bs = [0.0, 0.2, 0.4, 0.6, 0.8]
    for mode in ("throat", "uncut"):
        adj = wh.build_two_ring(N, mode, KAPPA)
        for sj in (0.0, 0.5, 1.0, 2.0):
            acc_a = acc_b = acc_p = 0
            tot = 0
            for sg_b in sigma_bs:
                for s in SEEDS:
                    om = wh.omegas(2 * N, seed=s)
                    bg = [0.2] * N + [sg_b] * N
                    noise = jh.noise_list_max(bg, junc, sj)
                    fin = jh.equilibrate_order(adj, om, noise, dt=0.1,
                                               T=20.0, seed=s)
                    r_all = wh.order_parameter(fin)
                    rng = random.Random(5000 + s)
                    obs_a = wh.observe(fin[:N], list(range(N)), 3, 0.05,
                                       rng)
                    obs_b = wh.observe(fin[N:], list(range(N)), 3, 0.05,
                                       rng)
                    r_a_q = wh.estimate_d_from_obs(obs_a, N)
                    r_b_q = wh.estimate_d_from_obs(obs_b, N)
                    pooled = dict(obs_a)
                    for i, v in obs_b.items():
                        pooled[N + i] = v
                    r_p = wh.estimate_d_from_obs(pooled, 2 * N)
                    if abs(r_a_q - r_all) <= 0.05:
                        acc_a += 1
                    if abs(r_b_q - r_all) <= 0.05:
                        acc_b += 1
                    if abs(r_p - r_all) <= 0.05:
                        acc_p += 1
                    tot += 1
            acc_a /= tot
            acc_b /= tot
            acc_p /= tot
            g5["%s_%.2f" % (mode, sj)] = {
                "acc_single_A": round(acc_a, 4),
                "acc_single_B": round(acc_b, 4),
                "acc_pooled": round(acc_p, 4),
                "synergy_reward": round(acc_p - max(acc_a, acc_b), 4),
            }
            print("  %-10s sj=%.2f reward=%.3f (A=%.2f B=%.2f P=%.2f)" % (
                mode, sj, g5["%s_%.2f" % (mode, sj)]["synergy_reward"],
                acc_a, acc_b, acc_p), flush=True)
    res["group5_observers"] = g5

    res["meta"] = {"n": N, "kappa": KAPPA, "seeds": SEEDS,
                   "elapsed_s": round(time.time() - t0, 1)}
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2)
    print("elapsed %.1fs -> %s" % (time.time() - t0, OUT))


if __name__ == "__main__":
    main()
