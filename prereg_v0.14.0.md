# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.14.0 — preregistration: near-threshold resolution + width-4 screen

External review question, taken as the design brief: the
v0.13.0 screen (throat phase gap > 1.04 exactly classifies
w2 failure seeds, AUC 1.000, 174 cells, 26 failures, no
misclassification) is either a sharp boundary or a
small-sample / coarse-resolution artifact, and it is unknown
whether any screen exists at width 4, where the gate law
reverses sign. This version stress-tests the boundary at fine
gap resolution on a large fresh ensemble, and asks the w4
question with a frozen atypicality label.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. No Phi. D is geometric overlap/order
only.

## Disclosure (before freezing)

A timing probe ran seed 300 (w2 and w4) before this prereg
was written, to size the ensemble. Seed 300 is therefore
EXCLUDED from every scored and robustness block below; scored
seeds start at 301. No bar below was set from seed 300's
outcome; bars derive from v0.12.0/v0.13.0 measured numbers
only, stated per claim.

## What prior versions measured (bar sources)

v0.13.0, w2, detuning 0.10: failure (peak_diff < 0 or
> 0.020) rate 17/96 = 0.177; failures gap 1.043..1.210,
typical gap 0.709..1.021 — an empty interval (1.021, 1.043)
around the pilot-frozen threshold 1.04. Robustness 200-247:
5/48 failures, typical max gap 1.013, failure min 1.129.
Gap-bin counts in the 96 scored cells (0.02 bins aligned to
1.04): [1.00,1.02) 3 cells 0 failures; [1.02,1.04) 1/0;
[1.04,1.06) 2/2; [1.06,1.08) 2/2; [0.94,1.00) 0 cells —
the gap distribution is sparse just below the threshold.
v0.12.0, w4, detuning 0.10, seeds 36-47: all 12 diffs small
negative (-0.00154..-0.00522), gaps 0.378..0.564 (mean
0.416), law rho(diff, gap) = -0.937, slope -0.0193. The most
negative diff (seed 36, -0.00522, gap 0.564, the largest w4
gap) is separated from the next (-0.00224) by an empty band.
There is NO w4 failure class under the w2 label at detuning
0.10 in the pilot: no diff > 0, none < -0.020.

## Definitions (operational, frozen)

Protocol: failure_predict.cell exactly (equilibration
t = 100, D smoothed half-width 10, first max after t = 150,
first min after it, Delta = 0 kick at each, read B1 = 49,
T = 20, dt = 0.05, t_end = 700, detuning 0.10, N = 48).
Width 2 for Arm A, width 4 for Arm B. Non-yield counts as
failure in rates, excluded from AUC/AUPRC/bins (gap
undefined); non-yield counts reported.

Arm A label: v0.13.0 failure label unchanged (diff < 0
"negative", diff > 0.020 "amplified"). The 1.04 rule is
NOT re-fit anywhere in this version; every misclassification
is reported by seed.

Arm A bins: gap bins of width 0.02 with edges aligned to the
threshold: [0.94,0.96), ..., [1.02,1.04), [1.04,1.06), ...,
[1.14,1.16). The near-threshold band is [0.94, 1.16).
Transition width (empirical, reported regardless of score):
the span from the lower edge of the lowest bin (n >= 5) with
failure rate > 0.10 to the upper edge of the highest bin
(n >= 5) with failure rate < 0.90; zero if no bin qualifies
on either side in a way that overlaps the threshold bin
pair — operationally computed by the frozen function in
threshold_screen.py and unit-tested on synthetic bin tables.

Arm B labels (w4): failure-analog = diff > 0 OR
diff < -0.020 (sign break or detonation magnitude; pilot
0/12). Atypical (the classifier label) = diff <= -0.004
(extended-law extreme; pilot 1/12, in the empty band
-0.00224..-0.00522; the label is a magnitude extreme of the
reversed law, NOT a failure, and will be reported as such).
Predictor: gap, direction + (larger gap, more negative diff,
per v0.12.0 slope). W4 threshold: estimated on the FIT half
only as the midpoint between max gap among non-atypical and
min gap among atypical fit cells if separable, else the
Youden-J maximizer over fit-cell gap midpoints (ties broken
toward the smaller threshold); scored on the TEST half.

AUC: Mann-Whitney, ties 1/2. AUPRC: average precision
(step form, sum over positives of precision at that rank /
n_pos). Label-shuffled null: 200 deterministic permutations
of the labels (random.Random(1400)), scores fixed; report
mean AUC and mean AUPRC under the null alongside each
screen. Null AUPRC expectation is the prevalence.

## Design and power

