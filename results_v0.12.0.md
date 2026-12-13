# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.12.0 — results (measured)

The gate-size law: gate difference vs throat phase gap across
seeds and widths 1/2/4/6/8, plus a detuning arm that moves the
gap at fixed width to test whether the gap explains the width-4
reversal. Measured Dec 11, 2026. Public on GitHub to
GitHub.

**Score: 6/8 claims PASS.** Tests: 109/109 (99 prior + 10 new).
Runtime 122.7 s. Prereg: `prereg_v0.12.0.md` (8 frozen bars,
written before the scored run; pilots on seeds 0-5). Scored on
FRESH seeds 36-47 (n = 12, never used by any version).
Robustness re-run on seeds 48-59, kept out of the package,
values cited below. Deterministic re-run reproduces
`results_v0.12.0.json` byte-for-byte (md5
027e2908fe1b5fa563b39a082633da60). Full numbers:
`results_v0.12.0.json`.

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. D is geometric overlap/order only. No Phi.

## System (measured)

Symmetric throat, axis 1, N = 48, kappa = 1.0, mean tone 0.5,
spread 0.05. Arm A: detuning 0.10 (the v0.10.0 protocol),
t_end = 700, widths 1/2/4/6/8. Arm B: detuning 0.050 / 0.075,
t_end = 1400, widths 2/4. Gate: noiseless equilibration to
t = 100, D smoothed (half-width 10), first local max after
t = 150, first local min after it, Delta = 0 kick at each
(injects [0, 2], +1.0 rad each), read B1 = 49, T = 20,
dt = 0.05. diff = peak_dmax - peak_dmin. gap = |dmax_throat|
(mean bridge phase difference magnitude at the D-max kick).

## Arm A — the law per width (detuning 0.10, seeds 36-47)

| width | yield | mean diff | sd diff | mean gap | Spearman rho(diff, gap) | OLS slope |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 12/12 | -0.6816 | 0.7243 | 0.795 | -0.483 | -1.539 |
| 2 | 12/12 | -0.00017 | 0.0208 | 0.820 | +0.531 | -0.135 |
| 4 | 12/12 | -0.00217 | 0.0010 | 0.416 | -0.937 | -0.0193 |
| 6 | 12/12 | -0.00025 | 0.00004 | 0.297 | -0.720 | -0.0011 |
| 8 | 12/12 | +0.000004 | 0.000003 | 0.234 | +0.308 | +0.0001 |

Mean beat by width: 0.0725 / 0.0437 / 0.0389 / 0.0348 / 0.0308.

- **L1 (the w2 gate-size law) — FAIL.** rho = +0.531 < 0.60
  (bar) and OLS slope -0.135, outside [0.03, 0.20] (bar). The
  failure is ONE seed: seed 36 (diff -0.0662, gap 1.264,
  gap_dmin 0.155 — the D extrema labels invert: the "D-max"
  kick sits at the largest throat misalignment and the "D-min"
  kick near alignment, so the protocol's peak/trough labelling
  no longer tracks throat alignment for this seed). The other
  11 seeds are tight and lawful: diffs +0.0039..+0.0086, rho
  +0.991, slope +0.0345 (inside the frozen window), Pearson
  +0.987. That exclusion is post-hoc and does NOT rescue the
  claim — L1 as frozen fails, and stays failed. What it means:
  the E1 monotonicity is real for the typical seed but the
  protocol has a failure mode (~1 seed in 12 here) where the
  first D extrema mislabel the beat phase, and a mean/slope
  law over all seeds is not robust to it.
- **L2 (the law fails at w1) — PASS.** sd(diff) ratio w1/w2 =
  0.7243 / 0.0208 = 34.8x >= 5x (bar); rho at w1 = -0.483 <
  0.60 (bar). 6/12 seeds explode (diffs -1.23..-1.52), 3 are
  small positive, signs mixed. Chaos at width 1 replicates.
