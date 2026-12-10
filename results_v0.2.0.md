# Results — wormhole-cut-membrane v0.2.0: heating junction

**Score: 5/9 claims PASS.** Measured Dec 9, 2026. Stdlib-only Python
3.11, 6 seeds, N = 48 per ring, kappa = 1.0. Full numbers in
`results_v0.2.0.json`. All numbers below are **measured** unless tagged
otherwise. No bar was moved after any measurement. Prereg:
`prereg_v0.2.0.md` (frozen before the run).

Headline: junction heat does NOT kill throat transmission. The
transmitted peak is flat (0.222 → 0.229) up to sigma_j = 1.0, and the
twist keeps flipping under heavy heat. The extension's central
hypothesis — the junction is the weak point — is falsified on the
transmission and order measures, and holds only for the crystallize
cells, where localized heat melts far less than uniform heat.

## Claim verdicts

| Claim | Bar (frozen) | Measured | Verdict |
|---|---|---|---|
| H1 junction is the weak point | peak_j(1.0) < 0.10 AND peak_um(1.0) > 0.15 | 0.229 AND 0.222 | **FAIL** |
| H2 one bridge hot = both hot | \|peak_1hot(1.0) − peak_both(1.0)\| < 0.05 | \|0.237 − 0.229\| = 0.008 | **PASS** |
| H3 death point | peak_j(1.5) < 0.05 | 0.286 | **FAIL** |
| H4 junction insulates, total power rules | r_j(2.0) >= 0.35 AND r_um(0.577) > r_j(2.0) + 0.05 | 0.488 AND 0.466 | **FAIL** (2nd half) |
| H5 twist survives 0.5, dies by 2.0 | signed(0.5) < −0.50 AND \|signed(2.0)\| < 0.50 | −0.831 AND 0.542 | **FAIL** (2nd half, by 0.042) |
| H6 3D advantage at the junction | order_3D(loc,1.0) − order_2D(loc,1.0) > 0.05 | 0.904 − 0.816 = 0.087 | **PASS** |
| H7 localized melts less | order_loc(2.0) − order_uni(2.0) > 0.30, both cells | 2D 0.658, 3D 0.623 | **PASS** |
| H8 synergy survives junction heat | reward_throat(1.0) > 0.30 | 0.733 | **PASS** |
| H9 throat still shrinks reward | reward_throat(0.5) < reward_uncut(0.5) − 0.03 | 0.767 < 0.870 | **PASS** |

## Group 1 — Junction melting of transmission (measured)

Throat, kick 1.0 rad A0 → B0, twin-run common noise, window [0, 3].

| arm | sigma | peak | signed | late_max (3, 20] | transit 0.05 / 0.10 |
|---|---|---|---|---|---|
| junction | 0.25 | 0.222 | +0.222 | 0.151 | 0.10 / 0.15 |
| junction | 0.50 | 0.223 | +0.223 | 0.153 | 0.10 / 0.16 |
| junction | 1.00 | 0.229 | +0.229 | 0.161 | 0.10 / 0.18 |
| junction | 1.50 | 0.286 | +0.286 | 0.903 | 0.10 / 0.19 |
| junction | 2.00 | 0.680 | −0.330 | 1.838 | 0.12 / 0.29 |
| one-hot | 0.50 | 0.221 | +0.221 | 0.154 | 0.10 / 0.16 |
| one-hot | 1.00 | 0.237 | +0.237 | 0.197 | 0.10 / 0.17 |
| one-hot | 2.00 | 0.592 | +0.059 | 1.296 | 0.10 / 0.28 |
| uniform matched | 0.50 | 0.222 | +0.222 | 0.151 | 0.10 / 0.15 |
| uniform matched | 1.00 | 0.222 | +0.222 | 0.152 | 0.10 / 0.15 |
| uniform matched | 2.00 | 0.223 | +0.223 | 0.156 | 0.10 / 0.17 |
| uniform same | 0.50 | 0.222 | +0.222 | 0.155 | 0.10 / 0.17 |
| uniform same | 1.00 | 0.237 | +0.237 | 0.234 | 0.10 / 0.18 |
| far | 1.00 | 0.222 | +0.222 | 0.151 | 0.10 / 0.15 |

- **H1 FAILS, and the failure is clean.** The peak is flat at
  0.222–0.229 from sigma_j = 0.25 to 1.0 (per-seed values at 1.0:
  0.216–0.240, all positive sign). The junction is NOT the weak
  point for transmission. Why the prereg reasoning was wrong: in the
  twin-run design the noise is COMMON to both runs, so it cancels to
  first order — the deviation feels the noise only through the medium
  it propagates in, and the noisy medium still carries the pulse. The
  pulse rides the coupling, not the quiet.
- **H2 PASSES.** One bridge hot (0.237) ≈ both hot (0.229) at
  sigma = 1.0; difference 0.008. The cold spare bridge carries
  nothing for the peak — as v0.1.0's W1 already suggested, the throat
  behaves like a single bridge, and heating the second bridge changes
  nothing. Redundancy is nil, measured twice over.