Arm A: w2, detuning 0.10, seeds 301-1500 (n = 1200, fresh).
Every seed is measured; the near-threshold band is an
analysis subset selected on gap, a pre-kick state variable.
Selection on a pre-outcome predictor does not bias the
conditional failure rate within a gap bin: seeds are iid
draws, bin membership is determined before the kick outcome
exists, and no seed is dropped for its outcome. This is the
enrichment: at v0.13.0 rates the band [0.94,1.16) holds
~15% of seeds (~180 cells), bin [1.02,1.04) ~1% (~12 cells),
bin [1.04,1.06) ~2% (~25 cells) — enough to see a graded
transition if one exists at 0.02 resolution, and to bound
bin rates: 0 failures in 12 gives a 95% upper bound ~0.22;
0 in 25, ~0.11. The full 1200 also score the frozen rule
and AUC/AUPRC at ~200 expected failures.
Arm B: w4, detuning 0.10 (matched to v0.12.0 w4), seeds
2001-2192 (n = 192, fresh), fit 2001-2096, test 2097-2192
(split by seed, fixed in advance). Pilot atypical rate
1/12 = 0.083 gives ~8 expected atypical per half — a usable
positive class; if a half yields < 3 atypical, AUC claims
are scored as written anyway and the write-up says the
class was too small to judge.
Robustness (kept out of the package, cited only): w2 seeds
3001-3400 (n = 400), w4 seeds 4001-4096 (n = 96), same
protocol; run via run_v140.py --robust --out /tmp/...

## Falsification criteria (stated in advance)

- The 1.04 screen is falsified as an exact rule by ANY
  misclassification in Arm A; it is falsified as a useful
  screen if recall or precision < 0.90 (T1) or AUC < 0.95
  (T4). A graded transition (any n >= 5 bin with rate in
  (0.10, 0.90), T3) falsifies "sharp boundary" and the
  empirical transition width replaces the step reading.
- The w4 screen hypothesis is falsified if test AUC < 0.85
  (T6) or the fit-estimated threshold does not transfer
  (T7); a w4 failure-analog rate > 0.05 (T5) falsifies
  "no failure class at w4/detuning 0.10" and reopens the
  w4 failure question directly.

## v0.14.0 — claims (FROZEN, written before the scored run)

- T1 (frozen rule survives at scale): Arm A rule gap > 1.04
  recall >= 0.90 AND precision >= 0.90 over all yielding
  cells. [v0.13.0: 17/17 and 5/5 exact.]
- T2 (step across the threshold bin pair): bin [1.02,1.04)
  failure rate <= 0.10 AND bin [1.04,1.06) failure rate
  >= 0.90, each bin n >= 5 (n < 5 scores FAIL, stated as
  underpowered). [v0.13.0 bins: 0/1 and 2/2.]
- T3 (no graded bin): no Arm A band bin with n >= 5 has
  failure rate in (0.10, 0.90). [v0.13.0: every occupied
  band bin was 0 or 1 in rate.]
- T4 (screen beats null decisively): Arm A AUC(gap) >= 0.95
  AND AUPRC(gap) >= 0.80 AND AUC - null_mean_AUC >= 0.40.
  [v0.13.0 AUC 1.000; prevalence ~0.17 sets null AUPRC.]
- T5 (no w4 failure class): Arm B failure-analog rate
  <= 0.05 over all 192 seeds (non-yield counts). [Pilot
  0/12.]
- T6 (w4 atypicality is gap-screenable): Arm B test-half
  AUC(gap -> atypical) >= 0.85. [Pilot: the single atypical
  seed held the largest w4 gap; law rho -0.937.]
- T7 (w4 threshold transfers): fit-estimated threshold on
  test half: recall >= 0.50 AND precision >= 0.50.
- T8 (w4 screen beats null): Arm B test-half AUPRC >=
  2 x test prevalence AND AUC - null_mean_AUC >= 0.25.
  (Undefined prevalence/AUPRC scores FAIL.)

Exploratory (measured, NOT scored): per-bin table with
Wilson intervals; gap distribution shape near the band
(sparsity below 1.00); failure sublabels by bin; screened-law
rho on Arm A gap <= 1.04 cells; w4 law rho/slope on Arm B;
w4 gap range vs 1.04 (geometry shift of the gap scale);
realized-detuning AUCs both arms; robustness readings.

Bars are frozen. No bar moves after any scored measurement.
A claim that fails stays failed in the record. The 1.04 rule
is never re-fit; a better threshold noticed in fresh data is
labelled exploratory and would need its own version.

## Follow-on (not built)

If T1-T4 hold: the boundary is sharp at 0.02 resolution and
the screen is a measured property of the toy at w2/detuning
0.10; next is mechanism (why misalignment past ~1.04 rad
breaks extrema tracking) and detuning-dependence of the
threshold value. If T3 fails: report the transition width
and treat 1.04 as a transition centre. If T6/T7 hold: w4 has
an atypicality screen on its own gap scale (~0.5, not 1.04)
— the screen concept transfers across widths, the constant
does not. Carried: kappa sweep at w4; second-stage
classification within the w2 failure class.
