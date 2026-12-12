#!/usr/bin/env python3
"""Figures 7-8, Figs. S1-S2 and results/summary_ext.json from the v1.1 extension results.

    python make_figures_ext.py
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

import cd_core as C
import cd_ext as X

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
FIG = os.path.join(HERE, "..", "figs")
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
BLUES = LinearSegmentedColormap.from_list("blues", ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.2, "axes.labelsize": 8,
                     "legend.fontsize": 6.6, "xtick.labelsize": 7.2, "ytick.labelsize": 7.2, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#c2c2c2", "xtick.color": INK2, "ytick.color": INK2,
                     "axes.labelcolor": INK, "text.color": INK, "lines.linewidth": 1.6, "lines.markersize": 3.5,
                     "savefig.dpi": 600, "legend.frameon": False})
W2 = 6.69
SUM = {}


def load(n):
    with open(os.path.join(RES, n)) as f:
        return json.load(f)


def tag(ax, s):
    t = ax.get_title()
    ax.set_title("")
    ax.set_title(("$\\bf{(%s)}$  " % s) + t, loc="left", fontsize=7.6)


def grid(ax):
    ax.grid(True, color=GRID, lw=0.5)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=300)
    fig.savefig(os.path.join(FIG, name + ".tif"), dpi=600, pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    print("saved", name)


def mapax(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(True); s.set_color("#c2c2c2")


# =============================================================================================== Fig. 7
an, rb, au = load("ext_aniso.json"), load("ext_ribbons.json"), load("ext_au110.json")
fig, axs = plt.subplots(2, 3, figsize=(W2, 4.5))
ax = axs[0, 0]
k = np.linspace(0.01, np.pi, 200)
for lab, L_, kk, hh, col in (("along x, $\\ell_x$ = 3", an["lx"], an["kx"], an["H_kx"], CAT[0]),
                             ("along y, $\\ell_y$ = 1", an["ly"], an["ky"], an["H_ky"], CAT[1])):
    ax.plot(k, 1 / (1 + 4 * L_ ** 2 * np.sin(k / 2) ** 2), color=col, label=lab)
    ax.plot(kk, hh, "o", color=col, ms=3, mfc="white", mew=1)
ax.set_xlim(0, 1.6); ax.set_ylim(-0.05, 1.05)
ax.set_xlabel("$k$ (rad per site)"); ax.set_ylabel("$H_D$ along the axis")
ax.set_title("anisotropic KMC"); ax.legend(loc="upper right"); grid(ax); tag(ax, "a")

ax = axs[0, 1]
q = rb["Q1"]
cols = {8: CAT[0], 16: CAT[1], 32: CAT[2]}
for p_ in (8, 16, 32):
    rr = [r for r in q if r["p"] == p_]
    ax.plot([r["Q1_continuum"] for r in rr], [r["Q1_lattice"] for r in rr], "o", color=cols[p_], ms=3.2, label="$p$ = %d" % p_)
kr = rb["kmc_ribbon"]
ax.plot([kr["Q1_continuum"]], [kr["Q1_kmc"]], "*", color=CAT[7], ms=9, mec="#191919", mew=0.5, label="KMC, $p$ = 16")
ax.plot([0, 1], [0, 1], color="#bdbdbd", lw=0.8, zorder=0)
ax.set_xlabel("continuum $Q_1$"); ax.set_ylabel("lattice / KMC retention")
ax.set_title("ribbon fundamental mode"); ax.legend(loc="upper left"); grid(ax); tag(ax, "b")

ax = axs[0, 2]
pm = rb["p_min"]
ax.plot(pm["s_over_lperp"], pm["pmin_over_lperp"], color=CAT[0])
ax.axhline(2 * np.pi, color="#9e9e9e", ls="--", lw=0.8)
ax.text(2.95, 2 * np.pi + 0.4, "$2\\pi$", ha="right", color=INK2, fontsize=7)
ax.set_xlabel("$s_M/\\ell_\\perp$"); ax.set_ylabel("$p_{min}/\\ell_\\perp$  ($Q_1$ = 1/2)")
ax.set_title("resolvable period"); grid(ax); tag(ax, "c")

ax = axs[1, 0]
mt = rb["matched"]
lab = {"islands": "islands", "dispersed": "dispersed", "ribbons_along_fast": "ribbons along fast axis",
       "ribbons_across_fast": "ribbons across fast axis", "ribbons_along_20pct_missing": "along, 20% missing"}
for i, g in enumerate(["ribbons_along_fast", "ribbons_along_20pct_missing", "islands", "ribbons_across_fast", "dispersed"]):
    ax.plot(mt["A_D"], mt["rho2"][g], "o-", color=CAT[[0, 4, 2, 1, 3][i]], ms=3, label=lab[g])
ax.set_xscale("log"); ax.set_ylim(0, 1)
ax.set_xlabel("anisotropy $A_D = D_\\parallel/D_\\perp$"); ax.set_ylabel("$\\rho_W^2$")
ax.set_title("matched energies, $\\bar\\ell$ = 2"); ax.legend(loc="center left", bbox_to_anchor=(0.0, 0.36), fontsize=5.8); grid(ax); tag(ax, "d")

ax = axs[1, 1]
T = np.array(au["ell_vs_T"]["T"])
sty = {"0.9": "-", "1.2": "--"}
for i, Ed in enumerate((0.5, 0.7, 0.9)):
    for Edes in (0.9, 1.2):
        y = np.array(au["ell_vs_T"]["curves"][f"Ediff={Ed},Edes={Edes}"])
        ax.plot(T, np.maximum(y, 1e-4), sty[str(Edes)], color=CAT[i], lw=1.3,
                label=("$E_{diff}$ = %.1f eV" % Ed) if Edes == 0.9 else None)
for yv in (2, 10):
    ax.axhline(yv, color="#9e9e9e", lw=0.7, ls=":")
ax.set_yscale("log"); ax.set_ylim(1e-3, 1e5)
ax.set_xlabel("$T$ (K)"); ax.set_ylabel("$\\ell_\\parallel$ (nm)")
ax.set_title("Au(110)-(1×2), $\\ell$ vs $T$"); ax.legend(loc="upper left", fontsize=5.8); grid(ax); tag(ax, "e")

ax = axs[1, 2]
E = np.array(au["rho2"]["E_diff"])
pc = {"STM": CAT[0], "TERS_1nm": CAT[2], "TERS_5nm": CAT[3], "nanoIR_20nm": CAT[1]}
pl = {"STM": "STM", "TERS_1nm": "TERS 1 nm", "TERS_5nm": "TERS 5 nm", "nanoIR_20nm": "nano-IR 20 nm"}
for pr in pc:
    ax.plot(E, au["rho2"]["maps"][f"T=298.0,A=1.0,xi=2nm,probe={pr}"], color=pc[pr], label=pl[pr])
    ax.plot(E, au["rho2"]["maps"][f"T=298.0,A=1.0,xi=10nm,probe={pr}"], "--", color=pc[pr], lw=1.1)
ax.set_xlim(0.05, 1.33); ax.set_xlabel("$E_{diff}$ (eV)"); ax.set_ylabel("$\\rho_W^2$")
ax.set_title("298 K, by probe"); ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.99), fontsize=5.5, handlelength=1.3); grid(ax); tag(ax, "f")
fig.tight_layout(w_pad=1.0, h_pad=1.2)
save(fig, "Fig7_anisotropy_au110")

SUM["aniso"] = {k: an[k] for k in ("rms_vs_theory", "sampling_noise_rms", "excess_rms", "R2", "mean_kmc", "mean_e")}
SUM["ribbons"] = {"Q1_max_abs_lattice_minus_continuum": max(abs(r["Q1_lattice"] - r["Q1_continuum"]) for r in q),
                  "kmc_ribbon": kr, "matched_A1": {g: v[0] for g, v in mt["rho2"].items()},
                  "matched_A100": {g: v[-1] for g, v in mt["rho2"].items()}}
SUM["au110"] = {"E_crit": au["E_crit"], "xi_c_nm": au["xi_c_nm"]}


def cross(E, y, lev=0.5):
    y = np.asarray(y)
    i = np.where((y[:-1] < lev) & (y[1:] >= lev))[0]
    if len(i) == 0:
        return None
    i = i[0]
    return float(E[i] + (lev - y[i]) * (E[i + 1] - E[i]) / (y[i + 1] - y[i]))


SUM["au110"]["E_half"] = {k: cross(E, v) for k, v in au["rho2"]["maps"].items()}

# =============================================================================================== Fig. 8
sp = load("ext_spectro.json")
mp = np.load(os.path.join(RES, "ext_spectro_maps.npz"))
fig, axs = plt.subplots(2, 3, figsize=(W2, 4.4))
g = sp["gamma"]
ax = axs[0, 0]
for i, d in enumerate((2.0, 8.0)):
    w, SL, SD = X.band_pair(sp["nw"], d, g)
    ax.plot(w, SL + 0.12 * i, color=CAT[0], lw=1.2, label="$S_L$" if i == 0 else None)
    ax.plot(w, SD + 0.12 * i, color=CAT[1], lw=1.2, label="$S_D$" if i == 0 else None)
    ax.text(2, 0.12 * i + 0.02, "$\\delta/\\gamma$ = %.2g" % (d / g), fontsize=6.6, color=INK2)
ax.set_xlabel("channel"); ax.set_ylabel("intensity (offset)"); ax.set_yticks([])
ax.set_title("diastereomeric band pair"); ax.legend(loc="upper right"); grid(ax); tag(ax, "a")

rows = sp["identifiability"]
ds = sorted(set(r["delta"] for r in rows))
ax = axs[0, 1]
pred = [np.mean([r["c2_pred"] for r in rows if r["delta"] == d]) for d in ds]
sim = [[r["c2_sim"] for r in rows if r["delta"] == d] for d in ds]
dd = np.linspace(0, max(ds), 300)
ve = np.mean([r["c2_pred"] for r in rows if r["delta"] == max(ds)])
var_e = C.E_A ** 2 * 0.25 * 0.75
ax.plot(dd / g, [var_e / (var_e + sp["sigma_channel"] ** 2 / max(X.sminus_norm2_theory(x, g), 1e-30)) for x in dd],
        color="#9e9e9e", lw=1, label="continuum theory")
ax.plot(np.array(ds) / g, pred, "-", color=CAT[0], lw=1.2, label="exact (discrete)")
for d, s_ in zip(ds, sim):
    ax.plot([d / g] * len(s_), s_, "o", color=CAT[1], ms=3, mfc="white", mew=1)
ax.plot([], [], "o", color=CAT[1], ms=3, mfc="white", mew=1, label="simulation")
ax.set_xlabel("splitting $\\delta/\\gamma$"); ax.set_ylabel("corr$^2$($\\hat e$, $e$)")
ax.set_title("spectral identifiability"); ax.legend(loc="lower right"); grid(ax); tag(ax, "b")

ax = axs[0, 2]
phi = np.mean([r["phi"] for r in rows])
for key, col, lab in (("ap_raw", CAT[0], "unmixed, raw"), ("ap_rule", CAT[2], "unmixed + spectral rule")):
    ax.plot(np.array(ds) / g, [np.mean([r[key] for r in rows if r["delta"] == d]) for d in ds], "o-", color=col, ms=3, label=lab)
ax.axhline(phi, color="#9e9e9e", ls="--", lw=0.8)
ax.text(max(ds) / g, phi + 0.02, "chance ($\\phi$)", ha="right", fontsize=6.6, color=INK2)
ax.set_ylim(0, 1); ax.set_xlabel("splitting $\\delta/\\gamma$"); ax.set_ylabel("average precision")
ax.set_title("$\\delta$ = 0: identical spectra"); ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.55)); grid(ax); tag(ax, "c")

hot = sp["hotspots"]
cvs = sorted(set(r["cv"] for r in hot))
est = {"single_band": ("single band", CAT[1]), "difference": ("difference $c_-$", CAT[3]),
       "difference_smoothed": ("$c_-$, smoothed", CAT[4]), "ratio": ("ratio $c_-/c_+$", CAT[0]),
       "ratio_smoothed": ("ratio, smoothed", CAT[2])}
ax = axs[1, 0]
for k_, (lab, col) in est.items():
    ax.plot(cvs, [np.mean([r[k_]["ap"] for r in hot if r["cv"] == cv]) for cv in cvs], "o-", color=col, ms=3, label=lab)
ax.axhline(phi, color="#9e9e9e", ls="--", lw=0.8)
ax.set_ylim(0, 1); ax.set_xlabel("enhancement CV($G$)"); ax.set_ylabel("average precision")
ax.set_title("hotspots, $\\delta/\\gamma$ = %.2g" % (8 / g)); grid(ax); tag(ax, "d")
ax = axs[1, 1]
for k_, (lab, col) in est.items():
    ax.plot(cvs, [np.mean([r[k_]["c2_G"] for r in hot if r["cv"] == cv]) for cv in cvs], "o-", color=col, ms=3, label=lab)
ax.set_ylim(0, 1); ax.set_xlabel("enhancement CV($G$)"); ax.set_ylabel("corr$^2$(map, $G$)")
ax.set_title("hotspot imprint on the map"); ax.legend(loc="upper left", fontsize=5.8); grid(ax); tag(ax, "e")
ax = axs[1, 2]
band = mp["band"]
ax.imshow(band[:64, :64].T, cmap=BLUES, origin="lower", interpolation="nearest")
ax.contour(mp["e"][:64, :64].T > 0.1, levels=[0.5], colors=[CAT[1]], linewidths=0.8)
mapax(ax)
nl = sp["null_identical_spectra"]
ax.set_title("$\\delta$ = 0, single band"); tag(ax, "f")
fig.tight_layout(w_pad=1.0, h_pad=1.2)
save(fig, "Fig8_spectroscopy")

SUM["spectro"] = {
    "identifiability": {str(d): {"c2_pred": float(np.mean([r["c2_pred"] for r in rows if r["delta"] == d])),
                                 "c2_sim": float(np.mean([r["c2_sim"] for r in rows if r["delta"] == d])),
                                 "ap_raw": float(np.mean([r["ap_raw"] for r in rows if r["delta"] == d])),
                                 "ap_rule": float(np.mean([r["ap_rule"] for r in rows if r["delta"] == d]))} for d in ds},
    "max_abs_c2_sim_minus_pred": float(max(abs(r["c2_sim"] - r["c2_pred"]) for r in rows if r["delta"] > 0)),
    "mean_rule_s": {str(d): float(np.mean([r["rule_s"] for r in rows if r["delta"] == d])) for d in ds},
    "phi": float(phi),
    "hotspots": {str(cv): {k_: {m: float(np.mean([r[k_][m] for r in hot if r["cv"] == cv])) for m in ("ap", "c2_e", "c2_G")}
                           for k_ in est} for cv in cvs},
    "null": nl}

# =============================================================================================== Fig. S1 + topology summary
tm = load("ext_topomatch.json")["rows"]
fig, axs = plt.subplots(1, 3, figsize=(W2, 2.2))
gc = {"islands": CAT[0], "network": CAT[1], "dispersed": CAT[2]}
for i, (key, ttl) in enumerate((("comp", "components"), ("hole", "holes (complement components)"))):
    ax = axs[i]
    for gname, col in gc.items():
        rr = [r for r in tm if r["geom"] == gname]
        ax.plot([r["rho2"] for r in rr], [r[key + "_recall"] for r in rr], "o", color=col, ms=2.4, alpha=0.7, label=gname)
        ax.plot([r["rho2"] for r in rr], [r[key + "_precision"] for r in rr], "x", color=col, ms=2.6, alpha=0.7)
    ax.set_xlim(0, 1); ax.set_ylim(-0.03, 1.03)
    ax.set_xlabel("$\\rho_W^2$"); ax.set_ylabel("recall (o), precision (x)")
    ax.set_title(ttl); grid(ax); tag(ax, "ab"[i])
axs[0].legend(loc="upper left", fontsize=6)
ax = axs[2]
for j, t in enumerate(("0.25", "0.50", "0.75")):
    vals = []
    for gname in gc:
        rr = [r for r in tm if r["geom"] == gname]
        vals.append(np.mean([abs(r["n_pers0"][t] / r["n_int0"] - 1) <= 0.2 for r in rr]))
    ax.bar(np.arange(3) + (j - 1) * 0.26, vals, 0.24, color=[CAT[6], CAT[0], CAT[5]][j], label="threshold %s $e_a$" % t)
ax.set_xticks(range(3)); ax.set_xticklabels(list(gc)); ax.set_ylim(0, 1)
ax.set_ylabel("fraction within 20%"); ax.set_title("count vs threshold"); ax.legend(loc="upper right", fontsize=5.8)
grid(ax); tag(ax, "c")
fig.tight_layout(w_pad=1.0)
save(fig, "FigS1_topology_matching")


def frac(rr, f):
    return float(np.mean([f(r) for r in rr])) if rr else None


SUM["topomatch"] = {}
for gname in gc:
    rr = [r for r in tm if r["geom"] == gname]
    hi = [r for r in rr if r["rho2"] >= 0.6]
    SUM["topomatch"][gname] = {
        "n": len(rr), "comp_recall": frac(rr, lambda r: r["comp_recall"]), "comp_precision": frac(rr, lambda r: r["comp_precision"]),
        "hole_recall": frac(rr, lambda r: r["hole_recall"]), "hole_precision": frac(rr, lambda r: r["hole_precision"]),
        "n_rho2_ge_0.6": len(hi), "comp_recall_rho2_ge_0.6": frac(hi, lambda r: r["comp_recall"]),
        "comp_precision_rho2_ge_0.6": frac(hi, lambda r: r["comp_precision"]),
        "hole_recall_rho2_ge_0.6": frac(hi, lambda r: r["hole_recall"]),
        "hole_precision_rho2_ge_0.6": frac(hi, lambda r: r["hole_precision"]),
        "q_comp_recall": frac(rr, lambda r: r["q_comp_recall"]), "q_comp_precision": frac(rr, lambda r: r["q_comp_precision"]),
        "q_hole_recall": frac(rr, lambda r: r["q_hole_recall"]), "q_hole_precision": frac(rr, lambda r: r["q_hole_precision"]),
        "q_hole_recall_rho2_ge_0.6": frac(hi, lambda r: r["q_hole_recall"]),
        "q_hole_precision_rho2_ge_0.6": frac(hi, lambda r: r["q_hole_precision"]),
        "median_n_true": float(np.median([r["n_true"] for r in rr])), "median_n_est": float(np.median([r["n_est"] for r in rr])),
        "median_n_true_holes": float(np.median([r["n_true_holes"] for r in rr])),
        "median_n_est_holes": float(np.median([r["n_est_holes"] for r in rr])),
        "median_q_n_est_holes": float(np.median([r["q_n_est_holes"] for r in rr])),
        "within20_by_threshold": {t: frac(rr, lambda r, t=t: abs(r["n_pers0"][t] / r["n_int0"] - 1) <= 0.2) for t in ("0.25", "0.50", "0.75")}}

# =============================================================================================== noise robustness + stratified stats
nz = load("ext_noise.json")["rows"]
meths = ["raw", "box3", "gauss1.0", "bilateral", "wiener_plugin", "spectral_rule"]
SUM["noise"] = {}
for model in ("white", "correlated", "signal_dependent", "scanline_drift"):
    rr = [r for r in nz if r["model"] == model]
    d = np.array([r["ap"]["spectral_rule"] - r["ap"]["raw"] for r in rr])
    SUM["noise"][model] = {"mean_ap": {m: round(float(np.mean([r["ap"][m] for r in rr])), 3) for m in meths},
                           "rule_minus_raw": round(float(d.mean()), 3), "wins": int((d > 1e-9).sum()),
                           "losses": int((d < -1e-9).sum()), "n": len(rr),
                           "rule_s0_frac": round(float(np.mean([r["rule_s"] == 0 for r in rr])), 2)}

# ------------------------------------------------------------------ Fig. S2: finite resolution and template errors (v1.2)
PS = load("ext_psf.json")["rows"]
TP = load("ext_templates.json")["rows"]
SMS = (0.0, 0.5, 1.0, 2.0, 4.0)
mean = lambda rr, f: float(np.mean([f(r) for r in rr]))
psf_sum = {}
for sM in SMS:
    for cv in (0.0, 0.5, 1.0, 2.0):
        rr = [r for r in PS if r["sM"] == sM and r["cv"] == cv]
        psf_sum["sM=%g,cv=%g" % (sM, cv)] = {
            "n": len(rr), "ratio_bias_rel": round(mean(rr, lambda r: r["ratio_bias_rel"]), 3),
            **{m: {"ap": round(mean(rr, lambda r: r[m]["ap"]), 3), "c2_G": round(mean(rr, lambda r: r[m]["c2_G"]), 3)}
               for m in ("single_band", "difference", "ratio", "difference_smoothed", "ratio_smoothed")}}
psf_xi = {}
for xi in (1.0, 2.0, 4.0):
    rr = [r for r in PS if r["sM"] == 2.0 and r["cv"] == 2.0 and r["xi_G"] == xi]
    psf_xi["xi=%g" % xi] = {m: round(mean(rr, lambda r: r[m]["ap"]), 3) for m in ("difference_smoothed", "ratio_smoothed")}
SUM["psf"] = {"by_sM_cv": psf_sum, "sM2_cv2_by_xi": psf_xi}
tp_sum = {}
for kind, a in dict.fromkeys((r["kind"], r["strength"]) for r in TP):
    for gen in (False, True):
        rr = [r for r in TP if r["kind"] == kind and r["strength"] == a and r["genuine"] == gen]
        tp_sum["%s,%g,%s" % (kind, a, "genuine" if gen else "null")] = {
            "n": len(rr), "c2_cm_cp": round(mean(rr, lambda r: r["c2_cm_cp"]), 3),
            **{m: {"ap": round(mean(rr, lambda r: r[m]["ap"]), 3), "c2_nuis": round(mean(rr, lambda r: r[m]["c2_nuis"]), 3),
                   "sd": round(mean(rr, lambda r: r[m]["sd"]), 3)} for m in ("difference_smoothed", "ratio_smoothed")}}
SUM["templates"] = tp_sum

fig, axs = plt.subplots(1, 3, figsize=(W2, 2.35))
ax = axs[0]
for cv, col in ((1.0, CAT[0]), (2.0, CAT[1])):
    ax.plot(SMS, [psf_sum["sM=%g,cv=%g" % (s_, cv)]["difference_smoothed"]["ap"] for s_ in SMS], "-o", color=col,
            label="smoothed difference, CV %g" % cv)
    ax.plot(SMS, [psf_sum["sM=%g,cv=%g" % (s_, cv)]["ratio_smoothed"]["ap"] for s_ in SMS], "--s", color=col,
            label="smoothed ratio, CV %g" % cv)
ax.set_xlabel("probe width $s_M$ (sites)"); ax.set_ylabel("AP"); ax.set_title("detection under blur")
ax.set_ylim(0.45, 1.0); ax.legend(loc="lower left", fontsize=5.6); grid(ax); tag(ax, "a")
ax = axs[1]
for cv, col in ((0.5, CAT[2]), (1.0, CAT[0]), (2.0, CAT[1])):
    ax.plot(SMS, [psf_sum["sM=%g,cv=%g" % (s_, cv)]["ratio_bias_rel"] for s_ in SMS], "-o", color=col, label="CV(G) = %g" % cv)
ax.set_xlabel("probe width $s_M$ (sites)"); ax.set_ylabel("rms($R_0 - h_M\\otimes e$) / sd($h_M\\otimes e$)")
ax.set_title("noiseless ratio vs blurred $e$"); ax.legend(loc="upper left"); grid(ax); tag(ax, "b")
ax = axs[2]
gen0 = tp_sum["none,0,genuine"]["difference_smoothed"]["sd"]
null0 = tp_sum["none,0,null"]["difference_smoothed"]["sd"]
for kind, lab, col, xs in (("offset_hotspots", "uniform offset + hotspots", CAT[1], (0.05, 0.1, 0.2)),
                           ("shift_field", "band-shift field", CAT[6], (0.05, 0.1, 0.2)),
                           ("sloped_background", "sloped background", CAT[2], (0.02, 0.05, 0.1))):
    ax.plot(xs, [tp_sum["%s,%g,null" % (kind, x)]["difference_smoothed"]["sd"] for x in xs], "-o", color=col, label=lab)
ax.axhline(gen0, color=INK, lw=1.0, ls="--"); ax.text(0.2, gen0 + 0.012, "genuine $e$", ha="right", fontsize=6, color=INK)
ax.axhline(null0, color=INK2, lw=0.8, ls=":"); ax.text(0.2, null0 + 0.01, "noise only", ha="right", fontsize=6, color=INK2)
ax.set_xlabel("nuisance strength"); ax.set_ylabel("sd of smoothed $c_-$")
ax.set_title("false contrast, no chirality"); ax.legend(loc="upper left", fontsize=5.8); grid(ax); tag(ax, "c")
fig.tight_layout(w_pad=1.2)
save(fig, "FigS2_psf_templates")

test = load("test_results.json")["rows"]
rng = np.random.default_rng(11)
strat = {}
for fam in dict.fromkeys(r["family"] for r in test):
    rr = [r for r in test if r["family"] == fam]
    out = {}
    for m in ("raw", "wiener_plugin", "gauss1.0"):
        d = np.array([r["ap"]["spectral_rule"] - r["ap"][m] for r in rr])
        bs = [rng.choice(d, d.size).mean() for _ in range(4000)]
        out["rule_minus_" + m] = {"mean": round(float(d.mean()), 4),
                                  "ci95": [round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)],
                                  "wins": int((d > 1e-9).sum()), "losses": int((d < -1e-9).sum()), "n": int(d.size)}
    strat[fam] = out
SUM["test_stratified"] = strat
dev = load("dev_results.json")["rows"]
SUM["dev_all_maps"] = {m: round(float(np.mean([r["ap"][m] for r in dev])), 4) for m in
                       ("raw", "gauss1.0", "gauss2.0", "box3", "bilateral", "wiener_plugin", "spectral_rule", "wiener_oracle")}
SUM["dev_all_maps"]["n"] = len(dev)
with open(os.path.join(RES, "summary_ext.json"), "w") as f:
    json.dump(SUM, f, indent=1)
print("wrote summary_ext.json")
