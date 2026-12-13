# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.14.0 — results (measured)

Near-threshold resolution + width-4 screen: is the v0.13.0
gap screen (gap > 1.04, exact on 174 cells) a sharp boundary
or a small-sample artifact, and does a screen exist at width
4 where the gate law reverses? Measured Dec 13, 2026.
Local only — NOT pushed to GitHub.

**Score: 6/8 claims PASS** (T2, T3 FAIL — the transition is
graded, not a step; see below). Tests: 127/127 (117 prior +
10 new). Prereg: `prereg_v0.14.0.md`
(8 frozen bars, falsification criteria stated in advance;
seed 300 timing-probe disclosure in the prereg, excluded
from all blocks). Arm A: w2, detuning 0.10, fresh seeds
301-1500 (n = 1200). Arm B: w4, detuning 0.10, fresh seeds
2001-2192 (fit 2001-2096, test 2097-2192). Robustness:
w2 seeds 3001-3400, w4 seeds 4001-4096, kept out of the
package, values cited below. Deterministic re-run
reproduces `results_v0.14.0.json` byte-for-byte (md5
3ea62cb0f5849dc8e847bad35960eb40). Full numbers:
`results_v0.14.0.json`.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi.

## Arm A — near-threshold band (w2, seeds 301-1500)

214/1200 failures (rate 0.178; 84 negative, 130 amplified;
yield 1200/1200). Every seed measured; the band
[0.94, 1.16) holds 221 cells, selected on gap (pre-kick
state), so bin rates are conditional failure rates given
gap, unbiased by the selection.

| gap bin | n | failures | rate | Wilson 95% |
| --- | --- | --- | --- | --- |
| [0.94,0.96) | 1 | 0 | 0.000 | [0, 0.79] |
| [0.96,0.98) | 5 | 1 | 0.200 | [0.04, 0.62] |
| [0.98,1.00) | 14 | 0 | 0.000 | [0, 0.22] |
| [1.00,1.02) | 18 | 1 | 0.056 | [0.01, 0.26] |
| [1.02,1.04) | 16 | 9 | **0.562** | [0.33, 0.77] |
| [1.04,1.06) | 26 | 25 | 0.962 | [0.81, 0.99] |
| [1.06,1.08) | 36 | 36 | 1.000 | [0.90, 1] |
| [1.08,1.10) | 34 | 34 | 1.000 | [0.90, 1] |
| [1.10,1.12) | 28 | 28 | 1.000 | [0.88, 1] |
| [1.12,1.14) | 26 | 26 | 1.000 | [0.87, 1] |
| [1.14,1.16) | 17 | 17 | 1.000 | [0.82, 1] |

- **T1 (frozen rule survives at scale) — PASS.** Gap > 1.04,
  never re-fit: recall 203/214 = 0.949, precision
  203/204 = 0.995 (bars 0.90/0.90). But exactness is dead:
  **12 misclassifications in 1200** — 11 false negatives,
  1 false positive. Every false negative is "amplified"
  with diff just over the 0.020 label bound (0.0206..0.0243)
  at gap 0.968..1.040, nine of them in [1.02,1.04); the
  single false positive is seed 823, gap 1.0415, diff
  +0.0177 (typical). No negative (detonating) failure sits
  at or below 1.04 — negative failures span gap
  1.095..1.327. Seeds: FN 451, 457, 667, 691, 784, 799,
  1049, 1050, 1285, 1438, 1451; FP 823.
- **T2 (step across the threshold bin pair) — FAIL.**
  [1.02,1.04) rate 0.562 > 0.10 bar; [1.04,1.06) rate
  0.962 clears its 0.90 bar. The step is not at 1.04.
- **T3 (no graded bin) — FAIL.** Two n >= 5 bins have rates
  in (0.10, 0.90): [0.96,0.98) at 0.200 (1/5, the seed-1438
  amplified outlier at gap 0.968) and [1.02,1.04) at 0.562
  (9/16). Empirical transition width by the frozen
  definition: **0.08** (lowest >0.10 bin [0.96,0.98) to
  highest <0.90 bin [1.02,1.04)); excluding the single
  low-gap outlier bin, the transition proper is one bin
  wide, [1.02,1.04), with rate ~0.56 — 1.04 is the upper
  edge of the transition, not its centre. The v0.13.0
  empty interval (1.021, 1.043) was small-sample sparsity:
  at n = 1200 the interval fills with a graded mix.
- **T4 (screen beats null decisively) — PASS.** AUC(gap) =
  0.9996, AUPRC = 0.9984 (prevalence 0.178); label-shuffled
  null (200 permutations): AUC 0.499, AUPRC 0.182. As a
  ranking screen gap is near-perfect; it is the binary
  1.04 cut that is approximate, and only on the amplified
  side. Screened law on gap <= 1.04 (n = 996):
  rho(diff, gap) = +0.972.

