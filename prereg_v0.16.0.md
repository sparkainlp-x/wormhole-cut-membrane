# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.16.0 — preregistration: sub-floor detonation tail + detuning-dependence of the gap scales

v0.15.0 falsified the clean detonation floor: 5/1789 cells
below gap 1.09 detonate (~0.3%, gaps 0.978-1.066, four
deeply), robustness added a sixth. Detonation is a rate
law. This version treats the sub-floor tail as its own
population: (1) at FIXED gap (inside a low-gap window),
what distinguishes sub-floor detonators from
non-detonators? (2) Do the three gap scales (amplified
midpoint 1.026, detonation onset ~1.11, dominance 1.12)
shift when detuning moves off 0.10, or are they invariant
in gap units (detuning only reshaping the gap
distribution)?

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. No Phi. D is geometric overlap/order
only.

## Disclosure (before freezing)

Pilot = v0.15.0 scored cells (seeds 5001-7000, published in
results_v0.15.0.json). No fresh seed was measured before
freezing except one timing probe, seed 999002 (gap 0.783,
typical), excluded from every block below. Bars derive
from pilot numbers only, stated per claim.

## What the pilot measured (bar sources)

Low-gap window W = yielding cells with gap in [0.94, 1.09)
at detuning 0.10: 214 cells, 5 detonators (rate 0.0234),
209 controls. Within W (label = detonation), pilot AUCs:
-swing 0.954 (tail median swing 0.158 vs control 0.187),
-coh_max 0.841 (0.9972 vs 0.9997), -gap_dmin 0.838,
-early_gap_max 0.538, realized_detuning 0.487, beat
0.567, gap itself 0.372, t_max 0.424. Pilot control
mean/sd in W: swing 0.187308/0.014216, coh_max
0.999415/0.000759, early_gap_max 1.050984/0.045950.
Scales at detuning 0.10 (v0.15.0): amplified logistic
midpoint 1.0264 (window [0.98,1.08)), detonation logistic
midpoint 1.1184 (window [1.04,1.20), exploratory),
dominance 0.968 at gap >= 1.12. Failure rate vs detuning
(v0.13.0): 0/48 at 0.075, 0.177 at 0.10, 48/48 at 0.125 —
detuning strongly reshapes the gap distribution; whether
the scales move in gap units is unmeasured.

## Definitions (operational, frozen)

Protocol: failure_predict.cell exactly (width 2, t_end
700, N = 48), re-implemented in tail.py with extra
pre-kick channel observables (per-bridge-site diffs at
dmax/dmin, coh_min, ring orders, D extrema, neg_d_amp,
neg_r_min, neg_sharp_max); equivalence to fp.cell is
test-enforced (gap, peak_diff, label agree to 1e-9 on
probe seeds). Labels unchanged: negative diff < 0
(detonation), amplified diff > 0.020, typical otherwise;
non-yield excluded from AUC/logistic, counts reported.
Sub-floor detonator: detonation with gap < 1.09 (bound
frozen in v0.15.0, never re-fit). Window W as above.

Frozen tail features and directions (from pilot):
primary -swing; secondary -coh_max, -gap_dmin,
-early_gap_max, +realized_detuning; channel observables
(exploratory directions stated): bridge-diff disagreement
at dmax |wrap(d0-d1)| (+), -coh_min (+), neg_r_min (+).
Composite (frozen): mean of z-scores of (-swing,
-coh_max, -early_gap_max) using pilot control mean/sd
above. AUC Mann-Whitney ties 1/2; AUPRC average
precision; label-shuffled null 200 permutations
(random.Random(1600)). Calibration: logistic
P(detonation | composite) fit on Arm A window cells;
report slope/intercept, Brier vs prevalence Brier, and
top-decile enrichment. No fit/test split for the tail:
expected positives ~7, too few to split; directions and
composite weights are frozen from pilot instead, so Arm A
scoring is out-of-sample in the features.

Gap scales, estimated identically in every arm:
M_amp = logistic midpoint of P(failure | gap) on window
[0.90, 1.16), centre 1.03; M_det = logistic midpoint of
P(detonation | gap) on window [1.00, 1.24), centre 1.11
(wider windows than v0.15.0, frozen here so shifted
transitions stay inside; Arm A is the baseline under the
same estimator). Separation S = M_det - M_amp. Bootstrap
CI 400 resamples, random.Random(1600). Dominance rate at
gap >= 1.12 reported per arm (not scored: at detuning
0.09 the region may be thin).

