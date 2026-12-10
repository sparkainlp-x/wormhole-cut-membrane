# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# Preregistration — wormhole-cut-membrane v0.7.0: the membrane's
# sound — emergent frequency, binaural beat, resonant drive

Written BEFORE the scored run. Bars are frozen here and in
`run_v070.py`; they must not move after any scored measurement.
A claim that fails is recorded as FAIL, honestly. "More pass,
less fail" is the DESIGN GOAL — the resonant drive is designed
to give it — but the bars below were set from the pilots
(disjoint seeds) plus theory, never from the scored seeds, and
no bar moves after the scored run. v0.6.0 achieved 8/8 honestly;
this version repeats that discipline, it does not fake it.

## Deep think — what the membrane's sound IS

### The idea (Jean, dictated Dec 10, 2026)

"Evaluate the possibility to have a kind of sound frequency,
the self-knowing factor passing through geometrical bee
wormhole shapes in superposition. In all this membrane we
should have probably a sound, something that helps us to have
more pass and less fail. We talked before about the binaural
beat. With the shape, the geometrical shape of the membrane
and the wormhole, we should explore what sound, what frequency
should emerge by the mechanics of self-knowing determination
factor evolution through the membrane. There is movement,
always a perpetual movement, so there must be a sound that is
getting out of this movement and that affects the whole,
because the whole is connected to everything."

### The translation into this membrane

The membrane is two Kuramoto rings (N = 48 each) joined by the
v0.5.0 symmetric throat (two mirror bridges, axis 1). The
rings move perpetually: in the locked state every phase
advances at a collective frequency. Three quantities are
defined, all in toy time units (rad/time), all measured, none
assumed:

- **The tone.** Each ring's collective frequency = mean phase
  velocity dphi/dt over the equilibrated membrane, per ring
  (f_A, f_B). The theory, before the pilot: sum the equations
  of motion over one ring. The intra-ring couplings cancel
  pairwise (antisymmetry of sin), so the ONLY surviving terms
  are the ring's own mean natural frequency and the bridge
  terms. In the UNDETUNED case the bridge terms average to
  zero and f = mean(omega) exactly, independent of kappa. In
  the DETUNED case the bridge terms do NOT average to zero
  (the relative phase lingers where the coupling opposes the
  drift -- the Adler effect), so each ring's tone is PULLED
  toward the other's. The pull is the emergent part of the
  tone; the mean(omega) part is the input.
- **The beat.** Two rings with different tones make a beat:
  f_beat = f_A - f_B. This is the binaural-beat analog (two
  tones, one beat). The beat is NOT the input detuning
  (mean omega_A - mean omega_B): the bridges pull the tones
  together, so the beat is SMALLER than the detuning, and it
  shrinks as kappa grows (stronger bridges pull harder). The
  beat is what D hears.
- **D, the self-knowing factor.** D = the geometric overlap /
  order parameter, D_total(t) = |mean exp(i phi)| over all 96
  sites (the cI framework's D, formalized as geometric
  overlap -- NOT consciousness or self-awareness). When the
  rings rotate at different speeds, their phasors go in and
  out of phase, so D_total(t) breathes at the beat. D's time
  series carries the beat; the tone itself cancels out of
  |.| (a common rotation does not change a magnitude).

### What a resonant drive is here, and why it might not work

The drive is an oscillatory forcing at frequency f_drive,
applied at the bee-superposition bridge sites (A0, A2 -- the
two equal channels), amplitude A = 0.5, phase chi = 0 at the
kick. Two implementations: (a) ADDITIVE -- dphi/dt +=
A*sin(f_drive*(t - t_kick)) at A0/A2 (the sound injected
through the bee geometry); (b) BRIDGE MODULATION --
kappa on the two bridge edges multiplied by
(1 + a*sin(f_drive*(t - t_ref) + chi)) (the throat itself
sounding). The resonant drive is f_drive = the membrane's own
measured beat; the controls are f_drive = beat/2, 2*beat,
the tone (0.5), and no drive.

The honest theory, worked out before the pilots: for an
ADDITIVE drive, the linear response of an overdamped
Kuramoto ring is LOW-PASS in the drive frequency (response
~ 1/sqrt(lambda^2 + f^2) per mode) -- there is no resonance
peak at the collective frequency, and the drive's own tone
subtracts EXACTLY in the twin design (same drive in the
kicked and unkicked runs), so the kick's peak can only change
through the drive's SECOND-order effect on the state. And
v0.5.0 already measured that the peak is insensitive to the
bridge coupling (doubling it changes the peak by 0.3%):
the peak is set by phase conservation/spreading, not by the
throat's conductance. So the additive drive has NO mechanism
to raise the peak, and the bridge modulation has no mechanism
either. The order is set by winding states the drive cannot
unlock (a 2-site drive cannot steer a 96-site pattern), and
S_needed follows the peak. The PREDICTION, from theory
before the pilots, is therefore that the resonant drive does
NOT give more PASS -- and the pilots confirm it on every
count (below). The R claims are frozen as directional bars
anyway ("resonant beats the controls by X"), so that the
null is measured, not assumed: if resonance did help, the
bars would catch it.

