# Preregistration — wormhole-cut-membrane v0.2.0: heating junction

**Extension of v0.1.0 (9/12 PASS).** This prereg is written BEFORE any
v0.2.0 measurement. No number from this extension has been seen yet.
All v0.1.0 numbers quoted below are the published, measured values.

## What "heating junction" means here (hard limit)

Classical toy simulation only. Stdlib-only Python 3.11. "Heat" is phase
noise sigma (Wiener noise: per-step phase increment sigma * sqrt(dt) *
gauss). "Junction" is the throat bridge sites and their immediate
neighbours. "Wormhole" stays a topology metaphor. No claims about real
wormholes, spacetime, gravity, quantum mechanics, brains, or living
systems. No claims about consciousness or experience. No Phi as a
consciousness measure. D is geometric overlap only. Every number tagged
measured / synthetic / target. Negative results stay in the record.

## System (inherited from v0.1.0, unchanged)

- Two rings A (sites 0..47) and B (sites 48..95), N = 48 each, Kuramoto
  coupling kappa = 1.0, omega_i uniform in [-0.05, 0.05] (seeded).
- Throat mode: cuts remove the within-ring edges (0,1) on each ring;
  bridges A0–B0 and A1–B1 at kappa. Single_twist mode: one bridge
  A0–B0 with a pi phase offset (repulsive bridge).
- Kick: 1.0 rad, injected once at t = 0 at A0, read at B0.
- Twin-run design with COMMON NOISE: every kick measurement runs two
  trajectories with the same seed and the same omega AND the same noise
  path (same per-site noise list, same rng seed, so the noise increments
  are identical in both runs). The reported deviation is (kicked phase
  − unkicked phase) at the read site. The noise cancels to first order;
  what remains is the kick's effect propagating through a noisy medium.
- **Windowed peak (methods choice, frozen here).** With noise, the
  kicked/unkicked difference can keep growing by chaotic amplification
  long after the transmitted pulse has passed, so the peak and the
  transit are measured over t in [0, 3.0] only (the pulse arrives at
  ~0.1–0.35 and peaks at ~0.35 in v0.1.0). A late-window diagnostic,
  max |dev| over (3, 20], is recorded unscored to show whether
  late-time growth contaminates the window.
- Seeds: 6 (seeds 0–5) for all dynamics runs, as in v0.1.0.

## Site sets (frozen)

Per-site noise is a list of sigma values, one per site (96 sites).

- **Junction (8 sites):** {A0, B0, A1, B1} plus their immediate
  neighbours {A47, B47, A2, B2}. In throat mode these are exactly the
  bridge endpoints and their ring neighbours. In single_twist mode the
  same 8 sites are used (A1/B1 are then ordinary near-junction ring
  sites), so all junction-heat arms are comparable.
- **Bridge-1 neighbourhood (4 sites):** {A0, B0, A47, B47} — the
  injection/read bridge and its ring neighbours. Used for one-bridge
  heating (H2).
- **Far pattern (8 sites):** the junction pattern translated by +24
  sites per ring: {A23, A24, A25, A26, B23, B24, B25, B26}. Same local
  geometry as the junction, far from it. Exploratory control (E1).
- **Uniform heat:** the same sigma on all 96 sites.
- **Matched total power:** uniform sigma_u = sigma_j * sqrt(8/96)
  = sigma_j / sqrt(12) ≈ 0.2887 * sigma_j, so the total injected
  noise power (sum of sigma^2 over sites) equals the junction arm's.

## Deep think — junction geometries ranked by expected information value

Ranked BEFORE freezing, highest value first. The brief asked whether a
sharper geometry than uniform junction noise exists.

1. **One-bridge-hot asymmetry (claim H2).** Heat ONLY the A0–B0 bridge
   neighbourhood (4 sites); leave the A1–B1 bridge cold. Decisive
   because v0.1.0 showed the second bridge contributes NOTHING to the
   transmitted peak (identical to 4 decimals): the throat behaves like
   a single bridge. One-bridge heating asks what the spare bridge is
   FOR. If transmission dies just as much with one bridge hot as with
   both hot, the spare is not a backup — redundancy is nil. If the cold
   spare rescues transmission, the second channel finally does work,
   but only as a backup. Either way the result is decisive about the
   throat's real structure, and it directly attacks the biggest v0.1.0
   negative (W1). **Chosen as the single most decisive measurement.**
2. **Uniform junction noise (claims H1, H3).** The baseline: all 8
   junction sites hot. Necessary as the reference arm — every
   asymmetric result is measured against it. Without it, H2 has no
   "both hot" to compare against.
3. **Heat gradient across the junction (considered, NOT run).** Sigma
   ramping from the A side (hot) to the B side (cold) across the
   bridge, testing directional asymmetry of transmission. Lower rank:
   the kick is already directional, so a gradient confounds geometry
   with direction, and the readout (peak at B0) cannot separate the
   two. Dropped for scope.
