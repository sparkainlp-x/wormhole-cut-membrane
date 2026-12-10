# Results — wormhole-cut-membrane v0.3.0: independent-noise twin runs

**Score: 3/9 claims PASS.** Measured Dec 9, 2026. Stdlib-only Python
3.11, N = 48 per ring, kappa = 1.0. Full numbers in
`results_v0.3.0.json`. All numbers below are **measured** unless tagged
otherwise. No bar was moved after any measurement. Prereg:
`prereg_v0.3.0.md` (frozen before any kicked run; the only pre-freeze
measurements were kick=0 null pilots and the noiseless template
references).

Headline: **the immunity is REAL — the pulse survives independent
noise exactly.** The plateau excess at sigma_j = 1.0 is 0.2125 against
a noiseless plateau of 0.2191: 97% of the pulse survives two
independently noisy runs. The v0.2.0 hypothesis — that the immunity
was a common-noise artefact — is falsified on every count (I1, I2,
I3 all fail). What noise destroys is single-shot detectability, not
the pulse: the per-seed peak at sigma_j = 1.0 is 1.277 (pure noise),
while the 256-seed ensemble mean recovers the full 0.219. The pulse
is a linear response — zero-mean noise adds variance, not bias — and
averaging removes the variance. The nonlinear twist, by contrast,
degrades smoothly with noise and dies between sigma_j = 1.0 and 2.0.

## Claim verdicts

| Claim | Bar (frozen) | Measured | Verdict |
|---|---|---|---|
| I1 pulse dies under independent noise | excess(j,1.0) < 0.10 AND \|null\| < 0.05 | 0.2125 AND 0.0387 | **FAIL** (1st half) |
| I2 dose response | excess(0.25) > excess(1.0) + 0.05 | 0.2191 vs 0.2625 | **FAIL** |
| I3 junction is the weak point | excess(j,1.0) < excess(um,1.0) − 0.05 | 0.2125 vs 0.1691 | **FAIL** |
| I4 twist survives 0.5, dies by 1.0 | excess(tw,0.5) < −0.25 AND \|excess(tw,1.0)\| < 0.25 | −0.4923 AND 0.3560 | **FAIL** (2nd half) |
| I5 twist outlasts the straight bridge | \|excess(tw,1.0)\| > excess(th,1.0) + 0.10 | 0.3560 vs 0.3125 | **PASS** (margin 0.044) |
| I6 divergence worse under independent noise | late_perseed(1.5) > 1.40 | 3.1296 | **PASS** |
| I7 divergence is incoherent | late_mean(1.5) < late_perseed/3 | 0.9500 vs 1.0432 | **PASS** (margin 0.093) |
| I8 cold bulk stays ordered | order(2.5) > 0.75 AND order(3.0) > 0.75 | 0.7923 AND 0.7132 | **FAIL** (2nd half) |
| I9 plateau, not a transient | \|order(3.0) − order(2.0)\| < 0.05 | 0.0962 | **FAIL** |

Noiseless references (measured, v0.1.0 pulse shape): throat plateau
[0.5, 1.0] = 0.2191; single_twist plateau = −0.5371.

## Group 1 — Is the immunity real? (throat, independent noise)

Protocol: throat mode, kick 1.0 rad A0 → B0, independent-noise twin
runs (base noise seed s, kicked noise seed s + 10000), dt = 0.05,
T = 1.0, S = 256 seeds (20000..20255). Plateau = mean of the
ensemble-mean deviation over t in [0.5, 1.0]; excess = signal
plateau − kick=0 null plateau (same seeds, noise, mode).

