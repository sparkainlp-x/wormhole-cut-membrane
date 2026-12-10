# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# Preregistration — wormhole-cut-membrane v0.9.0
# Sound crystallization patterns

## Question

Jean's brief (Dec 10, 2026): "do the follow up and explore
possibilities of sound crystallization patterns."

v0.7.0 (3/8 PASS) and v0.8.0 (8/8 PASS) both closed the sound
as a GLOBAL drive: resonant drive moves the peak 0.2%, the
mean order +0.007, S_needed 192 vs 193, D's variance 0.1%.
The open question is SPATIAL: does sound shape WHERE and
HOW the membrane crystallizes -- a pattern, not an average?
If the sound shapes no pattern either, the sound question
is closed in this membrane.

## Deep think: what is a crystallization pattern?

The crystallize observable is frozen (v0.1.0, v0.6.0): order
= fraction of the 98 graph edges with wrapped |dphi| <= 0.3
rad. A PATTERN is the spatial order field: which edges are
ordered and where they sit. Coordinates:

- Graph distance from the throat (BFS hops from the bridge
  sites {0, 2, 48, 50} on the 96-node graph): NEAR (<= 2
  hops, 18 edges: 16 ring edges + 2 bridges), MID (3-9,
  28 edges), FAR (>= 10, 52 edges).
- Pattern measures: P_near / P_far (time-averaged order of
  near / far edges), contrast C = P_near - P_far; the
  continuous twin aC = mean|dphi|_far - mean|dphi|_near
  (positive = near more ordered); mirror asymmetry M =
  mean |o(e) - o(mirror(e))| over near ring edges, mirror
  about axis 1 (s -> 2 - s mod 48).
- Breathing: the near-order time series fitted at the beat
  frequency (least squares, sound.fit_sin_cos).

Candidate mechanisms, ranked before the pilots:

1. **Resonant drive concentrates order at the throat** -- a
   standing pattern locked to the bridges. The drive forces
   A0/A2, their neighbourhoods align, order rises near and
   not far. (Highest value: it is the direct spatial form
   of "sound helps crystallize".)
2. **Drive phase gates WHERE order forms** -- the beat
   phase at the kick decides where the defect lands. Folded
   into the phase-gated transmission arm (Group G) instead:
   the kick's arrival phase relative to the beat gates the
   peak at the read site.
3. **A travelling / breathing crystallization front at the
   beat** -- the near-throat order breathes at the beat
   frequency, because the two rings breathe relative to each
   other and the throat is where their tones meet.
4. **Null** -- the pattern is identical with/without drive;
   the sound shapes nothing spatial either.

## The two pilots (NOT scored; seeds 0-5)

Pilot 1 (/tmp/pattern_pilot.py) and pilot 2
(/tmp/pattern_pilot2.py) ran on seeds 0-5. Scored seeds
below are FRESH (10-15), so no scored number was seen
before freezing. Five pilot-forced redesigns:

**(a) The throat is a FRUSTRATION zone, not an order
zone.** The naive guess behind mechanism 1 was backwards:
undriven, the near-throat region is LESS ordered than far
(mean contrast C = -0.176, all six seeds <= -0.138; near
0.342 vs far 0.517). Mechanism: the bridges couple two
detuned rings, so the bridge sites are dragged by the
other ring's tone -- the two tones fight at the throat
while far regions settle into their own ring's winding
state. The pattern EXISTS without sound, and its sign is
negative. P1 scores the frustration zone itself.

**(b) The sound HEALS the frustration, locally.** Beat
drive raises near order by +0.040 (all six seeds >=
+0.023) and far order by +0.003. The drive's effect is
confined to the throat: the global mean barely moves
(v0.7.0 R2's +0.007 is this same effect diluted over 98
edges). P2 scores the near gain, P3 scores the far gain
as a null band (the healing is local, not global).

**(c) Mirror symmetrization is DEAD -- not scored.** The
drive does not symmetrize the crystal: mirror asymmetry
M is 0.059 undriven, 0.070 under beat drive, 0.089 under
2beat drive. The symmetric forcing at two sites does not
impose symmetry on the order field. Dropped, not barred.

**(d) The breathing exists UNDRIVEN -- P4 is scored on
the no-drive arm.** Near-order beat-fit amplitude 0.033
vs far 0.010 (mean difference +0.024) with NO drive: the
breathing is the beat itself moving the throat
frustration, not a drive effect (beat drive: 0.037 vs
0.009). The 2x-beat fit amplitude is the same scale, so
the claim is the near-vs-far LOCALIZATION of the
breathing, not its frequency purity. P4 scores the
near-minus-far beat amplitude on the nodrive arm.

