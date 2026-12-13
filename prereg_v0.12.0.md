# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.12.0 — preregistration: the gate-size law

Jean's directive: "Do all logic for maximum scientific outcomes."
This version is the named sharpest follow-on from v0.10.0 E1 and
v0.11.0: the gate-size law — the phase-gate difference as a
function of the throat phase gap, scored across seeds and widths,
including whether the gap explains the width-4 reversal and the
width-8 death.

Classical toy only. "Wormhole", "throat", "phase gate" are model
metaphors. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. No consciousness
claims. No Phi. D is geometric overlap/order only.

## Definitions (operational, frozen)

System: symmetric throat, axis 1, N = 48, kappa = 1.0. Detuned
omegas ring A ~ U(wA-0.05, wA+0.05), ring B ~ U(wB-0.05,
wB+0.05), mean tone 0.5, detuning = wA - wB. The v0.10.0
protocol is detuning 0.10 (wA = 0.55, wB = 0.45).

Gate difference (v0.10.0 operational definition, reused exactly):
noiseless equilibration to t = 100, run to t_end with snapshots
every 1.0; D series smoothed (half-width 10); first local max
after t = 150 (beat peak phase), first local min after it (beat
trough phase); Delta = 0 kick at each (injects [0, 2], +1.0 rad
each), read B1 = 49, T = 20, dt = 0.05.
diff = peak_dmax - peak_dmin (peak = max |deviation| at read).

Throat phase gap: gap = |dmax_throat|, where dmax_throat is the
mean over the width's bridge sites of wrap(theta_B - theta_A) at
the D-max kick state (the v0.10.0 E1 quantity). The D-min gap
|dmin_throat| and the swing |dmin_throat| - |dmax_throat| are
recorded and reported as diagnostics, not scored.

Widths: 1, 2, 4, 6, 8. Width 6 (first three mirror pairs,
sites [0, 2, 47, 3, 46, 4]) is new in this version; the
generalized builder in gate_law.py must reproduce
phase.gate_width exactly at widths 1/2/4/8 (test-enforced).

## What v0.10.0 measured (the numbers every bar derives from)

Scored seeds 20-25, detuning 0.10, t_end = 700 (results_v0.10.0.json,
recomputed for this prereg):
- w2: diffs +0.0062..+0.0375 (mean +0.01431), gaps 0.790..1.084
  (mean 0.898). Pearson r(diff, gap) = 0.930, Spearman rho =
  0.943, OLS slope +0.0937, intercept -0.0698, zero-crossing
  gap 0.745. Leave-one-out slopes 0.052..0.109 (all positive).
- w4: diffs -0.0026..-0.0013 (mean -0.00202, 6/6 negative),
  gaps 0.405..0.491 (mean 0.429). Pearson -0.790, Spearman
  -0.714, OLS slope -0.0119, intercept +0.0031. Leave-one-out
  slopes all negative (-0.0097..-0.0257).
- w8: diffs 0..+0.00002 (mean |diff| 0.00001, 6/6 yield),
  gaps 0.219..0.249 (mean 0.235). Slope -0.0002 (noise on a
  dead effect).
- w1: diffs -1.49..+0.026 (sd 0.673, mixed signs, 3/6 explode),
  gaps 0.627..0.998. Spearman rho(diff, gap) = +0.086 — no law.
- Beat shrinks with width (0.071 / 0.043 / 0.038 / 0.030 at
  w1/2/4/8); gap shrinks with width (0.85 / 0.90 / 0.43 / 0.24
  mean |dmax_throat|; w1 and w2 gaps are comparable, the gate
  is not).

So a single monotone law diff = f(gap) is ALREADY in trouble
before this version runs: at comparable gaps (~0.85-0.90) w1 is
chaotic and w2 is a clean positive gate; the within-width slope
is positive at w2 and negative at w4. The open questions are
(1) does the w2 law replicate on fresh seeds with more power,
(2) does the w4 slope reversal replicate, (3) is the sign set
by the gap or by the width — which the width sweep alone cannot
separate, because gap and width covary. Question (3) needs the
gap moved at FIXED width: the detuning arm below.

