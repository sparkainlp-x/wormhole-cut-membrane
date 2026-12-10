# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.9.0 — results (measured)

Sound crystallization patterns: does sound shape WHERE and
HOW the membrane crystallizes -- a pattern, not an average?
Measured Dec 10, 2026. Local only — NOT pushed to GitHub.

**Score: 8/8 claims PASS.** Tests: 84/84 (76 prior + 8 new).
Runtime 19.1 s. Prereg: `prereg_v0.9.0.md` (frozen bars,
written before the scored run; five pilot-forced redesigns
documented there — the throat is a frustration zone, the
sound heals it locally, mirror symmetrization is dead, the
breathing exists undriven, and the phase gate was inflated
by a late-window confound). Full numbers:
`results_v0.9.0.json`.

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units (rad/time) -- NOT real
acoustic sound. "Crystallization" = order formation in
the Kuramoto graph -- NOT real crystal growth. No claims
about real hearing, real brains, healing, consciousness,
or self-awareness. D is geometric overlap. No Phi.

## System (measured)

Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48,
kappa = 1.0. Detuned omegas: ring A ~ U(0.50, 0.60), ring
B ~ U(0.40, 0.50) (detuning 0.10 nominal). Per-seed beat
(noiseless, [100, 200]): 0.0432-0.0452. Thermal crystal:
random init, noise sigma = 0.5, dt = 0.1, T = 400, tail
[100, 400], snapshots every 1.0. Drive: additive A = 0.5
at the bee bridge sites A0/A2, w = per-seed beat (or the
0.5 tone). Junction-heat arm: per-site noise, 0.5
everywhere, 0.7071 at the symmetric junction sites.
Phase gate: noiseless equilibration to t = 100, run to
t = 400, D smoothed (half-width 10); first local max
after t = 150, first local min after it; kick Delta = 0
(two kicks at A0/A2, +1.0 rad), read B1 = 49, T = 20,
dt = 0.05. Scored seeds 10-15 (fresh; pilots used 0-5).

Edge sets by BFS graph distance from the bridge sites:
NEAR <= 2 hops (18 edges: 16 ring + 2 bridges), MID 3-9
(28), FAR >= 10 (52). Order = fraction of edges with
wrapped |dphi| <= 0.3 rad, time-averaged over the tail.

## Group P — the pattern (thermal crystal)

| seed | C nodrive | near gain (beat) | far gain (beat) | near gain (tone) | jheat near gain |
| --- | --- | --- | --- | --- | --- |
| 10 | -0.187 | +0.011 | +0.002 | -0.003 | +0.042 |
| 11 | -0.181 | +0.080 | +0.020 | +0.053 | +0.040 |
| 12 | -0.136 | +0.045 | +0.011 | +0.023 | +0.029 |
| 13 | -0.198 | +0.035 | +0.018 | -0.006 | +0.008 |
| 14 | -0.236 | +0.083 | +0.025 | +0.003 | +0.032 |
| 15 | -0.180 | +0.057 | +0.014 | +0.021 | -0.015 |
| mean | **-0.186** | **+0.052** | **+0.015** | **+0.015** | **+0.023** |

Undriven near order 0.288-0.363 (mean 0.330) vs far order
0.499-0.529 (mean 0.517).

- **P1 (the throat is a frustration zone) — PASS.**
  Mean contrast C_nodrive = -0.186 <= -0.10 (bar). All
  six seeds <= -0.136. The bridges couple two detuned
  rings, so the two tones fight at the throat while far
  regions settle into their own ring's winding state.
- **P2 (the sound heals the throat) — PASS.** Mean
  near-order gain under the beat drive +0.052 >= +0.02
  (bar). All six seeds positive (min +0.011). Stronger
  than the pilot mean (+0.040).
- **P3 (the healing is local) — PASS, thin.** Mean
  far-order gain +0.015, inside [-0.02, +0.02] (bar).
  The healing is 3.4x larger near (+0.052) than far
  (+0.015) -- localized, not absolute: the drive does
  leak into the far region, and the mean sits 0.005
  inside the bar. Seed 14's far gain alone is +0.025.
- **P4 (the near order breathes at the beat, localized)
  — PASS.** Mean near beat-fit amplitude 0.0473 vs far
  0.0143, difference +0.033 >= +0.012 (bar), on the
  NO-DRIVE arm. The breathing is the beat itself moving
  the throat frustration, and it is 3.3x larger near the
  throat than far from it.
- **P5 (the healing is beat-specific) — PASS.** Mean
  near-order gain (beat) minus (tone) = +0.052 - +0.015
  = +0.037 >= +0.015 (bar). The tone heals a little
  (+0.015); the beat heals 3.4x as much.
