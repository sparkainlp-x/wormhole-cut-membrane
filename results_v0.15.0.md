# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.15.0 — results (measured)

Detonation floor + second-stage classification: v0.14.0's
exploratory sublabel split (amplified = graded label
crossing near gap ~1.03, detonating = clean floor ~1.09)
frozen and tested on a large fresh ensemble. Measured
Dec 13, 2026. Local only — NOT pushed to GitHub.

**Score: 7/8 claims PASS** (S1 FAIL — the detonation floor
is not clean; see below). Tests: 134/134 (127 prior + 7
new). Prereg: `prereg_v0.15.0.md` (8 frozen bars,
falsification criteria stated in advance; pilot = v0.14.0
Arm A cells plus deterministic predictor recomputation on
its 203 failure-class seeds; timing probe seed 999001
disclosed and excluded). Scored: w2, detuning 0.10, fresh
seeds 5001-7000 (n = 2000; second-stage fit 5001-6000,
test 6001-7000). Robustness: seeds 7001-7800 (n = 800),
kept out of the package, values cited below. Deterministic
re-run reproduces `results_v0.15.0.json` byte-for-byte
(md5 6cdebfb9091736eb54ea1b17a80e17e6). Full numbers:
`results_v0.15.0.json`.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi.

## Ensemble

354/2000 failures (rate 0.177; 161 negative, 193
amplified; yield 2000/2000). Failure class (gap > 1.04
and failure): 328 cells — fit 166 (79 negative), test 162
(79 negative, prevalence 0.488).

## Detonation floor and dominance

- **S1 (detonation floor) — FAIL as frozen.** Five
  detonations sit below the frozen 1.09 bound among 1789
  cells there (rate 0.0028): seed 5247 (gap 1.066, diff
  -0.814), 5616 (1.051, -0.732), 6479 (0.978, -0.050),
  6830 (1.020, -0.682), 6996 (1.028, -0.382). Minimum
  negative gap 0.978. Four of the five are deep
  detonations, not label-edge crossings. The pilot's
  0/1073 below 1.09 was small-sample luck at a true rate
  of ~0.3%: the floor is a steep rate gradient, not a
  wall. The bound was not re-fit.
- **S2 (detonation dominance above 1.12) — PASS.**
  151/156 = 0.968 detonating at gap >= 1.12 (bar 0.90).
  Detonation rate by 0.02 bin: [1.04,1.06) 1/41 = 0.024,
  [1.06,1.08) 1/50 = 0.020, [1.08,1.10) 0/51,
  [1.10,1.12) 5/33 = 0.152, [1.12,1.14) 39/44 = 0.886,
  [1.14,1.32) 112/112 = 1.000. The onset near 1.11-1.12
  is sharp; the sub-1.09 tail is rare but real.

## Second stage (amplified vs detonating, test half)

- **S3 (gap separates the modes) — PASS.** Test AUC(gap)
  = 0.9976, AUPRC 0.9974 (prevalence 0.488; shuffled null
  AUC 0.503, AUPRC 0.505). Fit AUC 0.9786. Exploratory
  fit-half Youden threshold 1.1237 transfers: test recall
  73/79 = 0.924, precision 73/74 = 0.986.
- **S4 (swing separates) — PASS.** Test AUC 0.9686
  (bar 0.80; pilot 0.911, fit 0.9467).
- **S5 (realized detuning) — PASS.** Test AUC 0.8296
  (bar 0.65; pilot 0.777, fit 0.8400).
- **S6 (coherence does not separate) — PASS as frozen.**
  Test AUC(-coh_max) = 0.5147, inside [0.35, 0.65]
  (fit 0.6178). See robustness: this null is the least
  stable reading in the version.

Exploratory test AUCs: gap_dmin 0.9809, early_gap_max
0.9160, beat 0.5942. Gap remains the separating variable;
everything else is a correlated shadow of the same
misalignment, as in v0.13.0.

## Amplified boundary shape

- **S7 (midpoint) — PASS.** Logistic P(failure | gap) on
  [0.98, 1.08) (n = 171, 115 failures): midpoint 1.0264,
  bootstrap 95% CI [1.0228, 1.0306] (bar [1.015, 1.045];
  pilot 1.0284).
- **S8 (width) — PASS.** 10-90% width 0.0259, CI
  [0.0171, 0.0325] (bar <= 0.045; pilot 0.0216). Slope
  169.8.

Fine bins (0.01) failure rate: [1.00,1.01) 0/12,
[1.01,1.02) 3/17 = 0.176, [1.02,1.03) 6/14 = 0.429,
[1.03,1.04) 16/21 = 0.762, [1.04,1.05) 14/15 = 0.933,
[1.05,1.06) 26/26 = 1.000 — a graded logistic rise over
~0.03 of gap, midpoint just below the frozen 1.04 cut.
Exploratory detonation logistic on [1.04, 1.20):
midpoint 1.1184, width 0.0310. Screened law on
gap <= 1.04 (n = 1669): rho(diff, gap) = +0.956.

## Robustness (kept out of package)

6/8 — S1 and S6 fail. 132/800 failures (48 negative, 84
amplified). One detonation below 1.09 (seed 7514, gap
1.081, diff -0.015 — a shallow one this block); minimum
negative gap 1.081. Dominance 41/43 = 0.953. Second-stage
test (n = 66, 24 negative): gap AUC 0.9534, swing 0.9147,
realized detuning 0.9613, -coh_max 0.7302 — outside the
frozen [0.35, 0.65] null band, so S6 fails here; with
fit-half scored AUC 0.6178 and pilot 0.556, coherence
separation is inconsistent across blocks and the null
reading is not robust. Amplified midpoint 1.0251 (CI
[1.0193, 1.0304]), width 0.0230. Every other reading
replicates, including the sub-floor detonation tail.

## Reading

**The two-mode decomposition survives; the clean floor
does not — 7/8, S1 FAIL as frozen. Within the failure
class, gap separates amplified from detonating almost
perfectly out-of-sample (test AUC 0.9976, AUPRC 0.997 vs
null 0.50/0.51), swing and realized detuning separate
weaker, coherence does not (scored block). The amplified
boundary is a logistic rise of width ~0.026 centred at
1.026, just below the frozen 1.04 cut. But detonations
are not floored at 1.09: 5/1789 cells below the bound
detonate, four of them deeply, and robustness adds a
sixth. What replaces the floor is a rate law: detonation
~0.3% below 1.09, ~15% at [1.10,1.12), 89% at
[1.12,1.14), 100% above 1.14, dominance 0.968 above
1.12.** Bars were not moved; the FAIL stays in the record.

## Follow-on (not built)

Sharpest: the sub-floor detonation tail as its own
population — what distinguishes the ~0.3% of low-gap seeds
that detonate (predictors beyond gap, e.g. swing /
early_gap_max at fixed gap)? Second: detuning-dependence
of the three gap scales (1.026 midpoint, ~1.11 detonation
onset, 1.12 dominance). Carried: kappa sweep at w4; w4
detonation tail rate curve.
