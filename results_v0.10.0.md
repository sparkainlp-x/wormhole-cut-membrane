# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.10.0 — results (measured)

Phase at the throat: the phase gate x width 1/2/4/8, and the
sustained drive's phase (Delta) on the crystal. Measured
Dec 10, 2026. Local only — NOT pushed to GitHub.

**Score: 9/9 claims PASS.** Tests: 92/92 (84 prior + 8 new).
Runtime 41.3 s. Prereg: `prereg_v0.10.0.md` (full analysis +
ranking + pilot evidence + re-ranking + 9 frozen bars, written
before the scored run; pilots on seeds 0-2, verification
pilots on dt = 0.025 and t_end = 700). Scored on FRESH seeds
20-25 (never used by any version). Full numbers:
`results_v0.10.0.json`.

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units (rad/time) -- NOT real acoustic
sound. "Crystallization" = order formation in the Kuramoto
graph -- NOT real crystal growth. "Phase gate" = the kick's
transmission depending on the beat phase at launch. No claims
about real hearing, real brains, healing, consciousness, or
self-awareness. D is geometric overlap. No Phi.

## System (measured)

Symmetric throat, axis 1, N = 48, kappa = 1.0. Detuned
omegas: ring A ~ U(0.50, 0.60), ring B ~ U(0.40, 0.50)
(detuning 0.10 nominal). Gate: noiseless equilibration to
t = 100, run to t_end = 700 (uniform — the longer window is
necessary at width 8, where the beat is slowest; it cannot
change width 2's first-max/first-min), D smoothed
(half-width 10); first local max after t = 150, first local
min after it; Delta = 0 kick (injects [0, 2], +1.0 rad each),
read B1 = 49, T = 20, dt = 0.05. Thermal crystal: random
init, noise sigma = 0.5, dt = 0.1, T = 400, tail [100, 400];
dual drive at the bee bridge sites A0/A2, w = per-seed beat
(width 2), Delta = 0 or pi, A = 0.25 / 0.5 / 1.0.

## Group G — the phase gate x width

| seed | beat w1 | beat w2 | beat w4 | beat w8 | diff w1 | diff w2 | diff w4 | diff w8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20 | 0.0761 | 0.0433 | 0.0383 | 0.0301 | -0.42976 | +0.00641 | -0.00251 | +0.00000 |
| 21 | 0.0669 | 0.0404 | 0.0358 | 0.0283 | -1.49174 | +0.00622 | -0.00161 | +0.00001 |
| 22 | 0.0741 | 0.0468 | 0.0420 | 0.0338 | +0.02648 | +0.01759 | -0.00260 | +0.00001 |
| 23 | 0.0638 | 0.0380 | 0.0338 | 0.0268 | -1.20336 | +0.00761 | -0.00134 | +0.00002 |
| 24 | 0.0753 | 0.0464 | 0.0414 | 0.0330 | -1.27928 | +0.03746 | -0.00186 | +0.00000 |
| 25 | 0.0719 | 0.0415 | 0.0367 | 0.0288 | -0.02594 | +0.01055 | -0.00222 | +0.00001 |
| mean | 0.0713 | 0.0427 | 0.0380 | 0.0302 | -0.73393 | +0.01431 | -0.00202 | +0.00001 |
| sd | — | — | — | — | 0.67291 | 0.01211 | 0.00050 | 0.00001 |

Throat phase difference at the D-max kicks (mean |.|):
w2 0.898, w8 0.235. All 6 seeds yield adjacent extrema at
every width (24/24).

- **G1 (the gate is chaotic at width 1) — PASS.** sd of the
  per-seed diffs at w=1 is 0.67291 vs 0.01211 at w=2, ratio
  55.6x >= 5x (bar); signs mixed (+ / -). Three of six
  scored seeds EXPLODE (diffs -1.20 to -1.49, signed,
  flipped — the D-min kick transmits amplified and
  sign-flipped through the single bridge); one is moderate
  (-0.43); two are small (+0.026, -0.026). The pilot's
  single explosion (1/3 seeds) was not a fluke: the rate is
  3/6 on fresh seeds, and the dt = 0.025 verification had
  already shown it is real dynamics, not an Euler artifact.
- **G2 (the gate replicates at width 2) — PASS.** Mean diff
  +0.01431 >= +0.003 (bar), 6/6 positive. It is TWICE the
  v0.9.0 scored mean (+0.0071 on seeds 10-15): seed 24
  alone gives +0.03746 (ratio 1.494). The gate is bigger on
  fresh seeds, not smaller.
- **G3 (the gate reverses at width 4) — PASS.** Mean diff
  -0.00202 <= -0.001 (bar), 6/6 negative, sd 0.00050 — the
  tightest effect in the arc. The reversal the pilots found
  on 3 seeds holds on 6 fresh ones.
- **G4 (the gate dies at width 8) — PASS.** Mean |diff|
  0.00001 <= 0.001 (bar), 6/6 seeds yield. The kick
  transmits identically (peaks ~0.1514) regardless of beat
  phase: the gate is dead to 1 part in 1e5.
- **G5 (mechanism — the throat locks as it widens) — PASS.**
  Mean beat w8 0.0302 <= w2 0.0427 - 0.005 (gap 0.0126);
  mean |throat diff| at D-max w8 0.235 <= w2 0.898 - 0.2
  (gap 0.663). Stronger coupling drags the rings together
  and the throat phase gap collapses — and the gate goes
  with it.

## Group C — the sustained drive's phase on the crystal

| seed | nodrive near | d0 A0.25 near gain | d0 A0.50 near / far gain | dpi A0.50 near gain | d0 A1.00 near / far gain | dpi A1.00 near gain |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | 0.3725 | -0.0006 | +0.0164 / -0.0128 | -0.0043 | +0.0777 / -0.0055 | -0.0365 |
| 21 | 0.3797 | +0.0209 | +0.0443 / +0.0058 | -0.0072 | +0.0502 / +0.0181 | -0.0465 |
| 22 | 0.3129 | +0.0031 | +0.0485 / +0.0125 | -0.0290 | +0.0886 / +0.0229 | +0.0233 |
| 23 | 0.3239 | +0.0461 | +0.0569 / +0.0067 | -0.0155 | +0.1002 / +0.0285 | +0.0210 |
| 24 | 0.3023 | +0.0148 | +0.0552 / +0.0044 | +0.0055 | +0.1190 / +0.0176 | +0.0497 |
| 25 | 0.3392 | +0.0353 | +0.0559 / -0.0020 | -0.0033 | +0.0858 / +0.0022 | +0.0321 |
| mean | 0.3384 | +0.0199 | +0.0462 / +0.0024 | -0.0090 | +0.0869 / +0.0140 | +0.0072 |

- **C1 (Delta = 0 heals at A = 0.5) — PASS.** Mean near gain
  +0.0462 >= +0.02 (bar). All six seeds positive (min
  +0.0164). Between the pilot (+0.027 on seeds 0-2) and
  v0.9.0 (+0.052 on seeds 10-15).
- **C2 (Delta = pi anti-heals at A = 0.5) — PASS, thinner
  than the pilot.** Mean near gain -0.0090 <= -0.005 (bar),
  5/6 seeds negative; seed 24 is positive (+0.0055). The
  pilot mean was -0.018 on seeds 0-2 — the anti-healing is
  real on average but noisier across seed blocks than the
  healing.
- **C3 (the phase flips the crystal response) — PASS.**
  Mean near gain (Delta = 0) minus (Delta = pi) at A = 0.5
  is +0.0552 >= +0.02 (bar).
- **C4 (dose grows, localization holds at A = 1.0) —
  PASS.** Mean near gain +0.0869 >= +0.05 (bar); mean far
  gain +0.0140 <= +0.025 (bar). The dose curve is monotone
  (+0.020 -> +0.046 -> +0.087 for A = 0.25 / 0.5 / 1.0),
  roughly linear on fresh seeds — the pilot's superlinearity
  softened. No sweet spot: healing keeps growing with
  amplitude, and the far region stays ~6x behind.

## Exploratory (measured, NOT scored)

- E1: the w=2 gate size tracks the throat phase gap. Per-seed
  (|throat_dmax|, diff): (0.843, +0.0064), (0.790, +0.0062),
  (1.007, +0.0176), (0.799, +0.0076), (1.084, +0.0375),
  (0.866, +0.0106) — essentially monotone: the more
  misaligned the throat at the D-max kick, the bigger the
  gate. The gate is a function of the throat phase gap, not
  just of the beat phase.
- E2: the Delta = pi anti-healing washes out at A = 1.0
  (near gains -0.037, -0.047, +0.023, +0.021, +0.050,
  +0.032; mean +0.0072, 3/3 split). At moderate amplitude
  the anti-phase drive reliably harms the throat order; at
  high amplitude its effect becomes seed-chaotic. The
  anti-healing is a moderate-amplitude phenomenon.
- E3: seed 20's far region goes NEGATIVE under the Delta = 0
  drive at A = 0.5 (-0.0128) and A = 1.0 (-0.0055) while its
  near region heals — the only seed where the drive hurts
  far order. Seed-level heterogeneity, not scored.
- E4: w=1 gate kick times: D-max at t = 150-182, D-min at
  t = 184-231 — the explosions happen at the first trough
  after the first peak, i.e. the protocol's earliest
  trough, not a late-window artifact.

## Reading

Phase at the throat, in one line: the kick's arrival phase
gates transmission, and the gate's sign and size are
functions of throat width; the drive's relative phase gates
crystallization, and its sign flips with Delta. Width 1 is
chaos (3/6 seeds detonate to -1.2..-1.5 through a single
bridge); width 2 is the gate (+0.0143, twice v0.9.0's mean,
tracking the throat phase gap); width 4 reverses it
(-0.0020, 6/6 negative, the tightest effect in the arc);
width 8 kills it (1e-5, exact). The mechanism is locking:
the beat shrinks 0.043 -> 0.030 and the throat phase gap
collapses 0.90 -> 0.24 as the throat widens. On the crystal,
the transient kick's phase-blindness (v0.6.0 C1) does NOT
extend to the persistent drive: Delta = 0 heals (+0.046 at
A = 0.5, +0.087 at A = 1.0, monotone, no sweet spot) while
Delta = pi anti-heals (-0.009 at A = 0.5, 5/6 negative) —
but the anti-healing is noisier than the healing and washes
out at A = 1.0. Transient vs persistent is the distinction.

## Follow-on (not built)

Sharpest next experiment: v0.11.0, the throat-width sweep
at the twist — noiseless amplification and saturation
ceiling over widths 1/2/4/8 (one-bridge twist, site 2 at
widths 2/4/8, site 0 at width 1 — the pilot bug is fixed),
S_needed(sigma_j = 0.5, 1.0) at S = 256 with bootstrap
verification, testing whether the w=1 twist really detects
cheapest (pilot 154 vs 993 / 1064 / 457 at S = 64) and
whether the saturation ceiling's 1.405 -> 1.027 -> 0.992
descent is real. Second: the gate-size law — E1's
monotone gate-vs-throat-gap relation as a scored claim
(gate diff vs |throat_dmax| across seeds at width 2).
