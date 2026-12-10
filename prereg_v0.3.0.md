# Preregistration — wormhole-cut-membrane v0.3.0: independent-noise twin runs

**Extension of v0.2.0 (5/9 PASS).** This prereg is written BEFORE any
v0.3.0 kicked measurement. No number from a kicked v0.3.0 run has been
seen yet. All v0.1.0/v0.2.0 numbers quoted below are the published,
measured values.

## What "independent noise" means here (hard limit)

Classical toy simulation only. Stdlib-only Python 3.11. "Heat" is phase
noise sigma (Wiener noise: per-step phase increment sigma * sqrt(dt) *
gauss). "Junction" is the throat bridge sites and their immediate
neighbours. "Wormhole" stays a topology metaphor. No claims about real
wormholes, spacetime, gravity, quantum mechanics, brains, or living
systems. No claims about consciousness or experience. No Phi as a
consciousness measure. D is geometric overlap only. Every number tagged
measured / synthetic / target. Negative results stay in the record.

## The question

v0.2.0 found junction heat does NOT kill throat transmission (peak flat
0.222 → 0.229 up to sigma_j = 1.0), but its twin runs shared ONE noise
path between the kicked and unkicked runs (same rng seed), so the noise
cancelled to first order and the deviation felt heat only through the
medium. v0.3.0 re-runs the transmission measurements with INDEPENDENT
noise paths in the two runs (different rng seeds) — the realistic
setting, since two separate physical runs cannot share their thermal
noise. If independent noise kills the pulse, the v0.2.0 "immunity" was
a common-noise artefact and the junction IS the weak point. If the
pulse survives independent noise too, the immunity is real physics of
this toy.

## System (inherited, unchanged)

- Two rings A (sites 0..47) and B (sites 48..95), N = 48 each, Kuramoto
  coupling kappa = 1.0, omega_i uniform in [-0.05, 0.05] (seeded).
- Throat mode: cuts remove the within-ring edges (0,1) on each ring;
  bridges A0–B0 and A1–B1 at kappa. Single_twist mode: one bridge
  A0–B0 with a pi phase offset (repulsive bridge).
- Kick: 1.0 rad, injected once at t = 0 at A0, read at B0.
- Site sets, noise lists, matched-power rule
  (sigma_u = sigma_j / sqrt(12)) exactly as in v0.2.0
  (`junction_heat.py`, frozen).
- Seeds for the main run: 256 seeds, 20000..20255 (a fresh seed block,
  disjoint from every pilot block — see below).

## The signal statistic (methods, frozen here)

Under independent noise a per-seed peak measures noise, not signal:
the deviation is the difference of two independently noisy
trajectories, so its per-seed magnitude is O(1) rad at sigma_j = 1.0
while the pulse is 0.222. The signal statistic is therefore the
**plateau excess**:

1. Run S independent-noise twin pairs (one per seed). Base run: noise
   rng seed s. Kicked run: noise rng seed s + 10000. Same omega, same
   init except the kick.
2. Average the deviation series over seeds → ensemble-mean deviation.
3. **Plateau** = mean of the ensemble-mean deviation over
   t in [0.5, 1.0]. The noiseless pulse is a PERSISTENT phase shift,
   not a transient bump: the noiseless deviation rises to ~0.22 by
   t ≈ 0.6 and stays there (template: 0.219 at 0.6, 0.222 at 0.8,
   0.217 at 1.0), so the plateau averages the coherent pulse over
   time as well as over seeds.
4. **Null** = the same procedure with kick = 0 (identical seeds,
   noise, mode). **Plateau excess** = plateau(signal) − plateau(null).

The null subtraction removes a small systematic offset: in the
kick=0 pilot the null plateau is not exactly zero (mean −0.012 at
sigma_j = 0.5, −0.023 at 1.0 over 6 independent blocks) — a
second-order effect of the nonlinear coupling correlating the
difference field with the base trajectory. The offset is a property
of the noise/mode, not of the kick, and the signal and null pairs
share the same base trajectory, so the excess cancels it.

Secondary statistics (reported, unscored unless a claim names them):
peak of |ensemble-mean deviation| over [0, 1.0]; per-seed peak mean
(the v0.2.0 statistic, for comparison — under independent noise it
measures the noise floor); late-window diagnostics (see Group 3);
transit of the ensemble-mean deviation.

## Methods calibration (kick=0 pilots ONLY — no signal data seen)

Before freezing, two pilots ran with kick = 0 only. They saw NO kicked
data, so they cannot inform any signal bar; they set only the seed
count, the statistic, and the null-offset disclosure above.

