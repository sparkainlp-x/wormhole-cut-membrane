# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.15.0 — preregistration: detonation floor + second-stage classification

v0.14.0 decomposed the w2 failure mode by sublabel
(exploratory E1): amplified failures cross the diff > 0.020
label bound gradually near gap ~1.03, while detonating
(negative, diff < 0) failures showed a clean gap floor —
none below 1.095 in 1200 seeds. This version freezes that
decomposition and tests it on a large fresh ensemble:
(1) is the detonation floor real, (2) within the failure
class, what separates amplified from detonating, scored
out-of-sample, (3) what is the shape (midpoint, width) of
the amplified boundary at fine resolution.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. No Phi. D is geometric overlap/order
only.

## Disclosure (before freezing)

Pilot = v0.14.0 Arm A cells (seeds 301-1500, already
measured and published in results_v0.14.0.json), plus
coh_max / early_gap_max / neg_d_amp / neg_r_min /
neg_sharp_max recomputed deterministically on the 203
v0.14.0 failure-class seeds (fp.cell is deterministic; the
recomputation reproduces the same cells and only extracts
predictors run_v140.py did not store). One timing probe ran
seed 999001 before this prereg; it is excluded from every
block below. No fresh seed was measured before freezing.
Bars below derive from pilot numbers only, stated per claim.

## What the pilot measured (bar sources)

Failure class (gap > 1.04 AND failure): 203 cells —
84 negative (detonating), 119 amplified. Negative gap
range 1.095..1.327; amplified 1.041..1.119. Zero
detonations among 1073 cells with gap < 1.09.
Detonation rate by 0.02 gap bin: [1.04,1.06) 0/26,
[1.06,1.08) 0/36, [1.08,1.10) 1/34, [1.10,1.12) 3/28,
[1.12,1.14) 26/26, [1.14,1.16) 17/17 — detonation onset
is sharp near gap ~1.11, dominance above 1.12.
Second-stage pilot AUCs (label = negative, within failure
class): gap 0.995 (median neg 1.154 vs amp 1.079), swing
0.911 (0.254 vs 0.204), realized_detuning 0.777 (0.109 vs
0.106), coh_max 0.444 (0.9995 vs 0.9997 — coherence does
not separate; direction, if any, is negative), beat 0.552,
early_gap_max 0.864, gap_dmin 0.920.
Logistic pilot P(failure | gap) on cells gap in
[0.98, 1.08) (n = 110, 71 failures): slope 203, midpoint
1.0284, 10-90% width 0.0216. Detonation logistic on
[1.04, 1.20): midpoint 1.1162, width 0.018.

## Definitions (operational, frozen)

Protocol: failure_predict.cell exactly (width 2, detuning
0.10, t_end 700, N = 48), as v0.13.0/v0.14.0. Labels
unchanged: negative diff < 0, amplified diff > 0.020,
typical otherwise; non-yield counts as failure in rates,
excluded from AUC/bins/logistic (gap undefined), counts
reported. Detonation = negative label. Failure class =
yielding cells with gap > 1.04 AND failure label (the
v0.14.0 E1 population). Second-stage label: negative = 1,
amplified = 0, within the failure class only.

Frozen second-stage predictors and directions (from pilot):
gap (+), swing (+), realized_detuning (+), coh_max scored
as -coh_max (pilot AUC 0.444 raw, i.e. 0.556 flipped —
frozen as a null-separation claim, S6). No predictor uses
any kick/peak quantity. Fit/test split by seed, fixed in
advance: fit = failure-class cells from seeds 5001-6000,
test = seeds 6001-7000. AUC Mann-Whitney ties 1/2; AUPRC
average precision; label-shuffled null 200 permutations
(random.Random(1500)), scores fixed, as v0.14.0.

Detonation floor bound: 1.09, frozen here — just below
the pilot minimum negative gap 1.095, rounded down to the
0.01 grid. It is NOT re-fit; any detonation below it
falsifies S1 and is reported by seed.

Amplified boundary: logistic regression P(failure | gap)
by IRLS on yielding scored cells with gap in [0.98, 1.08)
(window frozen from pilot), centred at 1.03. Midpoint =
gap at p = 0.5; width = 10-90% span = 2 ln 9 / slope.
Bootstrap CI: 400 resamples of the window cells,
random.Random(1500), percentile 2.5/97.5. Fine bins:
0.01-wide bins [1.00,1.01) .. [1.05,1.06) with failure /
amplified / detonation rates and Wilson 95% intervals,
reported regardless of score. Detonation bins: 0.02-wide
[1.04,1.06) .. [1.30,1.32), same reporting.

