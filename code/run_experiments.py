#!/usr/bin/env python3
"""Runs every computation in the paper and writes results/*.json (+ .npz arrays for figures).

    python run_experiments.py STAGE [STAGE ...]      stages: baseline kmc detect dev freeze test orient topo readout

The independent test (stage `test`) reads results/frozen_settings.json, written by stage `freeze` from the development
results only, and refuses to run a second time (results/test_results.json present), so the independent generators are
evaluated once with settings fixed beforehand.
"""
import json
import os
import sys
import time

import numpy as np
from scipy import stats

import cd_core as C

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
os.makedirs(RES, exist_ok=True)


def dump(name, obj):
    with open(os.path.join(RES, name), "w") as f:
        json.dump(obj, f, indent=1)
    print("wrote", name)


def load(name):
    with open(os.path.join(RES, name)) as f:
        return json.load(f)


def ensemble_spectrum(gen, nrep, seed):
    rng = np.random.default_rng(seed)
    return np.mean([C.spectrum(C.E_A * gen(rng)) for _ in range(nrep)], axis=0)


# ===================================================================================================== baseline
def stage_baseline():
    """Independent-site equilibrium baseline and permutation invariance (numbers quoted in Sec. II)."""
    out = {"kT_meV": C.KT * 1e3}
    out["ee_uniform"] = {f"{d} meV": round(float(np.tanh(d / 1e3 / C.C2)), 4) for d in (10, 20, 30)}
    z, w = np.polynomial.hermite_e.hermegauss(80)

    def ee_g(m, s):
        return float(np.sum(w * np.tanh((m + s * z) / C.C2)) / np.sqrt(2 * np.pi))
    out["ee_gauss_20meV"] = {f"sigma={s} meV": round(ee_g(0.020, s / 1e3), 4) for s in (0, 4, 8, 12, 16)}
    a = 0.020 / C.C2
    out["second_order_20meV_sigma16"] = round(float(np.tanh(a) - (0.016 / C.C2) ** 2 / np.cosh(a) ** 2 * np.tanh(a)), 4)
    # identical multiset, three arrangements: global mean and Betti numbers of the selective set
    rng = np.random.default_rng(101)
    maps = {"islands_xi4": C.islands(4, 0.25, rng), "dispersed": C.islands(0, 0.25, rng), "network_xi4": C.network(4, 0.25, rng)}
    arr = {}
    for k, c in maps.items():
        P = C.persistence_superlevel(C.E_A * c)
        arr[k] = {"n_selective": int(c.sum()), "mean_e": round(float(C.E_A * c.mean()), 6),
                  "beta0": int(len(P[0]) + 1), "beta1": int(len(P[1])), "corr_length": round(C.corr_length(c), 2)}
    out["arrangements"] = arr
    np.savez_compressed(os.path.join(RES, "fig1_maps.npz"), **maps)
    # ensemble spectra for Fig. 1
    spec = {}
    for xi in (0, 1, 2, 4, 8):
        S = ensemble_spectrum(lambda r: C.islands(xi, 0.25, r), 16, 200 + xi)
        kc, Sr = C.radial(S)
        spec[f"islands_xi{xi}"] = Sr.tolist()
    S = ensemble_spectrum(lambda r: C.network(4, 0.25, r), 16, 299)
    spec["network_xi4"] = C.radial(S)[1].tolist()
    spec["k"] = kc.tolist()
    spec["variance_e"] = round(float(C.E_A ** 2 * 0.25 * 0.75), 6)
    out["spectra"] = spec
    # measured correlation lengths of the island generator
    rng = np.random.default_rng(7)
    out["corr_length_islands"] = {f"xi={xi}": round(float(np.mean([C.corr_length(C.islands(xi, 0.25, rng)) for _ in range(8)])), 2)
                                  for xi in (0, 1, 2, 4, 8)}
    dump("baseline.json", out)


