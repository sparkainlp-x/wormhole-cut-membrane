# Results — wormhole-cut-membrane v0.1.0

**Score: 9/12 claims PASS.** Measured Dec 9, 2026. Stdlib-only Python 3.11,
6 seeds, N = 48 per ring, kappa = 1.0. Full numbers in `results.json`.
All numbers below are **measured** unless tagged otherwise. No bar was
moved after any measurement. One pre-measurement bar correction is
documented in `prereg.md` (theory-driven, before any run).

## Claim verdicts

| Claim | Bar (frozen) | Measured | Verdict |
|---|---|---|---|
| W1 throat transit < 0.7 x single (0.10 rad) | ratio < 0.70 | ratio = 1.00 (0.15 / 0.15) | **FAIL** |
| W2 throat fidelity >= 0.15 | >= 0.15 | 0.222 | **PASS** |
| W3 order survives surgery (ratio >= 0.9) | >= 0.90 | A 1.078, B 1.005 | **PASS** |
| W4 twist flips sign (+0.10 / -0.10) | both halves | +0.222 / -1.506 | **PASS** |
| C1 sigma*_3D > sigma*_2D + 0.10 | > 0.864 | 0.882 | **PASS** (margin 0.018) |
| C2 calibration error <= 0.05 (both cells) | <= 0.05 | 0.005 / 0.010 | **PASS** |
| C3 \|sigma*_2D - 1.10\| <= 0.30 | <= 0.30 | 0.336 | **FAIL** (by 0.036) |
| O1 pooled - best single > 0.05 | > 0.05 | 0.350 | **PASS** |
| O2 blind_pooled < blind_best - 0.05 | < 0.26 | 0.00 | **PASS** |
| O3 error correlation < 0.50 | < 0.50 | -0.120 | **PASS** |
| X1 leak acc throat - uncut >= 0.10 | >= 0.10 | 0.034 | **FAIL** |
| X2 reward_throat < reward_uncut - 0.03 | < 0.770 | 0.733 | **PASS** (margin 0.037) |

## Group 1 — Wormhole cut geometry (measured)

Two-ring kick, inject A0, read B0, kick 1.0 rad, twin-run design, 6 seeds.

| mode | transit 0.05 | transit 0.10 | peak fidelity | signed fidelity |
|---|---|---|---|---|
| uncut | never (6/6) | never (6/6) | 0.000 | +0.000 |
| single | 0.10 | 0.15 | 0.222 | +0.222 |
| throat | 0.10 | 0.15 | 0.222 | +0.222 |
| single 2kappa | 0.05 | 0.10 | 0.296 | +0.296 |
| single_twist | 0.10 | 0.15 | 1.506 | **-1.506** |
| throat_twist | 0.10 | 0.15 | 0.222 | +0.222 |

- **W1 FAILS, and the diagnostic null was confirmed.** First arrival at
  0.05 rad is identical (0.10) for throat and single, exactly as the
  prereg predicted (both go by the direct bridge path). But the advantage
  at 0.10 rad never appears either: ratio 1.00. Per-seed peak fidelities
  are identical to 4 decimals for single, throat, and throat_twist
  (0.2221–0.2225). The throat's second bridge contributes nothing to the
  peak or the transit: the direct path sets the peak at ~0.35 time units,
  and the second path (3 hops) arrives too late and too weak to matter.
  The throat is a second channel that does no work on these measures.
  The 2-kappa single bridge IS faster (0.10) and stronger (0.296): the
  throat behaves like a single bridge, not like a doubled one.
- **W2 PASSES on the absolute bar only.** Throat peak 0.222 >= 0.15 —
  but the single bridge reaches exactly the same 0.222. There is no
  throat advantage on fidelity either.
- **W3 PASSES, with a caveat.** Order after equilibration from random
  init: uncut r = 0.461 / 0.550, throat r = 0.497 / 0.553 (rings A / B).
  Ratios 1.078 / 1.005 >= 0.9. But the absolute order is only ~0.5 in
  both conditions: from random init the rings fall into winding states
  (measured winding numbers mostly +/-1, one +2). Surgery does not
  destroy order — there was little order to destroy. Side observation:
  the throat unwound a ring in 2 of 12 cases (seed 2 ring A: -1 -> 0;
  seed 4 ring B: -1 -> 0).
