# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
# Preregistration — wormhole-cut-membrane v0.6.0: bee superposition
# injected into the symmetric wormhole, concentrated on crystallize
# events

Written BEFORE the scored run. Bars are frozen here and in
`run_v060.py`; they must not move after any scored measurement.
A claim that fails is recorded as FAIL, honestly. "Pass 100%" is
the DESIGN GOAL — the injection and the bars are designed so the
symmetric superposed crystallize event genuinely passes — but the
bars below were set from the pilot (disjoint seeds) plus theory,
never from the scored seeds, and no bar moves after the scored
run. v0.5.0 achieved 8/8 honestly; this version repeats that
discipline, it does not fake it.

## Deep think — what a bee superposition IS in this membrane

### The bee model (file-grounded)

From `~/workspace/bee-superposition-microtubule/PREREG.md` and
`README.md`: "superposition" in the bee package is a CLASSICAL
mixture of two wirings. Two paths through the honeycomb
contribute complex amplitudes A_j = sqrt(T_j) * exp(i * phi_j),
phi_j = m_j * pi/3 (m_j = turn count, honeycomb) or m_j * pi/2
(square). Visibility V = |sum(A)| / sum(|A|). The discriminating
prediction (bee claim 3): V falls as the turn-count difference
grows 0 -> 3 (phase difference 0 -> pi), reaching a minimum at
dm = 3 (V_min = 0.1658 at tau = 0.8), then RISES again as the
phase wraps past pi (dm = 4, 5). Position is set by phase (the
lattice angle); depth is set by the magnitude ratio (tau).
Decoherence: per-link phase noise lowers V; the spread grows
with sigma. Classical toy only — no quantum mechanics, no real
bees, no real microtubules.

### The translation into this membrane