# ===================================================================================================== kmc
def stage_kmc():
    """Kinetic Monte Carlo validation of the transport transfer functions (Fig. 2)."""
    rng = np.random.default_rng(2026)
    e = C.E_A * C.islands(4, 0.25, rng)
    out = {"L": C.L, "phi": 0.25, "xi": 4, "e_a": C.E_A, "population": {}, "endpoint_fixed": {}}
    arrays = {"e": e}
    for ell in (1, 2, 4):
        t0 = time.time()
        reps = [C.kmc_population(e, ell, 200_000, 4000, rng)[0] for _ in range(2)]
        ee = 0.5 * (reps[0] + reps[1])
        th = C.apply(e, C.H_exp(ell))
        noise = float(np.sqrt(np.mean((reps[0] - reps[1]) ** 2)) / 2)       # s.d. of the mean of two replicates
        rms = float(np.sqrt(np.mean((ee - th) ** 2)))
        # transfer function measured from the KMC map
        E = np.fft.fft2(e - e.mean()); M = np.fft.fft2(ee - ee.mean())
        kc, num = C.radial(np.real(M * np.conj(E)))
        _, den = C.radial(np.abs(E) ** 2)
        _, Hth = C.radial(C.H_exp(ell))
        out["population"][str(ell)] = {"rms_vs_theory": round(rms, 5), "sampling_noise_rms": round(noise, 5),
                                       "excess_rms": round(float(np.sqrt(max(rms ** 2 - noise ** 2, 0))), 5),
                                       "R2": round(C.corr2(ee, th), 5), "sd_theory_map": round(float(th.std()), 4),
                                       "mean_kmc": round(float(ee.mean()), 5), "mean_e": round(float(e.mean()), 5),
                                       "k": kc.tolist(), "H_kmc": (num / den).tolist(), "H_theory": Hth.tolist(),
                                       "K0": round(C.kernel_center(C.H_exp(ell)), 4), "seconds": round(time.time() - t0, 1)}
        arrays[f"pop{ell}"] = ee
        arrays[f"th{ell}"] = th
        print("kmc pop", ell, out["population"][str(ell)]["rms_vs_theory"], noise)
    ell = 2
    t0 = time.time()
    reps = [C.kmc_endpoint_fixed(e, ell, 30_000_000, rng)[0] for _ in range(2)]
    ee = 0.5 * (reps[0] + reps[1])
    th = C.apply(e, C.H_fixed(ell))
    noise = float(np.sqrt(np.mean((reps[0] - reps[1]) ** 2)) / 2)
    rms = float(np.sqrt(np.mean((ee - th) ** 2)))
    E = np.fft.fft2(e - e.mean()); M = np.fft.fft2(ee - ee.mean())
    kc, num = C.radial(np.real(M * np.conj(E)))
    _, den = C.radial(np.abs(E) ** 2)
    out["endpoint_fixed"][str(ell)] = {"rms_vs_theory": round(rms, 5), "sampling_noise_rms": round(noise, 5),
                                       "excess_rms": round(float(np.sqrt(max(rms ** 2 - noise ** 2, 0))), 5),
                                       "R2": round(C.corr2(ee, th), 5), "k": kc.tolist(), "H_kmc": (num / den).tolist(),
                                       "H_theory": C.radial(C.H_fixed(ell))[1].tolist(), "seconds": round(time.time() - t0, 1)}
    arrays["fix2"] = ee
    # contrast survival for the two kernel shapes at equal mean-square displacement
    ells = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12]
    surv = {}
    rng = np.random.default_rng(31)
    for xi in (0, 2, 4, 8):
        fe, fg = np.zeros((8, len(ells))), np.zeros((8, len(ells)))
        for r in range(8):
            c = C.E_A * C.islands(xi, 0.25, rng)
            for j, l in enumerate(ells):
                fe[r, j] = (C.apply(c, C.H_exp(l)) >= 0.20).mean()
                fg[r, j] = (C.apply(c, C.H_gauss(np.sqrt(2) * l)) >= 0.20).mean()
        surv[str(xi)] = {"exp": fe.mean(0).round(4).tolist(), "gauss": fg.mean(0).round(4).tolist()}
    out["survival"] = {"ells": ells, "e_star": 0.20, "curves": surv}
    # kernel radial profiles
    kern_e = np.real(np.fft.ifft2(C.H_exp(2))); kern_g = np.real(np.fft.ifft2(C.H_gauss(2 * np.sqrt(2))))
    r = np.arange(0, 20)
    out["kernel_profiles"] = {"r": r.tolist(), "exp_ell2": [float(kern_e[i, 0]) for i in r], "gauss_msd_matched": [float(kern_g[i, 0]) for i in r]}
    np.savez_compressed(os.path.join(RES, "kmc_maps.npz"), **arrays)
    dump("kmc.json", out)