- **W4 PASSES — the twist flips the sign and amplifies.** Single normal
  bridge +0.222; single twisted bridge -1.506 (mean). Per-seed twisted
  signed fidelities: -0.834, -2.871, -0.788, -2.870, -0.916, -0.757 —
  negative in all 6 seeds, magnitude 0.76–2.87. Verified smooth growth
  (max step-to-step change 0.042 rad; no 2pi wrapping jump), so the
  large magnitudes are genuine excursions, not artifacts. The repulsive
  bridge does not just invert the kick — it drives the read site nearly
  opposite (up to -2.87 rad, close to -pi). The twist is the only variant
  in the package whose outcome no coupling-strength change can mimic.

Chord variants (single ring, inject 0; chord = direct edge):

| mode | transit 0.05 | transit 0.10 | peak fidelity |
|---|---|---|---|
| no chord (read 24) | never (6/6) | never (6/6) | 0.0001 |
| chord 0–24 | 0.10 | 0.20 | 0.143 |
| chord 0–12 (read 12) | 0.10 | 0.20 | 0.143 |
| two chords 0–24 + 12–36 | 0.10 | 0.20 | 0.143 |

- The chord is the true distance shortcut: finite transit vs non-arrival,
  peak 0.143 vs 0.0001. Caveat: "non-arrival" means within the T = 20
  window; diffusive transit to the antipode would take ~300 time units.
- Chord 0–12 and 0–24 are identical by symmetry (both are one direct
  edge from the injection site). The second chord changes nothing for
  the 0–24 transmission (E5): no draining, no interference — the extra
  shortcut is simply irrelevant to that path.

## Group 2 — Higher crystallize cell / higher dimensions (measured)

Order = fraction of edges with wrapped |dphi| <= 0.3 rad. Sigma sweep
0.0–2.0, 6 seeds, kappa = 1.0.

| sigma | 0.0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2D order | 0.91 | 0.99 | 0.81 | 0.61 | 0.48 | 0.37 | 0.31 | 0.25 | 0.19 | 0.16 | 0.14 |
| 3D order | 1.00 | 1.00 | 0.87 | 0.68 | 0.54 | 0.44 | 0.37 | 0.31 | 0.26 | 0.21 | 0.17 |

- **C1 PASSES (thinly).** sigma*_2D = 0.764, sigma*_3D = 0.882; the 3D
  cell melts 0.118 higher, bar was +0.10 — margin 0.018. Dimension
  protects order, but only just, at this size (48 sites).
- **C2 PASSES.** At sigma = 0.5, target order 0.80: 2D fits kappa =
  1.288, achieved order 0.805 (error 0.005); 3D fits kappa = 0.862,
  achieved order 0.810 (error 0.010). The 3D cell needs LESS coupling
  to hold the same order — the same dimensional advantage, seen from
  the calibration side.
- **C3 FAILS (thinly).** |0.764 - 1.10| = 0.336 > 0.30, by 0.036. The
  Dec 7 anchor (fidelity 0.50 crossing near sigma = 1.10) used a
  different observable on a ring; the 2D cell melts earlier. Loose
  anchor, honest miss.
- Side observation: at sigma = 0 the 2D order is 0.91, but at sigma =
  0.2 it is 0.99 — a little noise BREAKS the winding states that trap
  the noiseless lattice, raising order. Noise helps before it hurts.
- **Methods note (C2 first attempt invalid).** The first calibration run
  used dt = 0.1 and returned kappa = 4.0 with order 0.02 — an Euler
  instability (dt x lambda_max = 3.2 > 2 at kappa = 4), not physics.
  Those numbers are discarded as invalid, not reported as results.
  Calibration was re-run at dt = 0.02 (stable to kappa = 4 for both
  cells); the numbers above are the re-run. The sigma sweep (kappa =
  1.0, dt = 0.1) was stable throughout and was not re-run.

## Group 3 — Observer synergy reward, EXTERNAL observers (measured)

40 mixed states (ordered block fraction f in [0, 1], 2 seeds each).
True D range covered: [0.301, 0.996]. Tolerance 0.05. Blind fraction
over 13 occupied D-bins.

