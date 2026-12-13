# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.13.0 measurements
(prereg_v0.13.0.md frozen bars). Predicting the failure-mode
seeds: Arm A w2 detuning 0.10, scored seeds 60-155 (fit
60-107, test 108-155); Arm B paired detuning boundary on seeds
60-107 (0.050/0.075 t_end=1400, 0.125 t_end=700). Robustness
re-run: python3 run_v130.py --robust --out /tmp/results_v0.13.0_robust.json
(seeds 200-247, detuning 0.10 only, kept out of the package).
Writes results_v0.13.0.json by default; the JSON carries no
runtime field, so a deterministic re-run reproduces it
byte-for-byte. Stdlib only. Public on GitHub.
"""
import argparse
import json
import time

import failure_predict as fp

FIT_SEEDS = list(range(60, 108))
TEST_SEEDS = list(range(108, 156))
ROBUST_SEEDS = list(range(200, 248))
ARM_B = ((0.050, 1400.0), (0.075, 1400.0), (0.125, 700.0))
CELL_KEYS = ("peak_dmax", "peak_dmin", "peak_diff", "gap",
             "gap_dmin", "swing", "beat", "realized_detuning",
             "early_gap_max", "neg_d_amp", "neg_r_min", "t_max",
             "t_min", "neg_sharp_max", "coh_max")


def run_cell(seed, detuning, t_end):
    try:
        c = fp.cell(seed, detuning=detuning, t_end=t_end)
    except ValueError as e:
        return {"seed": seed, "detuning": detuning,
                "yield": False, "failure": "non_yield",
                "error": str(e)}
    out = {"seed": seed, "detuning": detuning, "yield": True,
           "failure": c["failure"]}
    for k in CELL_KEYS:
        out[k] = round(c[k], 6)
    return out


def rate(cells):
    """Failure rate counting non-yield as failure."""
    return sum(1 for c in cells if c["failure"]) / len(cells)


def yielding(cells):
    return [c for c in cells if c["yield"]]


def labels(cells):
    return [bool(c["failure"]) for c in cells]


def predictor_aucs(fit, test):
    """AUC fit/test for every frozen predictor (swing scored as
    atypicality vs fit median), plus the composite."""
    out = {}
    for k in fp.PREDICTORS:
        if k == "swing":
            sf = fp.swing_atypicality(fit, fit)
            st = fp.swing_atypicality(test, fit)
        else:
            sf = [c[k] for c in fit]
            st = [c[k] for c in test]
        out[k] = {"auc_fit": fp.auc(sf, labels(fit)),
                  "auc_test": fp.auc(st, labels(test))}
    stats = fp.composite_fit(fit)
    out["composite"] = {
        "auc_fit": fp.auc(fp.composite_scores(fit, stats),
                          labels(fit)),
        "auc_test": fp.auc(fp.composite_scores(test, stats),
                           labels(test)),
    }
    for v in out.values():
        for kk in v:
            if v[kk] is not None:
                v[kk] = round(v[kk], 6)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--robust", action="store_true",
                    help="robustness block seeds 200-247, det 0.10")
    ap.add_argument("--out", default="results_v0.13.0.json")
    args = ap.parse_args()
    t0 = time.time()

    if args.robust:
        cells = [run_cell(s, 0.10, 700.0) for s in ROBUST_SEEDS]
        ys = yielding(cells)
        aucs = {k: fp.auc([c[k] for c in ys], labels(ys))
                for k in fp.PREDICTORS if k != "swing"}
        aucs["swing_atypicality"] = fp.auc(
            fp.swing_atypicality(ys, ys), labels(ys))
        out = {
            "version": "0.13.0-robustness",
            "seeds": [ROBUST_SEEDS[0], ROBUST_SEEDS[-1]],
            "failure_rate": round(rate(cells), 6),
            "n_failure": sum(1 for c in cells if c["failure"]),
            "n_yield": len(ys), "n_total": len(cells),
            "aucs": {k: (round(v, 6) if v is not None else None)
                     for k, v in aucs.items()},
            "threshold_metrics": fp.threshold_metrics(ys),
            "cells": cells,
        }
        print("robust rate %.4f (%d/%d) gap AUC %s thr %s"
              % (out["failure_rate"], out["n_failure"],
                 out["n_total"], out["aucs"]["gap"],
                 out["threshold_metrics"]))
        with open(args.out, "w") as f:
            json.dump(out, f, indent=1, sort_keys=True)
            f.write("\n")
        print("runtime %.1f s" % (time.time() - t0))
        return

    arm_a = [run_cell(s, 0.10, 700.0)
             for s in FIT_SEEDS + TEST_SEEDS]
    for c in arm_a:
        print("A seed=%d %s" % (c["seed"],
              ("diff=%+.6f gap=%.3f %s" % (c["peak_diff"],
               c["gap"], c["failure"] or "typical"))
              if c["yield"] else "NON-YIELD"), flush=True)
    arm_b = {}
    for det, t_end in ARM_B:
        arm_b[det] = [run_cell(s, det, t_end) for s in FIT_SEEDS]
        print("B det=%.3f rate=%.4f yield=%d/%d"
              % (det, rate(arm_b[det]),
                 len(yielding(arm_b[det])), len(arm_b[det])),
              flush=True)

    fit = yielding(arm_a[:len(FIT_SEEDS)])
    test = yielding(arm_a[len(FIT_SEEDS):])
    aucs = predictor_aucs(fit, test)
    thr = fp.threshold_metrics(test)
    rate_a = rate(arm_a)
    rate_fit_det10 = rate(arm_a[:len(FIT_SEEDS)])
    rate_low = rate(arm_b[0.050] + arm_b[0.075])
    rate_125 = rate(arm_b[0.125])

    def auc_test(k):
        v = aucs[k]["auc_test"]
        return v if v is not None else -1.0

    claims = {
        "F1": 0.04 <= rate_a <= 0.30,
        "F2": auc_test("gap") >= 0.85,
        "F3": (thr["recall"] is not None and thr["recall"] >= 0.50
               and thr["precision"] is not None
               and thr["precision"] >= 0.50),
        "F4": auc_test("realized_detuning") >= 0.75,
        "F5": auc_test("beat") >= 0.75,
        "F6": auc_test("composite") >= 0.85,
        "F7": auc_test("swing") >= 0.80,
        "F8": rate_low < rate_fit_det10 and rate_125 > rate_fit_det10,
    }
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.13.0 score: %d/%d claims PASS =="
          % (n_pass, len(claims)))
    for kk in sorted(claims):
        print("  %s: %s" % (kk, "PASS" if claims[kk] else "FAIL"))
    print("rate det0.10 %.4f  fit failures %d/%d test %d/%d"
          % (rate_a, sum(labels(fit)), len(fit),
             sum(labels(test)), len(test)))
    for k in sorted(aucs):
        print("  AUC %-18s fit=%s test=%s"
              % (k, aucs[k]["auc_fit"], aucs[k]["auc_test"]))
    print("threshold gap>1.04 test:", thr)
    print("rates paired: low(0.05+0.075)=%.4f det0.10=%.4f "
          "det0.125=%.4f" % (rate_low, rate_fit_det10, rate_125))
    print("runtime %.1f s" % (time.time() - t0))

    out = {
        "version": "0.13.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "system": {"n": 48, "width": 2, "kappa": 1.0,
                   "mean_tone": 0.5, "fail_high": fp.FAIL_HIGH,
                   "gap_threshold": fp.GAP_THRESHOLD},
        "seeds": {"fit": [FIT_SEEDS[0], FIT_SEEDS[-1]],
                  "test": [TEST_SEEDS[0], TEST_SEEDS[-1]]},
        "arm_a": {
            "failure_rate": round(rate_a, 6),
            "n_failure": sum(1 for c in arm_a if c["failure"]),
            "n_yield": len(yielding(arm_a)),
            "n_total": len(arm_a),
            "fit_failures": sum(labels(fit)),
            "test_failures": sum(labels(test)),
            "aucs": aucs,
            "threshold_metrics_test": thr,
            "cells": arm_a,
        },
        "arm_b": {
            "rate_low_pooled": round(rate_low, 6),
            "rate_det010_paired": round(rate_fit_det10, 6),
            "rate_det0125": round(rate_125, 6),
            "per_detuning": {
                ("%.3f" % det): {
                    "failure_rate": round(rate(arm_b[det]), 6),
                    "n_failure": sum(1 for c in arm_b[det]
                                     if c["failure"]),
                    "n_yield": len(yielding(arm_b[det])),
                    "n_total": len(arm_b[det]),
                    "cells": arm_b[det],
                } for det, _t in ARM_B},
        },
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