- **H3 FAILS.** The peak does not die by sigma_j = 1.5; it is 0.286,
  and the mean is pulled up by one seed at 0.571 (other five seeds
  0.19–0.28). At 2.0 the mean peak is 0.680 with mixed signs
  (signed values −1.06, −1.42, +0.35, +0.49, −0.55, +0.21) — see the
  caveat below: above ~1.5 the windowed peak stops measuring
  transmission at all.
- **Caveat — the measurement breaks down above sigma_j ≈ 1.5.**
  The late-window diagnostic explodes (0.16 at 1.0 → 0.90 at 1.5 →
  1.84 at 2.0): the kicked and unkicked runs separate chaotically and
  the deviation reaches O(1) at late times. At 2.0 the divergence is
  already inside the [0, 3] window (two seeds exceed 1.0). So the
  1.5/2.0 peak numbers are divergence-dominated, not pulse-dominated.
  The clean statement is: the coherent pulse survives junction heat
  up to sigma_j ≈ 1.0–1.5; beyond that this method cannot tell pulse
  from divergence. The far-heat control (E1) behaves exactly as
  expected: peak 0.222, identical to no heat.

## Group 2 — Junction heat vs ring order (measured)

Throat, equilibrate from random init, T = 20, dt = 0.1. r = mean of
r_A and r_B over 6 seeds.

| arm | sigma | r |
|---|---|---|
| junction | 0.50 | 0.486 |
| junction | 1.00 | 0.521 |
| junction | 2.00 | 0.488 |
| uniform matched | 0.50 (0.144) | 0.481 |
| uniform matched | 1.00 (0.289) | 0.469 |
| uniform matched | 2.00 (0.577) | 0.466 |
| uniform same | 2.00 | 0.143 |

- **H4 FAILS on the second half (first half passes).** r_junction(2.0)
  = 0.488 >= 0.35: the rings stay ordered with the junction blasted,
  as predicted. But r_uniform_matched(0.577) = 0.466, NOT greater than
  r_junction + 0.05 = 0.538. The mean-field prediction was wrong:
  both arms sit at r ≈ 0.47–0.49 because the order is dominated by
  the winding-state base (rings fall into winding states from random
  init, r ≈ 0.5, v0.1.0 W3), which neither arm's noise breaks within
  T = 20. The noise level is irrelevant next to the winding base at
  these sigmas. The same-sigma arm shows the insulation is real in
  the other comparison: uniform sigma = 2.0 melts the rings to
  r = 0.143 while junction sigma = 2.0 leaves r = 0.488.
- Side observation: junction heat slightly RAISES r at sigma_j = 1.0
  (0.521 vs ~0.49) — consistent with the v0.1.0 finding that a little
  noise breaks winding states.

## Group 3 — Twist under heat (measured)

Single_twist, kick 1.0 rad A0 → B0, junction heat, window [0, 3].

| sigma_j | peak | signed | late_max | seeds with negative sign |
|---|---|---|---|---|
| 0.25 | 0.848 | −0.848 | 0.635 | 6/6 |
| 0.50 | 0.831 | −0.831 | 0.654 | 6/6 |
| 1.00 | 0.905 | −0.630 | 0.755 | 4/6 |
| 1.50 | 0.865 | −0.414 | 2.439 | 3/6 |
| 2.00 | 0.949 | −0.542 | 1.819 | 4/6 |

- **H5 FAILS on the second half (first half passes, thinly missed).**
  signed(0.5) = −0.831 < −0.50: the twist survives moderate heat with
  its flip intact. But |signed(2.0)| = 0.542, NOT < 0.50 — missed by
  0.042. The twist does not die by 2.0. The per-seed story is sharper
  than the mean: the sign flip degrades seed by seed (6/6 negative
  at 0.5, 4/6 at 1.0, 3/6 at 1.5, 4/6 at 2.0), while the negative
  seeds keep LARGE magnitudes (down to −2.3) and the positive seeds
  stay small — so the mean signed fidelity stays negative even as
  per-seed reliability collapses to a coin toss. The twist is tougher
  than predicted, but untrustworthy per-seed under heavy heat.
- The peak magnitude stays ~0.85–0.95 across all sigmas: the twist
  keeps amplifying whatever gets through, hot or not.

## Group 4 — Crystallize cell at the junction (measured)

Order = fraction of edges with wrapped |dphi| <= 0.3 rad, T = 15,
dt = 0.05, tail = last quarter, 6 seeds.

| sigma | 2D local | 2D uniform | 3D local | 3D uniform |
|---|---|---|---|---|
| 0.5 | 0.965 | 0.688 | 0.978 | 0.828 |
| 1.0 | 0.816 | 0.415 | 0.904 | 0.492 |
| 1.5 | 0.775 | — | 0.856 | — |
| 2.0 | 0.809 | 0.151 | 0.824 | 0.201 |

- **H6 PASSES.** order_3D(local, 1.0) − order_2D(local, 1.0) =
  0.904 − 0.816 = 0.087 > 0.05. The 3D advantage holds at the
  junction: six cold neighbours hold each hot site better than four.
