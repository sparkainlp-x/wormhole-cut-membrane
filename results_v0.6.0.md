# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.6.0 — results (measured)

Bee superposition injected into the symmetric wormhole,
concentrated on crystallize events. Measured Dec 10, 2026.
Local only — NOT pushed to GitHub.

**Score: 8/8 claims PASS.** Tests: 56/56 (48 prior + 8 new).
Runtime 21.1 s. Prereg: `prereg_v0.6.0.md` (frozen bars, written
before the scored run; two pilot-forced redesigns documented
there — the twist is not the Delta = pi injection, and the
coarse crystallize dip is phase-blind). Full numbers:
`results_v0.6.0.json`.

Classical toy only. "Bee superposition", "wormhole", "symmetry",
"crystallize" are model metaphors. No claims about real bees,
real microtubules, real quantum superposition, real wormholes,
spacetime, gravity, quantum mechanics, brains, or living systems.

## System (measured)

Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48, kappa =
1.0. Injection: two simultaneous kicks at the mirror bridge
sites A0 = 0 (+1.0 rad) and A2 = 2 (+cos(Delta) * 1.0 rad),
read at B1 = 49. Noiseless arms: twin runs, seeds 0-5, dt =
0.05, T = 20. Crystallize arms: order = fraction of the 98
graph edges with wrapped |dphi| <= 0.3 rad. Thermal arm:
equilibrated from random init at sigma = 0.5, T_eq = 20,
dt = 0.1, then common-noise twin with junction noise sigma =
0.5. Detection arms: independent-noise twin pairs, seeds
40000-40255 (S = 256), plateau window [2, 5], T = 6.0,
omega seed s + 777777, noise seeds s and s + 10000.

## Group 1 — Bee interference in the symmetric throat (noiseless)

| arm | peak | signed[0,5] | signed[0,20] | dev(2.0) |
| --- | --- | --- | --- | --- |
| Delta = 0 | 0.14264 | +0.14264 | +0.14264 | +0.14256 |
| Delta = pi/2 | 0.07135 | +0.07135 | +0.07135 | +0.07130 |
| Delta = pi | 0.00005 | +0.00002 | +0.00002 | +0.00000 |
| Delta = 3pi/2 | 0.07135 | +0.07135 | +0.07135 | +0.07130 |
| Delta = 2pi | 0.14264 | +0.14264 | +0.14264 | +0.14256 |
| single at A0 | 0.07135 | +0.07135 | +0.07135 | +0.07130 |
| single at A1 | 0.06938 | +0.06938 | +0.06938 | +0.06636 |
| one-bridge twist, kick A1 | 1.03001 | -0.62424 | -1.03001 | -0.14465 |

- **B1 (superposed addition): PASS.** peak(Delta = 0) /
  peak(single at A0) = 0.14264 / 0.07135 = 1.999 >= 1.5
  (bar). The two in-phase waves add exactly: the peak is
  deterministic to 4 decimals across seeds (0.14258-0.14267).
- **B2 (interference minimum): PASS.** peak(Delta = pi) /
  peak(Delta = 0) = 0.00005 / 0.14264 = 0.0004 <= 0.25 (bar).
  Per-seed peaks 2e-05 to 7e-05 — the cancellation is exact to
  5e-05 despite per-seed omega disorder. This is the bee
  geometric-interference minimum (bee claim 3's dm = 3
  analogue) realised in the membrane.
- **B3 (visibility curve + phase-wrap return): PASS.**
  peak(Delta = pi/2) / peak(Delta = 0) = 0.500, in [0.35,
  0.65] (bar); peak(Delta = 2pi) / peak(Delta = 0) = 1.000
  >= 0.8 (bar). The curve follows (1 + cos Delta) / 2 exactly:
  1.0, 0.5, 0.0, 0.5, 1.0. Delta = pi/2 and 3pi/2 are the
  single kick at A0 by construction (cos = 0) and reproduce
  it to 5 decimals; Delta = 2pi reproduces Delta = 0 exactly.
