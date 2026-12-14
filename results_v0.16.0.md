# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# wormhole-cut-membrane v0.16.0 — results (measured)

Sub-floor detonation tail as its own population +
detuning-dependence of the gap scales. Measured Dec 13,
2026. Local only — NOT pushed to GitHub.

**Score: 3/8 claims PASS** (U2, U4, U5, U7, U8 FAIL —
see below; two FAILs are estimator degeneracy at
detuning 0.09, three are pilot signals that did not
replicate). Tests: 139/139 (134 prior + 5 new). Prereg:
`prereg_v0.16.0.md` (8 frozen bars; pilot = v0.15.0
scored cells; timing/timing-probe seeds 999002,
999010-999021, 999100-999355, 999200-999263 disclosed
and excluded; implementation amendment disclosed in the
prereg — numpy batch replica of the identical protocol,
equivalence to fp.cell < 1e-9 on probe seeds, adopted
after a killed pure-Python run with no scored value
seen). Scored: Arm A detuning 0.10 seeds 10001-13000
(n = 3000), Arm B 0.09 seeds 20001-21000 (n = 1000),
Arm C 0.11 seeds 30001-31000 (n = 1000). Robustness:
0.10 seeds 40001-40600, 0.09 seeds 41001-41500, 0.11
seeds 42001-42500, kept out of the package, values cited
below. Deterministic re-run reproduces
`results_v0.16.0.json` byte-for-byte (md5
f63683a3c1af484e4a32b60eb8ce8b1a; batch re-measure of
256 cells identical). Full numbers:
`results_v0.16.0.json`.

Classical toy only. "Wormhole", "throat", "phase gate" are
model metaphors. No claims about real wormholes, spacetime,
gravity, quantum mechanics, brains, or living systems. No
consciousness claims. D is geometric overlap/order only.
No Phi.

## The tail (Arm A, window W = gap in [0.94, 1.09))

310 window cells, 5 detonators (rate 0.0161, Wilson 95%
[0.0069, 0.0372]; pilot 0.0234). Sub-floor rate below
1.09 overall: 5/2689 = 0.00186 (v0.15.0: 0.0028).
Detonators: seeds 10490 (gap 1.087, diff -0.009), 11061
(1.065, -1.078), 11513 (1.087, -0.888), 11712 (1.082,
-0.671), 12251 (1.086, -0.355) — four deep, and all five
in the top of the window, unlike the pilot's
0.978-1.066 spread.

- **U1 (tail replicates) — PASS.** 5 >= 3 detonators,
  window rate 0.0161 >= 0.008.
- **U2 (primary discriminator -swing) — FAIL.** AUC
  0.470 (bar 0.75; pilot 0.954). The pilot's low-swing
  signal was small-n noise; fresh tail swing spans
  0.158-0.203, straddling the control median.
