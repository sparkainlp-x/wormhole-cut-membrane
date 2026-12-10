# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.10.0 — preregistration: phase at the throat

Jean's directive: "Do all logic for maximum scientific outcomes.
Analyze. Deep think. Evaluate + explore. Re Analyze + Do all
logic for maximum scientific outcomes."

Classical toy only. "Wormhole", "sound", "crystallization",
"bee superposition", "phase gate" are model metaphors. No claims
about real wormholes, spacetime, gravity, quantum mechanics,
brains, or living systems. No consciousness claims. No Phi.

## Phase 1 — ANALYZE: the arc, and what is open

Scores so far: v0.1.0 9/12, v0.2.0 5/9, v0.3.0 3/9, v0.4.0 7/7,
v0.5.0 8/8, v0.6.0 8/8, v0.7.0 3/8, v0.8.0 8/8, v0.9.0 8/8.

Closed (do NOT re-run): the straight-pulse width-detection law
(minimum S_needed at width 2, 647 runs at sigma_j = 0.5; v0.5.0);
the sound as a GLOBAL actuator (null on peak/order/detection,
v0.7.0; null on D, v0.8.0); the sound as a SPATIAL actuator
(heals the throat frustration zone locally, beat-specific,
v0.9.0); the phase gate at width 2 (1.059, tight, 6/6 seeds,
v0.9.0); bee interference (1 + cos Delta) / 2 exactly and the
crystallize dip's phase-blindness for TRANSIENT kicks (v0.6.0
C1); the calibrator formula porting with multiplicative levers
(v0.8.0).

Open candidates named in prior results, plus one found by this
analysis:

1. **Width sweep of the phase gate** (v0.9.0 sharpest). The gate
   is the cleanest new effect in the arc (tight, seed-independent,
   ~6%). Width is the open dimension from v0.5.0. Real tension:
   more channels could mean more phase sensitivity, but a wider
   throat couples the rings more strongly, and v0.7.0 showed the
   beat SHRINKS with coupling (0.042 at kappa = 1.0 vs 0.099
   detuning) — stronger locking could shrink or kill the gate.
   Either answer closes "does the gate scale".
2. **Throat-width sweep at the twist** (v0.5.0 / v0.6.0 sharpest).
   The twist is the arc's strongest amplifier (7.22x at width 2,
   bimodal saturation ~1.405). Does the amplification have a width
   optimum? Does the saturation ceiling move with width? What is
   S_needed(sigma_j) at the twist per width?
3. **Drive-amplitude sweep on healing gains** (v0.9.0 second).
   A = 0.25 / 0.5 / 1.0 on the near/far healing gains — is there
   an amplitude where healing saturates near the throat while
   staying out of the far region?
4. **Persistent superposed drive on the thermal crystal**
   (v0.6.0 second). A sustained Delta = 0 drive (not a transient
   kick) on the thermal crystal — does it raise the equilibrated
   order? NOTE (this analysis): the Delta = 0 half is ALREADY
   answered by v0.9.0 P2 — the beat drive IS a sustained in-phase
   drive at the bridge sites and it raises near order +0.052.
   The genuinely open part is the DELTA-DEPENDENCE of the
   sustained drive: does a sustained Delta = pi (anti-phase)
   drive heal the same (phase-blindness extending from transient
   to persistent, v0.6.0 C1) or differently (interference leaking
   into the crystal)? That is a sharp conceptual test, not a
   repeat.
5. **Gate mechanism arms** (found by this analysis): the beat and
   the throat phase-difference gap as functions of width — the
   mechanism that makes any gate-width result interpretable. If
   the gate dies at width 8, is it because the beat died or
   because the channels diluted? These belong INSIDE candidate 1,
   not as a separate claim set.

Pre-ranking (before pilots), by expected information per run:
1st: the phase gate x width — cleanest effect, sharpest named
follow-on, real tension (channels vs locking), cheap.
2nd: the twist x width — star amplifier, unmeasured at other
widths, completes the detection-law table, moderate cost
(S = 256 detection runs per width).
3rd: the sustained-drive Delta + amplitude — closes the
sound-crystallization story (phase-blindness under persistent
drive + dose-response / localization tuning), cheap, same
thermal-crystal machinery as v0.9.0.
4th (rejected as standalone): persistent Delta = 0 drive —
answered by v0.9.0 P2.
5th (subsumed): amplitude sweep alone — folded into the
sustained-drive composition as the dose-response claim.

## Phase 2 — EVALUATE + EXPLORE: pilots (seeds 0-2; detection S=64)

