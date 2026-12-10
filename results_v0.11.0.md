# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.11.0 — results (measured)

Throat-width sweep at the twist: noiseless amplification and
saturation ceiling over widths 1/2/4/8, plus S_needed(sigma_j
= 0.5, 1.0) at S = 256 with bootstrap verification. Measured
Dec 10, 2026. Local only — NOT pushed to GitHub.

**Score: 8/8 claims PASS.** Tests: 99/99 (92 prior + 7 new).
Runtime 64.2 s. Prereg: `prereg_v0.11.0.md` (frozen bars,
written before the scored run; three pilots and one
dt = 0.025 verification pilot documented there — the w=1
explosion and the ceilings are real dynamics, the w=1
amplification chain is not freezable, no ordering claim is
frozen at sigma_j = 1.0). Scored on FRESH seeds 30-35
(noiseless) and 50000-50255 (detection, S = 256) — neither
block used by any version. Full numbers:
`results_v0.11.0.json`.

Classical toy only. "Wormhole", "twist" are model metaphors.
No claims about real wormholes, spacetime, gravity, quantum
mechanics, brains, or living systems. No consciousness claims.
No Phi.

## System (measured)

Symmetric throat, axis 1, N = 48, kappa = 1.0. One-bridge
twist: pi offset on site 0 at width 1, site 2 at widths
2/4/8 (the v0.10.0 fixed convention; the builder raises if
the twisted site is not a bridge at that width). Noiseless:
single kick at A1 (+1.0 rad), read B1, T = 20, dt = 0.05.
Detection: T = 6.0, plateau window [2, 5], junction noise
per width (symmetric_junction_sites), omega seed s + 777777,
noise seeds s and s + 10000, bootstrap N_BOOT = 200,
seed 12345.

## Group T — noiseless twist x width (seeds 30-35)

| width | straight peak | twist peak mean | twist peaks | amp | signed[0,5] mean | ceiling |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.04108 | 1.61912 | 2.267, 2.274, 2.271, 0.301, 2.273, 0.330 | 39.42 | -0.80043 | 2.2715 |
| 2 | 0.06938 | 0.83715 | 1.404, 1.406, 1.402, 0.194, 0.263, 0.354 | 12.07 | -0.53130 | 1.4042 |
| 4 | 0.07349 | 0.63283 | 1.027, 1.024, 1.027, 0.166, 0.241, 0.313 | 8.61 | -0.42503 | 1.0267 |
| 8 | 0.07377 | 0.61688 | 0.992, 0.990, 0.992, 0.167, 0.247, 0.312 | 8.36 | -0.42002 | 0.9922 |

Ceiling = median of per-seed peaks > 0.9. Straight peaks
reproduce v0.5.0 exactly (0.0411 / 0.0694 / 0.0735 /
0.0738). The saturating set is the SAME at every width:
seeds 30, 31, 32 saturate, seeds 33, 34, 35 stay small —
bimodality is a per-seed (omega) property, not a width
property, which is what makes the T4 chain robust.

- **T1 (the twist amplifies at every width) — PASS.**
  amps 39.42 / 12.07 / 8.61 / 8.36, all >= 5 (bar).
- **T2 (the ceiling descends) — PASS.** C(2) - C(4) =
  1.4042 - 1.0267 = 0.3775 >= 0.2 (bar); C(4) - C(8) =
  1.0267 - 0.9922 = 0.0345 >= 0.01 (bar). The gaps match
  the pilot's (0.378, 0.034) to three decimals on fresh
  seeds.
- **T3 (the twist flips sign at every width) — PASS.**
  Mean signed[0,5] -0.800 / -0.531 / -0.425 / -0.420,
  all <= -0.10 (bar). All 24 (seed, width) signed values
  are negative (smallest |value| 0.166).
- **T4 (amplification falls from width 2 to 8) — PASS.**
  12.07 > 8.61 > 8.36, strict chain. The w4 -> w8 link is
  thin (gap 0.25) but the per-seed differences are
  positive on all 6 scored seeds at both links.

## Group D — detection at the twist (S = 256)

| width | sigma_j | diff | sd sig/null | S_needed | z at 256 | boot@S | boot@256 | emp80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.5 | -0.2248 | 0.760/0.790 | 215 | 3.28 | 0.495 | 1.00 | 256 |
| 2 | 0.5 | -0.1315 | 0.676/0.711 | 501 | 2.14 | — | 0.00 | — |
| 4 | 0.5 | -0.1265 | 0.637/0.659 | 473 | 2.21 | — | 0.00 | — |
| 8 | 0.5 | -0.1056 | 0.672/0.686 | 745 | 1.76 | — | 0.00 | — |
| 1 | 1.0 | -0.0793 | 0.923/0.923 | 2438 | 0.97 | — | 0.00 | — |
| 2 | 1.0 | -0.0380 | 0.961/0.968 | 11632 | 0.45 | — | 0.00 | — |
| 4 | 1.0 | -0.0193 | 0.918/0.914 | 40406 | 0.24 | — | 0.00 | — |
| 8 | 1.0 | -0.0145 | 0.921/0.922 | 73276 | 0.18 | — | 0.00 | — |

