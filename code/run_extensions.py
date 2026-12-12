#!/usr/bin/env python3
"""Extension stages added in v1.1 (results/ext_*.json). The v1.0 stages and the frozen test are untouched.

    python run_extensions.py STAGE [STAGE ...]   stages: aniso ribbons au110 spectro topomatch noise racemic psf templates

aniso      anisotropic transport: KMC vs the anisotropic transfer function
ribbons    ribbon detectability Q1, minimum detectable period, matched-energy geometries under anisotropy
au110      literature-anchored case study: cysteine on Au(110)-(1x2) (geometry from the literature, barriers swept)
spectro    spectroscopic forward model: spectral identifiability and enhancement hotspots
topomatch  spatial matching of topological features (component precision/recall), persistence-threshold sensitivity
noise      post hoc robustness of the frozen scorers to correlated, signal-dependent and drift noise
racemic    sign of a nonlinear global output on racemic surfaces (mirror-symmetric vs islands-vs-dispersed)
psf        (v1.2) enhancement hotspots under finite instrument resolution: the probe blurs G*c_L and G*c_D before
           unmixing, so the ratio becomes an enhancement-weighted local average
templates  (v1.2) false chirality from imperfect spectral templates: identical true spectra analysed with split
           templates, plus a global peak offset, a spatially varying peak shift or a sloped background
"""
import json
import os
import sys
import time

import numpy as np
from scipy import ndimage

import cd_core as C
import cd_ext as X
import run_experiments as RE

RES = RE.RES


def dump(name, obj):
    with open(os.path.join(RES, name), "w") as f:
        json.dump(obj, f, indent=1)
    print("wrote", name)


def axis_transfer(est, e, axis):
    """Transfer function along one axis from the projections (mean over the other axis): modes with kx = 0 (axis=1)
    or ky = 0 (axis=0). Only modes carrying at least 1% of the projected power are returned."""
    a = est.mean(axis=1 - axis); b = e.mean(axis=1 - axis)
    A = np.fft.fft(a - a.mean()); B = np.fft.fft(b - b.mean())
    k = 2 * np.pi * np.fft.fftfreq(a.size)
    pw = np.abs(B) ** 2
    m = (k > 0) & (pw > 0.01 * pw.max())
    return k[m].tolist(), (np.real(A[m] * np.conj(B[m])) / pw[m]).tolist()


# ===================================================================================================== aniso
def stage_aniso():
    rng = np.random.default_rng(7101)
    lx, ly = 3.0, 1.0
    c = C.islands(4, 0.25, rng)
    e = C.E_A * c
    th = C.apply(e, X.H_aniso(lx, ly))
    reps = []
    t0 = time.time()
    for r in range(2):
        ee, _ = X.kmc_aniso(e, lx, ly, 200_000, 4000, rng)
        reps.append(ee)
    ee = 0.5 * (reps[0] + reps[1])
    rms = float(np.sqrt(np.mean((ee - th) ** 2)))
    noise = float(np.sqrt(np.mean((reps[0] - reps[1]) ** 2)) / 2)
    kx, hx = axis_transfer(ee, e, 0)
    ky, hy = axis_transfer(ee, e, 1)
    out = {"lx": lx, "ly": ly, "rms_vs_theory": round(rms, 5), "sampling_noise_rms": round(noise, 5),
           "excess_rms": round(float(np.sqrt(max(rms ** 2 - noise ** 2, 0))), 5), "R2": round(C.corr2(ee, th), 5),
           "mean_kmc": round(float(ee.mean()), 5), "mean_e": round(float(e.mean()), 5),
           "kx": kx, "H_kx": hx, "ky": ky, "H_ky": hy, "seconds": round(time.time() - t0, 1)}
    np.savez_compressed(os.path.join(RES, "ext_aniso_maps.npz"), e=e, kmc=ee, theory=th)
    dump("ext_aniso.json", out)


