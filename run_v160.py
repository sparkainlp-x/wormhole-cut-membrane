# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.16.0 measurements
(prereg_v0.16.0.md frozen bars). Sub-floor detonation
tail + detuning-dependence of the gap scales. Arm A:
detuning 0.10, seeds 10001-13000. Arm B: 0.09, seeds
20001-21000. Arm C: 0.11, seeds 30001-31000. Robustness:
python3 run_v160.py --robust --out /tmp/results_v0.16.0_robust.json
(seeds 40001-40600 / 41001-41500 / 42001-42500, kept out
of the package). Writes results_v0.16.0.json by default;
no runtime field, deterministic re-run byte-for-byte.
Per-arm cell caches in /tmp (resume only; delete to
re-measure). Cells measured in parallel, order preserved.
Stdlib only. Local only — NOT pushed to GitHub.
"""
import argparse
import json
import math
import os
from multiprocessing import Pool

import failure_predict as fp
import threshold_screen as ts
import second_stage as ss
import tail

ARMS = {
    "A": {"detuning": 0.10, "seeds": list(range(10001, 13001))},
    "B": {"detuning": 0.09, "seeds": list(range(20001, 21001))},
    "C": {"detuning": 0.11, "seeds": list(range(30001, 31001))},
}
ROBUST_ARMS = {
    "A": {"detuning": 0.10, "seeds": list(range(40001, 40601))},
    "B": {"detuning": 0.09, "seeds": list(range(41001, 41501))},
    "C": {"detuning": 0.11, "seeds": list(range(42001, 42501))},
}
CELL_KEYS = ("peak_dmax", "peak_dmin", "peak_diff", "gap",
             "gap_dmin", "swing", "beat", "realized_detuning",
             "early_gap_max", "coh_max", "coh_min", "t_max",
             "t_min", "neg_d_amp", "neg_r_min",
             "neg_sharp_max", "bridge_disagree_max",
             "bridge_disagree_min", "r_a_max", "r_b_max",
             "d_at_max", "d_at_min")


def run_cell(args):
    seed, detuning = args
    try:
        c = tail.cell(seed, detuning=detuning, t_end=700.0,
                      width=2)
    except ValueError as e:
        return {"seed": seed, "yield": False,
                "failure": "non_yield", "error": str(e)}
    out = {"seed": seed, "yield": True, "failure": c["failure"]}
    for k in CELL_KEYS:
        out[k] = round(c[k], 6)
    out["bridge_diffs_max"] = [round(x, 6)
                               for x in c["bridge_diffs_max"]]
    out["bridge_diffs_min"] = [round(x, 6)
                               for x in c["bridge_diffs_min"]]
    return out


def measure(name, spec, workers, robust):
    cache = "/tmp/v160_%s_%s_cells.json" % (
        "robust" if robust else "scored", name)
    if os.path.exists(cache):
        with open(cache) as f:
            cells = json.load(f)
        if len(cells) == len(spec["seeds"]):
            print("arm", name, "cache hit", len(cells), flush=True)
            return cells
    cells = []
    seeds = spec["seeds"]
    for i in range(0, len(seeds), 256):
        chunk = tail.cells_batch(seeds[i:i + 256],
                                 detuning=spec["detuning"])
        for c in chunk:
            if not c["yield"]:
                cells.append({"seed": c["seed"], "yield": False,
                              "failure": "non_yield",
                              "error": c.get("error", "no extrema")})
                continue
            out = {"seed": c["seed"], "yield": True,
                   "failure": c["failure"]}
            for k in CELL_KEYS:
                out[k] = round(c[k], 6)
            out["bridge_diffs_max"] = [round(x, 6) for x in
                                       c["bridge_diffs_max"]]
            out["bridge_diffs_min"] = [round(x, 6) for x in
                                       c["bridge_diffs_min"]]
            cells.append(out)
        print("arm", name, "chunk", i // 256, "done",
              len(cells), flush=True)
    with open(cache, "w") as f:
        json.dump(cells, f)
    print("arm", name, "measured", len(cells), flush=True)
    return cells


def r6(x):
    return round(x, 6) if isinstance(x, float) else x


def feature_stats(cells, extractors):
    labels = tail.detonation_labels(cells)
    out = {}
    for name, fn in extractors.items():
        scores = [fn(c) for c in cells]
        entry = {"auc": fp.auc(scores, labels),
                 "auprc": ts.auprc(scores, labels)}
        entry.update(ts.shuffled_null(scores, labels,
                                      seed=tail.NULL_SEED))
        out[name] = {k: r6(v) for k, v in entry.items()}
    return out


def calibration(win):
    labels = tail.detonation_labels(win)
    scores = [tail.composite(c) for c in win]
    prev = sum(labels) / len(labels) if labels else 0.0
    fit = ss.fit_logistic(scores, [1.0 if y else 0.0
                                   for y in labels], centre=0.0)
    a, b = fit["intercept"], fit["slope"]
    brier = brier_prev = None
    if labels:
        ps = []
        for s in scores:
            z = a + b * s
            ps.append(1.0 / (1.0 + math.exp(-z)) if z >= 0
                      else math.exp(z) / (1.0 + math.exp(z)))
        brier = sum((p - y) ** 2
                    for p, y in zip(ps, labels)) / len(labels)
        brier_prev = sum((prev - y) ** 2
                         for y in labels) / len(labels)
    k = max(1, len(win) // 10)
    top = sorted(range(len(win)), key=lambda i: -scores[i])[:k]
    top_rate = (sum(labels[i] for i in top) / k) if win else None
    return {
        "prevalence": r6(prev),
        "logistic_slope": r6(b), "logistic_intercept": r6(a),
        "brier": r6(brier), "brier_prevalence": r6(brier_prev),
        "top_decile_n": k, "top_decile_rate": r6(top_rate),
        "top_decile_enrichment": r6(top_rate / prev)
        if (top_rate is not None and prev > 0) else None,
    }


def arm_summary(cells):
    sel = [c for c in cells if c["yield"]]
    gaps = sorted(c["gap"] for c in sel)
    above = [c for c in sel if c["gap"] >= ss.DOMINANCE_GAP]
    scales = tail.gap_scales(cells)
    for key in ("m_amp", "m_det"):
        for k, v in list(scales[key].items()):
            if isinstance(v, float):
                scales[key][k] = round(v, 6)
            elif isinstance(v, list):
                scales[key][k] = [r6(x) for x in v]
    scales["separation"] = r6(scales["separation"])
    return {
        "n": len(cells), "yield": len(sel),
        "failures": sum(1 for c in cells if c["failure"]),
        "failure_rate": r6(
            sum(1 for c in cells if c["failure"]) / len(cells)),
        "sublabels": {
            "negative": sum(1 for c in sel
                            if c["failure"] == "negative"),
            "amplified": sum(1 for c in sel
                             if c["failure"] == "amplified"),
            "non_yield": len(cells) - len(sel)},
        "gap_quantiles": {
            q: r6(gaps[min(len(gaps) - 1,
                           int(float(q) * len(gaps)))])
            for q in ("0.1", "0.5", "0.9", "0.99")} if gaps else {},
        "dominance": {
            "gap_at_least": ss.DOMINANCE_GAP, "n": len(above),
            "detonation_rate": r6(
                sum(1 for c in above
                    if c["failure"] == "negative") / len(above))
            if above else None},
        "scales": scales,
    }


def analyse(arms_cells):
    a_cells = arms_cells["A"]
    sel_a = [c for c in a_cells if c["yield"]]
    sub_floor = [c for c in sel_a
                 if c["failure"] == "negative"
                 and c["gap"] < ss.DETONATION_FLOOR]
    win = tail.window_cells(a_cells)
    win_det = [c for c in win if c["failure"] == "negative"]
    feats = feature_stats(win, tail.FEATURES)
    feats["composite"] = feature_stats(
        win, {"composite": tail.composite})["composite"]
    summaries = {name: arm_summary(cells)
                 for name, cells in arms_cells.items()}
    return {
        "tail": {
            "window": list(tail.WINDOW),
            "window_n": len(win),
            "window_detonators": len(win_det),
            "window_rate": r6(len(win_det) / len(win))
            if win else None,
            "window_rate_wilson95": [
                r6(x) for x in ts.wilson(len(win_det), len(win))],
            "sub_floor_detonators": len(sub_floor),
            "cells_below_floor": sum(
                1 for c in sel_a if c["gap"] < ss.DETONATION_FLOOR),
            "sub_floor_rate_below_bound": r6(
                len(sub_floor) / sum(
                    1 for c in sel_a
                    if c["gap"] < ss.DETONATION_FLOOR)),
            "detonator_table": [
                {"seed": c["seed"], "gap": c["gap"],
                 "peak_diff": c["peak_diff"],
                 "swing": c["swing"], "coh_max": c["coh_max"],
                 "composite": r6(tail.composite(c))}
                for c in sub_floor],
            "features": feats,
            "exploratory_features": feature_stats(
                win, tail.EXPLORATORY_FEATURES),
            "calibration": calibration(win),
        },
        "arms": summaries,
        "cells": arms_cells,
    }


def claims(a):
    t = a["tail"]
    f = t["features"]
    sc = {name: a["arms"][name]["scales"] for name in "ABC"}
    prev = t["calibration"]["prevalence"] or 0.0

    def shift(key, arm):
        x, y = sc[arm][key]["midpoint"], sc["A"][key]["midpoint"]
        return abs(x - y) if (x is not None and y is not None) \
            else None

    def sep_shift(arm):
        x, y = sc[arm]["separation"], sc["A"]["separation"]
        return abs(x - y) if (x is not None and y is not None) \
            else None

    return {
        "U1": bool(t["sub_floor_detonators"] >= 3
                   and t["window_rate"] is not None
                   and t["window_rate"] >= 0.008),
        "U2": bool(f["neg_swing"]["auc"] is not None
                   and f["neg_swing"]["auc"] >= 0.75
                   and f["neg_swing"]["auc"]
                   - f["neg_swing"]["null_auc_mean"] >= 0.20),
        "U3": bool(f["neg_coh_max"]["auc"] is not None
                   and f["neg_coh_max"]["auc"] >= 0.65),
        "U4": bool(f["composite"]["auc"] is not None
                   and f["composite"]["auc"] >= 0.80
                   and f["composite"]["auprc"] is not None
                   and f["composite"]["auprc"] >= 5.0 * prev),
        "U5": bool(f["gap"]["auc"] is not None
                   and 0.20 <= f["gap"]["auc"] <= 0.75),
        "U6": bool(shift("m_amp", "B") is not None
                   and shift("m_amp", "B") <= 0.03
                   and shift("m_amp", "C") is not None
                   and shift("m_amp", "C") <= 0.03),
        "U7": bool(shift("m_det", "B") is not None
                   and shift("m_det", "B") <= 0.03
                   and shift("m_det", "C") is not None
                   and shift("m_det", "C") <= 0.03),
        "U8": bool(sep_shift("B") is not None
                   and sep_shift("B") <= 0.035
                   and sep_shift("C") is not None
                   and sep_shift("C") <= 0.035),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--robust", action="store_true")
    ap.add_argument("--out", default="results_v0.16.0.json")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    arms = ROBUST_ARMS if args.robust else ARMS
    arms_cells = {name: measure(name, spec, args.workers,
                                args.robust)
                  for name, spec in arms.items()}
    a = analyse(arms_cells)
    cl = claims(a)
    out = {
        "version": "0.16.0",
        "claims": cl,
        "score": "%d/%d" % (sum(cl.values()), len(cl)),
        "system": {"n": 48, "width": 2, "t_end": 700.0,
                   "gap_threshold_frozen": ss.GAP_THRESHOLD,
                   "detonation_floor_frozen": ss.DETONATION_FLOOR,
                   "window": list(tail.WINDOW)},
        "seeds": {name: {"detuning": spec["detuning"],
                         "range": [spec["seeds"][0],
                                   spec["seeds"][-1]]}
                  for name, spec in arms.items()},
        "robust": args.robust,
        "arm": a,
    }
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(out["score"], cl, flush=True)
    t = a["tail"]
    print("tail: sub-floor", t["sub_floor_detonators"],
          "window", t["window_detonators"], "/", t["window_n"],
          "rate", t["window_rate"], flush=True)
    print("feature AUCs", {k: v["auc"]
                           for k, v in t["features"].items()},
          flush=True)
    for name in "ABC":
        sc = a["arms"][name]["scales"]
        print(name, "M_amp", sc["m_amp"]["midpoint"],
              "M_det", sc["m_det"]["midpoint"],
              "sep", sc["separation"], flush=True)


if __name__ == "__main__":
    main()
