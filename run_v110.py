# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.11.0 measurements
(prereg_v0.11.0.md frozen bars). Throat-width sweep at the
twist: noiseless amplification and saturation ceiling over
widths 1/2/4/8, plus S_needed(sigma_j = 0.5, 1.0) at S = 256
with bootstrap verification. Writes results_v0.11.0.json and
prints a summary. Stdlib only. Local only — do NOT push to
GitHub.
"""
import json
import math
import time

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import detection as det
import bee_superposition as bee
import twist_width as tw

N = 48
KAPPA = 1.0
SEEDS = list(range(30, 36))            # scored noiseless block (fresh)
DET_SEEDS = list(range(50000, 50256))  # scored detection block, S = 256
WIDTHS = (1, 2, 4, 8)
SIGMAS = (0.5, 1.0)
OUT = "results_v0.11.0.json"
BOOT_GRID = [1, 2, 4, 8, 16, 32, 64, 128, 256]
N_BOOT = 200
BOOT_SEED = 12345


def mean(xs):
    return sum(xs) / len(xs)


def noiseless_arm(adj, label, T=20.0, dt=0.05):
    """Per-seed peak / signed[0,5] for a single kick at A1, read B1."""
    peaks, s5 = [], []
    for s in SEEDS:
        om = wh.omegas(2 * N, seed=s)
        times, dev = bee.two_site_dev(adj, om, [1], [1.0], 49,
                                      dt=dt, T=T, seed=s)
        peaks.append(max(abs(d) for d in dev))
        win5 = [d for d, t in zip(dev, times) if t <= 5.0]
        s5.append(max(win5, key=lambda d: abs(d)))
    out = {
        "peak_mean": round(mean(peaks), 5),
        "peak_values": [round(v, 5) for v in peaks],
        "signed_5_mean": round(mean(s5), 5),
        "signed_5_values": [round(v, 5) for v in s5],
    }
    print("  %-12s peak=%.5f signed5=%+.5f values=%s"
          % (label, out["peak_mean"], out["signed_5_mean"],
             out["peak_values"]), flush=True)
    return out


def detection_arm(adj_tw, width, sj, label):
    """Signal + null per-seed plateaus (window [2,5], T=6),
    detection stats, bootstrap verification. Returns dict."""
    sites = sym.symmetric_junction_sites(N, width=width)
    noise = jh.noise_list(2 * N, sites, sj)
    sig = det.per_seed_plateaus(adj_tw, 1, 49, 1.0, 0.05, 6.0,
                                DET_SEEDS, noise,
                                omega_offset=777777, t0=2.0, t1=5.0)
    nul = det.per_seed_plateaus(adj_tw, 1, 49, 0.0, 0.05, 6.0,
                                DET_SEEDS, noise,
                                omega_offset=777777, t0=2.0, t1=5.0)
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

    print("== v0.11.0 Group T: noiseless twist x width, seeds 30-35 ==")
    arms = {}
    for w in WIDTHS:
        adj_s = sym.build_symmetric(N, width=w)
        adj_t = tw.build_one_bridge_twist_width(N, width=w)
        arms["straight_w%d" % w] = noiseless_arm(
            adj_s, "straight_w%d" % w)
        arms["twist_w%d" % w] = noiseless_arm(
            adj_t, "twist_w%d" % w)

    amps = {}
    ceils = {}
    for w in WIDTHS:
        tp = arms["twist_w%d" % w]["peak_values"]
        sp = arms["straight_w%d" % w]["peak_values"]
        amps[w] = tw.amplification(tp, sp)
        ceils[w] = tw.ceiling(tp)
        print("  w%d amp=%.2f ceiling=%s"
              % (w, amps[w],
                 round(ceils[w], 4) if ceils[w] is not None else None),
              flush=True)

    print("== v0.11.0 Group D: detection at the twist, S=256 ==")
    detarms = {}
    for sj in SIGMAS:
        for w in WIDTHS:
            adj_t = tw.build_one_bridge_twist_width(N, width=w)
            detarms["twist_w%d_sj%.1f" % (w, sj)] = detection_arm(
                adj_t, w, sj, "twist_w%d_sj%.1f" % (w, sj))

    # ---- score against the frozen bars ----
    claims = {}
    claims["T1"] = all(amps[w] >= 5.0 for w in WIDTHS)
    c2, c4, c8 = ceils[2], ceils[4], ceils[8]
    claims["T2"] = (c2 is not None and c4 is not None
                    and c8 is not None
                    and (c2 - c4) >= 0.2 and (c4 - c8) >= 0.01)
    claims["T3"] = all(arms["twist_w%d" % w]["signed_5_mean"] <= -0.10
                       for w in WIDTHS)
    claims["T4"] = amps[2] > amps[4] > amps[8]
    sn05 = {w: detarms["twist_w%d_sj0.5" % w]["s_needed"]
            for w in WIDTHS}
    claims["D1"] = (sn05[1] is not None
                    and all(sn05[1] < sn05[w] for w in (2, 4, 8)
                            if sn05[w] is not None))
    claims["D2"] = sn05[1] is not None and sn05[1] <= 256
    frac = detarms["twist_w1_sj0.5"]["bootstrap_frac_at_s_needed"]
    claims["D3"] = frac is not None and 0.3 <= frac <= 0.7
    sn10 = {w: detarms["twist_w%d_sj1.0" % w]["s_needed"]
            for w in WIDTHS}
    # None in the JSON means S_needed = inf (diff exactly 0),
    # which also satisfies "> 256".
    claims["D4"] = all(sn10[w] is None or sn10[w] > 256
                       for w in WIDTHS)
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.11.0 score: %d/%d claims PASS ==" % (n_pass,
                                                       len(claims)))
    for k, v in claims.items():
        print("  %s: %s" % (k, "PASS" if v else "FAIL"))

    # ---- exploratory (measured, NOT scored) ----
    expl = {}
    expl["s_needed_order_sj1.0"] = {("w%d" % w): sn10[w]
                                    for w in WIDTHS}
    expl["loglog_slope_w1"] = det.loglog_slope(
        [0.5, 1.0], [sn05[1], sn10[1]]) if (
            sn05[1] is not None and sn10[1] is not None) else None
    straight_sn_w2 = 647  # v0.5.0, straight w2 pulse, sigma_j = 0.5
    expl["twist_vs_straight_s_needed_w2_sj0.5"] = {
        "twist": sn05[2], "straight_v050": straight_sn_w2}
    expl["per_seed_twist_peaks"] = {
        ("w%d" % w): arms["twist_w%d" % w]["peak_values"]
        for w in WIDTHS}
    expl["ceiling_w1"] = ceils[1]

    out = {
        "version": "0.11.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "amps": {("w%d" % w): round(amps[w], 4) for w in WIDTHS},
        "ceilings": {("w%d" % w): (round(ceils[w], 5)
                                   if ceils[w] is not None else None)
                     for w in WIDTHS},
        "arms": arms,
        "detection": detarms,
        "exploratory": expl,
        "runtime_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", OUT)
    return out


if __name__ == "__main__":
    main()