# ===================================================================================================== detect
def stage_detect():
    """Linear recoverability, information bound and their validation (Fig. 3)."""
    out = {}
    specs = {xi: ensemble_spectrum(lambda r: C.islands(xi, 0.25, r), 32, 400 + xi) for xi in (0, 1, 2, 4, 8)}
    np.savez_compressed(os.path.join(RES, "spectra_islands.npz"), **{f"xi{k}": v for k, v in specs.items()})
    gam = 2.0
    sig2 = (C.E_A / gam) ** 2
    grid = np.linspace(0, 16, 65)
    maps = {}
    for xi in (2, 4, 8):
        M = np.array([[C.rho2_wiener(specs[xi], C.H_exp(l) * C.H_gauss(s), sig2) for s in grid] for l in grid])
        maps[f"xi{xi}"] = M
    np.savez_compressed(os.path.join(RES, "rho2_maps.npz"), grid=grid, **maps)
    out["rho2_grid"] = {"gamma": gam, "grid": grid.tolist()}
    out["rho2_examples"] = {f"xi{xi}": {"ell0_s0": round(float(maps[f'xi{xi}'][0, 0]), 4)} for xi in (2, 4, 8)}
    # information bound vs blur
    blur = np.linspace(0, 8, 33)
    info = {}
    for xi in (0, 1, 2, 4, 8):
        info[str(xi)] = [round(C.info_bits(specs[xi], C.H_gauss(s), sig2), 5) for s in blur]
    out["info_bits"] = {"gamma": gam, "blur": blur.tolist(), "curves": info}
    out["info_entropy_ceiling_bits"] = round(float(stats.entropy([0.25, 0.75], base=2)), 4)
    # validation: theory vs simulation, random conditions
    rng = np.random.default_rng(55)
    val = []
    for i in range(60):
        xi = int(rng.choice([0, 1, 2, 4, 8])); ell = float(rng.uniform(0, 4)); s = float(rng.uniform(0, 4)); g = float(rng.uniform(0.5, 4))
        H = C.H_exp(ell) * C.H_gauss(s); sg2 = (C.E_A / g) ** 2
        c = C.E_A * C.islands(xi, 0.25, rng)
        m = C.apply(c, H) + np.sqrt(sg2) * rng.standard_normal(c.shape)
        W = C.wiener(specs[xi], H, sg2)
        val.append({"xi": xi, "ell": ell, "s_M": s, "gamma": g,
                    "rho2_theory": C.rho2_wiener(specs[xi], H, sg2), "rho2_sim": C.corr2(C.apply(m, W), c),
                    "raw_theory": C.corr2_theory(specs[xi], H, sg2, np.ones_like(H)), "raw_sim": C.corr2(m, c)})
    d = np.array([[v["rho2_theory"], v["rho2_sim"], v["raw_theory"], v["raw_sim"]] for v in val])
    out["validation"] = {"n": len(val), "points": val,
                         "max_abs_err_wiener": round(float(np.max(np.abs(d[:, 0] - d[:, 1]))), 4),
                         "mean_abs_err_wiener": round(float(np.mean(np.abs(d[:, 0] - d[:, 1]))), 4),
                         "max_abs_err_raw": round(float(np.max(np.abs(d[:, 2] - d[:, 3]))), 4)}
    # scaling collapse: rho2 = 0.5 contour in (ell/xi_c, s/xi_c) with measured correlation lengths
    dump("detect.json", out)


# ===================================================================================================== dev
SC_GRID = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0]


def evaluate(c, m, mrep, sig2_true, S_true, H, settings):
    """All scorers on one measured map. Returns dict method -> (AP, corr2)."""
    res = {}
    res["raw"] = m
    for s in SC_GRID[1:]:
        res[f"gauss{s}"] = C.apply(m, C.H_gauss(s))
    res["box3"] = C.apply(m, C.F_BOX3)
    sig2_hat = float(np.var(m - mrep) / 2)
    res["bilateral"] = C.bilateral(m, settings["bilateral_sig_r"], settings["bilateral_sig_v_over_noise"] * np.sqrt(sig2_hat))
    res["wiener_plugin"] = C.plugin_wiener(m, mrep, settings["periodogram_smooth_bins"])[0]
    sel, s_sel, _ = C.rule_gauss(m, mrep, settings["periodogram_smooth_bins"], np.array(SC_GRID))
    res["spectral_rule"] = sel
    if S_true is not None:
        res["wiener_oracle"] = C.apply(m, C.wiener(S_true, H, sig2_true))
    return {k: (C.ap(c, v), C.corr2(c, v)) for k, v in res.items()}, s_sel


