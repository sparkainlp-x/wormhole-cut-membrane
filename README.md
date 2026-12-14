# wormhole-cut-membrane v0.16.0

Classical toy simulation: cut-and-reglue surgery ("wormhole" throat) on
phase-oscillator membranes, higher-dimensional crystallization cells,
and two EXTERNAL observers with complementary limited views.

**Score v0.1.0: 9/12 claims PASS** (see `results.md`).
**Score v0.2.0 (heating junction): 5/9 claims PASS** (see
`results_v0.2.0.md`).
**Score v0.3.0 (independent-noise twin runs): 3/9 claims PASS** (see
`results_v0.3.0.md`).
**Score v0.4.0 (single-shot detection threshold): 7/7 claims PASS**
(see `results_v0.4.0.md`). Measured Dec 9, 2026.
**Score v0.5.0 (symmetric throat): 8/8 claims PASS** (see
`results_v0.5.0.md`). Measured Dec 10, 2026.
**Score v0.6.0 (bee superposition in the symmetric throat,
crystallize events): 8/8 claims PASS** (see
`results_v0.6.0.md`). Measured Dec 10, 2026. Public on GitHub.
**Score v0.7.0 (the membrane's sound — emergent tone,
binaural beat, D carrying the beat, resonant drive): 3/8
claims PASS** (see `results_v0.7.0.md`). Measured Dec 10,
2026. Public on GitHub.
**Score v0.8.0 (overall equilibrium focus — the calibrator
formula ported into the membrane, sound as an option): 8/8
claims PASS** (see `results_v0.8.0.md`). Measured Dec 10,
2026. Public on GitHub.
**Score v0.9.0 (sound crystallization patterns — the spatial
order field, the throat frustration zone, phase-gated
transmission): 8/8 claims PASS** (see `results_v0.9.0.md`).
Measured Dec 10, 2026. Public on GitHub.
**Score v0.10.0 (phase at the throat — the phase gate x width,
the sustained drive's phase on the crystal): 9/9 claims PASS**
(see `results_v0.10.0.md`). Measured Dec 10, 2026. Public on GitHub.
**Score v0.11.0 (throat-width sweep at the twist — noiseless
amplification and saturation ceiling over widths 1/2/4/8,
S_needed(sigma_j) at S = 256 with bootstrap verification):
8/8 claims PASS** (see `results_v0.11.0.md`). Measured Dec 10,
2026. Public on GitHub.
**Score v0.12.0 (the gate-size law — gate difference vs throat
phase gap across widths 1/2/4/6/8, detuning arm at fixed width):
6/8 claims PASS** (see `results_v0.12.0.md`). Measured Dec 11,
2026. Public on GitHub.
**Score v0.13.0 (predicting the failure-mode seeds — pre-gate
classification of the w2 mislabel/detonate tail, detuning
boundary): 8/8 claims PASS** (see `results_v0.13.0.md`).
Measured Dec 12, 2026. Public on GitHub.
**Score v0.14.0 (near-threshold resolution + width-4 screen —
fine gap bins at n = 1200, w4 atypicality classifier):
6/8 claims PASS** (see `results_v0.14.0.md`). T2/T3 FAIL:
the 1.04 transition is graded over [1.02,1.04), not a step;
12 misclassifications, all amplified-side. Measured Dec 13,
2026. Public on GitHub.
**Score v0.15.0 (detonation floor + second-stage
classification — sublabel split at n = 2000, amplified
boundary shape): 7/8 claims PASS** (see
`results_v0.15.0.md`). S1 FAIL: the detonation floor is
not clean — 5/1789 cells below gap 1.09 detonate; gap
separates the modes at test AUC 0.9976. Measured Dec 13,
2026. Public on GitHub.
**Score v0.16.0 (sub-floor detonation tail + detuning
dependence of the gap scales): 3/8 claims PASS** (see
`results_v0.16.0.md`). Tail signature is bridge-channel
disagreement (AUC(-coh_max) 0.967 in-window); pilot swing
signal died; gap scales detuning-invariant on the high
side, low side degenerate. Measured Dec 13, 2026. Local
only — NOT pushed to GitHub.
Repo: https://github.com/sparkainlp-x/wormhole-cut-membrane

## Files

- `prereg.md` — v0.1.0 claims + frozen bars, written before any measurement
  (including a documented pre-measurement bar correction driven by
  linear-response theory, and the deep-think ranking of candidate
  experiments; the twist ranked first).
- `prereg_v0.2.0.md` — v0.2.0 claims + frozen bars (heating junction;
  the one-bridge-hot asymmetry ranked first).
- `prereg_v0.3.0.md` — v0.3.0 claims + frozen bars (independent-noise
  twin runs; the plateau-excess statistic, calibrated by kick=0 null
  pilots only — no signal data seen before freezing).
- `prereg_v0.4.0.md` — v0.4.0 claims + frozen bars (single-shot
  detection threshold S_needed, twist detection law, independent
  omega/noise seeding fix; deep-think ranking sanity-checked
  against the three results files; three pilot-forced bar
  corrections documented before freezing — D2 cap 64 → 512, D4
  direction reversed, D5 cap 16 → 64, D6 re-formed as a z-test).
- `wormhole.py` — core module (stdlib only): Kuramoto rings, surgery
  (cut / bridges / twist / chords), crystallization lattices, external
  observers.
- `junction_heat.py` — v0.2.0 module: junction site sets, noisy
  twin-run kick (common noise, windowed peak), per-site-noise
  crystallization.
- `independent_noise.py` — v0.3.0 module: independent-noise twin
  pairs, ensemble-mean deviation, plateau statistic, noiseless
  template amplitude.
- `detection.py` — v0.4.0 module: per-seed plateau distributions,
  S_needed (unpaired 3-sigma formula), bootstrap clear fractions,
  distribution diagnostics, log-log slope; the omega-seeding fix
  (omega seed s + 777777, independent of both noise streams) with
  the old path kept for the D6 replication check.
- `run.py` — runs all v0.1.0 measurements, writes `results.json`.
- `run_v020.py` — runs all v0.2.0 measurements, writes
  `results_v0.2.0.json`.
- `run_v030.py` — runs all v0.3.0 measurements, writes
  `results_v0.3.0.json`.
- `run_v040.py` — runs all v0.4.0 measurements, writes
  `results_v0.4.0.json`.
- `test_wormhole.py` — 9 tests, pytest, deterministic.
- `test_junction_heat.py` — 8 tests, pytest, deterministic.
- `test_independent_noise.py` — 8 tests, pytest, deterministic.
- `test_detection.py` — 11 tests, pytest, deterministic.
- `results.md` — v0.1.0 measured numbers and verdicts.
- `results.json` — v0.1.0 full measured numbers.
- `results_v0.2.0.md` — v0.2.0 measured numbers and verdicts.
- `results_v0.2.0.json` — v0.2.0 full measured numbers.
- `results_v0.3.0.md` — v0.3.0 measured numbers and verdicts.
- `results_v0.3.0.json` — v0.3.0 full measured numbers.
- `prereg_v0.5.0.md` — v0.5.0 claims + frozen bars (symmetric throat;
  the deep-think ranking of candidate symmetries; four pilot-forced
  corrections documented before freezing — antipodal peak capped by
  conservation, twist claims moved to the early window, detection
  scored at sigma_j = 0.5 only, width-detection ratio not freezable).
- `symmetric.py` — v0.5.0 module: mirror-pair bridge placement about
  an inject/read axis, symmetric twist, symmetric junction sites.
- `run_v050.py` — runs all v0.5.0 measurements, writes
  `results_v0.5.0.json`.
- `test_symmetric.py` — 12 tests, pytest, deterministic (including
  the connectivity test that proves the cuts variant disconnects
  the inject/read pocket).
- `results_v0.5.0.md` — v0.5.0 measured numbers and verdicts.
- `results_v0.5.0.json` — v0.5.0 full measured numbers.
- `prereg_v0.6.0.md` — v0.6.0 claims + frozen bars (bee
  superposition injected into the symmetric throat,
  concentrated on crystallize events; deep-think analysis of
  what the injection is and what a crystallize event is; two
  pilot-forced redesigns documented before freezing — the
  twist is not the Delta = pi injection, the coarse dip is
  phase-blind).
- `bee_superposition.py` — v0.6.0 module: two-kick injection
  with phase Delta, one-bridge-twist builder, throat edge
  list, order-deviation trajectories, two-site detection
  twin pairs.
- `run_v060.py` — runs all v0.6.0 measurements, writes
  `results_v0.6.0.json`.
- `test_bee_superposition.py` — 8 tests, pytest,
  deterministic (interference curve, twist builder, order-dip
  counting, two-site/one-site detection equivalence, A1
  replication of v0.5.0's 0.0694).
- `results_v0.6.0.md` — v0.6.0 measured numbers and verdicts.
- `results_v0.6.0.json` — v0.6.0 full measured numbers.
- `prereg_v0.7.0.md` — v0.7.0 claims + frozen bars (the
  membrane's sound: emergent tone, binaural beat, D carrying
  the beat, resonant drive vs off-resonance vs no drive; three
  pilot-forced redesigns documented before freezing —
  detuning 0.20 is chaotic so 0.10 is the scored system, the
  beat is quasi-periodic so D1 is scored on breathing not on
  a fixed-frequency fit, and the drive is invisible to the
  peak/detection).
- `sound.py` — v0.7.0 module: detuned omegas, driven
  dynamics (additive drive at the bee bridge sites,
  bridge-coupling modulation), collective frequencies,
  D time series, sinusoidal fits, periodogram peak, kick at
  time t_kick from an equilibrated state, noisy twin pairs.
- `run_v070.py` — runs all v0.7.0 measurements, writes
  `results_v0.7.0.json`.
- `test_sound.py` — 11 tests, pytest, deterministic
  (detuned omegas reproduce wh.omegas at zero detuning,
  driven step matches wh.step, fit/periodogram recovery,
  undetuned tone = mean omega, undetuned d0 peak
  replication of v0.6.0's 0.14264, noisy-pair signal/null).
- `results_v0.7.0.md` — v0.7.0 measured numbers and verdicts.
- `results_v0.7.0.json` — v0.7.0 full measured numbers.
- `prereg_v0.8.0.md` — v0.8.0 claims + frozen bars (overall
  equilibrium focus; the self-observing calibrator's lever/gain
  formula ported into the symmetric throat; sound frequency as
  an option; Phase 1 frozen D* and beat tables; pilot-forced
  design decisions documented before freezing — detune 0.05 /
  kp0 0.15, the sound null, the no-speedup null).
- `equilibrium.py` — v0.8.0 module: ported calibrator loop
  (gain 4.0, delta clip ±0.05, fine observer, anchor/coupling/
  both levers), D overlap, detuned omegas, emergent-beat
  measurement, sound-modulated bridge coupling.
- `run_v080.py` — runs all v0.8.0 measurements, writes
  `results_v0.8.0.json` and `results_v0.8.0.md`.
- `test_equilibrium.py` — 9 tests, pytest, deterministic
  (D overlap, detuned omegas, OBS delta zero, delta
  saturation, known-detune beat with bridge drag, sound
  scales bridge only, bounded/no-NaN run, time-to-band,
  late stats).
- `results_v0.8.0.md` — v0.8.0 measured numbers and verdicts.
- `results_v0.8.0.json` — v0.8.0 full measured numbers.
- `prereg_v0.9.0.md` — v0.9.0 claims + frozen bars (sound
  crystallization patterns: the spatial order field, the
  throat frustration zone, the phase-gated transmission
  follow-on; two pilots and five pilot-forced redesigns
  documented before freezing — the throat is a frustration
  zone, the sound heals it locally, mirror symmetrization
  is dead, the breathing exists undriven, the phase gate
  was inflated by a late-window confound; scored on fresh
  seeds 10-15).
- `pattern.py` — v0.9.0 module: throat edge sets by BFS
  graph distance, mirror map, thermal-crystal pattern
  aggregates (near/mid/far order, mirror asymmetry,
  beat-fit series), adjacent-extrema phase-gate kicks,
  junction-heat per-site noise.
- `run_v090.py` — runs all v0.9.0 measurements, writes
  `results_v0.9.0.json`.
- `test_pattern.py` — 8 tests, pytest, deterministic
  (edge-set partition, mirror involution, zero-state full
  order, beat-fit recovery, smoothing, junction-heat
  noise, phase-gate adjacent extrema, thermal bounds).
- `results_v0.9.0.md` — v0.9.0 measured numbers and verdicts.
- `results_v0.9.0.json` — v0.9.0 full measured numbers.
- `prereg_v0.10.0.md` — v0.10.0 claims + frozen bars (phase at
  the throat: full analysis + ranking + pilot evidence +
  re-ranking; three pilots and three verification pilots
  documented before freezing — the gate is non-monotone in
  width with a sign flip, the w=1 explosion is real dynamics
  at dt = 0.025, t_end = 700 is necessary at width 8, the
  w=1 twist pilot bug is fixed; scored on fresh seeds 20-25).
- `phase.py` — v0.10.0 module: width-aware phase gate
  (throat difference over all bridge sites), per-seed beat,
  sustained dual-phase drive and thermal-crystal aggregates.
- `run_v100.py` — runs all v0.10.0 measurements, writes
  `results_v0.10.0.json`.
- `test_phase.py` — 8 tests, pytest, deterministic (gate
  reproduces v0.9.0 exactly at width 2, published beat value,
  dual Delta = 0 drive equals the additive drive, no-drive
  thermal arm reproduces v0.9.0, phase matters).
- `results_v0.10.0.md` — v0.10.0 measured numbers and verdicts.
- `results_v0.10.0.json` — v0.10.0 full measured numbers.
- `prereg_v0.11.0.md` — v0.11.0 claims + frozen bars
  (throat-width sweep at the twist; three pilots and one
  dt = 0.025 verification pilot documented before freezing —
  the w=1 explosion and the ceilings are real dynamics, the
  w=1 amplification chain is not freezable, no ordering claim
  is frozen at sigma_j = 1.0; scored on fresh seeds 30-35 /
  50000-50255).
- `twist_width.py` — v0.11.0 module: generalized one-bridge
  twist builder (any symmetric width, twisted site guarded —
  the v0.10.0 pilot bug is unbuildable), twist site
  convention, saturation ceiling (median of peaks > 0.9),
  amplification ratio.
- `run_v110.py` — runs all v0.11.0 measurements, writes
  `results_v0.11.0.json`.
- `test_twist_width.py` — 7 tests, pytest, deterministic
  (twist-site convention, offsets, the v0.10.0 bug raises,
  width-2 graph identical to the v0.6.0 builder, ceiling
  median robustness, amplification, twist peak regression
  1.4039).
- `results_v0.11.0.md` — v0.11.0 measured numbers and verdicts.
- `results_v0.11.0.json` — v0.11.0 full measured numbers.
- `prereg_v0.12.0.md` — v0.12.0 claims + frozen bars (the
  gate-size law; pilots on seeds 0-5 documented before freezing —
  detuning > 0.10 unlocks chaos at every width, matched-gap sign
  split between w2 and w4; scored on fresh seeds 36-47,
  robustness 48-59).
- `gate_law.py` — v0.12.0 module: gate generalized over width
  (incl. new width 6) and detuning (reproduces phase.gate_width
  exactly at detuning 0.10, widths 1/2/4/8), gap/swing
  definitions, Pearson/Spearman/OLS law statistics.
- `run_v120.py` — runs all v0.12.0 measurements, writes
  `results_v0.12.0.json` (deterministic re-run byte-identical;
  `--seeds 48-59 --out /tmp/...` for the robustness block).
- `test_gate_law.py` — 10 tests, pytest, deterministic (width-6
  sites, exact v0.10.0 reproduction, beat match, gap definitions,
  detuning moves gap down, Spearman ties, OLS, law stats).
- `results_v0.12.0.md` — v0.12.0 measured numbers and verdicts.
- `results_v0.12.0.json` — v0.12.0 full measured numbers.
- `prereg_v0.13.0.md` — v0.13.0 claims + frozen bars (predicting
  the failure-mode seeds; pilot on the 30 already-measured
  v0.10.0/v0.12.0 cells documented before freezing; scored on
  fresh seeds 60-155, fit/test split by seed, robustness
  200-247).
- `failure_predict.py` — v0.13.0 module: w2 gate cell with
  pre-kick predictors (gap, beat, realized detuning, swing,
  early gap, D amplitude, ring order, extremum time/sharpness,
  coherence), frozen failure label, Mann-Whitney AUC, composite
  score, threshold metrics.
- `run_v130.py` — runs all v0.13.0 measurements, writes
  `results_v0.13.0.json` (deterministic re-run byte-identical;
  `--robust --out /tmp/...` for the robustness block).
- `test_failure_predict.py` — 8 tests, pytest, deterministic
  (exact gate_law reproduction, frozen label bands, predictor
  presence, AUC ties, swing atypicality, composite, threshold
  metrics).
- `results_v0.13.0.md` — v0.13.0 measured numbers and verdicts.
- `results_v0.13.0.json` — v0.13.0 full measured numbers.
- `prereg_v0.14.0.md` — v0.14.0 claims + frozen bars
  (near-threshold resolution + width-4 screen; falsification
  criteria in advance; seed 300 timing probe disclosed and
  excluded; Arm A seeds 301-1500, Arm B 2001-2192,
  robustness 3001-3400 / 4001-4096).
- `threshold_screen.py` — v0.14.0 module: gap bins aligned
  to 1.04, transition width, AUPRC, label-shuffled nulls,
  w4 failure-analog/atypical labels, fit-half threshold
  estimation. The 1.04 rule is never re-fit.
- `run_v140.py` — runs all v0.14.0 measurements, writes
  `results_v0.14.0.json` (deterministic re-run byte-identical;
  `--robust --out /tmp/...` for the robustness blocks).
- `test_threshold_screen.py` — 10 tests, pytest,
  deterministic (AUPRC, shuffled null, transition width
  step/graded, bin alignment, w4 labels, threshold
  estimation, Spearman, Wilson).
- `results_v0.14.0.md` — v0.14.0 measured numbers and verdicts.
- `results_v0.14.0.json` — v0.14.0 full measured numbers.
- `prereg_v0.15.0.md` — v0.15.0 claims + frozen bars
  (detonation floor + second-stage classification;
  falsification criteria in advance; pilot = v0.14.0 Arm A
  cells; scored seeds 5001-7000, robustness 7001-7800).
- `second_stage.py` — v0.15.0 module: failure-class
  selection, frozen-direction predictor scores, logistic
  boundary fit (IRLS) + bootstrap CI, sublabel rate bins.
  The 1.04 / 1.09 bounds are never re-fit.
- `run_v150.py` — runs all v0.15.0 measurements, writes
  `results_v0.15.0.json` (deterministic re-run byte-identical;
  `--robust --out /tmp/...` for the robustness block).
- `test_second_stage.py` — 7 tests, pytest, deterministic
  (failure-class selection, frozen directions, logistic
  recovery, bootstrap CI, rate bins, frozen bounds).
- `results_v0.15.0.md` — v0.15.0 measured numbers and verdicts.
- `results_v0.15.0.json` — v0.15.0 full measured numbers.

## Run

```sh
python3 -m pytest test_wormhole.py test_junction_heat.py test_independent_noise.py test_detection.py test_symmetric.py test_bee_superposition.py test_equilibrium.py test_sound.py test_pattern.py test_phase.py test_twist_width.py test_gate_law.py test_failure_predict.py test_threshold_screen.py test_second_stage.py -q
python3 run.py
python3 run_v020.py
python3 run_v030.py
python3 run_v040.py
python3 run_v050.py
python3 run_v060.py
python3 run_v070.py
python3 run_v080.py
python3 run_v090.py
python3 run_v100.py
python3 run_v110.py
python3 run_v120.py
python3 run_v130.py
python3 run_v140.py
python3 run_v150.py
```

(Note: prior versions document Python 3.11; this VM has 3.12 only.
The package is stdlib-only and the full suite passes 134/134.)

## Headline findings (measured)

v0.1.0:

- The twist works: a pi-offset (repulsive) bridge transmits the kick
  with flipped sign — mean signed fidelity -1.506, and it AMPLIFIES
  the kick to 1.5x (per-seed up to -2.87).
- The throat does NOT beat a single bridge: transit and peak fidelity
  are identical to 4 decimals (0.222). The second channel is dead
  weight for the peak — the direct path sets it before the second path
  arrives.
- The chord is the true shortcut: finite transit vs non-arrival, peak
  0.143 vs 0.0001 (no chord, within the T = 20 window).
- 3D melts later than 2D (sigma* 0.882 vs 0.764) and calibrates at
  lower coupling (kappa 0.862 vs 1.288 for target order 0.80).
- Observer synergy is large: pooled accuracy 1.000 vs best single
  0.650; pooled blind fraction 0.000 vs 0.308. Coverage beats
  precision — the fine-narrow observer alone is worst (0.275).
- The wormhole helps the single observer a little on the joint task
  (synergy reward 0.800 -> 0.733) but does NOT leak the order
  parameter across rings (X1 fails: +0.034 vs a 0.10 bar). Phase
  leaks; amplitude does not.

v0.2.0 (heating junction):

- Junction heat does NOT kill throat transmission: peak flat
  (0.222 -> 0.229) up to sigma_j = 1.0. The junction is the strong
  point, not the weak one — the pulse rides the coupling through the
  hot junction (common-noise twin runs: the noise cancels to first
  order). Above ~1.5 the kick-response measurement breaks down into
  chaotic twin-run divergence (late_max up to 1.84).
- One bridge hot = both hot (0.237 vs 0.229): the cold spare bridge
  carries nothing. Redundancy is nil, measured twice over.
- The twist keeps flipping under heavy heat: signed fidelity -0.831
  at sigma_j = 0.5, still -0.542 at 2.0 — but per-seed reliability
  collapses to a coin toss (6/6 negative at 0.5, 3/6 at 1.5).
- Junction heat does not melt the rings (r = 0.488 at sigma_j = 2.0
  vs 0.143 for uniform sigma = 2.0), but matched-total-power uniform
  heat does NOT order them more either (0.466): the winding-state
  base dominates both arms.
- Localized heat melts cells far less than uniform heat (2D 0.809 vs
  0.151 at sigma = 2.0); the 3D advantage holds at the junction
  (0.904 vs 0.816 at sigma_j = 1.0). 2D local order is non-monotone
  (0.775 at 1.5, up to 0.809 at 2.0) — motional-narrowing hypothesis,
  untested.
- Observer synergy survives junction heat (throat reward 0.733 at
  sigma_j = 1.0) and the throat still shrinks the reward at 0.5 and
  1.0 — but the shrinking reverses at 2.0.

v0.3.0 (independent-noise twin runs):

- **The immunity is real.** The pulse survives independent noise
  EXACTLY: plateau excess 0.219 at sigma_j = 0.25 and 0.50, 0.212 at
  1.0, against a noiseless plateau of 0.219. The v0.2.0 hypothesis
  that the immunity was a common-noise artefact is falsified on every
  count (I1, I2, I3 all fail). The pulse is a linear response:
  zero-mean noise adds variance, not bias, and the 256-seed ensemble
  mean removes the variance. What noise destroys is single-shot
  detectability, not the pulse — the per-seed peak at sigma_j = 1.0
  is 1.277 (pure noise) while the ensemble excess is 0.212.
- The throat pulse is flat to sigma_j = 1.0, degrades at 1.5 (0.156)
  and dies at 2.0 (0.050). Junction vs uniform-matched heat are
  identical at 1.0 (0.212 vs 0.219) but split wide at 2.0 (0.050 vs
  0.219): the junction becomes the weak point only at 2.0.
- The twist degrades smoothly, not suddenly: excess −0.527, −0.492,
  −0.356, −0.133, −0.024 across sigma_j = 0.25–2.0 (noiseless
  −0.537). It outlasts the straight bridge at 1.0 (I5 passes) but
  does not die by 1.0 (I4 fails on the second half). Nonlinear
  amplification is noise-sensitive where the linear pulse is not.
- Divergence under independent noise is worse per-seed (late_max
  3.13 at 1.5, near pi, vs 0.90 common-noise) but incoherent: the
  ensemble-mean late max stays ~3.3x quieter (I6, I7 pass).
- Motional narrowing falsified in plateau form: 2D local order humps
  (0.775 → 0.809 → 0.792) then falls to 0.713 at sigma = 3.0 (I8, I9
  fail).
- The far-heat arm is EXACTLY noiseless (excess 0.2192, null 0.0000):
  antipodal noise must diffuse ~24 sites (~576 time units) to reach
  the read site, far longer than the [0, 1] window.
- Methods note: the kick=0 null plateau is not exactly zero (±0.04,
  up to +0.18 at S=64) because omega and base-run noise share rng
  seed s; the plateau excess cancels it (controls land exactly on
  the noiseless value). A future version should seed omega and noise
  independently.

v0.4.0 (single-shot detection threshold):

- **The detection law is S_needed ∝ sigma_j².** Throat pulse:
  S_needed = 11 / 45 / 193 / 712 at sigma_j = 0.25 / 0.5 / 1.0 /
  1.5 — quadrupling per doubling of sigma (log-log slope 2.067),
  because per-seed plateau variance scales as sigma² while the
  signal stays flat at ~0.22. At 1.5 even the full 256-run batch
  only reaches z = 1.80: detection dies before the signal does
  (excess still +0.160). Bootstrap verifies the analytic law:
  clear fraction at S = S_needed is 0.45–0.58 (≈ 0.5, as designed)
  on every scored arm.
- **The twist is cheaper to detect than the pulse** (155 vs 193
  runs at sigma_j = 1.0; 28 vs 45 at 0.5): its 1.7x larger plateau
  signal outweighs its 1.5x larger per-seed spread. Same sigma²
  scaling (slope 2.234). At 2.0 the flip is dead (excess −0.019).
- **The seeding fix is confirmed and nearly a null operation.**
  Omega seed s + 777777, independent of both noise streams: the
  null moves by 0.0002, the headline excesses by ≤ 0.0012, and the
  old path reproduces v0.3.0 EXACTLY (throat +0.2125, twist
  −0.3560). The v0.3.0 null offset was sampling fluctuation (SE
  ~0.044 at S = 256), not a seeding artefact.
- **Design matters more than the pulse.** One common-noise pair
  detects the pulse (paired S_needed = 1, paired plateau sd 0.002
  at sigma_j = 0.25); 193 independent runs are needed for the same
  3-sigma bar. v0.2.0's 6-seed detection and v0.3.0's 256-seed
  requirement are the same physics under two noise accountings.
- Per-seed plateau distributions are platykurtic (excess kurtosis
  −0.06 to −0.95), not heavy-tailed — the 3-sigma formula's
  Gaussian assumption is safe here.

v0.5.0 (symmetric throat):

- **The symmetry works — 8/8 claims PASS.** Inject/read on the
  mirror axis between two mirror bridges (axis 1, two exactly-equal
  3-hop channels): the throat beats a single bridge on peak
  fidelity 1.69x (v0.1.0's ratio was 1.00) and on transit (0.67x
  the time to 0.02 rad). Width 4 peaks 1.79x the single bridge;
  width 8 saturates (0.0738 vs 0.0735).
- The symmetric twist flips the sign (early-window signed -1.35)
  with a 2.13x two-channel addition at fixed early time
  (dev(2.0) ratio 2.02–2.24 per seed). The flip is detectable in
  128 runs at sigma_j = 0.5 (bootstrap 0.55 at S_needed, in gate)
  vs 647 for the straight pulse; the single twist needs 155.
- The gain is geometric, not coupling: doubling the single
  bridge's coupling changes the peak by 0.3% (ratio 1.003).
- **Falsified theory note:** the prereg's frustration-parity
  argument (two pi-offsets are gauge-removable, so the symmetric
  twist is benign) fails on scored seeds — the w2 twist grows
  late to -2.88 on 4/6 seeds, like the single twist. The gauge
  move relocates the pi's onto ring edges, which can themselves
  go unstable. The early-window claims stand; the parity story
  does not. The single-twist instability is seed-dependent (grows
  on 2/6 scored seeds, not at all on 3/6); the dt = 0.025 re-run
  confirms the growth is real dynamics, not an Euler artifact.
- Antipodal geometry (25-hop channels): the symmetry halves
  transit time (t(0.005) 86 vs 172) while the peak is capped by
  conservation at 1/96. The old v0.1.0 throat at the antipode is
  fastest (69) because its short channel is 23 hops; the old
  single never arrives — its cut forces a 73-hop path, confirmed
  by an omega = 0 re-run that reproduces all three numbers
  exactly (pure topology, no disorder effect).
- Detection cost has a minimum at width 2 (S_needed at 0.5: w1
  1756, w2 647, w4 715) — extra bridges add hot noise sites
  faster than signal. At sigma_j = 1.0 nothing is detectable at
  S = 256 (S_needed 2425–3993).
- Cuts disconnect the throat: the w2+cuts peak is 0.2500 = 1/4,
  the kick's phase conserved inside the isolated 4-node pocket
  {A1, A2, B1, B2} — a disconnection artifact, not a throat
  effect.

v0.6.0 (bee superposition in the symmetric throat, crystallize
events):

- **The bee superposition is real in this membrane — 8/8 claims
  PASS.** Two simultaneous kicks at the mirror bridge sites with
  relative phase Delta interfere exactly as (1 + cos Delta) / 2:
  peak ratios 1.0, 0.5, 0.0, 0.5, 1.0 for Delta = 0, pi/2, pi,
  3pi/2, 2pi. The minimum at Delta = pi cancels to 5e-05 despite
  per-seed omega disorder. The constructive peak doubles the
  single kick exactly (ratio 1.999).
- **The crystallize dip counts kicks, blind to phase.** The
  noiseless order dip is exactly -6/98 edges for a double kick
  and -3/98 for a single kick, identical for Delta = 0 and
  Delta = pi — order counts |dphi|, so the phase does not enter.
  Only the signed read-site deviation sees the interference.
  Thermal dilution: at sigma = 0.5 the same injection writes a
  shallower defect (ratio 0.722; base order 0.488).
- **The twist is not the injection pi.** The same "pi" written
  into one bridge coupling instead of into the kick does not
  cancel — it amplifies 7.2x the constructive peak and flips
  sign on all six seeds (per-seed peaks bimodal: four seeds
  saturate at ~1.405, two stay at 0.22-0.34).
- Detection follows the doubled signal: S_needed = 166 at
  sigma_j = 0.5 for the superposed pulse (vs 647 for the
  single w2 pulse, ratio 3.9 as the 3-sigma formula predicts);
  the destructive minimum is undetectable (S_needed ~8e8,
  z = 0.00 at 256).

v0.7.0 (the membrane's sound — emergent tone, binaural beat,
D carrying the beat, resonant drive):

- **The sound EXISTS but does not help — 3/8 claims PASS.**
  The tone is real and pulled by the throat: each ring's
  collective frequency is dragged ~0.028 rad/time toward
  the other's at kappa = 1.0 (shifts exactly equal and
  opposite, monotone in kappa), and the beat is slowed
  from the 0.0986 detuning to 0.0424 (shrinking with
  kappa, not locked). D breathes at the beat (sd 0.097,
  range 0.383, periodogram hump centred 0.026-0.052), and
  the bee superposition's phase shows up in D's beat phase
  (Delta = 0 shifts it 0.0026 rad vs 0.0005 for Delta = pi,
  ratio 5.2x).
- **D1 FAILS on its undetuned half only** (the detuned
  halves pass with margin): the undetuned control's D sd
  is 0.022 vs the <= 0.01 bar -- the bar was set from a
  single pilot seed, and the scored seeds' sampling
  detuning (up to 0.009) makes even the "undetuned" D
  breathe. The 4.4x contrast stands; the bar does not move.
- **The resonant drive is a clean null on all four R
  claims.** Peak ratio 1.002 (bar 1.2x) at every frequency
  and amplitude; order gain +0.007 (bar +0.05), not
  beat-specific; S_needed 192 vs 193 undriven (diff and sd
  identical to three decimals); bridge modulation shifts
  the beat LESS at the beat frequency than off it
  (+0.0019 vs +0.0097). The throat nearly locks and
  releases the mismatch in occasional 2pi slips (~1 per
  500 time units on some seeds). The pulse itself is clean
  at detuning 0.10 (peak 0.133) but decays over ~20 time
  units; at detuning 0.20 it explodes seed-chaotically
  (peaks 0.45-2.33, dt = 0.025 confirms real dynamics).

v0.8.0 (overall equilibrium focus — the calibrator formula
ported into the membrane, sound as an option):

- **The calibrator's formula ports cleanly — 8/8 claims
  PASS.** The self-observing calibrator's loop (gain 4.0,
  delta clip ±0.05, fine observer; anchor and coupling levers)
  stabilizes D in the symmetric wormhole: var ratio BOTH
  0.853 / 0.823 (sigma 0.1 / 0.3), mean 0.838, and holds the
  frozen target to mean |offset| 0.0002. The equilibrium
  survives junction heat (var ratio 0.894 at sigma_j = 0.5).
- **The multiplicative law holds in a second system.** Anchor
  0.861 x coupling 0.971 = 0.836 against both 0.838 measured
  (diff 0.002) — the calibrator's 0.956 x 0.958 = 0.9158 ~=
  0.9159, reproduced in a membrane with a wormhole throat
  instead of a stored pattern. Both beats anchor by 0.023.
- **The sound is a clean null — twice.** Resonant sound
  (bridge coupling breathing at the emergent beat, 0.078-0.083)
  does not tighten D beyond the loop (res/BOTH 0.999,
  off/BOTH 0.996), and does not entrain the free membrane's
  beat (relative-phase slope 0.0477 vs 0.0476 free, residual
  sd identical). Even at 4x amplitude the sound moves nothing.
  A 2-edge perturbation cannot steer a 96-site global average.
- **The loop does not speed the approach.** Time-to-band
  ratio BOTH/OBS 0.887 (15.89 vs 17.91) — the approach is
  relaxation-limited; the loop only trims fluctuations.
  The free beat itself slows over time (0.077 in [15, 30] to
  0.0476 in [150, 250]) as the bridge drags the rings
  together; the emergent beat is 0.76x the imposed detuning.

v0.9.0 (sound crystallization patterns — the spatial order
field, the throat frustration zone, phase-gated
transmission):

- **The sound shapes the pattern, not the average — 8/8
  claims PASS.** Undriven, the membrane does not
  crystallize uniformly: the throat is a frustration zone
  (near order 0.330 vs far 0.517, contrast -0.186),
  because the bridges force two detuned tones to meet.
  The resonant (beat) drive heals that frustration
  locally — near order +0.052, far +0.015 — and the
  healing is beat-specific (the tone heals only +0.015)
  and survives extra junction heat (+0.023). The healing
  is a gradient outward from the throat (near +0.052, mid
  +0.038, far +0.015), not a sharp boundary.
- **The near-throat order breathes at the beat, with no
  drive at all.** Beat-fit amplitude 0.047 near vs 0.014
  far (difference +0.033): the beat itself moves the
  throat frustration, 3.3x more near the throat than far
  from it.
- **Phase-gated transmission is real and tight.** A kick
  launched at the beat's peak phase transmits 5.9% higher
  than one launched at its trough (mean peak difference
  +0.0071, ratio 1.059), on 6/6 fresh seeds, with the
  per-seed differences in a strikingly tight band (+0.0061
  to +0.0089). The D-max/D-min labelling tracks the throat
  phase difference (-0.812 vs -0.971 rad). Two honest
  limits sit inside the passes: P3 is thin (the far gain
  +0.015 sits 0.005 inside its band — the healing leaks),
  and P6 has one negative seed under junction heat.

v0.10.0 (phase at the throat):

- **The phase gate is non-monotone in width — 9/9 claims
  PASS.** Chaos at width 1 (per-seed diffs -1.49 to +0.026,
  sd 0.673 vs 0.012 at width 2; 3/6 scored seeds detonate
  to -1.2..-1.5, sign-flipped, through a single bridge);
  the gate at width 2 (+0.0143, twice v0.9.0's mean, 6/6
  positive); REVERSAL at width 4 (-0.0020, 6/6 negative,
  sd 0.0005 — the tightest effect in the arc); death at
  width 8 (mean |diff| 1e-5, exact). Mechanism: the beat
  shrinks 0.043 -> 0.030 and the throat phase gap collapses
  0.90 -> 0.24 as the throat widens — the throat locks and
  the gate goes with it. Exploratory: the w=2 gate size
  tracks the throat phase gap monotonically.
- **The sustained drive's phase writes into the crystal.**
  Delta = 0 heals (+0.046 at A = 0.5, +0.087 at A = 1.0,
  monotone dose, no sweet spot, far ~6x behind); Delta = pi
  ANTI-heals (-0.009 at A = 0.5, 5/6 negative) — but the
  anti-healing is noisier than the healing and washes out
  at A = 1.0 (3/3 split). The transient kick's
  phase-blindness (v0.6.0 C1) does NOT extend to the
  persistent drive: transient vs persistent is the
  distinction.

v0.11.0 (throat-width sweep at the twist):

- **The twist's width story — 8/8 claims PASS.** Amplification
  falls with width (39x at w1, 12x at w2, 8.6x at w4, 8.4x at
  w8) and the saturation ceiling falls with width (2.27 at w1,
  1.40 at w2, 1.03 at w4, 0.99 at w8); the ceiling gaps
  reproduced the pilot's to three decimals on fresh seeds.
  The sign flips at every width on every seed (24/24
  negative signed[0,5]).
- **The w=1 twist detects cheapest — 215 runs at sigma_j =
  0.5** (vs 473 / 501 / 745 at widths 4 / 2 / 8), with the
  bootstrap clear fraction at S_needed exactly 0.495 — the
  theoretical 0.5. The w=1 lead answers v0.10.0's question
  (a) YES on fresh seeds.
- **At sigma_j = 1.0 the twist is dead at every width.**
  S_needed 2438 / 11632 / 40406 / 73276, no width clearing
  even z = 1 at the full batch. The twist's detection cost
  grows as sigma^3.5 (log-log slope 3.50 at w1), not the
  v0.4.0 sigma^2 law: its diff collapses with noise instead
  of staying flat.
- **Two pilot readings did not survive scored seeds — both
  S=64 noise artifacts.** The w=1 ceiling EXISTS (four of
  six scored seeds saturate at ~2.27, the highest ceiling,
  cluster range 0.007); and the twist DOES buy detection at
  widths 2 and 4 (S_needed 501 / 473 vs the straight 647 /
  715). Bimodality is per-seed, not per-width: the same
  three seeds saturate at every width.

v0.12.0 (the gate-size law):

- **Within a width, gate size tracks the throat phase gap;
  across widths, the gap does not explain the sign — 6/8 claims
  PASS.** At matched gap (~0.37-0.41, moved by detuning at
  fixed width) the w2 gate is positive (+0.00199) and the w4
  gate is negative (-0.00152), on both seed blocks (L6). The
  width-4 reversal is a channel-structure effect, not a
  gap-size effect.
- **The w4 reversed law is the tightest in the arc:** rho
  -0.937, slope -0.0193, 12/12 negative; it decays smoothly
  through w6 (-0.00025, 12/12 negative) to the w8 death
  (mean |diff| 4e-6, 12/12 yield) — no flip back (L3/L4/L5).
- **The all-seeds w2 law FAILED (L1, L7, both seed blocks).**
  The typical seed obeys it tightly (11/12 scored seeds: rho
  +0.991, slope +0.0345; 10/12 robustness: rho +0.903, slope
  +0.0418), but ~1-2 seeds in 12 at detuning 0.10 mislabel
  the beat extrema or detonate (seed 36 diff -0.066; seed 57
  diff -2.529), and means/OLS over all seeds do not survive
  them. At detuning <= 0.075 no w2 cell explodes (48/48 small
  positive, within-cell rho +0.83..+0.99). The honest law is
  conditional, with a seed-level failure mode whose rate grows
  with detuning.

v0.13.0 (predicting the failure-mode seeds):

- **The failure seeds are predictable before the gate is
  measured — 8/8 claims PASS.** Throat gap at the D-max kick
  above the pilot-frozen 1.04 rad classifies failure with no
  errors on 96 fresh scored seeds (AUC 1.000 test half, recall
  and precision 10/10) and 48 robustness seeds (5/5). Across
  pilot + scored + robustness (174 cells, 26 failures) the
  threshold has never misclassified a seed.
- **The omega draw nearly decides it alone:** realized
  detuning AUC 0.955 (test) / 1.000 (robustness); beat 0.966,
  swing atypicality 1.000, composite 0.971. One mechanism read
  nine ways — high-realized-detuning draws reach the kick with
  the throat misaligned past ~1.04 rad. Near-throat coherence
  does not predict (AUC ~0.4).
- **The conditional law becomes a screened law:** on
  gap <= 1.04 seeds rho(diff, gap) = +0.966, slope +0.048
  (n = 79). Failure rate at detuning 0.10 is 17/96 = 0.177;
  the detuning window is bounded both sides — clean 0/48 at
  0.075, total failure 48/48 at 0.125, and a locking
  (non-yield) tail 6/48 at 0.050.

v0.14.0 (near-threshold resolution + width-4 screen):

- **1.04 is not a sharp boundary — 6/8 claims PASS, T2/T3
  FAIL as frozen.** At 1200 fresh w2 seeds the transition is
  graded over gap [1.02,1.04) (failure rate 0.562, 9/16);
  the frozen rule misclassifies 12 seeds, every one on the
  amplified label edge (diff just over 0.020); recall 0.949,
  precision 0.995. The v0.13.0 exactness was small-sample
  sparsity. Gap as a ranking screen stays near-perfect:
  AUC 0.9996, AUPRC 0.998 (shuffled null 0.50 / 0.18), and
  detonating failures keep a clean gap floor (none below
  1.095).
- **Width 4 has its own screen — and a detonation tail.**
  Atypicality (diff <= -0.004) is gap-screenable on the w4
  scale: fit threshold 0.5088, test AUC 0.995, AUPRC 0.967,
  recall 0.80 / precision 0.889. The constant 1.04 does not
  transfer (w4 gaps 0.357..0.562); the screen concept does.
  Failure-analog rate 4/192 = 0.021 — rare w4 detonations
  at gap ~0.52 that the 12-seed pilot could not see.
- Robustness blocks replicate the same 6/8, including both
  FAILs, the graded bin, and the w4 tail.

v0.15.0 (detonation floor + second-stage classification):

- **The modes separate; the floor does not — 7/8 claims
  PASS, S1 FAIL as frozen.** Within the failure class
  (gap > 1.04, n = 328), gap separates amplified from
  detonating out-of-sample at test AUC 0.9976 (AUPRC
  0.997, null 0.50/0.51); swing 0.9686, realized detuning
  0.8296, coherence null on the scored block (0.5147;
  robustness 0.7302 — not robust). The amplified boundary
  is logistic: midpoint 1.0264 (CI [1.0228, 1.0306]),
  10-90% width 0.0259.
- **Detonation is a rate law, not a floor.** 5/1789 cells
  below the frozen 1.09 bound detonate (four deeply;
  minimum negative gap 0.978), robustness adds a sixth.
  Rate by gap: ~0.3% below 1.09, 0.152 at [1.10,1.12),
  0.886 at [1.12,1.14), 1.000 above 1.14; dominance
  151/156 = 0.968 at gap >= 1.12. The pilot's clean floor
  was small-sample luck at a ~0.3% tail rate.

v0.16.0 (sub-floor tail + detuning-dependence of scales):

- **3/8 claims PASS; the FAILs are the information.** The
  tail replicates (5 detonators in 310 window cells, rate
  0.0161) and its fixed-gap signature is bridge-channel
  disagreement: AUC(-coh_max) = 0.967 in-window, AUPRC
  0.214 vs prevalence 0.0161. The pilot's swing signal
  (AUC 0.954) died on fresh seeds (0.470), the composite
  built on it fails its AUPRC bar, and gap is not spent
  inside the window (AUC 0.916).
- **Gap scales are detuning-invariant on the high side.**
  Detuning 0.10 -> 0.11 moves failure rate 0.17 -> 0.71
  while M_amp (1.0264 -> 1.0274), M_det (1.1184 ->
  1.1183) and separation move by <= 0.001. At detuning
  0.09 the transition region empties (9 failures/1000),
  so low-side scale claims fail by estimator degeneracy,
  not by measured shift.

## Honest limits

- "Wormhole" is a topology metaphor: a shortcut/bridge made by
  cut-and-reglue surgery on a phase-oscillator membrane. No claims
  about real wormholes, spacetime, gravity, quantum mechanics, brains,
  or living systems. No claims about consciousness or experience.
  No Phi as a consciousness measure. D is geometric overlap only.
- The twist is implemented as a pi phase offset on the bridge coupling
  — a modelling choice, not derived from geometry.
- The two-bridge throat fuses two rings into one 96-cycle; its
  advantage over a single bridge would be parallel-channel conductance,
  not graph distance. The single-ring chord is the true distance
  shortcut.
- Rings equilibrate into winding states from random init (order ~0.5);
  surgery does not destroy order, but there was little order to
  destroy (see `results.md`, W3).
- "Non-arrival" for the no-chord control means within the T = 20
  window; diffusive transit to the antipode would take ~300 time units.
- Every number is tagged measured / synthetic / target in `results.md`.
  Negative results stay in the record.

## License

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
SPDX-License-Identifier: AGPL-3.0-only. See `LICENSE`.