Pilot script: /tmp/v100_pilot.py. Verification script:
 /tmp/v100_verify.py (dt = 0.025 re-run; t_end = 700; fixed w=1
twist). All pilot numbers below are MEASURED on seeds 0-2
(noiseless / thermal) or seeds 40000-40063 (detection, S=64).
No scored seed (20-25) was touched by any pilot.

### Pilot A — phase gate x width 1/2/4/8

Gate protocol: pat.phase_gate_peaks generalized to width
(throat_diff averaged over ALL bridge sites of that width;
injects [0, 2], kicks [1, 1] Delta = 0, read B1 = 49, T = 20,
dt = 0.05, t_end = 400). Beat per (seed, width) by the v0.7.0
protocol (equilibrate 100, collective frequencies over
[100, 200]).

| width | beat (seeds 0-2) | gate diffs | ratios | throat D-max / D-min |
| --- | --- | --- | --- | --- |
| 1 | 0.0677 / 0.0621 / 0.0701 | +0.0363, -1.4965, -0.0203 | 2.036 / 0.044 / 0.744 | -0.693/-1.222, -0.797/-1.427, -0.999/+1.271 |
| 2 | 0.0427 / 0.0384 / 0.0412 | +0.0043, +0.0058, +0.0095 | 1.034 / 1.047 / 1.082 | -0.737/-0.879, -0.776/-0.931, -0.846/-1.016 |
| 4 | 0.0382 / 0.0341 / 0.0364 | -0.0017, -0.0018, -0.0023 | 0.989 / 0.988 / 0.985 | -0.382/-0.448, -0.399/-0.463, -0.430/-0.497 |
| 8 | 0.0304 / 0.0268 / 0.0284 | +0.00001, ERROR, -0.00000 | 1.000 / -, 1.000 | -0.221/-0.264, -, -0.248/-0.287 |

Reading: the gate is NON-MONOTONE in width with a sign flip.
Width 2 replicates v0.9.0 (mean +0.0065 vs scored +0.0071).
Width 4 REVERSES: all three seeds negative, tight
(-0.0017 to -0.0023), while the D-max/D-min labelling still
tracks alignment (D-max throat diff less negative than D-min
on every seed) — the more-aligned kick transmits LESS at
width 4. Width 8 is DEAD (diffs ~1e-5, ratios 1.000) and one
seed yields no adjacent extrema in [150, 400]. Width 1 is
CHAOTIC: seed 1 explodes (D-min peak 1.565, signed, flipped)
while seeds 0/2 give +0.036 / -0.020 — no consistent sign.
The beat shrinks monotonically with width (0.067 -> 0.041 ->
0.036 -> 0.028) and the throat phase-difference gap shrinks
with it (|thr| ~1.0 at w=1, ~0.8 at w=2, ~0.4 at w=4,
~0.25 at w=8): stronger coupling drags the rings together.
D breathing sd stays ~0.09-0.10 at widths 2/4 but is larger
and irregular at widths 1 (0.08-0.17) and 8 (0.12-0.14).

### Pilot B — one-bridge twist x width 1/2/4/8

PILOT BUG, found and fixed in verification: at width 1 the
pilot twisted site 2, which is NOT a bridge at width 1, so
the w=1 "twist" arm was actually straight (peak 0.0411 =
straight). All w=1 twist numbers below are from the FIXED
verification run (twist the sole bridge, site 0).

Noiseless single kick at A1, read B1, seeds 0-2:
- straight peaks: w1 0.0411, w2 0.0694, w4 0.0735, w8 0.0738
  (replicates v0.5.0 exactly).
- twist peaks: w1 1.0206 [0.478, 2.273, 0.311]; w2 1.0502
  [1.404, 0.341, 1.405]; w4 0.7709 [1.027, 0.260, 1.027];
  w8 0.7446 [0.992, 0.249, 0.992].
  The saturation ceiling MOVES with width: ~1.405 at w=2,
  ~1.027 at w=4, ~0.992 at w=8 (w=1 saturates higher and
  wider, 0.31-2.27). Amplification vs straight: w1 ~25x,
  w2 ~15x, w4 ~10.5x, w8 ~10.1x. Bimodality persists at
  every width (saturating seeds vs small seeds).
