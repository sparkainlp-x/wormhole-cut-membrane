# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.13.0 — preregistration: predicting the failure-mode seeds

Jean's directive: "Do all logic for maximum scientific outcomes."
This version is the named sharpest follow-on from v0.12.0: the
conditional law's failure mode — can the seeds that mislabel or
detonate at width 2, detuning 0.10 be predicted BEFORE the gate
is measured, from the pre-gate state alone?

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. No Phi. D is geometric overlap/order only.

## What v0.12.0 measured (the numbers every bar derives from)

Width 2, detuning 0.10, the v0.10.0 gate protocol exactly
(noiseless equilibration to t = 100, D smoothed half-width 10,
first local max after t = 150, first local min after it,
Delta = 0 kick at each, read B1 = 49, T = 20, dt = 0.05;
diff = peak_dmax - peak_dmin; gap = |dmax_throat|).
The typical seed obeys the gate-size law tightly (rho +0.90 to
+0.99 on non-failing seeds, both blocks), but ~1-2 seeds in 12
mislabel the extrema or detonate: seed 36 diff -0.066 (gap
1.264), seed 57 diff -2.529 (gap 1.133), seed 50 diff +0.054
amplified (gap 1.112), vs typical gap ~0.78. At detuning
<= 0.075 no w2 cell in either block failed (48/48 small
positive). L1/L7 (all-seeds law) FAILED both blocks; the law is
conditional, failure rate growing with detuning.

## Pilot (already-measured seeds only; no fresh seed touched)

Pilot script: /tmp/v130_pilot.py. Candidate predictors were
computed on the 30 already-measured w2/detuning-0.10 cells
(v0.10.0 seeds 20-25, v0.12.0 seeds 36-59) and scored against
the failure label defined below. 4/30 failed (seeds 24, 36, 50,
57; seed 24 diff +0.0375 is a fourth amplified case the
6-seed version could not flag). Pilot AUCs (failure = high
score, direction as listed):

- gap (+): AUC 1.000. Failures 1.084..1.264; typical range
  0.726..1.007. Perfect separation; midpoint threshold 1.04.
- beat (+): AUC 0.981. Failures 0.046..0.049; typical median
  0.043.
