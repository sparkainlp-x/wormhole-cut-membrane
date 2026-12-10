# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# Preregistration — wormhole-cut-membrane v0.8.0: overall
# equilibrium focus — the calibrator formula ported into the
# membrane, with the sound frequency as an option

Written BEFORE the scored run. Bars are frozen here and in
`run_v080.py`; they must not move after any scored measurement.
A claim that fails is recorded as FAIL, honestly. "More pass,
less fail" is the DESIGN GOAL, but the bars below were set from
the pilots (disjoint seeds 0-5) plus the calibrator's own frozen
bars, never from the scored seeds 10-19, and no bar moves after
the scored run.

## Deep think — what "overall equilibrium focus" means here

### Which repo is "the moon calibration"?

There is no moon-named repo. The calibration repos are
`self-observing-calibrator` (the main one),
`binaural-calibrator`, and `calibrated-committee`.
`calibrated-committee` is about learned aggregation of committee
votes (stacked logistic weights closing an oracle gap) — it has
no equilibrium/stabilization formula and is NOT the source.
The source is the **self-observing calibrator**
(`~/workspace/self-observing-calibrator/calibrator.py` v0.2.0,
`PREREG_LEVER.md`, `results_lever.md`): a feedback loop that
stabilizes D, the geometric overlap of a ring's phases with a
stored pattern. That is the equilibrium formula, and it is the
one ported here.

### The ported formula (calibrator, verbatim structure)

    D(t)      = (1/N) sum_i cos(theta_i - psi_i)
    D_obs     = D + N(0, 0.02)          (fine observer, own RNG stream)
    delta     = clip(GAIN * (D* - D_obs), -0.05, +0.05)
    kp_eff    = KP * (1 + delta)        (anchor lever)
    kappa_eff = KAPPA * (1 + delta)     (coupling lever)
    "both"    = the same delta on both levers

Calibrator operating point: GAIN 4.0, DELTA_MAX 0.05,
SIGMA_OBS 0.02, KP 0.03, KAPPA 0.5. Measured there
(results_lever.md): anchor alone 0.956, coupling alone 0.958,
both 0.916 — two levers stabilize by 8.4% multiplicatively
(0.956 x 0.958 = 0.9158 ~= 0.9159 measured), not
superadditively. One claim failed there (L6): the coupling
lever helps most where noise is worst, the opposite of the
prereg's reasoning — the failure was the mechanism.

Translation into this membrane (`equilibrium.py`):
- Stored pattern psi = uniform (all phases 0), so D(t) =
  (1/96) sum_i cos(theta_i): the signed cosine overlap with
  the uniform pattern. (The membrane's r = |mean exp(i theta)|
  is the unsigned amplitude, reported as a diagnostic only.)
- D* = the frozen equilibrium D of the OBS membrane at the
  same noise sigma, measured in Phase 1 (below) — exactly the
  calibrator's frozen v0.1.0 Phase 1 reference, never
  re-measured. It is frozen PER (seed, sigma), as the
  calibrator's D*(seed, sigma) was.
- Anchor: the membrane's Kuramoto step has no anchor term, so
  the port ADDS one: drift gets kp_eff * sin(0 - theta_i).
  kp0 = 0.06 keeps the calibrator's KP/KAPPA ratio (0.03/0.5)
  at this membrane's kappa = 1.0 — BUT the pilot rejected
  that value for this system (see below): the scored kp0 is
  0.15, chosen so the anchor/detuning ratio matches the
  calibrator's (KP 0.03 vs detuning scale 0.02 = 1.5x;
  kp0 0.15 vs detune+spread scale 0.1 = 1.5x).
- The anchor is ON in OBS too (constant kp0, delta = 0) —
  faithful to the calibrator, where OBS keeps the anchor and
  only the correction is off. The loop trims the residual
  fluctuation around D*; it does not create the equilibrium.

### The equilibrium

D(t) converges to a stable fixed point D*: over the late
window [150, 250], mean |D - D*| <= 0.01 and std(D) small,
and D first enters the band |D - D*| <= 0.01 and stays there
for 2 time units (time-to-band). The system: symmetric throat
w2 (bridges {0,2}, axis 1, N=48), kappa = 1.0, dt = 0.05,
T = 250, all-zero init (D starts at 1.0 and relaxes down to
D*), rings detuned (mean omega +0.05 ring A, -0.05 ring B,
spread 0.05) — the two tones whose beat is the sound.