Detection at sigma_j = 0.5, S = 64 pilot (junction noise on
the symmetric junction sites; plateau window [2, 5]):
- w1 twist: diff -0.266, S_needed 154, paired 7.
- w2 twist: diff -0.101, sd 0.727/0.774, S_needed 993.
- w4 twist: diff -0.091, S_needed 1064.
- w8 twist: diff -0.129, sd 0.638/0.660, S_needed 457.
The S=64 estimates are NOISY (SE of the diff ~0.14,
comparable to the diffs) — they rank widths only weakly.
The w=1 twist detects cheapest in the pilot, but that
number must be re-measured at S = 256 before any bar is
frozen on it. The bimodality inflates the plateau variance,
which is why the huge noiseless twist peak is expensive to
detect (w=2: 993 vs the all-bridge symmetric-twist flip's
128 in v0.5.0 — a DIFFERENT twist; do not confuse them).

### Pilot C — sustained dual-phase drive, thermal crystal

Thermal crystal sigma = 0.5, T = 400, tail [100, 400], width-2
throat, dual drive {A0: (A, beat, 0), A2: (A, beat, Delta)}.
Nodrive near order seeds 0-2: 0.353 / 0.358 / 0.339.

| arm | near gains (seeds 0-2) | mean | far gains |
| --- | --- | --- | --- |
| Delta=0, A=0.25 | +0.013, +0.010, -0.004 | +0.007 | +0.001, +0.002, +0.002 |
| Delta=0, A=0.50 | +0.023, +0.026, +0.032 | +0.027 | +0.006, +0.004, +0.002 |
| Delta=0, A=1.00 | +0.072, +0.097, +0.081 | +0.084 | +0.019, +0.018, +0.006 |
| Delta=pi, A=0.50 | -0.018, -0.011, -0.026 | -0.018 | -0.005, +0.000, +0.001 |
| Delta=pi, A=1.00 | -0.021, -0.009, -0.017 | -0.016 | -0.003, +0.002, -0.001 |

Reading: the sustained drive's phase MATTERS for
crystallization. Delta = 0 heals (monotone in amplitude,
superlinear: +0.007 -> +0.027 -> +0.084; no saturation up to
A = 1.0, so NO sweet spot exists in this range — the v0.9.0
second follow-on is answered in the negative on saturation
and in the positive on localization: near/far ~6x at A = 1.0).
Delta = pi ANTI-heals: near order DROPS on 6/6
seed x amplitude cells (-0.009 to -0.026), far untouched
(|gain| <= 0.005). The transient kick's phase-blindness
(v0.6.0 C1) does NOT extend to the persistent drive: a
persistent drive's phase writes into the crystal. Transient
vs persistent is the distinction.

### Verification pilots (/tmp/v100_verify.py)

- V1: the w=1 seed-1 explosion is REAL dynamics. dt = 0.025
  reproduces it exactly (peak_dmin 1.5657 vs 1.5646, same
  kick times 184/231, same throat diffs). Seeds 0/2 at
  dt = 0.025 confirm the pilot (+0.036 / -0.021).
- V2: w=8 gate with t_end = 700: all 3 seeds yield adjacent
  extrema (t_min 319/429/385 — seed 1's min is past 400, so
  the longer window is NECESSARY); diffs +5.4e-06,
  +1.7e-08, -1.3e-06; peaks ~0.1514 identical to 4 decimals.
  The gate is dead to 1 part in 1e5 at width 8. Scored
  protocol therefore uses t_end = 700 UNIFORMLY (it cannot
  change w=2's first-max/first-min, only lets slow-beat
  seeds yield).
- V3: w=1 twist fixed (site 0): peak mean 1.0206
  [0.478, 2.273, 0.311] vs straight 0.0411 (~25x);
  detection S=64: diff -0.266, S_needed 154, paired 7.

## Phase 3 — RE-ANALYZE: re-ranking on pilot evidence

1st (WINNER, Group G): phase gate x width. The pilot turned
a "does it scale" question into a complete width story with
a sign flip and a death — chaos at 1, gate at 2, reversal at
4, death at 8 — plus a mechanism (beat and throat gap both
shrink with width). Cheapest to measure honestly.
2nd (WINNER, Group C, composes with G): sustained-drive
phase. The Delta = pi anti-healing is sharp (6/6 negative),
consistent, and conceptually advances the arc: it falsifies
the extension of v0.6.0 C1's phase-blindness to persistent
drives. Same detuned symmetric-throat system as Group G;
unifying theme: PHASE at the throat — the kick's arrival
phase gates transmission (width-dependent), the drive's
relative phase gates crystallization (Delta-dependent).
3rd (REJECTED for v0.10.0, named v0.11.0): twist x width.
Real story (saturation ceiling moves 1.405 -> 1.027 ->
0.992; w=1 twist amplifies ~25x and detects at ~154 in the
pilot), but detection estimates are too noisy at S=64 to
freeze bars honestly, it needs S=256 + bootstrap verification
(a full version's worth), and its theme (amplification /
detection) differs from v0.10.0's theme (phase). The w=1
pilot bug is fixed and documented for v0.11.0.
4th (SUBSUMED): amplitude sweep alone — folded into Group C
as the dose-response / localization claim C4.
5th (REJECTED as standalone): persistent Delta = 0 drive —
answered by v0.9.0 P2; only its Delta-dependence is new,
scored as Group C.