DEV_SETTINGS = {"bilateral_sig_r": 1.5, "bilateral_sig_v_over_noise": 2.0, "periodogram_smooth_bins": 2.0,
                "spectral_rule_grid": SC_GRID, "fixed_box": "3x3", "fixed_gauss_s": 1.0}


def stage_dev():
    """Development family (thresholded Gaussian fields): smoothing crossover and the spectral rule (Fig. 4a-c)."""
    rng = np.random.default_rng(777)
    specs = {}
    rows = []
    t0 = time.time()
    for phi in (0.05, 0.25):
        for xi in (0, 1, 2, 4, 8):
            S = ensemble_spectrum(lambda r: C.islands(xi, phi, r), 24, int(1000 * phi) + xi)
            specs[(phi, xi)] = S
            for gam in (0.5, 1.0, 2.0, 4.0):
                sig2 = (C.E_A / gam) ** 2
                for ell in (0.0, 1.0, 3.0):
                    for sM in (0.0, 1.5):
                        H = C.H_exp(ell) * C.H_gauss(sM)
                        th = {f"gauss{s}": C.corr2_theory(S, H, sig2, C.H_gauss(s)) for s in SC_GRID[1:]}
                        th["raw"] = C.corr2_theory(S, H, sig2, np.ones_like(H))
                        th["box3"] = C.corr2_theory(S, H, sig2, C.F_BOX3)
                        th["wiener_oracle"] = C.rho2_wiener(S, H, sig2)
                        for rep in range(6):
                            c = C.islands(xi, phi, rng)
                            y = C.apply(C.E_A * c, H)
                            sd = np.sqrt(sig2)
                            m = y + sd * rng.standard_normal(c.shape)
                            mrep = y + sd * rng.standard_normal(c.shape)
                            r, s_sel = evaluate(c, m, mrep, sig2, S, H, DEV_SETTINGS)
                            rows.append({"phi": phi, "xi": xi, "gamma": gam, "ell": ell, "s_M": sM, "rep": rep,
                                         "ap": {k: v[0] for k, v in r.items()}, "c2": {k: v[1] for k, v in r.items()},
                                         "theory_c2": th, "rule_s": float(s_sel)})
        print("dev phi", phi, "done", round(time.time() - t0))
    dump("dev_results.json", {"settings": DEV_SETTINGS, "rows": rows})


