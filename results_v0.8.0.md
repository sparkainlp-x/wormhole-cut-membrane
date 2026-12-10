# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# Results — wormhole-cut-membrane v0.8.0: overall equilibrium focus

The calibrator formula ported into the symmetric wormhole, sound as an option. Measured Dec 10, 2026. Local only — NOT pushed to GitHub.

**Score: 8/8 claims PASS.** Tests: see README.

Classical toy only. "Sound" = an oscillatory drive at frequency f in toy time units — NOT real acoustic sound. No claims about real hearing, real brains, healing, consciousness, or self-awareness. D is geometric overlap. No Phi.

## System (measured)

Symmetric throat w2 (bridges {0, 2}, axis 1), N = 48, kappa = 1.0, dt = 0.05, T = 250, all-zero init. Rings detuned (mean omega +0.05 ring A, -0.05 ring B, spread 0.05). Ported loop: gain 4.0, DELTA_MAX 0.05, SIGMA_OBS 0.02, kp0 = 0.15. D* frozen per (seed, sigma) from Phase 1 (prereg_v0.8.0.md). Sound: bridge coupling x (1 + 0.05 sin(omega_b t)), omega_b per-seed emergent beat (0.078-0.083). Late window [150, 250]. Scored seeds 10-19.

## Var ratios vs OBS (late-window D variance)

| arm | sigma 0.1 | sigma 0.3 | heat 0.5 |
|---|---|---|---|
| BOTH | 0.853 | 0.823 | 0.894 |
| ANCHOR | 0.865 | 0.858 | — |
| COUPLING | 0.984 | 0.957 | — |
| BOTH+resonant | 0.852 | — | — |
| BOTH+off-res. | 0.850 | — | — |

## Claims

- **E1 — PASS.** value 0.8381, bar 0.95. mean var ratio BOTH 0.853 / 0.823
- **E2 — PASS.** value 0.0233, bar 0.002. anchor 0.861 - both 0.838
- **E3 — PASS.** value 0.0020, bar 0.01. both 0.838 - product 0.836
- **E4 — PASS.** value 0.8529, bar 1.0. max var ratio BOTH
- **E5 — PASS.** value 0.0002, bar 0.001. mean |offset| BOTH
- **E6 — PASS.** value 0.999 / 0.996, bar [0.90, 1.10]. res/BOTH 0.999 off/BOTH 0.996
- **E7 — PASS.** value 0.8872, bar [0.70, 1.40]. t_band BOTH 15.89 / OBS 17.91
- **E8 — PASS.** value 0.8941, bar 0.95. var ratio BOTH at sigma_j=0.5

## Notes

Full per-seed numbers in `results_v0.8.0.json`.
