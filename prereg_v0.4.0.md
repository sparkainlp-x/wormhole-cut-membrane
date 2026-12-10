# Preregistration — wormhole-cut-membrane v0.4.0: single-shot detection threshold

**Extension of v0.3.0 (3/9 PASS).** This prereg is written BEFORE any
v0.4.0 scored measurement. No number from the scored seed block
(20000..20255) under the v0.4.0 protocol has been seen yet. All
v0.1.0–v0.3.0 numbers quoted below are the published, measured values.
The only pre-freeze measurements are the calibration pilot on
DISJOINT seeds (30000..30031, S = 32) disclosed below — it sets the
order of magnitude of the bars and forced three corrections, each
documented with its theory ground. It cannot inform any scored value:
no scored seed was run under the v0.4.0 protocol before freezing.

## What this version is (hard limit)

Classical toy simulation only. Stdlib-only Python (3.11 in prior
versions; this VM has 3.12 only — stdlib-only code, no versioned
behaviour is used). "Heat" is phase noise sigma (Wiener noise:
per-step phase increment sigma * sqrt(dt) * gauss). "Junction" is
the throat bridge sites and their immediate neighbours. "Wormhole"
stays a topology metaphor. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No claims
about consciousness or experience. No Phi as a consciousness measure.
D is geometric overlap only. Every number tagged measured / synthetic
/ target. Negative results stay in the record.

## The question

v0.3.0's lesson was about detectability, not destruction: the throat
pulse survives independent noise exactly in the 256-seed ensemble
mean (excess 0.2125 at sigma_j = 1.0, 97% of the noiseless 0.2191),
while a single noisy run is blind (per-seed peak 1.28). v0.4.0 turns
that into a quantitative detection law: S_needed(sigma_j) — how many
independent runs must be averaged for the pulse (and the twist flip)
to clear a 3-sigma bar against the kick=0 null — plus the methods fix
v0.3.0 called for (independent omega/noise seeding), which is the
precondition for a trustworthy 3-sigma bar.

## Deep-think ranking — sanity check (agrees with the coordinator)

Checked against the three results files; the ranking stands:

1. **Single-shot detection threshold S_needed(sigma_j)** — highest
   value. It is the direct quantitative form of v0.3.0's own
   sharpest follow-on ("Single-shot detection threshold", results
   v0.3.0, verbatim) and of its headline lesson. No other candidate
   converts a qualitative lesson into a law.
2. **Twist detection threshold** — composes cleanly with #1 (same
   machinery, twist mode) and tests the v0.3.0 contrast that the
   nonlinear twist degrades smoothly where the linear pulse does
   not. Second because it is the same law on a second mechanism.
3. **Methods fix (independent omega/noise seeding)** — composes with
   #1 and is REQUIRED for it: a clean null is the precondition for a
   trustworthy 3-sigma bar. Third only because it is enabling work,
   not a discovery; it is built first in the code.
4. **Throat-width sweep (1, 2, 4, 8, 16 bridges)** — real value,
   open since v0.1.0 (its sharpest follow-on), but a different
   mechanism (parallel-channel conductance, not detectability).
   NOT built here. Named as the runner-up follow-on.

## The signal statistic and the detection law (frozen here)

