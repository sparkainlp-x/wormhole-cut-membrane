# Results — wormhole-cut-membrane v0.5.0: the symmetric throat

**Score: 8/8 claims PASS.** Measured Dec 10, 2026. Local only — NOT
pushed to GitHub. Scored seeds: noiseless 0–5, detection 40000–40255
(S = 256). All numbers measured unless tagged otherwise. Full numbers
in `results_v0.5.0.json`.

## The headline

**The symmetry works: the throat passes all its claims.** The
symmetric throat (inject/read on the mirror axis between two mirror
bridges) beats a single bridge on peak fidelity (1.69x, v0.1.0's
ratio was 1.00) and on transit (0.67x the time to 0.02 rad). The
symmetric twist flips the sign with a 2.13x two-channel addition at
fixed early time, and the flip is detectable in 128 runs at
sigma_j = 0.5 while the straight pulse needs 647. The throat's gain
is geometric, not coupling: doubling the single bridge's coupling
changes the peak by 0.3%.

## Verdicts

### S1 (fidelity) — PASS

peak(w2) = 0.0694, peak(w1) = 0.0411, ratio **1.689 >= 1.5**.
Per-seed ratios identical to 3 decimals (straight arms are
deterministic across omega seeds). v0.1.0's throat/single ratio was
1.000; the symmetry is the difference.

### S2 (transit) — PASS

Transit to 0.02 rad: t(w2) = 0.70, t(w1) = 1.05, ratio **0.667 <
0.8**. Identical on all 6 seeds. (Side note: the w1@2k control
reaches 0.02 faster still, 0.55 — doubling the coupling speeds
early arrival without raising the peak. Transit alone does not
distinguish geometry from coupling; S1 + S6 together do.)

### S3 (symmetric twist flips) — PASS

Signed fidelity over the early window [0, 5]: w2 twist =
**-1.3535 < -0.10**, and |signed| = 1.3535 is 19.5x the straight
w2 peak (0.0694), far above the 0.5x bar. All 6 seeds negative
(per-seed: -1.40, -1.68, -0.95, -2.10, -1.46, -0.53).

### S4 (two channels add for the twist) — PASS

|dev(2.0)|: w2 twist 0.3971 vs w1 twist 0.1866, ratio **2.128 >=
1.5**. Per-seed ratios 2.02–2.24 — the linear-superposition
prediction (~2) holds on every seed.

### S5 (width helps, to 4) — PASS

peak(w4) = 0.0735 vs peak(w1) = 0.0411, ratio **1.789 >= 1.5**.
Width 8 peaks at 0.0738 — saturation, as predicted (the added
pairs arrive later and weaker and add drainage).

### S6 (gain is geometric, not coupling) — PASS

peak(w1 @ 2kappa) = 0.0412 vs peak(w1) = 0.0411, ratio **1.003 <
1.2**. Doubling the bridge coupling does nothing to the peak:
ring diffusion, not bridge transmission, is the bottleneck. S1 +
S6 together rule out the total-coupling explanation of the
throat's gain.

### S7 (flip detectable at moderate heat) — PASS

S_needed(w2 twist, sigma_j = 0.5) = **128 <= 512**. z at S = 256
is 4.25; bootstrap clear fraction at S = S_needed is 0.55 (in the
[0.30, 0.70] gate — the analytic law is verified); bootstrap
S_needed_80 = 256. Per-seed plateau distribution is platykurtic
(excess kurtosis -0.681), as in v0.4.0.

### S8 (flip cheaper to detect than pulse) — PASS

S_needed(w2 twist, 0.5) = **128 < 647** = S_needed(w2 straight,
0.5). The twist's ~6x larger signal buys detectability, the
v0.4.0 D4 lesson in the symmetric geometry. (The single twist is
also detectable, 155 runs — the symmetric twist is cheaper than
the single twist too.)

## What the pilots got right, and what they got wrong

- **Right:** the early-time linear superposition (dev ratio ~2.0);
  the drainage correction to the peak ratio (1.689 vs the naive
  2.0); the conservation cap at long range; the 2kappa null; the
  width saturation; the detection scale at sigma_j = 0.5 (pilot
  154 vs scored 128 for the twist).
- **Wrong — the frustration-parity theory note.** The prereg
  argued two pi-offsets are gauge-removable and therefore the
  symmetric twist is benign (an early transient that decays). The
  pilot seeds (100–105) all decayed, which supported it. The
  SCORED seeds (0–5) falsify it: the w2 twist grows late to
  -2.88 on 4/6 seeds (per-seed signed[0, 20]: -2.88, -2.89,
  -0.95, -2.89, -2.88, -0.53), essentially the same late growth
  as the single twist. The gauge move relocates the pi's onto
  ring edges, which can themselves go unstable — the instability
  moves, it does not vanish. The early-window design of S3/S4 is
  what saved the claims: the flip and the two-channel addition
  are early, deterministic facts; the late-time behaviour is
  seed-chaotic for both twists and no parity claim about it
  survives. The single-twist instability is likewise
  seed-dependent on scored seeds: it grows to -2.27 on seeds 1
  and 3, partially on seed 4 (-0.80), and not at all on seeds 0,
  2, 5.
