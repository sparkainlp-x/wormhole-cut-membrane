# Preregistration — wormhole-cut-membrane v0.5.0: the symmetric throat

**Extension of v0.1.0 (9/12 PASS).** This prereg is written BEFORE any
v0.5.0 scored measurement. No number from the scored seed blocks
(noiseless seeds 0–5; detection seeds 40000–40255) under the v0.5.0
protocol has been seen yet. All v0.1.0–v0.4.0 numbers quoted below
are the published, measured values. The only pre-freeze measurements
are the calibration pilots on DISJOINT seeds (100–105 noiseless,
31000–31031 detection) disclosed below — they set the design and the
order of magnitude of the bars and forced four corrections, each
documented with its theory ground. They cannot inform any scored
value: no scored seed was run under the v0.5.0 protocol before
freezing.

## What this version is (hard limit)

Classical toy simulation only. Stdlib-only Python (3.12 on this VM;
no versioned behaviour is used). "Wormhole" stays a topology
metaphor: a shortcut/bridge made by cut-and-reglue surgery on a
phase-oscillator membrane. "Heat" is phase noise sigma. "Symmetry"
is mirror symmetry of the bridge placement about the inject/read
axis (see below). No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No claims
about consciousness or experience. No Phi as a consciousness
measure. D is geometric overlap only. Every number tagged measured /
synthetic / target. Negative results stay in the record.

## The question

v0.1.0's central failure (W1/W2): the two-bridge throat never beats
a single bridge on transit or peak fidelity (both 0.222). Diagnosis:
the inject/read sites (A0/B0) sit ON the first bridge, so the direct
path is 1 hop and the second path (via the bridge at site 1) is 3
hops — the direct bridge sets the peak before the second path
arrives. The named follow-on was the throat-width sweep (1/2/4/8/16
bridges) under independent noise as a detection law. v0.5.0 adds a
symmetry so the throat passes its claims: put the inject and read
sites ON THE MIRROR AXIS between two bridges placed as a mirror
pair, so BOTH channels are exactly equal length and arrive
together. The design goal is "pass all" for the symmetric throat —
but the bars stay honest and frozen: if the symmetric throat still
fails, that failure stays in the record and is itself the result.

## Deep-think ranking — candidate symmetries

Ranked BEFORE freezing, highest value first.

1. **Symmetric injection/read + symmetric bridge placement
   (fused).** Inject and read on the mirror axis between two bridges
   placed as a mirror pair, so both channels are exactly equal
   length. Directly attacks the diagnosed cause (unequal paths):
   the two channels must add constructively by symmetry, so the
   throat should beat a single bridge on peak AND transit. Falsifies
   the "equal paths" explanation either way it lands. Ranked first
   because it is the only candidate that re-tests W1/W2 in a
   geometry where the throat SHOULD win.
2. **Symmetric twist (both bridges pi).** Composes with #1 at zero
   extra machinery (same builder, offset flag). Tests whether the
   star result (sign-flip amplification, v0.1.0 mean −1.506) is a
   one-bridge accident or a throat property. Second because it is
   the same symmetry applied to a second mechanism.
3. **Width sweep as the symmetry.** The named follow-on: widths
   1/2/4/8 with bridges added as mirror pairs about the axis, so
   width adds shorter symmetric channels; peak should grow and
   detection cost should fall. Third because it extends #1 from two
   equal channels to N symmetric channels, and it composes with #1
   (same builder, same inject/read). The noiseless sweep is scored;
   the detection-law sweep is measured but NOT scored (see the
   pilot-forced correction below: its ratio is not freezable).
4. **Symmetric bridge placement alone (old inject/read).**
   REJECTED as a standalone arm: moving the second bridge to
   (24,24) while keeping inject A0/read B0 gives a 49-hop second
   path against a 1-hop direct path — still hopelessly unequal.
   Placement alone does not fix it; the inject/read move is what
   equalizes the paths. Its logic is absorbed into #1.

## The symmetry design (frozen here)

Rings of N = 48, kappa = 1.0, omega uniform in [-0.05, 0.05]
(seeded), Euler dt = 0.05, kick 1.0 rad, twin-run design (kicked vs
unkicked, same seed and omega), initial phases all 0 for transit
runs — all as in v0.1.0.

