# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.10.0 measurements
(prereg_v0.10.0.md frozen bars). Phase at the throat: the phase
gate x width 1/2/4/8, and the sustained drive's phase (Delta)
on the crystal. Writes results_v0.10.0.json and prints a
summary. Stdlib only. Local only -- do NOT push to GitHub.
"""
import json
import math
import time

import wormhole as wh
import symmetric as sym
import sound as snd
import phase as ph

N = 48
KAPPA = 1.0
WA, WB = 0.55, 0.45
SEEDS = list(range(20, 26))            # scored, fresh (pilots: 0-2)
WIDTHS = (1, 2, 4, 8)
OUT = "results_v0.10.0.json"


def mean(xs):
    return sum(xs) / len(xs)


def main():
    t0 = time.time()
    adj2 = sym.build_symmetric(N, width=2)
    gdata = {}
    cdata = {}
    for s in SEEDS:
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        print("== seed %d ==" % s, flush=True)
        gdata[s] = {}
        for w in WIDTHS:
            beat = ph.beat_of_seed_width(s, w)
            try:
                g = ph.gate_width(s, w, t_end=700.0)
                gdata[s][w] = {
                    "beat": round(beat, 5),
                    "yield": True,
                    "t_max": g["t_max"],
                    "t_min": g["t_min"],
                    "peak_dmax": round(g["peak_dmax"], 5),
                    "peak_dmin": round(g["peak_dmin"], 5),
                    "peak_diff": round(g["peak_diff"], 5),
                    "peak_ratio": round(g["peak_ratio"], 4),
                    "dmax_throat": round(g["dmax_throat"], 4),
                    "dmin_throat": round(g["dmin_throat"], 4),
                    "d_smooth_sd": round(g["d_smooth_sd"], 4),
                }
                print("  gate w=%d beat=%.5f diff=%+.5f ratio=%.3f "
                      "thr=%.3f/%.3f t=%d/%d"
                      % (w, beat, g["peak_diff"], g["peak_ratio"],
                         g["dmax_throat"], g["dmin_throat"],
                         g["t_max"], g["t_min"]), flush=True)
            except ValueError as e:
                gdata[s][w] = {"beat": round(beat, 5),
                               "yield": False, "error": str(e)}
                print("  gate w=%d beat=%.5f GATE-ERROR %s"
                      % (w, beat, e), flush=True)
        # Thermal crystal arms (uniform sigma=0.5), beat at width 2.
        beat2 = gdata[s][2]["beat"]
        arms = {}
        arms["nodrive"] = ph.thermal_dual(adj2, om, s, {})
        for delta, dlab in ((0.0, "d0"), (math.pi, "dpi")):
            for amp in (0.5, 1.0):
                dm = ph.dual_drive_map(amp, beat2, delta)
                arms["%s_A%.2f" % (dlab, amp)] = ph.thermal_dual(
                    adj2, om, s, dm)
        arms["d0_A0.25"] = ph.thermal_dual(
            adj2, om, s, ph.dual_drive_map(0.25, beat2, 0.0))
        nd = arms["nodrive"]
        cdata[s] = {
            "beat": beat2,
            "nodrive": {
                "p_near": round(nd["p_near"], 5),
                "p_mid": round(nd["p_mid"], 5),
                "p_far": round(nd["p_far"], 5),
                "contrast": round(nd["contrast"], 5),
            },
        }
        for lab in ("d0_A0.25", "d0_A0.50", "dpi_A0.50",
                    "d0_A1.00", "dpi_A1.00"):
            a = arms[lab]
            cdata[s][lab] = {
                "p_near": round(a["p_near"], 5),
                "p_far": round(a["p_far"], 5),
                "near_gain": round(a["p_near"] - nd["p_near"], 5),
                "far_gain": round(a["p_far"] - nd["p_far"], 5),
            }
            print("  %-9s near=%.4f (%+.4f) far=%.4f (%+.4f)"
                  % (lab, a["p_near"], a["p_near"] - nd["p_near"],
                     a["p_far"], a["p_far"] - nd["p_far"]), flush=True)

    # ================= Score against the frozen bars =================
    def diffs(w):
        return [gdata[s][w]["peak_diff"] for s in SEEDS
                if gdata[s][w].get("yield")]
    claims = {}
    # G1: chaotic at width 1 (sd ratio + mixed signs).
    d1 = diffs(1)
    d2 = diffs(2)
    claims["G1"] = (ph.sample_sd(d1) >= 5.0 * ph.sample_sd(d2)
                    and not (all(x > 0 for x in d1)
                             or all(x < 0 for x in d1)))
    # G2: gate replicates at width 2.
    claims["G2"] = mean(d2) >= 0.003
    # G3: gate reverses at width 4.
    claims["G3"] = mean(diffs(4)) <= -0.001
    # G4: gate dies at width 8 (>= 5/6 yield).
    d8 = diffs(8)
    claims["G4"] = (mean([abs(x) for x in d8]) <= 0.001
                    and len(d8) >= 5)
    # G5: mechanism -- beat and throat gap shrink with width.
    b2 = mean([gdata[s][2]["beat"] for s in SEEDS])
    b8 = mean([gdata[s][8]["beat"] for s in SEEDS])
    thr2 = mean([abs(gdata[s][2]["dmax_throat"]) for s in SEEDS])
    thr8 = mean([abs(gdata[s][8]["dmax_throat"]) for s in SEEDS
                 if gdata[s][8].get("yield")])
    claims["G5"] = (b8 <= b2 - 0.005 and thr8 <= thr2 - 0.2)
    # C1: Delta=0 heals at A=0.5.
    claims["C1"] = mean([cdata[s]["d0_A0.50"]["near_gain"]
                         for s in SEEDS]) >= 0.02
    # C2: Delta=pi anti-heals at A=0.5.
    claims["C2"] = mean([cdata[s]["dpi_A0.50"]["near_gain"]
                         for s in SEEDS]) <= -0.005
    # C3: phase flips the crystal response.
    claims["C3"] = (mean([cdata[s]["d0_A0.50"]["near_gain"]
                          for s in SEEDS])
                    - mean([cdata[s]["dpi_A0.50"]["near_gain"]
                            for s in SEEDS])) >= 0.02
    # C4: dose grows, localization holds at A=1.0.
    claims["C4"] = (mean([cdata[s]["d0_A1.00"]["near_gain"]
                          for s in SEEDS]) >= 0.05
                    and mean([cdata[s]["d0_A1.00"]["far_gain"]
                              for s in SEEDS]) <= 0.025)
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.10.0 score: %d/%d claims PASS ==" % (n_pass,
                                                       len(claims)))
    for kk, vv in claims.items():
        print("  %s: %s" % (kk, "PASS" if vv else "FAIL"))

    out = {
        "version": "0.10.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "system": {
            "n": N, "kappa": KAPPA, "w_a": WA, "w_b": WB,
            "detuning": WA - WB, "seeds": SEEDS,
            "gate_t_end": 700.0, "gate_dt": 0.05,
            "gate_injects": [0, 2], "gate_kicks": [1.0, 1.0],
            "gate_read": 49, "thermal_sigma": 0.5,
            "thermal_T": 400.0, "thermal_tail": [100.0, 400.0],
        },
        "group_g": {str(s): gdata[s] for s in SEEDS},
        "group_c": {str(s): cdata[s] for s in SEEDS},
        "mechanism": {
            "mean_beat_w2": round(b2, 5),
            "mean_beat_w8": round(b8, 5),
            "mean_abs_throat_dmax_w2": round(thr2, 4),
            "mean_abs_throat_dmax_w8": round(thr8, 4),
            "sd_diff_w1": round(ph.sample_sd(d1), 5),
            "sd_diff_w2": round(ph.sample_sd(d2), 5),
        },
        "runtime_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", OUT)
    return out


if __name__ == "__main__":
    main()
