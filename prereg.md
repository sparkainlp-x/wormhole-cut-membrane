# Preregistration — wormhole-cut-membrane v0.1.0

**Pre-measurement correction (before any run, driven by theory, not data).**
After writing the first draft of the bars I did a linear-response analysis
of the bridge (two-oscillator model: a kicked site drives the read site
through kappa while both lose amplitude to their ring neighbours at ~2
kappa). It predicts a single-bridge peak deviation of only ~0.12–0.20 of
the kick, not ~0.30+. The original W1/W2/W4 bars were miscalibrated by
that analysis, so they are corrected here BEFORE any measurement, with the
reasoning on the record. No number from this package has been seen yet.
Corrections: W1 threshold 0.20 -> 0.10 rad; W2 bar 0.30 -> 0.15;
W4 bars +0.30/-0.30 -> +0.10/-0.10. The sign flip in W4 is the point;
0.10 is far above numerical noise (~1e-9) and above the diffusive
background (~0.01, see E3).

## What "wormhole" means here (hard limit)

Classical toy simulation only. Stdlib-only Python 3.11. All numbers tagged
measured / synthetic / target. Negative results stay in the record.

## What "wormhole" means here (hard limit)

A wormhole is a **topology metaphor**: a shortcut / bridge made by
cut-and-reglue surgery on a phase-oscillator membrane. No claims about real
wormholes, spacetime, gravity, quantum mechanics, brains, or living systems.
No claims about consciousness or experience. No Phi as a consciousness
measure. D is geometric overlap only.

## System

- Rings of N = 48 Kuramoto phase oscillators, nearest-neighbour coupling
  kappa = 1.0, natural frequencies omega_i drawn uniform in [-0.05, 0.05]
  (seeded). Euler integration, dt = 0.05 (transit runs), dt = 0.1
  (equilibration runs).
- **Twin-run design.** Every kick measurement runs two trajectories with
  the same seed and the same omega: one kicked, one unkicked. The reported
  deviation is (kicked phase − unkicked phase) at the read site. Common
  drift cancels exactly; the deviation is pure signal. Numerical noise is
  ~1e-9, far below all thresholds.
- Kick amplitude: **1.0 rad**, applied once at t = 0. Initial phases all 0
  (locked uniform state) for transit runs.
- Order parameter r = |mean_j exp(i phi_j)|.
- Seeds: 6 (seeds 0–5) for all dynamics runs. Crystallization: 6 seeds.
  Observers: 40 states. Group 4: 5 sigma_B values x 6 seeds.

## Deep think — candidate experiments ranked by expected information value

Ranked BEFORE freezing, highest value first. The brief asked for the
least-obvious variants and the single most decisive measurement.

1. **Twist / Mobius reglue, isolated on one bridge (claim W4).** A reglue
   with a half-turn is implemented as a pi phase offset on the bridge
   coupling (coupling term kappa*sin(dphi + pi) = -kappa*sin(dphi) — a
   repulsive bridge). Prediction: the transmitted kick flips sign. This
   is the sharpest falsifiable signature in the package: a sign flip is
   something a mere change of coupling strength cannot mimic. If the
   twist transmits with the same sign, the "twist" is just a relabelling
   and the topology metaphor is weaker than claimed. **Chosen as the
   single most decisive measurement.**
2. **Cross-membrane leakage to one external observer (claim X1).** An
   observer confined to ring A estimates ring B's order. Without a
   throat the two rings are independent, so the estimate is uninformative;
   with a throat the rings lock and information about B leaks into A.
   Directly answers the brief's combined question, and it is falsifiable
   in both directions.
3. **Synergy-redundancy trade-off (claim X2).** The same leakage that
   helps the single observer (X1) should make the two observers'
   views redundant, SHRINKING the pooled synergy reward on the joint
   task. Non-obvious: the wormhole helps the single observer and hurts
   the synergy reward at the same time. Falsifies the naive story that
   "the wormhole helps everything" either way it lands.
4. **Multiple throats / interference (exploratory, unscored).** A second
   chord (0–24 plus 12–36) on one ring. Least-obvious outcome: the
   second shortcut may HURT fidelity by draining the signal or by
   destructive interference, instead of helping. Reported, not scored.
