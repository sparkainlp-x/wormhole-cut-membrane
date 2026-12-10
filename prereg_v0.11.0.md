# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.11.0 — preregistration: throat-width sweep at the twist

Jean's directive: "Do all logic for maximum scientific outcomes."
This version is the named sharpest follow-on from v0.10.0: the
throat-width sweep at the twist.

Classical toy only. "Wormhole", "twist" are model metaphors. No
claims about real wormholes, spacetime, gravity, quantum
mechanics, brains, or living systems. No consciousness claims.
No Phi.

## Phase 1 — DEEP THINK: the two questions

The one-bridge twist (v0.6.0) is the arc's strongest amplifier:
a pi offset on ONE bridge coupling flips the kick's sign AND
amplifies it 7.22x at width 2, with per-seed peaks bimodal —
four seeds saturate at ~1.405, two stay small. v0.10.0's Pilot B
swept the twist over widths 1/2/4/8 (seeds 0-2, S=64 detection)
and found two things worth a full version:

(a) **Does the w=1 twist really detect cheapest?** Pilot
S_needed at sigma_j = 0.5: w1 154 vs w2 993, w4 1064, w8 457.
But S=64 estimates are noisy (SE of the diff ~0.14,
comparable to the diffs) — v0.10.0 correctly refused to freeze
bars on them. This version re-measures at S=256 with the
v0.4.0 bootstrap gate.

(b) **Is the saturation ceiling's descent real?** Pilot
ceilings: 1.405 (w2) -> 1.027 (w4) -> 0.992 (w8). At w1 there
is no ceiling at all: peaks spread 0.31-2.27 with no two seeds
agreeing. The ceiling is the value the saturating cluster hits;
the question is whether it descends monotonically with width.

**What the twist is.** One bridge carries a pi phase offset
(a repulsive bridge: kappa*sin(dphi+pi) = -kappa*sin(dphi)).
It is NOT the same "pi" as the injection phase Delta (v0.6.0
B4: the twist amplifies 7.22x where the Delta=pi injection
cancels to 5e-05). The scored twist is site 2 at widths 2/4/8
and site 0 at width 1 — the v0.10.0 fixed convention. The
v0.10.0 pilot bug (twisting site 2 at width 1, which is not a
bridge there, building a straight throat labelled as a twist)
is unbuildable in twist_width.py: the builder raises unless
the twisted site is a real bridge at that width.

**What is already closed (do NOT re-run):** the straight-pulse
width-detection law (minimum S_needed at width 2, 647 runs,
v0.5.0); the phase gate x width (v0.10.0); bee interference
(v0.6.0); the sound as a global actuator (null, v0.7.0/v0.8.0).

**The gate-size law does NOT compose here.** v0.10.0 E1 (the
gate tracks the throat phase gap monotonically at width 2) is
a phase/transmission claim needing the phase-gate machinery;
this version's theme is amplification/detection at the twist.
Scoring it here would dilute the claim set. It stays the
named follow-on after this version.

## Pilots (seeds 0-2 noiseless; detection S=64 on 40000-40063)

Pilot script: /tmp/v110_pilot.py. Verification script:
/tmp/v110_verify.py (dt = 0.025 re-run). No scored seed
(30-35 / 50000-50255) was touched by any pilot.

### Pilot 1 — builder checks (all pass)

- Twist site 0 at width 1, site 2 at widths 2/4/8; each is a
  real bridge; offset pi on the twisted bridge, 0 on the
  others, at every width.
- Twisting site 2 at width 1 RAISES (the v0.10.0 bug is
  guarded).
- The width-2 graph is identical to the v0.6.0 builder's
  (bee.build_one_bridge_twist, site 2).

### Pilot 2 — noiseless twist x width (reproduces v0.10.0 Pilot B exactly)

Single kick at A1 (+1.0 rad), read B1, T=20, dt=0.05.

