# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for equilibrium.py (v0.8.0). Stdlib only; run with
`python3 -m pytest test_equilibrium.py -q` or `python3
test_equilibrium.py`."""
import math
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import equilibrium as eq
import symmetric as sym
import wormhole as wh


def test_d_overlap():
    assert abs(eq.d_overlap([0.0] * 96) - 1.0) < 1e-12
    assert abs(eq.d_overlap([math.pi] * 96) + 1.0) < 1e-12
    # half at 0, half at pi -> 0
    assert abs(eq.d_overlap([0.0] * 48 + [math.pi] * 48)) < 1e-12


def test_detuned_omegas():
    om = eq.detuned_omegas(48, seed=3)
    assert len(om) == 96
    ma = sum(om[:48]) / 48
    mb = sum(om[48:]) / 48
    assert abs(ma - 0.01) < 0.01
    assert abs(mb + 0.01) < 0.01
    assert ma > mb


def test_obs_delta_zero():
    adj = sym.build_symmetric(48, width=2, axis=1)
    om = eq.detuned_omegas(48, seed=1)
    out = eq.run_equilibrium(adj, om, eq.symmetric_bridge_pairs(),
                             steps=50, dt=0.05, mode="OBS",
                             d_star=0.8, seed=1)
    assert all(d == 0.0 for d in out["deltas"])
    assert out["sat"] == 0.0
    assert out["corr"] is None


def test_delta_saturates():
    # Huge error -> delta pinned at +DELTA_MAX.
    adj = sym.build_symmetric(48, width=2, axis=1)
    om = eq.detuned_omegas(48, seed=1)
    out = eq.run_equilibrium(adj, om, eq.symmetric_bridge_pairs(),
                             steps=10, dt=0.05, mode="SELF",
                             d_star=5.0, seed=1)
    assert all(abs(d - eq.DELTA_MAX) < 1e-12 for d in out["deltas"])
    # Huge negative error -> pinned at -DELTA_MAX.
    out = eq.run_equilibrium(adj, om, eq.symmetric_bridge_pairs(),
                             steps=10, dt=0.05, mode="SELF",
                             d_star=-5.0, seed=1)
    assert all(abs(d + eq.DELTA_MAX) < 1e-12 for d in out["deltas"])


def test_beat_known_detune():
    # No spread: both rings lock and rotate at their means (+0.02 /
    # -0.02), but the bridge coupling drags them toward each other,
    # so the emergent beat is ~0.76x the imposed 0.04 (measured
    # 0.0305). Symmetric: w_a = -w_b.
    w_a, w_b, beat = eq.measure_beat(seed=0, T=30.0, t0=15.0, t1=30.0,
                                     detune=0.02, spread=0.0)
    assert 0.025 < beat < 0.035, beat
    assert abs(w_a + w_b) < 0.001
    assert w_a > 0 > w_b


def test_sound_scales_bridge_only():
    adj = sym.build_symmetric(48, width=2, axis=1)
    edges = eq._flagged_edges(adj, eq.symmetric_bridge_pairs())
    # At t with sin(w t) = 1 the bridge coupling is scaled by 1.05.
    ph = [0.0] * 96
    ph[48] = 0.5  # B0 displaced; only bridge (0,48) pulls site 0.
    om = [0.0] * 96
    t = math.pi / 2.0  # sin(1.0 * t) = 1 with w = 1
    out_on = eq.step_eq(ph, edges, om, 0.05, 0.0, 1.0, 0.05, 1.0, t,
                        0.0, None)
    out_off = eq.step_eq(ph, edges, om, 0.05, 0.0, 1.0, 0.0, 0.0, t,
                         0.0, None)
    # drift at site 0 = sin(0.5) * bridge_k; ratio must be 1.05.
    assert abs((out_on[0] / 0.05) / (out_off[0] / 0.05) - 1.05) < 1e-9
    # A non-bridge site is unaffected by the sound.
    assert abs(out_on[1] - out_off[1]) < 1e-12


def test_no_nan_bounded():
    adj = sym.build_symmetric(48, width=2, axis=1)
    om = eq.detuned_omegas(48, seed=2)
    out = eq.run_equilibrium(adj, om, eq.symmetric_bridge_pairs(),
                             steps=800, dt=0.05, mode="SELF",
                             d_star=0.8, lever="both",
                             noise_sigma=0.3, seed=2)
    assert all(math.isfinite(d) for d in out["d_series"])
    assert all(-1.0 <= d <= 1.0 for d in out["d_series"])
    assert all(abs(d) <= eq.DELTA_MAX + 1e-12 for d in out["deltas"])


def test_time_to_band():
    times = [i * 0.1 for i in range(101)]
    d = [1.0 - 0.05 * i for i in range(101)]  # decays through 0.8
    t = eq.time_to_band(d, times, 0.8, 0.01, hold=2.0)
    # d crosses the band but keeps falling, so no 2.0-hold entry exists.
    assert t is None
    # A series that settles inside the band converges.
    d2 = [1.0 - 0.9 * (1 - math.exp(-i * 0.2)) for i in range(101)]
    t2 = eq.time_to_band(d2, times, 0.1, 0.01, hold=2.0)
    assert t2 is not None and t2 < 10.0


def test_late_stats():
    d = [0.8] * 50 + [0.9] * 50
    times = [i * 0.1 for i in range(100)]
    m, s = eq.late_stats(d, times, 5.0, 9.9)
    assert abs(m - 0.9) < 1e-12
    assert abs(s) < 1e-12


if __name__ == "__main__":
    for name, fn in sorted(list(globals().items())):
        if name.startswith("test_") and callable(fn):
            fn()
            print("PASS", name)
    print("all equilibrium tests pass")