| arm | sigma | excess | signal plateau | null plateau | peak \|mean dev\| | per-seed peak | transit 0.05 / 0.10 | near-wrap |
|---|---|---|---|---|---|---|---|---|
| junction | 0.25 | **0.2191** | 0.2279 | 0.0088 | 0.2404 | 0.4043 | 0.10 / 0.15 | 0.000 |
| junction | 0.50 | **0.2189** | 0.2362 | 0.0173 | 0.2618 | 0.6701 | 0.10 / 0.20 | 0.000 |
| junction | 1.00 | **0.2125** | 0.2513 | 0.0387 | 0.3059 | 1.2766 | 0.10 / 0.20 | 0.004 |
| junction | 1.50 | 0.1556 | 0.1958 | 0.0403 | 0.2731 | 1.9003 | 0.05 / 0.35 | 0.029 |
| junction | 2.00 | 0.0498 | 0.0756 | 0.0257 | 0.1749 | 2.3995 | 0.05 / 0.50 | 0.091 |
| one-hot | 0.50 | 0.2188 | 0.1791 | −0.0397 | 0.1901 | 0.6747 | 0.10 / 0.20 | 0.000 |
| one-hot | 1.00 | 0.2155 | 0.1310 | −0.0846 | 0.1524 | 1.3246 | 0.10 / 0.30 | 0.003 |
| one-hot | 2.00 | 0.0193 | 0.0523 | 0.0330 | 0.1934 | 2.4861 | 0.10 / 0.45 | 0.102 |
| unif-matched | 0.50 | 0.2192 | 0.2118 | −0.0073 | 0.2171 | 0.3098 | 0.10 / 0.15 | 0.000 |
| unif-matched | 1.00 | 0.2191 | 0.2044 | −0.0148 | 0.2138 | 0.4367 | 0.10 / 0.20 | 0.000 |
| unif-matched | 2.00 | 0.2188 | 0.1886 | −0.0302 | 0.2070 | 0.7657 | 0.10 / 0.20 | 0.000 |
| unif-same | 0.50 | 0.2189 | 0.1930 | −0.0259 | 0.2089 | 0.6732 | 0.10 / 0.20 | 0.000 |
| unif-same | 1.00 | 0.2119 | 0.1557 | −0.0562 | 0.1871 | 1.3050 | 0.15 / 0.25 | 0.003 |
| far | 1.00 | 0.2192 | 0.2192 | 0.0000 | 0.2223 | 0.2223 | 0.10 / 0.15 | 0.000 |

- **I1 FAILS — the pulse does NOT die.** Excess at sigma_j = 1.0 is
  0.2125, 97% of the noiseless 0.2191; the methods half passes
  (|null| = 0.0387 < 0.05). The v0.2.0 immunity was not a
  common-noise artefact. The pulse is a linear response: zero-mean
  noise adds variance to the deviation, not bias, and the 256-seed
  ensemble mean removes the variance. The per-seed numbers prove the
  two halves of that sentence: per-seed peak 1.277 at sigma_j = 1.0
  (a single noisy run cannot see the pulse at all), while the
  ensemble excess is 0.2125 (the pulse is fully there in the mean).
- **I2 FAILS — there is no dose response to measure.** Excess is
  flat at 0.219 (0.25), 0.219 (0.5), 0.212 (1.0): the pulse does not
  degrade at all across that range, so the low-sigma arm cannot beat
  the 1.0 arm by 0.05. It degrades only at 1.5 (0.156, 71%) and dies
  at 2.0 (0.050, 23% — and near-wrap 0.091, so the 2.0 number is
  reported, not trusted).
- **I3 FAILS — the junction is not the weak point at 1.0.** Excess
  0.2125 (junction) vs 0.2191 (uniform-matched): identical within
  noise. Concentration of heat on the path buys nothing at this
  sigma. Side observation, unscored: at sigma_j = 2.0 the gap DOES
  open — junction 0.050 vs uniform-matched 0.219. The junction
  becomes the weak point only at 2.0, where the concentrated noise
  breaks the medium itself.
- One-hot = both-hot again (0.2155 vs 0.2125 at 1.0): the cold spare
  bridge carries nothing under independent noise either. Third
  measurement of nil redundancy.
- **The far arm is EXACTLY noiseless** (excess 0.2192, null 0.0000,
  per-seed peak 0.2223, all to 4 decimals). Mechanism: noise at the
  antipodes must diffuse ~24 sites to reach the read site, which
  takes ~24²/1 ≈ 576 time units — far longer than the [0, 1] window.
  The far noise is causally disconnected from the measurement. This
  also validates the pipeline: where no noise can reach, the numbers
  reproduce the noiseless pulse exactly.

## Group 2 — Twist under independent noise

