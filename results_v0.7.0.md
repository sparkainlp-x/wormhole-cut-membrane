# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.7.0 — results (measured)

The membrane's sound: emergent tone, binaural beat, D carrying
the beat, resonant drive vs off-resonance vs no drive. Measured
Dec 10, 2026. Local only — NOT pushed to GitHub.

**Score: 3/8 claims PASS.** Tests: 76/76 (65 prior + 11 new).
Runtime 126.5 s. Prereg: `prereg_v0.7.0.md` (frozen bars,
written before the scored run; three pilot-forced redesigns
documented there — detuning 0.20 is chaotic so 0.10 is the
scored system, the beat is quasi-periodic so D1 is scored on
breathing not on a fixed-frequency fit, and the drive is
invisible to the peak/detection). Full numbers:
`results_v0.7.0.json`.

Classical toy only. "Sound" = an oscillatory drive at
frequency f in toy time units (rad/time) -- NOT real acoustic
sound. "Tone" and "beat" are collective frequencies of phase
oscillators. No claims about real hearing, real brains,
healing, consciousness, or self-awareness. D is geometric
overlap. No Phi.

## System (measured)

Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48, kappa =
1.0. Detuned omegas: ring A ~ U(0.50, 0.60), ring B ~
U(0.40, 0.50) (detuning 0.10 nominal; sampling detuning
0.091-0.104 across scored seeds). Equilibration: noiseless,
from all-zero init, to t = 100, dt = 0.1. Tone/beat window
[100, 200]. D window [100, 600] (sd/range/periodogram) and
[100, 400] (D2 phase fits). Kick at t = 100 from the
equilibrated state, T = 20 after, dt = 0.05, read B1 = 49,
inject A0 = 0 / A2 = 2 (bee superposition, kick = 1.0).
Drive: additive at A0/A2, A = 0.5, phase 0 at the kick, ON
from t = 0; resonant frequency = the per-seed measured beat.
Detection: independent-noise twin pairs, seeds 40000-40255
(S = 256), junction noise sigma_j = 0.5, plateau [2, 5]
after the kick, omega seed s + 777777. No seed locked
(beat >= 0.01 on all scored seeds; the pre-registered
exclusion was not triggered).

## Group S — the sound

| kappa | beat (mean) | shiftA (mean) | shiftB (mean) |
| --- | --- | --- | --- |
| 0.5 | 0.06376 | -0.01740 | +0.01740 |
| 1.0 | 0.04238 | -0.02809 | +0.02809 |
| 2.0 | 0.02210 | -0.03823 | +0.03823 |

Mean sampling detuning 0.09857. Undetuned control (0.5/0.5):
mean |shiftA| 0.00164, beats 0.00002, -0.00407, -0.00172,
+0.00157, +0.00198, -0.00033.

- **S1 (the tone is pulled by the throat): PASS.** Mean
  shiftA(kappa = 1.0) = -0.02809, in [-0.04, -0.015] (bar);
  |shiftA + shiftB| = 0.00000 on every seed (<= 0.001 bar)
  -- the shifts are exactly equal and opposite, as global
  phase conservation requires (the sum over all 96 sites
  cancels the couplings); |shift| monotone in kappa
  (0.01740 < 0.02809 < 0.03823); undetuned mean |shiftA|
  0.00164 <= 0.006 (bar). The bridge terms do not average
  to zero when the rings are detuned: the throat pulls each
  ring's tone toward the other's, by ~0.028 rad/time at
  kappa = 1.0.
- **S2 (the beat persists, pulled below the detuning):
  PASS.** Mean beat(kappa = 1.0) = 0.04238 <= 0.09857 -
  0.03 = 0.06857 (bar); beats monotone in kappa (0.02210 <
  0.04238 < 0.06376); beat >= 0.02 (bar). The bridges slow
  the beat by 57% (0.0986 -> 0.0424) but do not lock the
  rings at kappa = 1.0. At kappa = 2.0 the beat is 0.0221
  -- the throat is pulling the rings most of the way to
  lock.

## Group D — D carries the beat

| seed | sd(D) | range(D) | periodogram peak | dphase d0 | dphase dpi | throat adv [100,600] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.07825 | 0.32268 | 0.038 | 0.00307 | 0.00075 | -0.84 rad |
| 1 | 0.10852 | 0.44451 | 0.026 | 0.00075 | 0.00011 | -0.82 rad |
| 2 | 0.10847 | 0.39834 | 0.032 | 0.00461 | 0.00012 | -6.99 rad |
| 3 | 0.09375 | 0.38171 | 0.050 | 0.00336 | 0.00028 | -0.70 rad |
| 4 | 0.09115 | 0.35292 | 0.052 | 0.00122 | 0.00105 | -7.02 rad |
| 5 | 0.10278 | 0.39699 | 0.038 | 0.00261 | 0.00070 | -12.16 rad |
| mean | 0.09715 | 0.38286 | 0.03933 | 0.00260 | 0.00050 | — |

