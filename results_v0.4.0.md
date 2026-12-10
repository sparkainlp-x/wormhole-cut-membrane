# Results — wormhole-cut-membrane v0.4.0: single-shot detection threshold

**Score: 7/7 claims PASS.** Measured Dec 9, 2026. Stdlib-only Python
(this VM has 3.12; prior versions ran 3.11 — stdlib-only code, no
versioned behaviour is used), N = 48 per ring, kappa = 1.0. Full
numbers in `results_v0.4.0.json`. All numbers below are **measured**
unless tagged otherwise. No bar was moved after any scored
measurement. Prereg: `prereg_v0.4.0.md` (frozen before the scored
run; the only pre-freeze measurements were the calibration pilot on
disjoint seeds 30000..30031 and the published v0.3.0 values, with
three pilot-forced corrections documented in the prereg).

Headline: **the detection law is S_needed ∝ sigma_j², and it is
cheap where the pulse lives and impossible where it dies.** The
throat pulse needs 11 runs at sigma_j = 0.25, 45 at 0.5, 193 at 1.0
— quadrupling per doubling of sigma — and 712 at 1.5, where even
the full 256-run batch only reaches z = 1.80 and not one bootstrap
subset clears the bar. The twist is CHEAPER to detect than the pulse
at matched sigma (155 vs 193 at 1.0), confirming the prereg's
reversed D4: its larger signal buys detectability. The methods fix
is confirmed and nearly a null operation: it moves the null by
0.0002 and the headline excesses by ≤ 0.0012. And the bootstrap
verifies the analytic law exactly as designed — the clear fraction
at S = S_needed is 0.45–0.58, i.e. ≈ 0.5, on every scored arm.

## Claim verdicts

| Claim | Bar (frozen) | Measured | Verdict |
|---|---|---|---|
| D1 pulse S_needed monotone | 11 ≤ 45 ≤ 193 pattern; S(1.0) > S(0.25) | 11 ≤ 45 ≤ 193 | **PASS** |
| D2 S_needed(1.0) ≤ 512 | ≤ 512 | 193 | **PASS** |
| D3 S_needed(1.5) > 256 | > 256 | 712 | **PASS** |
| D4 twist cheaper than pulse at 1.0 | S_tw(1.0) < S_pu(1.0) | 155 < 193 | **PASS** |
| D5 twist S_needed(0.5) ≤ 64 | ≤ 64 | 28 | **PASS** |
| D6 fix: replication + clean null | excess within 0.02 (both modes) AND null z < 2 | exact (0.0000) AND z = 0.89 | **PASS** |
| D7 power law, pulse | log-log slope in [1.5, 2.5] | 2.067 | **PASS** |

## Group 1 — Pulse detection law (throat, fixed omega seeding)

Protocol: throat mode, kick 1.0 rad A0 → B0, independent-noise twin
runs, dt = 0.05, T = 1.0, plateau [0.5, 1.0], S = 256 seeds
(20000..20255), omega seed s + 777777 (fixed path). S_needed from
the unpaired 3-sigma formula; bootstrap n = 200, seed 12345.

| sigma_j | excess | sd_sig / sd_null | S_needed | z at 256 | boot frac at S_needed | boot S_needed_80 | kurtosis |
|---|---|---|---|---|---|---|---|
| 0.25 | +0.2191 | 0.171 / 0.171 | **11** | 14.51 | 0.45 | 32 | −0.06 |
| 0.50 | +0.2189 | 0.345 / 0.344 | **45** | 7.18 | 0.47 | 128 | −0.01 |
| 1.00 | +0.2125 | 0.695 / 0.696 | **193** | 3.46 | 0.485 | 256 | −0.33 |
| 1.50 | +0.1599 | 0.995 / 1.016 | **712** | 1.80 | — (> 256) | none | −0.66 |
| 2.00 | +0.0474 | 1.064 / 1.031 | 8775 (unscored) | 0.51 | — | none | −0.85 |

- **D1 PASSES.** 11 ≤ 45 ≤ 193, with 193 > 11. The detection cost
  grows monotonically with junction heat, exactly as the diffusion
  argument predicted: the per-seed plateau sd doubles per doubling
  of sigma (0.171 → 0.345 → 0.695) while the signal stays flat
  (0.219 → 0.219 → 0.212).
