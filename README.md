# wormhole-cut-membrane v0.4.0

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
- `results_v0.4.0.md` — v0.4.0 measured numbers and verdicts.
- `results_v0.4.0.json` — v0.4.0 full measured numbers.

## Run

```sh
python3 -m pytest test_wormhole.py test_junction_heat.py test_independent_noise.py test_detection.py -q
python3 run.py
python3 run_v020.py
python3 run_v030.py
python3 run_v040.py
```

(Note: prior versions document Python 3.11; this VM has 3.12 only.
The package is stdlib-only and the full suite passes 36/36 on 3.12.)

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
