# wormhole-cut-membrane v0.1.0

Classical toy simulation: cut-and-reglue surgery ("wormhole" throat) on
phase-oscillator membranes, higher-dimensional crystallization cells,
and two EXTERNAL observers with complementary limited views.

**Score: 9/12 claims PASS** (see `results.md`). Measured Dec 9, 2026.
Repo: https://github.com/sparkainlp-x/wormhole-cut-membrane

## Files

- `prereg.md` — claims + frozen bars, written before any measurement
  (including a documented pre-measurement bar correction driven by
  linear-response theory, and the deep-think ranking of candidate
  experiments; the twist ranked first).
- `wormhole.py` — core module (stdlib only): Kuramoto rings, surgery
  (cut / bridges / twist / chords), crystallization lattices, external
  observers.
- `run.py` — runs all measurements, writes `results.json`.
- `test_wormhole.py` — 9 tests, pytest, deterministic.
- `results.md` — measured numbers and verdicts.
- `results.json` — full measured numbers.

## Run

```sh
python3.11 -m pytest test_wormhole.py -q
python3.11 run.py
```

## Headline findings (measured)

- The twist works: a pi-offset (repulsive) bridge transmits the kick
  with flipped sign — mean signed fidelity -1.506, and it AMPLIFIES
  the kick to 1.5x (per-seed up to -2.87).
- The throat does NOT beat a single bridge: transit and peak fidelity
  are identical to 4 decimals (0.222). The second channel is dead
  weight for the peak — the direct path sets it before the second path
  arrives.
- The chord is the true shortcut: finite transit vs non-arrival, peak
  0.143 vs 0.0001 (no chord, within the T = 20 window).
- 3D melts later than 2D (sigma* 0.882 vs 0.764) and calibrates at
  lower coupling (kappa 0.862 vs 1.288 for target order 0.80).
- Observer synergy is large: pooled accuracy 1.000 vs best single
  0.650; pooled blind fraction 0.000 vs 0.308. Coverage beats
  precision — the fine-narrow observer alone is worst (0.275).
- The wormhole helps the single observer a little on the joint task
  (synergy reward 0.800 -> 0.733) but does NOT leak the order
  parameter across rings (X1 fails: +0.034 vs a 0.10 bar). Phase
  leaks; amplitude does not.

## Honest limits

- "Wormhole" is a topology metaphor: a shortcut/bridge made by
  cut-and-reglue surgery on a phase-oscillator membrane. No claims
  about real wormholes, spacetime, gravity, quantum mechanics, brains,
  or living systems. No claims about consciousness or experience.
  No Phi as a consciousness measure. D is geometric overlap only.
- The twist is implemented as a pi phase offset on the bridge coupling
  — a modelling choice, not derived from geometry.
- The two-bridge throat fuses two rings into one 96-cycle; its
  advantage over a single bridge would be parallel-channel conductance,
  not graph distance. The single-ring chord is the true distance
  shortcut.
- Rings equilibrate into winding states from random init (order ~0.5);
  surgery does not destroy order, but there was little order to
  destroy (see `results.md`, W3).
- "Non-arrival" for the no-chord control means within the T = 20
  window; diffusive transit to the antipode would take ~300 time units.
- Every number is tagged measured / synthetic / target in `results.md`.
  Negative results stay in the record.

## License

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
SPDX-License-Identifier: AGPL-3.0-only. See `LICENSE`.