## Design and power

Scored ensemble: w2, detuning 0.10, seeds 5001-7000
(n = 2000, fresh; seed blocks 2001-2192, 3001-3400,
4001-4096 were used by v0.14.0 arms/robustness, so the
fresh block starts at 5001). At pilot rates: ~356
failures, ~140 detonations, failure class ~338 (fit ~169,
test ~169; test positives ~70) — AUC standard error
~0.02-0.04 at the frozen bars. Cells with gap < 1.09:
~1790 expected; zero detonations there bounds the
below-floor detonation rate at 95% upper ~0.0017. Cells
gap >= 1.12: ~180 expected. Logistic window [0.98,1.08):
~183 cells expected. Robustness (kept out of the package,
cited only): seeds 7001-7800 (n = 800), same protocol and
claims scored by the same frozen bars; run via
run_v150.py --robust --out /tmp/...

## Falsification criteria (stated in advance)

- The detonation floor is falsified by ANY detonation with
  gap < 1.09 in the scored ensemble (S1). One such seed
  kills the clean-floor reading; the empirical minimum
  negative gap then replaces it.
- Second-stage separation is falsified per predictor by
  its bar (S3-S5); if gap test AUC < 0.95 the "two modes,
  two gap scales" reading weakens to overlap. S6 is a
  null claim: coh_max separating at AUC outside
  [0.35, 0.65] falsifies "coherence does not separate".
- The amplified-boundary shape is falsified if the
  logistic midpoint leaves [1.015, 1.045] (S7) or the
  10-90% width exceeds 0.045 (S8) — i.e. the boundary is
  not where the pilot put it, or is much more graded.

## v0.15.0 — claims (FROZEN, written before the scored run)

- S1 (detonation floor): zero detonations with gap < 1.09
  among yielding scored cells. [Pilot: 0/1073 below 1.09;
  min negative gap 1.095.]
- S2 (detonation dominance above 1.12): detonation rate
  among yielding cells with gap >= 1.12 is >= 0.90, with
  n >= 30 in that region (n < 30 scores FAIL, stated as
  underpowered). [Pilot: amplified max gap 1.119; bins
  [1.12,1.16) 43/43 detonating.]
- S3 (gap separates the modes): second-stage test-half
  AUC(gap -> negative) >= 0.95 AND AUPRC >= 0.85 AND
  AUC - null_mean_AUC >= 0.40. [Pilot AUC 0.995,
  prevalence 84/203 = 0.414.]
- S4 (swing separates): test-half AUC(swing) >= 0.80.
  [Pilot 0.911.]
- S5 (realized detuning separates weakly): test-half
  AUC(realized_detuning) >= 0.65. [Pilot 0.777.]
- S6 (coherence does not separate): test-half
  AUC(-coh_max) in [0.35, 0.65]. [Pilot 0.556 flipped.]
- S7 (amplified midpoint): logistic midpoint in
  [1.015, 1.045]. [Pilot 1.0284.]
- S8 (amplified width): logistic 10-90% width <= 0.045.
  [Pilot 0.0216.]

Exploratory (measured, NOT scored): fit-half AUCs;
early_gap_max / beat / gap_dmin second-stage AUCs;
fit-half Youden threshold for gap second-stage and its
test transfer; detonation logistic midpoint/width on
[1.04, 1.20); fine-bin and detonation-bin tables; minimum
negative gap; screened-law rho on gap <= 1.04; robustness
readings.

Bars are frozen. No bar moves after any scored
measurement. A claim that fails stays failed in the
record. The 1.04 and 1.09 bounds are never re-fit; better
values noticed in fresh data are labelled exploratory and
would need their own version.

## Follow-on (not built)

If S1-S3 hold: the two-threshold screen (amplified-risk
from ~1.02, detonation floor 1.09, dominance 1.12) is a
measured property of the toy at w2/detuning 0.10; next is
mechanism (why extrema tracking breaks in two distinct
gap regimes) and detuning-dependence of all three values.
Carried: kappa sweep at w4; w4 detonation tail rate curve.
