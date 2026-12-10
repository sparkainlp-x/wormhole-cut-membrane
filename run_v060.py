# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.6.0 measurements (prereg_v0.6.0.md
frozen bars). Bee superposition injected into the symmetric
wormhole, concentrated on crystallize events. Writes
results_v0.6.0.json and prints a summary. Stdlib only. Local only
— do NOT push to GitHub.
"""
import json
import math
import time

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import detection as det
import bee_superposition as bee

N = 48
KAPPA = 1.0
SEEDS = list(range(6))                 # scored noiseless block (v0.1.0)
DET_SEEDS = list(range(40000, 40256))  # scored detection block, S = 256
OUT = "results_v0.6.0.json"
BOOT_GRID = [1, 2, 4, 8, 16, 32, 64, 128, 256]
N_BOOT = 200
BOOT_SEED = 12345


def mean(xs):
    return sum(xs) / len(xs)


def dev_at(times, dev, t):
    i = min(range(len(times)), key=lambda k: abs(times[k] - t))
    return dev[i]


def noiseless_arm(adj, injects, kicks, read, label, T=20.0, dt=0.05):
    """Per-seed peak / signed[0,5] / signed[0,20] / dev(2.0)."""
    peaks, s5, s20, d2 = [], [], [], []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dev = bee.two_site_dev(adj, om, injects, kicks, read,
                                      dt=dt, T=T, seed=s)
        peaks.append(max(abs(d) for d in dev))
        win5 = [d for d, t in zip(dev, times) if t <= 5.0]
        s5.append(max(win5, key=lambda d: abs(d)))
        s20.append(max(dev, key=lambda d: abs(d)))
        d2.append(dev_at(times, dev, 2.0))
    out = {
        "peak_mean": round(mean(peaks), 5),
        "peak_values": [round(v, 5) for v in peaks],
        "signed_5_mean": round(mean(s5), 5),
        "signed_5_values": [round(v, 5) for v in s5],
        "signed_20_mean": round(mean(s20), 5),
        "signed_20_values": [round(v, 5) for v in s20],
        "dev_2.0_mean": round(mean(d2), 5),
        "dev_2.0_values": [round(v, 5) for v in d2],
    }
    print("  %-12s peak=%.5f signed5=%+.5f signed20=%+.5f dev2=%+.5f"
          % (label, out["peak_mean"], out["signed_5_mean"],
             out["signed_20_mean"], out["dev_2.0_mean"]), flush=True)
    return out


def crystallize_arm(adj, injects, kicks, edges, label, dt=0.05,
                    T=20.0, noise=0.0, init=None, thr=0.3):
    """Coarse/fine Delta-order trajectory. Returns min Delta-order
    over [0, 5] plus values at 0.5/1.0/2.0/5.0 (means over seeds)."""
    mins = []
    series = {t: [] for t in (0.5, 1.0, 2.0, 5.0)}
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dord = bee.order_deviation_traj(adj, om, injects,
                                               kicks, edges, dt=dt,
                                               T=T, seed=s,
                                               noise=noise, init=init,
                                               thr=thr)
        mins.append(bee.min_dorder(times, dord, 0.0, 5.0))
        for t in series:
            series[t].append(bee.dev_at(times, dord, t))
    out = {
        "min_dorder_mean": round(mean(mins), 5),
        "min_dorder_values": [round(v, 5) for v in mins],
        "dorder_0.5_mean": round(mean(series[0.5]), 5),
        "dorder_1.0_mean": round(mean(series[1.0]), 5),
        "dorder_2.0_mean": round(mean(series[2.0]), 5),
        "dorder_5.0_mean": round(mean(series[5.0]), 5),
    }
    print("  %-12s min_dord=%.5f dord(0.5)=%+.5f dord(1)=%+.5f "
          "dord(2)=%+.5f dord(5)=%+.5f"
          % (label, out["min_dorder_mean"], out["dorder_0.5_mean"],
             out["dorder_1.0_mean"], out["dorder_2.0_mean"],
             out["dorder_5.0_mean"]), flush=True)
    return out


def detection_arm(adj, injects, kicks, label, sj=0.5):
    """Signal + null per-seed plateaus (window [2,5], T=6),
    detection stats, bootstrap verification. Returns dict."""
    sites = sym.symmetric_junction_sites(N, width=2)
    noise = jh.noise_list(2 * N, sites, sj)
    sig, nul = bee.per_seed_plateaus_2site(adj, injects, kicks, 49,
                                           DET_SEEDS, noise=noise)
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
    emp80 = det.empirical_s_needed(sig, nul, BOOT_GRID, N_BOOT,
                                   BOOT_SEED)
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
    adj = sym.build_symmetric(N, width=2)
    adj_tw = bee.build_one_bridge_twist(N, twisted_site=2)
    edges = bee.throat_edges(N)

    print("== v0.6.0 Group 1: bee interference, noiseless ==")
    arms = {}
    for label, delta in (("d0", 0.0), ("d_pi2", math.pi / 2),
                         ("d_pi", math.pi), ("d_3pi2", 3 * math.pi / 2),
                         ("d_2pi", 2 * math.pi)):
        inj, k = bee.superposed_kicks(delta)
        arms[label] = noiseless_arm(adj, inj, k, 49, label)
    arms["single_A0"] = noiseless_arm(adj, [0], [1.0], 49, "single_A0")
    arms["single_A1"] = noiseless_arm(adj, [1], [1.0], 49, "single_A1")
    arms["twist1_A1"] = noiseless_arm(adj_tw, [1], [1.0], 49,
                                      "twist1_A1")

    print("== v0.6.0 Group 2: crystallize events ==")
    crys = {}
    inj0, k0 = bee.superposed_kicks(0.0)
    injp, kp = bee.superposed_kicks(math.pi)
    crys["d0_noiseless"] = crystallize_arm(adj, inj0, k0, edges,
                                           "d0_noiseless")
    crys["d_pi_noiseless"] = crystallize_arm(adj, injp, kp, edges,
                                             "d_pi_noiseless")
    crys["single_noiseless"] = crystallize_arm(adj, [0], [1.0],
                                               edges, "single_noiseless")
    # Thermal: equilibrate from random init at sigma = 0.5 (uniform),
    # T_eq = 20, dt = 0.1; then common-noise twin with junction
    # noise sigma = 0.5 (same protocol as the pilot).
    sites = sym.symmetric_junction_sites(N, width=2)
    jnoise = jh.noise_list(2 * N, sites, 0.5)
    base_orders = []
    eq_states = {}
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        eq = wh.run_trajectory(adj, om, 200, 0.1, 0.5, seed=s)
        eq_states[s] = eq[-1]
        base_orders.append(bee.order_of(eq[-1], edges, 0.3))
    print("  thermal base order (sigma=0.5): %.4f values=%s"
          % (mean(base_orders), [round(v, 4) for v in base_orders]),
          flush=True)
    crys["thermal_base_order_mean"] = round(mean(base_orders), 4)
    crys["thermal_base_order_values"] = [round(v, 4)
                                         for v in base_orders]
    # Thermal arm needs per-seed equilibrated inits; run inline.
    mins = []
    series = {t: [] for t in (0.5, 1.0, 2.0, 5.0)}
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dord = bee.order_deviation_traj(adj, om, inj0, k0,
                                               edges, dt=0.05, T=20.0,
                                               seed=s, noise=jnoise,
                                               init=eq_states[s])
        mins.append(bee.min_dorder(times, dord, 0.0, 5.0))
        for t in series:
            series[t].append(bee.dev_at(times, dord, t))
    crys["d0_thermal"] = {
        "min_dorder_mean": round(mean(mins), 5),
        "min_dorder_values": [round(v, 5) for v in mins],
        "dorder_0.5_mean": round(mean(series[0.5]), 5),
        "dorder_1.0_mean": round(mean(series[1.0]), 5),
        "dorder_2.0_mean": round(mean(series[2.0]), 5),
        "dorder_5.0_mean": round(mean(series[5.0]), 5),
    }
    print("  %-12s min_dord=%.5f dord(0.5)=%+.5f dord(1)=%+.5f "
          "dord(2)=%+.5f dord(5)=%+.5f"
          % ("d0_thermal", crys["d0_thermal"]["min_dorder_mean"],
             crys["d0_thermal"]["dorder_0.5_mean"],
             crys["d0_thermal"]["dorder_1.0_mean"],
             crys["d0_thermal"]["dorder_2.0_mean"],
             crys["d0_thermal"]["dorder_5.0_mean"]), flush=True)

    # Exploratory: fine order (thr 0.1) on each ring, noiseless.
    print("== v0.6.0 exploratory: fine order (thr 0.1) ==")
    ringA = [(i, (i + 1) % N) for i in range(N)]
    ringB = [(N + i, N + (i + 1) % N) for i in range(N)]
    expl = {}
    for label, inj, k, ed in (("d0_ringB", inj0, k0, ringB),
                              ("d_pi_ringB", injp, kp, ringB),
                              ("single_ringB", [0], [1.0], ringB),
                              ("d0_ringA", inj0, k0, ringA),
                              ("d_pi_ringA", injp, kp, ringA),
                              ("single_ringA", [0], [1.0], ringA)):
        expl[label] = crystallize_arm(adj, inj, k, ed, label, thr=0.1)
    expl["twist1_ringB"] = crystallize_arm(adj_tw, [1], [1.0], ringB,
                                           "twist1_ringB", thr=0.1)
    # Control: coarse order on ring B (pulse below 0.3 threshold).
    expl["d0_ringB_coarse"] = crystallize_arm(adj, inj0, k0, ringB,
                                              "d0_ringB_coarse")
    expl["d_pi_ringB_coarse"] = crystallize_arm(adj, injp, kp, ringB,
                                                "d_pi_ringB_coarse")

    print("== v0.6.0 Group 3: detection, sigma_j = 0.5 ==")
    detarms = {}
    detarms["d0"] = detection_arm(adj, inj0, k0, "d0")
    detarms["d_pi"] = detection_arm(adj, injp, kp, "d_pi")

    # ---- score against the frozen bars ----
    p = {k: v["peak_mean"] for k, v in arms.items()}
    md = {k: v["min_dorder_mean"] for k, v in crys.items()
          if isinstance(v, dict) and "min_dorder_mean" in v}
    claims = {}
    claims["B1"] = p["d0"] / p["single_A0"] >= 1.5
    claims["B2"] = p["d_pi"] / p["d0"] <= 0.25
    claims["B3"] = (0.35 <= p["d_pi2"] / p["d0"] <= 0.65
                    and p["d_2pi"] / p["d0"] >= 0.8)
    claims["B4"] = (p["twist1_A1"] / p["d0"] >= 1.5
                    and p["twist1_A1"] - p["d_pi"] >= 0.15)
    claims["C1"] = (1.8 <= md["d0_noiseless"] / md["single_noiseless"]
                    <= 2.2
                    and abs(md["d_pi_noiseless"] - md["d0_noiseless"])
                    <= 0.005)
    claims["C2"] = (abs(md["d0_thermal"])
                    <= 0.9 * abs(md["d0_noiseless"]))
    claims["D1"] = (detarms["d0"]["s_needed"] is not None
                    and detarms["d0"]["s_needed"] <= 256)
    sn_pi = detarms["d_pi"]["s_needed"]
    claims["D2"] = (sn_pi is None or sn_pi > 256)
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.6.0 score: %d/%d claims PASS ==" % (n_pass,
                                                      len(claims)))
    for k, v in claims.items():
        print("  %s: %s" % (k, "PASS" if v else "FAIL"))

    out = {
        "version": "0.6.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "arms": arms,
        "crystallize": crys,
        "exploratory_fine_order": expl,
        "detection": detarms,
        "runtime_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", OUT)
    return out


if __name__ == "__main__":
    main()
