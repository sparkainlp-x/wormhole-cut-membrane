# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.15.0 measurements
(prereg_v0.15.0.md frozen bars). Detonation floor +
second-stage classification: w2, detuning 0.10, scored
seeds 5001-7000 (fit half 5001-6000, test half 6001-7000
for the second stage). Robustness re-run:
python3 run_v150.py --robust --out /tmp/results_v0.15.0_robust.json
(seeds 7001-7800, kept out of the package). Writes
results_v0.15.0.json by default; the JSON carries no
runtime field, so a deterministic re-run reproduces it
byte-for-byte. Cells are measured in parallel (pool map,
order preserved); each cell is independent and
deterministic, so worker count does not change results.
Stdlib only. Local only — NOT pushed to GitHub.
"""
import argparse
import json
from multiprocessing import Pool

import failure_predict as fp
import threshold_screen as ts
import second_stage as ss

FIT_SEEDS = list(range(5001, 6001))
TEST_SEEDS = list(range(6001, 7001))
ROBUST_SEEDS = list(range(7001, 7801))
CELL_KEYS = ("peak_dmax", "peak_dmin", "peak_diff", "gap",
             "gap_dmin", "swing", "beat", "realized_detuning",
             "early_gap_max", "coh_max", "t_max", "t_min")


def run_cell(seed):
    try:
        c = fp.cell(seed, detuning=0.10, t_end=700.0, width=2)
    except ValueError as e:
        return {"seed": seed, "yield": False,
                "failure": "non_yield", "error": str(e)}
    out = {"seed": seed, "yield": True, "failure": c["failure"]}
    for k in CELL_KEYS:
        out[k] = round(c[k], 6)
    return out


def measure(seeds, workers):
    if workers > 1:
        with Pool(workers) as pool:
            return pool.map(run_cell, seeds)
    return [run_cell(s) for s in seeds]


def yielding(cells):
    return [c for c in cells if c["yield"]]


def predictor_stats(cells, extractors):
    """AUC / AUPRC / shuffled null per predictor against the
    second-stage label (negative = 1), failure-class cells."""
    labels = ss.second_stage_labels(cells)
    out = {}
    for name, fn in extractors.items():
        scores = [fn(c) for c in cells]
        entry = {"auc": fp.auc(scores, labels),
                 "auprc": ts.auprc(scores, labels)}
        entry.update(ts.shuffled_null(
            scores, labels, seed=ss.NULL_SEED))
        out[name] = {k: (round(v, 6) if isinstance(v, float)
                         else v)
                     for k, v in entry.items()}
    return out


def round_bins(bins):
    for b in bins:
        for k in ("failure_rate", "amplified_rate",
                  "detonation_rate"):
            if b[k] is not None:
                b[k] = round(b[k], 6)
        if b["wilson95"]:
            b["wilson95"] = [round(x, 6) for x in b["wilson95"]]
    return bins


def analyse(cells, fit_seeds, test_seeds):
    sel = yielding(cells)
    detonations = [c for c in sel if c["failure"] == "negative"]
    below_floor = [c for c in detonations
                   if c["gap"] < ss.DETONATION_FLOOR]
    above_dom = [c for c in sel if c["gap"] >= ss.DOMINANCE_GAP]
    fc = ss.failure_class(cells)
    fit_fc = [c for c in fc if c["seed"] in fit_seeds]
    test_fc = [c for c in fc if c["seed"] in test_seeds]
    # Amplified boundary logistic on the frozen window.
    lo, hi = ss.LOGISTIC_WINDOW
    window = [c for c in sel if lo <= c["gap"] < hi]
    xs = [c["gap"] for c in window]
    ys = [1.0 if c["failure"] else 0.0 for c in window]
    fit = ss.fit_logistic(xs, ys)
    ci = ss.logistic_bootstrap_ci(xs, ys)
    # Exploratory detonation logistic on [1.04, 1.20).
    det_window = [c for c in sel if 1.04 <= c["gap"] < 1.20]
    det_fit = ss.fit_logistic(
        [c["gap"] for c in det_window],
        [1.0 if c["failure"] == "negative" else 0.0
         for c in det_window], centre=1.11)
    # Exploratory fit-half Youden threshold for gap.
    fit_gap_cells = [{**c, "atypical": c["failure"] == "negative"}
                     for c in fit_fc]
    youden = ts.estimate_threshold(fit_gap_cells)
    youden_test = None
    if youden is not None:
        youden_test = ts.threshold_metrics_generic(
            [{**c, "neg": c["failure"] == "negative"}
             for c in test_fc], youden, "neg")
    screened = [c for c in sel if c["gap"] <= ss.GAP_THRESHOLD]
    return {
        "n": len(cells), "yield": len(sel),
        "failures": sum(1 for c in cells if c["failure"]),
        "failure_rate": round(
            sum(1 for c in cells if c["failure"]) / len(cells), 6),
        "sublabels": {
            "negative": len(detonations),
            "amplified": sum(1 for c in sel
                             if c["failure"] == "amplified"),
            "non_yield": len(cells) - len(sel)},
        "floor": {
            "bound": ss.DETONATION_FLOOR,
            "cells_below_bound": sum(
                1 for c in sel if c["gap"] < ss.DETONATION_FLOOR),
            "detonations_below_bound": len(below_floor),
            "below_bound_seeds": [
                {"seed": c["seed"], "gap": c["gap"],
                 "peak_diff": c["peak_diff"]}
                for c in below_floor],
            "min_negative_gap": (min(c["gap"] for c in detonations)
                                 if detonations else None),
            "max_amplified_gap": (
                max(c["gap"] for c in sel
                    if c["failure"] == "amplified")
                if any(c["failure"] == "amplified" for c in sel)
                else None),
        },
        "dominance": {
            "gap_at_least": ss.DOMINANCE_GAP,
            "n": len(above_dom),
            "detonations": sum(
                1 for c in above_dom
                if c["failure"] == "negative"),
            "detonation_rate": round(
                sum(1 for c in above_dom
                    if c["failure"] == "negative") / len(above_dom), 6)
            if above_dom else None,
        },
        "second_stage": {
            "failure_class_n": len(fc),
            "fit_n": len(fit_fc), "test_n": len(test_fc),
            "fit_negatives": sum(ss.second_stage_labels(fit_fc)),
            "test_negatives": sum(ss.second_stage_labels(test_fc)),
            "test_prevalence": round(
                sum(ss.second_stage_labels(test_fc)) / len(test_fc), 6)
            if test_fc else None,
            "fit": predictor_stats(fit_fc, ss.PREDICTORS),
            "test": predictor_stats(test_fc, ss.PREDICTORS),
            "test_exploratory": predictor_stats(
                test_fc, ss.EXPLORATORY_PREDICTORS),
            "youden_threshold_fit": (round(youden, 6)
                                     if youden is not None
                                     else None),
            "youden_test_metrics": youden_test,
        },
        "amplified_boundary": {
            "window": [lo, hi], "n": len(window),
            "failures": int(sum(ys)),
            "slope": round(fit["slope"], 6),
            "midpoint": (round(fit["midpoint"], 6)
                         if fit["midpoint"] is not None else None),
            "width10_90": (round(fit["width10_90"], 6)
                           if fit["width10_90"] is not None
                           else None),
            "bootstrap": {
                "n_boot": ci["n_boot"], "skipped": ci["skipped"],
                "midpoint_ci95": [
                    round(x, 6) if x is not None else None
                    for x in ci["midpoint_ci95"]],
                "width_ci95": [
                    round(x, 6) if x is not None else None
                    for x in ci["width_ci95"]],
            },
            "fine_bins": round_bins(
                ss.rate_bins(cells, 1.00, 1.06, 0.01)),
        },
        "detonation_bins": round_bins(
            ss.rate_bins(cells, 1.04, 1.32, 0.02)),
        "detonation_logistic_exploratory": {
            "window": [1.04, 1.20], "n": len(det_window),
            "slope": round(det_fit["slope"], 6),
            "midpoint": (round(det_fit["midpoint"], 6)
                         if det_fit["midpoint"] is not None
                         else None),
            "width10_90": (round(det_fit["width10_90"], 6)
                           if det_fit["width10_90"] is not None
                           else None),
        },
        "screened_law_rho": round(ts.spearman(
            [c["gap"] for c in screened],
            [c["peak_diff"] for c in screened]), 6)
        if len(screened) > 2 else None,
        "screened_n": len(screened),
        "cells": cells,
    }


def claims(a):
    test = a["second_stage"]["test"]
    gap = test["gap"]
    coh_auc = test["neg_coh_max"]["auc"]
    mid = a["amplified_boundary"]["midpoint"]
    width = a["amplified_boundary"]["width10_90"]
    dom = a["dominance"]
    return {
        "S1": bool(a["floor"]["detonations_below_bound"] == 0),
        "S2": bool(dom["n"] >= 30
                   and dom["detonation_rate"] is not None
                   and dom["detonation_rate"] >= 0.90),
        "S3": bool(gap["auc"] is not None and gap["auc"] >= 0.95
                   and gap["auprc"] is not None
                   and gap["auprc"] >= 0.85
                   and gap["auc"] - gap["null_auc_mean"] >= 0.40),
        "S4": bool(test["swing"]["auc"] is not None
                   and test["swing"]["auc"] >= 0.80),
        "S5": bool(test["realized_detuning"]["auc"] is not None
                   and test["realized_detuning"]["auc"] >= 0.65),
        "S6": bool(coh_auc is not None
                   and 0.35 <= coh_auc <= 0.65),
        "S7": bool(mid is not None and 1.015 <= mid <= 1.045),
        "S8": bool(width is not None and width <= 0.045),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--robust", action="store_true")
    ap.add_argument("--out", default="results_v0.15.0.json")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    if args.robust:
        seeds = ROBUST_SEEDS
        fit_seeds = set(seeds[:len(seeds) // 2])
        test_seeds = set(seeds[len(seeds) // 2:])
        seed_info = {"scored": [seeds[0], seeds[-1]],
                     "robust": True}
    else:
        seeds = FIT_SEEDS + TEST_SEEDS
        fit_seeds = set(FIT_SEEDS)
        test_seeds = set(TEST_SEEDS)
        seed_info = {"fit": [FIT_SEEDS[0], FIT_SEEDS[-1]],
                     "test": [TEST_SEEDS[0], TEST_SEEDS[-1]],
                     "robust": False}
    cells = measure(seeds, args.workers)
    a = analyse(cells, fit_seeds, test_seeds)
    cl = claims(a)
    out = {
        "version": "0.15.0",
        "claims": cl,
        "score": "%d/%d" % (sum(cl.values()), len(cl)),
        "system": {"n": 48, "width": 2, "detuning": 0.10,
                   "t_end": 700.0,
                   "gap_threshold_frozen": ss.GAP_THRESHOLD,
                   "detonation_floor_frozen": ss.DETONATION_FLOOR},
        "seeds": seed_info,
        "arm": a,
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print(out["score"], cl)
    print("failures", a["failures"], "/", a["n"],
          "det below floor", a["floor"]["detonations_below_bound"],
          "min neg gap", a["floor"]["min_negative_gap"])
    print("second-stage test AUCs",
          {k: v["auc"] for k, v in
           a["second_stage"]["test"].items()})
    print("amplified midpoint", a["amplified_boundary"]["midpoint"],
          "width", a["amplified_boundary"]["width10_90"])


if __name__ == "__main__":
    main()