The ONE place a genuine resonance exists in this toy is
parametric: the bridge coupling modulation at the beat
frequency beats against the advancing relative phase and
adds a DC term to dtheta/dt, shifting the beat by
-K_eff*a*cos(chi)/2 (K_eff ~ 0.09 at detuning 0.10, a = 0.5
-> shift ~ 0.023, sign set by chi, zero off-resonance).
That is R4. The pilot shows the picture is messier (a
generic disruption rides on top of the parametric term),
so R4 is frozen as the frequency comparison (beat vs 2beat
at fixed chi = 0), which is the clean resonance test.

### The binaural lineage (why ACTING, not observing)

The binaural calibrator v0.1.0 (Dec 8, 2/6 PASS) OBSERVED
the beat phase and acted on the tones through a lagging
integral loop -- and made things worse (variance ratio
1.094): the loop chased a tilt difference it could not
touch, 2.4x too slow. v0.7.0 tests ACTING directly: a drive
at the beat, applied at the throat, on the membrane's own
transmission and order. If the drive cannot act on the
quantities it is supposed to help, that is the same lesson
in a new form -- and it is scored, not asserted.

## Pilot findings (disjoint seeds only -- no scored number seen)

Pilots: /tmp/sound_pilot1.py .. /tmp/sound_pilot6d.py.
Pilot seeds 100-102 (noiseless) and 41000-41031 (detection).
Scored blocks are seeds 0-5 (noiseless) and 40000-40255
(detection). The pilots FORCED three redesigns, documented
here before freezing:

**Pilot-forced redesign 1 -- detuning 0.20 is chaotic,
detuning 0.10 is the scored system.** At detuning 0.20
(rings 0.6/0.4) the membrane is disordered (r ~ 0.3) and the
1.0-rad kick triggers seed-chaotic phase slips: peaks
0.45 / 2.33 / 0.74 across seeds 100-102 (seed 101 peaks at
t = 8.7, dev(10) = -2.29). The dt = 0.025 re-run reproduces
the explosion EXACTLY (peak 2.3256 vs 2.3259, same dev
values) -- it is real dynamics, not an Euler artifact.
At detuning 0.10 (rings 0.55/0.45) the kick is clean and
deterministic: peak 0.132-0.134 at t ~ 2.5 on all pilot
seeds, dev(2.0) = +0.130, essentially the v0.6.0 locked
value (0.1426). At detuning 0.05 the peak is also clean
(0.139) but the beat (0.016-0.022) sits at the locking
threshold (K_eff/detuning ~ 0.9) and its period (~300) is
too long to resolve in T = 600. Detuning 0.10 is the
largest detuning with a clean pulse and a resolvable beat.
(Detuning 0.15 was also checked: peak 0.115-0.121, clean,
but smaller and later than 0.10; not used.)

**Pilot-forced redesign 2 -- the beat is quasi-periodic,
not a spectral line; D1 is scored on breathing, not on a
fixed-frequency fit.** The throat nearly locks (its phase
difference drifts at only ~0.003 rad/time) and releases
the mismatch in occasional 2pi slips (~1 per 500 time
units on seeds 100/102, ~0 on seed 101); the bulk beat
over [100,200] is 0.037-0.044, over [100,600] it falls to
0.030 (the slip drags the average). D_total(t) breathes
with sd 0.087-0.102 and range 0.007-0.362, and its
periodogram is a BROAD hump peaking at 0.037-0.044 (the
beat band), not a sharp line: phase diffusion from the
slips and the breathing spreads the power. A fixed-
frequency least-squares fit over a long window
underestimates the amplitude (0.033 over [200,600] vs
0.11 over [100,300] at the same frequency -- the fit
dephases). D1 is therefore scored on the breathing
itself (sd, range) plus the periodogram peak lying in
the beat band, with the undetuned control (D constant
0.913, sd ~ 0.001) as the contrast. D2 is scored on the
phase fitted at D's OWN periodogram peak over [100,400]
(the coherent window), not at the nominal beat.