- **H7 PASSES (both halves, wide margins).** At sigma = 2.0:
  2D 0.809 − 0.151 = 0.658 > 0.30; 3D 0.824 − 0.201 = 0.623 > 0.30.
  Localized heat melts far less than uniform heat — the cold bulk
  carries the cell.
- Side observation: the 2D local order is NON-monotone — 0.775 at
  1.5, then UP to 0.809 at 2.0 — while 3D falls monotonically. One
  hypothesis (untested): motional narrowing — at extreme sigma the
  hot sites spin so fast their coupling to neighbours averages to
  zero, so they disturb the cold bulk LESS than at 1.5, where the hot
  phase lingers and drags. Needs a dedicated test (finer sigma grid
  1.5–3.0).
- Consistency check: uniform orders re-measured at dt = 0.05 match
  the v0.1.0 dt = 0.1 values (2D at 0.5: 0.688 here vs ~0.71
  interpolated from v0.1.0; 3D at 1.0: 0.492 vs ~0.49).

## Group 5 — Observers under junction heat (measured)

Background sigma_A = 0.2 fixed, sigma_B in {0.0, 0.2, 0.4, 0.6, 0.8};
junction heat sigma_j on top. 30 trials per mode per sigma_j.
Reward = acc_pooled − max(acc_A, acc_B).

| sigma_j | throat reward (A / B / P) | uncut reward (A / B / P) |
|---|---|---|
| 0.0 | 0.733 (0.23 / 0.27 / 1.00) | 0.800 (0.20 / 0.20 / 1.00) |
| 0.5 | 0.767 (0.20 / 0.23 / 1.00) | 0.900 (0.07 / 0.10 / 1.00) |
| 1.0 | 0.733 (0.27 / 0.17 / 1.00) | 0.867 (0.13 / 0.07 / 1.00) |
| 2.0 | 0.767 (0.13 / 0.20 / 0.97) | 0.733 (0.27 / 0.27 / 1.00) |

- **H8 PASSES.** reward_throat(1.0) = 0.733 > 0.30. The synergy
  survives junction heat: the pooled observer stays at ceiling
  (1.00) while singles stay wrong.
- **H9 PASSES.** reward_throat(0.5) = 0.767 < reward_uncut(0.5) −
  0.03 = 0.870. The throat still shrinks the reward under heat — the
  same X2 mechanism as v0.1.0.
- Replication check: the sigma_j = 0.0 arms reproduce v0.1.0 group 4
  EXACTLY (throat 0.733, uncut 0.800) — the v0.2.0 pipeline agrees
  with v0.1.0.
- Side observation: the throat's reward-shrinking holds at 0.5 and
  1.0 but REVERSES at 2.0 (throat 0.767 vs uncut 0.733). At heavy
  junction heat the uncut singles recover (0.27/0.27) while the
  throat singles stay low — the X2 mechanism dies somewhere between
  sigma_j = 1.0 and 2.0.

## Most surprising measured result

Junction heat does not touch throat transmission at all up to
sigma_j = 1.0 — peak 0.222 → 0.229, per-seed values tight
(0.216–0.240), transit unchanged (0.10 / 0.15–0.18). The extension
was built on the premise that heating the exact sites the pulse
must cross would kill it; instead the pulse rides straight through
the hot junction. The reason is methodological and stated in the
prereg, but its consequence was not foreseen: with common noise the
deviation feels heat only through the medium, and the medium still
carries the pulse. The junction is the strong point, not the weak
one — on transmission, on ring order, and on the twist.

## Sharpest follow-on experiment (not built)

**Independent-noise twin runs.** Re-run the Group 1 transmission
arms with INDEPENDENT noise paths in the kicked and unkicked runs
(different rng seeds), instead of the shared noise path used here.
This directly attacks the H1/H3 failures at their methodological
root: if independent noise kills the pulse, the "immunity" was a
common-noise artefact and the junction IS the weak point in the
realistic setting; if the pulse survives independent noise too, the
immunity is real physics of this toy. One clean comparison, decisive
either way. Secondary: a finer sigma_j grid (1.5–3.0) on the 2D cell
to test the motional-narrowing hypothesis for the order rise at 2.0.

## Honesty notes

- "Wormhole", "junction", "heat" are model metaphors throughout.
  No claims about real wormholes, spacetime, gravity, quantum
  mechanics, brains, or living systems. No claims about consciousness
  or experience.
- Above sigma_j ≈ 1.5 the kick-response peak stops measuring
  transmission: the twin runs separate chaotically (late_max up to
  1.84) and the windowed peak is divergence-dominated. The 1.5/2.0
  peak numbers are reported, not trusted as transmission.
- Group 2 order is dominated by the winding-state base (r ≈ 0.5 from
  random init); noise-level differences between arms are second-order
  next to it at these sigmas.
- No run was discarded as invalid. All phases stayed finite; all
  orders stayed in [0, 1]. Euler parameters (dt = 0.05 kicks/cells,
  dt = 0.1 equilibration, kappa = 1.0) keep dt * lambda_max ≤ 1.2,
  inside the stability limit of 2.
- Every number above is measured from the frozen code and seeds in
  this package (run_v020.py, results_v0.2.0.json). No number was
  invented.