| width | straight peaks | twist peaks | amp | signed[0,5] | ceiling |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0411 x3 | 0.478, 2.273, 0.311 | 24.84 | -0.478, -1.061, -0.311 | none |
| 2 | 0.0694 x3 | 1.404, 0.341, 1.405 | 15.14 | -0.786, -0.341, -0.817 | 1.4046 |
| 4 | 0.0735 x3 | 1.027, 0.260, 1.027 | 10.49 | -0.597, -0.260, -0.585 | 1.0267 |
| 8 | 0.0738 x3 | 0.992, 0.249, 0.992 | 10.09 | -0.594, -0.249, -0.577 | 0.9923 |

Reading: amplification is 10-25x at every width and falls
with width, but the w1 mean is explosion-driven (one seed at
2.273) — a w1-vs-w2 amplification chain is NOT freezable
(the w1 mean over 6 seeds could fall below w2's if no
explosion seed appears; ~17% flip risk by the pilot
distribution). The w2 -> w4 -> w8 chain IS freezable: the
bimodality is a PER-SEED property (seed 1 is small at every
width; seeds 0/2 saturate at every width), so the per-seed
amplification differences are positive on all 3 pilot seeds
at both links (w2-w4: +6.26, +1.38, +6.27; w4-w8: +0.53,
+0.16, +0.53). The ceiling is defined as the MEDIAN of peaks
> 0.9 (robust to one intermediate value; the saturating
cluster itself is tight to ~0.001). Ceiling gaps: 0.378
(w2->w4), 0.034 (w4->w8). The sign flip is universal: all 12
pilot (seed, width) signed[0,5] values are negative, the
smallest |value| 0.249.

### Pilot 3 — detection at the twist, S=64 (window [2,5], T=6)

Junction noise per width (symmetric_junction_sites), omega
offset 777777, noise offset 10000. sigma_j = 0.5 reproduces
the v0.10.0 pilot exactly.

| width | sj=0.5 diff | sd | S_needed | sj=1.0 diff | sd | S_needed |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | -0.2656 | 0.763/0.789 | 154 | -0.0593 | 0.982/0.998 | 5018 |
| 2 | -0.1011 | 0.727/0.774 | 993 | +0.0033 | 0.933/0.967 | 1532676 |
| 4 | -0.0914 | 0.705/0.701 | 1064 | -0.0019 | 1.039/1.051 | 5593616 |
| 8 | -0.1289 | 0.638/0.660 | 457 | -0.0173 | 0.816/0.811 | 39728 |

Reading: at sigma_j = 0.5 the w1 twist detects cheapest by
3-7x, and the variances are near-equal across widths
(0.64-0.79), so the S_needed ordering IS the diff-magnitude
ordering. At sigma_j = 1.0 the twist's signal does not just
get noisier — it VANISHES: diffs collapse to ~0 at widths
2/4 (+0.003, -0.002; z = 0.01-0.02 at S=64), and even w1's
diff (-0.059) is 4.5x smaller than at 0.5. S_needed explodes
to 5k-5.6M, far steeper than the v0.4.0 sigma^2 law (which
would predict 4x: 616-4256). Two consequences for the bars:
(1) NO ordering claim is frozen at sigma_j = 1.0 — the
diffs there are noise-dominated and their ordering is
meaningless; (2) the sigma_j = 1.0 claim is framed as DEATH
(S_needed > 256 at every width), which the pilot supports
by >= 20x at the smallest value. The S_needed estimates at
sigma_j = 0.5 are noisy by construction (S_needed ~ 1/diff^2
amplifies diff noise): the D2 bar (<= 256) carries ~19%
risk by the pilot distribution, stated here, not hidden —
the bar is "detectable in the full batch", and if it fails,
that IS the answer to question (a).

### Verification — dt = 0.025 reproduces every peak