**Pilot-forced redesign 3 -- the drive is invisible to the
peak and to detection, and the order gain is small and
not beat-specific.** Drive scan on the d0 peak (drive on
from t = 0, A = 0.5): no-drive 0.1323/0.1340/0.1335;
beat/2 0.1325/0.1340/0.1336; beat 0.1326/0.1341/0.1337;
2beat 0.1328/0.1342/0.1338; tone 0.1322/0.1340/0.1333;
beat at A = 1.0 0.1330/0.1343/0.1340. The peak moves by
< 0.5% at every frequency and amplitude -- the drive is
invisible to the peak. Detection pilot (S = 32,
sigma_j = 0.5): no-drive diff +0.1249, sd 0.441/0.440,
S_needed 224; beat drive diff +0.1249, sd 0.441/0.439,
S_needed 224 -- IDENTICAL to 3 decimals. Thermal order
(sigma = 0.5): no-drive 0.438/0.481/0.467; beat drive
0.462/0.504/0.464 (paired +0.023/+0.024/-0.004, mean
+0.014); 2beat 0.467/0.482/0.470 (mean +0.011) -- the
drive orders slightly at ANY frequency, not at the beat.
Bridge modulation: beat shifts +0.0018 (beat, chi = 0),
+0.0229 (beat, chi = pi), +0.0187 (2beat) -- the
modulation disrupts the throat's near-lock at any
frequency (throat advance [100,600] goes from -6.97 rad
undriven to -18..-31 rad modulated: more slipping), and
the beat-frequency modulation at chi = 0 is the SMALLEST
shift, not the largest. R1-R4 are frozen as directional
bars that these pilots say will FAIL.

**Pilot numbers used for the bars below (all on disjoint
seeds):**
- S1 (detuning 0.10): shiftA(kappa = 0.5) -0.0179..-0.0191
  (mean -0.0183); (kappa = 1.0) -0.0256..-0.0287 (mean
  -0.0277); (kappa = 2.0) -0.0346..-0.0391 (mean -0.0376).
  shiftB = -shiftA to 5 decimals on every seed (global
  phase conservation). Undetuned (0.5/0.5): shiftA -0.0001,
  +0.0033 (the +0.0033 seed has sampling detuning 0.0114).
- S2 (detuning 0.10): beat(kappa = 0.5) 0.053-0.065 (mean
  0.060); (kappa = 1.0) 0.037-0.044 (mean 0.041);
  (kappa = 2.0) 0.020-0.023 (mean 0.022). Sampling
  detuning 0.089-0.101 (mean 0.097); gap detuning - beat
  0.052-0.057 at kappa = 1.0. Undetuned beat 0.0005, -0.0049.
- D1: sd(D over [100,600]) 0.087 (seed 100); sd over
  [100,400] 0.099-0.102; range [100,600] 0.007-0.362;
  periodogram peak 0.037 ([100,600]) and 0.040-0.044
  ([100,400]); undetuned D constant 0.913, sd ~ 0.001.