- Pilot 1 (null floor vs S): null peak[0,1] at S = 48/128/256 for
  sigma_j = 0.5/1.0/2.0. The max statistic's floor is noisy across
  seed blocks (0.074 at S=256 vs 0.119 at S=1024, sigma_j = 1.0), so
  the max is demoted to a secondary statistic.
- Pilot 2 (statistic comparison, 6 independent seed blocks, S=256):
  at sigma_j = 1.0 the plateau statistic has block mean −0.0232,
  block sd 0.0094 (vs peak mean 0.0766, sd 0.0163; rms mean 0.0353,
  sd 0.0080). The plateau is the most stable statistic and its
  resolution (~0.01) is far below the claim bars. Hence S = 256 and
  the plateau excess as primary statistic.
- Noiseless references (computed from the published v0.1.0 pulse
  shape, stable across seed sets 0–5 and 20000–20005):
  throat plateau [0.5, 1.0] = +0.219 (range 0.2190–0.2194);
  single_twist plateau = −0.537 (range −0.563..−0.521). Note the
  twist's full-window signed fidelity (−1.506, v0.1.0) is a late-time
  extremum over [0, 20]; inside [0, 1] the twist plateau is −0.537
  and its [0, 1] extremum is −0.676. The v0.3.0 twist claims use the
  [0, 1] plateau, not the late extremum.

## Frozen claims (9)

### Group 1 — Is the immunity real? (throat, independent noise)

Protocol: throat mode, kick 1.0 rad A0 → B0, independent-noise twin
runs, dt = 0.05, T = 1.0, window [0, 1.0], plateau [0.5, 1.0],
S = 256 seeds (20000..20255). Plateau excess as defined above.
Noiseless throat plateau = 0.219. v0.2.0 common-noise peak at
sigma_j = 1.0 was 0.229.

- **I1 (decisive — the pulse dies under independent noise).**
  plateau_excess(junction, 1.0) < 0.10 AND
  |plateau_null(junction, 1.0)| < 0.05. Rationale, first half: if the
  v0.2.0 immunity was a common-noise artefact, independent noise on
  the path sites destroys the coherent pulse and the excess collapses
  below half the noiseless plateau. Second half (methods): the null
  offset stays small against the signal scale (pilot: −0.023), so the
  excess is not an artefact of the subtraction. If the first half
  fails, the pulse survives independent noise and the immunity is
  real — the measured value then says how much survives.
- **I2 (dose response).** plateau_excess(junction, 0.25) >
  plateau_excess(junction, 1.0) + 0.05. Rationale: at sigma_j = 0.25
  the path noise is 4x weaker; if the pulse degrades with junction
  heat, the low-sigma arm keeps substantially more signal.
- **I3 (the junction is the weak point, independent noise).**
  plateau_excess(junction, 1.0) <
  plateau_excess(uniform_matched, 1.0) − 0.05. Rationale: same total
  injected power, but junction heat concentrates it on the path
  sites (sigma 1.0) while uniform-matched spreads it (sigma 0.289
  per site); under independent noise the path should suffer more.
  This is the v0.2.0 H1 claim, re-tested where the noise cannot
  cancel.

Arms: junction sigma_j in {0.25, 0.5, 1.0, 1.5, 2.0}; one-hot
{0.5, 1.0, 2.0}; uniform-matched {0.5, 1.0, 2.0}; uniform-same
{0.5, 1.0}; far {1.0}. Signal + null for every arm.

### Group 2 — Twist under independent noise (single_twist)

Protocol: single_twist mode, same twin-run design, junction heat,
sigma_j in {0.25, 0.5, 1.0, 1.5, 2.0}, S = 256. Noiseless twist
plateau = −0.537.

- **I4 (the twist survives moderate heat, dies by 1.0).**
  plateau_excess(twist, 0.5) < −0.25 AND
  |plateau_excess(twist, 1.0)| < 0.25. Rationale, first half: at
  sigma_j = 0.5 the twist keeps over ~45% of its noiseless flip
  (−0.537), so the repulsive bridge still drives the read site
  opposite. Second half: by sigma_j = 1.0 independent noise
  destroys the coherent flip and the excess falls below half the
  noiseless magnitude. Both halves must hold.
- **I5 (the twist outlasts the straight bridge).**
  |plateau_excess(twist, 1.0)| >
  plateau_excess(throat, 1.0) + 0.10. Rationale: the twist's
  noiseless signal is 2.5x the throat's (0.537 vs 0.219), so it has
  more signal to lose before hitting the floor; at sigma_j = 1.0 it
  should still show a flip while the straight pulse is dead. Uses
  the Group 1 throat arm at 1.0.

### Group 3 — Divergence check (throat, T = 20)