| observer | accuracy | blind fraction | mean \|error\| |
|---|---|---|---|
| Obs1 coarse-wide (3-bit, all 48) | 0.650 | 0.308 | 0.038 |
| Obs2 fine-narrow (12-bit, half) | 0.275 | 0.846 | 0.111 |
| Pooled | **1.000** | **0.000** | 0.021 |

- **O1 PASSES.** Pooled 1.000 - best single 0.650 = 0.350 > 0.05.
  Pooling recovers D on all 40 states within tolerance.
- **O2 PASSES.** Pooled blind fraction 0.00 vs best single 0.308 -
  0.05 = 0.258. Pooling erases the blind range entirely.
- **O3 PASSES.** Error correlation -0.120 < 0.50. The two observers'
  errors are slightly anti-correlated — genuinely complementary.
- Coverage beats precision: the fine-narrow observer is the WORST
  single (accuracy 0.275, blind over 84.6% of the D-range) because on
  mixed states its half can be systematically unrepresentative. The
  coarse-wide observer's blind fraction (0.308) is close to the lineage
  value (26.3% for a coarse 3-bit observer) — a consistency check that
  lands.

## Group 4 — Combined: does the wormhole help the observers? (measured)

Trials: sigma_B in {0.0, 0.2, 0.4, 0.6, 0.8} x 6 seeds; sigma_A = 0.2.
External observers, one per ring, coarse-wide (3-bit).

| mode | X1 leak acc (A-side estimates r_B) | X2 single A / B / pooled | X2 reward |
|---|---|---|---|
| uncut | 0.033 | 0.20 / 0.20 / 1.00 | 0.800 |
| single | 0.067 | 0.23 / 0.27 / 0.97 | 0.700 |
| throat | 0.067 | 0.23 / 0.27 / 1.00 | 0.733 |

- **X1 FAILS.** Throat 0.067 - uncut 0.033 = 0.034 < 0.10. The throat
  does not transfer the ORDER parameter: a 2-edge contact between two
  48-site rings is too thin to equalize their noise levels. Ring B's
  order stays set by its own noise (sigma_B), not by ring A. Caveat:
  single-snapshot orders fluctuate, which costs borderline trials —
  but even allowing for that, the throat's leakage is weak.
- **X2 PASSES.** Reward 0.733 < 0.800 - 0.03 = 0.770 (margin 0.037).
  The throat shrinks the synergy reward, as predicted: the rings'
  mean phases lock, so each single observer's estimate of the joint
  order improves slightly (A 0.20 -> 0.23, B 0.20 -> 0.27) while the
  pooled observer stays at 1.00. The wormhole helps the single
  observer a little and makes pooling a little less valuable — the
  trade-off the prereg predicted.
- Together X1 + X2 say: the throat locks PHASES (helping the joint
  task) but does not transfer ORDER MAGNITUDE (failing the leak task).
  Phase leaks; amplitude does not.

## Most surprising measured result

The twisted bridge transmits **1.5x the injected kick with flipped
sign** (mean signed fidelity -1.506; per-seed up to -2.87, close to
-pi). A passive bridge that inverts AND amplifies — the repulsive
coupling drives the read site nearly opposite, far beyond what the
injected kick alone could do. The sign flip was the predicted effect;
the amplification was not.

## Sharpest follow-on experiment (not built)

**Throat-width sweep.** Vary the number of parallel bridges (1, 2, 4,
8, 16) between the two rings and measure peak fidelity and transit at
0.10 rad for each width. W1 showed the second channel does nothing —
the sweep finds the width (if any) at which the throat starts beating
the single bridge, or proves parallel channels never help at this
coupling. It directly attacks the package's biggest negative result
with one clean parameter and a decisive outcome either way.

## Honesty notes

- "Wormhole" is a topology metaphor throughout. No claims about real
  wormholes, spacetime, gravity, quantum mechanics, brains, or living
  systems. No claims about consciousness or experience.
- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg.
- The two-bridge throat fuses the rings into one 96-cycle; its
  (non-)advantage over a single bridge is parallel-channel conductance,
  not graph distance. The single-ring chord is the true distance
  shortcut.
- Every number above is measured from the frozen code and seeds in this
  package (run.py, results.json). No number was invented.