**(e) The phase gate was INFLATED by a late-window
confound -- adjacent-extrema protocol.** Pilot 1 picked
the GLOBAL D-max and D-min in [150, 350]; on seeds 3 and
4 the D-min landed at t ~= 350, the window edge, and the
ratio hit 1.551 on seed 4. Pilot 2 picks the FIRST local
max of smoothed D after t = 150 and the FIRST local min
AFTER it (kicks within one half beat period): ratios
1.034, 1.047, 1.082, 1.026, 1.044, 1.104 -- mean ratio
1.056, mean peak difference +0.0067, all six seeds
positive in BOTH pilots (12/12). The gate is real but
small (~5%); the bars below are set at about half the
pilot-2 effect. The D-max/D-min labelling tracks the
throat phase difference (mean -0.79 vs -1.05 rad).

**Specificity control.** The tone drive (w = 0.5, the
v0.7.0 control frequency) heals the near order by only
+0.009 vs +0.040 for the beat drive (beat - tone = +0.031,
5/6 seeds positive). The 2beat drive heals +0.024 -- the
tone is the cleaner control, so P5 is beat-vs-tone and the
2beat arm is dropped from the scored run. Junction heat
(uniform sigma = 0.5 plus extra sigma_j = 0.5 at the
symmetric junction sites, per-site sigma 0.707 there):
beat-drive near gain +0.029 (all six seeds positive) --
the healing survives the extra throat heat. P6 scores it.

## System (frozen)

Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48,
kappa = 1.0. Detuned omegas: ring A ~ U(0.50, 0.60), ring
B ~ U(0.40, 0.50) (sound.detuned_omegas, wA = 0.55,
wB = 0.45, spread 0.05). Per-seed beat = noiseless
collective-frequency difference over [100, 200]
(v0.7.0 settle protocol). Drive: additive A = 0.5 at the
bee bridge sites A0/A2 (sound.additive_drive), t_ref = 0.

Group P (thermal crystal): random init (random.Random
seed), noise sigma = 0.5 uniform (junction-heat arm:
per-site list, 0.7071 at the symmetric junction sites),
dt = 0.1, T = 400, snapshots every 1.0, tail [100, 400].
Group G (phase gate): noiseless equilibration to t = 100
(dt = 0.1), run to t = 400, snapshots every 1.0, D series
smoothed (moving average, half-width 10); first local max
after t = 150, first local min after it; kick Delta = 0
(two kicks at A0/A2, +1.0 rad), read B1 = 49, T = 20,
dt = 0.05, twin runs from the snapshot state at the kick
time (sound.kick_dev_at, drive None).

Scored seeds: 10-15 (fresh; pilots used 0-5).

## Claims (frozen bars)

Group P -- the pattern (thermal crystal):

- **P1 (the throat is a frustration zone).** Mean
  contrast C_nodrive = P_near - P_far <= -0.10.
  Pilot: -0.176, all seeds <= -0.138.
- **P2 (the sound heals the throat).** Mean near-order
  gain, beat drive minus no-drive, >= +0.02.
  Pilot: +0.040, all seeds >= +0.023.
- **P3 (the healing is local).** Mean far-order gain,
  beat drive minus no-drive, in [-0.02, +0.02].
  Pilot: +0.003.
- **P4 (the near order breathes at the beat, localized).**
  Mean near beat-fit amplitude minus mean far beat-fit
  amplitude >= +0.012, on the NO-DRIVE arm.
  Pilot: +0.024.
- **P5 (the healing is beat-specific).** Mean near-order
  gain (beat) minus mean near-order gain (tone) >= +0.015.
  Pilot: +0.031.
- **P6 (the pattern survives junction heat).** Mean
  near-order gain, beat drive minus no-drive, under
  junction heat, >= +0.015. Pilot: +0.029.

Group G -- phase-gated transmission:

- **G1 (the kick's arrival phase gates the peak).** Mean
  peak(D-max kick) minus mean peak(D-min kick) >= +0.003.
  Pilot 2: +0.0067.
- **G2 (the gate is consistent).** Peak(D-max) >
  Peak(D-min) on >= 5 of 6 seeds. Pilot 2: 6/6.

## Honesty

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units -- NOT real acoustic sound.
"Crystallization" = order formation in the Kuramoto
graph -- NOT real crystal growth. No claims about real
hearing, real brains, healing, consciousness, or
self-awareness. D is geometric overlap. No Phi. Bars are
frozen above; no bar moves after any scored measurement.
Integrator check: dt = 0.1 with kappa = 1.0 and noise
0.5 is inside the stable regime used by v0.7.0 R2; the
noiseless gate arms use dt = 0.05 as in v0.7.0 R1. If a
run shows wrapping-dominated behaviour (deviations near
pi with no structure) it is reported, not re-tuned.