- **D2 PASSES.** 193 ≤ 512. The pulse at sigma_j = 1.0 is
  recoverable in the hundreds of runs, not thousands — but NOT in
  the tens, as the brief first suggested. The pilot refuted "tens"
  before freezing (pilot ~234, theory ~226); the scored 193
  confirms the correction. At S = 256 the pulse clears the bar
  only narrowly (z = 3.46, bootstrap fraction at 256 = 1.00) —
  v0.3.0's 256-seed batch was just barely enough, which is why its
  excess (0.2125) is right while a 128-seed batch would have been
  marginal (bootstrap S_needed_80 = 256).
- **D3 PASSES.** 712 > 256 at sigma_j = 1.5. The ensemble mean stops
  recovering the pulse there in the detection sense: z = 1.80 at
  the full batch, bootstrap fraction at 256 = 0.00 (no subset of
  any size up to 256 clears — the fraction is degenerate at
  S = 256, i.e. the full-sample difference itself fails the bar).
  The pulse excess is still positive (0.160), so the mean has not
  vanished — it has sunk below detectability. Detection dies before
  the signal does.
- **D7 PASSES.** Log-log slope 2.067 over {0.25, 0.5, 1.0}, inside
  [1.5, 2.5]. Ratios 45/11 = 4.09 and 193/45 = 4.29 per doubling of
  sigma — the variance ratios are 4.07 and 4.05, i.e. variance ∝
  sigma² almost exactly, with the signal flat. The power law is
  the diffusion law, measured, not fitted post hoc: the slope bar
  was frozen from the pilot's ≈ 2.0.
- Bootstrap gate (diagnostic, prereg): the clear fraction at
  S = S_needed is 0.45 / 0.47 / 0.485 — all inside [0.30, 0.70]
  and all near the 0.5 the analytic formula predicts for
  near-Gaussian samples. The analytic law is verified, not just
  asserted. The bootstrap S_needed_80 runs ~2–3x the analytic
  values on the coarse grid (32 / 128 / 256), as expected: 80%
  clearing needs the true difference ~0.84 SE further above the
  bar than 50% clearing does.

## Group 2 — Twist detection law (single_twist, fixed seeding)

Protocol: single_twist mode, same design as Group 1. Noiseless
twist plateau = −0.5371.

| sigma_j | excess | sd_sig / sd_null | S_needed | z at 256 | boot frac at S_needed | boot S_needed_80 | kurtosis |
|---|---|---|---|---|---|---|---|
| 0.25 | −0.5263 | 0.291 / 0.344 | **7** | 18.69 | 0.575 | 16 | −0.59 |
| 0.50 | −0.4914 | 0.565 / 0.644 | **28** | 9.18 | 0.51 | 64 | −0.57 |
| 1.00 | −0.3572 | 1.030 / 1.063 | **155** | 3.86 | 0.46 | 256 | −0.69 |
| 1.50 | −0.1331 | 1.114 / 1.152 | 1306 | 1.33 | — (> 256) | none | −0.95 |
| 2.00 | −0.0190 | 1.088 / 1.091 | 58969 (unscored) | 0.20 | — | none | −0.82 |

- **D4 PASSES — in the reversed direction.** 155 < 193 at
  sigma_j = 1.0. The twist needs FEWER runs than the pulse, not
  more: its plateau signal is 1.7x the pulse's (0.357 vs 0.212)
  while its per-seed spread is only 1.5x (1.030 vs 0.695), so
  (sd/diff)² favours the twist. The prereg reversed this claim
  before freezing on the published v0.3.0 numbers plus the pilot,
  and the scored block confirms the reversal. The twist's larger
  signal buys detectability, the same lesson as v0.3.0's I5 (its
  larger signal bought survival). At 0.25 the twist needs just 7
  runs; at 0.5, 28.
- **D5 PASSES.** 28 ≤ 64 at sigma_j = 0.5. The flip is still cheap
  at moderate heat — a few dozen runs (bootstrap S_needed_80 =
  64 on the coarse grid).