Reading of the graded bin: the amplified label is diff >
0.020, and diff grows with gap through the band, so the
[1.02,1.04) bin straddles the label bound — seeds there
split by their individual diff scatter. The detonating
(negative) failure mode, by contrast, still shows a clean
gap floor: none below 1.095 in 1200 seeds. Two failure
modes, two boundary characters: amplified = graded label
crossing near gap ~1.03; negative = sharp onset above
~1.09. That decomposition is exploratory (not a frozen
claim) and is the sharpest follow-on this version produces.

## Arm B — width-4 screen (seeds 2001-2192)

Yield 192/192. Diffs -0.580..-0.0013, gaps 0.357..0.562 —
the w4 gap scale sits far below 1.04; the constant does not
transfer across widths. Law rho(diff, gap) = -0.803.

- **T5 (no w4 failure class) — PASS as frozen, with a
  discovery inside it.** Failure-analog rate 4/192 = 0.021
  <= 0.05 bar. But the four cells exist: seeds 2048, 2054,
  2089, 2158, diffs -0.021, -0.580, -0.500, -0.467, gaps
  0.517..0.524. Width 4 has a rare detonation tail at high
  gap that the 12-seed v0.12.0 pilot could not see. "No
  failure class at w4" is false as a categorical statement;
  the rate is ~2%, an order below w2's 18%.
- **T6 (w4 atypicality is gap-screenable) — PASS.** Test
  AUC(gap -> atypical, diff <= -0.004) = 0.995 >= 0.85 bar
  (10 atypical / 96 test; fit AUC 1.000, 14/96).
- **T7 (w4 threshold transfers) — PASS.** Fit-estimated
  threshold 0.5088; test recall 8/10 = 0.80, precision
  8/9 = 0.889 (bars 0.50/0.50).
- **T8 (w4 screen beats null) — PASS.** Test AUPRC 0.967
  vs prevalence 0.104 (null AUPRC 0.144, null AUC 0.498);
  AUC - null = 0.498 >= 0.25 bar.

The screen concept transfers to w4 on its own gap scale
(threshold ~0.51, not 1.04), and the atypical class it
screens includes the detonation tail — all four
failure-analog cells are atypical with gap > 0.51.

## Robustness (kept out of package)

Same score, same two FAILs: 6/8. Arm A (400 seeds):
61 failures (0.153), rule recall 56/61 = 0.918, precision
1.000, 5 misclassifications (all amplified FN, gap
1.022..1.032, diff 0.0205..0.0217), AUC 1.000, AUPRC
1.000, bin [1.02,1.04) rate 5/6 = 0.833, transition width
0.02 by the frozen definition (no low-gap outlier bin this
block). Arm B (96 seeds): failure-analog 3/96 = 0.031,
fit threshold 0.5042, test AUC 0.993, AUPRC 0.962, recall
and precision 6/7. Every reading replicates, including
the graded bin and the w4 detonation tail.

## Exploratory (measured, NOT scored)

- E1: sublabel boundary split (above): negative failures
  gap >= 1.095 (84/84 scored, and none below 1.04 in
  robustness either); amplified failures gap 0.968..1.119,
  overlapping typicals (gap up to 1.0415) only in
  [0.97, 1.04]. A two-threshold screen (amplified-risk
  from ~1.02, detonation-risk from ~1.09) is suggested by
  the data but was not frozen; it needs its own version.
- E2: realized-detuning AUC: Arm A 0.954, Arm B (atypical)
  0.974 — the omega draw still nearly decides both arms.
- E3: gap distribution sparsity below the band persists at
  scale: [0.94,1.00) holds 20/1200 cells (1.7%) while
  [1.04,1.16) holds 167 (13.9%) — the gap density dips
  just below the transition.
- E4: across v0.13.0 + v0.14.0 scored + robustness, the
  1.04 rule has now misclassified 17 seeds in 1774 cells
  (all amplified-side); the exactness claim of v0.13.0 is
  superseded by this version's graded-transition reading.
  The rule was not re-fit; 1.04 stands as the frozen cut
  with measured recall 0.949 / precision 0.995 at scale.

## Reading

**The external review was right to push: 1.04 is not a sharp
boundary. At 1200 fresh seeds the transition is graded over
[1.02, 1.04) (rate 0.56), the frozen rule misclassifies 12
seeds — all on the amplified label edge — and T2/T3 fail as
frozen. What survives is stronger in a different shape:
gap as a ranking screen is near-perfect (AUC 0.9996, AUPRC
0.998 vs null 0.50/0.18), the detonating mode keeps a clean
gap floor (~1.09), and width 4 has its own screen
(threshold ~0.51, test AUC 0.995) plus a rare detonation
tail (4/192) the pilot could not see.** The screen concept
transfers across widths; the constant does not. Bars were
not moved; the FAILs stay in the record.

## Follow-on (not built)

Sharpest: freeze the two-threshold / sublabel-split screen
(E1) on fresh seeds — amplified-risk onset ~1.02 vs
detonation floor ~1.09 — and the w4 detonation tail as its
own rate-vs-gap curve (needs a failure-enriched w4 design,
e.g. higher detuning). Second: detuning-dependence of the
transition location. Carried: kappa sweep at w4;
second-stage classification within the w2 failure class.
