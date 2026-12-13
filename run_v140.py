# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.14.0 measurements
(prereg_v0.14.0.md frozen bars). Near-threshold resolution +
width-4 screen: Arm A w2 detuning 0.10, seeds 301-1500
(seed 300 excluded, timing probe disclosed in prereg);
Arm B w4 detuning 0.10, seeds 2001-2192 (fit 2001-2096,
test 2097-2192). Robustness re-run:
python3 run_v140.py --robust --out /tmp/results_v0.14.0_robust.json
(w2 seeds 3001-3400, w4 seeds 4001-4096, kept out of the
package). Writes results_v0.14.0.json by default; the JSON
carries no runtime field, so a deterministic re-run
reproduces it byte-for-byte. Cells are measured in parallel
(pool map, order preserved); each cell is independent and
deterministic, so worker count does not change results.
Stdlib only. Public on GitHub.
"""
import argparse
import json
from multiprocessing import Pool

import failure_predict as fp
import threshold_screen as ts

ARM_A_SEEDS = list(range(301, 1501))
ARM_B_FIT = list(range(2001, 2097))
ARM_B_TEST = list(range(2097, 2193))
ROBUST_A_SEEDS = list(range(3001, 3401))
ROBUST_B_SEEDS = list(range(4001, 4097))
CELL_KEYS = ("peak_dmax", "peak_dmin", "peak_diff", "gap",
             "gap_dmin", "swing", "beat", "realized_detuning",
             "t_max", "t_min")


def run_cell(args):
    seed, width = args
    try:
        c = fp.cell(seed, detuning=0.10, t_end=700.0, width=width)
    except ValueError as e:
        return {"seed": seed, "width": width, "yield": False,
                "failure": "non_yield", "error": str(e)}
    out = {"seed": seed, "width": width, "yield": True,
           "failure": c["failure"]}
    for k in CELL_KEYS:
        out[k] = round(c[k], 6)
    if width == 4:
        out["failure_analog"] = ts.w4_failure_analog(c["peak_diff"])
        out["atypical"] = ts.w4_atypical(c["peak_diff"])
    return out


def measure(seeds, width, workers):
    args = [(s, width) for s in seeds]
    if workers > 1:
        with Pool(workers) as pool:
            return pool.map(run_cell, args)
    return [run_cell(a) for a in args]


def yielding(cells):
    return [c for c in cells if c["yield"]]


def screen_stats(cells, label_key):
    """AUC / AUPRC / shuffled null for gap -> boolean label,
    yielding cells only."""
    sel = yielding(cells)
    scores = [c["gap"] for c in sel]
    labels = [bool(c[label_key]) for c in sel]
    out = {"n": len(sel), "positives": sum(labels),
           "prevalence": (sum(labels) / len(sel)) if sel else None,
           "auc": fp.auc(scores, labels),
           "auprc": ts.auprc(scores, labels)}
    out.update(ts.shuffled_null(scores, labels))
    for k, v in list(out.items()):
        if isinstance(v, float):
            out[k] = round(v, 6)
    return out


def arm_a(cells):
    sel = yielding(cells)
    bins = ts.gap_bins(cells)
    for b in bins:
        if b["rate"] is not None:
            b["rate"] = round(b["rate"], 6)
        if b["wilson95"]:
            b["wilson95"] = [round(x, 6) for x in b["wilson95"]]
    rule = ts.threshold_metrics_generic(
        cells, ts.GAP_THRESHOLD, "failure")
    misclassified = [
        {"seed": c["seed"], "gap": c["gap"],
         "peak_diff": c["peak_diff"], "failure": c["failure"]}
        for c in sel
        if (c["gap"] > ts.GAP_THRESHOLD) != bool(c["failure"])]
    stats = screen_stats(
        [{**c, "failure_bool": bool(c["failure"])} for c in cells],
        "failure_bool")
    screened = [c for c in sel if c["gap"] <= ts.GAP_THRESHOLD]
    return {
        "n": len(cells), "yield": len(sel),
        "failures": sum(1 for c in cells if c["failure"]),
        "failure_rate": round(
            sum(1 for c in cells if c["failure"]) / len(cells), 6),
        "sublabels": {
            "negative": sum(1 for c in sel
                            if c["failure"] == "negative"),
            "amplified": sum(1 for c in sel
                             if c["failure"] == "amplified"),
            "non_yield": len(cells) - len(sel)},
        "rule_1p04": rule,
        "misclassified": misclassified,
        "bins": bins,
        "band_n": sum(b["n"] for b in bins),
        "transition_width": ts.transition_width(bins),
        "screen": stats,
        "screened_law_rho": round(ts.spearman(
            [c["gap"] for c in screened],
            [c["peak_diff"] for c in screened]), 6)
        if len(screened) > 2 else None,
        "screened_n": len(screened),
        "gap_range_typical": [
            min(c["gap"] for c in sel if not c["failure"]),
            max(c["gap"] for c in sel if not c["failure"])],
        "gap_range_failure": [
            min(c["gap"] for c in sel if c["failure"]),
            max(c["gap"] for c in sel if c["failure"])]
        if any(c["failure"] for c in sel) else None,
        "cells": cells,
    }


def arm_b(fit, test):
    all_cells = fit + test
    threshold = ts.estimate_threshold(yielding(fit))
    test_metrics = (ts.threshold_metrics_generic(
        test, threshold, "atypical")
        if threshold is not None else None)
    sel = yielding(all_cells)
    return {
        "n": len(all_cells), "yield": len(sel),
        "failure_analog_count": sum(
            1 for c in all_cells
            if not c["yield"] or c.get("failure_analog")),
        "failure_analog_rate": round(sum(
            1 for c in all_cells
            if not c["yield"] or c.get("failure_analog"))
            / len(all_cells), 6),
        "atypical_fit": sum(1 for c in yielding(fit)
                            if c["atypical"]),
        "atypical_test": sum(1 for c in yielding(test)
                             if c["atypical"]),
        "fit_threshold": round(threshold, 6)
        if threshold is not None else None,
        "test_threshold_metrics": test_metrics,
        "test_screen": screen_stats(test, "atypical"),
        "fit_screen": screen_stats(fit, "atypical"),
        "law_rho": round(ts.spearman(
            [c["gap"] for c in sel],
            [c["peak_diff"] for c in sel]), 6),
        "gap_range": [min(c["gap"] for c in sel),
                      max(c["gap"] for c in sel)],
        "diff_range": [min(c["peak_diff"] for c in sel),
                       max(c["peak_diff"] for c in sel)],
        "fit_cells": fit, "test_cells": test,
    }


def claims(a, b):
    bins = {(x["lo"], x["hi"]): x for x in a["bins"]}
    below = bins[(1.02, 1.04)]
    above = bins[(1.04, 1.06)]
    graded = [x for x in a["bins"] if x["n"] >= 5
              and x["rate"] is not None
              and 0.10 < x["rate"] < 0.90]
    rule = a["rule_1p04"]
    scr = a["screen"]
    tscr = b["test_screen"]
    tm = b["test_threshold_metrics"]
    return {
        "T1": bool(rule["recall"] is not None
                   and rule["precision"] is not None
                   and rule["recall"] >= 0.90
                   and rule["precision"] >= 0.90),
        "T2": bool(below["n"] >= 5 and above["n"] >= 5
                   and below["rate"] <= 0.10
                   and above["rate"] >= 0.90),
        "T3": bool(not graded),
        "T4": bool(scr["auc"] is not None and scr["auc"] >= 0.95
                   and scr["auprc"] is not None
                   and scr["auprc"] >= 0.80
                   and scr["auc"] - scr["null_auc_mean"] >= 0.40),
        "T5": bool(b["failure_analog_rate"] <= 0.05),
        "T6": bool(tscr["auc"] is not None and tscr["auc"] >= 0.85),
        "T7": bool(tm is not None and tm["recall"] is not None
                   and tm["precision"] is not None
                   and tm["recall"] >= 0.50
                   and tm["precision"] >= 0.50),
        "T8": bool(tscr["auprc"] is not None
                   and tscr["prevalence"]
                   and tscr["auprc"] >= 2.0 * tscr["prevalence"]
                   and tscr["auc"] is not None
                   and tscr["auc"] - tscr["null_auc_mean"] >= 0.25),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--robust", action="store_true")
    ap.add_argument("--out", default="results_v0.14.0.json")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    if args.robust:
        a_cells = measure(ROBUST_A_SEEDS, 2, args.workers)
        b_cells = measure(ROBUST_B_SEEDS, 4, args.workers)
        a = arm_a(a_cells)
        b = arm_b(b_cells[:48], b_cells[48:])
        seeds = {"arm_a": [ROBUST_A_SEEDS[0], ROBUST_A_SEEDS[-1]],
                 "arm_b": [ROBUST_B_SEEDS[0], ROBUST_B_SEEDS[-1]],
                 "robust": True}
    else:
        a_cells = measure(ARM_A_SEEDS, 2, args.workers)
        fit = measure(ARM_B_FIT, 4, args.workers)
        test = measure(ARM_B_TEST, 4, args.workers)
        a = arm_a(a_cells)
        b = arm_b(fit, test)
        seeds = {"arm_a": [ARM_A_SEEDS[0], ARM_A_SEEDS[-1]],
                 "arm_b_fit": [ARM_B_FIT[0], ARM_B_FIT[-1]],
                 "arm_b_test": [ARM_B_TEST[0], ARM_B_TEST[-1]],
                 "robust": False}
    cl = claims(a, b)
    out = {
        "version": "0.14.0",
        "claims": cl,
        "score": "%d/%d" % (sum(cl.values()), len(cl)),
        "system": {"n": 48, "detuning": 0.10, "t_end": 700.0,
                   "gap_threshold_frozen": ts.GAP_THRESHOLD},
        "seeds": seeds,
        "arm_a": a,
        "arm_b": b,
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print(out["score"], cl)
    print("arm_a failures", a["failures"], "/", a["n"],
          "misclassified", len(a["misclassified"]),
          "transition_width", a["transition_width"])
    print("arm_b failure_analog_rate", b["failure_analog_rate"],
          "fit_threshold", b["fit_threshold"],
          "test_auc", b["test_screen"]["auc"])


if __name__ == "__main__":
    main()