# ===================================================================================================== ribbons
def stage_ribbons():
    rng = np.random.default_rng(7202)
    out = {}
    # (a) fundamental-mode retention: lattice (exact) vs continuum Q1
    rows = []
    for p in (8, 16, 32):
        c = X.ribbons(p // 4, p, rng)
        e = C.E_A * c
        j = C.L // p                                    # fundamental index along y
        for lp in (0.5, 1.0, 2.0, 4.0):
            for s in (0.0, 1.0, 2.0):
                y = C.apply(e, X.H_aniso(4.0, lp) * C.H_gauss(s))
                q_lat = float(np.abs(np.fft.fft2(y)[0, j]) / np.abs(np.fft.fft2(e)[0, j]))
                rows.append({"p": p, "lperp": lp, "s": s, "Q1_lattice": q_lat, "Q1_continuum": float(X.Q1(p, lp, s))})
    out["Q1"] = rows
    # (b) KMC check of the transverse retention for ribbons running along the fast axis
    c = X.ribbons(4, 16, rng)
    e = C.E_A * c
    ee, _ = X.kmc_aniso(e, 3.0, 1.0, 200_000, 3000, rng)
    j = C.L // 16
    out["kmc_ribbon"] = {"p": 16, "w": 4, "lx": 3.0, "ly": 1.0,
                         "Q1_kmc": float(np.abs(np.fft.fft2(ee - ee.mean())[0, j]) / np.abs(np.fft.fft2(e - e.mean())[0, j])),
                         "Q1_lattice": float(X.H_aniso(3.0, 1.0)[0, j]), "Q1_continuum": float(X.Q1(16, 1.0, 0.0))}
    # (c) minimum detectable period (q = 1/2) in units of lperp vs s/lperp
    sr = np.linspace(0, 3, 31)
    out["p_min"] = {"s_over_lperp": sr.tolist(), "pmin_over_lperp": [X.p_min(1.0, s) for s in sr],
                    "pmin_s0_exact": 2 * np.pi}
    # (d) matched-energy geometries (phi = 0.25) under anisotropic transport, geometric-mean length 2, s_M = 1, Gamma = 2
    geoms = {"islands": lambda r: C.islands(4, 0.25, r), "dispersed": lambda r: C.islands(0, 0.25, r),
             "ribbons_along_fast": lambda r: X.ribbons(4, 16, r, along="x"),
             "ribbons_across_fast": lambda r: X.ribbons(4, 16, r, along="y"),
             "ribbons_along_20pct_missing": lambda r: X.ribbons(4, 16, r, along="x", missing=0.2)}
    specs = {g: RE.ensemble_spectrum(f, 24, 7300 + i) for i, (g, f) in enumerate(geoms.items())}
    As = [1, 2, 5, 10, 20, 50, 100]
    sig2 = (C.E_A / 2) ** 2
    res = {}
    for g in geoms:
        res[g] = []
        for A in As:
            lx, ly = 2.0 * A ** 0.25, 2.0 * A ** -0.25
            H = X.H_aniso(lx, ly) * C.H_gauss(1.0)
            res[g].append(C.rho2_wiener(specs[g], H, sig2))
    out["matched"] = {"A_D": As, "ell_geomean": 2.0, "s_M": 1.0, "gamma": 2.0, "rho2": res,
                      "phi": {g: float(np.mean([geoms[g](rng).mean() for _ in range(8)])) for g in geoms}}
    dump("ext_ribbons.json", out)


# ===================================================================================================== au110
def stage_au110():
    """Cysteine on Au(110)-(1x2): troughs along [1-10] (x). One site = one 0.5 nm coarse-grained molecular site.
    Geometry from the literature; hopping/desorption barriers, anisotropy and observation time are swept."""
    rng = np.random.default_rng(7404)
    dx = 0.5                                   # nm per site
    KX, KY = X.kgrid(C.L, dx, dx)
    tobs = 1000.0
    out = {"dx_nm": dx, "tobs_s": tobs, "nu": X.NU, "a_par_nm": X.A_PAR, "a_perp_nm": X.A_PERP}
    # (a) transport length vs temperature
    Ts = np.linspace(40, 420, 96)
    curves = {}
    for Ed in (0.5, 0.7, 0.9):
        for Edes in (0.9, 1.2):
            curves[f"Ediff={Ed},Edes={Edes}"] = [float(X.au110_lengths(Ed, Edes, T, tobs, 1.0)[0]) for T in Ts]
    out["ell_vs_T"] = {"T": Ts.tolist(), "curves": curves}
    # (b) critical hopping barrier (desorption negligible)
    crit = {}
    for T in (77.0, 150.0, 298.0):
        for xi in (2.0, 10.0):
            for A in (1.0, 10.0):
                crit[f"T={T},xi={xi},A={A}"] = float(X.e_diff_critical(T, tobs, xi, A))
    out["E_crit"] = crit
    # (c) recoverable fraction for homochiral domains of xi_c ~ 2 nm and ~ 10 nm, by probe
    probes = {"STM": 0.2, "TERS_1nm": 1.0, "TERS_5nm": 5.0, "nanoIR_20nm": 20.0}
    xis = {"2nm": 2.8, "10nm": 14.0}           # smoothing width (sites) giving the stated correlation length
    meas = {}
    specs = {}
    for k, xpx in xis.items():
        specs[k] = RE.ensemble_spectrum(lambda r: C.islands(xpx, 0.25, r), 16, 7500 + int(xpx))
        meas[k] = float(np.mean([C.corr_length(C.islands(xpx, 0.25, rng)) for _ in range(6)]) * dx)
    out["xi_c_nm"] = meas
    Eds = np.linspace(0.3, 1.3, 51)
    sig2 = (C.E_A / 2) ** 2
    rho = {}
    for T in (77.0, 298.0):
        for A in (1.0, 10.0):
            for Edes in (1.2,):
                for k in xis:
                    for pr, fwhm in probes.items():
                        Hm = np.exp(-0.5 * (fwhm / 2.355) ** 2 * (KX ** 2 + KY ** 2))
                        vals = []
                        for Ed in Eds:
                            kT = X.KB * T
                            Dp = X.NU * X.A_PAR ** 2 * np.exp(-Ed / kT)
                            tau = np.exp(min(Edes / kT, 700)) / X.NU
                            Hd = X.residence_H(Dp, Dp / A, tau, tobs, KX, KY)
                            vals.append(C.rho2_wiener(specs[k], Hd * Hm, sig2))
                        rho[f"T={T},A={A},xi={k},probe={pr}"] = vals
    out["rho2"] = {"E_diff": Eds.tolist(), "gamma": 2.0, "E_des": 1.2, "maps": rho}
    dump("ext_au110.json", out)


# ===================================================================================================== spectro
def stage_spectro():
    rng = np.random.default_rng(7606)
    nw, gamma = 64, 3.0
    sig_ch = C.E_A * np.sqrt(1 / (4 * np.pi * gamma)) / 2.0      # Gamma_eff -> 2 for well-split bands, G = 1
    fz = RE.load("frozen_settings.json")
    sc = np.array(fz["spectral_rule_grid"])
    out = {"nw": nw, "gamma": gamma, "sigma_channel": sig_ch}
    # (a) spectral identifiability: splitting delta
    deltas = [0.0, 0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0, 24.0]
    rows = []
    for d in deltas:
        w, SL, SD = X.band_pair(nw, d, gamma)
        A = np.vstack([(SL + SD) / 2, (SL - SD) / 2]).T
        if d > 0:
            var_cm = float(sig_ch ** 2 * np.linalg.inv(A.T @ A)[1, 1])
        else:
            var_cm = float("inf")
        for rep in range(3):
            c = C.islands(4, 0.25, rng)
            e = C.E_A * c
            cL, cD = (1 + e) / 2, (1 - e) / 2
            I0 = cL[..., None] * SL + cD[..., None] * SD
            I1 = I0 + sig_ch * rng.standard_normal(I0.shape)
            I2 = I0 + sig_ch * rng.standard_normal(I0.shape)
            _, cm1 = X.unmix(I1, SL, SD)
            _, cm2 = X.unmix(I2, SL, SD)
            var_e = float(np.var(e))
            pred = var_e / (var_e + var_cm) if np.isfinite(var_cm) else 0.0
            sel, s_sel, _ = C.rule_gauss(cm1, cm2, fz["periodogram_smooth_bins"], sc) if d > 0 else (cm1, 0.0, None)
            rows.append({"delta": d, "rep": rep, "c2_pred": pred, "c2_sim": C.corr2(cm1, e) if d > 0 else 0.0,
                         "ap_raw": C.ap(c, cm1 + 1e-12 * rng.standard_normal(cm1.shape)),
                         "ap_rule": C.ap(c, sel + 1e-12 * rng.standard_normal(cm1.shape)), "rule_s": float(s_sel),
                         "phi": float(c.mean()),
                         "sminus2_discrete": float(np.sum(((SL - SD) / 2) ** 2)),
                         "sminus2_theory": float(X.sminus_norm2_theory(d, gamma))})
        print("spectro delta", d)
    out["identifiability"] = rows
    # (b) enhancement hotspots at a well-resolved splitting
    d = 8.0
    w, SL, SD = X.band_pair(nw, d, gamma)
    iL = int(np.argmax(SL))
    hot = []
    for cv in (0.0, 0.25, 0.5, 1.0, 2.0):
        for rep in range(3):
            c = C.islands(4, 0.25, rng)
            e = C.E_A * c
            G = X.hotspot_field(cv, 2.0, rng)
            cL, cD = (1 + e) / 2, (1 - e) / 2
            I = G[..., None] * (cL[..., None] * SL + cD[..., None] * SD) + sig_ch * rng.standard_normal((C.L, C.L, nw))
            cp, cm = X.unmix(I, SL, SD)
            ratio = cm / np.maximum(cp, 0.05)
            sm = lambda a: ndimage.gaussian_filter(a, 1.5, mode="wrap")
            ratio_s = sm(cm) / np.maximum(sm(cp), 0.05)
            band = I[..., iL]
            r = {"cv": cv, "U_G": 1 / (1 + cv), "rep": rep}
            for nm, est in (("single_band", band), ("difference", cm), ("ratio", ratio),
                            ("difference_smoothed", sm(cm)), ("ratio_smoothed", ratio_s)):
                r[nm] = {"ap": C.ap(c, est), "c2_e": C.corr2(est, e), "c2_G": C.corr2(est, G) if cv > 0 else 0.0}
            hot.append(r)
        print("spectro cv", cv)
    out["hotspots"] = hot
    # (c) null: identical spectra (delta = 0) with hotspots -> structured map, no chiral information
    w, SL, SD = X.band_pair(nw, 0.0, gamma)
    c = C.islands(4, 0.25, rng); e = C.E_A * c
    G = X.hotspot_field(1.0, 2.0, rng)
    I = G[..., None] * (((1 + e) / 2)[..., None] * SL + ((1 - e) / 2)[..., None] * SD) + sig_ch * rng.standard_normal((C.L, C.L, nw))
    band = I[..., int(np.argmax(SL))]
    out["null_identical_spectra"] = {"cv": 1.0, "ap_single_band": C.ap(c, band), "phi": float(c.mean()),
                                    "c2_band_G": C.corr2(band, G), "c2_band_e": C.corr2(band, e)}
    np.savez_compressed(os.path.join(RES, "ext_spectro_maps.npz"), e=e, G=G, band=band)
    dump("ext_spectro.json", out)


# ===================================================================================================== topomatch
def stage_topomatch():
    rng = np.random.default_rng(7808)
    geoms = {"islands": lambda r: C.islands(4, 0.25, r), "network": lambda r: C.network(4, 0.25, r),
             "dispersed": lambda r: C.islands(0, 0.25, r)}
    specs = {g: RE.ensemble_spectrum(f, 24, 600 + i) for i, (g, f) in enumerate(geoms.items())}
    rows = []
    for g, f in geoms.items():
        for ell in (0.0, 1.0, 2.0, 3.0):
            for sM in (0.0, 1.0, 2.0):
                for gam in (2.0, 4.0, 8.0):
                    H = C.H_exp(ell) * C.H_gauss(sM)
                    sig2 = (C.E_A / gam) ** 2
                    for rep in range(3):
                        c = f(rng); e = C.E_A * c
                        m = C.apply(e, H) + np.sqrt(sig2) * rng.standard_normal(e.shape)
                        est = C.apply(m, C.wiener(specs[g], H, sig2))
                        A = np.vstack([est.ravel(), np.ones(est.size)]).T
                        cf = np.linalg.lstsq(A, e.ravel(), rcond=None)[0]
                        ea = cf[0] * est + cf[1]
                        tm, em = c > 0.5, ea >= C.E_A / 2
                        rc, pc, nt, ne = X.match_components(tm, em)
                        rh, ph, nth, neh = X.match_components(~tm, ~em)
                        # threshold that keeps the known number of selective sites (no affine fit needed)
                        eq_ = est >= np.sort(est.ravel())[-int(tm.sum())]
                        rcq, pcq, _, neq = X.match_components(tm, eq_)
                        rhq, phq, _, nehq = X.match_components(~tm, ~eq_)
                        Pi = C.persistence_superlevel(e); Po = C.persistence_superlevel(ea)
                        n_i0 = len(Pi[0]) + 1
                        cnt = {f"{t:.2f}": int(np.sum((Po[0][:, 0] - Po[0][:, 1]) > t * C.E_A)) + 1 for t in (0.25, 0.5, 0.75)}
                        rows.append({"geom": g, "ell": ell, "s_M": sM, "gamma": gam, "rep": rep,
                                     "rho2": C.rho2_wiener(specs[g], H, sig2),
                                     "comp_recall": rc, "comp_precision": pc, "n_true": nt, "n_est": ne,
                                     "hole_recall": rh, "hole_precision": ph, "n_true_holes": nth, "n_est_holes": neh,
                                     "q_comp_recall": rcq, "q_comp_precision": pcq, "q_n_est": neq,
                                     "q_hole_recall": rhq, "q_hole_precision": phq, "q_n_est_holes": nehq,
                                     "n_int0": n_i0, "n_pers0": cnt})
        print("topomatch", g)
    dump("ext_topomatch.json", {"rows": rows, "iou": 0.5, "level": "e_a/2"})


# ===================================================================================================== noise
def stage_noise():
    """Post hoc robustness of the frozen scorers (not part of the frozen test): same six families, Gamma = 1,
    ell = 1, s_M = 0, five realizations, four noise models of equal variance."""
    fz = RE.load("frozen_settings.json")
    settings = {k: fz[k] for k in RE.DEV_SETTINGS}
    fams = {"steps_uniform_w8": lambda r: C.step_lines(8, 1, r), "steps_bunched3_w8": lambda r: C.step_lines(8, 3, r),
            "voronoi_1024": lambda r: C.voronoi_grains(1024, 0.25, r), "voronoi_128": lambda r: C.voronoi_grains(128, 0.25, r),
            "ising_4sweeps": lambda r: C.ising_domains(4, r), "ising_64sweeps": lambda r: C.ising_domains(64, r)}
    rng = np.random.default_rng(7909)
    sd = C.E_A / 1.0
    H = C.H_exp(1.0)

    def noise(model, y):
        z = rng.standard_normal(y.shape)
        if model == "white":
            return sd * z
        if model == "correlated":
            v = np.real(np.fft.ifft2(np.fft.fft2(z) * C.H_gauss(1.5)))
            return sd * v / v.std()
        if model == "signal_dependent":
            w = np.sqrt(0.2 + np.abs(y) / C.E_A)
            v = z * w
            return sd * v / np.sqrt(np.mean(w ** 2))
        if model == "scanline_drift":
            rows_off = rng.standard_normal((y.shape[0], 1))
            v = (z + rows_off) / np.sqrt(2)
            return sd * v
        raise ValueError(model)

    rows = []
    for model in ("white", "correlated", "signal_dependent", "scanline_drift"):
        for name, gen in fams.items():
            for rep in range(5):
                c = gen(rng)
                y = C.apply(C.E_A * c, H)
                m = y + noise(model, y)
                mrep = y + noise(model, y)
                r, s_sel = RE.evaluate(c, m, mrep, sd ** 2, None, H, settings)
                rows.append({"model": model, "family": name, "rep": rep, "rule_s": float(s_sel),
                             "ap": {k: v[0] for k, v in r.items()}})
        print("noise", model)
    dump("ext_noise.json", {"gamma": 1.0, "ell": 1.0, "s_M": 0.0, "rows": rows})


# ===================================================================================================== racemic
def stage_racemic():
    """Global output of an odd local step on racemic surfaces (equal numbers of L- and D-selective sites).
    Mirror-symmetric arrangement: L = top 1/8 and D = bottom 1/8 of one correlated field.
    Asymmetric arrangement: L-selective islands (top 1/8 of a correlated field), D-selective sites dispersed at random
    over the remaining sites (same number). Entry-selection transport with exponential residence, ell = 0-4."""
    rng = np.random.default_rng(7707)
    n2 = C.L * C.L; m = n2 // 8
    g_thr = lambda e: np.sign(e) * e ** 4 / (e ** 4 + 0.3 ** 4)
    g_sat = lambda e: np.tanh(6 * e) / np.tanh(6 * C.E_A)
    out = {"ells": [0.0, 1.0, 2.0, 4.0], "n_real": 8, "rows": []}
    for kind in ("mirror_symmetric", "islands_vs_dispersed"):
        for rep in range(8):
            f = C.field(4, rng).ravel()
            o = np.argsort(f)
            s = np.zeros(n2)
            s[o[-m:]] = 1.0
            if kind == "mirror_symmetric":
                s[o[:m]] = -1.0
            else:
                rest = o[:-m]
                s[rng.choice(rest, m, replace=False)] = -1.0
            e = C.E_A * s.reshape(C.L, C.L)
            for ell in out["ells"]:
                el = C.apply(e, C.H_exp(ell))
                out["rows"].append({"kind": kind, "rep": rep, "ell": ell, "global_ee": float(e.mean()),
                                    "mean_eloc": float(el.mean()), "g_threshold": float(g_thr(el).mean()),
                                    "g_saturating": float(g_sat(el).mean()),
                                    "skew_eloc": float(np.mean(el ** 3) / np.mean(el ** 2) ** 1.5)})
    dump("ext_racemic.json", out)


# ===================================================================================================== psf (v1.2)
SM_SPEC = 1.5          # fixed smoothing of the coefficient maps, as in stage_spectro


def _readouts(I, SL, SD, iL):
    cp, cm = X.unmix(I, SL, SD)
    sm = lambda a: ndimage.gaussian_filter(a, SM_SPEC, mode="wrap")
    return {"single_band": I[..., iL], "difference": cm, "ratio": cm / np.maximum(cp, 0.05),
            "difference_smoothed": sm(cm), "ratio_smoothed": sm(cm) / np.maximum(sm(cp), 0.05)}, cp, cm


def stage_psf():
    rng = np.random.default_rng(7951)
    nw, gamma, d = 64, 3.0, 8.0
    sig_ch = C.E_A * np.sqrt(1 / (4 * np.pi * gamma)) / 2.0
    w, SL, SD = X.band_pair(nw, d, gamma)
    iL = int(np.argmax(SL))
    rows = []
    for sM in (0.0, 0.5, 1.0, 2.0, 4.0):
        Hs = C.H_gauss(sM)
        blur = lambda a: C.apply(a, Hs)
        for cv in (0.0, 0.5, 1.0, 2.0):
            for xi in ((2.0,) if cv == 0 else (1.0, 2.0, 4.0)):
                for rep in range(10):
                    c = C.islands(4, 0.25, rng); e = C.E_A * c
                    G = X.hotspot_field(cv, xi, rng)
                    cL, cD = (1 + e) / 2, (1 - e) / 2
                    aL, aD = blur(G * cL), blur(G * cD)
                    I = aL[..., None] * SL + aD[..., None] * SD + sig_ch * rng.standard_normal((C.L, C.L, nw))
                    est, cp, cm = _readouts(I, SL, SD, iL)
                    eb, Gb = blur(e), blur(G)
                    R0 = blur(G * e) / blur(G)                      # noiseless ratio: enhancement-weighted average
                    r = {"sM": sM, "cv": cv, "xi_G": xi, "rep": rep,
                         "ratio_bias_rel": float(np.sqrt(np.mean((R0 - eb) ** 2)) / np.std(eb)) if sM > 0 or cv > 0 else 0.0,
                         "ratio_noiseless_c2_eb": C.corr2(R0, eb)}
                    for nm, x in est.items():
                        r[nm] = {"ap": C.ap(c, x), "c2_e": C.corr2(x, e), "c2_eb": C.corr2(x, eb),
                                 "c2_G": C.corr2(x, Gb) if cv > 0 else 0.0}
                    rows.append(r)
            print("psf sM", sM, "cv", cv)
    dump("ext_psf.json", {"nw": nw, "gamma": gamma, "delta": d, "sigma_channel": sig_ch, "smooth": SM_SPEC,
                          "rows": rows})


# ===================================================================================================== templates (v1.2)
def stage_templates():
    """Analyst templates: S_L, S_D split by delta_a = 2 (HWHM 3), centred at w0. Truth is either identical spectra
    (no chiral information, the null) or the templates themselves (genuine contrast), each with one nuisance."""
    rng = np.random.default_rng(7962)
    nw, gamma, da = 64, 3.0, 2.0
    sig_ch = C.E_A * np.sqrt(1 / (4 * np.pi * gamma)) / 2.0
    w, SL, SD = X.band_pair(nw, da, gamma)
    w0 = (nw - 1) / 2
    iL = int(np.argmax(SL))
    smooth_field = lambda xi: (lambda g: (g - g.mean()) / g.std())(
        ndimage.gaussian_filter(rng.standard_normal((C.L, C.L)), xi, mode="wrap"))
    peak = 1 / (np.pi * gamma)

    def cube(e, G, shift, slope, genuine):
        # per-pixel band centres; shift (channels) moves both bands, slope adds a linear background
        off = np.zeros((C.L, C.L)) + shift
        half = da / 2 if genuine else 0.0
        WL = X.lorentz(w[None, None, :], (w0 - half + off)[..., None], gamma)
        WD = X.lorentz(w[None, None, :], (w0 + half + off)[..., None], gamma)
        cL, cD = (1 + e) / 2, (1 - e) / 2
        I = G[..., None] * (cL[..., None] * WL + cD[..., None] * WD)
        I = I + slope[..., None] * ((w - w0) / (nw / 2))[None, None, :]
        return I + sig_ch * rng.standard_normal(I.shape)

    cases = [("none", 0.0)] + [("hotspots", 1.0)] + [("offset_hotspots", a) for a in (0.05, 0.1, 0.2)] + \
            [("shift_field", a) for a in (0.05, 0.1, 0.2)] + [("sloped_background", a) for a in (0.02, 0.05, 0.1)]
    rows = []
    for kind, a in cases:
        for genuine in (False, True):
            for rep in range(10):
                c = C.islands(4, 0.25, rng); e = C.E_A * c
                Z0 = np.zeros((C.L, C.L)); G = np.ones((C.L, C.L)); nuis = None
                shift, slope = Z0, Z0
                if kind == "hotspots":
                    G = X.hotspot_field(1.0, 2.0, rng); nuis = G
                elif kind == "offset_hotspots":
                    G = X.hotspot_field(1.0, 2.0, rng); nuis = G; shift = Z0 + a * gamma
                elif kind == "shift_field":
                    nuis = smooth_field(4.0); shift = a * gamma * nuis
                elif kind == "sloped_background":
                    nuis = smooth_field(4.0); slope = a * peak * nuis
                I = cube(e, G, shift, slope, genuine)
                est, cp, cm = _readouts(I, SL, SD, iL)
                r = {"kind": kind, "strength": a, "genuine": genuine, "rep": rep}
                for nm in ("difference", "difference_smoothed", "ratio_smoothed"):
                    x = est[nm]
                    r[nm] = {"ap": C.ap(c, x), "c2_e": C.corr2(x, e),
                             "c2_nuis": C.corr2(x, nuis) if nuis is not None else 0.0, "sd": float(np.std(x))}
                r["c2_cm_cp"] = C.corr2(cm, cp)
                rows.append(r)
        print("templates", kind, a)
    dump("ext_templates.json", {"nw": nw, "gamma": gamma, "delta_templates": da, "sigma_channel": sig_ch,
                                "smooth": SM_SPEC, "rows": rows})



if __name__ == "__main__":
    for st in sys.argv[1:]:
        t = time.time()
        globals()["stage_" + st]()
        print(st, "finished in", round(time.time() - t, 1), "s")