- **Axis.** Scored axis = site 1 on each ring: inject A1, read B1.
  Bridge site s pairs with its mirror (2 − s) mod 48; the channel
  via bridge s is 2·dist(1, s) + 1 hops on both sides.
- **Widths.** Width 1 = single bridge at site 0 (one 3-hop
  channel) — the exact "throat minus one channel" control: same
  intact rings, same inject/read, so width 1 vs 2 differs ONLY by
  the second equal channel. Width 2 = the pair {0, 2} (two 3-hop
  channels). Width 4 adds {47, 3} (5-hop channels). Width 8 adds
  {46, 4} and {45, 5} (7- and 9-hop channels).
- **No cuts.** Unlike v0.1.0's surgery the rings stay intact and the
  bridges are added as inter-ring edges. The cut is not the active
  ingredient (the v0.1.0 diagnosis was path length and arrival
  time, not the cut). A `cuts=True` variant is measured as
  exploratory only (the pilot showed cuts DISCONNECT the inject /
  read pocket {A1, A2, B1, B2} from both rings — all four of its
  external ring edges are cut — so the kick's phase is conserved
  inside the 4-node pocket and the peak goes to 1/4 = 0.25: a
  disconnection artifact, not a throat effect).
- **Symmetric twist.** `twist=True` puts a pi phase offset on EVERY
  bridge (the symmetric repulsive throat).
- **Antipodal geometry (exploratory).** Axis 12, bridges {0, 24},
  25-hop channels — the long-range version of the same symmetry,
  measured for transit only (the pilot showed its peak is capped
  by conservation; see below).

Theory notes (frozen before measuring):

- **Linear superposition (early).** In the linear regime the
  deviation is the sum of the channel contributions. At fixed early
  time, before drainage, two equal channels give ~2x one channel.
  Pilot: dev(0.5) w2/w1 = 2.00, dev(2.0) twist w2/w1 = 2.09.
- **Drainage (peak).** The second bridge also drains the read
  site faster, so the PEAK ratio is below 2. Pilot: peak w2/w1 =
  1.689. The bar (1.5) sits below the pilot value and far above
  v0.1.0's 1.00.
- **Conservation cap (antipodal).** The kick's total phase (1.0
  rad) is conserved by the deviation dynamics (the coupling terms
  cancel in the sum) and spreads over all 96 sites, so every width
  converges to the same long-time limit 1/96 ≈ 0.0104. A peak-ratio
  claim is unpassable by construction at 25 hops — the throat's
  advantage there can only show in transit time. This is why the
  scored geometry is the minimal radius (axis 1), not the
  antipodal one.
- **Frustration parity (twist).** One pi-offset is topologically
  frustrated (no gauge transformation removes a single pi from a
  cycle) and the repulsive bridge is unstable: the deviation grows
  (pilot: w1 twist reaches −2.25 and is still growing at T = 20,
  confirmed real by a dt = 0.025 re-run, not an Euler artifact).
  Two pi-offsets are gauge-removable (even): flipping the B-side
  sites between the bridges moves both pi's off the bridges and
  onto ring edges, so the symmetric twist is benign — an early
  transient that decays. The twist's sign flip is therefore scored
  on the EARLY window [0, 5], where the dynamics is deterministic
  across seeds; the late-time [0, 20] signed fidelity is
  seed-chaotic for the twist (pilot sd 1.12, per-seed |ratio|
  0.41–2.16) and is reported, not scored.
- **Coupling is not the bottleneck.** Doubling the single bridge's
  coupling changes the peak by 0.3% (pilot 1.003x): ring diffusion,
  not bridge transmission, sets the peak. So a throat gain on peak
  is geometric, not a total-coupling artifact — and the 2kappa
  control is scored as a null (S6).

## Calibration pilots (disjoint seeds — NOT scored data)

Pilot A (seeds 100–101, antipodal axis 12, T = 400): w2 peak
0.01036 (saturated at 1/96) vs w1 0.00822 (still rising); twist
and straight IDENTICAL at the window end (0.01036) — the flip is
a transient diffusion washes out before the conserved limit
dominates. **Correction 1: scored geometry moved from antipodal
to minimal radius (axis 1); antipodal kept as exploratory
(transit only).**