## Pilots (seeds 0-5 only; no scored seed touched)

Pilot script: /tmp/v120_pilot.py. The generalized gate
reproduces phase.gate_width exactly (seed 0, w2: diff +0.004320,
throat -0.737/-0.880, matching v0.10.0 Pilot A).

Pilot 1 — detuning sweep, seeds 0-2, t_end = 700:
- detuning 0.15 / 0.20 / 0.30: CHAOS at every width 1/2/4/6/8
  (diffs up to +-3.0, sign-unstable). Larger detuning does not
  give a bigger clean gate; it unlocks the rings. The usable
  detuning range for a gate law is <= 0.10.
- detuning 0.05: w2 diffs +0.0016 / (no min by 700) / +0.0021,
  gaps 0.345 / - / 0.425 — POSITIVE at gaps where w4 (detuning
  0.10, gaps 0.382..0.430) is NEGATIVE (-0.0017..-0.0023).
  First matched-gap sign-split evidence.
- w6, detuning 0.10: diffs -0.00022 / -0.00023 / -0.00028,
  gaps 0.274..0.307 — negative like w4, ~8x smaller: the gate
  decays through w6 toward the w8 death, it does not flip back.
- w8, detuning 0.10: diffs ~+0.00001 / 0 / -0.00000 (replicates
  v0.10.0 Pilot A).

Pilot 2 — detuning arm, seeds 0-5, t_end = 1400 (the slower beat
at low detuning needs the longer window; the first-max/first-min
definition is unchanged):
- w2 det 0.050: 6/6 yield, diffs +0.0013..+0.0025 (mean
  +0.00186, all positive), gaps 0.307..0.457 (mean 0.379).
- w2 det 0.075: 6/6 yield, diffs +0.0023..+0.0068 (mean
  +0.00412, all positive), gaps 0.613..0.796 (mean 0.702).
- w4 det 0.050: 5/6 yield (seed 1 locked, no min), diffs
  -0.00025..-0.00041 (mean -0.00032, all negative), gaps
  0.168..0.244 (mean 0.206).
- w4 det 0.075: 5/6 yield (seed 1 locked), diffs
  -0.00136..-0.00182 (mean -0.00152, all negative), gaps
  0.323..0.404 (mean 0.363).
- w8 det 0.050 / 0.075: mostly NO extrema even by t = 1400
  (4/6 and 1/6 yield) — the wide throat locks and D stops
  breathing. The w8 detuning arm is therefore NOT scored; the
  w8 death claim stays at detuning 0.10 where yield is 6/6.

Reading: at fixed width, moving the gap by detuning moves the
gate the way the within-width slope says (w2: smaller gap,
smaller positive diff; w4: smaller gap, diff closer to zero from
below). But at MATCHED gap (~0.36-0.38) the sign is opposite at
w2 vs w4. The gap sets the size within a width; the width sets
the sign. That is the law this version scores.

## Design and power

Scored seeds 36-47 (n = 12, FRESH: v0.11.0 used 30-35, v0.10.0
20-25, pilots here 0-5; 36-47 never used by any version).
Robustness re-run seeds 48-59, kept out of the package, values
cited in the write-up only.

Arm A (v0.10.0 protocol, detuning 0.10, t_end = 700): widths
1, 2, 4, 6, 8, all 12 seeds.
Arm B (detuning, t_end = 1400): widths 2, 4 x detuning
0.050, 0.075, all 12 seeds. (Arm A's detuning-0.10 cells are
the third dose level; only the window length differs, and the
first-extrema definition is identical.)