- **L3 (the w4 slope reversal) — PASS, strongly.** rho =
  -0.937 <= -0.40 (bar), slope -0.0193 < 0 (bar), Pearson
  -0.981, 12/12 diffs negative (mean -0.00217). The reversed
  law at w4 is tighter than the forward law at w2: more gap,
  more negative gate, essentially monotone. (Seed 36 is also
  the w4 extreme — diff -0.00522, gap 0.564 — but there it
  extends the law instead of breaking it; excluding it, rho =
  -0.918, slope -0.0107.)
- **L4 (the w8 death) — PASS.** Mean |diff| 0.000004 <= 0.001
  (bar), max |diff| 0.000011 <= 0.002 (bar), 12/12 yield. The
  gate is dead to ~1 part in 1e5 at width 8, on 12 fresh seeds.
- **L5 (decay through w6) — PASS.** Mean diff w6 = -0.000248,
  in [-0.001, 0] (bar), |mean| 8.7x smaller than w4's. All 12
  w6 diffs negative (-0.00018..-0.00035), rho -0.720: the
  reversed gate decays smoothly 4 -> 6 -> 8, no flip back.

## Arm B — the detuning arm (gap moved at fixed width)

| cell | yield | mean diff | mean gap | Spearman rho |
| --- | --- | --- | --- | --- |
| w2 det 0.050 | 12/12 | +0.00199 | 0.405 | +0.923 |
| w2 det 0.075 | 12/12 | +0.00400 | 0.705 | +0.993 |
| w2 det 0.100 (Arm A) | 12/12 | -0.00017 | 0.820 | +0.531 |
| w4 det 0.050 | 11/12 | -0.00033 | 0.204 | -0.936 |
| w4 det 0.075 | 12/12 | -0.00152 | 0.365 | -0.895 |
| w4 det 0.100 (Arm A) | 12/12 | -0.00217 | 0.416 | -0.937 |

- **L6 (matched-gap sign split) — PASS.** Mean diff (w2, det
  0.050) = +0.00199 >= +0.0008 (bar); mean diff (w4, det
  0.075) = -0.00152 <= -0.0008 (bar); mean gaps 0.405 vs
  0.365, |difference| 0.040 <= 0.10 (bar); yield 12/12 both.
  At essentially the same throat phase gap, the gate is
  positive at width 2 and negative at width 4. **The gap does
  not explain the reversal. The width (channel structure) sets
  the sign; the gap sets the size within a width.**
- **L7 (detuning dose-response at w2) — FAIL.** Means
  +0.00199 (det 0.050) < +0.00400 (det 0.075), but det 0.100
  mean is -0.00017, not larger — seed 36's mislabelled cell
  (-0.0662) drags the mean below both lower detunings. The
  median ordering holds (+0.0017 < +0.0038 < +0.0055) and the
  11-seed mean at det 0.100 (+0.00584) completes the chain,
  but the frozen claim was on means: FAIL, stays failed.
- **L8 (detuning dose-response at w4) — PASS.** Means
  -0.00033 > -0.00152 > -0.00217, strictly decreasing with
  detuning; yield 11/12 and 12/12. At fixed width 4, a bigger
  gap makes the reversed gate bigger, dose by dose.

## Robustness (seeds 48-59, not scored, kept out of package)

Score on the same frozen bars: **5/8** (L3, L4, L5, L6, L8
pass; L1, L2, L7 fail).
- L1 fails again, harder: w2 mean diff -0.201, rho +0.483,
  slope -3.65. One seed (57) explodes at w2 (diff -2.529,
  peak_dmin 2.636 — a full w1-style detonation through the
  width-2 throat) and one (50) is amplified-positive (+0.0538,
  gap 1.112). The remaining 10 seeds: rho +0.903, slope
  +0.0418 (inside the frozen window), mean +0.00610. The
  typical-seed law replicates; the all-seeds law does not.