- **U3 (coherence discriminator) — PASS, strongly.**
  AUC(-coh_max) = 0.967 (bar 0.65; pilot 0.841; shuffled
  null 0.507, AUPRC 0.214 vs prevalence 0.0161, null
  AUPRC 0.035). All five detonators coh_max
  0.9960-0.9974. Exploratory bridge-diff disagreement at
  dmax has identical AUC 0.967 (for width 2, coh_max is
  monotone in the two bridge channels' disagreement);
  -coh_min / disagreement at dmin AUC 0.934. The tail
  signature is channel disagreement at the extrema, not
  swing.
- **U4 (composite) — FAIL, narrowly.** AUC 0.803 clears
  0.80, but AUPRC 0.0727 < 5 x prevalence = 0.0806. The
  frozen composite (pilot-weighted -swing/-coh/-early)
  is dragged by its dead swing component; coh alone
  (AUPRC 0.214) beats it.
- **U5 (gap weak inside window) — FAIL.** AUC(gap) =
  0.916, outside [0.20, 0.75] (pilot 0.372). Inside W,
  gap still ranks detonators — the fresh tail sits at
  the window's top edge. The "fixed gap" premise holds
  only in the weaker sense: at matched gap the coh
  signal is what remains (U3), but gap itself is not
  spent. Pilot vs fresh tail gap placement differs
  enough that neither block's within-window gap AUC is
  a stable constant at n_pos = 5.

Other frozen features: -gap_dmin 0.225, -early_gap_max
0.294 (both reverse their pilot direction),
realized_detuning 0.628. Calibration (exploratory):
logistic on composite slope 1.25, Brier 0.01577 vs
prevalence Brier 0.01587 — barely better than base rate;
top-decile enrichment 2.0x. Ranking (coh) is strong;
calibrated tail probabilities are not yet earned.

## Gap scales vs detuning

| arm | detuning | fail rate | M_amp | M_det | separation |
| --- | --- | --- | --- | --- | --- |
| A | 0.10 | 0.172 | 1.0264 | 1.1184 | 0.0920 |
| B | 0.09 | 0.009 | 1.0339 | 1.1616* | 0.1277* |
| C | 0.11 | 0.705 | 1.0274 | 1.1183 | 0.0909 |

*Degenerate estimate (see U7). Arm A scales reproduce
v0.15.0 (1.0264 / 1.1184) under the wider frozen
windows. Arm C (detuning 0.11, failure rate 0.705):
M_amp shifts +0.0010, M_det -0.0001, separation -0.0011
— the scales are invariant in gap units on the high
side; detuning reshapes the gap distribution (median
gap 0.808 -> 1.116), not the scales. Dominance at
gap >= 1.12: A 0.953 (n = 213), C 0.956 (n = 482).

- **U6 (amplified scale invariance) — PASS** as frozen
  (|shifts| 0.0075 and 0.0010 <= 0.03), but the B-arm
  estimate rests on 16 window cells / 8 positives; the
  pass is weak evidence on the low side.
- **U7 (detonation scale invariance) — FAIL as frozen,
  by degeneracy.** Arm B produced 9 failures and 1
  detonation in 1000 seeds; the M_det logistic window
  holds 13 cells / 1 positive, midpoint 1.1616 with a
  bootstrap CI running to ~1e16 (87/400 resamples
  skipped). This is not evidence the scale shifts at
  detuning 0.09; it is evidence the transition region
  is nearly empty there (median gap 0.762, 99th pct
  1.032). The frozen bar cannot distinguish shift from
  absence, and the FAIL stays in the record.
- **U8 (separation preserved) — FAIL**, same degeneracy
  (B separation 0.1277 from the degenerate M_det; C
  separation shift -0.0011, preserved).

## Robustness (kept out of package)

4/8, a different four: U2-U5 pass, U1/U6/U7/U8 fail.
Arm A robust (n = 600): 1 sub-floor detonator (seed
40484, gap 1.031, diff -0.037, coh_max 0.9985) in 53
window cells (rate 0.0189, consistent; count < 3 fails
U1 as frozen). Feature AUCs with one positive are
near-uninformative: -swing 0.827, -coh_max 0.904,
composite 0.827, gap 0.442. Scales: A M_amp 1.0254 /
M_det 1.1174 / sep 0.0920 (replicates); C M_amp 1.0146
(shift -0.0108 vs robust A) / M_det 1.1178 / sep 0.1032;
B degenerate again (2 failures, 0 detonations in the
M_det window, midpoint astronomically undefined). The
coh direction and the high-side scale invariance
replicate; swing and within-window gap do not, in
either direction, at these positive counts.

## Reading

**3/8, and the FAILs are the information. The tail is
real (U1) and its fixed-gap signature is bridge-channel
disagreement: AUC(-coh_max) = 0.967 in-window, AUPRC
13x prevalence, replicating in direction on robustness.
The pilot's swing signal (0.954) died on fresh seeds
(0.470), the composite built on it fails its AUPRC bar,
and gap is not spent inside the window (0.916). On
scales: detuning 0.10 -> 0.11 moves the failure rate
0.17 -> 0.71 while M_amp, M_det and their separation
move by <= 0.001 — gap scales are detuning-invariant
constants of the toy on the high side, detuning acting
through the gap distribution. The low side (0.09) is
unmeasurable at n = 1000 because the transition region
empties (9 failures); U7/U8 fail by degeneracy, not by
measured shift.** Bars were not moved; FAILs stay in
the record.

## Follow-on (not built)

Sharpest: a coh-based two-variable screen (gap,
-coh_max) frozen and tested fresh, with the tail
enriched by gap-window pre-selection on the pre-kick
state to raise positive counts; and mechanism — why
channel disagreement at dmax detonates at low gap.
Second: low-side scale estimation with a
detuning-0.095 arm or much larger n at 0.09, where the
transition region is populated. Carried: kappa sweep
at w4; w4 detonation tail rate curve.
