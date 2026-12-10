# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run wormhole-cut-membrane v0.7.0 measurements (prereg_v0.7.0.md
frozen bars). The membrane's sound: emergent tone, binaural
beat, D carrying the beat, resonant drive vs off-resonance vs
no drive. Writes results_v0.7.0.json and prints a summary.
Stdlib only. Local only -- do NOT push to GitHub.
"""
import json
import math
import random
import time

import wormhole as wh
import symmetric as sym
import junction_heat as jh
import detection as det
import bee_superposition as bee
import sound as snd

N = 48
KAPPA = 1.0
WA, WB = 0.55, 0.45
SEEDS = list(range(6))                 # scored noiseless block
DET_SEEDS = list(range(40000, 40256))  # scored detection block, S = 256
T_EQ = 100.0
OUT = "results_v0.7.0.json"
BOOT_GRID = [1, 2, 4, 8, 16, 32, 64, 128, 256]
N_BOOT = 200
BOOT_SEED = 12345


def mean(xs):
    return sum(xs) / len(xs)


def settle(om, seed, drive=None, kappa=KAPPA):
    """Noiseless equilibration to t=100, then the collective
    frequencies over [100, 200]. Returns (eq_state, fA, fB)."""
    adj = sym.build_symmetric(N, width=2, kappa=kappa)
    eq = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=seed,
                         drive=drive)
    _t, traj = snd.run_driven(adj, om, 2000, 0.05, seed=seed,
                              init=eq, stride=2000, drive=drive)
    fA, fB = snd.collective_frequencies(traj[0], traj[1], 100.0,
                                        200.0)
    return eq, fA, fB


def d_arm(adj, om, eq, inj, k, t_end=600.0):
    """Evolve from eq at t=100 to t_end (kick inj/k applied at
    t=100). Snapshots every 1.0 time unit. Returns
    (times, D series, throat series)."""
    kt = list(eq)
    for i2, k2 in zip(inj, k):
        kt[i2] += k2
    traj = [list(kt)]
    cur = list(kt)
    for st in range(1, int((t_end - 100.0) / 0.05) + 1):
        cur = snd.step_driven(cur, adj, om, 0.05,
                              100.0 + (st - 1) * 0.05)
        if st % 20 == 0:
            traj.append(list(cur))
    tser = [100.0 + i * 1.0 for i in range(len(traj))]
    dser = snd.d_series(traj)
    th = [traj[i][N] - traj[i][0] for i in range(len(traj))]
    return tser, dser, th


def peak_of(dev):
    return max(abs(d) for d in dev)


def main():
    t0 = time.time()
    adj = sym.build_symmetric(N, width=2)
    edges = bee.throat_edges(N)

    # ================= Group S: tone and beat =================
    print("== v0.7.0 Group S: tone and beat ==", flush=True)
    sdata = {}
    for kappa in (0.5, 1.0, 2.0):
        for s in SEEDS:
            om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
            mA = sum(om[:N]) / N
            mB = sum(om[N:]) / N
            _eq, fA, fB = settle(om, s, kappa=kappa)
            sdata.setdefault(s, {})[kappa] = {
                "detune": round(abs(mA - mB), 5),
                "mean_om_a": round(mA, 5),
                "mean_om_b": round(mB, 5),
                "f_a": round(fA, 5),
                "f_b": round(fB, 5),
                "shift_a": round(fA - mA, 5),
                "shift_b": round(fB - mB, 5),
                "beat": round(fA - fB, 5),
            }
        print("  kappa=%.1f beats=%s shifts=%s" %
              (kappa,
               [sdata[s][kappa]["beat"] for s in SEEDS],
               [sdata[s][kappa]["shift_a"] for s in SEEDS]),
              flush=True)
    # Undetuned control.
    undet = {}
    for s in SEEDS:
        om = snd.detuned_omegas(N, s, wA=0.5, wB=0.5)
        mA = sum(om[:N]) / N
        _eq, fA, fB = settle(om, s, kappa=1.0)
        undet[s] = {"detune": round(abs(mA - sum(om[N:]) / N), 5),
                    "shift_a": round(fA - mA, 5),
                    "beat": round(fA - fB, 5)}
    print("  undetuned shifts=%s beats=%s" %
          ([undet[s]["shift_a"] for s in SEEDS],
           [undet[s]["beat"] for s in SEEDS]), flush=True)
    # Per-seed beat (kappa=1.0) for the drive arms; pre-registered
    # contingency: beat < 0.01 -> seed excluded from beat arms.
    beat1 = {s: sdata[s][1.0]["beat"] for s in SEEDS}
    beat_seeds = [s for s in SEEDS if beat1[s] >= 0.01]
    excluded = [s for s in SEEDS if beat1[s] < 0.01]
    print("  beats(k=1.0)=%s excluded(locked)=%s" % (beat1, excluded),
          flush=True)

    # ================= Group D: D carries the beat =================
    print("== v0.7.0 Group D: D carries the beat ==", flush=True)
    ddata = {}
    for s in SEEDS:
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        eq = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=s)
        arms = {}
        for label, inj, k in (("nokick", [], []),
                              ("d0", *bee.superposed_kicks(0.0)),
                              ("dpi", *bee.superposed_kicks(math.pi))):
            tser, dser, th = d_arm(adj, om, eq, inj, k)
            arms[label] = (tser, dser, th)
        # D1 statistics on the no-kick arm over [100, 600].
        tser, dser, th = arms["nokick"]
        wpeak, _pw = snd.periodogram_peak(tser, dser, 0.01, 0.12,
                                          0.002)
        ddata[s] = {
            "d_sd": round(snd.series_sd(dser), 5),
            "d_min": round(min(dser), 5),
            "d_max": round(max(dser), 5),
            "d_range": round(max(dser) - min(dser), 5),
            "d_mean": round(mean(dser), 5),
            "periodogram_peak_w": round(wpeak, 4),
            "throat_advance_100_600": round(th[-1] - th[0], 3),
        }
        # D2: periodogram peak on the no-kick arm over [100, 400],
        # then fit all arms at that frequency over [100, 400].
        w400, _p = snd.periodogram_peak(
            [t for t in tser if t <= 400.0],
            [d for t, d in zip(tser, dser) if t <= 400.0],
            0.01, 0.12, 0.002)
        ddata[s]["d2_fit_w"] = round(w400, 4)
        phs = {}
        for label in ("nokick", "d0", "dpi"):
            tt, dd, _th = arms[label]
            win = [(t, d) for t, d in zip(tt, dd) if t <= 400.0]
            _m, _amp, ph = snd.fit_sin_cos(
                [t for t, _ in win], [d for _, d in win], w400)
            phs[label] = ph
        ddata[s]["phase_nokick"] = round(phs["nokick"], 5)
        ddata[s]["phase_d0"] = round(phs["d0"], 5)
        ddata[s]["phase_dpi"] = round(phs["dpi"], 5)
        ddata[s]["dphase_d0"] = round(abs(phs["d0"] - phs["nokick"]),
                                     5)
        ddata[s]["dphase_dpi"] = round(
            abs(phs["dpi"] - phs["nokick"]), 5)
        print("  seed %d: sd(D)=%.4f range=%.4f peak_w=%.3f "
              "dphase d0=%.4f dpi=%.4f throat_adv=%+.2f" %
              (s, ddata[s]["d_sd"], ddata[s]["d_range"],
               ddata[s]["periodogram_peak_w"], ddata[s]["dphase_d0"],
               ddata[s]["dphase_dpi"],
               ddata[s]["throat_advance_100_600"]), flush=True)
    # Undetuned control for D1: D constant.
    undet_d = {}
    for s in SEEDS:
        om = snd.detuned_omegas(N, s, wA=0.5, wB=0.5)
        eq = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=s)
        tser, dser, _th = d_arm(adj, om, eq, [], [], t_end=400.0)
        undet_d[s] = {"d_sd": round(snd.series_sd(dser), 5),
                      "d_mean": round(mean(dser), 5)}
    print("  undetuned D sd=%s mean=%s" %
          ([undet_d[s]["d_sd"] for s in SEEDS],
           [undet_d[s]["d_mean"] for s in SEEDS]), flush=True)

    # ================= Group R1: drive vs peak =================
    print("== v0.7.0 Group R1: drive vs peak ==", flush=True)
    r1 = {}
    for s in beat_seeds:
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        beat = beat1[s]
        eq0 = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=s)
        inj, k = bee.superposed_kicks(0.0)
        arms = {}
        # No-drive arm (also the E4 deviation shape).
        times, dev = snd.kick_dev_at(adj, om, eq0, 100.0, inj, k,
                                     49, dt=0.05, T=20.0, seed=s)
        arms["nodrive"] = {
            "peak": round(peak_of(dev), 5),
            "dev_2.0": round(bee.dev_at(times, dev, 2.0), 5),
            "dev_5.0": round(bee.dev_at(times, dev, 5.0), 5),
            "dev_10.0": round(bee.dev_at(times, dev, 10.0), 5),
            "dev_20.0": round(bee.dev_at(times, dev, 20.0), 5),
        }
        for fname, f, A in (("beat/2", beat / 2, 0.5),
                            ("beat", beat, 0.5),
                            ("2beat", 2 * beat, 0.5),
                            ("tone0.5", 0.5, 0.5),
                            ("beat_A1.0", beat, 1.0)):
            drv = snd.additive_drive(A, f, 100.0, chi=0.0)
            eqd = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=s,
                                  drive=drv)
            times, dev = snd.kick_dev_at(adj, om, eqd, 100.0, inj,
                                         k, 49, dt=0.05, T=20.0,
                                         seed=s, drive=drv)
            arms[fname] = {"peak": round(peak_of(dev), 5)}
        r1[s] = arms
        print("  seed %d beat=%.5f peaks: %s" %
              (s, beat,
               {kk: vv["peak"] for kk, vv in arms.items()}),
              flush=True)

    # ================= Group R2: drive vs order =================
    print("== v0.7.0 Group R2: drive vs thermal order ==", flush=True)
    r2 = {}
    for s in beat_seeds:
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        beat = beat1[s]
        arms = {}
        for label, drv in (("nodrive", None),
                           ("beat", snd.additive_drive(0.5, beat,
                                                       0.0)),
                           ("2beat", snd.additive_drive(0.5,
                                                        2 * beat,
                                                        0.0))):
            rng = random.Random(s)
            init = [rng.uniform(-math.pi, math.pi)
                    for _ in range(2 * N)]
            _t, traj = snd.run_driven(adj, om, 2000, 0.1, seed=s,
                                      init=init, drive=drv,
                                      noise_sigma=0.5, stride=10)
            tail = traj[100:]  # t in [100, 200], 1 snapshot/unit
            orders = [bee.order_of(p, edges, 0.3) for p in tail]
            arms[label] = round(mean(orders), 5)
        r2[s] = arms
        print("  seed %d orders: %s" % (s, arms), flush=True)

    # ================= Group R4: bridge modulation =================
    print("== v0.7.0 Group R4: bridge modulation vs beat ==",
          flush=True)
    r4 = {}
    for s in beat_seeds:
        om = snd.detuned_omegas(N, s, wA=WA, wB=WB)
        beat0 = beat1[s]
        arms = {"undriven": round(beat0, 5)}
        for label, mod in (
                ("mod_beat_chi0",
                 snd.bridge_drive(0.5, beat0, 0.0, chi=0.0)),
                ("mod_beat_chipi",
                 snd.bridge_drive(0.5, beat0, 0.0, chi=math.pi)),
                ("mod_2beat",
                 snd.bridge_drive(0.5, 2 * beat0, 0.0, chi=0.0))):
            _eq, fA, fB = settle(om, s, drive=mod)
            arms[label] = round(fA - fB, 5)
        r4[s] = arms
        print("  seed %d beats: %s" % (s, arms), flush=True)

    # ================= Group R3: drive vs detection =================
    print("== v0.7.0 Group R3: drive vs detection ==", flush=True)
    sites = sym.symmetric_junction_sites(N, width=2)
    noise = jh.noise_list(2 * N, sites, 0.5)
    r3 = {}
    det_excluded = []
    for label in ("nodrive", "beat", "2beat"):
        r3[label] = {"sig": [], "nul": []}
    for i, s in enumerate(DET_SEEDS):
        om = snd.detuned_omegas(N, s + 777777, wA=WA, wB=WB)
        eq_undriven, fA, fB = settle(om, s)
        beat = fA - fB
        if beat < 0.01:
            det_excluded.append(s)
            continue
        inj, k = bee.superposed_kicks(0.0)
        for label, drv in (
                ("nodrive", None),
                ("beat", snd.additive_drive(0.5, beat, 100.0,
                                            chi=0.0)),
                ("2beat", snd.additive_drive(0.5, 2 * beat, 100.0,
                                             chi=0.0))):
            # No-drive reuses the undriven equilibrated state from
            # the beat measurement (identical -- deterministic).
            if drv is None:
                eqd = eq_undriven
            else:
                eqd = snd.equilibrate(adj, om, T_EQ, dt=0.1, seed=s,
                                      drive=drv)
            pv, nv = snd.kick_dev_noisy_pair(adj, om, eqd, 100.0,
                                             inj, k, 49, dt=0.05,
                                             T=6.0, base_seed=s,
                                             drive=drv, noise=noise)
            r3[label]["sig"].append(pv)
            r3[label]["nul"].append(nv)
        if (i + 1) % 64 == 0:
            print("  ... %d/%d detection seeds" % (i + 1,
                                                   len(DET_SEEDS)),
                  flush=True)
    print("  detection excluded (locked) seeds: %s" % det_excluded,
          flush=True)
    detarms = {}
    for label in ("nodrive", "beat", "2beat"):
        sig = r3[label]["sig"]
        nul = r3[label]["nul"]
        assert all(math.isfinite(x) for x in sig + nul)
        st = det.detection_stats(sig, nul)
        dist = det.distribution_stats(sig)
        sn = st["s_needed"]
        frac_at_sn = (det.bootstrap_clear_fraction(sig, nul, sn,
                                                   N_BOOT, BOOT_SEED)
                      if (isinstance(sn, int) and sn <= 256) else None)
        frac_at_256 = det.bootstrap_clear_fraction(sig, nul, 256,
                                                   N_BOOT, BOOT_SEED)
        emp80 = det.empirical_s_needed(sig, nul, BOOT_GRID, N_BOOT,
                                       BOOT_SEED)
        detarms[label] = {
            "mean_sig": round(st["mean_sig"], 4),
            "mean_null": round(st["mean_null"], 4),
            "var_sig": round(st["var_sig"], 4),
            "var_null": round(st["var_null"], 4),
            "sd_sig": round(st["sd_sig"], 4),
            "sd_null": round(st["sd_null"], 4),
            "diff_excess": round(st["diff"], 4),
            "s_needed": sn if math.isfinite(sn) else None,
            "z_at_256": (round(st["z_at_full_s"], 4)
                         if math.isfinite(st["z_at_full_s"]) else None),
            "paired_mean": round(st["paired_mean"], 4),
            "paired_s_needed": (st["paired_s_needed"]
                                if math.isfinite(st["paired_s_needed"])
                                else None),
            "bootstrap_frac_at_s_needed": (round(frac_at_sn, 3)
                                           if frac_at_sn is not None
                                           else None),
            "bootstrap_frac_at_256": round(frac_at_256, 3),
            "bootstrap_s_needed_80": emp80,
            "dist_sig_skew": round(dist["skew"], 3),
            "dist_sig_kurtosis": round(dist["excess_kurtosis"], 3),
            "n": len(sig),
        }
        print("  %-8s diff=%+.4f sd=%.3f/%.3f S_needed=%s z256=%.2f "
              "boot@256=%.2f emp80=%s" %
              (label, detarms[label]["diff_excess"],
               detarms[label]["sd_sig"], detarms[label]["sd_null"],
               detarms[label]["s_needed"], detarms[label]["z_at_256"],
               detarms[label]["bootstrap_frac_at_256"],
               detarms[label]["bootstrap_s_needed_80"]), flush=True)

    # ================= Score against the frozen bars =================
    def mshift(kappa):
        return mean([sdata[s][kappa]["shift_a"] for s in SEEDS])

    def mbeat(kappa):
        return mean([sdata[s][kappa]["beat"] for s in SEEDS])

    def mdetune():
        return mean([sdata[s][1.0]["detune"] for s in SEEDS])

    claims = {}
    claims["S1"] = (
        -0.04 <= mshift(1.0) <= -0.015
        and mean([abs(sdata[s][1.0]["shift_a"]
                      + sdata[s][1.0]["shift_b"]) for s in SEEDS])
        <= 0.001
        and abs(mshift(0.5)) < abs(mshift(1.0)) < abs(mshift(2.0))
        and mean([abs(undet[s]["shift_a"]) for s in SEEDS]) <= 0.006)
    claims["S2"] = (
        mbeat(1.0) <= mdetune() - 0.03
        and mbeat(2.0) < mbeat(1.0) < mbeat(0.5)
        and mbeat(1.0) >= 0.02)
    claims["D1"] = (
        mean([ddata[s]["d_sd"] for s in SEEDS]) >= 0.05
        and mean([ddata[s]["d_range"] for s in SEEDS]) >= 0.20
        and 0.02 <= mean([ddata[s]["periodogram_peak_w"]
                          for s in SEEDS]) <= 0.06
        and sum(1 for s in SEEDS
                if 0.02 <= ddata[s]["periodogram_peak_w"] <= 0.06)
        >= 5
        and mean([undet_d[s]["d_sd"] for s in SEEDS]) <= 0.01)
    claims["D2"] = (
        mean([ddata[s]["dphase_d0"] for s in beat_seeds])
        >= 3 * mean([ddata[s]["dphase_dpi"] for s in beat_seeds])
        and mean([ddata[s]["dphase_d0"] for s in beat_seeds])
        >= 0.002)
    claims["R1"] = (
        mean([r1[s]["beat"]["peak"] for s in beat_seeds])
        >= 1.2 * mean([r1[s]["nodrive"]["peak"] for s in beat_seeds]))
    claims["R2"] = (
        mean([r2[s]["beat"] - r2[s]["nodrive"] for s in beat_seeds])
        >= 0.05)
    sn_nodrive = detarms["nodrive"]["s_needed"]
    sn_beat = detarms["beat"]["s_needed"]
    claims["R3"] = (sn_beat is not None and sn_nodrive is not None
                    and sn_beat <= 0.7 * sn_nodrive)
    claims["R4"] = (
        mean([r4[s]["mod_beat_chi0"] - r4[s]["undriven"]
              for s in beat_seeds])
        - mean([r4[s]["mod_2beat"] - r4[s]["undriven"]
                for s in beat_seeds])
        >= 0.005)
    n_pass = sum(1 for v in claims.values() if v)
    print("== v0.7.0 score: %d/%d claims PASS ==" % (n_pass,
                                                      len(claims)))
    for k, v in claims.items():
        print("  %s: %s" % (k, "PASS" if v else "FAIL"))

    out = {
        "version": "0.7.0",
        "claims": claims,
        "score": "%d/%d" % (n_pass, len(claims)),
        "system": {
            "n": N, "kappa": KAPPA, "w_a": WA, "w_b": WB,
            "detuning": WA - WB, "t_eq": T_EQ,
            "seeds": SEEDS, "det_seeds": DET_SEEDS,
            "beat_seeds": beat_seeds,
            "excluded_locked_seeds": excluded,
            "det_excluded_locked_seeds": det_excluded,
        },
        "group_s": sdata,
        "group_s_undetuned": undet,
        "group_d": ddata,
        "group_d_undetuned": undet_d,
        "group_r1": r1,
        "group_r2": r2,
        "group_r3": detarms,
        "group_r4": r4,
        "runtime_s": round(time.time() - t0, 1),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote", OUT)
    return out


if __name__ == "__main__":
    main()
