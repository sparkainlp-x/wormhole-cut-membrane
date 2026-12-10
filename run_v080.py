# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Scored run — wormhole-cut-membrane v0.8.0: overall equilibrium
focus. The calibrator formula ported into the membrane, sound as
an option. Frozen D* and omega_b tables are from Phase 1
(prereg_v0.8.0.md); bars are frozen there too. No bar moves after
this run. Local only — NOT pushed.

Usage: python3 run_v080.py  (writes results_v0.8.0.json/.md)
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import equilibrium as eq
import symmetric as sym
import junction_heat as jh

SEEDS = list(range(10, 20))
T = 250
DT = 0.05
STEPS = int(T / DT)
T0, T1 = 150.0, 250.0
KP0 = 0.15
DETUNE = 0.05
BAND = 0.01
HOLD = 2.0

# Frozen Phase 1 references (prereg_v0.8.0.md). Never re-measured.
D_STAR = {
    "0.1": {10: 0.94113, 11: 0.94582, 12: 0.94453, 13: 0.94576,
            14: 0.94597, 15: 0.94487, 16: 0.94011, 17: 0.94070,
            18: 0.94806, 19: 0.94403},
    "0.3": {10: 0.90494, 11: 0.92013, 12: 0.90932, 13: 0.92305,
            14: 0.91935, 15: 0.91735, 16: 0.90701, 17: 0.90784,
            18: 0.92311, 19: 0.92245},
    "heat0.5": {10: 0.94124, 11: 0.94011, 12: 0.94435, 13: 0.94122,
                14: 0.94389, 15: 0.94092, 16: 0.93906, 17: 0.93922,
                18: 0.94455, 19: 0.94023},
}
BEAT = {10: 0.08164, 11: 0.08068, 12: 0.07818, 13: 0.08006,
        14: 0.07970, 15: 0.08098, 16: 0.08251, 17: 0.08301,
        18: 0.07943, 19: 0.08280}

# Frozen bars (prereg_v0.8.0.md).
BAR_E1 = 0.95
BAR_E2 = 0.002
BAR_E3 = 0.01
BAR_E4 = 1.00
BAR_E5 = 0.001
BAR_E6_LO, BAR_E6_HI = 0.9, 1.1
BAR_E7_LO, BAR_E7_HI = 0.7, 1.4
BAR_E8 = 0.95


def mean(xs):
    return sum(xs) / len(xs)


def run_arm(sigma_key, mode, lever="both", sound="none"):
    """One scored arm. sigma_key: "0.1", "0.3", or "heat0.5".
    Returns per-seed dicts."""
    adj = sym.build_symmetric(48, width=2, axis=1)
    bp = eq.symmetric_bridge_pairs()
    sigma = {"0.1": 0.1, "0.3": 0.3}.get(sigma_key, 0.0)
    noise = None
    if sigma_key == "heat0.5":
        sites = sym.symmetric_junction_sites(48, width=2, axis=1)
        noise = jh.noise_list(96, sites, 0.5, base=0.0)
    out = []
    for s in SEEDS:
        om = eq.detuned_omegas(48, s, detune=DETUNE)
        dstar = D_STAR[sigma_key][s]
        w = BEAT[s] if sound == "res" else (
            2.0 * BEAT[s] if sound == "off" else 0.0)
        r = eq.run_equilibrium(
            adj, om, bp, STEPS, DT, mode=mode, d_star=dstar,
            lever=lever, kp0=KP0,
            sound_amp=eq.SOUND_AMP if sound in ("res", "off") else 0.0,
            sound_w=w, noise_sigma=sigma if noise is None else noise,
            seed=s)
        m, sd = eq.late_stats(r["d_series"], r["times"], T0, T1)
        tb = eq.time_to_band(r["d_series"], r["times"], dstar,
                             BAND, hold=HOLD)
        out.append({"seed": s, "late_mean": m, "late_std": sd,
                    "var": sd * sd, "offset": m - dstar,
                    "t_band": tb if tb is not None else float(T),
                    "t_band_none": tb is None, "sat": r["sat"],
                    "corr": r["corr"]})
    return out


