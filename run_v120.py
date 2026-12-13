# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.12.0 measurements
(prereg_v0.12.0.md frozen bars). The gate-size law: gate
difference vs throat phase gap across seeds and widths 1/2/4/6/8
(detuning 0.10, t_end = 700), plus the detuning arm that moves
the gap at fixed width (widths 2/4, detuning 0.050/0.075,
t_end = 1400). Scored seeds 36-47 (fresh). Robustness re-run:
python3 run_v120.py --seeds 48-59 --out /tmp/results_v0.12.0_robust.json
(kept out of the package). Writes results_v0.12.0.json by default;
the JSON carries no runtime field, so a deterministic re-run
reproduces it byte-for-byte. Stdlib only. Public on GitHub.
"""
import argparse
import json
import time

import gate_law as gl

N = 48
KAPPA = 1.0
WIDTHS_A = (1, 2, 4, 6, 8)          # Arm A: detuning 0.10
DET_A = 0.10
T_END_A = 700.0
WIDTHS_B = (2, 4)                   # Arm B: detuning arm
DETS_B = (0.050, 0.075)
T_END_B = 1400.0


def cell_of(g):
    return {
        "yield": True,
        "t_max": g["t_max"],
        "t_min": g["t_min"],
        "peak_dmax": round(g["peak_dmax"], 6),
        "peak_dmin": round(g["peak_dmin"], 6),
        "peak_diff": round(g["peak_diff"], 6),
        "peak_ratio": round(g["peak_ratio"], 4),
        "dmax_throat": round(g["dmax_throat"], 4),
        "dmin_throat": round(g["dmin_throat"], 4),
        "gap": round(g["gap"], 4),
        "gap_dmin": round(g["gap_dmin"], 4),
        "swing": round(g["swing"], 4),
        "beat": round(g["beat"], 5),
        "d_smooth_sd": round(g["d_smooth_sd"], 4),
    }


def run_cell(seed, width, detuning, t_end):
    try:
        return cell_of(gl.gate_law(seed, width, detuning=detuning,
                                   t_end=t_end))
    except ValueError as e:
        return {"yield": False, "error": str(e)}


def yielding(cells):
    return [c for c in cells if c.get("yield")]


def stats_block(cells):
    ys = yielding(cells)
    if len(ys) < 3:
        return {"n_yield": len(ys), "n_total": len(cells)}
    st = gl.law_stats(ys)
    # Diagnostics (not scored): swing / gap_dmin correlations.
    diffs = [c["peak_diff"] for c in ys]
    st["spearman_swing"] = gl.spearman([c["swing"] for c in ys],
                                       diffs)
    st["spearman_gap_dmin"] = gl.spearman(
        [c["gap_dmin"] for c in ys], diffs)
    st["mean_beat"] = gl.mean([c["beat"] for c in ys])
    st["max_abs_diff"] = max(abs(d) for d in diffs)
    st["mean_abs_diff"] = gl.mean([abs(d) for d in diffs])
    out = {"n_yield": len(ys), "n_total": len(cells)}
    for k, v in st.items():
        out[k] = round(v, 6) if isinstance(v, float) else v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="36-47",
                    help="inclusive range, e.g. 36-47")
    ap.add_argument("--out", default="results_v0.12.0.json")
    args = ap.parse_args()
    lo, hi = (int(x) for x in args.seeds.split("-"))
    seeds = list(range(lo, hi + 1))
    t0 = time.time()

    arm_a = {}   # arm_a[width][seed]
    for w in WIDTHS_A:
        arm_a[w] = {}
        for s in seeds:
            c = run_cell(s, w, DET_A, T_END_A)
            arm_a[w][s] = c
            if c["yield"]:
                print("A w=%d seed=%d diff=%+.6f gap=%.3f beat=%.4f"
                      % (w, s, c["peak_diff"], c["gap"], c["beat"]),
                      flush=True)
            else:
                print("A w=%d seed=%d GATE-ERROR %s"
                      % (w, s, c["error"]), flush=True)
    arm_b = {}   # arm_b[(width, det)][seed]
    for w in WIDTHS_B:
        for det in DETS_B:
            arm_b[(w, det)] = {}
            for s in seeds:
                c = run_cell(s, w, det, T_END_B)
                arm_b[(w, det)][s] = c
                if c["yield"]:
                    print("B w=%d det=%.3f seed=%d diff=%+.6f "
                          "gap=%.3f" % (w, det, s, c["peak_diff"],
                                         c["gap"]), flush=True)
                else:
                    print("B w=%d det=%.3f seed=%d GATE-ERROR %s"
                          % (w, det, s, c["error"]), flush=True)

    stats_a = {w: stats_block([arm_a[w][s] for s in seeds])
               for w in WIDTHS_A}
    stats_b = {(w, det): stats_block(
        [arm_b[(w, det)][s] for s in seeds])
        for w in WIDTHS_B for det in DETS_B}

    # ================= Score against the frozen bars =================
    claims = {}
    s1, s2, s4, s6, s8 = (stats_a[w] for w in (1, 2, 4, 6, 8))
    # L1: the w2 gate-size law.
    claims["L1"] = (s2.get("spearman", 0.0) >= 0.60
                    and 0.03 <= s2.get("slope", 0.0) <= 0.20)
    # L2: the law fails at w1 (chaos).
    claims["L2"] = (s1.get("sd_diff", 0.0)
                    >= 5.0 * s2.get("sd_diff", 0.0)
                    and s1.get("spearman", 1.0) < 0.60)
    # L3: the w4 slope reversal.
    claims["L3"] = (s4.get("spearman", 0.0) <= -0.40
                    and s4.get("slope", 0.0) < 0.0)
    # L4: the w8 death.
    claims["L4"] = (s8.get("mean_abs_diff", 1.0) <= 0.001
                    and s8.get("max_abs_diff", 1.0) <= 0.002
                    and s8["n_yield"] >= 10)
    # L5: decay through w6, no flip back.
    claims["L5"] = (-0.001 <= s6.get("mean_diff", 1.0) <= 0.0
                    and abs(s6.get("mean_diff", 1.0))
                    < abs(s4.get("mean_diff", 0.0)))
    b_w2_050 = stats_b[(2, 0.050)]
    b_w2_075 = stats_b[(2, 0.075)]
    b_w4_050 = stats_b[(4, 0.050)]
    b_w4_075 = stats_b[(4, 0.075)]
    # L6: matched-gap sign split.
    claims["L6"] = (b_w2_050.get("mean_diff", 0.0) >= 0.0008
                    and b_w4_075.get("mean_diff", 0.0) <= -0.0008
                    and abs(b_w2_050.get("mean_gap", 0.0)
                            - b_w4_075.get("mean_gap", 1.0)) <= 0.10
                    and b_w2_050["n_yield"] >= 8
                    and b_w4_075["n_yield"] >= 8)
    # L7: detuning dose-response at w2 (strictly increasing).
    claims["L7"] = (b_w2_050.get("mean_diff", 0.0)
                    < b_w2_075.get("mean_diff", 0.0)
                    < s2.get("mean_diff", 0.0)
                    and b_w2_050["n_yield"] >= 8
                    and b_w2_075["n_yield"] >= 8)
    # L8: detuning dose-response at w4 (strictly decreasing).
    claims["L8"] = (b_w4_050.get("mean_diff", 0.0)
                    > b_w4_075.get("mean_diff", 0.0)
                    > s4.get("mean_diff", 0.0)
                    and b_w4_050["n_yield"] >= 8
                    and b_w4_075["n_yield"] >= 8)
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.12.0 score: %d/%d claims PASS (seeds %s) =="
          % (n_pass, len(claims), args.seeds))
    for kk in sorted(claims):
        print("  %s: %s" % (kk, "PASS" if claims[kk] else "FAIL"))
    for w in WIDTHS_A:
        st = stats_a[w]
        print("  A w=%d yield %d/%d mean_diff=%+.6f mean_gap=%.3f "
              "rho=%+.3f slope=%+.4f"
              % (w, st["n_yield"], st["n_total"],
                 st.get("mean_diff", float("nan")),
                 st.get("mean_gap", float("nan")),
                 st.get("spearman", float("nan")),
                 st.get("slope", float("nan"))))
    for w in WIDTHS_B:
        for det in DETS_B:
            st = stats_b[(w, det)]
            print("  B w=%d det=%.3f yield %d/%d mean_diff=%+.6f "
                  "mean_gap=%.3f rho=%+.3f"
                  % (w, det, st["n_yield"], st["n_total"],
                     st.get("mean_diff", float("nan")),
                     st.get("mean_gap", float("nan")),
                     st.get("spearman", float("nan"))))
    print("runtime %.1f s" % (time.time() - t0))

    out = {
        "version": "0.12.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "system": {
            "n": N, "kappa": KAPPA, "mean_tone": gl.MEAN_TONE,
            "seeds": seeds,
            "arm_a": {"widths": list(WIDTHS_A), "detuning": DET_A,
                      "t_end": T_END_A},
            "arm_b": {"widths": list(WIDTHS_B),
                      "detunings": list(DETS_B),
                      "t_end": T_END_B},
            "gate_injects": [0, 2], "gate_kicks": [1.0, 1.0],
            "gate_read": 49, "gate_dt": 0.05,
        },
        "arm_a": {str(w): {str(s): arm_a[w][s] for s in seeds}
                  for w in WIDTHS_A},
        "arm_b": {"w%d_det%.3f" % (w, det):
                  {str(s): arm_b[(w, det)][s] for s in seeds}
                  for w in WIDTHS_B for det in DETS_B},
        "stats_a": {str(w): stats_a[w] for w in WIDTHS_A},
        "stats_b": {"w%d_det%.3f" % (w, det): stats_b[(w, det)]
                    for w in WIDTHS_B for det in DETS_B},
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", args.out)
    return out


if __name__ == "__main__":
    main()
