# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane v0.15.0: detonation floor +
second-stage classification within the failure class.

v0.14.0 decomposed the w2 failure mode (exploratory E1):
amplified failures cross the label bound gradually near
gap ~1.03, detonating (negative) failures keep a clean gap
floor (~1.09). This module supplies the frozen v0.15.0
machinery (prereg_v0.15.0.md): failure-class selection,
second-stage predictor scores with frozen directions,
logistic boundary fit (IRLS) with deterministic bootstrap
CI, and fine/detonation bin tables. The 1.04 and 1.09
bounds are never re-fit here. Cell protocol is
failure_predict.cell exactly, width 2, detuning 0.10.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi. Stdlib only.
"""
import math
import random

import threshold_screen as ts

GAP_THRESHOLD = 1.04          # frozen in v0.13.0, never re-fit
DETONATION_FLOOR = 1.09       # frozen in prereg_v0.15.0.md
DOMINANCE_GAP = 1.12          # frozen in prereg_v0.15.0.md
LOGISTIC_WINDOW = (0.98, 1.08)
LOGISTIC_CENTRE = 1.03
NULL_SEED = 1500
BOOTSTRAP_SEED = 1500
BOOTSTRAP_N = 400

# Frozen second-stage predictors: name -> score extractor.
# Directions frozen from the v0.14.0 pilot (prereg_v0.15.0).
PREDICTORS = {
    "gap": lambda c: c["gap"],
    "swing": lambda c: c["swing"],
    "realized_detuning": lambda c: c["realized_detuning"],
    "neg_coh_max": lambda c: -c["coh_max"],
}
EXPLORATORY_PREDICTORS = {
    "early_gap_max": lambda c: c["early_gap_max"],
    "beat": lambda c: c["beat"],
    "gap_dmin": lambda c: c["gap_dmin"],
}


def failure_class(cells):
    """Yielding cells with gap > 1.04 AND a failure label:
    the second-stage population (prereg_v0.15.0.md)."""
    return [c for c in cells if c["yield"]
            and c["gap"] > GAP_THRESHOLD and c["failure"]]


def second_stage_labels(cells):
    """True = negative (detonating), False = amplified."""
    return [c["failure"] == "negative" for c in cells]


def fit_logistic(xs, ys, centre=LOGISTIC_CENTRE):
    """Logistic regression P(y=1|x) by IRLS, x centred.
    Returns dict with intercept, slope, midpoint (p=0.5),
    width10_90 (2 ln 9 / slope); midpoint/width None if the
    slope is not positive. Deterministic."""
    a = b = 0.0
    for _ in range(100):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for x, y in zip(xs, ys):
            u = x - centre
            z = a + b * u
            if z >= 0:
                p = 1.0 / (1.0 + math.exp(-z))
            else:
                e = math.exp(z)
                p = e / (1.0 + e)
            w = p * (1.0 - p)
            g0 += y - p
            g1 += (y - p) * u
            h00 += w
            h01 += w * u
            h11 += w * u * u
        det = h00 * h11 - h01 * h01
        if det == 0.0:
            break
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        a += da
        b += db
        if abs(da) + abs(db) < 1e-12:
            break
    out = {"intercept": a, "slope": b, "centre": centre,
           "midpoint": None, "width10_90": None}
    if b > 0:
        out["midpoint"] = centre - a / b
        out["width10_90"] = 2.0 * math.log(9.0) / b
    return out


def logistic_bootstrap_ci(xs, ys, centre=LOGISTIC_CENTRE,
                          n_boot=BOOTSTRAP_N, seed=BOOTSTRAP_SEED):
    """Percentile bootstrap CI for midpoint and width:
    resample (x, y) pairs with replacement, deterministic
    RNG. Resamples whose fit has no positive slope are
    skipped and counted."""
    rng = random.Random(seed)
    n = len(xs)
    mids, widths = [], []
    skipped = 0
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        fit = fit_logistic([xs[i] for i in idx],
                           [ys[i] for i in idx], centre)
        if fit["midpoint"] is None:
            skipped += 1
            continue
        mids.append(fit["midpoint"])
        widths.append(fit["width10_90"])

    def pct(v, q):
        if not v:
            return None
        s = sorted(v)
        return s[min(len(s) - 1, max(0, int(q * len(s))))]

    return {
        "n_boot": n_boot, "skipped": skipped,
        "midpoint_ci95": [pct(mids, 0.025), pct(mids, 0.975)],
        "width_ci95": [pct(widths, 0.025), pct(widths, 0.975)],
    }


def rate_bins(cells, lo, hi, width):
    """Sublabel rate table over gap bins [lo, hi): n,
    failures, amplified, detonations, rates, Wilson 95%
    for the failure rate. Yielding cells only."""
    out = []
    n_bins = int(round((hi - lo) / width))
    for i in range(n_bins):
        b_lo = lo + i * width
        b_hi = b_lo + width
        sel = [c for c in cells if c["yield"]
               and b_lo <= c["gap"] < b_hi]
        n = len(sel)
        k_fail = sum(1 for c in sel if c["failure"])
        k_amp = sum(1 for c in sel
                    if c["failure"] == "amplified")
        k_det = sum(1 for c in sel
                    if c["failure"] == "negative")
        out.append({
            "lo": round(b_lo, 4), "hi": round(b_hi, 4), "n": n,
            "failures": k_fail, "amplified": k_amp,
            "detonations": k_det,
            "failure_rate": k_fail / n if n else None,
            "amplified_rate": k_amp / n if n else None,
            "detonation_rate": k_det / n if n else None,
            "wilson95": ts.wilson(k_fail, n),
        })
    return out