Protocol: single_twist mode, same twin-run design, junction heat,
S = 256. Noiseless twist plateau = −0.5371.

| sigma_j | excess | signal plateau | null plateau | peak \|mean dev\| | per-seed peak | near-wrap |
|---|---|---|---|---|---|---|
| 0.25 | −0.5268 | −0.5290 | −0.0022 | 0.6513 | 0.7362 | 0.000 |
| 0.50 | −0.4923 | −0.4961 | −0.0038 | 0.5871 | 0.9628 | 0.000 |
| 1.00 | −0.3560 | −0.3724 | −0.0164 | 0.4297 | 1.5972 | 0.017 |
| 1.50 | −0.1334 | −0.1926 | −0.0592 | 0.3345 | 2.1524 | 0.077 |
| 2.00 | −0.0237 | −0.0870 | −0.0633 | 0.3402 | 2.5161 | 0.120 |

- **I4 FAILS on the second half.** First half passes: excess −0.4923
  at 0.5 < −0.25 — the twist keeps 92% of its noiseless flip. But at
  1.0 the excess is −0.3560, |.| = 0.356 > 0.25: the twist does NOT
  die by 1.0. It decays smoothly instead: 98% (0.25), 92% (0.5),
  66% (1.0), 25% (1.5), 4% (2.0). Death falls between 1.0 and 2.0.
- **I5 PASSES (margin 0.044).** |twist excess(1.0)| = 0.3560 >
  throat excess(1.0) + 0.10 = 0.3125. The twist's 2.5x bigger
  noiseless signal buys it one extra sigma of survival: at 1.0 the
  straight pulse is intact (0.2125) and the twist is still flipping
  hard (−0.3560). Thin margin — the excess standard error is
  ~0.015–0.02, so this is a ~2–3 sigma pass, flagged as thin.
- Contrast with Group 1: the throat pulse is noise-immune in the
  mean (linear response), while the twist's amplification is a
  nonlinear effect and degrades smoothly with noise. The two
  mechanisms part ways under independent noise.

## Group 3 — Divergence check (T = 20)

Protocol: throat mode, junction heat, independent-noise twin runs,
dt = 0.05, T = 20, window [0, 3], S = 64 seeds (20000..20063).
v0.2.0 common-noise per-seed late_max: 0.161 (1.0), 0.903 (1.5),
1.838 (2.0).

| sigma_j | late_max per-seed mean | late_max mean-dev | ratio | plateau excess (T=20, S=64) |
|---|---|---|---|---|
| 1.00 | 2.9777 | 0.4834 | 6.2 | 0.2164 |
| 1.50 | 3.1296 | 0.9500 | 3.3 | 0.1430 |
| 2.00 | 3.0406 | 0.6996 | 4.3 | 0.0379 |

- **I6 PASSES.** Per-seed late_max at 1.5 is 3.1296 > 1.40 — the two
  trajectories decorrelate fully and the read-site difference wanders
  to within 0.01 of pi. Under independent noise the divergence is
  worse than common noise at every sigma (2.98 vs 0.16 at 1.0).
- **I7 PASSES (margin 0.093).** late_max_mean_dev(1.5) = 0.9500 <
  3.1296/3 = 1.0432. The ensemble mean stays ~3.3x quieter than
  per-seed late — the divergence is incoherent noise, not a coherent
  late signal. Thin margin: the mean-dev late max is itself a max
  statistic over the (3, 20] window, so it fluctuates; the ratio at
  1.0 (6.2) and 2.0 (4.3) is more comfortable.
- Replication: the T=20, S=64 plateau excesses (0.2164, 0.1430,
  0.0379) agree with the Group 1 T=1, S=256 values (0.2125, 0.1556,
  0.0498) — the pulse measurement is stable across T and seed count.

## Group 4 — 2D cell finer grid (motional narrowing)

Protocol: 2D cell 6x8, local hot patch of 8 sites, order = fraction of
edges with wrapped |dphi| <= 0.3 rad, T = 15, dt = 0.05, 6 seeds.
v0.2.0: 0.775 at 1.5, 0.809 at 2.0 (re-measured here: 0.7745, 0.8094).