Undetuned control D: sd [0.00366, 0.07174, 0.01767,
0.01395, 0.02398, 0.00166], mean 0.02211; D mean
[0.945, 0.742, 0.896, 0.930, 0.867, 0.975].

- **D1 (D breathes at the beat): FAIL -- on the undetuned
  half only.** The detuned halves all pass with margin:
  mean sd(D) 0.09715 >= 0.05 (bar), mean range 0.38286 >=
  0.20 (bar), mean periodogram peak 0.03933 in [0.02, 0.06]
  (bar), 6/6 seeds' peaks in [0.02, 0.06] (bar). The
  undetuned half fails: mean sd(D) 0.02211 > 0.01 (bar).
  The bar was set from a SINGLE pilot seed (100, sd
  0.001); on scored seeds the "undetuned" control still
  carries a sampling detuning (up to 0.0090, seed 1's beat
  -0.00407), which makes D breathe slowly -- seed 1 alone
  contributes sd 0.07174 and D mean 0.742 (its rings drift
  in and out of phase over the window). The bar is NOT
  moved after the run: D1 is FAIL. The contrast is still
  real (detuned breathing 0.097 vs undetuned 0.022, a
  4.4x ratio), but the frozen bar demanded an undetuned
  control cleaner than the sampling detuning allows. A
  cleaner control would force exactly equal ring means;
  that is a design fix for a future version, not a
  re-scoring of this one.