5. **Non-antipodal throat, d = 12 (exploratory, unscored).** Generality
   check: is the shortcut effect specific to the antipode, or generic?
   Expected to behave like the antipodal chord, so lower information.
6. **Asymmetric throat (considered, NOT run).** Unequal bridge strengths
   test the weakest link. Dropped for scope: once W1/W4 are in, it adds
   little, and it cannot distinguish geometry from total coupling as
   cleanly as the 2-kappa single-bridge control (exploratory, unscored).

**Outside-the-box variant chosen: the twist (rank 1).** It ranked first
because it is the only variant whose predicted outcome (a sign flip) has
no coupling-strength explanation: any bridge, however strong or weak,
transmits a kick with the same sign unless the reglue itself inverts it.
One number — the signed fidelity — either confirms that topology does
real work in this toy, or collapses the twist to a relabelling.

## Surgery definitions

Two rings A (sites 0..47) and B (sites 48..95). Surgery site: A0/A1 and
B0/B1. A cut removes the within-ring edge (0,1) on that ring.

- `uncut`: two separate rings, no bridges, no cuts. Null control.
- `single`: cuts on both rings + ONE bridge A0–B0 at kappa. The exact
  "throat minus one bridge" control: isolates the second bridge.
- `throat`: cuts on both rings + TWO bridges A0–B0 and A1–B1, both at
  kappa. The throat pair.
- `single2k`: cuts + ONE bridge A0–B0 at 2*kappa. Total-coupling control
  (exploratory): if the throat behaves like this, the effect is total
  coupling, not geometry.
- `single_twist`: cuts + ONE bridge A0–B0 with a pi phase offset
  (repulsive bridge). Claim W4.
- `throat_twist`: cuts + TWO bridges, one of them (A1–B1) pi-offset.
  Interference exploratory.
- Single-ring chord variants: ring intact + chord edge (0,24) at kappa
  (`chord24`), (0,12) (`chord12`), or both chords (`chord2x`).
  Exploratory.

Injection site for two-ring runs: A0. Read site: B0. For chord runs:
inject at site 0, read at site 24 (or 12).

## Frozen claims (12)

### Group 1 — Wormhole cut geometry

- **W1 (transit, strong arrival).** Transit time to a 0.10 rad deviation
  at the read site: throat < 0.7 x single-bridge (means over 6 seeds;
  non-arrival counts as infinite). Rationale, frozen in advance: the
  direct bridge path is identical in both conditions, so first arrival
  at a LOW threshold (0.05 rad) is predicted to be EQUAL (reported as a
  diagnostic null); the throat's second, delayed path adds amplitude,
  so the advantage appears at the HIGH threshold, where the second path
  pushes the response over 0.10 sooner. If the single bridge never
  reaches 0.10, W1 passes by non-arrival and that is reported as such.
- **W2 (fidelity).** Peak transmitted deviation / kick amplitude at the
  read site: throat mean >= 0.15.
- **W3 (order survives surgery).** Within-ring order parameter after
  equilibration (T = 20, dt = 0.1, from random init, zero noise), per
  ring: r_after_surgery >= 0.9 x r_before (uncut), same seeds.
- **W4 (twist flips the sign).** Signed fidelity = the deviation
  extremum with the largest absolute value, keeping its sign, divided
  by the kick amplitude. Single normal bridge mean > +0.10 AND single
  twisted bridge mean < -0.10. Both halves must hold.

### Group 2 — Higher crystallize cell / higher dimensions

2D cell: 6x8 square lattice, periodic, 4 neighbours. 3D cell: 4x4x3
cube, periodic, 6 neighbours. Crystallization order = fraction of
edges with wrapped |dphi| <= 0.3 rad, after equilibration (T = 15,
dt = 0.1) from random initial phases at noise sigma. Melting point
sigma* = sigma where order crosses 0.50 (linear interpolation between
sweep points sigma = 0, 0.2, ..., 2.0).

- **C1 (dimension protects order).** sigma*_3D > sigma*_2D + 0.10.
- **C2 (calibration).** At sigma = 0.5, fit kappa by bisection on
  [0.1, 4.0] to hold target order 0.80. Achieved |order - 0.80| <= 0.05
  for BOTH cells.