- Twist scaling (E6, unscored): log-log slope 2.234 over
  {0.25, 0.5, 1.0} (ratios 4.00, 5.54) — the same sigma² law as
  the pulse, slightly steeper at the top end as the nonlinear flip
  starts to degrade. Twist at 1.5 needs 1306 runs and at 2.0 is
  dead (excess −0.019, z = 0.20): the flip dies between 1.0 and
  2.0 in the detection sense, matching v0.3.0's smooth decay
  (−0.356 → −0.133 → −0.024).

## Group 3 — Methods fix (D6: replication + clean null)

Protocol: sigma_j = 1.0, throat and single_twist, S = 256, old path
(omega seed s) vs new path (omega seed s + 777777), same seeds and
noise.

| arm | path | excess | null mean | null z | S_needed |
|---|---|---|---|---|---|
| throat 1.0 | old (v0.3.0) | +0.2125 | +0.0387 | 0.89 | 193 |
| throat 1.0 | new (fixed) | +0.2125 | +0.0389 | 0.89 | 193 |
| twist 1.0 | old (v0.3.0) | −0.3560 | −0.0164 | 0.25 | 156 |
| twist 1.0 | new (fixed) | −0.3572 | −0.0150 | 0.23 | 155 |

- **D6 PASSES on both halves.** (a) The old-path excesses
  reproduce v0.3.0 EXACTLY (throat +0.2125 vs 0.2125, twist
  −0.3560 vs −0.3560 — to 4 decimals; determinism, same seeds,
  same code path). (b) The new-path null at throat 1.0 is
  consistent with zero: |null| = 0.0389 against SE = 0.0435,
  z = 0.89 < 2.
- **The fix moves almost nothing — and that is itself the
  finding.** New-vs-old null difference: +0.0002 (throat),
  +0.0014 (twist). New-vs-old excess difference: 0.0000 (throat),
  −0.0012 (twist). S_needed moves by 0 (pulse) and 1 (twist).
  The v0.3.0 null offset (+0.0387) was sampling fluctuation, not
  a seeding artefact: at S = 256 the null mean's SE is ~0.044, so
  +0.039 is under 1 SE from zero under EITHER seeding. The fix is
  principled hygiene (three independent streams, as it should be)
  with a measured effect of zero on every headline number — the
  v0.3.0 excesses stand exactly as published, and the clean-null
  precondition for the 3-sigma bar is now satisfied by
  construction, not by luck. All null z-values across the grid are
  < 1.01 (pulse 0.25–2.0: 0.82, 0.80, 0.89, 0.64, 0.45; twist:
  0.11, 0.10, 0.23, 0.77, 1.00) — no null anywhere is inconsistent
  with zero.

## Diagnostics (unscored, reported)

- **Paired vs unpaired — the design matters more than the pulse.**
  The per-seed PAIRED excess (signal − null, same seed) has sd
  0.0020 / 0.0052 / 0.0555 at pulse sigma_j = 0.25 / 0.5 / 1.0,
  against unpaired sd ~0.17 / 0.35 / 0.70: the paired difference
  is the kicked-minus-unkicked pair sharing one noise path, i.e.
  a common-noise twin pair, and its plateau is nearly
  deterministic. Paired S_needed = 1 at all three pulse sigmas
  (twist 1.0: paired sd 0.312, paired S_needed = 7). One
  common-noise pair detects the pulse; 193 independent runs are
  needed for the same 3-sigma bar. This quantifies exactly why
  v0.2.0 saw the pulse in 6 seeds and v0.3.0 needed 256: pairing
  cancels the noise. The unpaired law is the honest one for
  separate physical runs — no run shares another run's noise —
  and the paired number is reported only to show what the design
  choice costs.