### Pilot findings (seeds 0-5, before freezing)

1. **Beat scale.** detune 0.01 gives beat ~0.0145 (period 432)
   — too slow for a T=250 run. detune 0.05 gives beat
   0.071-0.082, mean 0.0773, period 81 — three periods fit
   in T=250. The bridge coupling drags the rings together:
   with zero spread the emergent beat is 0.76x the imposed
   2*detune (0.0305 vs 0.04 at detune 0.02). Scored detune
   is 0.05, kp0 0.15.
2. **OBS converges.** D* ~0.949 (sigma 0.1), ~0.922
   (sigma 0.3); late std 0.0033 / 0.0108. Time-to-band
   ~10-18 at sigma 0.1.
3. **The loop works (T=40).** var ratios vs OBS: anchor
   0.938 / 0.914, coupling 0.991 / 0.963, both 0.930 / 0.880
   (sigma 0.1 / 0.3). Both beats anchor by 0.008 / 0.034.
   Multiplicative check: 0.926 x 0.977 = 0.9047 vs 0.905
   measured — the calibrator's multiplicative law holds in
   this membrane too. Saturation ~0.63-0.68 (dominated by
   the initial relaxation, as in the calibrator's 0.669).
   At T=250 the effect is BIGGER: both 0.839 (sigma 0.1),
   0.828 (sigma 0.3).
4. **The loop does NOT speed the approach.** Time-to-band
   (T=40, sigma 0.1): OBS mean 14.6, BOTH mean 13.3, ratio
   0.91. The approach is relaxation-limited; the loop only
   trims fluctuations. This becomes a scored NULL claim (E7),
   not a speedup claim.
5. **The sound does NOTHING to D (pilot).** At T=250,
   sigma 0.1: var ratios vs OBS — loop alone 0.839,
   +resonant 0.840, +off-resonance 0.838. Identical. At
   amplitude 0.20 (4x): 0.839 / 0.843 / 0.834 — still
   identical. The bridge modulation is a ~2-edge
   perturbation of a 96-site global average; D cannot see
   it. This becomes a scored NULL claim (E6).
6. **The sound does NOT entrain the free beat (pilot).**
   Anchor OFF: relative-phase slope none 0.0476, resonant
   0.0477, off-resonance 0.0476; residual sd 0.0867 /
   0.0867 / 0.0865 — identical. (Note: the free beat slows
   over time, 0.077 in [15,30] to 0.0476 in [150,250], as
   the bridge drags the rings together.) The sound is a
   clean null on every observable tried. E6 scores the D
   null; the entrainment null is reported exploratory.
7. **Junction heat.** sigma_j = 0.5 (base 0.0): D*_heat
   ~0.945; BOTH var ratio 0.911. The loop holds under heat.

### The sound (option)

kappa_bridge(t) = kappa * (1 + A * sin(omega_b * t)),
A = 0.05 (the calibrator's 5% authority). Resonant omega_b
is the emergent beat measured per seed from the FREE
membrane (Phase 1 table below); off-resonance = 2 * omega_b.
The sound acts ONLY on the two bridge edges; the loop acts
on all edges plus the anchor. The pilot says the sound does
not help D converge — E6 scores that null honestly rather
than assuming the effect.

## Phase 1 — frozen references (scored seeds 10-19)

Measured before freezing this prereg (`/tmp/eq_phase1.py`,
OBS runs, T=250, late window [150, 250]). Never re-measured.

D*(seed, sigma):
  sigma 0.1: 10: 0.94113, 11: 0.94582, 12: 0.94453,
    13: 0.94576, 14: 0.94597, 15: 0.94487, 16: 0.94011,
    17: 0.94070, 18: 0.94806, 19: 0.94403
  sigma 0.3: 10: 0.90494, 11: 0.92013, 12: 0.90932,
    13: 0.92305, 14: 0.91935, 15: 0.91735, 16: 0.90701,
    17: 0.90784, 18: 0.92311, 19: 0.92245
  heat (sigma_j 0.5, base 0.0): 10: 0.94124, 11: 0.94011,
    12: 0.94435, 13: 0.94122, 14: 0.94389, 15: 0.94092,
    16: 0.93906, 17: 0.93922, 18: 0.94455, 19: 0.94023

omega_b(seed) — emergent beat, free membrane:
  10: 0.08164, 11: 0.08068, 12: 0.07818, 13: 0.08006,
  14: 0.07970, 15: 0.08098, 16: 0.08251, 17: 0.08301,
  18: 0.07943, 19: 0.08280

## Claims (frozen bars)

Variance = late-window [150, 250] variance of D, mean over
the 10 scored seeds; var ratio = mean var(arm) / mean var(OBS)
at the same sigma. Offset = late-window mean D - D* (per seed).

- **E1 (primary — port of calibrator L1/L2): BOTH stabilizes
  D.** Mean over sigma in {0.1, 0.3} of var ratio(BOTH) <=
  0.95. Pilot (T=250): 0.839 / 0.828. Bar is the calibrator's
  L2 bar (0.950).
- **E2 (port of calibrator L1): BOTH beats ANCHOR.** Mean over
  sigma of var ratio(BOTH) <= mean var ratio(ANCHOR) - 0.002.
  Pilot (T=40): both 0.905 vs anchor 0.926, diff -0.021. Bar
  is the calibrator's 0.002 margin.
- **E3 (port of calibrator L3's reading): the levers
  multiply.** |var ratio(BOTH) - var ratio(ANCHOR) x
  var ratio(COUPLING)| <= 0.01 (mean over sigma). Pilot
  (T=40): |0.905 - 0.926 x 0.977| = 0.0003. A superadditive
  combination would break the band downward; redundancy
  (BOTH ~= min(ANCHOR, COUPLING)) would break it upward.
- **E4 (port of calibrator L4): BOTH never destabilizes.**
  Max over sigma of var ratio(BOTH) <= 1.00. Pilot: 0.839 /
  0.828.
- **E5 (port of calibrator L5): BOTH holds the target.**
  Mean over sigma of mean|offset(BOTH)| <= 0.001. Pilot:
  0.0001 / 0.0003 (against per-seed D*; the frozen per-seed
  targets make this bar fair).
- **E6 (sound null — the sound option): the resonant sound
  does NOT tighten D beyond the loop.** var ratio
  (BOTH+resonant) / var ratio(BOTH) in [0.9, 1.1] AND var
  ratio (BOTH+off-resonance) / var ratio(BOTH) in [0.9,
  1.1], at sigma 0.1. Pilot: 0.840/0.839 = 1.001 and
  0.838/0.839 = 0.999 (also at amplitude 0.20: 1.005 /
  0.994). If the sound tightened D, this claim FAILS — and
  that failure would be the discovery.
- **E7 (convergence-time null): the loop does NOT speed the
  approach.** Mean time-to-band ratio BOTH/OBS in [0.7,
  1.4] at sigma 0.1 (band 0.01, hold 2.0; a seed that never
  enters the band is censored at T = 250). Pilot (T=40):
  13.3/14.6 = 0.91.
- **E8 (junction heat): the equilibrium holds under heat.**
  At sigma_j = 0.5 (base 0.0), var ratio(BOTH) <= 0.95.
  Pilot: 0.911.

## What the outcomes mean

- E1+E2+E3 PASS: the calibrator's formula ports cleanly —
  the same two-lever, multiplicative stabilization, in a
  membrane with a wormhole throat instead of a stored
  pattern. The equilibrium focus is real.
- E2 FAIL: the second lever adds nothing here — the anchor
  alone carries the stabilization in this membrane.
- E3 FAIL downward (BOTH < product - 0.01): genuine synergy
  beyond multiplication — the throat geometry adds
  something the calibrator's ring did not have. Upward:
  the levers are redundant here.
- E6 FAIL (ratio < 0.9): the sound DOES tighten D — the
  pilot's null was wrong at scored seeds, and the sound
  option becomes the lead. E6 FAIL upward (> 1.1): the
  sound loosens D — it hurts the equilibrium.
- E7 FAIL (ratio < 0.7): the loop DOES speed the approach
  at scored seeds — the pilot's relaxation-limited reading
  was wrong. (> 1.4): the loop slows convergence — the
  correction fights the relaxation.
- E8 FAIL: junction heat breaks the loop's hold — the
  equilibrium is a low-noise phenomenon.

## Limits (restated)

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units — NOT real acoustic sound. No
claims about real hearing, real brains, healing,
consciousness, or self-awareness. D is geometric overlap.
No Phi.