## Design and power

Arm A (tail + baseline scales): detuning 0.10, fresh
seeds 10001-13000 (n = 3000; disjoint from 301-1500,
5001-7000, 7001-7800 and all earlier blocks). Expected:
window W ~321 cells, sub-floor detonators ~7.5 at pilot
rate; AUC SE with ~7 positives ~0.08 — bars are set
below pilot AUCs accordingly. Arm B: detuning 0.09,
seeds 20001-21000 (n = 1000). Arm C: detuning 0.11,
seeds 30001-31000 (n = 1000). Robustness (kept out of
the package, cited only): detuning 0.10 seeds
40001-40600, 0.09 seeds 41001-41500, 0.11 seeds
42001-42500, same frozen bars.

## Falsification criteria (stated in advance)

- Tail-as-population is falsified if Arm A yields < 3
  sub-floor detonators or the window rate collapses
  (U1): the tail was a v0.15.0 fluctuation.
- Fixed-gap discrimination is falsified per feature by
  its bar (U2-U4); if -swing AUC < 0.70 the pilot signal
  was small-n noise and the tail is gap-only stochastic
  at this resolution.
- Scale invariance is falsified if either detuning arm's
  M_amp or M_det moves > 0.03 from Arm A (U6, U7), or
  the separation changes > 0.035 (U8): scales then shift
  (together if U6/U7 fail same-sign with U8 holding,
  separately if U8 fails).

## v0.16.0 — claims (FROZEN, written before the scored run)

- U1 (tail replicates): Arm A sub-floor detonators >= 3
  AND window-W detonation rate >= 0.008. [Pilot: 5,
  rate 0.0234 in n = 2000.]
- U2 (primary discriminator): AUC(-swing) in W >= 0.75
  AND AUC - shuffled-null mean >= 0.20. [Pilot 0.954.]
- U3 (coherence discriminator): AUC(-coh_max) in W
  >= 0.65. [Pilot 0.841.]
- U4 (composite): AUC(composite) in W >= 0.80 AND
  AUPRC >= 5x window prevalence. [Pilot composite
  components above; prevalence 0.0234.]
- U5 (gap is weak inside the window): AUC(gap) in W in
  [0.20, 0.75]. [Pilot 0.372 — the fixed-gap premise.]
- U6 (amplified scale invariance): |M_amp(B) - M_amp(A)|
  <= 0.03 AND |M_amp(C) - M_amp(A)| <= 0.03.
- U7 (detonation scale invariance): |M_det(B) - M_det(A)|
  <= 0.03 AND |M_det(C) - M_det(A)| <= 0.03.
- U8 (separation preserved): |S(B) - S(A)| <= 0.035 AND
  |S(C) - S(A)| <= 0.035.

Exploratory (measured, NOT scored): all other feature
AUCs incl. channel observables; calibration slope/Brier/
top-decile enrichment; per-arm dominance rate, failure
rate, gap quantiles; M_amp/M_det bootstrap CIs; tail
detonator table by seed; robustness readings.

Bars are frozen. No bar moves after any scored
measurement. A claim that fails stays failed in the
record. The 1.04 / 1.09 / 1.12 bounds are never re-fit.

## Follow-on (not built)

If U2-U4 hold: mechanism — why low swing at fixed gap
detonates (extrema geometry at dmin), and a two-variable
screen (gap, swing). If U6-U8 hold: gap scales are
detuning-invariant constants of the toy; detuning acts
only through the gap distribution. Carried: kappa sweep
at w4; w4 detonation tail rate curve.

## Amendment (implementation, before any scored result seen)

The first scored run (pure-Python fp.cell protocol via
tail.cell, pool of 4) was killed after ~32 min under CPU
contention with no arm completed and no scored value
seen. Measurement therefore uses tail.cells_batch, a
numpy float64 vectorized replica of the identical
protocol/math. Equivalence validated on probe seeds
999010-999021 (excluded from all blocks): gap, peak_diff,
swing, coh_max agree with fp.cell to <1e-9 (printed
0.00e+00), labels and t_max identical. Probe seeds
999100-999355 and 999200-999263 used for timing only,
also excluded. No claim, bar, seed block, or definition
changed.