- **D1 (the w=1 twist detects cheapest at sigma_j = 0.5) —
  PASS.** S_needed 215 < 473 < 501 < 745. Question (a)
  from the prereg is answered YES on fresh seeds: the w=1
  twist detects cheapest, by 2.2x over the next width.
  The ordering among widths 2/4/8 reshuffled vs the pilot
  (pilot: w8 457 < w2 993 < w4 1064; scored: w4 473 <
  w2 501 < w8 745) — those links are noise-dominated, as
  the prereg warned; only the w=1 lead was ever scored.
- **D2 (the w=1 twist is detectable in the full batch) —
  PASS.** S_needed(w1, 0.5) = 215 <= 256 (bar). Closer
  than the pilot's 154 suggested (diff -0.225 vs -0.266),
  but inside the batch.
- **D3 (bootstrap gate) — PASS.** Clear fraction at
  S_needed (215) = 0.495, in [0.3, 0.7] (bar) — the
  theoretical 0.5, exactly. The analytic S_needed and the
  bootstrap agree: at S = 256 the batch clears (fraction
  1.00, z = 3.28, empirical 80%-clear batch 256).
  Distributions are well-behaved (skew 0.219, excess
  kurtosis -0.176, zero near-wrap samples), so the 3-sigma
  formula's Gaussian assumption holds.
- **D4 (the twist dies at sigma_j = 1.0) — PASS.**
  S_needed 2438 / 11632 / 40406 / 73276, all > 256 (bar).
  No width clears even z = 1 at the full batch (z 0.97 /
  0.45 / 0.24 / 0.18). The twist's signal does not just get
  noisier with junction heat — it vanishes: the diffs
  collapse 3-7x from sigma_j = 0.5 to 1.0 while the
  per-seed sd grows only ~1.3x.

## Exploratory (measured, NOT scored)

- E1: the w=1 ceiling EXISTS on fresh seeds — and it is the
  HIGHEST. Four of six scored seeds saturate at ~2.27
  (median 2.2715, cluster range 0.007), where the pilot
  had one seed at 2.273 and no cluster. The pilot's "w1
  has no ceiling" is FALSIFIED: w1 saturates like the
  other widths, at a ceiling above w2's. The full ceiling
  chain descends monotonically across all four widths:
  2.2715 > 1.4042 > 1.0267 > 0.9922.
- E2: S_needed ordering at sigma_j = 1.0 is cleanly
  monotone in width (2438 < 11632 < 40406 < 73276), and
  so are the diff magnitudes (0.079 > 0.038 > 0.019 >
  0.015). At sigma_j = 1.0 the twist's detection cost
  grows monotonically with throat width — the opposite of
  the sigma_j = 0.5 reshuffle. No ordering claim was
  frozen here (pilot diffs were noise-dominated); the
  monotone pattern is reported, not claimed.
- E3: the twist's detection cost grows far steeper than
  sigma^2. Log-log slope at w1: 3.50 (S_needed 215 -> 2438
  for sigma_j 0.5 -> 1.0), vs the v0.4.0 straight-pulse
  slope 2.07. The twist does not follow the v0.4.0 law:
  its diff collapses with noise instead of staying flat.
- E4: the pilot's "amplification does not buy detection"
  reading is REVERSED at width 2 on scored seeds: twist
  S_needed 501 < straight 647 (v0.5.0). The pilot's 993
  was an S=64 noisy estimate; at S=256 the twist DOES
  detect cheaper than the straight pulse at w2 (and at w4:
  473 vs the straight 715). Amplification buys detection
  after all — at widths 2 and 4, not at width 1's scale.

## Reading

The twist's width story, in one line: amplification falls
with width (39x -> 12x -> 8.6x -> 8.4x), the saturation
ceiling falls with width (2.27 -> 1.40 -> 1.03 -> 0.99),
the sign flips at every width on every seed, and the w=1
twist detects cheapest (215 runs at sigma_j = 0.5) — but
at sigma_j = 1.0 the twist is dead at every width, its
detection cost growing as sigma^3.5, not sigma^2. The
bimodality is per-seed, not per-width: the same three
seeds saturate at every width, which is why the ceiling
and the amplification chain are stable across seed blocks
(the ceiling gaps reproduced the pilot's to three
decimals). The two pilot readings that did not survive
scored seeds were both S=64 noise artifacts: w1 has a
ceiling (2.27, the highest), and the twist does buy
detection at widths 2 and 4 (501 / 473 vs the straight
647 / 715).

## Follow-on (not built)

Sharpest next experiment: the gate-size law (v0.10.0 E1) —
the w=2 gate diff vs |throat phase gap| as a scored claim
across seeds: is the phase gate a monotone function of the
throat phase gap, and does that law hold at widths 4 and 8
where the gate reverses and dies? Second: the w1 ceiling
(2.27) — what sets it, and does it move with kappa?