Per-seed plateau: for one seed s, run the v0.3.0 independent-noise
twin pair (base noise seed s, kicked noise seed s + 10000, same omega,
kick 1.0 rad A0 → B0, throat or single_twist mode, dt = 0.05,
T = 1.0) and take the plateau = mean deviation at B0 over
t in [0.5, 1.0] (v0.3.0's plateau window). The null arm is the same
with kick = 0. S = 256 seeds (20000..20255), the v0.3.0 seed block.

**S_needed (scored, unpaired formula).** With per-seed plateau
samples for signal (mean m_s, sample variance v_s) and null
(m_n, v_n), detection at batch size S when
`|m_s − m_n| >= 3·sqrt(v_s/S + v_n/S)`, so
`S_needed = ceil(9·(v_s + v_n)/(m_s − m_n)²)`.
The formula treats the two arms as independent batches of runs,
which is the honest setting for separate physical runs (each run is
fresh; no noise path is shared). A paired per-seed excess
(signal − null, same seed) is reported as a diagnostic only — the
paired samples share the base trajectory, so their variance is
smaller and the unpaired formula is conservative against it.

**Bootstrap verification (reported with D1/D2, diagnostic gate).**
For each scored arm, draw 200 random subsets of size S from the
per-seed plateaus (without replacement, fixed rng seed 12345) and
report the fraction whose mean difference clears the 3-sigma bar
`3·sqrt((v_s + v_n)/S)` with the full-sample variances. At
S = S_needed the analytic bar sits exactly at the true difference,
so for near-Gaussian samples the fraction should be ≈ 0.5; the gate
is [0.30, 0.70] for each pulse arm 0.25–1.0. If a fraction falls
outside, the analytic S_needed is flagged approximate and the
bootstrap S_needed_80 (smallest S in {1,2,4,8,16,32,64,128,256}
with clear fraction ≥ 0.80) is reported as the law for that arm.
The scored claims still use the analytic S_needed.

**Distribution diagnostic (unscored, reported for every scored
arm).** Skew, excess kurtosis, min/max, and fraction of per-seed
plateaus with |plateau| > 2.5 rad for the signal arm. If the samples
are heavy-tailed at high sigma, the 3-sigma formula is approximate
there and the bootstrap is the real test.

## The seeding fix (frozen here)

Omega seed = s + 777777; base noise seed s; kicked noise seed
s + 10000. The constant 777777 is disjoint from every seed block
used (0–5, 20000–20255, 30000–30031 pilot) and from the 10000 noise
offset, so omega, base noise, and kicked noise are three independent
streams. The old path (omega seed s) is kept as a separate code path
and used ONLY for the D6 replication check — it must reproduce the
v0.3.0 excesses. No scored function in wormhole.py,
junction_heat.py, or independent_noise.py is edited; the fix lives in
the new module `detection.py`, which reuses the frozen
`independent_noise.kick_pair_dev` primitive.

## Pre-freeze calibration pilot (disjoint seeds — NOT scored data)

Pilot: S = 32, seeds 30000..30031, fixed omega seeding, throat and
single_twist, sigma_j in {0.25, 0.5, 1.0, 1.5, 2.0}, signal + null.
It verified the machinery (mean of per-seed plateaus equals the
frozen ensemble plateau EXACTLY, diff 0.00 on two arms) and set the
order of magnitude of the bars. Pilot S_needed (noisy, ±~35% from
32-sample variance estimates): pulse 14 / 54 / 234 / 1300 / 10215;
twist 7 / 26 / 167 / 2143 / 3310. Pilot per-seed plateau sd, pulse:
0.19 / 0.38 / 0.78 / 1.05 / 0.97 — doubling per doubling of sigma
(diffusion scaling, diff flat at ~0.22). Pilot log-log slope ≈ 2.0
(pulse) and ≈ 2.3 (twist). Pilot null means are all within 1 SE of
zero under the fix (z ≤ 0.68), and old-vs-new null on the same pilot
seeds differs by ≤ 0.002 — the fix moves the null by almost nothing
at S = 32, which is itself informative (see D6).

**Three corrections forced by the pilot, all before any scored
measurement, each on theory grounds:**

- **D2 cap corrected (pilot + theory).** The brief suggested
  S_needed(1.0) ≤ 64 ("tens of runs"). The pilot says ~234, and
  theory agrees: sd doubles per doubling of sigma (0.19 → 0.38 →
  0.78) while the signal stays flat at 0.22, so
  S_needed ≈ 9·2·0.78²/0.22² ≈ 226. "Tens" is refuted before
  freezing; the claim is re-framed as hundreds, not thousands
  (cap 512). The pilot's job was to catch exactly this.
- **D4 direction REVERSED (published numbers + pilot).** The brief
  predicted the twist needs MORE averaging than the pulse at
  matched sigma_j. The published v0.3.0 numbers already argue the
  opposite: the twist's plateau signal is 1.7x the pulse's (0.356
  vs 0.2125) while its per-seed spread is only ~1.25x (per-seed
  peak 1.60 vs 1.28), so (sd/diff)² favours the twist by ~0.6x.
  The pilot confirms the direction (twist 167 < pulse 234 at 1.0).
  D4 is therefore frozen as twist < pulse at 1.0: the twist's
  larger signal buys detectability, the same lesson as v0.3.0's I5
  (its larger signal bought survival). If the scored block
  disagrees, D4 fails and the pilot direction is falsified with it.
- **D5 cap corrected (pilot + theory).** The brief suggested
  S_needed_twist(0.5) ≤ 16. Pilot says ~26, theory
  9·(0.57²+0.66²)/0.52² ≈ 25. Cap frozen at 64 ("a few dozen
  runs"), not 16.
- **D6 re-formed on statistical grounds (pilot + theory).** The
  brief suggested |null| < 0.01 at S = 256. That bar is
  ill-posed: the null mean over 256 runs has SE = sd_null/√256 ≈
  0.78/16 ≈ 0.05 at sigma_j = 1.0, so |null| < 0.01 would fail
  ~84% of the time even with a perfect fix. The scored bar is
  instead consistency with zero (|null| < 2·SE_null, i.e. z < 2),
  plus exact old-path replication of the v0.3.0 excesses. The
  v0.3.0 null offset (+0.0387) is itself within 1 SE of zero, so
  the fix's measured effect may be small — that outcome is
  reported plainly as a finding, not hidden.

## Frozen claims (7)

Scored arms: throat pulse, junction heat, sigma_j in
{0.25, 0.5, 1.0, 1.5}; single_twist, junction heat, sigma_j in
{0.25, 0.5, 1.0}; signal + null for every arm, S = 256 seeds
(20000..20255), fixed omega seeding. Sigma_j = 2.0 arms (pulse and
twist) are RUN but UNSCORED — wrapping diagnostic only (v0.3.0:
near-wrap 0.09 at 2.0; pilot S_needed there is ~10⁴ and the diff is
within noise of zero).

- **D1 (monotone detection law, pulse).**
  S_needed(0.25) ≤ S_needed(0.5) ≤ S_needed(1.0) AND
  S_needed(1.0) > S_needed(0.25). Rationale: per-seed plateau
  variance grows with sigma_j (diffusion: pilot sd 0.19 → 0.38 →
  0.78) while the signal stays flat (~0.22, v0.3.0), so the batch
  size needed for a 3-sigma detection must grow with sigma_j.
- **D2 (recoverable in the hundreds, pulse).**
  S_needed(1.0) ≤ 512. Rationale: the v0.3.0 ensemble mean at
  S = 256 already recovers the full pulse, so detection must sit
  within a small multiple of that batch — hundreds of runs, not
  thousands. (Pilot ~234; the "tens" version of this claim was
  refuted by the pilot and corrected above.)
- **D3 (the ensemble mean stops recovering the pulse, pulse).**
  S_needed(1.5) > 256. Rationale: v0.3.0's excess already degrades
  at 1.5 (0.156, 71%) while the per-seed spread keeps growing, so
  the 3-sigma bar should not clear even at the full S = 256 batch.
  (Pilot ~1300.)
- **D4 (the twist is cheaper to detect, twist vs pulse at 1.0).**
  S_needed_twist(1.0) < S_needed_pulse(1.0). Rationale: see the
  reversal note above — the twist's 1.7x larger plateau signal
  outweighs its ~1.25x larger per-seed spread. (Pilot 167 < 234.)
- **D5 (the flip is still cheap at moderate heat, twist).**
  S_needed_twist(0.5) ≤ 64. Rationale: at sigma_j = 0.5 the twist
  keeps 92% of its noiseless flip (−0.492, v0.3.0) with moderate
  spread, so a few dozen runs should clear the bar. (Pilot ~26.)
- **D6 (methods fix: clean null AND exact replication).**
  (a) Old-path (omega seed s) plateau excess reproduces v0.3.0
  within 0.02 for BOTH modes at sigma_j = 1.0 — throat vs 0.2125,
  twist vs −0.3560. (b) New-path (omega seed s + 777777) null mean
  at throat sigma_j = 1.0 is consistent with zero:
  |mean_null| < 2·sd_null/√256. Both halves must hold. Rationale:
  (a) is determinism — same seeds, same code path, so it must
  match to ~1e-9 and the 0.02 bar is loose on purpose; (b) is the
  fix doing its job. If (b) passes but the old-vs-new null
  difference is tiny, the finding is that the v0.3.0 offset was
  sampling fluctuation, not a seeding artefact — reported as such.
- **D7 (power-law scaling, pulse).**
  Log-log slope of S_needed vs sigma_j over {0.25, 0.5, 1.0} lies
  in [1.5, 2.5]. Rationale: per-seed plateau variance scales as
  sigma_j² (diffusion: each noisy run's deviation is a random walk
  whose plateau variance grows with sigma²) while the signal is
  flat, so S_needed ∝ sigma_j². (Pilot slope ≈ 2.0.)

## Exploratory (measured, reported, NOT scored)

- E1: full S_needed table, pulse and twist, sigma_j in
  {0.25, 0.5, 1.0, 1.5, 2.0}, with z at S = 256.
- E2: bootstrap clear fractions at S = S_needed and at S = 256,
  and bootstrap S_needed_80, for every scored arm.
- E3: per-seed plateau distribution shapes (skew, excess kurtosis,
  min/max, frac |plateau| > 2.5) for every scored arm.
- E4: paired per-seed excess (signal − null, same seed) and its
  implied paired S_needed, for every scored arm.
- E5: new-path vs old-path null difference and new-path excess vs
  v0.3.0 (with SE) at sigma_j = 1.0, both modes — did the fix move
  a headline number?
- E6: twist log-log slope over {0.25, 0.5, 1.0} (same form as D7).
- E7: near-wrap fraction per arm (wrapping regime diagnostic).

## Honesty notes

- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg, not derived from geometry.
- Euler stability: kick runs dt = 0.05, kappa = 1.0. The Euler limit
  is dt * lambda_max < 2; lambda_max ≈ 2*kappa*degree ≤ 12 here, so
  dt * lambda_max ≤ 0.6 — stable. If any run looks unstable
  (non-finite phases), it is discarded as invalid, re-run stable,
  and the discard is reported — never reported as a result.
- Wrapping caveat: above sigma_j ≈ 1.5 the per-seed deviations exceed
  pi and wrap; the 1.5 plateau numbers are reported with the
  distribution diagnostic, and the 2.0 arms are unscored. The scored
  claims live at sigma_j ≤ 1.5, where the D3 bar is about the
  detection law itself, not about a trusted plateau value.
- All thresholds above were chosen before seeing any scored number
  from this extension. The only pre-freeze measurements were the
  calibration pilot on disjoint seeds (methods + order of
  magnitude) and the published v0.3.0 values. If a bar fails, the
  claim fails and the failure is reported.
