# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for wormhole-cut-membrane v0.7.0 (sound). Deterministic."""
import math

import pytest

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import bee_superposition as bee
import sound as snd

N = 48


def test_detuned_omegas_reproduces_wh_omegas():
    """With wA == wB == 0, detuned_omegas is wh.omegas exactly
    (same 2n draws in the same order)."""
    for seed in (0, 1, 100):
        assert snd.detuned_omegas(N, seed, 0.0, 0.0) == \
            wh.omegas(2 * N, seed, spread=0.05)


def test_detuned_omegas_ring_means():
    om = snd.detuned_omegas(N, 100, wA=0.55, wB=0.45)
    mA = sum(om[:N]) / N
    mB = sum(om[N:]) / N
    assert abs(mA - 0.55) < 0.02
    assert abs(mB - 0.45) < 0.02
    assert 0.08 < abs(mA - mB) < 0.12


def test_step_driven_no_drive_matches_wh_step():
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 7, wA=0.55, wB=0.45)
    p1 = [0.0] * (2 * N)
    p2 = [0.0] * (2 * N)
    for st in range(10):
        p1 = wh.step(p1, adj, om, 0.05)
        p2 = snd.step_driven(p2, adj, om, 0.05, st * 0.05, drive=None)
    assert max(abs(a - b) for a, b in zip(p1, p2)) < 1e-12


def test_drive_value_and_constructors():
    d = snd.additive_drive(0.5, 0.04, 100.0, chi=0.0)
    assert snd.drive_value(d, 100.0) == pytest.approx(0.0)
    assert snd.drive_value(d, 100.0 + math.pi / (2 * 0.04)) == \
        pytest.approx(1.0)
    b = snd.bridge_drive(0.5, 0.04, 0.0, chi=0.0)
    assert b["kind"] == "bridge"
    assert b["edges"] == {(0, 48), (2, 50)}
    assert snd.drive_value(b, 0.0) == pytest.approx(0.0)


def test_zero_amp_drive_is_plain_step():
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 7, wA=0.55, wB=0.45)
    p0 = [0.1 * i / (2 * N) for i in range(2 * N)]
    a = snd.step_driven(p0, adj, om, 0.05, 3.0,
                        drive=snd.additive_drive(0.0, 0.04, 0.0))
    b = snd.step_driven(p0, adj, om, 0.05, 3.0,
                        drive=snd.bridge_drive(0.0, 0.04, 0.0))
    c = wh.step(p0, adj, om, 0.05)
    assert max(abs(x - y) for x, y in zip(a, c)) < 1e-12
    assert max(abs(x - y) for x, y in zip(b, c)) < 1e-12


def test_fit_sin_cos_recovers_known_signal():
    times = [i * 0.5 for i in range(200)]
    ys = [0.3 + 0.4 * math.cos(0.5 * t - 1.2) for t in times]
    m, amp, ph = snd.fit_sin_cos(times, ys, 0.5)
    assert m == pytest.approx(0.3, abs=1e-9)
    assert amp == pytest.approx(0.4, abs=1e-9)
    assert ph == pytest.approx(1.2, abs=1e-9)


def test_periodogram_peak_recovers_known_frequency():
    times = [i * 1.0 for i in range(500)]
    ys = [0.2 * math.cos(0.04 * t) + 0.05 * math.cos(0.11 * t + 1.0)
          for t in times]
    w, _p = snd.periodogram_peak(times, ys, 0.01, 0.12, 0.002)
    assert abs(w - 0.04) <= 0.002


def test_undetuned_tone_is_mean_omega_and_d_constant():
    """Undetuned control: collective frequency = mean omega
    (bridge terms average to zero), D constant ~0.91."""
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 100, wA=0.5, wB=0.5)
    mA = sum(om[:N]) / N
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=100)
    _t, traj = snd.run_driven(adj, om, 2000, 0.05, seed=100,
                              init=eq, stride=2000)
    fA, fB = snd.collective_frequencies(traj[0], traj[1], 100.0, 200.0)
    assert abs(fA - mA) < 0.002
    _t, traj2 = snd.run_driven(adj, om, 2000, 0.05, seed=100,
                               init=eq, stride=20)
    dser = snd.d_series(traj2)
    assert sum(dser) / len(dser) > 0.9
    assert snd.series_sd(dser) < 0.01


def test_kick_dev_at_replicates_v060_peak():
    """Undetuned d0 kick through kick_dev_at reproduces v0.6.0's
    peak 0.14264 (the detuned code path in the undetuned limit)."""
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 100, wA=0.5, wB=0.5)
    inj, k = bee.superposed_kicks(0.0)
    times, dev = snd.kick_dev_at(adj, om, [0.0] * (2 * N), 0.0,
                                 inj, k, 49, dt=0.05, T=20.0,
                                 seed=100)
    assert max(abs(d) for d in dev) == pytest.approx(0.14264,
                                                     abs=0.001)


def test_kick_dev_at_no_kick_is_zero():
    adj = sym.build_symmetric(N, width=2)
    om = snd.detuned_omegas(N, 100, wA=0.55, wB=0.45)
    eq = snd.equilibrate(adj, om, 100.0, dt=0.1, seed=100)
    times, dev = snd.kick_dev_at(adj, om, eq, 100.0, [], [], 49,
                                 dt=0.05, T=20.0, seed=100)
    assert all(d == 0.0 for d in dev)


def test_kick_dev_noisy_pair_signal_positive_null_small():
    """Undetuned d0 kick, junction noise 0.5: the signal plateau
    mean is positive and above the null mean (8 seeds)."""
    adj = sym.build_symmetric(N, width=2)
    sites = sym.symmetric_junction_sites(N, width=2)
    noise = jh.noise_list(2 * N, sites, 0.5)
    inj, k = bee.superposed_kicks(0.0)
    sigs, nuls = [], []
    for s in range(41000, 41008):
        om = snd.detuned_omegas(N, s + 777777, wA=0.5, wB=0.5)
        pv, nv = snd.kick_dev_noisy_pair(adj, om, [0.0] * (2 * N),
                                         0.0, inj, k, 49, dt=0.05,
                                         T=6.0, base_seed=s,
                                         noise=noise)
        sigs.append(pv)
        nuls.append(nv)
    ms = sum(sigs) / len(sigs)
    mn = sum(nuls) / len(nuls)
    assert ms > 0.05
    assert ms - mn > 0.05