- **D2 (the superposition phase shifts D's beat): PASS.**
  Mean |phase(Delta = 0) - phase(no kick)| = 0.00260 >= 3
  * 0.00050 = 0.00151 (bar, ratio 5.19) AND >= 0.002
  (bar). The constructive superposition shifts D's beat
  phase by ~0.0026 rad; the destructive one by ~0.0005
  rad -- 5x less, on every seed (per-seed ratios 4.1,
  6.8, 38, 12, 1.2, 3.7). The kick shifts D's beat PHASE,
  not its breathing amplitude (pilot: sd identical across
  arms, 0.099-0.102). Note the absolute shift is small
  (0.0026 rad) and the seed-4 ratio is only 1.2 -- the
  claim passes on the mean, and the mean is the scored
  statistic.

## Group R — the resonant drive (the PASS/FAIL test)

| arm | peak (mean) | ratio vs no-drive |
| --- | --- | --- |
| no-drive | 0.13268 | 1.000 |
| beat/2 | 0.13281 | 1.001 |
| beat | 0.13296 | 1.002 |
| 2beat | 0.13307 | 1.003 |
| tone 0.5 | 0.13254 | 0.999 |
| beat, A = 1.0 | 0.13349 | 1.006 |

- **R1 (resonant drive raises the peak): FAIL.** Mean
  peak (beat drive) 0.13296 vs no-drive 0.13268, ratio
  1.002 < 1.2 (bar). The drive moves the peak by 0.2% at
  the beat, 0.1% at beat/2, 0.3% at 2beat, -0.1% at the
  tone, 0.6% at double amplitude -- no frequency is
  special, and no amplitude helps. As the prereg theory
  said: the drive's tone subtracts exactly in the twin
  design, and the peak is set by phase conservation
  (v0.5.0: coupling-insensitive), so there is no
  mechanism for the drive to raise it.
- **R2 (resonant drive raises order): FAIL.** Mean paired
  order gain (beat drive - no-drive) = +0.00677 < +0.05
  (bar). Per-seed gains: -0.00909, -0.01263, +0.03566,
  +0.00243, +0.01010, +0.01415 -- the drive LOWERS the
  order on two seeds and raises it on four. The 2beat
  gain is +0.00355 -- the same scale, not beat-specific.
  A 2-site drive cannot unlock the winding states.
- **R3 (resonant drive lowers S_needed): FAIL.** 
  S_needed (sigma_j = 0.5): no-drive 193, beat drive 192,
  2beat 192. Ratio 192/193 = 0.995, far above the 0.7
  bar. The diff is identical (+0.1272 vs +0.1272) and
  the sd identical (0.416/0.415 vs 0.415/0.414) to three
  decimals -- the drive is invisible to detection. The
  detuned pulse itself is detectable in 193 runs
  (vs 166 for the locked superposed pulse in v0.6.0 and
  647 for the single w2 pulse in v0.5.0); the paired
  S_needed is 1 on all three arms (the common-noise pair
  detects it, as in v0.4.0). Bootstrap clear fraction
  0.505-0.535 at S_needed (~0.5, as designed) and 1.00 at
  256.
- **R4 (bridge modulation at the beat is special): FAIL.**
  Mean beat shift: mod@beat chi = 0: +0.00188;
  mod@2beat: +0.00969. Difference -0.00781 < +0.005
  (bar). The off-beat modulation shifts the beat MORE
  than the beat-frequency modulation. The modulation
  disrupts the throat's near-lock at any frequency; the
  beat frequency is not special. (Exploratory E2: the
  chi = pi arm shifts +0.01890 -- the chi-difference
  +0.01702 is the parametric component the theory
  predicted, buried under the generic disruption.)

## Exploratory (measured, NOT scored)

- E1: drive scan on the peak (table above): every
  frequency and amplitude within 0.6% of no-drive.
- E2: bridge-modulation chi-dependence: shift(chi = pi) -
  shift(chi = 0) = +0.01890 - 0.00188 = +0.01702 -- the
  parametric term, present but not frequency-specific
  enough to carry R4.
- E3: throat slips: unwrapped throat-phase advance over
  [100, 600]: -0.84, -0.82, -6.99, -0.70, -7.02, -12.16
  rad -- seeds 2, 4, 5 slipped ~1-2 times (a 2pi slip
  each); seeds 0, 1, 3 barely slipped. The throat nearly
  locks and releases the mismatch in slips; the
  long-window beat is therefore lower than the [100, 200]
  beat.
- E4: deviation shape at detuning 0.10 (no-drive d0,
  means): dev(2.0) ~0.130, dev(5.0) ~0.118, dev(10.0)
  ~0.089, dev(20.0) ~0.065 -- the pulse is clean (peak
  0.133 at t ~ 2.5) but DECAYS over ~20 time units, unlike
  the locked membrane's flat plateau: the kick's phase
  diffuses away in the disordered, breathing membrane.
  Contrast detuning 0.20 (pilot): peaks 0.45-2.33,
  seed-chaotic phase slips -- dt = 0.025 reproduces the
  explosion exactly, so it is real dynamics, not an
  integrator artifact.
- E5: thermal order under the 2beat drive: mean gain
  +0.00355, same scale as the beat drive (+0.00677).
- E6: D's breathing amplitude across kick arms (pilot):
  sd identical, 0.099-0.102 -- the kick shifts D's beat
  phase, not its amplitude. D periodogram is a broad hump
  (peak 0.026-0.052 across scored seeds), not a line.
- E7: undetuned replication of v0.6.0's d0 peak (0.14264)
  through `sound.kick_dev_at` -- test assertion (0.14263
  measured in the pilot).

## Reading

The sound EXISTS and D hears it, but it does not HELP.
That is the v0.7.0 result in one line. The membrane's tone
is real and pulled by the throat (S1, S2: the bridges drag
each ring's collective frequency ~0.028 rad/time toward
the other's, and slow the beat from 0.0986 to 0.0424);
D breathes at the beat with sd 0.097 and range 0.38, its
periodogram hump centred on the beat (D1's detuned halves);
and the bee superposition's phase shows up in D's beat
phase (D2: the constructive kick shifts it 5x more than
the destructive one). But the resonant drive gives no more
PASS and no less FAIL on any count: the peak moves 0.2%
(R1), the order gains +0.007 against a +0.05 bar (R2),
S_needed is 192 vs 193 (R3), and the bridge modulation
shifts the beat less at the beat frequency than off it
(R4). The mechanism is the one the prereg named before
the pilots: the drive's tone subtracts exactly in the
twin design, the peak is set by phase conservation, a
2-site drive cannot steer a 96-site pattern, and the
throat's near-lock is disrupted by modulation at any
frequency. The binaural lesson repeats in a new form:
the loop that observes the beat cannot act on the part
of the beat that matters -- here, the drive cannot act
on the pulse at all. D1's fail is the only unforced one:
its undetuned half was barred from a single pilot seed
and the scored seeds' sampling detuning breathes more
than the bar allowed; the 4.4x contrast stands, the bar
does not move.

## Follow-on (not built)

Sharpest next experiment: phase-gated transmission -- kick
at the sound's peak phase vs its trough phase (the drive
phase at the kick was frozen at chi = 0 here; the throat
is quasi-static during the ~2-unit transit, so the kick's
arrival phase relative to the beat may gate the peak even
though the drive frequency does not). Second: a cleaner
undetuned control with exactly equal ring means, to
re-test D1's undetuned half without the sampling-detuning
contamination.