- realized_detuning (+, mean omega_A - mean omega_B of the
  seed's own draw): AUC 0.981. Failures 0.105..0.115 vs
  nominal 0.10; typical median 0.100. The omega draw alone
  nearly predicts the failure — no dynamics needed.
- t_max (+, first-extremum time): AUC 0.981.
- early_gap_max (+, max |throat diff| over snapshots
  t = 150..250): AUC 0.952.
- d_amp (-, smoothed-D extremum amplitude): AUC 0.923 as
  -d_amp.
- r_min (-, smaller ring order at t_max): AUC 0.913 as -r_min.
- swing atypicality (|swing - median|): failures -1.109,
  +0.211, +0.215, +0.236 vs typical range +0.141..+0.175 —
  every failure outside the typical band, on both sides
  (mislabel far below, amplified/detonate above).
- sharp_max (-, smoothed-D curvature at the max): AUC 0.971
  as -sharp_max, but values are ~2e-4 with little resolution;
  recorded, not claimed.
- Near-throat coherence (coh_max/coh_min ~0.998-1.000 for
  all seeds) and omega spreads (sdA/sdB AUC 0.56/0.37) do
  not discriminate; recorded, not claimed.

Reading: the failure seeds are the high-realized-detuning
draws. Their beat runs fast, their throat gap at the D-max
kick runs large, their extrema arrive late, and their swing
leaves the typical band. Whether any of this survives
out-of-sample is exactly what this version scores. Pilot AUCs
on 4 positives are optimistic by construction (predictor set
and directions were chosen looking at them); the frozen bars
below are set well under the pilot values for that reason.

## Definitions (operational, frozen)

Failure (outcome label, w2): a yielding cell FAILS iff
peak_diff < 0 (mislabel/detonate sublabel "negative") or
peak_diff > 0.020 (sublabel "amplified"). Pilot typical diffs
run +0.0039..+0.0176; the smallest amplified pilot diff is
+0.0375, so 0.020 sits in an empty band. A non-yielding cell
(no adjacent extrema in window) counts as a failure in every
rate, but is excluded from AUC scoring (its predictors are
undefined); non-yield counts are reported per arm.

Predictors (frozen set; all computed from the omega draw and
the pre-kick trajectory only — no peak/kick quantity enters
any predictor):
1. gap = |dmax_throat| (+)
2. beat = collective-frequency difference over t = 100..200 (+)
3. realized_detuning = mean(omega_A) - mean(omega_B) (+)
4. early_gap_max = max |mean bridge phase diff| over
   snapshots t = 150..250 (+)
5. d_amp = dmax_d - dmin_d, score -d_amp
6. r_min = min ring order at t_max, score -r_min
7. t_max = first-extremum time (+)
8. swing_atypicality = |swing - median_fit(swing)|, where
   swing = gap_dmin - gap and the median is taken on the FIT
   half only
9. sharp_max = |sm[i_max-1] - 2 sm[i_max] + sm[i_max+1]|,
   score -sharp_max (recorded; exploratory)
10. coh_max = |mean exp(i bridge phase diff)| at t_max
    (recorded; exploratory)

Composite score (frozen form): mean of fit-half z-scores of
(gap, beat, realized_detuning, -d_amp), z using fit-half mean
and population sd. Fit half is used ONLY for composite
scaling and the swing median; predictor directions and the
gap threshold 1.04 are frozen from the pilot, not fit.

AUC: Mann-Whitney form, ties count 1/2, computed on the TEST
half only for every scored AUC claim. Fit-half AUCs are
reported as diagnostics.

## Design and power

Scored seeds 60-155 (n = 96, FRESH: no version has used
60-155; v0.12.0 used 36-59, v0.11.0 30-35 and 50000-50255,
v0.10.0 20-25, pilots 0-5 and the already-measured cells
above). Fit half seeds 60-107, test half seeds 108-155
(split by seed, fixed before measuring). Robustness re-run
seeds 200-247 (n = 48, detuning 0.10 only), kept out of the
package, values cited in the write-up only.

Arm A (classifier): w2, detuning 0.10, t_end = 700, all 96
scored seeds.
Arm B (detuning boundary, paired): seeds 60-107 at detuning
0.050 (t_end = 1400), 0.075 (t_end = 1400), 0.125
(t_end = 700); their Arm A cells are the detuning-0.10 point
of the same paired curve. (v0.12.0 pilot: detuning 0.15 was
chaos at every width; 0.125 probes the boundary between the
conditional law and the chaos.)

Power: pilot failure rate 4/30 = 13%. At n = 96 that is ~13
expected failures, ~6-7 in the test half — a usable positive
class, where v0.12.0's n = 12 gave 1-2. AUC standard error
with ~6 positives / ~42 negatives is roughly 0.08-0.10, so
the F2 bar (0.85) is a real bar: it passes if the true gap
AUC is pilot-like (>= 0.95) and can fail if separation is
merely good (0.80). That risk is stated, not hidden. If the
test half yields < 3 failures, AUC claims are scored as
written anyway (no re-split, no pooling after the fact) and
the write-up says the class was too small to judge.

## v0.13.0 — claims (FROZEN, written before the scored run)

- F1 (failure rate replicates): Arm A failure rate over
  seeds 60-155 in [0.04, 0.30].
  [Pilot 4/30 = 0.133; v0.12.0 blocks 1/12 and 2/12 severe,
  3/24 counting amplified, 4/30 with v0.10.0 seeds.]
- F2 (gap predicts, out of sample): AUC_test(gap) >= 0.85.
  [Pilot AUC 1.000 on 4 positives.]
- F3 (frozen threshold works): on the test half, the rule
  gap > 1.04 has recall >= 0.50 AND precision >= 0.50.
  [Pilot: recall 4/4, precision 4/4 at 1.04.]
- F4 (the omega draw alone predicts): AUC_test(
  realized_detuning) >= 0.75. [Pilot 0.981.]
- F5 (the beat predicts): AUC_test(beat) >= 0.75.
  [Pilot 0.981.]
- F6 (composite predicts): AUC_test(composite) >= 0.85.
  [Pilot components 0.92-1.00.]
- F7 (swing atypicality predicts): AUC_test(
  swing_atypicality) >= 0.80.
  [Pilot: all 4 failures outside the typical swing band.]
- F8 (detuning boundary, paired seeds 60-107): pooled
  failure rate at detuning 0.050+0.075 < failure rate at
  0.10, AND failure rate at 0.125 > failure rate at 0.10.
  [v0.12.0: 0/48 failures at <= 0.075 across both blocks;
  detuning 0.15 pilot chaos at every width.]

Exploratory (measured, NOT scored): AUC_test and AUC_fit for
every frozen predictor (incl. early_gap_max, -d_amp, -r_min,
t_max, -sharp_max, coh_max); failure sublabel breakdown
(negative vs amplified) per arm; per-detuning rates at
0.050/0.075/0.125 individually; predictor correlations;
whether amplified and negative failures separate on swing
sign; yield per arm.

Bars are frozen. No bar moves after any scored measurement.
A claim that fails stays failed in the record. No unfrozen
predictor is scored; anything noticed in the fresh data is
labelled exploratory.

## Follow-on (not built)

If F2/F3 hold: the conditional law becomes a screened law —
report the w2 gate law on gap <= 1.04 seeds as the scored
claim, with the failure tail as its own measured rate; and
ask what the gap threshold means mechanically (throat
misalignment beyond which the D extrema stop tracking
alignment). If F4 holds but F2 fails: the seed's omega draw
is the gatekeeper and the throat state adds nothing. If all
AUC claims fail: the failure mode is not pre-state
predictable at this resolution and the honest law stays
conditional with an unpredictable tail. Second, carried from
v0.12.0: kappa sweep at w4.
