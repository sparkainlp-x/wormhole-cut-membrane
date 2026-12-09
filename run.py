# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run all wormhole-cut-membrane measurements (prereg.md frozen bars).

Writes results.json and prints a summary. Stdlib only.
"""
import json
import math
import random
import time

import wormhole as wh

N = 48
KAPPA = 1.0
SEEDS = list(range(6))
OUT = "results.json"


def mean(xs):
    return sum(xs) / len(xs)


def main():
    t0 = time.time()
    res = {}

    # ------------------------------------------------------------------
    # Group 1 — two-ring throat geometry (kick: inject A0, read B0).
    # ------------------------------------------------------------------
    print("group 1: two-ring throat ...", flush=True)
    g1 = {}
    for mode in ("uncut", "single", "throat", "single2k", "single_twist",
                 "throat_twist"):
        adj = wh.build_two_ring(N, mode, KAPPA)
        om = wh.omegas(2 * N, seed=0)
        t05, t10, peak, signed, n05, n10 = [], [], [], [], 0, 0
        for s in SEEDS:
            om_s = wh.omegas(2 * N, seed=s)
            times, dev = wh.kick_response(adj, om_s, inject=0, read=N,
                                          kick=1.0, dt=0.05, T=20.0, seed=s)
            a = wh.transit_time(times, dev, 0.05)
            b = wh.transit_time(times, dev, 0.10)
            if a is None:
                n05 += 1
            else:
                t05.append(a)
            if b is None:
                n10 += 1
            else:
                t10.append(b)
            peak.append(wh.peak_fidelity(dev))
            signed.append(wh.signed_fidelity(dev))
        g1[mode] = {
            "transit_0.05_mean": mean(t05) if t05 else None,
            "transit_0.05_nonarrivals": n05,
            "transit_0.10_mean": mean(t10) if t10 else None,
            "transit_0.10_nonarrivals": n10,
            "peak_fidelity_mean": mean(peak),
            "peak_fidelity_values": [round(v, 4) for v in peak],
            "signed_fidelity_mean": mean(signed),
            "signed_fidelity_values": [round(v, 4) for v in signed],
        }
        print("  %-12s t05=%s t10=%s peak=%.3f signed=%+.3f" % (
            mode, g1[mode]["transit_0.05_mean"], g1[mode]["transit_0.10_mean"],
            g1[mode]["peak_fidelity_mean"], g1[mode]["signed_fidelity_mean"]),
            flush=True)
    res["group1_two_ring"] = g1

    # W3: order survives surgery (equilibrate from random init, no noise).
    print("group 1: W3 order ...", flush=True)
    w3 = {}
    for mode in ("uncut", "throat"):
        adj = wh.build_two_ring(N, mode, KAPPA)
        r_a, r_b = [], []
        for s in SEEDS:
            om = wh.omegas(2 * N, seed=s)
            traj = wh.run_trajectory(adj, om, steps=200, dt=0.1, seed=s)
            fin = traj[-1]
            r_a.append(wh.order_parameter(fin[:N]))
            r_b.append(wh.order_parameter(fin[N:]))
        w3[mode] = {"r_A_mean": mean(r_a), "r_B_mean": mean(r_b)}
    res["w3_order"] = w3
    print("  uncut r=%.3f/%.3f throat r=%.3f/%.3f" % (
        w3["uncut"]["r_A_mean"], w3["uncut"]["r_B_mean"],
        w3["throat"]["r_A_mean"], w3["throat"]["r_B_mean"]), flush=True)

    # ------------------------------------------------------------------
    # Chord variants (single ring; inject 0, read 24 or 12).
    # ------------------------------------------------------------------
    print("chords ...", flush=True)
    chords = {}
    for name, ch, read in (("none", (), 24), ("chord24", ((0, 24),), 24),
                           ("chord12", ((0, 12),), 12),
                           ("chord2x", ((0, 24), (12, 36)), 24)):
        adj = wh.build_single_ring(N, chords=ch, kappa=KAPPA)
        t05, t10, peak = [], [], []
        n05 = n10 = 0
        for s in SEEDS:
            om = wh.omegas(N, seed=s)
            times, dev = wh.kick_response(adj, om, inject=0, read=read,
                                          kick=1.0, dt=0.05, T=20.0, seed=s)
            a = wh.transit_time(times, dev, 0.05)
            b = wh.transit_time(times, dev, 0.10)
            if a is None:
                n05 += 1
            else:
                t05.append(a)
            if b is None:
                n10 += 1
            else:
                t10.append(b)
            peak.append(wh.peak_fidelity(dev))
        chords[name] = {
            "transit_0.05_mean": mean(t05) if t05 else None,
            "transit_0.05_nonarrivals": n05,
            "transit_0.10_mean": mean(t10) if t10 else None,
            "transit_0.10_nonarrivals": n10,
            "peak_fidelity_mean": mean(peak),
        }
        print("  %-8s t05=%s t10=%s peak=%.3f" % (
            name, chords[name]["transit_0.05_mean"],
            chords[name]["transit_0.10_mean"],
            chords[name]["peak_fidelity_mean"]), flush=True)
    res["chords"] = chords

    # ------------------------------------------------------------------
    # Group 2 — crystallization 2D vs 3D.
    # ------------------------------------------------------------------
    print("group 2: crystallization ...", flush=True)
    sigmas = [round(0.2 * i, 1) for i in range(11)]
    g2 = {}
    for name, edges, n in (("2d", wh.lattice_edges_2d(6, 8), 48),
                           ("3d", wh.lattice_edges_3d(4, 4, 3), 48)):
        orders = []
        for sg in sigmas:
            vals = []
            for s in SEEDS:
                adj = wh.lattice_adj(n, edges, kappa=KAPPA)
                vals.append(wh.run_crystallization(adj, edges, KAPPA, sg,
                                                   seed=s))
            orders.append(mean(vals))
        g2[name] = {"sigmas": sigmas,
                    "orders_mean": [round(o, 4) for o in orders],
                    "sigma_star": wh.sigma_star(sigmas, orders)}
        print("  %s sigma*=%.3f orders=%s" % (
            name, g2[name]["sigma_star"] if g2[name]["sigma_star"] else -1,
            [round(o, 2) for o in orders]), flush=True)
    # C2 calibration at sigma = 0.5, target 0.80.
    cal = {}
    for name, edges, n in (("2d", wh.lattice_edges_2d(6, 8), 48),
                           ("3d", wh.lattice_edges_3d(4, 4, 3), 48)):
        def builder(k, _e=edges, _n=n):
            return wh.lattice_adj(_n, _e, kappa=k)
        k_fit, _o0 = wh.calibrate_kappa(builder, edges, 0.5, target=0.80,
                                        dt=0.02, T=15.0, seed=0)
        vals = []
        for s in SEEDS:
            adj = wh.lattice_adj(n, edges, kappa=k_fit)
            vals.append(wh.run_crystallization(adj, edges, k_fit, 0.5,
                                               dt=0.02, T=15.0, seed=s))
        cal[name] = {"kappa_fit": round(k_fit, 4),
                     "order_mean_6seeds": round(mean(vals), 4),
                     "abs_error": round(abs(mean(vals) - 0.80), 4)}
        print("  cal %s kappa=%.3f order=%.3f err=%.3f" % (
            name, cal[name]["kappa_fit"], cal[name]["order_mean_6seeds"],
            cal[name]["abs_error"]), flush=True)
    g2["calibration"] = cal
    res["group2_crystallization"] = g2

    # ------------------------------------------------------------------
    # Group 3 — external observers, mixed states.
    # ------------------------------------------------------------------
    print("group 3: observers ...", flush=True)
    fracs = [i / 19.0 for i in range(20)]
    states = []
    for k, f in enumerate(fracs):
        for rep in range(2):
            states.append((f, 1000 + 2 * k + rep))
    rows = []
    for (f, sd) in states:
        phases = wh.mixed_state(N, f, seed=sd)
        true_d = wh.order_parameter(phases)
        rng = random.Random(sd + 777)
        obs1 = wh.observe(phases, list(range(N)), 3, 0.05, rng)
        obs2 = wh.observe(phases, list(range(24)), 12, 0.02, rng)
        pooled = dict(obs1)
        pooled.update(obs2)
        e1 = wh.estimate_d_from_obs(obs1, N)
        e2 = wh.estimate_d_from_obs(obs2, N)
        ep = wh.estimate_d_from_obs(pooled, N)
        rows.append({"true": true_d, "e1": e1, "e2": e2, "ep": ep,
                     "err1": abs(e1 - true_d), "err2": abs(e2 - true_d),
                     "errp": abs(ep - true_d)})

    def acc(key):
        return sum(1 for r in rows if r[key] <= 0.05) / len(rows)

    def blind(errkey):
        bins = {}
        for r in rows:
            b = min(int(r["true"] / 0.05), 19)
            bins.setdefault(b, []).append(r[errkey])
        blind_bins = sum(1 for v in bins.values()
                         if sum(v) / len(v) > 0.05)
        return blind_bins / len(bins), len(bins)

    b1, nb1 = blind("err1")
    b2, nb2 = blind("err2")
    bp, nbp = blind("errp")
    g3 = {
        "n_states": len(rows),
        "true_D_range": [round(min(r["true"] for r in rows), 3),
                         round(max(r["true"] for r in rows), 3)],
        "acc_obs1": round(acc("err1"), 4),
        "acc_obs2": round(acc("err2"), 4),
        "acc_pooled": round(acc("errp"), 4),
        "blind_obs1": round(b1, 4),
        "blind_obs2": round(b2, 4),
        "blind_pooled": round(bp, 4),
        "blind_bins_counted": [nb1, nb2, nbp],
        "error_corr_1_2": round(wh.pearson([r["err1"] for r in rows],
                                           [r["err2"] for r in rows]), 4),
        "mean_err1": round(mean([r["err1"] for r in rows]), 4),
        "mean_err2": round(mean([r["err2"] for r in rows]), 4),
        "mean_errp": round(mean([r["errp"] for r in rows]), 4),
    }
    res["group3_observers"] = g3
    print("  acc1=%.3f acc2=%.3f accp=%.3f blind %.2f/%.2f/%.2f corr=%.3f" % (
        g3["acc_obs1"], g3["acc_obs2"], g3["acc_pooled"],
        g3["blind_obs1"], g3["blind_obs2"], g3["blind_pooled"],
        g3["error_corr_1_2"]), flush=True)

    # ------------------------------------------------------------------
    # Group 4 — combined: wormhole + external observers.
    # ------------------------------------------------------------------
    print("group 4: combined ...", flush=True)
    g4 = {}
    sigma_bs = [0.0, 0.2, 0.4, 0.6, 0.8]
    for mode in ("uncut", "single", "throat"):
        adj = wh.build_two_ring(N, mode, KAPPA)
        x1_ok = 0
        x1_tot = 0
        rew_num = 0
        rew_den = 0
        acc_a = acc_b = acc_p = 0
        tot = 0
        for sg_b in sigma_bs:
            for s in SEEDS:
                om = wh.omegas(2 * N, seed=s)
                ns = [0.2] * N + [sg_b] * N
                traj = wh.run_trajectory(adj, om, steps=200, dt=0.1,
                                         noise_sigma=ns, seed=s)
                fin = traj[-1]
                r_a = wh.order_parameter(fin[:N])
                r_b = wh.order_parameter(fin[N:])
                r_all = wh.order_parameter(fin)
                rng = random.Random(5000 + s)
                obs_a = wh.observe(fin[:N], list(range(N)), 3, 0.05, rng)
                obs_b = wh.observe(fin[N:], list(range(N)), 3, 0.05, rng)
                # X1: A-side observer estimates r_B as its own ring order.
                r_a_hat = wh.estimate_d_from_obs(obs_a, N)
                if abs(r_a_hat - r_b) <= 0.05:
                    x1_ok += 1
                x1_tot += 1
                # X2: joint-R task, single vs pooled.
                r_a_q = wh.estimate_d_from_obs(obs_a, N)
                r_b_q = wh.estimate_d_from_obs(obs_b, N)
                pooled = {}
                for i, v in obs_a.items():
                    pooled[i] = v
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
        reward = acc_p - max(acc_a, acc_b)
        g4[mode] = {
            "x1_leak_acc": round(x1_ok / x1_tot, 4),
            "x2_acc_single_A": round(acc_a, 4),
            "x2_acc_single_B": round(acc_b, 4),
            "x2_acc_pooled": round(acc_p, 4),
            "x2_synergy_reward": round(reward, 4),
        }
        print("  %-7s X1=%.3f X2 reward=%.3f (A=%.2f B=%.2f P=%.2f)" % (
            mode, g4[mode]["x1_leak_acc"], g4[mode]["x2_synergy_reward"],
            acc_a, acc_b, acc_p), flush=True)
    res["group4_combined"] = g4

    res["meta"] = {"n": N, "kappa": KAPPA, "seeds": SEEDS,
                   "elapsed_s": round(time.time() - t0, 1)}
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2)
    print("elapsed %.1fs -> %s" % (time.time() - t0, OUT))


if __name__ == "__main__":
    main()