- D2 (fit at D's periodogram peak, [100,400]):
  |d0 - nokick| 0.0050/0.0047/0.0040 (mean 0.0046);
  |dpi - nokick| 0.0007/0.0008/0.0008 (mean 0.0008);
  ratios 6.78/6.16/4.72. sd(D) identical across arms
  (0.099-0.102) -- the kick shifts D's beat PHASE, not
  its breathing amplitude.
- R1: peak ratios (drive/no-drive) 1.001-1.003 at every
  frequency and amplitude (above).
- R2: paired order gain (beat drive) mean +0.014 (above).
- R3: S_needed 224 (no-drive) vs 224 (beat drive), S = 32
  pilot (above).
- R4: beat shifts under bridge modulation +0.0018 (beat,
  chi = 0), +0.0229 (beat, chi = pi), +0.0187 (2beat).

## System (frozen)

- Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48,
  kappa = 1.0 unless the S-group kappa sweep says otherwise.
  Detuned omegas: ring A ~ U(0.55 - 0.05, 0.55 + 0.05),
  ring B ~ U(0.45 - 0.05, 0.45 + 0.05) (detuning 0.10).
  `sound.detuned_omegas` (with wA = wB = 0 it reproduces
  `wh.omegas` exactly -- the undetuned limit).
- Equilibration: noiseless, from all-zero init, to
  t_eq = 100, dt = 0.1, then the scored windows. The
  membrane is settled by t = 100 (pilot 2: [100,200] =
  [400,600] to +/-0.002 in the collective frequencies).
- Tone/beat window: [100, 200] (collective frequencies =
  mean phase velocity between the unwrapped snapshots).
  D window: [100, 600] for sd/range/periodogram; [100, 400]
  for the D2 phase fits (the coherent window). Kick at
  t_kick = 100 from the equilibrated state, T = 20 after,
  dt = 0.05, read site B1 = 49, inject sites A0 = 0 / A2 = 2
  (bee superposition, Delta = 0 / pi, kick = 1.0).
- Drive protocol (frozen): ADDITIVE drive at A0/A2,
  A = 0.5, drive = A*sin(f_drive*(t - 100)), so its phase
  at the kick is chi = 0; the drive is ON from t = 0
  (the membrane is bathed in the sound, including during
  equilibration). The resonant frequency is the PER-SEED
  measured beat (undriven equilibration, [100,200]
  window); off-resonance arms use beat/2 and 2*beat of
  the same seed. BRIDGE drive: modulation amplitude
  a = 0.5 on the two bridge edges, t_ref = 0, chi as
  stated; the beat under modulation is measured over
  [100, 200] after equilibration under the modulation.
- Thermal order arms: equilibrate from random init at
  uniform sigma = 0.5, T_eq = 200, dt = 0.1, drive on
  from t = 0 (t_ref = 0); order = fraction of the 98
  throat edges with wrapped |dphi| <= 0.3, averaged over
  t in [100, 200]. Paired by seed (same seeds, same
  omega, drive vs no-drive).
- Detection arms: independent-noise twin pairs (base
  noise seed s, kicked noise seed s + 10000), omega seed
  s + 777777 (the v0.4.0 fix), junction noise sigma_j =
  0.5 on the symmetric junction sites, plateau window
  [2, 5] after the kick, T = 6.0, dt = 0.05. The twin
  pair branches from the NOISELESS equilibrated state
  (under the arm's drive); the noise is on only from the
  kick. Scored seeds 40000-40255 (S = 256). Bootstrap
  n = 200, seed 12345, grid [1, 2, 4, 8, 16, 32, 64,
  128, 256].
- Pre-registered contingency: if a scored seed's measured
  beat is < 0.01 (the rings locked -- no beat to drive),
  that seed is EXCLUDED from the beat-dependent arms
  (D2, R1, R3, R4) and the exclusion is reported; the
  claims are then on the included seeds. (No pilot seed
  locked; the contingency is stated now so it is not a
  post-hoc exclusion.)
- Scored seeds 0-5 (noiseless) and 40000-40255
  (detection). Pilot seeds 100-102 and 41000-41031 are
  disjoint and are never scored.

## Frozen claims (8)

### Group S -- the sound

- **S1 (the tone is pulled by the throat).** ALL FOUR
  halves, means over seeds 0-5: mean shiftA(kappa = 1.0)
  in [-0.04, -0.015] AND mean |shiftA + shiftB| <= 0.001
  AND mean |shift|(kappa = 0.5) < mean |shift|(kappa =
  1.0) < mean |shift|(kappa = 2.0) AND undetuned mean
  |shiftA| <= 0.006. Pilot -0.0277, 0.00000, monotone
  0.0183 < 0.0277 < 0.0376, undetuned 0.0017. The bridge
  terms do not average to zero when the rings are detuned:
  the throat pulls each ring's tone toward the other's.
- **S2 (the beat persists, pulled below the detuning).**
  ALL THREE halves, means over seeds 0-5: mean
  beat(kappa = 1.0) <= mean detuning - 0.03 AND mean
  beat(kappa = 2.0) < mean beat(kappa = 1.0) < mean
  beat(kappa = 0.5) AND mean beat(kappa = 1.0) >= 0.02.
  Pilot 0.041 <= 0.097 - 0.03, monotone 0.022 < 0.041 <
  0.060, 0.041 >= 0.02. The bridges slow the beat but do
  not lock the rings (at kappa = 1.0).

### Group D -- D carries the beat

- **D1 (D breathes at the beat).** ALL THREE halves,
  means over seeds 0-5, D over [100, 600]: mean sd(D) >=
  0.05 AND mean range(D) >= 0.20 AND the mean
  periodogram peak frequency in [0.02, 0.06] with >= 5/6
  seeds' peaks in [0.02, 0.06]. PLUS the undetuned
  control: mean sd(D) <= 0.01. Pilot sd 0.087-0.102,
  range 0.355, peak 0.037-0.044, undetuned sd ~ 0.001.
  D's time series carries the beat (broadly -- phase
  diffusion from the throat slips spreads the power);
  without the beat, D is constant.
- **D2 (the superposition phase shifts D's beat).**
  BOTH halves, means over seeds 0-5, phase fitted at
  each seed's D periodogram peak over [100, 400]:
  mean |phase(Delta = 0) - phase(no kick)| >= 3 * mean
  |phase(Delta = pi) - phase(no kick)| AND mean
  |phase(Delta = 0) - phase(no kick)| >= 0.002. Pilot
  0.0046 vs 0.0008 (ratio 6.2), 0.0046 >= 0.002. The
  constructive superposition perturbs D's beat phase;
  the destructive one barely does. (The kick does NOT
  change D's breathing amplitude: pilot sd identical
  across arms, 0.099-0.102 -- reported, not scored.)

### Group R -- the resonant drive (the PASS/FAIL test)

- **R1 (resonant drive raises the peak).** Mean peak
  (beat drive, A = 0.5) >= 1.2 * mean peak (no drive),
  d0 kick, seeds 0-5. Pilot ratio 1.002. The drive's
  tone subtracts in the twin design and the peak is set
  by phase conservation (v0.5.0: coupling-insensitive),
  so the pilot says this FAILS.
- **R2 (resonant drive raises order).** Mean paired
  order (beat drive) - order (no drive) >= +0.05,
  thermal sigma = 0.5, seeds 0-5. Pilot +0.014. A 2-site
  drive cannot unlock the winding states; the pilot
  says this FAILS (and the small gain is not
  beat-specific: 2beat gives +0.011).
- **R3 (resonant drive lowers S_needed).**
  S_needed (beat drive, sigma_j = 0.5) <= 0.7 *
  S_needed (no drive). Pilot S = 32: 224 vs 224
  (ratio 1.00). The drive is invisible to detection;
  the pilot says this FAILS.
- **R4 (bridge modulation at the beat is special).**
  Mean [beat(mod@beat, chi = 0) - beat(undriven)] -
  mean [beat(mod@2beat, chi = 0) - beat(undriven)] >=
  0.005, seeds 0-5. Pilot +0.0018 vs +0.0187
  (difference -0.0169). The modulation disrupts the
  throat's near-lock at ANY frequency; the pilot says
  this FAILS.

## Exploratory (measured, reported, NOT scored)

- E1: drive scan on the peak at beat/2, 2beat, tone
  (0.5), and beat at A = 1.0 (pilot: all within 0.5%
  of no-drive).
- E2: the chi-dependence of the bridge modulation
  (mod@beat chi = pi vs chi = 0): pilot shift difference
  +0.0211 -- a parametric component buried under the
  generic disruption.
- E3: throat slips: unwrapped throat-phase advance over
  [100, 600] (pilot -6.97/-0.75/-6.54 rad -- ~1 slip on
  two seeds, ~0 on one) and the long-window beat.
- E4: deviation shape at detuning 0.10 (dev at 2/5/10/20)
  -- the clean pulse vs the detuning-0.20 chaotic growth.
- E5: thermal order under the 2beat drive (pilot mean
  +0.011 -- the same small gain as the beat drive).
- E6: D's breathing amplitude across kick arms (pilot sd
  identical, 0.099-0.102) and the D periodogram width.
- E7: the undetuned replication of v0.6.0's d0 peak
  (0.14264) through `sound.kick_dev_at` (test assertion).

## Honesty notes

- "Sound" = an oscillatory drive at frequency f in toy
  time units (rad/time), NOT real acoustic sound. "Tone"
  and "beat" are collective frequencies of phase
  oscillators. No claims about real hearing, real brains,
  healing, consciousness, or self-awareness. D is
  geometric overlap. No Phi.
- The beat is quasi-periodic (broad periodogram hump,
  throat slips), not a pure tone. The bars use statistics
  robust to that (sd/range, periodogram peak band, mean
  velocities over a fixed window) -- never a
  fixed-frequency fit over a long window.
- Detuning 0.20 was rejected by the pilot (chaotic kick
  response, seed-dependent peaks 0.45-2.33, dt = 0.025
  confirms it is real dynamics). Detuning 0.10 is the
  scored system because the pulse is clean there.
- The R-group bars are directional ("resonance helps by
  X") frozen DESPITE the pilots saying they will fail:
  the null must be measured on scored seeds, not
  asserted from pilots. A FAIL here is a result about
  the toy: the sound does not help the pulse, the order,
  or the detection -- it only exists (S/D groups) and
  disrupts the throat's near-lock (R4 exploratory side).
- Every number in the scored run is measured. The only
  pilot numbers in this package are the disjoint-seed
  pilot blocks above (seeds 100-102, 41000-41031),
  disclosed here, never mixed into a scored claim.