- **The dt check confirms the growth is real dynamics:** at dt =
  0.025 the w1-twist dev(10)/dev(20) reproduce the dt = 0.05
  values to 3 decimals on both checked seeds (seed 0 decays,
  seed 1 grows to -2.27 either way). Not an Euler artifact.

## Exploratory findings

- **Antipodal geometry (axis 12, 25-hop channels): the symmetry
  halves transit time.** t(0.005): w2 86.3 vs w1 171.9 (ratio
  0.50); t(0.008): 142.3 vs 375.9 (0.38). The peak is capped by
  conservation at 1/96 = 0.0104 for both (w2 0.01036, w1 0.00822
  still rising at T = 400) — exactly as the prereg predicted.
- **The old v0.1.0 throat at the antipode is fastest of all**
  (t(0.005) = 69.2, peak 0.01068) — and the old single never
  arrives (peak 0.00059, t(0.005) = None). **Mechanism, measured
  post-hoc:** it is pure graph distance, not phase gradients.
  The bridge-gap diagnostic (mean |dphi| across A0–B0: 0.037
  symmetric w1 vs 0.030 old single) and the ring-edge gaps
  (0.027 vs 0.030) are nearly identical, ruling out the
  cos(dphi) bottleneck. The omega = 0 re-run reproduces all
  three antipodal numbers EXACTLY (0.00822 / 0.00060 / 0.01068),
  proving the effect is pure topology. The real distances: in
  the old single the cut at (0,1) blocks the short route, so
  A12→A0 is 36 hops (via A47), and the full inject→read path is
  **73 hops**, not 25. The old throat's short channel (via
  bridge 1) is **23 hops**, shorter than the symmetric 25 — so
  the old throat wins at the antipode by having one shorter
  channel, while the symmetric throat wins by having two equal
  ones. Both beat the single bridge; by different mechanisms.
- **Width and detection cost: minimum at width 2.** S_needed at
  sigma_j = 0.5: w1 1756, w2 647, w4 715. Width 1→2 helps a lot
  (signal doubles); width 2→4 slightly hurts — the extra bridges
  add hot junction sites (noise, sd 0.398 → 0.442) faster than
  they add signal (diff 0.066 → 0.070). The width-detection law
  saturates even earlier than the noiseless peak does. At
  sigma_j = 1.0 nothing is detectable at S = 256 (S_needed
  2425–3993, z ≤ 0.97; bootstrap clear fraction at 256 is 0.00
  on every arm) — the twist's signal itself collapses at 1.0
  (diff -0.080 vs -0.400 at 0.5), the v0.3.0 lesson that
  nonlinear amplification is noise-sensitive.
- **The straight pulse survives noise exactly, as in v0.3.0:**
  the w2 diff at sigma_j = 0.5 (+0.0664) equals the noiseless
  windowed mean (~0.063); at 1.0 it is +0.0584. Noise adds
  variance, not bias.
- **Cuts disconnect the throat (confirmed by test):** the w2+cuts
  peak is 0.2500 = 1/4 — the kick's phase conserved inside the
  isolated 4-node pocket {A1, A2, B1, B2}. A disconnection
  artifact, not a throat effect; cuts are not a valid variant of
  this design.
- **Width-4 twist (exploratory):** early signed -1.93, peak
  2.38, dev(2.0) -0.49 — the widest early flip measured; its
  late growth reaches -3.05 (near -pi) on 4/6 seeds.

## Honest limits (carried from the prereg)

- "Wormhole", "symmetry", "heat" are model metaphors. No claims
  about real wormholes, spacetime, gravity, quantum mechanics,
  brains, or living systems. No consciousness claims. No Phi.
- The twist is a pi phase offset on the bridge coupling — a
  modelling choice, not derived from geometry.
- The scored detection arms live at sigma_j = 0.5; the sigma_j =
  1.0 arms are exploratory (nothing detectable there at S = 256).
- The [0, 20] twist signed values approach -pi on unstable seeds
  — the physical saturation of repulsive-bridge growth, reported
  as such, not scored.
- The prereg's frustration-parity theory note is falsified by the
  scored seeds (see above); the early-window claims stand on
  their own measured numbers.
- Every number above is measured. The only synthetic numbers in
  this package remain the pilot seed blocks (disjoint, disclosed
  in the prereg).