def main():
    arms = {}
    for key in ("0.1", "0.3"):
        arms[("OBS", key)] = run_arm(key, "OBS")
        arms[("ANCHOR", key)] = run_arm(key, "SELF", lever="anchor")
        arms[("COUPLING", key)] = run_arm(key, "SELF",
                                          lever="coupling")
        arms[("BOTH", key)] = run_arm(key, "SELF", lever="both")
    arms[("BOTH+res", "0.1")] = run_arm("0.1", "SELF", lever="both",
                                         sound="res")
    arms[("BOTH+off", "0.1")] = run_arm("0.1", "SELF", lever="both",
                                         sound="off")
    arms[("OBS", "heat0.5")] = run_arm("heat0.5", "OBS")
    arms[("BOTH", "heat0.5")] = run_arm("heat0.5", "SELF", lever="both")

    def vr(name, key):
        return (mean([r["var"] for r in arms[(name, key)]])
                / mean([r["var"] for r in arms[("OBS", key)]]))

    res = {"arms": {}, "claims": {}}
    for (name, key), rows in arms.items():
        res["arms"]["%s@%s" % (name, key)] = {
            "mean_var": mean([r["var"] for r in rows]),
            "mean_late_std": mean([r["late_std"] for r in rows]),
            "mean_abs_offset": mean([abs(r["offset"]) for r in rows]),
            "mean_t_band": mean([r["t_band"] for r in rows]),
            "n_t_band_none": sum(1 for r in rows if r["t_band_none"]),
            "mean_sat": mean([r["sat"] for r in rows]),
            "mean_corr": (mean([r["corr"] for r in rows
                                if r["corr"] is not None])
                          if any(r["corr"] is not None for r in rows)
                          else None),
            "per_seed": rows,
        }
    vr_both = {k: vr("BOTH", k) for k in ("0.1", "0.3")}
    vr_anchor = {k: vr("ANCHOR", k) for k in ("0.1", "0.3")}
    vr_coupling = {k: vr("COUPLING", k) for k in ("0.1", "0.3")}
    vr_both_res = vr("BOTH+res", "0.1")
    vr_both_off = vr("BOTH+off", "0.1")
    vr_both_heat = vr("BOTH", "heat0.5")

    e1 = mean([vr_both[k] for k in ("0.1", "0.3")])
    e2 = (mean([vr_anchor[k] for k in ("0.1", "0.3")])
          - mean([vr_both[k] for k in ("0.1", "0.3")]))
    prod = mean([vr_anchor[k] * vr_coupling[k]
                 for k in ("0.1", "0.3")])
    e3 = mean([vr_both[k] for k in ("0.1", "0.3")]) - prod
    e4 = max(vr_both[k] for k in ("0.1", "0.3"))
    e5 = mean([mean([abs(r["offset"]) for r in arms[("BOTH", k)]])
               for k in ("0.1", "0.3")])
    e6_res = vr_both_res / vr_both["0.1"]
    e6_off = vr_both_off / vr_both["0.1"]
    tb_obs = mean([r["t_band"] for r in arms[("OBS", "0.1")]])
    tb_both = mean([r["t_band"] for r in arms[("BOTH", "0.1")]])
    e7 = tb_both / tb_obs
    e8 = vr_both_heat

    claims = {
        "E1": {"value": e1, "bar": BAR_E1, "pass": e1 <= BAR_E1,
               "detail": "mean var ratio BOTH %.3f / %.3f" % (
                   vr_both["0.1"], vr_both["0.3"])},
        "E2": {"value": e2, "bar": BAR_E2, "pass": e2 >= BAR_E2,
               "detail": "anchor %.3f - both %.3f" % (
                   mean([vr_anchor[k] for k in ("0.1", "0.3")]),
                   mean([vr_both[k] for k in ("0.1", "0.3")]))},
        "E3": {"value": e3, "bar": BAR_E3, "pass": abs(e3) <= BAR_E3,
               "detail": "both %.3f - product %.3f" % (
                   mean([vr_both[k] for k in ("0.1", "0.3")]), prod)},
        "E4": {"value": e4, "bar": BAR_E4, "pass": e4 <= BAR_E4,
               "detail": "max var ratio BOTH"},
        "E5": {"value": e5, "bar": BAR_E5, "pass": e5 <= BAR_E5,
               "detail": "mean |offset| BOTH"},
        "E6": {"value": [e6_res, e6_off], "bar": [BAR_E6_LO, BAR_E6_HI],
               "pass": (BAR_E6_LO <= e6_res <= BAR_E6_HI
                        and BAR_E6_LO <= e6_off <= BAR_E6_HI),
               "detail": "res/BOTH %.3f off/BOTH %.3f"
                         % (e6_res, e6_off)},
        "E7": {"value": e7, "bar": [BAR_E7_LO, BAR_E7_HI],
               "pass": BAR_E7_LO <= e7 <= BAR_E7_HI,
               "detail": "t_band BOTH %.2f / OBS %.2f"
                         % (tb_both, tb_obs)},
        "E8": {"value": e8, "bar": BAR_E8, "pass": e8 <= BAR_E8,
               "detail": "var ratio BOTH at sigma_j=0.5"},
    }
    res["claims"] = claims
    res["var_ratios"] = {
        "BOTH": vr_both, "ANCHOR": vr_anchor,
        "COUPLING": vr_coupling, "BOTH+res@0.1": vr_both_res,
        "BOTH+off@0.1": vr_both_off, "BOTH@heat0.5": vr_both_heat}
    n_pass = sum(1 for c in claims.values() if c["pass"])
    res["score"] = "%d/%d" % (n_pass, len(claims))
    with open("results_v0.8.0.json", "w") as f:
        json.dump(res, f, indent=1)
    lines = []
    lines.append("# Copyright (c) 2026 Jean-Francois Brisson "
                 "(Spark AI NLP)")
    lines.append("# SPDX-License-Identifier: AGPL-3.0-only")
    lines.append("# Results — wormhole-cut-membrane v0.8.0: overall "
                 "equilibrium focus")
    lines.append("")
    lines.append("The calibrator formula ported into the symmetric "
                 "wormhole, sound as an option. Measured Dec 10, "
                 "2026. Local only — NOT pushed to GitHub.")
    lines.append("")
    lines.append("**Score: %s claims PASS.** Tests: see README."
                 % res["score"])
    lines.append("")
    lines.append("Classical toy only. \"Sound\" = an oscillatory "
                 "drive at frequency f in toy time units — NOT real "
                 "acoustic sound. No claims about real hearing, "
                 "real brains, healing, consciousness, or "
                 "self-awareness. D is geometric overlap. No Phi.")
    lines.append("")
    lines.append("## System (measured)")
    lines.append("")
    lines.append("Symmetric throat w2 (bridges {0, 2}, axis 1), "
                 "N = 48, kappa = 1.0, dt = 0.05, T = 250, "
                 "all-zero init. Rings detuned (mean omega +0.05 "
                 "ring A, -0.05 ring B, spread 0.05). Ported loop: "
                 "gain 4.0, DELTA_MAX 0.05, SIGMA_OBS 0.02, "
                 "kp0 = 0.15. D* frozen per (seed, sigma) from "
                 "Phase 1 (prereg_v0.8.0.md). Sound: bridge "
                 "coupling x (1 + 0.05 sin(omega_b t)), omega_b "
                 "per-seed emergent beat (0.078-0.083). Late "
                 "window [150, 250]. Scored seeds 10-19.")
    lines.append("")
    lines.append("## Var ratios vs OBS (late-window D variance)")
    lines.append("")
    lines.append("| arm | sigma 0.1 | sigma 0.3 | heat 0.5 |")
    lines.append("|---|---|---|---|")
    lines.append("| BOTH | %.3f | %.3f | %.3f |" % (
        vr_both["0.1"], vr_both["0.3"], vr_both_heat))
    lines.append("| ANCHOR | %.3f | %.3f | — |" % (
        vr_anchor["0.1"], vr_anchor["0.3"]))
    lines.append("| COUPLING | %.3f | %.3f | — |" % (
        vr_coupling["0.1"], vr_coupling["0.3"]))
    lines.append("| BOTH+resonant | %.3f | — | — |" % vr_both_res)
    lines.append("| BOTH+off-res. | %.3f | — | — |" % vr_both_off)
    lines.append("")
    lines.append("## Claims")
    lines.append("")
    for k in ("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8"):
        c = claims[k]
        v = c["value"]
        vs = ("%.3f / %.3f" % tuple(v) if isinstance(v, list)
              else "%.4f" % v)
        bs = (str(c["bar"]) if not isinstance(c["bar"], list)
              else "[%.2f, %.2f]" % tuple(c["bar"]))
        lines.append("- **%s — %s.** value %s, bar %s. %s" % (
            k, "PASS" if c["pass"] else "FAIL", vs, bs, c["detail"]))
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append("Full per-seed numbers in `results_v0.8.0.json`.")
    with open("results_v0.8.0.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("score:", res["score"])
    for k, c in claims.items():
        print(k, "PASS" if c["pass"] else "FAIL", c["value"],
              c["detail"])


if __name__ == "__main__":
    main()