4. **One-ring-only junction heat (considered, NOT run).** Heat A0/A1
   only, B0/B1 cold: injection-side vs reception-side damage. Lower
   rank: subsumed by one-bridge-hot for the transmission question,
   since the A0–B0 bridge already straddles injection and reception.
5. **Far-heat control (exploratory E1).** Same 8-site pattern
   translated to the antipodes. Attribution control: if far heat also
   kills transmission, the effect is "any 8 hot sites", not "the
   junction". Unscored, reported.

**Outside-the-box variant chosen: one-bridge-hot asymmetry (rank 1).**

## Frozen claims (9)

### Group 1 — Junction melting of transmission

Protocol: throat mode, kick 1.0 rad A0 → B0, twin-run common noise,
dt = 0.05, T = 20, window [0, 3.0], 6 seeds. Peak = mean over seeds
of max |dev| in the window / kick. sigma_j grid {0.25, 0.5, 1.0, 1.5,
2.0} for junction heat; one-hot grid {0.5, 1.0, 2.0}; uniform-matched
for sigma_j in {0.5, 1.0, 2.0}; uniform same-sigma for {0.5, 1.0}
(reference arm). No-heat throat peak = 0.222 (v0.1.0, measured).

- **H1 (the junction is the weak point).** At sigma_j = 1.0:
  peak_junction < 0.10 AND peak_uniform_matched > 0.15. Rationale: the
  transmitted pulse must pass exactly through the heated bridge
  endpoints, so junction heat attacks the path itself; uniform heat at
  matched total power spreads the same power over 96 sites, so the
  path sites see ~0.29 sigma and the pulse survives. Both halves must
  hold.
- **H2 (one bridge hot = both hot).** |peak_one_hot(1.0) −
  peak_both_hot(1.0)| < 0.05. Rationale: v0.1.0 showed the second
  bridge contributes nothing to the peak, so heating only the
  injection/read bridge should kill transmission just as much as
  heating both. If the cold spare rescues transmission instead, the
  claim fails and the spare is a real backup — that failure would be
  the more interesting result.
- **H3 (death point).** peak_junction(1.5) < 0.05. Rationale: at
  sigma_j = 1.5 the bridge endpoints diffuse with std ~0.9 rad over
  the transit window, comparable to the kick itself, so the coherent
  pulse should be gone.

### Group 2 — Junction heat vs ring order

Protocol: throat mode, equilibrate from random init, T = 20, dt = 0.1,
6 seeds (same as v0.1.0 W3). r = (mean r_A + mean r_B) / 2 at the final
state. Arms: junction heat sigma_j in {0.5, 1.0, 2.0}; uniform matched
power sigma_u = sigma_j / sqrt(12) in {0.144, 0.289, 0.577};
uniform same-sigma {2.0} as context. No-heat r ≈ 0.5 (v0.1.0 W3:
rings fall into winding states from random init).

- **H4 (the junction insulates, but total power rules).**
  r_junction(2.0) >= 0.35 AND r_uniform_matched(0.577) >
  r_junction(2.0) + 0.05. Rationale, first half: only 8 of 96 sites
  are hot, so the noiseless bulk still locks (modulo winding) and the
  rings stay substantially ordered even with the junction blasted.
  Second half: at matched total power the noise is spread over all
  sites at sigma = 0.577, i.e. D = sigma^2/2 = 0.166, well below the
  ring's critical D_c ≈ 1.0 (effective coupling 2*kappa over 2
  neighbours), so the uniformly heated rings order MORE than the
  junction-heated ones — concentration hurts more than the same power
  spread out. Both halves must hold.

### Group 3 — Twist under heat

Protocol: single_twist mode, kick 1.0 rad A0 → B0, twin-run common
noise, junction heat (8-site set) sigma_j in {0.25, 0.5, 1.0, 1.5,
2.0}, dt = 0.05, T = 20, window [0, 3.0], 6 seeds. Signed fidelity =
deviation extremum with largest |value| in the window, keeping sign,
divided by the kick. No-heat mean signed fidelity = −1.506 (v0.1.0,
measured; the twist flips AND amplifies).

- **H5 (the twist survives moderate heat, dies under heavy heat).**
  signed(0.5) < −0.50 AND |signed(2.0)| < 0.50. Rationale, first half:
  at sigma_j = 0.5 the noise std over the transit window is ~0.3 rad,
  well below the kick, so the repulsive bridge should still drive the
  read site opposite with a large magnitude. Second half: at
  sigma_j = 2.0 the noise dominates the medium and the coherent
  amplified pulse should collapse toward zero. Both halves must hold.

### Group 4 — Crystallize cell at the junction

