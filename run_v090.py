# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.9.0 measurements
(prereg_v0.9.0.md frozen bars). Sound crystallization
patterns: does sound shape WHERE and HOW the membrane
crystallizes -- a spatial pattern, not an average?
Writes results_v0.9.0.json and prints a summary.
Stdlib only. Local only -- do NOT push to GitHub.
"""
import json
import math
import time

import wormhole as wh
import symmetric as sym
import bee_superposition as bee
import sound as snd
import pattern as pat

N = 48
KAPPA = 1.0
WA, WB = 0.55, 0.45
SEEDS = list(range(10, 16))            # scored, fresh (pilots: 0-5)
TONE_W = 0.5
OUT = "results_v0.9.0.json"


def mean(xs):
    return sum(xs) / len(xs)


def beat_of_seed(seed):
    """Per-seed noiseless beat over [100, 200], v0.7.0 protocol."""
    om = snd.detuned_omegas(N, seed, wA=WA, wB=WB)
    adj = sym.build_symmetric(N, width=2)
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=seed)
    _t, traj = snd.run_driven(adj, om, 2000, 0.05, seed=seed,
                              init=eq, stride=2000)
    fA, fB = snd.collective_frequencies(traj[0], traj[1], 100.0,
                                        200.0)
    return fA - fB


def main():
    t0 = time.time()
    adj = sym.build_symmetric(N, width=2)
    jnoise = pat.junction_heat_noise(2 * N, 0.5, 0.5)
    inj, k = bee.superposed_kicks(0.0)
    pdata = {}
    gdata = {}
    for s in SEEDS:
        beat = beat_of_seed(s)
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        print("== seed %d beat=%.5f ==" % (s, beat), flush=True)
        arms = {}
        # Thermal crystal arms (uniform sigma=0.5).
        for label, drv in (
                ("nodrive", None),
                ("beat", snd.additive_drive(0.5, beat, 0.0)),
                ("tone", snd.additive_drive(0.5, TONE_W, 0.0))):
            out = pat.run_thermal_pattern(adj, om, s, drv, 0.5)
            arms[label] = out
            print("  uniform %-8s near=%.4f far=%.4f mid=%.4f "
                  "C=%+.4f masym=%.4f"
                  % (label, out["p_near"], out["p_far"],
                     out["p_mid"], out["contrast"], out["masym"]),
                  flush=True)
        # Junction-heat arms.
        for label, drv in (
                ("jheat_nodrive", None),
                ("jheat_beat", snd.additive_drive(0.5, beat, 0.0))):
            out = pat.run_thermal_pattern(adj, om, s, drv, jnoise)
            arms[label] = out
            print("  jheat   %-8s near=%.4f far=%.4f C=%+.4f"
                  % (label, out["p_near"], out["p_far"],
                     out["contrast"]), flush=True)
        # Beat-fit amplitudes on the no-drive arm.
        nd = arms["nodrive"]
        nb_amp = pat.beat_fit_amp(nd["times"], nd["near_series"],
                                  beat)
        fb_amp = pat.beat_fit_amp(nd["times"], nd["far_series"],
                                  beat)
        pdata[s] = {
            "beat": round(beat, 5),
            "nodrive": {
                "p_near": round(nd["p_near"], 5),
                "p_mid": round(nd["p_mid"], 5),
                "p_far": round(nd["p_far"], 5),
                "contrast": round(nd["contrast"], 5),
                "a_contrast": round(nd["a_contrast"], 5),
                "masym": round(nd["masym"], 5),
                "near_beat_amp": round(nb_amp, 5),
                "far_beat_amp": round(fb_amp, 5),
            },
            "beat_drive": {
                "p_near": round(arms["beat"]["p_near"], 5),
                "p_far": round(arms["beat"]["p_far"], 5),
                "contrast": round(arms["beat"]["contrast"], 5),
                "near_gain": round(arms["beat"]["p_near"]
                                   - nd["p_near"], 5),
                "far_gain": round(arms["beat"]["p_far"]
                                  - nd["p_far"], 5),
            },
            "tone_drive": {
                "p_near": round(arms["tone"]["p_near"], 5),
                "near_gain": round(arms["tone"]["p_near"]
                                   - nd["p_near"], 5),
            },
            "jheat": {
                "nodrive_near": round(
                    arms["jheat_nodrive"]["p_near"], 5),
                "beat_near": round(
                    arms["jheat_beat"]["p_near"], 5),
                "near_gain": round(
                    arms["jheat_beat"]["p_near"]
                    - arms["jheat_nodrive"]["p_near"], 5),
            },
        }
        print("  beat-fit amps: near=%.4f far=%.4f (nodrive)"
              % (nb_amp, fb_amp), flush=True)
        # Phase-gated kick.
        g = pat.phase_gate_peaks(adj, om, s, inj, k, 49)
        gdata[s] = {
            "t_max": g["t_max"],
            "t_min": g["t_min"],
            "dmax_d": round(g["dmax"]["d_smooth"], 4),
            "dmin_d": round(g["dmin"]["d_smooth"], 4),
            "dmax_throat": round(g["dmax"]["throat_diff"], 4),
            "dmin_throat": round(g["dmin"]["throat_diff"], 4),
            "peak_dmax": round(g["dmax"]["peak"], 5),
            "peak_dmin": round(g["dmin"]["peak"], 5),
            "peak_diff": round(g["dmax"]["peak"]
                               - g["dmin"]["peak"], 5),
            "peak_ratio": round(g["dmax"]["peak"]
                                / g["dmin"]["peak"], 4),
        }
        print("  gate: Dmax t=%.0f peak=%.5f | Dmin t=%.0f "
              "peak=%.5f | diff=%+.5f ratio=%.3f"
              % (g["t_max"], g["dmax"]["peak"], g["t_min"],
                 g["dmin"]["peak"],
                 gdata[s]["peak_diff"], gdata[s]["peak_ratio"]),
              flush=True)

    # ================= Score against the frozen bars =================
    claims = {}
    claims["P1"] = mean([pdata[s]["nodrive"]["contrast"]
                         for s in SEEDS]) <= -0.10
    claims["P2"] = mean([pdata[s]["beat_drive"]["near_gain"]
                         for s in SEEDS]) >= 0.02
    claims["P3"] = abs(mean([pdata[s]["beat_drive"]["far_gain"]
                             for s in SEEDS])) <= 0.02
    claims["P4"] = (mean([pdata[s]["nodrive"]["near_beat_amp"]
                          for s in SEEDS])
                    - mean([pdata[s]["nodrive"]["far_beat_amp"]
                            for s in SEEDS])) >= 0.012
    claims["P5"] = (mean([pdata[s]["beat_drive"]["near_gain"]
                          for s in SEEDS])
                    - mean([pdata[s]["tone_drive"]["near_gain"]
                            for s in SEEDS])) >= 0.015
    claims["P6"] = mean([pdata[s]["jheat"]["near_gain"]
                         for s in SEEDS]) >= 0.015
    claims["G1"] = mean([gdata[s]["peak_diff"]
                         for s in SEEDS]) >= 0.003
    claims["G2"] = sum(1 for s in SEEDS
                       if gdata[s]["peak_diff"] > 0) >= 5
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.9.0 score: %d/%d claims PASS =="
          % (n_pass, len(claims)))
    for kk, vv in claims.items():
        print("  %s: %s" % (kk, "PASS" if vv else "FAIL"))

    out = {
        "version": "0.9.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "system": {
            "n": N, "kappa": KAPPA, "w_a": WA, "w_b": WB,
            "detuning": WA - WB, "seeds": SEEDS,
            "tone_w": TONE_W, "drive_amp": 0.5,
            "thermal_sigma": 0.5, "thermal_T": 400.0,
            "thermal_tail": [100.0, 400.0],
            "junction_sigma_j": 0.5,
        },
        "group_p": pdata,
        "group_g": gdata,
        "runtime_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", OUT)
    return out


if __name__ == "__main__":
    main()