| sigma | 2D local order |
|---|---|
| 1.5 | 0.7745 |
| 2.0 | 0.8094 |
| 2.5 | 0.7923 |
| 3.0 | 0.7132 |

- **I8 FAILS on the second half.** order(2.5) = 0.7923 > 0.75
  passes, but order(3.0) = 0.7132 < 0.75 fails. The cold bulk does
  not stay ordered at 3.0.
- **I9 FAILS.** |0.7132 − 0.8094| = 0.0962 > 0.05. The order does NOT
  plateau at the decoupled limit (~0.79): it humps (0.775 → 0.809 →
  0.792) and then falls to 0.713 at 3.0. Motional narrowing, if it
  operates at 2.0–2.5, is overwhelmed by 3.0 — the hot patch's
  disorder wins at extreme sigma. The v0.2.0 rise was a transient
  hump, not a plateau. Hypothesis falsified in its plateau form.

## Most surprising measured result

The pulse survives independent noise EXACTLY — excess 0.2191 at
sigma_j = 0.25 and 0.50, 0.2125 at 1.0, against a noiseless plateau
of 0.2191. The prereg was built on the v0.2.0 diagnosis that common
noise was doing the work; the measurement says the noise realization
does not matter at all for the ensemble-mean pulse up to sigma_j =
1.0. The reason, in hindsight, is that the pulse is a linear
response to the kick: zero-mean noise adds variance to the deviation
but no bias, and the ensemble mean removes the variance. A single
noisy run is blind (per-seed peak 1.28 at sigma_j = 1.0); 256
averaged runs see the full pulse. The experiment's lesson is about
detectability, not destruction.

## Sharpest follow-on experiment (not built)

**Single-shot detection threshold.** Measure the per-seed plateau
distribution (not just its mean) against the kick=0 null at each
sigma_j, and find S_needed(sigma_j) — how many independent runs must
be averaged for the pulse to clear a 3-sigma detection bar. v0.3.0
shows the pulse is fully present in the mean at sigma_j ≤ 1.0 and
invisible in a single run; the follow-on turns that into a
quantitative detection law, and finds the sigma where even the
ensemble mean stops recovering it (between 1.5 and 2.0 here).
Secondary, still open from v0.1.0: the throat-width sweep (1, 2, 4,
8, 16 parallel bridges) under independent noise.

## Honesty notes

- "Wormhole", "junction", "heat" are model metaphors throughout.
  No claims about real wormholes, spacetime, gravity, quantum
  mechanics, brains, or living systems. No claims about consciousness
  or experience.
- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg.
- **Null-offset seeding artifact (found, disclosed, cancelled).**
  The kick=0 null plateau is not exactly zero: junction nulls run
  +0.009 to +0.040, one-hot −0.085 to +0.033, uniform −0.007 to
  −0.056, and the Group 3 (S=64) junction nulls reach +0.10 to
  +0.18. Cause: the omega draws and the base run's noise draws share
  rng seed s (`wh.omegas(n, seed=s)` and `run_trajectory(seed=s)`),
  so the base noise correlates with omega and the two runs are not
  exactly exchangeable. The excess (signal − null, same seeds)
  cancels the offset — evidenced by the control arms landing exactly
  on the noiseless value (far 0.2192, uniform-matched 0.2192/0.2191/
  0.2188). A future version should seed omega and noise
  independently; no scored claim depends on the null being zero
  except I1's second half (|null| = 0.0387 < 0.05), which passes.
- Wrapping caveat: above sigma_j ≈ 1.5 the per-seed deviations exceed
  pi and wrap (near-wrap fraction 0.091 at junction 2.0, 0.19 in the
  T=20 runs); the 1.5/2.0 plateau numbers are reported, not trusted
  as transmission. The scored claims live at sigma_j ≤ 1.0, where
  near-wrap is ≤ 0.004 in Groups 1–2.
- No run was discarded as invalid. All phases stayed finite; all
  orders stayed in [0, 1]. Euler parameters (dt = 0.05, kappa = 1.0)
  keep dt * lambda_max ≤ 0.6, inside the stability limit of 2.
- Every number above is measured from the frozen code and seeds in
  this package (run_v030.py, results_v0.3.0.json). No number was
  invented. No bar was moved after any kicked measurement.