- **C3 (lineage anchor, loose).** |sigma*_2D - 1.10| <= 0.30. The Dec 7
  heat-test number (fidelity 0.50 crossing near sigma = 1.10) used a
  different observable on a ring, so this is a consistency check, not a
  replication.

### Group 3 — Observer synergy reward (EXTERNAL observers, 2x)

Observers are EXTERNAL: they are not nodes in the membrane. Each
observes one ring (N = 48) from outside with its own limited view.
Task: recover D, the geometric overlap with the uniform target pattern
(D = r = |mean exp(i phi)|). Test states are MIXED: a contiguous block
of fraction f of the ring is ordered (phase scatter 0.1 rad) and the
rest is disordered (scatter 1.5 rad); f spans 20 values in [0, 1].
Mixed states make coverage matter: a half-ring observer can be
systematically wrong about the global D, while a coarse all-ring
observer is roughly right.

- Obs1 (coarse-wide): all 48 sites, 3-bit phase quantization
  (8 bins), observation noise sigma = 0.05 per site.
- Obs2 (fine-narrow): 24 sites (fixed half, sites 0..23), fine
  quantization (12-bit, ~continuous), observation noise sigma = 0.02.
  Estimates D from its half only.
- Pooled: Obs2's fine values on its half + Obs1's quantized values on
  the other half; D estimated from all 48 combined values.
- Accuracy = fraction of the 40 states with |estimate - true| <= 0.05.
- Blind fraction = fraction of the 20 D-bins (width 0.05 over [0, 1])
  in which the observer's mean |error| over states in that bin
  exceeds 0.05. (A range-blindness, distinct from per-state accuracy;
  lineage: a coarse 3-bit observer was blind over 26.3% of the D-range.)
- Error correlation = Pearson correlation of the two observers'
  per-state errors.

- **O1 (synergy reward).** acc_pooled - max(acc1, acc2) > 0.05.
- **O2 (pooling shrinks the blind range).** blind_pooled <
  min(blind1, blind2) - 0.05.
- **O3 (complementarity).** Pearson correlation of Obs1 and Obs2
  per-state errors < 0.50.

### Group 4 — Combined: does the wormhole help the observers?

Two-ring system, throat vs uncut. External observers, one per ring,
coarse-wide (3-bit, all sites of their own ring, noise 0.05). Trials:
sigma_B in {0.0, 0.2, 0.4, 0.6, 0.8} x 6 seeds; sigma_A = 0.2 fixed.
Equilibration T = 20, dt = 0.1.

- **X1 (leakage).** A-side-only observer estimates ring B's order as
  r_B ~= r_A. Accuracy = fraction of trials with |r_A - r_B| <= 0.05.
  acc_throat - acc_uncut >= 0.10.
- **X2 (synergy shrinks under the throat).** Joint task: estimate the
  joint order R = |mean over all 96 sites of exp(i phi)|. Single
  observer estimates R ~= own ring's order (from its quantized view);
  pooled combines both rings' quantized views. Reward =
  acc_pooled - max(acc_A, acc_B). reward_throat < reward_uncut - 0.03.

## Exploratory (measured, reported, NOT scored)

- E1: first-arrival transit at 0.05 rad, throat vs single (predicted
  null: ratio ~= 1, both via the direct bridge path).
- E2: single bridge at 2*kappa — transit and fidelity (total-coupling
  control for W1/W2).
- E3: antipodal chord (0–24) transit and fidelity vs no-chord control
  (no chord: diffusive peak ~0.01, expected non-arrival at 0.05).
- E4: quarter chord (0–12) transit and fidelity vs no-chord control.
- E5: two chords (0–24 + 12–36) fidelity vs one chord (does the second
  shortcut help or drain?).
- E6: twisted throat (one of two bridges pi-offset) signed fidelity
  (interference between a normal and an inverted path).
- E7: single-bridge control numbers for X1 (leakage at one bridge).

## Honesty notes

- The twist is implemented as a pi phase offset on the bridge coupling.
  That is a modelling choice for a Mobius-style reglue, stated here,
  not derived from geometry.
- The two-bridge throat fuses the two rings into one 96-cycle; its
  advantage over a single bridge is parallel-channel conductance, not
  graph distance. The single-ring chord is the true distance shortcut.
- All thresholds above were chosen before seeing any number from this
  package. If a bar fails, the claim fails and the failure is reported.
