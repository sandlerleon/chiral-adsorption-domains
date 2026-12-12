#!/usr/bin/env python3
"""Figures 1-6 and summary statistics (results/summary.json) from results/*.json and *.npz.

    python make_figures.py
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, ListedColormap

import cd_core as C

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
FIG = os.path.join(HERE, "..", "figs")
os.makedirs(FIG, exist_ok=True)

CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
BLUES = LinearSegmentedColormap.from_list("blues", ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
DIV = LinearSegmentedColormap.from_list("div", ["#d4581f", "#f18a59", "#efefef", "#6aabf1", "#1757ac"])
SITE = ListedColormap(["#efefef", "#1b64be"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.2, "axes.labelsize": 8,
                     "legend.fontsize": 7, "xtick.labelsize": 7.2, "ytick.labelsize": 7.2, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#c2c2c2", "xtick.color": INK2, "ytick.color": INK2,
                     "axes.labelcolor": INK, "text.color": INK, "lines.linewidth": 1.6, "lines.markersize": 3.5,
                     "savefig.dpi": 600, "legend.frameon": False})
W2 = 6.69                      # two-column width, inches
SUM = {}


def load(n):
    with open(os.path.join(RES, n)) as f:
        return json.load(f)


def tag(ax, s, *_):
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


# =============================================================================================== Fig. 1
b = load("baseline.json")
maps = np.load(os.path.join(RES, "fig1_maps.npz"))
fig, axs = plt.subplots(1, 4, figsize=(W2, 1.95), gridspec_kw={"width_ratios": [1, 1, 1, 1.45]})
for ax, key, lab, t in zip(axs[:3], ["islands_xi4", "dispersed", "network_xi4"], "abc",
                           ["Compact islands", "Dispersed", "Connected network"]):
    a = b["arrangements"][key]
    ax.imshow(maps[key][:64, :64], cmap=SITE, vmin=0, vmax=1, interpolation="nearest")
    mapax(ax)
    ax.set_title(f"{t}\n$\\beta_0$ = {a['beta0']}, $\\beta_1$ = {a['beta1']}", fontsize=7.6)
    tag(ax, lab, -0.05)
sp = b["spectra"]
k = np.array(sp["k"])
ax = axs[3]
for i, xi in enumerate((0, 1, 2, 4, 8)):
    ax.plot(k, sp[f"islands_xi{xi}"], color=CAT[i], label=("islands, $\\xi$ = %d" % xi) if xi else "dispersed ($\\xi$ = 0)")
ax.plot(k, sp["network_xi4"], color=INK, ls="--", lw=1.2, label="network, $\\xi$ = 4")
ax.set_yscale("log"); ax.set_xlabel("$|k|$ (rad per site)"); ax.set_ylabel("$S(k)$")
ax.set_xlim(0, np.pi * 1.2); ax.set_ylim(1e-3, 3e3)
ax.legend(loc="upper right", fontsize=5.4, handlelength=1.4, labelspacing=0.2)
grid(ax); tag(ax, "d")
fig.subplots_adjust(left=0.01, right=0.985, bottom=0.2, top=0.8, wspace=0.42)
save(fig, "Fig1_arrangement")

# =============================================================================================== Fig. 2
km = load("kmc.json")
mp = np.load(os.path.join(RES, "kmc_maps.npz"))
fig = plt.figure(figsize=(W2, 4.3))
gs = fig.add_gridspec(2, 3, hspace=0.42, wspace=0.38, left=0.08, right=0.94, top=0.94, bottom=0.1)
crop = (slice(0, 64), slice(0, 64))
for j, (key, t) in enumerate([("e", "Intrinsic $e_i$ ($\\xi$ = 4)"), ("pop2", "KMC, $\\ell$ = 2"), ("th2", "Eq. (5), $\\ell$ = 2")]):
    ax = fig.add_subplot(gs[0, j])
    im = ax.imshow(mp[key][crop], cmap=BLUES, vmin=0, vmax=C.E_A, interpolation="nearest")
    mapax(ax); ax.set_title(t); tag(ax, "abc"[j], -0.08)
cax = fig.add_axes([0.955, 0.6, 0.008, 0.3]); cb = fig.colorbar(im, cax=cax); cb.ax.tick_params(labelsize=6)
ax = fig.add_subplot(gs[1, 0])
for i, ell in enumerate(("1", "2", "4")):
    d = km["population"][ell]
    ax.plot(d["k"], d["H_theory"], color=CAT[i], lw=1.4, label=f"$1/(1+4\\ell^2\\lambda_k)$, $\\ell$ = {ell}")
    ax.plot(d["k"], d["H_kmc"], "o", color=CAT[i], ms=2.6, mfc="white", mew=0.9)
d = km["endpoint_fixed"]["2"]
ax.plot(d["k"], d["H_theory"], color=CAT[4], lw=1.4, ls="--", label="fixed lifetime, $\\ell$ = 2")
ax.plot(d["k"], d["H_kmc"], "s", color=CAT[4], ms=2.4, mfc="white", mew=0.9)
ax.set_xlim(0, 2.2); ax.set_ylim(-0.05, 1.05); ax.set_xlabel("$|k|$ (rad per site)"); ax.set_ylabel("$H_D(k)$")
ax.legend(fontsize=5.8, loc="upper right"); grid(ax); tag(ax, "d")
ax = fig.add_subplot(gs[1, 1])
kp = km["kernel_profiles"]
ax.semilogy(kp["r"], np.clip(kp["exp_ell2"], 1e-8, None), color=CAT[0], label="exponential residence")
ax.semilogy(kp["r"], np.clip(kp["gauss_msd_matched"], 1e-8, None), color=CAT[4], ls="--", label="fixed residence")
ax.set_xlabel("$r$ (sites)"); ax.set_ylabel("$K(r)$"); ax.set_ylim(1e-7, 0.2)
ax.set_title("kernels, $\\langle r^2\\rangle = 4\\ell^2$, $\\ell$ = 2"); ax.legend(fontsize=6.2); grid(ax); tag(ax, "e")
ax = fig.add_subplot(gs[1, 2])
sv = km["survival"]
for i, xi in enumerate(("0", "2", "4", "8")):
    ax.plot(sv["ells"], sv["curves"][xi]["exp"], color=CAT[i], label=("$\\xi$ = " + xi) if xi != "0" else "dispersed")
    ax.plot(sv["ells"], sv["curves"][xi]["gauss"], color=CAT[i], ls="--", lw=1.1)
ax.set_xscale("symlog", linthresh=1); ax.set_xlabel("$\\ell$ (sites)"); ax.set_ylabel("$F_{\\rm surv}$ ($e \\geq 0.2$)")
ax.set_title("solid: exponential, dashed: fixed"); ax.legend(fontsize=6, loc="lower left"); grid(ax); tag(ax, "f")
save(fig, "Fig2_transport")

# =============================================================================================== Fig. 3
de = load("detect.json")
r2 = np.load(os.path.join(RES, "rho2_maps.npz"))
g = r2["grid"]
bl = load("baseline.json")["corr_length_islands"]
fig, axs = plt.subplots(1, 4, figsize=(W2, 1.95))
ax = axs[0]
im = ax.imshow(r2["xi4"].T, origin="lower", extent=[g[0], g[-1], g[0], g[-1]], cmap=BLUES, vmin=0, vmax=1, aspect="auto")
cs = ax.contour(g, g, r2["xi4"].T, levels=[0.25, 0.5, 0.75], colors=[INK], linewidths=0.7)
ax.clabel(cs, fontsize=5.5, fmt="%.2f")
ax.set_xlabel("$\\ell$ (sites)"); ax.set_ylabel("$s_M$ (sites)"); ax.set_title("$\\rho^2_W$, $\\xi$ = 4, $\\Gamma$ = 2")
tag(ax, "a")
ax = axs[1]
for i, xi in enumerate((2, 4, 8)):
    xc = bl[f"xi={xi}"]
    ax.contour(g / xc, g / xc, r2[f"xi{xi}"].T, levels=[0.5], colors=[CAT[i]], linewidths=1.4)
    ax.plot([], [], color=CAT[i], label=f"$\\xi$ = {xi} ($\\xi_c$ = {xc:.1f})")
ax.set_xlim(0, 1.6); ax.set_ylim(0, 1.6)
ax.set_xlabel("$\\ell/\\xi_c$"); ax.set_ylabel("$s_M/\\xi_c$"); ax.set_title("$\\rho^2_W$ = 0.5 boundary")
ax.legend(fontsize=5.8, loc="upper right"); grid(ax); tag(ax, "b")
ax = axs[2]
pts = de["validation"]["points"]
ax.plot([0, 1], [0, 1], color="#c2c2c2", lw=0.8)
ax.plot([p["rho2_theory"] for p in pts], [p["rho2_sim"] for p in pts], "o", color=CAT[0], ms=3, label="Wiener filter")
ax.plot([p["raw_theory"] for p in pts], [p["raw_sim"] for p in pts], "^", color=CAT[1], ms=3, label="raw map")
ax.set_xlabel("predicted $\\rho^2$"); ax.set_ylabel("simulated $\\rho^2$"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.legend(fontsize=6, loc="upper left"); grid(ax); tag(ax, "c")
ax = axs[3]
inf = de["info_bits"]
for i, xi in enumerate(("0", "1", "2", "4", "8")):
    ax.plot(inf["blur"], inf["curves"][xi], color=CAT[i], label=("$\\xi$ = " + xi) if xi != "0" else "dispersed")
ax.set_yscale("log"); ax.set_xlabel("total blur $s$ (sites)"); ax.set_ylabel("$I_G$ (bits per site)")
ax.set_title("bound, $\\Gamma$ = 2"); ax.legend(fontsize=5.8, loc="upper right"); grid(ax); tag(ax, "d")
fig.subplots_adjust(left=0.07, right=0.99, bottom=0.21, top=0.88, wspace=0.55)
save(fig, "Fig3_detectability")

# =============================================================================================== Fig. 4
dev = load("dev_results.json")["rows"]
test = load("test_results.json")["rows"]
SC = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0]
fig, axs = plt.subplots(2, 2, figsize=(W2, 4.6))
axs = axs.ravel()
ax = axs[0]
for i, xi in enumerate((0, 1, 2, 4, 8)):
    rr = [r for r in dev if r["phi"] == 0.25 and r["xi"] == xi and r["gamma"] == 1.0 and r["ell"] == 0.0 and r["s_M"] == 0.0]
    ys = [np.mean([r["ap"]["raw" if s == 0 else f"gauss{s}"] for r in rr]) for s in SC]
    th = [rr[0]["theory_c2"]["raw" if s == 0 else f"gauss{s}"] for s in SC]
    ax.plot(SC, ys, "-o", color=CAT[i], ms=2.6, label=("$\\xi$ = %d" % xi) if xi else "dispersed")
    j = int(np.argmax(th))
    ax.plot(SC[j], ys[j], marker="*", color=CAT[i], ms=8, mec=INK, mew=0.5)
ax.set_xlabel("smoothing $s_C$ (sites)"); ax.set_ylabel("average precision"); ax.set_title("$\\Gamma$ = 1, $\\phi$ = 0.25")
ax.legend(fontsize=5.8, loc="lower right"); grid(ax); tag(ax, "a")
ax = axs[1]
XI, GA = (0, 1, 2, 4, 8), (0.5, 1.0, 2.0, 4.0)
Mx = np.array([[np.mean([r["ap"]["gauss1.0"] - r["ap"]["raw"] for r in dev if r["xi"] == xi and r["gamma"] == ga])
                for xi in XI] for ga in GA])
v = np.abs(Mx).max()
im = ax.imshow(Mx, cmap=DIV, vmin=-v, vmax=v, origin="lower", aspect="auto")
for a_ in range(len(GA)):
    for b_ in range(len(XI)):
        ax.text(b_, a_, f"{Mx[a_, b_]:+.2f}", ha="center", va="center", fontsize=6.5, color="white" if abs(Mx[a_, b_]) > 0.3 else INK)
ax.set_xticks(range(len(XI)), [str(x) for x in XI]); ax.set_yticks(range(len(GA)), [str(x) for x in GA])
ax.set_xlabel("$\\xi$ (sites)"); ax.set_ylabel("$\\Gamma$"); ax.set_title("$\\Delta$AP, $s_C$ = 1 vs raw")
tag(ax, "b")
ax = axs[2]
dth = np.array([r["theory_c2"]["gauss1.0"] - r["theory_c2"]["raw"] for r in dev])
dap = np.array([r["ap"]["gauss1.0"] - r["ap"]["raw"] for r in dev])
ax.axhline(0, color="#c2c2c2", lw=0.8); ax.axvline(0, color="#c2c2c2", lw=0.8)
ax.plot(dth, dap, "o", color=CAT[0], ms=1.6, alpha=0.5)
ax.set_xlabel("predicted $\\Delta\\rho^2$"); ax.set_ylabel("observed $\\Delta$AP")
big = np.abs(dap) > 0.005
agree = int(np.sum(np.sign(dth[big]) == np.sign(dap[big])))
ax.set_title(f"sign agrees: {agree}/{int(big.sum())}"); grid(ax); tag(ax, "c")
SUM["dev_sign_agreement"] = {"agree": agree, "n": int(big.sum()), "n_all": len(dev), "threshold": 0.005}
ax = axs[3]
fams = list(dict.fromkeys(r["family"] for r in test))
flab = {"steps_uniform_w8": "steps\nuniform", "steps_bunched3_w8": "steps\nbunched", "voronoi_1024": "grains\nsmall",
        "voronoi_128": "grains\nlarge", "ising_4sweeps": "Ising\nearly", "ising_64sweeps": "Ising\nlate"}
M = [("raw", "raw"), ("box3", "3x3 box"), ("gauss1.0", "Gaussian $s_C$=1"), ("bilateral", "bilateral"),
     ("wiener_plugin", "plug-in Wiener"), ("spectral_rule", "spectral rule")]
wbar = 0.13
for j, (m, lab) in enumerate(M):
    ys = [np.mean([r["ap"][m] for r in test if r["family"] == f]) for f in fams]
    ax.bar(np.arange(len(fams)) + (j - 2.5) * wbar, ys, width=wbar * 0.9, color=CAT[j], label=lab)
ax.set_xticks(range(len(fams)), [flab[f] for f in fams], fontsize=6.3)
ax.set_ylabel("average precision"); ax.set_ylim(0, 1.3); ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_title("independent generators, settings frozen")
ax.legend(fontsize=5.8, ncol=3, loc="upper left", columnspacing=0.8, handlelength=1.0); grid(ax); tag(ax, "d")
fig.subplots_adjust(left=0.08, right=0.98, bottom=0.1, top=0.95, wspace=0.32, hspace=0.42)
save(fig, "Fig4_smoothing")

# test summary with paired bootstrap intervals over conditions
rng = np.random.default_rng(0)
tsum = {}
allap = {m: np.array([r["ap"][m] for r in test]) for m, _ in M}
for m, _ in M:
    tsum[m] = {"mean_ap": round(float(allap[m].mean()), 4)}
for m in ("raw", "box3", "gauss1.0", "bilateral", "wiener_plugin"):
    d = allap["spectral_rule"] - allap[m]
    bs = [rng.choice(d, d.size).mean() for _ in range(4000)]
    tsum["rule_minus_" + m] = {"mean": round(float(d.mean()), 4), "ci95": [round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)],
                               "wins": int((d > 1e-9).sum()), "losses": int((d < -1e-9).sum()), "n": int(d.size)}
tsum["per_family"] = {f: {m: round(float(np.mean([r["ap"][m] for r in test if r["family"] == f])), 3) for m, _ in M} for f in fams}
tsum["phi_per_family"] = {f: round(float(np.mean([r["phi"] for r in test if r["family"] == f])), 3) for f in fams}
dth_t = []
SUM["test"] = tsum
SUM["dev_family_means"] = {f"phi={phi},xi={xi}": {m: round(float(np.mean([r["ap"][m] for r in dev if r["phi"] == phi and r["xi"] == xi])), 3)
                                                 for m in ("raw", "gauss1.0", "box3", "bilateral", "wiener_plugin", "spectral_rule", "wiener_oracle")}
                           for phi in (0.05, 0.25) for xi in (0, 1, 2, 4, 8)}

# =============================================================================================== Fig. 5
o = load("orient.json")
om = np.load(os.path.join(RES, "orient_maps.npz"))
fig = plt.figure(figsize=(W2, 4.3))
gs = fig.add_gridspec(2, 3, hspace=0.45, wspace=0.42, left=0.08, right=0.98, top=0.94, bottom=0.1)
cr = (slice(30, 94), slice(14, 78))
ax = fig.add_subplot(gs[0, 0])
psi = np.mod(2 * om["theta"], 2 * np.pi)
ax.imshow(psi[cr], cmap="twilight", vmin=0, vmax=2 * np.pi, interpolation="nearest")
ax.contour(om["s"][cr], levels=[0], colors=["white"], linewidths=0.7)
mapax(ax); ax.set_title("angle $2\\theta$, $\\sigma_\\theta$ = 20°"); tag(ax, "a", -0.08)
ax = fig.add_subplot(gs[0, 1])
ax.imshow(om["R2"][cr], cmap=BLUES, vmin=0.3, vmax=1, interpolation="nearest")
w = om["w2"][cr[0].start:cr[0].stop - 1, cr[1].start:cr[1].stop - 1]
yy, xx = np.nonzero(w)
ax.scatter(xx + 0.5, yy + 0.5, s=26, facecolors="none", edgecolors=[CAT[1] if w[a_, b_] > 0 else CAT[7] for a_, b_ in zip(yy, xx)], linewidths=1.1)
ax.contour(om["s"][cr], levels=[0], colors=[INK], linewidths=0.5, linestyles=":")
mapax(ax); ax.set_title("$R_i$ (5×5), winding $\\pm$1/2"); tag(ax, "b", -0.08)
ax = fig.add_subplot(gs[0, 2])
rv = o["R_vs_noise"]
ax.plot(rv["sigma_deg"], rv["interior_theory"], color=CAT[0], label="domain, $e^{-p^2\\sigma^2/2}$")
ax.plot(rv["sigma_deg"], rv["interior_sim"], "o", color=CAT[0], mfc="white")
ax.plot(rv["sigma_deg"], rv["boundary_theory"], color=CAT[1], label="wall, $|\\cos p\\theta_0|e^{-p^2\\sigma^2/2}$")
ax.plot(rv["sigma_deg"], rv["boundary_sim"], "s", color=CAT[1], mfc="white")
ax.set_xlabel("libration $\\sigma_\\theta$ (deg)"); ax.set_ylabel("resultant length $R$")
ax.legend(fontsize=5.8, loc="lower left"); grid(ax); tag(ax, "c")
ax = fig.add_subplot(gs[1, 0])
sg = np.array(rv["sigma_deg"][1:])
ax.plot(sg, rv["info_interior_nats"][1:], color=CAT[0], marker="o", mfc="white", label="domain")
ax.plot(sg, rv["info_boundary_nats"][1:], color=CAT[1], marker="s", mfc="white", label="wall")
ax.set_xlabel("libration $\\sigma_\\theta$ (deg)"); ax.set_ylabel("$H_\\chi$ (nats per molecule)")
ax.legend(fontsize=6); grid(ax); tag(ax, "d")
ax = fig.add_subplot(gs[1, 1])
ha = o["handedness_accuracy"]
for i, xi in enumerate(("2", "4", "8", "16")):
    ax.plot(ha["radii"], ha["curves"][xi], "-o", color=CAT[i], ms=2.6, label=f"$\\xi$ = {xi}")
ax.axhline(ha["single_molecule_theory"], color="#c2c2c2", lw=0.8, ls="--")
ax.set_xlabel("window radius $r$ (sites)"); ax.set_ylabel("handedness accuracy"); ax.set_ylim(0.6, 1.0)
ax.legend(fontsize=6, loc="lower center", ncol=2)
grid(ax); tag(ax, "e")
ax = fig.add_subplot(gs[1, 2])
dres = o["defects"]["results"]
rads = [int(r) for r in dres["20"].keys()]
for i, sgd in enumerate(("20", "30")):
    ax.plot(rads, [dres[sgd][str(r)]["planted_found"] for r in rads], "-o", color=CAT[i], ms=2.6, label=f"planted found, {sgd}°")
    ax.plot(rads, [dres[sgd][str(r)]["spurious_defects"] for r in rads], "--s", color=CAT[i], ms=2.6, mfc="white", label=f"spurious, {sgd}°")
ax.set_yscale("symlog", linthresh=1); ax.set_xscale("symlog", linthresh=1)
ax.set_xlabel("coarse-graining radius (sites)"); ax.set_ylabel("defects"); ax.legend(fontsize=5.6, loc="upper right")
grid(ax); tag(ax, "f")
save(fig, "Fig5_orientation")

# =============================================================================================== Fig. 6
tp = load("topo.json")
ex = tp["betti_example"]
al = np.array(ex["alphas"]) / C.E_A
GEO = [("islands", "islands", CAT[0]), ("network", "network", CAT[1]), ("dispersed", "dispersed", CAT[2])]
fig, axs = plt.subplots(2, 2, figsize=(W2, 4.5))
axs = axs.ravel()
ax = axs[0]
for key, lab, col in GEO:
    gq = ex["geoms"][key]
    ax.plot(al, np.maximum(gq["beta0_wiener"], 0.8), color=col, label=f"{lab} $\\beta_0$")
    ax.plot(al, np.maximum(gq["beta1_wiener"], 0.8), color=col, ls="--", lw=1.1)
    ax.plot(1.04, max(gq["beta0_intrinsic"], 0.8), "o", color=col, ms=4, clip_on=False)
    ax.plot(1.08, max(gq["beta1_intrinsic"], 0.8), "D", color=col, ms=3.5, mfc="white", clip_on=False)
ax.set_yscale("log"); ax.set_xlabel("threshold $\\alpha/e_a$"); ax.set_ylabel("Betti number")
ax.set_title("Wiener estimate: $\\ell$ = $s_M$ = 1, $\\Gamma$ = 4"); ax.legend(fontsize=6, loc="upper center", bbox_to_anchor=(0.62, 1.0)); grid(ax); tag(ax, "a")
rows = tp["rows"]
for j, (dim, lab) in enumerate(((0, "components"), (1, "loops"))):
    ax = axs[1 + j]
    for key, labg, col in GEO:
        rr = [r for r in rows if r["geom"] == key and (r[f"n_int{dim}"] > 0)]
        x = [r["rho2"] for r in rr]
        y = [max(r[f"n_obs{dim}"], 0.5) / r[f"n_int{dim}"] for r in rr]
        ax.plot(x, y, "o", color=col, ms=2.2, alpha=0.7, label=labg)
    ax.axhline(1, color="#c2c2c2", lw=0.8)
    ax.set_yscale("log"); ax.set_xlabel("$\\rho^2_W$"); ax.set_ylabel(f"recovered / intrinsic {lab}")
    ax.set_xlim(0, 1); grid(ax); tag(ax, "bc"[j])
    if j == 0:
        ax.legend(fontsize=5.8, loc="upper left")
ax = axs[3]
bins = np.linspace(0.2, 1.45, 26)
for key, labg, col in GEO:
    ax.hist([r["sup_err"] / C.E_A for r in rows if r["geom"] == key], bins=bins, histtype="step",
            color=col, lw=1.3, label=labg)
ax.axvline(0.5, color=INK, lw=0.9, ls="--")
ax.text(0.47, ax.get_ylim()[1] * 0.92, "guarantee\nlimit", fontsize=5.8, ha="right", va="top", color=INK2)
ax.set_xlabel("$\\|\\hat e - e\\|_\\infty / e_a$"); ax.set_ylabel("conditions"); ax.legend(fontsize=5.8, loc="upper right")
grid(ax); tag(ax, "d")
fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.95, wspace=0.32, hspace=0.42)
save(fig, "Fig6_topology")

# topology summary numbers
ts = {}
for key, _, _ in GEO:
    rr = [r for r in rows if r["geom"] == key]
    ts[key] = {"n": len(rr), "rho2_range": [round(min(r["rho2"] for r in rr), 3), round(max(r["rho2"] for r in rr), 3)],
               "median_ratio_components": round(float(np.median([r["n_obs0"] / r["n_int0"] for r in rr])), 3),
               "median_ratio_loops": round(float(np.median([r["n_obs1"] / r["n_int1"] for r in rr if r["n_int1"] > 0])), 3) if any(r["n_int1"] > 0 for r in rr) else None,
               "mean_intrinsic_b0": round(float(np.mean([r["n_int0"] for r in rr])), 1), "mean_intrinsic_b1": round(float(np.mean([r["n_int1"] for r in rr])), 1),
               "guarantee_applies": int(sum(r["sup_err"] < C.E_A / 2 for r in rr)),
               "within_20pct_components": int(sum(abs(r["n_obs0"] / r["n_int0"] - 1) <= 0.2 for r in rr)),
               "within_20pct_loops": int(sum(r["n_int1"] > 0 and abs(r["n_obs1"] / r["n_int1"] - 1) <= 0.2 for r in rr)),
               "bottleneck0_median_over_ea": round(float(np.median([r["db0"] for r in rr]) / C.E_A), 3)}
ts["bound_holds_all"] = all(r["bound_holds0"] and r["bound_holds1"] for r in rows)
ts["min_sup_over_ea"] = round(min(r["sup_err"] for r in rows) / C.E_A, 3)
SUM["topology"] = ts
with open(os.path.join(RES, "summary.json"), "w") as f:
    json.dump(SUM, f, indent=1)
print(json.dumps(SUM["test"], indent=0)[:1500])
print(json.dumps(SUM["topology"], indent=0))