Pilot B (seeds 100–101, axis 1, T = 20): w1 peak 0.0411, w2
0.0694 (ratio 1.689), w4 0.0735, w8 0.0738 (width saturates at
4); w2 twist signed −0.94, w1 twist −2.25 (still growing);
w1@2kappa peak 0.0412 (ratio 1.003); w2+cuts peak 0.250
(the cuts disconnect the 4-node inject/read pocket, so the peak
goes to the conserved 1/4 — a disconnection artifact, confirmed
by a connectivity test). **Correction 2: width claim scored at w4
only (w8 is saturation, exploratory); cuts kept exploratory.**

Pilot C (seeds 100–105 noiseless; seeds 31000–31031 detection):
straight arms are deterministic across seeds (peak sd 0.0000;
ratios identical per seed: w2/w1 1.689, w4/w1 1.789, t02 ratio
0.667, 2kappa ratio 1.003). Twist [0, 20] signed is chaotic
(w1tw −1.59 ± 1.03, w2tw −1.45 ± 1.12; mean ratio 0.91).
**Correction 3: twist claims moved to the early window ([0, 5]
signed) and the fixed-time dev(2.0) ratio.** dt = 0.025 re-run
of the w1 twist reproduces dev(10)/dev(20) to 4 decimals — the
growth is real dynamics. Detection: at sigma_j = 1.0 every arm
is undetectable at S = 256 (S_needed 1968–5558, z ≤ 0.38); at
sigma_j = 0.5 the w2 twist needs ~154 runs, the w2 straight
~977, the w4 straight ~604. **Correction 4: detection scored at
sigma_j = 0.5 only; the width-detection ratio (604 vs 977) is
NOT scored — with diff SE ~35% at S = 256 the S_needed ratio
carries ~±90% sampling error and cannot be frozen honestly. It
is measured and reported as exploratory: width helps the
detection cost (977 → 604) but does not rescue it.**

Pilot D (seeds 100–105, early-window twist): signed[0, 5] all
negative for both twists (w2tw mean −1.04, w1tw mean −0.63);
dev(2.0) ratio w2tw/w1tw = 2.04–2.16 per seed (mean 2.09);
w1tw instability is seed-dependent (4/6 seeds grow to −2.25 by
T = 20, 2/6 stay at −0.25). **S3/S4 frozen on these statistics.**

## Frozen claims (8)

Scored noiseless arms: symmetric throat, axis 1, inject A1, read
B1, kick 1.0, dt = 0.05, T = 20, seeds 0–5. Scored detection
arms: window [2.0, 5.0], T = 6.0, dt = 0.05, junction noise
(bridge sites + ring neighbours, `symmetric_junction_sites`),
omega seed s + 777777 (v0.4.0 fix), noise seeds s / s + 10000,
S = 256 seeds 40000–40255. S_needed is the v0.4.0 unpaired
3-sigma formula.

- **S1 (fidelity: the throat beats a single bridge).**
  peak(w2) >= 1.5 x peak(w1), means over 6 seeds. Rationale:
  two equal channels add (early ratio 2.0, pilot peak ratio
  1.689 after drainage); v0.1.0's ratio was 1.00.
- **S2 (transit: the throat is faster).** Transit time to a 0.02
  rad deviation at the read site: t(w2) < 0.8 x t(w1), means
  over 6 seeds (non-arrival counts as infinite). Rationale: the
  two channels deliver the deviation twice as fast on the rising
  edge (pilot ratio 0.667).
- **S3 (the symmetric twist flips the sign).** Signed fidelity
  over the early window [0, 5]: signed(w2 twist) < -0.10 AND
  |signed(w2 twist)| >= 0.5 x peak(w2 straight). Both halves
  must hold. Rationale: the flip is the topology signature; the
  pilot mean is -1.04 (15x the straight peak).
- **S4 (two channels add for the twist).** |dev(2.0)| for the w2
  twist >= 1.5 x |dev(2.0)| for the w1 twist, means over 6
  seeds. Rationale: at fixed early time the two equal repulsive
  channels sum linearly (pilot ratio 2.09, per-seed 2.04–2.16).
- **S5 (width helps, to 4).** peak(w4) >= 1.5 x peak(w1), means
  over 6 seeds. Rationale: the second mirror pair adds shorter
  (5-hop) channels (pilot ratio 1.789). Width 8 is saturation,
  exploratory.