def stage_freeze():
    """Freeze the settings from the development results only, before the independent generators are run."""
    dev = load("dev_results.json")
    rows = dev["rows"]
    meth = list(rows[0]["ap"].keys())
    mean_ap = {k: round(float(np.mean([r["ap"][k] for r in rows])), 4) for k in meth}
    frozen = dict(DEV_SETTINGS)
    frozen["methods_evaluated"] = ["raw", "box3", "gauss1.0", "bilateral", "wiener_plugin", "spectral_rule"]
    frozen["primary_comparison"] = "spectral_rule vs raw and vs fixed smoothing (box3, gauss1.0)"
    frozen["dev_mean_ap"] = mean_ap
    frozen["frozen_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    if os.path.exists(os.path.join(RES, "frozen_settings.json")):
        raise SystemExit("frozen_settings.json exists; not overwritten")
    dump("frozen_settings.json", frozen)


# ===================================================================================================== test
def stage_test():
    if os.path.exists(os.path.join(RES, "test_results.json")):
        raise SystemExit("test already run once; results kept")
    fz = load("frozen_settings.json")
    settings = {k: fz[k] for k in DEV_SETTINGS}
    fams = {"steps_uniform_w8": lambda r: C.step_lines(8, 1, r),
            "steps_bunched3_w8": lambda r: C.step_lines(8, 3, r),
            "voronoi_1024": lambda r: C.voronoi_grains(1024, 0.25, r),
            "voronoi_128": lambda r: C.voronoi_grains(128, 0.25, r),
            "ising_4sweeps": lambda r: C.ising_domains(4, r),
            "ising_64sweeps": lambda r: C.ising_domains(64, r)}
    rng = np.random.default_rng(424242)
    rows = []
    t0 = time.time()
    for name, gen in fams.items():
        for gam in (0.5, 1.0, 2.0):
            sig2 = (C.E_A / gam) ** 2
            for ell in (0.0, 1.0, 3.0):
                for sM in (0.0, 1.5):
                    H = C.H_exp(ell) * C.H_gauss(sM)
                    for rep in range(5):
                        c = gen(rng)
                        y = C.apply(C.E_A * c, H)
                        sd = np.sqrt(sig2)
                        m = y + sd * rng.standard_normal(c.shape)
                        mrep = y + sd * rng.standard_normal(c.shape)
                        r, s_sel = evaluate(c, m, mrep, sig2, None, H, settings)
                        rows.append({"family": name, "phi": float(c.mean()), "gamma": gam, "ell": ell, "s_M": sM, "rep": rep,
                                     "ap": {k: v[0] for k, v in r.items()}, "c2": {k: v[1] for k, v in r.items()},
                                     "rule_s": float(s_sel)})
        print("test", name, round(time.time() - t0))
    dump("test_results.json", {"frozen": fz, "rows": rows})


# ===================================================================================================== orient
def stage_orient():
    """Orientational order, handedness and winding-number defects in synthetic molecular-resolution maps (Fig. 5)."""
    out = {}
    p = 2                                   # axial (head-tail symmetric) molecules: psi = 2 theta
    th0 = np.deg2rad(15.0)                  # mirror domains rotated by +-15 deg from a substrate axis
    rng = np.random.default_rng(909)
    n = 160
    # (i) interior and boundary resultant length versus libration noise: theory vs simulation
    sig_list = np.deg2rad([0, 5, 10, 15, 20, 25, 30, 40])
    sim_in, sim_bd = [], []
    for sg in sig_list:
        th = rng.normal(0, sg, 200000)
        sim_in.append(float(np.abs(np.mean(np.exp(1j * p * (th0 + th))))))
        half = np.concatenate([th0 + th[:100000], -th0 + th[100000:]])
        sim_bd.append(float(np.abs(np.mean(np.exp(1j * p * half)))))
    out["R_vs_noise"] = {"sigma_deg": np.rad2deg(sig_list).tolist(), "interior_sim": sim_in, "boundary_sim": sim_bd,
                         "interior_theory": np.exp(-p ** 2 * sig_list ** 2 / 2).tolist(),
                         "boundary_theory": (np.abs(np.cos(p * th0)) * np.exp(-p ** 2 * sig_list ** 2 / 2)).tolist(),
                         "info_interior_nats": C.order_information(np.exp(-p ** 2 * sig_list ** 2 / 2)).tolist(),
                         "info_boundary_nats": C.order_information(np.abs(np.cos(p * th0)) * np.exp(-p ** 2 * sig_list ** 2 / 2)).tolist()}
    # (ii) handedness classification accuracy vs averaging window, for several domain sizes
    sg = np.deg2rad(20.0)
    rads = [0, 1, 2, 3, 4, 6, 8]
    acc = {}
    for xi in (2, 4, 8, 16):
        a = np.zeros((6, len(rads)))
        for r in range(6):
            s = C.signed_domains(xi, rng, n)
            theta = s * th0 + rng.normal(0, sg, s.shape)
            z = np.exp(1j * p * theta)
            for j, rad in enumerate(rads):
                zb = C.local_mean(z, rad)
                a[r, j] = np.mean(np.sign(zb.imag) == s)
        acc[str(xi)] = a.mean(0).round(4).tolist()
    out["handedness_accuracy"] = {"sigma_deg": 20, "theta0_deg": 15, "radii": rads, "curves": acc,
                                  "single_molecule_theory": float(1 - __import__("scipy").stats.norm.cdf(-th0 / sg))}
    # (iii) planted disclinations: winding numbers on raw and coarse-grained director fields
    xi = 8
    s = C.signed_domains(xi, rng, n)
    gx, gy = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    defects = [(50, 50, 0.5), (50, 110, -0.5), (110, 50, -0.5), (110, 110, 0.5), (80, 30, 0.5), (80, 130, -0.5)]
    theta_def = np.zeros((n, n))
    for x0, y0, q in defects:
        theta_def += q * np.arctan2(gy - y0 + 0.5, gx - x0 + 0.5)
    planted = np.zeros((n - 1, n - 1), dtype=bool)
    for x0, y0, q in defects:
        planted[x0 - 1, y0 - 1] = True
    res = {}
    keep = {}
    for sgd in (10, 20, 30):
        sgr = np.deg2rad(sgd)
        theta = theta_def + s * th0 + rng.normal(0, sgr, (n, n))
        z = np.exp(1j * p * theta)
        row = {}
        for rad in (0, 1, 2, 3, 4, 6, 8, 12, 16, 24):
            zb = C.local_mean(z, rad)
            w = C.plaquette_winding(np.angle(zb))
            inner = np.zeros_like(w, dtype=bool); inner[8:-8, 8:-8] = True
            hb = rad + 4                     # search box grows with the coarse-graining radius
            found = 0
            near = np.zeros_like(w, dtype=bool)
            for x0, y0, q in defects:
                box = w[max(x0 - 1 - hb, 0):x0 + hb, max(y0 - 1 - hb, 0):y0 + hb]
                found += int(box.sum() == int(np.sign(q)))       # net enclosed charge equals the planted charge
                near[max(x0 - 1 - hb, 0):x0 + hb, max(y0 - 1 - hb, 0):y0 + hb] = True
            spurious = int(np.sum((w != 0) & inner & ~near))
            R = np.abs(zb)
            # domain-wall sites: neighbours of opposite handedness, away from defect cores
            wall = (s != np.roll(s, 1, 0)) | (s != np.roll(s, 1, 1))
            row[str(rad)] = {"planted_found": found, "planted_total": len(defects), "spurious_defects": spurious,
                             "mean_R_interior": round(float(R[8:-8, 8:-8][~wall[8:-8, 8:-8]].mean()), 4),
                             "mean_R_wall": round(float(R[8:-8, 8:-8][wall[8:-8, 8:-8]].mean()), 4),
                             "winding_on_walls": int(np.sum((w != 0) & wall[:-1, :-1] & inner & ~near))}
            if sgd == 20 and rad in (0, 2):
                keep[f"R{rad}"] = R; keep[f"w{rad}"] = w
        res[str(sgd)] = row
        if sgd == 20:
            keep["theta"] = theta; keep["s"] = s
    out["defects"] = {"xi": xi, "defects": defects, "results": res}
    np.savez_compressed(os.path.join(RES, "orient_maps.npz"), **keep)
    dump("orient.json", out)


# ===================================================================================================== topo
def stage_topo():
    """Persistent homology of intrinsic and measured maps; stability bound; topology vs linear recoverability (Fig. 6)."""
    rng = np.random.default_rng(1234)
    out = {}
    geoms = {"islands": lambda r: C.islands(4, 0.25, r), "network": lambda r: C.network(4, 0.25, r),
             "dispersed": lambda r: C.islands(0, 0.25, r)}
    specs = {g: ensemble_spectrum(f, 24, 600 + i) for i, (g, f) in enumerate(geoms.items())}
    # (a) Betti curves of the measured field for one example of each geometry
    alphas = np.linspace(0.0, C.E_A, 41)
    ex = {}
    for g, f in geoms.items():
        c = f(rng)
        e = C.E_A * c
        P = C.persistence_superlevel(e)
        H = C.H_exp(1.0) * C.H_gauss(1.0)
        m = C.apply(e, H) + (C.E_A / 4) * rng.standard_normal(e.shape)
        b0, b1 = C.betti_curves(m, alphas)
        est = C.apply(m, C.wiener(specs[g], H, (C.E_A / 4) ** 2))
        A = np.vstack([est.ravel(), np.ones(est.size)]).T
        cf = np.linalg.lstsq(A, e.ravel(), rcond=None)[0]
        w0, w1 = C.betti_curves(cf[0] * est + cf[1], alphas)
        ex[g] = {"beta0_intrinsic": int(len(P[0]) + 1), "beta1_intrinsic": int(len(P[1])),
                 "beta0_measured": b0.tolist(), "beta1_measured": b1.tolist(),
                 "beta0_wiener": w0.tolist(), "beta1_wiener": w1.tolist(),
                 "rho2_wiener": C.rho2_wiener(specs[g], H, (C.E_A / 4) ** 2)}
    out["betti_example"] = {"alphas": alphas.tolist(), "ell": 1.0, "s_M": 1.0, "gamma": 4.0, "geoms": ex}
    # (b) survival of components and loops, stability bound, and (c) relation to linear recoverability
    rows = []
    for g, f in geoms.items():
        for ell in (0.0, 0.5, 1.0, 2.0, 3.0):
            for sM in (0.0, 1.0, 2.0):
                for gam in (2.0, 4.0, 8.0):
                    H = C.H_exp(ell) * C.H_gauss(sM)
                    sig2 = (C.E_A / gam) ** 2
                    for rep in range(3):
                        c = f(rng)
                        e = C.E_A * c
                        Pi = C.persistence_superlevel(e)
                        y = C.apply(e, H)
                        m = y + np.sqrt(sig2) * rng.standard_normal(e.shape)
                        W = C.wiener(specs[g], H, sig2)
                        est = C.apply(m, W)
                        # best affine match of the estimate to the intrinsic map (oracle; used only to test the bound)
                        A = np.vstack([est.ravel(), np.ones(est.size)]).T
                        coef = np.linalg.lstsq(A, e.ravel(), rcond=None)[0]
                        est_a = coef[0] * est + coef[1]
                        Po = C.persistence_superlevel(est_a)
                        db0 = C.bottleneck(Pi[0], Po[0]); db1 = C.bottleneck(Pi[1], Po[1])
                        eps = float(np.max(np.abs(est_a - e)))
                        # analytic worst-case bound for the noise-free blurred field: e_a (1 - K(0))
                        eps_blur_bound = C.E_A * (1 - C.kernel_center(H))
                        thr = C.E_A / 2
                        n_i0 = len(Pi[0]) + 1; n_i1 = len(Pi[1])
                        n_o0 = int(np.sum((Po[0][:, 0] - Po[0][:, 1]) > thr)) + 1
                        n_o1 = int(np.sum((Po[1][:, 0] - Po[1][:, 1]) > thr))
                        rows.append({"geom": g, "ell": ell, "s_M": sM, "gamma": gam, "rep": rep,
                                     "rho2": C.rho2_wiener(specs[g], H, sig2), "c2_sim": C.corr2(est, e),
                                     "db0": db0, "db1": db1, "sup_err": eps, "eps_blur_bound": eps_blur_bound,
                                     "bound_holds0": bool(db0 <= eps + 1e-9), "bound_holds1": bool(db1 <= eps + 1e-9),
                                     "n_int0": n_i0, "n_int1": n_i1, "n_obs0": n_o0, "n_obs1": n_o1})
        print("topo", g)
    out["rows"] = rows
    dump("topo.json", out)


# ===================================================================================================== readout
def stage_readout():
    """Recovered output with nonlinear or co-located steps under the screened-Poisson kernel (Sec. III E)."""
    rng = np.random.default_rng(23)
    E_C, NH, KAP = 0.30, 4, 6.0

    def g_sig(e):
        a = np.abs(e) ** NH
        return np.sign(e) * a / (a + E_C ** NH)

    def g_sat(e):
        return np.tanh(KAP * e) / np.tanh(KAP * C.E_A)
    ells = [0, 1, 2, 4, 8, 16]
    res = {}
    for name, xi in (("dispersed", 0), ("islands_xi4", 4)):
        v = np.zeros((4, 8, len(ells)))
        for r in range(8):
            c = C.islands(xi, 0.25, rng)
            e = C.E_A * c
            for j, l in enumerate(ells):
                em = C.apply(e, C.H_exp(l))
                v[0, r, j] = em.mean()
                v[1, r, j] = (c * em).sum() / c.sum()
                v[2, r, j] = g_sig(em).mean()
                v[3, r, j] = g_sat(em).mean()
        res[name] = {k: v[i].mean(0).round(4).tolist() for i, k in enumerate(["uniform_linear", "colocated", "threshold", "saturating"])}
    dump("readout.json", {"ells": ells, "results": res, "e_c": E_C, "n_hill": NH, "kappa": KAP})


if __name__ == "__main__":
    for st in sys.argv[1:]:
        t = time.time()
        globals()["stage_" + st]()
        print(st, "finished in", round(time.time() - t, 1), "s")