Protocol: throat mode, junction heat sigma_j in {1.0, 1.5, 2.0},
independent-noise twin runs, dt = 0.05, T = 20, window [0, 3]
(v0.2.0 convention for the late diagnostic), S = 64 seeds
(20000..20063). Late window = (3, 20]. v0.2.0 common-noise
per-seed late_max: 0.161 at 1.0, 0.903 at 1.5, 1.838 at 2.0.

- **I6 (divergence is worse under independent noise).**
  late_max_perseed_mean(junction, 1.5) > 1.40. Rationale: with
  independent noise the two trajectories decorrelate fully, so the
  read-site phase difference wanders over the whole circle and its
  late-window max approaches pi; bar is the v0.2.0 value + 0.5.
- **I7 (the divergence is incoherent noise, not signal).**
  late_max_mean_dev(junction, 1.5) <
  late_max_perseed_mean(junction, 1.5) / 3. Rationale: independent
  noise differences are zero-mean across seeds, so the
  ensemble-mean deviation stays quiet late even while every
  per-seed pair diverges. If the late growth were a coherent signal
  it would survive averaging and the ratio would be ~1.

### Group 4 — 2D cell finer grid (secondary: motional narrowing)

Protocol: 2D cell 6x8 square lattice (48 sites), order = fraction of
edges with wrapped |dphi| <= 0.3 rad, T = 15, dt = 0.05, tail = last
quarter, 6 seeds (0–5, v0.2.0 convention). Localized heat: hot patch
of 8 sites (x in {0,1}, y in {0,1,2,3}), rest 0. sigma grid
{1.5, 2.0, 2.5, 3.0}; 1.5 and 2.0 re-measured in-script (v0.2.0:
0.775 at 1.5, 0.809 at 2.0). Hypothesis under test: motional
narrowing — at extreme sigma the hot sites spin so fast their
coupling to neighbours averages to zero, so they disturb the cold
bulk less than at 1.5, where the hot phase lingers and drags. The
decoupled limit (cold bulk fully ordered, hot-touching edges random)
is ≈ 0.79 for this lattice, matching the observed 0.809 at 2.0.

- **I8 (the cold bulk stays ordered).** order_2D_local(2.5) > 0.75
  AND order_2D_local(3.0) > 0.75. Rationale: if motional narrowing
  holds, the cold bulk stays ordered even as the hot patch spins
  faster.
- **I9 (plateau, not a transient).**
  |order_2D_local(3.0) − order_2D_local(2.0)| < 0.05, using the
  in-script re-measured 2.0 value. Rationale: the rise from 1.5 to
  2.0 saturates at the decoupled limit; the order neither keeps
  rising nor collapses by 3.0.

## Exploratory (measured, reported, NOT scored)

- E1: full plateau-excess curves vs sigma_j for junction, one-hot,
  uniform-matched, uniform-same, far arms (Group 1).
- E2: peak of |ensemble-mean deviation| over [0, 1] and per-seed
  peak means for all Group 1/2 arms (comparison with the v0.2.0
  statistic; the per-seed peak under independent noise is the noise
  floor).
- E3: transit times of the ensemble-mean deviation (0.05 / 0.10).
- E4: twist plateau-excess curve vs sigma_j (full grid).
- E5: near-wrap fraction per arm (wrapping regime diagnostic; the
  plateau mean is only trusted while this is small — v0.2.0's caveat
  above sigma_j ≈ 1.5 applies here too).
- E6: Group 3 plateau excess at T = 20 (same data, for the record).
- E7: 2D cell order curve, full grid {1.5, 2.0, 2.5, 3.0}.

## Honesty notes

- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg, not derived from geometry.
- Euler stability: kick runs dt = 0.05, crystallization dt = 0.05,
  all at kappa = 1.0. The Euler limit is dt * lambda_max < 2;
  lambda_max ≈ 2*kappa*degree ≤ 12 here, so dt * lambda_max ≤ 0.6
  — stable. If any run looks unstable (non-finite phases, order
  outside [0, 1]), it is discarded as invalid, re-run stable, and
  the discard is reported — never reported as a result.
- Wrapping caveat: above sigma_j ≈ 1.5 the per-seed deviations exceed
  pi and wrap (pilot: near-wrap fraction 0.16 at sigma_j = 2.0); the
  plateau mean is then a wrapped mean and the 1.5/2.0 plateau numbers
  are reported, not trusted as transmission. The scored claims live
  at sigma_j ≤ 1.0, where near-wrap is ≤ 0.02.
- All thresholds above were chosen before seeing any kicked number
  from this extension. The only pre-freeze measurements were the
  kick=0 null pilots (methods calibration) and the noiseless template
  references (published v0.1.0 pulse shape). If a bar fails, the claim
  fails and the failure is reported.