## v0.10.0 — claims (FROZEN, written before the scored run)

System: symmetric throat, axis 1, N = 48, kappa = 1.0.
Detuned omegas wA = 0.55, wB = 0.45, spread 0.05.
Scored seeds 20-25 (FRESH: no v0.10.0 pilot touched them;
v0.9.0 scored 10-15, pilots used 0-2 — 20-25 have never
been used by any version). Gate: kick [0, 2] Delta = 0,
read B1 = 49, T = 20, dt = 0.05, equilibrate t = 100,
t_end = 700 (uniform, justified by V2), D smoothed
half-width 10, first local max after t = 150, first local
min after it. Thermal crystal: sigma = 0.5, dt = 0.1,
T = 400, tail [100, 400], dual drive at the bee bridge
sites A0/A2, w = per-seed beat (noiseless, [100, 200]).

Group G — the phase gate x width:
- G1 (the gate is chaotic at width 1): sd of the per-seed
  gate diffs at w=1 >= 5x the sd at w=2, AND the w=1 diffs
  do not all share a sign.
  [Pilot: sd ratio ~320x (w1 sd ~0.87 vs w2 sd ~0.0027);
  signs + / - / -. The sd-ratio bar passes with or without
  a full explosion: even non-exploding w=1 diffs
  (+0.036 / -0.021) give sd ~0.03, ~10x the w=2 sd.]
- G2 (the gate replicates at width 2): mean gate diff at
  w=2 >= +0.003.
  [Pilot mean +0.0065 on seeds 0-2; v0.9.0 scored +0.0071
  on seeds 10-15.]
- G3 (the gate reverses at width 4): mean gate diff at
  w=4 <= -0.001.
  [Pilot mean -0.00193, all three seeds negative, spread
  +-0.0003.]
- G4 (the gate dies at width 8): mean |gate diff| at w=8
  <= 0.001, AND >= 5 of 6 seeds yield adjacent extrema.
  [Pilot diffs ~2e-6 at t_end = 700, 3/3 yield.]
- G5 (mechanism — the throat locks as it widens): mean beat
  at w=8 <= mean beat at w=2 - 0.005, AND mean |throat
  phase difference| at the D-max kicks at w=8 <= that at
  w=2 - 0.2.
  [Pilot beats 0.028 vs 0.041 (gap 0.013); |thr| 0.23 vs
  0.81 (gap 0.58).]

Group C — the sustained drive's phase on the crystal:
- C1 (Delta = 0 heals at A = 0.5): mean near-order gain
  >= +0.02.
  [Pilot +0.027 on seeds 0-2; v0.9.0 scored +0.052 on
  seeds 10-15 for the same arm.]
- C2 (Delta = pi anti-heals at A = 0.5): mean near-order
  gain <= -0.005.
  [Pilot -0.018, all three seeds negative.]
- C3 (the phase flips the crystal response): mean near-order
  gain (Delta = 0) minus (Delta = pi) at A = 0.5 >= +0.02.
  [Pilot +0.045.]
- C4 (dose grows, localization holds at A = 1.0): mean
  near-order gain (Delta = 0, A = 1.0) >= +0.05, AND mean
  far-order gain (Delta = 0, A = 1.0) <= +0.025.
  [Pilot near +0.084, far +0.014.]

Exploratory (measured, NOT scored): A = 0.25 Delta = 0 arm
(completes the dose curve); w=1 gate per-seed table; twist
width numbers (for v0.11.0's prereg, NOT rescored here).

Bars are frozen. No bar moves after any scored measurement.
A claim that fails stays failed in the record.

## Follow-on (not built)

v0.11.0: throat-width sweep at the twist — noiseless
amplification and saturation ceiling over widths 1/2/4/8
(one-bridge twist, site 2 at widths 2/4/8, site 0 at width
1 — the pilot bug is fixed), S_needed(sigma_j = 0.5, 1.0)
at S = 256 with bootstrap verification, testing whether
the w=1 twist really detects cheapest (pilot 154 vs 993 /
1064 / 457) and whether the saturation ceiling's
1.405 -> 1.027 -> 0.992 descent is real.
