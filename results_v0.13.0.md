# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.13.0 — results (measured)

Predicting the failure-mode seeds: can the width-2 seeds that
mislabel or detonate at detuning 0.10 be classified BEFORE the
gate is measured, from the pre-gate state alone? Measured
Dec 12, 2026. Public on GitHub (v0.12.0 also
still local).

**Score: 8/8 claims PASS.** Tests: 117/117 (109 prior + 8 new).
Prereg: `prereg_v0.13.0.md` (8 frozen bars, written before the
scored run; pilot on the 30 already-measured v0.10.0/v0.12.0
cells). Scored on FRESH seeds 60-155 (fit 60-107, test
108-155, split by seed fixed in advance). Robustness re-run on
seeds 200-247, kept out of the package, values cited below.
Deterministic re-run reproduces `results_v0.13.0.json`
byte-for-byte (md5 70a077978dd4931f6a4c8be78515c3d5).
Full numbers: `results_v0.13.0.json`.

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. D is geometric overlap/order only. No Phi.

## System (measured)

Width 2, N = 48, kappa = 1.0, mean tone 0.5, spread 0.05, the
v0.10.0 gate protocol exactly (equilibration t = 100, D
smoothed half-width 10, first max after t = 150, first min
after it, Delta = 0 kick at each, read B1 = 49, T = 20,
dt = 0.05). Failure (frozen): peak_diff < 0 ("negative") or
peak_diff > 0.020 ("amplified"); non-yield counts as failure
in rates, excluded from AUC. Predictors are pre-kick only
(omega draw + pre-kick trajectory); directions and the gap
threshold 1.04 frozen from the pilot, fit half used only for
composite scaling and the swing median. Arm A: detuning 0.10,
t_end = 700, seeds 60-155. Arm B (paired, seeds 60-107):
detuning 0.050/0.075 (t_end = 1400), 0.125 (t_end = 700).

## Arm A — the classifier (detuning 0.10, seeds 60-155)

17/96 failures (rate 0.177; 7 negative, 10 amplified; fit
7/48, test 10/48; yield 96/96). Failure seeds: 63, 76, 78,
83, 87, 99, 105 (fit); 108, 114, 115, 118, 130, 134, 144,
147, 153, 155 (test). Typical diffs +0.0037..+0.0187.

| predictor | AUC fit | AUC test |
| --- | --- | --- |
| gap | 1.000 | **1.000** |
| swing atypicality | 0.997 | **1.000** |
| t_max | 0.962 | 0.984 |
| composite | 1.000 | 0.971 |
| beat | 1.000 | 0.966 |
| -r_min | 0.955 | 0.966 |
| realized_detuning | 0.983 | 0.955 |
| -d_amp | 0.937 | 0.945 |
| -sharp_max | 0.939 | 0.934 |
| early_gap_max | 0.955 | 0.924 |
| coh_max | 0.413 | 0.371 |

- **F1 (failure rate replicates) — PASS.** 17/96 = 0.177, in
  [0.04, 0.30] (bar). The tail is bigger than v0.12.0's
  1-2-in-12 severe reading once amplified cases count:
  roughly 1 seed in 6 fails at detuning 0.10.
- **F2 (gap predicts out of sample) — PASS, perfectly.**
  AUC_test(gap) = 1.000 >= 0.85 (bar). Separation is complete
  on all 96 scored seeds: failures gap 1.043..1.210, typical
  gap 0.709..1.021 — no overlap, fit or test.
- **F3 (frozen threshold works) — PASS, perfectly.** The
  pilot-frozen rule gap > 1.04 on the test half: recall
  10/10, precision 10/10 (bars 0.50/0.50). On all 96 seeds
  the same rule is also exact (17/17, no false flags): the
  threshold sits in an empty band (typical max 1.021,
  failure min 1.043).
- **F4 (the omega draw alone predicts) — PASS.**
  AUC_test(realized_detuning) = 0.955 >= 0.75 (bar).
  Failures drew realized detuning 0.103..0.116 against
  nominal 0.10 (typical 0.084..0.110): the seed's own
  frequency draw, before any dynamics, nearly decides its
  regime.
- **F5 (the beat predicts) — PASS.** AUC_test(beat) = 0.966
  >= 0.75 (bar). Failures beat 0.046..0.050.
- **F6 (composite predicts) — PASS.** AUC_test(composite) =
  0.971 >= 0.85 (bar). The composite does not beat gap alone
  (1.000): the extra variables are correlated shadows of the
  same quantity (corr(gap, realized_detuning) = 0.78,
  corr(gap, t_max) = 0.86, corr(gap, beat) = 0.74).
- **F7 (swing atypicality predicts) — PASS, perfectly.**
  AUC_test = 1.000 >= 0.80 (bar). Typical swing is a tight
  band (+0.139..+0.193, all 79 seeds); 15/17 failures sit
  above it (+0.195..+0.347), one amplified seed grazes the
  band edge from inside (+0.191, fit half), and one mislabel
  sits far below (-0.253,
  seed 76, diff -0.027). Swing sign does NOT separate the
  sublabels in fresh data: negative failures mostly have
  large positive swing like the amplified ones; the pilot's
  far-negative swing was the mislabel subtype, 1 of 17 here.