- **P6 (the pattern survives junction heat) — PASS.**
  Mean near-order gain under junction heat +0.023 >=
  +0.015 (bar). Weaker and noisier than the uniform case
  (+0.052): seed 15 is negative (-0.015), the rest
  +0.008 to +0.042.

## Group G — phase-gated transmission

| seed | t_max | t_min | peak D-max | peak D-min | diff | ratio | throat D-max | throat D-min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | 150 | 204 | 0.12762 | 0.12120 | +0.00642 | 1.053 | -0.800 | -0.953 |
| 11 | 153 | 209 | 0.12732 | 0.12067 | +0.00665 | 1.055 | -0.805 | -0.960 |
| 12 | 159 | 219 | 0.12822 | 0.12211 | +0.00611 | 1.050 | -0.793 | -0.947 |
| 13 | 155 | 216 | 0.12639 | 0.11847 | +0.00792 | 1.067 | -0.820 | -0.986 |
| 14 | 159 | 218 | 0.12497 | 0.11611 | +0.00887 | 1.076 | -0.850 | -1.015 |
| 15 | 157 | 217 | 0.12802 | 0.12149 | +0.00653 | 1.054 | -0.807 | -0.967 |
| mean | — | — | 0.12709 | 0.12001 | **+0.00708** | **1.059** | **-0.812** | **-0.971** |

- **G1 (the kick's arrival phase gates the peak) —
  PASS.** Mean peak difference +0.00708 >= +0.003
  (bar). Mean ratio 1.059.
- **G2 (the gate is consistent) — PASS.** D-max peak >
  D-min peak on 6/6 seeds (bar >= 5).

The D-max/D-min labelling tracks the throat phase
difference: mean -0.812 rad at the D-max kicks vs
-0.971 rad at the D-min kicks. When the rings are most
aligned at the throat, the kick transmits ~6% higher;
when most anti-aligned, it transmits less.

## Exploratory (measured, NOT scored)

- E1: mirror asymmetry (nodrive): 0.032-0.125 across
  scored seeds -- no symmetrization claim was frozen
  (the pilots killed it), and the scored arms confirm
  the drive does not order the mirror field.
- E2: mid-region order under the beat drive: 0.405-0.464
  (nodrive 0.335-0.423), mean gain +0.038 vs +0.052 near
  and +0.015 far -- the healing extends through the mid
  region at nearly the near strength and fades only in
  the far region: the pattern is a gradient outward from
  the throat, not a sharp boundary.
- E3: continuous twin (mean |dphi| contrast, nodrive):
  the near edges carry larger phase gaps than far edges
  on every seed, agreeing with the thresholded contrast.
- E4: the D-max kicks happen at t = 150-159, the D-min
  kicks at t = 204-219 -- one half beat period apart
  (~55-60 time units), as the adjacent-extrema protocol
  requires. No kick time sits at a window edge.

## Reading

The sound shapes the pattern, not the average. That is
the v0.9.0 result in one line. Undriven, the membrane
does not crystallize uniformly: the throat is a
frustration zone (near order 0.330 vs far 0.517,
contrast -0.186), because the bridges force two detuned
tones to meet. The resonant (beat) drive heals that
frustration locally -- near order +0.052, far +0.015 --
and the healing is beat-specific (the tone heals only
+0.015) and survives extra junction heat (+0.023). The
near-throat order also breathes at the beat, 3.3x more
than the far order, with no drive at all. And the
phase-gated transmission -- the follow-on named by both
v0.7.0 and v0.8.0 -- is real: a kick launched at the
beat's peak phase transmits 5.9% higher than one
launched at its trough, on 6/6 fresh seeds, with the
per-seed differences in a strikingly tight band
(+0.0061 to +0.0089). Two honest limits sit inside the
passes: P3 is thin (the far gain +0.015 sits 0.005
inside its band -- the healing leaks), and P6 has one
negative seed under junction heat. The sound is closed
as a global actuator (v0.7.0, v0.8.0) but open as a
spatial one: it does not raise the average, it moves
where the crystal forms.

## Follow-on (not built)

Sharpest next experiment: the width sweep of the phase
gate -- the gate is the cleanest new effect (tight,
seed-independent, ~6%), and width is the open dimension
from v0.5.0. Sweep the throat width 1/2/4/8 and measure
the D-max minus D-min peak difference per width: does a
wider symmetric throat amplify the gate (more channels
= more phase sensitivity), or does the gate saturate at
width 2? Second: a drive-amplitude sweep (A = 0.25 /
0.5 / 1.0) on the near/far healing gains -- is there an
amplitude where the healing saturates near the throat
while staying out of the far region?