- L2 fails because w2's sd (0.733, explosion-driven) now
  exceeds w1's (0.575): the sd-ratio bar assumed w2 stays
  tame, and on these seeds it does not. w1 itself is as
  chaotic as ever (10/12 explode, mean -1.151).
- L3 passes (w4 rho -0.690, slope -0.0278, 12/12 negative);
  L4 passes (w8 mean |diff| ~2e-6); L5 passes (w6 mean
  -0.000265); L6 passes (w2 det 0.050 mean +0.00187 at gap
  0.403 vs w4 det 0.075 mean -0.00156 at gap 0.365); L8
  passes (-0.000322 > -0.001562 > -0.002230). L7 fails on the
  same seed-57 mean drag.
- The detuning-arm laws are the stable part of this version:
  within-cell rho at w2 det 0.050/0.075 is +0.923/+0.993
  (scored) and +0.927/+0.825 (robustness); at w4 it is
  -0.936/-0.895 (scored) and -0.335/-0.645 (robustness, the
  det 0.050 cell being the noisiest).

## Exploratory (measured, NOT scored)

- E1: the swing is a better law variable than the gap at w2.
  Spearman rho(diff, swing) = +0.979 and rho(diff, gap_dmin)
  = +1.000 on scored seeds (vs +0.531 for gap) — because the
  mislabelled seed 36 has a hugely negative swing, which the
  swing variable absorbs. At w4 the gap remains the better
  variable (rho -0.937 vs swing -0.301). A swing-based law is
  the obvious v0.13.0 candidate, but it was a diagnostic here,
  not a scored claim, and seed 57's robustness explosion
  (swing +0.236, diff -2.529) would break it too.
- E2: explosion rate at w2, detuning 0.10: 0/6 (v0.10.0
  seeds), 1/12 mislabelled (scored, seed 36, diff -0.066),
  1/12 full detonation + 1/12 amplified (robustness, seeds
  57/50). The width-2 gate is typical-seed clean with a
  heavy tail the 6-seed versions could not see. At detuning
  <= 0.075 no w2 cell in either seed block explodes (48/48
  cells small positive) — the tail is a detuning-0.10
  phenomenon in this data.
- E3: seed 36 is extreme in every cell (largest gaps, latest
  extrema, the only w4 det-0.050 non-yield in the scored
  block, beat 0.0488 at w2 vs block mean 0.0437). Seed-level
  heterogeneity (omega draw) gates which regime a seed is in,
  as with the twist bimodality (v0.11.0).

## Reading

The gate-size law, in one line: **within a width, the gate
difference is a monotone function of the throat phase gap
(positive slope at w2, negative at w4/w6, dead at w8); across
widths, the gap does not explain the sign — at matched gap the
w2 gate is positive and the w4 gate is negative (L6, both seed
blocks).** The width-4 reversal is therefore a channel-structure
effect, not a gap-size effect, and the width-8 death is a decay
through w6 (-0.00217 -> -0.00025 -> ~0), not a second flip.
What failed is the all-seeds form of the w2 law at detuning
0.10 (L1, L7, both blocks): the typical seed obeys it tightly
(rho 0.90-0.99, slope 0.034-0.042 on the non-exploding seeds),
but ~1-2 seeds in 12 mislabel or detonate, and means/OLS over
all seeds do not survive them. The honest law is conditional:
gate size tracks the gap, with a seed-level failure mode whose
rate grows with detuning.

## Follow-on (not built)

Sharpest next experiment: the conditional law — what predicts
the failure-mode seeds? Candidates: beat/gap threshold for
mislabel-vs-detonate (seed 36 beat 0.0488, seed 57 gap 1.133,
seed 50 gap 1.112 vs typical gap ~0.78), scored as a
classification claim on fresh seeds; or the swing-based law
(E1) with the explosion tail as an explicit claim. Second:
kappa sweep at w4 — if the sign is channel structure, does
coupling strength at fixed width flip it?