## Arm B — the detuning boundary (paired seeds 60-107)

| detuning | failure rate | yield | breakdown |
| --- | --- | --- | --- |
| 0.050 | 6/48 = 0.125 | 42/48 | 6 non-yield, 0 yielding failures |
| 0.075 | 0/48 = 0.000 | 48/48 | — |
| 0.100 | 7/48 = 0.146 | 48/48 | 4 negative, 3 amplified |
| 0.125 | 48/48 = 1.000 | 48/48 | 36 negative, 12 amplified |

- **F8 (detuning boundary) — PASS.** Pooled low rate
  (0.050+0.075) 0.0625 < detuning-0.10 rate 0.146 < detuning
  -0.125 rate 1.000. The boundary is sharper than the claim:
  at 0.075 the gate is clean on 48/48 (diffs
  +0.0023..+0.0088); at 0.125 EVERY seed fails (diffs
  -3.04..+2.53, gaps 1.12..1.89) — the conditional law's
  window closes between 0.10 and 0.125, into the chaos the
  v0.12.0 pilot saw at 0.15. One honest complication: the
  0.050 failures are all NON-YIELD (6/48 locked, no adjacent
  extrema by t = 1400), a failure mode v0.12.0's 12-seed
  cells did not show at w2 (12/12 yield then). Yielding
  0.050 cells are all typical (diffs +0.0013..+0.0039).
  Three of the six locked seeds (76, 78, 83) are detuning
  -0.10 failures — high-realized-detuning draws that lock at
  low nominal detuning and detonate/amplify at 0.10; the
  other three are typical at 0.10. Locking and failing are
  neighbouring regimes of the same seed heterogeneity, not
  opposites.

## Robustness (seeds 200-247, not scored, kept out of package)

Failure rate 5/48 = 0.104 (all 5 negative). Gap AUC = 1.000;
frozen threshold gap > 1.04: recall 5/5, precision 5/5
(typical gap max 1.013, failure min 1.129).
Realized-detuning AUC = 1.000, swing atypicality 1.000, beat
0.995, early_gap_max 0.986, t_max 0.953, -d_amp 0.935,
-r_min 0.921, -sharp_max 0.912, coh_max 0.423. Every scored
reading replicates on a third fresh block; across pilot +
scored + robustness (174 cells, 26 failures) the gap
threshold 1.04 has never misclassified a seed.

## Exploratory (measured, NOT scored)

- E1: the screened law. On gap <= 1.04 seeds (79/96, exactly
  the typical seeds here), rho(diff, gap) = +0.966, OLS slope
  +0.0482 — the v0.12.0 typical-seed law (rho +0.90..+0.99,
  slope 0.034..0.042) at n = 79, with the screen defined
  before the kick. The conditional law is now a screened
  law: measure the gap, and the law's domain is known in
  advance.
- E2: near-throat coherence does not predict (AUC 0.37-0.42,
  both blocks) — the bridge sites stay mutually coherent
  (~0.998+) in failing and typical seeds alike; the failure
  is misalignment magnitude, not decoherence.
- E3: every non-coherence predictor clears AUC 0.92 on the
  test half. They are one mechanism read nine ways: a
  high-realized-detuning draw runs a fast beat, arrives at
  its extrema late, and reaches the D-max kick with the
  throat misaligned past ~1.04 rad, where the extrema labels
  stop tracking alignment and the kick response leaves the
  typical band — amplified if it stays coherent, detonating
  if it does not. What separates amplified from negative
  among gap > 1.04 seeds is not in the frozen set (swing
  sign does not do it, F7 note).

## Reading

**The failure-mode seeds are predictable, perfectly at this
resolution: throat gap at the D-max kick above 1.04 rad
classifies failure with no errors on 96 scored seeds and 48
robustness seeds (AUC 1.000 both), and the seed's omega draw
alone (realized detuning, AUC 0.955-1.000) nearly decides it
before any dynamics.** The v0.12.0 conditional law becomes a
screened law (E1: rho +0.966, slope +0.048 on screened
seeds). The detuning window is bounded on both sides: clean
at 0.075, ~1-in-6 failure at 0.10, total failure at 0.125,
and a locking (non-yield) tail at 0.050. Nothing here rescues
the all-seeds law as frozen in v0.12.0 — L1/L7 stay failed;
what changed is that the condition is now measurable in
advance instead of post-hoc.

## Follow-on (not built)

Sharpest next: what separates amplified from detonating among
gap > 1.04 seeds — a second-stage classification on the
failure class itself (needs a failure-enriched design:
detuning 0.10 seeds screened by gap, or detuning ~0.11 where
the failure rate is higher). Second: the screened law as the
scored claim at other widths (does a gap screen exist at w4,
where seed 36 extended the law instead of breaking it?).
Third, carried from v0.12.0: kappa sweep at w4.