The wormhole membrane's kick propagates as a LINEAR RESPONSE
(v0.3.0: "the pulse is a linear response — zero-mean noise adds
variance, not bias"). The symmetric throat (v0.5.0) has TWO
exactly-equal 3-hop channels from inject site A1 to read site B1,
via mirror bridges at sites 0 and 2, and the two channels ADD
(v0.5.0 S4: dev ratio 2.13 ~= 2). The two channels ARE the two
paths of the bee superposition — coexisting in ONE run.

**The injection (candidate (a) chosen).** Two simultaneous kicks
at the two mirror bridge sites, A0 and A2, with a relative phase
offset Delta: kick A0 by +1.0 rad, kick A2 by +cos(Delta) * 1.0
rad. The two waves travel the two equal channels to B1 and
interfere. This is the most faithful to the bee package's
"mixture of two wirings": two paths, one run, one phase
difference — exactly bee claim 3's setup, with Delta playing the
role of the turn-count phase difference. Candidates rejected:
(b) superposition of two wirings as an ensemble average (running
the same kick on two wirings and mixing the RESULTS) — that is
averaging two experiments, not interference in one run; bee's two
paths coexist in one run. (c) superposed kick shape in time (two
kicks at one site separated by a delay) — the phase difference
would come from propagation delay in a dispersive medium, not
from geometry; less clean than (a), and the antipodal throat
already showed delayed channels do not interfere (v0.1.0: the
second path arrives too late and too weak).

**The visibility curve (predicted before the pilot).** In the
linear regime the read-site deviation is d(t) * (1 + cos Delta),
so peak(Delta) / peak(0) = (1 + cos Delta) / 2: 1.0 at Delta = 0,
0.5 at pi/2, 0.0 at pi (the geometric-interference minimum, bee
claim 3's dm = 3 analogue), 0.5 at 3pi/2, 1.0 at 2pi (the phase-
wrap return, bee claim 3's dm = 6 analogue). Note the Delta = pi/2
and 3pi/2 arms are BOTH exactly the single kick at A0 (cos = 0)
— a built-in replication. The Delta = 2pi arm is exactly Delta =
0 — a built-in return check.

**Where the symmetry enters.** The symmetric throat is the STAGE
that makes the interference measurable at all. In the antipodal
throat (v0.1.0) the two channels had unequal lengths (1 hop vs
3 hops), so the second wave arrived too late to interfere and the
throat never beat the single bridge (W1 FAIL). In the symmetric
throat both channels are exactly 3 hops, so the two waves arrive
together and the phase difference Delta is the ONLY thing that
distinguishes them. The interference minimum at Delta = pi is
therefore a property of the SYMMETRIC geometry, not of the throat
in general.

### What a crystallize event is here

The crystallize observable is the package's frozen one (v0.1.0):
order = fraction of edges with wrapped |dphi| <= 0.3 rad, over
the 98 edges of the two-ring graph (48 + 48 ring edges + 2
bridges). A crystallize event is the order trajectory AFTER the
injection: the defect the kick writes into the crystal
(min Delta-order) and its healing. Two settings:
- Noiseless locked state (init all 0): the perfect crystal; the
  kick is the only disturbance; Delta-order is deterministic.
- Thermal state (equilibrated from random init at sigma = 0.5,
  the v0.1.0 calibration point): the crystal is already partly
  melted (pilot baseline order 0.464); the kick's defect is
  measured against that baseline by the common-noise twin design.

## Pilot findings (disjoint seeds only — no scored number seen)

Pilot 1 (/tmp/bee_pilot.py): noiseless seeds 100-105, thermal
seeds 200-205, detection pilot seeds 41000-41031 (S = 32).
Pilot 2 (/tmp/bee_pilot2.py): fine order (threshold 0.1 rad) on
each ring, seeds 100-105. Scored blocks are seeds 0-5 (noiseless
+ thermal) and 40000-40255 (detection). The pilots FORCED two
redesigns, documented here before freezing:

**Pilot-forced redesign 1 — the twist is NOT the Delta = pi
injection (original B4 falsified).** The one-bridge twist (pi
offset on bridge 2 only, single kick at A1) does NOT cancel: its
peak is 0.5180, 3.63x the constructive superposed peak, with
per-seed values 0.32, 0.30, 1.41, 0.61, 0.26, 0.21 — seed-chaotic
amplification, like v0.1.0's single twist (W4: -1.506) and v0.5.0's
late twist growth. Reason, worked out after the pilot: a pi offset
on a bridge COUPLING is a repulsive bridge (kappa*sin(dphi+pi) =
-kappa*sin(dphi)) — it drives the read site, it does not rotate
the transmitted wave's phase. The injection Delta = pi rotates
the second kick itself, so the two waves cancel linearly. The
wiring implementation and the injection implementation of "pi
phase difference" are DIFFERENT physics in this toy. New B4
scores that difference instead of assuming agreement: the twist
amplifies (ratio >= 1.5 vs the constructive peak) and disagrees
with the injection minimum by >= 0.15.

**Pilot-forced redesign 2 — the coarse dip is phase-blind
(original C1/C2 falsified).** The noiseless coarse-order dip is
IDENTICAL for Delta = 0 and Delta = pi: min Delta-order[0,5] =
-0.0612 for both (exactly 6/98 edges), single kick -0.0306
(exactly 3/98). Both heal by t = 0.5. Reason: order counts
|dphi|, which is sign-blind — two kicks flip 6 edges regardless
of their relative sign. The crystallize observable sees the
superposition's SIZE (two kicks = 2x the single-kick defect)
but NOT its PHASE. New C1 scores exactly that: the dip ratio
(double/single) is 2.0, and the phase difference is 0. The
recrystallization-time claim is DROPPED — no separation exists
in the pilot (both heal by t = 0.5), so there is nothing honest
to bar. New C2 is the thermal dilution: at sigma = 0.5 the
double-kick dip is shallower than the noiseless dip (pilot
-0.0408 vs -0.0612, ratio 0.667), because fewer of the kicked
edges were good at the thermal baseline (order 0.464).

**Pilot 2 — the fine-order receiving-ring idea does NOT separate
and is NOT scored.** Fine order (threshold 0.1 rad) on ring B:
min Delta-order[0,5] = -0.0625 (Delta = 0), -0.0833 (Delta = pi),
-0.0417 (single). The destructive arm dips DEEPER by one edge
quantum (1/48 = 0.0208), with overlapping per-seed values (Delta
= 0 alternates -0.0417/-0.0833 across seeds). Reason: the
destructive dipole (B0 = +d, B2 = -d) breaks fine alignment on
ring B just as much as the constructive pulse does — the fine
order sees the waves' presence, not their interference at the
read site. Only the READ-SITE deviation (a signed, single-site
observable) sees the interference. Reported as exploratory, not
scored. Coarse order on ring B is exactly 0.0000 for both arms
(the 0.14 rad pulse is below the 0.3 threshold) — the control
that confirms the coarse observable is blind on the receiving
ring. The twist's ring-B fine order stays dipped late (Delta-
order(2.0) = -0.0799, (5.0) = -0.0417) — exploratory.

**Pilot numbers used for the bars below (all on disjoint seeds):**
- peak(single at A0) = 0.0713, peak(Delta = 0) = 0.1426,
  ratio 1.999; peak(Delta = pi/2) = 0.0713 (ratio 0.500);
  peak(Delta = pi) = 0.0001 (ratio 0.000); peak(Delta = 2pi) =
  0.1426 (ratio 1.000). All deterministic to 4 decimals across
  seeds. Single at A1 replicates v0.5.0 exactly: peak 0.0694.
- One-bridge twist peak 0.5180 (per-seed 0.21-1.41), ratio 3.63
  vs Delta = 0, difference vs Delta = pi 0.518.
- Noiseless coarse dip: double -0.0612, single -0.0306, ratio
  exactly 2.000; Delta = pi minus Delta = 0 exactly 0.0000.
- Thermal (sigma = 0.5): base order 0.464; double dip -0.0408
  (per-seed -0.051, -0.031, -0.051, -0.041, -0.020, -0.051),
  ratio to noiseless 0.667.
- Detection pilot (S = 32, sigma_j = 0.5, window [2,5]):
  Delta = 0 diff +0.1310, sd 0.424, S_needed ~189; Delta = pi
  diff -0.0001, S_needed ~4e8; single at A1 diff +0.0663,
  S_needed ~736 (v0.5.0 scored 647 for the same arm — the pilot
  S = 32 estimate is within 15%, as expected).

## System (frozen)

- Symmetric throat w2, axis 1 (bridges {0, 2}), N = 48, kappa =
  1.0, inject sites A0 = 0 and A2 = 2, read site B1 = 49.
  Junction sites for detection noise: symmetric_junction_sites
  (width 2), as in v0.5.0.
- Noiseless arms: twin runs (kicked vs unkicked, same omega,
  same seed), init all 0, dt = 0.05, T = 20. Scored seeds 0-5.
- Thermal arm: equilibrate from random init at sigma = 0.5,
  T_eq = 20, dt = 0.1, then twin runs from the equilibrated
  state with common noise sigma = 0.5, dt = 0.05, T = 20.
  Scored seeds 0-5.
- Detection arms: independent-noise twin pairs (base noise seed
  s, kicked noise seed s + 10000), omega seed s + 777777 (the
  v0.4.0 fix), plateau window [2, 5], T = 6.0, dt = 0.05.
  Scored seeds 40000-40255 (S = 256). Bootstrap n = 200,
  seed 12345, grid [1, 2, 4, 8, 16, 32, 64, 128, 256].
- Order edges: all 98 edges of the two-ring graph (48 + 48 ring
  edges + 2 bridges). Coarse order threshold 0.3 rad (frozen
  since v0.1.0).

## Frozen claims (8)

### Group 1 — Bee interference in the symmetric throat (noiseless)

- **B1 (superposed addition).** peak(Delta = 0) / peak(single
  kick at A0) >= 1.5. Pilot 1.999. Two equal channels, two
  in-phase kicks: the superposition adds.
- **B2 (interference minimum).** peak(Delta = pi) / peak(Delta
  = 0) <= 0.25. Pilot 0.000. The geometric-interference minimum
  (bee claim 3's dm = 3 analogue): the two waves cancel at the
  read site.
- **B3 (visibility curve + phase-wrap return).** BOTH halves:
  peak(Delta = pi/2) / peak(Delta = 0) in [0.35, 0.65] AND
  peak(Delta = 2pi) / peak(Delta = 0) >= 0.8. Pilot 0.500 and
  1.000. The curve follows (1 + cos Delta) / 2 and returns at
  2pi (bee claim 3's dm = 6 analogue).
- **B4 (twist is not the injection pi).** BOTH halves:
  peak(one-bridge twist) / peak(Delta = 0) >= 1.5 AND
  peak(one-bridge twist) - peak(Delta = pi) >= 0.15. Pilot 3.63
  and 0.518. The repulsive bridge amplifies instead of
  cancelling; the two implementations of "pi phase difference"
  disagree. (Re-formed after the pilot falsified the original
  agreement claim.)

### Group 2 — Crystallize events

- **C1 (the crystallize dip counts kicks, blind to phase).**
  BOTH halves, noiseless, min Delta-order over t in [0, 5]:
  min Delta-order(double kick) / min Delta-order(single kick)
  in [1.8, 2.2] AND |min Delta-order(Delta = pi) - min
  Delta-order(Delta = 0)| <= 0.005. Pilot 2.000 and 0.0000. The
  order observable sees the superposition's size (6 edges vs 3)
  but not its phase.
- **C2 (thermal dilution).** |min Delta-order(thermal double,
  sigma = 0.5)| <= 0.9 * |min Delta-order(noiseless double)|.
  Pilot ratio 0.667. The partly-melted crystal has fewer good
  edges for the kick to flip, so the same injection writes a
  shallower defect.

### Group 3 — Detection of the superposition (sigma_j = 0.5)

- **D1 (superposed pulse cheaper to detect).**
  S_needed(Delta = 0, sigma_j = 0.5) <= 256. Pilot ~189 (S = 32
  estimate; v0.5.0 scored 647 for the single w2 pulse — the
  doubled signal should cut S_needed roughly fourfold).
- **D2 (destructive minimum not detectable).**
  S_needed(Delta = pi, sigma_j = 0.5) > 256 (z at full batch
  < 3). Pilot diff -0.0001, z = 0.00 at S = 32. The cancelled
  signal cannot clear the bar at any scored batch size.

## Exploratory (measured, reported, NOT scored)

- E1: Delta = 3pi/2 peak (built-in replication of Delta = pi/2;
  pilot 0.0713, identical).
- E2: fine order (threshold 0.1) on ring B: min Delta-order
  -0.0625 (Delta = 0) vs -0.0833 (Delta = pi) vs -0.0417
  (single) on pilot seeds — one-edge separation, overlapping
  per-seed values, not scored.
- E3: twist ring-B fine order stays dipped late (pilot
  Delta-order(2.0) = -0.0799, (5.0) = -0.0417) — the twist's
  late growth in order form.
- E4: coarse order on ring B is exactly 0.0000 for both Delta
  arms (pilot) — the pulse is below the 0.3 threshold there.
- E5: thermal Delta-order trajectories at t = 0.5/1.0/2.0/5.0
  (pilot: Delta = 0 -0.0051/-0.0068/0.0000/+0.0017; Delta = pi
  -0.0153/-0.0034/0.0000/+0.0017 — no clean separation, noise).
- E6: single at A1 peak replication of v0.5.0 (0.0694).

## Honesty notes

- "Bee superposition", "wormhole", "symmetry", "crystallize"
  are model metaphors. No claims about real bees, real
  microtubules, real quantum superposition, real wormholes,
  spacetime, gravity, quantum mechanics, brains, or living
  systems. No consciousness claims. No Phi.
- The Delta = pi/2 and 3pi/2 arms are the single kick at A0 by
  construction (cos = 0); Delta = 2pi is Delta = 0 by
  construction. They are built-in replications, stated as such,
  not independent measurements.
- The twist is a pi phase offset on ONE bridge coupling — a
  modelling choice, stated in v0.1.0, not derived from geometry.
- The scored detection arms live at sigma_j = 0.5, as in v0.5.0.
- Every number in the scored run is measured. The only
  pilot numbers in this package are the disjoint-seed pilot
  blocks above (seeds 100-105, 200-205, 41000-41031), disclosed
  here, never mixed into a scored claim.