- **Distributions are platykurtic, not heavy-tailed.** Excess
  kurtosis is NEGATIVE on every scored arm (pulse −0.06 to −0.66;
  twist −0.57 to −0.95) and |skew| ≤ 0.15. The per-seed plateaus
  are bounded, near-Gaussian variables — phase wrapping caps the
  tails instead of fattening them — so the 3-sigma formula's
  Gaussian assumption is safe here, and the bootstrap fractions
  (0.45–0.58 at S_needed) confirm it empirically. The wrapping
  diagnostic (E7): near-wrap fraction 0.000 / 0.000 / 0.004 /
  0.029 / 0.091 (pulse) and 0.000 / 0.000 / 0.018 / 0.077 / 0.120
  (twist) across sigma_j = 0.25–2.0 — the 2.0 arms are wrapping
  -dominated and stay unscored, as preregistered.
- **Signal plateau means reproduce v0.3.0 under the fix.**
  New-path excesses: pulse 0.2191 / 0.2189 / 0.2125 / 0.1599 /
  0.0474 and twist −0.5263 / −0.4914 / −0.3572 / −0.1331 /
  −0.0190 across sigma_j = 0.25–2.0, against v0.3.0's 0.2191 /
  0.2189 / 0.2125 / 0.1556 / 0.0498 and −0.5268 / −0.4923 /
  −0.3560 / −0.1334 / −0.0237. Agreement to ≤ 0.005 everywhere
  (the 1.5 pulse excess moved 0.1556 → 0.1599, within noise).

## Most surprising measured result

One common-noise pair detects the pulse (paired S_needed = 1,
paired plateau sd 0.002 at sigma_j = 0.25) while 193 independent
runs are needed for the same 3-sigma bar at sigma_j = 1.0. The
detection cost is not a property of the pulse — the pulse is fully
there, identical to 4 decimals under either design — it is a
property of the experimental design: whether two runs are allowed
to share a noise path. v0.2.0's 6-seed detection and v0.3.0's
256-seed requirement were never in tension; they are the same
physics measured under two noise accountings, 193x apart.

## Sharpest follow-on experiment (not built)

**Throat-width sweep under independent noise, as a detection law.**
Vary the number of parallel bridges (1, 2, 4, 8, 16) and measure
S_needed(sigma_j) for each width at sigma_j = 0.5 and 1.0. v0.1.0
showed the second bridge adds nothing to the peak — the sweep now
asks the sharper question: does a wider throat lower the
DETECTION cost (smaller per-seed variance, larger signal) even
though it does not raise the peak? If S_needed falls with width,
parallel channels buy detectability where they do not buy
fidelity; if it stays flat, the throat is dead weight on every
measure. One clean parameter, decisive either way — and the
runner-up the v0.4.0 prereg named.

## Honesty notes

- "Wormhole", "junction", "heat" are model metaphors throughout.
  No claims about real wormholes, spacetime, gravity, quantum
  mechanics, brains, or living systems. No claims about consciousness
  or experience.
- The twist is a pi phase offset on the bridge coupling — a modelling
  choice, stated in the prereg.
- The 1.5/2.0 plateau numbers are reported with their distribution
  diagnostics; the 2.0 arms are unscored (wrapping-dominated).
  The scored claims live at sigma_j ≤ 1.5, where the D3 bar is
  about the detection law itself.
- No run was discarded as invalid. All phases stayed finite; all
  S_needed values finite. Euler parameters (dt = 0.05, kappa = 1.0)
  keep dt * lambda_max ≤ 0.6, inside the stability limit of 2.
- One mid-run bug, fixed before the scored run: the first
  `run_v040.py` invocation crashed in the replication group
  (near-wrap helper assumed an integer omega offset; the old path
  passes None). Groups 1–2 had already printed; the script writes
  JSON only on completion, so nothing partial was kept. The helper
  was fixed (None → omega seed s), the full script re-run from
  scratch, and the re-run's Groups 1–2 numbers are identical to the
  crashed run's printed values. The fix is in the frozen run
  script; no scored value was touched by hand.
- Every number above is measured from the frozen code and seeds in
  this package (run_v040.py, results_v0.4.0.json). No number was
  invented. No bar was moved after any scored measurement. Three
  bars were corrected BEFORE freezing, on pilot + theory grounds,
  as documented in `prereg_v0.4.0.md` (D2 cap 64 → 512, D4
  direction reversed, D5 cap 16 → 64, D6 re-formed as a z-test).