Power: n = 12 doubles v0.10.0's n = 6. Spearman rho = 0.60 at
n = 12 is approximately the two-sided 5% critical value, so L1
is a significance-level bar, not a soft one; if the true w2 rho
is ~0.9 (v0.10.0 measured 0.943), power is > 95%. L3's bar
(rho <= -0.40) is deliberately below the v0.10.0 point estimate
(-0.714) because that estimate is n = 6 and noisy; if the true
rho is -0.7, power at n = 12 is roughly 75-80% — a real risk,
stated here. Yield: Arm A yielded 24/24 in v0.10.0; Arm B pilot
yield was 6/6 (w2) and 5/6 (w4) per detuning, so the >= 8/12
yield conditions in L6-L8 have wide margin unless fresh seeds
lock far more often.

## v0.12.0 — claims (FROZEN, written before the scored run)

- L1 (the w2 gate-size law): Spearman rho(diff, gap) at w2
  >= 0.60 AND OLS slope in [0.03, 0.20].
  [v0.10.0: rho 0.943, slope 0.0937, LOO slopes 0.052..0.109.]
- L2 (the law fails at w1 — chaos is not a gate): sd(diff) at
  w1 >= 5x sd(diff) at w2 AND Spearman rho(diff, gap) at w1
  < 0.60.
  [v0.10.0: sd ratio 55.6x, rho +0.086.]
- L3 (the w4 slope reversal): Spearman rho(diff, gap) at w4
  <= -0.40 AND OLS slope at w4 < 0.
  [v0.10.0: rho -0.714, slope -0.0119, LOO slopes all < 0.]
- L4 (the w8 death, gap-independent): mean |diff| at w8
  <= 0.001 AND max |diff| at w8 <= 0.002 AND >= 10/12 seeds
  yield at w8.
  [v0.10.0: mean |diff| 0.00001, max 0.00002, 6/6 yield.]
- L5 (decay through w6, no flip back): mean diff at w6 in
  [-0.001, 0] AND |mean diff w6| < |mean diff w4|.
  [Pilot w6 mean -0.00024; v0.10.0 w4 mean -0.00202.]
- L6 (matched-gap sign split — the gap does not explain the
  reversal): mean diff (w2, det 0.050) >= +0.0008 AND mean
  diff (w4, det 0.075) <= -0.0008 AND |mean gap (w2, det
  0.050) - mean gap (w4, det 0.075)| <= 0.10, with >= 8/12
  yield in each cell.
  [Pilot: +0.00186 vs -0.00152; mean gaps 0.379 vs 0.363.]
- L7 (detuning dose-response at w2): mean diff strictly
  increasing over detuning 0.050 < 0.075 < 0.10, yield >= 8/12
  in each Arm B cell.
  [Pilot means +0.00186 < +0.00412; v0.10.0 scored det 0.10
  mean +0.01431.]
- L8 (detuning dose-response at w4): mean diff strictly
  decreasing (more negative) over detuning 0.050 > 0.075 >
  0.10, yield >= 8/12 in each Arm B cell.
  [Pilot means -0.00032 > -0.00152; v0.10.0 scored det 0.10
  mean -0.00202.]

Exploratory (measured, NOT scored): swing and |dmin_throat|
correlations per width; pooled peak-vs-gap table (both kicks);
w6 per-seed table; beat per (seed, width); w1 explosion rate;
zero-crossing gap of the w2 OLS fit (an extrapolation — Arm B
already shows positive diffs at gap ~0.31, so the crossing is
not a physical threshold and is not scored as one).

Bars are frozen. No bar moves after any scored measurement.
A claim that fails stays failed in the record.

## Follow-on (not built)

If L6 holds: the sign is a width (channel-structure) property —
what sets it? Candidates: kappa sweep at w4 (does stronger
coupling at fixed width flip the sign back?), or the peak-vs-gap
function f(gap) mapped by kick-phase scan at fixed width. If L1
fails: the E1 monotonicity was a 6-seed artifact and the gate
size needs another variable (swing is the recorded diagnostic).