w1: [0.474, 2.273, 0.308] vs [0.478, 2.273, 0.311];
w2: [1.404, 0.338, 1.405] vs [1.404, 0.341, 1.405];
w4: [1.027, 0.257, 1.027] vs [1.027, 0.260, 1.027];
w8: [0.992, 0.247, 0.992] vs [0.992, 0.249, 0.992].
The w1 explosion and the ceilings are real dynamics, not
Euler artifacts.

## v0.11.0 — claims (FROZEN, written before the scored run)

System: symmetric throat, axis 1, N = 48, kappa = 1.0.
Noiseless: single kick at A1 (+1.0 rad), read B1, T = 20,
dt = 0.05. Detection: T = 6.0, plateau window [2, 5],
junction noise per width, omega offset 777777, noise
offset 10000, bootstrap N_BOOT = 200, seed 12345, grid
[1, 2, 4, 8, 16, 32, 64, 128, 256].
Scored seeds: noiseless 30-35 (FRESH — never used by any
version: v0.10.0 used 20-25, v0.9.0 used 10-15, v0.6.0
used 0-5, pilots used 0-2); detection 50000-50255
(FRESH S = 256 block: v0.4.0 used 20000-20255, v0.5.0 /
v0.6.0 used 40000-40255).

Group T — noiseless twist x width (seeds 30-35):
- T1 (the twist amplifies at every width): mean twist peak /
  mean straight peak >= 5 at each width 1, 2, 4, 8.
  [Pilot: 24.84 / 15.14 / 10.49 / 10.09.]
- T2 (the ceiling descends): C(2) - C(4) >= 0.2 AND
  C(4) - C(8) >= 0.01, where C(w) is the MEDIAN of the
  per-seed twist peaks > 0.9 at width w (C is undefined —
  claim fails — if fewer than 2 seeds exceed 0.9).
  [Pilot gaps: 0.378, 0.034.]
- T3 (the twist flips sign at every width): mean
  signed[0,5] <= -0.10 at each width 1, 2, 4, 8.
  [Pilot means: -0.617 / -0.648 / -0.480 / -0.473; all
  12 pilot cells negative.]
- T4 (amplification falls from width 2 to 8): amp(w2) >
  amp(w4) > amp(w8) as a strict chain.
  [Pilot: 15.14 > 10.49 > 10.09; per-seed differences
  positive on all 3 pilot seeds at both links. The w1
  link is deliberately NOT in this chain — see Pilot 2.]

Group D — detection at the twist (S = 256):
- D1 (the w=1 twist detects cheapest at sigma_j = 0.5):
  S_needed(w1) < S_needed(w2), < S_needed(w4),
  < S_needed(w8).
  [Pilot: 154 < 457 < 993 < 1064.]
- D2 (the w=1 twist is detectable in the full batch):
  S_needed(w1, sigma_j = 0.5) <= 256.
  [Pilot: 154. ~19% risk by the pilot distribution —
  see Pilot 3.]
- D3 (bootstrap gate, v0.4.0 method): the bootstrap clear
  fraction at S_needed(w1, sigma_j = 0.5) is in [0.3, 0.7].
  If S_needed(w1) > 256 the gate cannot be computed and
  D3 FAILS.
  [v0.4.0 gate: 0.45-0.58.]
- D4 (the twist dies at sigma_j = 1.0): S_needed >
  256 at every width 1, 2, 4, 8.
  [Pilot: 5018 / 1532676 / 5593616 / 39728.]

Exploratory (measured, NOT scored): per-seed twist peak
table (bimodality structure; w1 ceiling undefined?);
S_needed ordering at sigma_j = 1.0; log-log slope of
S_needed vs sigma_j at w1; twist vs straight S_needed at
w2, sigma_j = 0.5 (amplification does not buy detection:
pilot 993 vs the straight 647).

Bars are frozen. No bar moves after any scored measurement.
A claim that fails stays failed in the record.

## Follow-on (not built)

The gate-size law (v0.10.0 E1): the w=2 gate diff vs
|throat phase gap| as a scored claim across seeds — the
phase/transmission theme, next after the twist story.