- **B4 (twist is not the injection pi): PASS.** peak(twist) /
  peak(Delta = 0) = 1.03001 / 0.14264 = 7.22 >= 1.5 (bar);
  peak(twist) - peak(Delta = pi) = 1.02996 >= 0.15 (bar).
  The one-bridge twist AMPLIFIES 7.2x the constructive peak
  instead of cancelling — on scored seeds it is even larger
  than on pilot seeds (pilot mean 0.5180, scored mean
  1.03001). Per-seed peaks [1.404, 0.341, 1.405, 1.405,
  1.403, 0.221]: bimodal — four seeds saturate at ~1.405,
  two stay small (0.22-0.34). The sign flips on all six
  seeds (signed[0,5] -0.22 to -0.87, mean -0.62424). The
  wiring implementation of "pi" (a repulsive bridge) and the
  injection implementation (a phase-rotated kick) are
  different physics in this toy — the pilot falsified the
  original agreement claim, and the scored run confirms the
  disagreement with a 7x margin.

## Group 2 — Crystallize events

| arm | min Delta-order[0,5] | Delta-order(0.5) | (1.0) | (2.0) | (5.0) |
| --- | --- | --- | --- | --- | --- |
| Delta = 0, noiseless | -0.06122 | +0.00000 | +0.00000 | +0.00000 | +0.00000 |
| Delta = pi, noiseless | -0.06122 | -0.00170 | +0.00000 | +0.00000 | +0.00000 |
| single, noiseless | -0.03061 | +0.00000 | +0.00000 | +0.00000 | +0.00000 |
| Delta = 0, thermal sigma = 0.5 | -0.04422 | -0.00510 | -0.00170 | +0.00340 | +0.00510 |

Thermal base order (sigma = 0.5): mean 0.4881, per-seed
[0.5000, 0.5000, 0.4796, 0.5918, 0.4490, 0.4082] (pilot
block mean was 0.464 — same scale, different seeds).

- **C1 (the crystallize dip counts kicks, blind to phase):
  PASS.** min Delta-order(double) / min Delta-order(single)
  = -0.06122 / -0.03061 = 2.000, in [1.8, 2.2] (bar);
  |min Delta-order(Delta = pi) - min Delta-order(Delta = 0)|
  = 0.00000 <= 0.005 (bar). Exactly 6/98 edges flip for a
  double kick and 3/98 for a single kick, identically for
  Delta = 0 and Delta = pi. The order observable sees the
  superposition's SIZE but not its PHASE, because order
  counts |dphi| and the sign does not enter. Both arms heal
  by t = 0.5 (Delta-order back to 0.00000), so the
  recrystallization-time claim was dropped before freezing —
  no separation exists to bar.
- **C2 (thermal dilution): PASS.** |min Delta-order(thermal)|
  / |min Delta-order(noiseless)| = 0.04422 / 0.06122 =
  0.722 <= 0.9 (bar). Pilot ratio was 0.667; scored 0.722.
  Thermal per-seed mins [-0.05102, -0.05102, -0.05102,
  -0.04082, -0.04082, -0.03061] (5, 5, 5, 4, 4, 3 edges).
  The partly-melted crystal (base order 0.488) has fewer
  good edges for the kick to flip, so the same injection
  writes a shallower defect. The thermal defect also heals
  by t = 2 (Delta-order +0.00340) and overshoots slightly
  positive by t = 5 (+0.00510, within one edge quantum of
  zero).

## Group 3 — Detection of the superposition (sigma_j = 0.5)

| arm | diff | sd sig/null | S_needed | z at 256 | boot@S | boot@256 | emp80 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Delta = 0 | +0.1311 | 0.398/0.398 | 166 | 3.73 | 0.425 | 1.00 | 256 |
| Delta = pi | -0.0001 | 0.398/0.398 | 784783055 | 0.00 | — | 0.00 | — |