- **S6 (the gain is geometric, not coupling).** peak(w1 @ 2kappa)
  < 1.2 x peak(w1), means over 6 seeds. Rationale: the bridge is
  not the bottleneck — ring diffusion is (pilot ratio 1.003).
  If S1 passes and S6 passes, the throat's gain cannot be
  explained by total coupling.
- **S7 (the flip is detectable at moderate heat).**
  S_needed(w2 twist, sigma_j = 0.5) <= 512. Rationale: the
  twist's signal (-0.40 pilot diff) is ~6x the straight pulse's,
  so a few hundred runs clear the 3-sigma bar (pilot 154 at
  S = 32; the 512 cap allows for the pilot's large diff
  sampling error — see Correction 4).
- **S8 (the flip is cheaper to detect than the pulse).**
  S_needed(w2 twist, sigma_j = 0.5) < S_needed(w2 straight,
  sigma_j = 0.5). Rationale: the v0.4.0 D4 lesson in the
  symmetric geometry — the twist's larger signal buys
  detectability (pilot 154 vs 977).

## Exploratory (measured, reported, NOT scored)

- E1: full noiseless table (w1/w2/w4/w8, w1/w2 twist, w1@2k,
  w4 twist, w2+cuts), peaks, signed [0, 5] and [0, 20], dev(2.0),
  transit 0.02/0.05, per-seed values.
- E2: width 8 saturation (peak(w8) vs peak(w4)) and the w4 twist
  early-window values.
- E3: the single-twist instability's seed dependence: fraction
  of seeds with |signed[0, 20]| > 1.0 for w1 twist vs w2 twist,
  and the dt = 0.025 confirmation run.
- E4: antipodal geometry (axis 12, T = 400): transit to 0.005
  and 0.008 for w1/w2, dev at t = 100/200/400, and the old
  v0.1.0 throat/single at the antipode (pilot: old throat 0.01068
  vs old single 0.00059) — plus the base-trajectory bridge phase
  difference |phi_B0 - phi_A0| as the mechanism check for why
  the cut old-single is 14x below the symmetric w1.
- E5: full detection table (unpaired S_needed, z at 256):
  straight w1/w2/w4 and twist w1/w2 at sigma_j = 0.5 and 1.0 —
  the width-detection law as measured (not scored).
- E6: bootstrap clear fractions at S = S_needed and at 256, and
  bootstrap S_needed_80, for the two scored detection arms
  (v0.4.0 method, 200 draws, seed 12345).
- E7: per-seed plateau distribution shapes (skew, excess
  kurtosis, min/max) for every detection arm.
- E8: paired per-seed excess and paired S_needed (diagnostic
  only, v0.4.0 convention).

## Honesty notes

- The twist is a pi phase offset on the bridge coupling — a
  modelling choice, stated here, not derived from geometry.
- Euler stability: kick runs dt = 0.05, kappa = 1.0. The Euler
  limit is dt * lambda_max < 2; lambda_max <= 2*kappa*degree
  <= 12 here (max degree 4 at w8 bridge sites), so
  dt * lambda_max <= 0.6 — stable. The w1-twist growth was
  checked at dt = 0.025 and reproduces: it is repulsive-bridge
  dynamics, not an integrator artifact. If any run looks
  unstable (non-finite phases), it is discarded as invalid,
  re-run stable, and the discard is reported — never reported
  as a result.
- Wrapping caveat: the scored detection arms live at sigma_j =
  0.5, where per-seed plateaus stay far from wrapping (pilot
  |plateau| max ~2.5 at sigma_j = 1.0 is reported in E7; the
  sigma_j = 1.0 arms are exploratory). The [0, 20] twist signed
  values approach -pi on unstable seeds — that is the physical
  saturation of the repulsive-bridge growth, reported as such.
- The scored noiseless seeds (0–5) are the v0.1.0 block; the
  pilots used 100–105. The scored detection seeds (40000–40255)
  are a fresh block; the pilot used 31000–31031. No scored seed
  was run under the v0.5.0 protocol before freezing.
- All thresholds above were chosen before seeing any scored
  number from this extension. If a bar fails, the claim fails
  and the failure is reported.