Protocol: 2D cell 6x8 square lattice (48 sites, 4 neighbours), 3D cell
4x4x3 cube (48 sites, 6 neighbours), periodic. Order = fraction of
edges with wrapped |dphi| <= 0.3 rad, equilibrated T = 15, dt = 0.05
(0.05, not the v0.1.0 0.1, for stability margin at high sigma; the
uniform baselines are re-measured in-script at the same dt, so all
comparisons are internal), tail = last quarter, 6 seeds.
Localized heat: hot patch of 8 sites at sigma_j, rest 0 — 2D patch
x in {0,1}, y in {0,1,2,3}; 3D patch x in {0,1}, y in {0,1},
z in {0,1}. Uniform heat: same sigma on all 48 sites. sigma grids:
local {0.5, 1.0, 1.5, 2.0}, uniform {0.5, 1.0, 2.0}. v0.1.0 uniform
orders at sigma = 2.0: 2D 0.14, 3D 0.17 (dt = 0.1; re-measured here).

- **H6 (the 3D advantage holds at the junction).**
  order_3D(local, 1.0) − order_2D(local, 1.0) > 0.05. Rationale: each
  hot site in 3D has 6 cold neighbours holding it vs 4 in 2D, so the
  hot patch is held closer to the cold lattice and disorder spreads
  less far.
- **H7 (localized heat melts less than uniform heat).** At sigma = 2.0,
  order_local − order_uniform > 0.30 for BOTH cells. Rationale: with
  only 8 of 48 sites hot, the cold bulk stays ordered (uniform sigma =
  2.0 melts the whole cell to ~0.15), so the localized order should
  stay far above the uniform order. Both halves must hold.

### Group 5 — Observers under junction heat

Protocol: two-ring system, modes throat and uncut. Background uniform
noise sigma_A = 0.2 fixed on ring A, sigma_B in {0.0, 0.2, 0.4, 0.6,
0.8} on ring B (v0.1.0 group-4 design — the background asymmetry is
what makes the joint task hard for single observers). Junction heat
sigma_j applied ON TOP: per-site sigma = max(background, sigma_j) on
the 8 junction sites, background elsewhere. Equilibrate T = 20,
dt = 0.1, 6 seeds per sigma_B. External observers, one per ring,
coarse-wide (3-bit, all sites of their own ring, observation noise
0.05). Joint task: estimate joint order R = |mean over all 96 sites
of exp(i phi)| within 0.05. Reward = acc_pooled − max(acc_A, acc_B).
sigma_j in {0, 0.5, 1.0, 2.0}; sigma_j = 0 reproduces v0.1.0 group 4
(reward_throat 0.733, reward_uncut 0.800, measured).

- **H8 (synergy survives junction heat).** reward_throat(1.0) > 0.30.
  Rationale: the background asymmetry keeps single observers wrong
  about the joint order, while the pooled observer still sees all 96
  sites; junction heat degrades all accuracies but the pooled advantage
  should persist.
- **H9 (the throat still shrinks the reward under heat).**
  reward_throat(0.5) < reward_uncut(0.5) − 0.03. Rationale: the throat
  locks the rings' mean phases, so each single observer's estimate of
  the joint order improves slightly while the pooled observer stays
  near ceiling — the same mechanism as v0.1.0 X2, now under junction
  heat.

## Exploratory (measured, reported, NOT scored)

- E1: far-heat transmission at sigma = 1.0 (throat, kick): peak and
  transit. Expectation: near the no-heat 0.222 — heat far from the
  path should spare transmission.
- E2: full death curves — peak and transit vs sigma_j for junction,
  one-hot, and uniform-matched arms.
- E3: twist signed-fidelity curve vs sigma_j (full grid).
- E4: ring-order curves — r vs sigma_j for junction, uniform-matched,
  and uniform same-sigma arms.
- E5: cell order curves — local and uniform, 2D and 3D, full grids.
- E6: observer reward curves — reward vs sigma_j for throat and
  uncut, full grid.
- E7: late-window diagnostic — max |dev| over (3, 20] for the kick
  arms, to show whether late-time growth contaminates the windowed
  peak.

## Honesty notes

- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg, not derived from geometry.
- Euler stability: kick runs dt = 0.05, equilibration dt = 0.1,
  crystallization dt = 0.05, all at kappa = 1.0. The Euler limit is
  dt * lambda_max < 2; lambda_max ≈ 2*kappa*degree ≤ 12 here, so
  dt * lambda_max ≤ 1.2 at dt = 0.1 and ≤ 0.6 at dt = 0.05 — stable.
  If any run looks unstable (non-finite phases, order outside [0, 1]),
  it is discarded as invalid, re-run stable, and the discard is
  reported — never reported as a result.
- All thresholds above were chosen before seeing any number from this
  extension. If a bar fails, the claim fails and the failure is
  reported.