- **D1 (superposed pulse cheaper to detect): PASS.**
  S_needed(Delta = 0) = 166 <= 256 (bar). Pilot S = 32
  estimate was 189; scored 166. The doubled signal cuts
  S_needed roughly fourfold vs the v0.5.0 single w2 pulse
  (647 at sigma_j = 0.5): 647 / 166 = 3.9, as the
  3-sigma formula predicts for a doubled diff at equal sd
  (pilot single-arm diff 0.0663, sd 0.424). Bootstrap
  clear fraction 1.00 at 256; empirical 80%-clear batch
  256 (grid max). Distribution: min -0.862, max 1.281,
  skew 0.293 — no heavy tail.
- **D2 (destructive minimum not detectable): PASS.**
  S_needed(Delta = pi) = 784,783,055 > 256 (bar); z at
  256 = 0.00, bootstrap clear fraction 0.00 at 256. The
  cancelled signal cannot clear the bar at any scored batch
  size — the interference minimum is undetectable in
  exactly the same sense that it is invisible in the
  noiseless peak.

## Exploratory (measured, NOT scored)

- E1: Delta = 3pi/2 peak 0.07135 — built-in replication of
  Delta = pi/2, identical to 5 decimals.
- E2: fine order (threshold 0.1 rad) on ring B: min
  Delta-order -0.04514 (Delta = 0), -0.08333 (Delta = pi),
  -0.04167 (single). The destructive arm dips DEEPER by
  ~1-2 edges — same pattern as pilot 2 (-0.0625 vs
  -0.0833). The dipole (B0 = +d, B2 = -d) breaks fine
  alignment on ring B just as much as the constructive
  pulse does. NOT scored: the separation is one edge
  quantum with overlapping per-seed behaviour.
- E2b: fine order on ring A: min Delta-order -0.12500 for
  BOTH Delta = 0 and Delta = pi, -0.08333 for single
  (6 vs 4 edges at threshold 0.1) — phase-blind, counts
  kicks, like the coarse dip.
- E3: twist ring-B fine order stays dipped late: min
  -0.09028, Delta-order(2.0) = -0.07639, (5.0) = -0.02083
  — the twist's late growth in order form (pilot 2:
  -0.0799 at t = 2.0).
- E4: coarse order on ring B is exactly 0.00000 for both
  Delta arms — the 0.14 rad pulse is below the 0.3
  threshold there; the control confirms the coarse
  observable is blind on the receiving ring.
- E5: thermal Delta-order trajectories show no clean
  Delta = 0 vs Delta = pi separation (dord(0.5) -0.00510
  vs pilot -0.0153 for Delta = pi) — noise-level, not
  scored.
- E6: single at A1 peak 0.06938 replicates v0.5.0's 0.0694
  exactly (test assertion).

## Reading

The bee superposition is real in this membrane, and it is
exactly the linear-interference law (1 + cos Delta) / 2 —
measured to 4 decimals, deterministic across seeds, with the
minimum at Delta = pi cancelling to 5e-05. The symmetric
throat is what makes it visible: two exactly-equal 3-hop
channels, one run, one phase difference. But the
crystallize observable cannot see the superposition's phase
at all: the order dip counts kicks (2x exactly) and is
identical for Delta = 0 and Delta = pi, because order
counts |dphi|. Only a signed, single-site observable — the
read-site deviation — sees the interference. The twist is
the sharpest contrast: the same "pi" written into a bridge
coupling instead of into the kick does not cancel, it
amplifies 7.2x and flips sign on every seed. Phase lives in
the wave; order lives in the crystal; the two do not talk.

## Follow-on (not built)

Sharpest next experiment: throat-width sweep at the twist
(the v0.5.0 follow-on, still unbuilt) — S_needed(sigma_j)
over widths 1/2/4/8 at the symmetric twist, to test whether
the twist's amplification (now measured 7.2x at width 2)
has a width optimum, and whether the bimodal saturation at
~1.405 moves with width. Second: a persistent superposed
drive (not a transient kick) on the thermal crystal, to test
whether a sustained Delta = 0 drive raises the equilibrated
order (a crystallize event the transient dip cannot show).
