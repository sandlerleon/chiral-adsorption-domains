# -*- coding: utf-8 -*-
"""Build the supplementary material (SI) for the JCP manuscript.

    python build_si.py <results_dir> <code_dir> <out.docx>
"""
import json
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor

import content as C

RES, CODE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FONT = "Times New Roman"
J = lambda f: json.load(open(os.path.join(RES, f), encoding="utf8"))

doc = Document()
st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.line_spacing = 1.2
st.paragraph_format.space_after = Pt(6)
for name in ("Heading 1", "Heading 2", "Title"):
    s = doc.styles[name]
    s.font.name = FONT
    s.font.bold = True
    s.font.italic = False
    s.font.color.rgb = RGBColor(0, 0, 0)
    s.font.size = Pt({"Title": 14, "Heading 1": 12, "Heading 2": 11}[name])
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Inches(1))
import re
TOK = re.compile(r"(\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\})")


def runs(par, text, size=None, bold=False, italic=False):
    text = C.resolve(text)
    for tok in TOK.split(text):
        if not tok:
            continue
        sub = sup = it = False
        if tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            tok, it = tok[1:-1], True
        elif tok.startswith("_{"):
            tok, sub = tok[2:-1].replace("*", ""), True
        elif tok.startswith("^{"):
            tok, sup = tok[2:-1].replace("*", ""), True
        r = par.add_run(tok)
        r.font.name = FONT
        r.bold = bold
        r.italic = italic or it
        if size:
            r.font.size = Pt(size)
        r.font.subscript = sub
        r.font.superscript = sup
    return par


def para(t, size=None, italic=False, bold=False):
    p = doc.add_paragraph()
    runs(p, t, size=size, italic=italic, bold=bold)
    return p


def h(t, lvl=1):
    x = doc.add_heading(level=lvl)
    runs(x, t, bold=True, italic=(lvl == 2))


def eq(t, n):
    p = doc.add_paragraph()
    p.paragraph_format.tab_stops.add_tab_stop(Inches(3.25), WD_TAB_ALIGNMENT.CENTER)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
    p.add_run("\t")
    runs(p, t)
    p.add_run("\t(S%d)" % n)


def table(cap, header, rows, widths=None, size=9):
    p = para("")
    runs(p, cap.split(". ", 1)[0] + ". ", bold=True, size=10)
    runs(p, cap.split(". ", 1)[1], size=10)
    p.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r, row in enumerate([header] + rows):
        for c, txt in enumerate(row):
            cell = t.cell(r, c)
            if widths:
                cell.width = Cm(widths[c])
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_after = Pt(1)
            cp.paragraph_format.line_spacing = 1.0
            runs(cp, str(txt), size=size, bold=(r == 0))
    doc.add_paragraph()


tp = doc.add_paragraph(style="Title")
runs(tp, "Supplementary Material for: " + C.TITLE, bold=True, size=14)
para(C.AUTHOR + " (ORCID " + C.ORCID + "), " + C.AFFIL, italic=True)
para("Contents: S1 lattice transfer functions of the simulated transport; S2 smoothing criterion and recoverability; "
     "S3 orientation statistics; S4 simulation and analysis protocol, including the frozen-settings record; S5 complete "
     "development and test results, with per-family intervals; S6 topology and defect results; S7 extensions "
     "(spatial matching of topological features, robustness to noise models, Au(110) case-study parameters, "
     "enhancement hotspots under finite resolution, false chirality from spectral templates); S8 code (description and full listing).")

# ------------------------------------------------------------------------------------------------ S1
h("S1. Lattice transfer functions of the simulated transport")
para("In the discrete-time kinetic Monte Carlo (KMC) model each molecule, at each step, leaves with probability p_{d} "
     "(and is replaced by a new arrival at a random site); if it stays, it hops to a random nearest neighbor with "
     "probability 1/2. The characteristic function "
     "of one step on the square lattice is")
eq("c(k) = 1/2 + (cos k_{x} + cos k_{y})/4 = 1 − λ_{k}/2,  λ_{k} = sin^{2}(k_{x}/2) + sin^{2}(k_{y}/2).", 1)
para("A molecule is counted once on arrival (step 0) and once after every further step for as long as it stays. The number of "
     "counted steps is geometric with mean 1/p_{d} (this is the mean residence counted with the entry step), and the number of "
     "completed displacement steps is one less, with mean (1 − p_{d})/p_{d}. The count at step *t* carries the displacement "
     "distribution of *t* steps with weight (1 − p_{d})^{*t*}; normalizing by the mean residence 1/p_{d},")
eq("H_{D}(k) = p_{d} Σ_{t≥0} (1 − p_{d})^{t} c^{t} = 1/[1 + (1 − p_{d})λ_{k}/(2p_{d})].", 2)
para("With p_{d} = 0.5/(4ℓ^{2} + 0.5), the mean number of completed steps is (1 − p_{d})/p_{d} = 8ℓ^{2}, and Eq. (S2) becomes "
     "H_{D} = 1/(1 + 4ℓ^{2}λ_{k}), Eq. ([#HD]) of the main text, exactly. Each step has mean-square displacement 1/2 (hop "
     "probability 1/2, unit length), so D = 1/8 site^{2} per step and ⟨r^{2}⟩ = 8ℓ^{2} × 1/2 = 4ℓ^{2} = 4Dτ with τ = 8ℓ^{2} "
     "displacement steps; the continuum residence time therefore corresponds to the completed steps, not to the counted steps. "
     "The small-*k* limit, λ_{k} ≈ k^{2}/4, gives 1/(1 + ℓ^{2}k^{2}) with ℓ^{2} = Dτ. For anisotropic hopping (probabilities "
     "p_{x}, p_{y} along the two axes, p_{x} + p_{y} = 1/2), c(k) = 1 − 2p_{x} sin^{2}(k_{x}/2) − 2p_{y} sin^{2}(k_{y}/2), and "
     "the choice p_{d}/(1 − p_{d}) = 1/[4(ℓ_{x}^{2} + ℓ_{y}^{2})], p_{x,y} = 2ℓ_{x,y}^{2}p_{d}/(1 − p_{d}) gives "
     "H_{D} = 1/[1 + 4(ℓ_{x}^{2} sin^{2}(k_{x}/2) + ℓ_{y}^{2} sin^{2}(k_{y}/2))], the lattice form of Eq. ([#aniso]). "
     "For the fixed-residence model every molecule takes exactly n = 8ℓ^{2} steps and is counted where it leaves:")
eq("H_{D}(k) = c^{n} = (1 − λ_{k}/2)^{8ℓ²} → exp(−ℓ^{2}k^{2}),", 3)
para("with the same mean-square displacement ⟨r^{2}⟩ = 4ℓ^{2}. In continuous time, a molecule that has resided for time *t* "
     "has a Gaussian displacement with characteristic function exp(−Dk^{2}t). Averaging over residence gives Eq. ([#subord]) of the "
     "main text: for population (snapshot) observables the weight is the normalized survival function φ(t) = P(T > t)/⟨T⟩, "
     "and for observables counted at departure it is the residence-time density. For exponential residence both equal "
     "e^{−t/τ}/τ and give 1/(1 + Dτk^{2}). Both weights integrate to one, so H_{D}(0) = 1 and the mean is preserved for "
     "any residence distribution.")
para("*Equilibrium.* If both enantiomers hop between sites with rates that obey detailed balance with respect to "
     "enantiomer-specific site energies, and exchange with a racemic reservoir at every site, the stationary state is the "
     "product Boltzmann state. Each site then holds the populations of Eq. ([#ee_site]) regardless of the hopping rates, so "
     "e^{loc} = e for any ℓ. The filter of Eq. ([#HD]) applies only when handedness is fixed at entry and does not re-equilibrate "
     "during migration.")

# ------------------------------------------------------------------------------------------------ S2
h("S2. Recoverability and the smoothing criterion")
para("Let y = e − ē with spectrum S, the measurement m = H y + η (white noise, variance σ^{2} per site), and a real "
     "filter F. By Parseval's theorem and the independence of Fourier modes of stationary fields, "
     "Cov(Fm, y) ∝ Σ S H F, Var(y) ∝ Σ S and Var(Fm) ∝ Σ (S H^{2} + σ^{2})F^{2}, with sums over k ≠ 0. This gives "
     "Eq. ([#rhoF]) of the main text. The Cauchy–Schwarz inequality, applied to the vectors (S H^{2} + σ^{2})^{1/2}F and "
     "S H (S H^{2} + σ^{2})^{−1/2}, shows that ρ_{F}^{2} is maximized by F ∝ S H/(S H^{2} + σ^{2}), which yields Eq. ([#rhoW]).")
para("For Gaussian smoothing F = exp(−s^{2}k^{2}/2), we have dF/d(s^{2}) = −k^{2}F/2 and d(F^{2})/d(s^{2}) = −k^{2}F^{2}. "
     "Differentiating ln ρ_{F}^{2} = 2 ln Σ S H F − ln Σ S − ln Σ (S H^{2} + σ^{2})F^{2} at s = 0 gives")
eq("∂ ln ρ_{F}^{2}/∂(s^{2}) = −Σ S H k^{2}/Σ S H + Σ (S H^{2} + σ^{2})k^{2}/Σ (S H^{2} + σ^{2}),", 4)
para("which is Eq. ([#smooth]). For a white arrangement measured without blur (S, H and σ^{2} constant), "
     "ln ρ_{F}^{2} = 2 ln Σ F − ln Σ F^{2} + const, both averages equal the unweighted mean of k^{2} over k ≠ 0, and the first "
     "derivative vanishes. Differentiating once more, with d⟨k^{2}⟩_{F}/d(s^{2}) = −Var_{F}(k^{2})/2 and "
     "d⟨k^{2}⟩_{F²}/d(s^{2}) = −Var_{F²}(k^{2}), gives at s = 0 "
     "d^{2} ln ρ_{F}^{2}/d(s^{2})^{2} = −Var(k^{2})/2 < 0, the variance being taken uniformly over k ≠ 0. Any small smoothing "
     "therefore lowers ρ_{F}^{2}.")
para("*Plug-in spectral rule.* The measured periodogram |m̂|^{2}/N is smoothed with a Gaussian of two wavenumber bins "
     "(periodic wrap) to give Ŝ_{m}. The noise variance is estimated from two repeat scans as σ̂^{2} = Var(m_{1} − m_{2})/2, "
     "and the signal spectrum as Ŝ_{y} = max(Ŝ_{m} − σ̂^{2}, 0). The rule evaluates Eq. ([#rhoF]) with S → Ŝ_{y}, H → 1 and "
     "σ^{2} → σ̂^{2} for each s_{C} in {0, 0.5, 1, 1.5, 2, 3, 4} and applies the maximizer to the first scan. "
     "The instrument and transport blur are not assumed known: Ŝ_{y} is an estimate of S H^{2}, and with H → 1 the rule "
     "estimates the best smoothing for the blurred signal itself. Every scorer was applied to the same single scan m_{1}; "
     "the repeat scan m_{2} served only to estimate σ̂^{2} for the bilateral filter, the plug-in Wiener filter and the rule.")

# ------------------------------------------------------------------------------------------------ S3
h("S3. Orientation statistics")
para("For θ_{j} = ±θ_{0} + δ_{j} with δ_{j} wrapped-normal of variance σ_{θ}^{2}, E[exp(*i*pδ)] = exp(−p^{2}σ_{θ}^{2}/2). "
     "Inside a domain z̄ → exp(±*i*pθ_{0}) exp(−p^{2}σ_{θ}^{2}/2), so R = exp(−p^{2}σ_{θ}^{2}/2). On a wall with equal "
     "numbers of both orientations z̄ → cos(pθ_{0}) exp(−p^{2}σ_{θ}^{2}/2). The handedness of a single molecule is "
     "classified by sgn sin(pθ). Its accuracy is P(0 < pθ < π) = Φ(θ_{0}/σ_{θ}) − Φ(−(π/p − θ_{0})/σ_{θ}) + (wrapped terms), "
     "which is 0.773 at θ_{0} = 15°, σ_{θ} = 20° (p = 2). The order information H_{χ} of Eq. ([#Hchi]) is the Kullback–Leibler "
     "divergence of the von Mises density with mean resultant length R from the uniform density. It is evaluated by solving "
     "A_{2}(κ) = I_{1}(κ)/I_{0}(κ) = R for κ by bracketed root finding. The plaquette winding number of Eq. ([#wind]) is computed on ψ = 2θ "
     "with each difference wrapped to (−π, π], so that a ±1/2 disclination of the director carries ψ-winding ±1.")
o = J("orient.json")
r = o["R_vs_noise"]
rows = [["%.0f" % s, "%.4f" % a, "%.4f" % b, "%.4f" % c, "%.4f" % d, "%.2f" % e, "%.2f" % f]
        for s, a, b, c, d, e, f in zip(r["sigma_deg"], r["interior_sim"], r["interior_theory"], r["boundary_sim"],
                                       r["boundary_theory"], r["info_interior_nats"], r["info_boundary_nats"])]
table("TABLE S1. Resultant length R inside domains and on walls (simulation with 2 × 10^{5} samples, and wrapped-normal theory) and "
      "order information H_{χ} (nats per molecule). θ_{0} = 15°, p = 2. At σ_{θ} = 0, H_{χ} diverges for perfect order; the "
      "finite tabulated value reflects the numerical cap on κ.",
      ["σ_{θ} (deg)", "R domain sim", "R domain theory", "R wall sim", "R wall theory", "H_{χ} domain", "H_{χ} wall"], rows)
ha = o["handedness_accuracy"]
rows = [[str(rad)] + ["%.3f" % ha["curves"][x][i] for x in ("2", "4", "8", "16")] for i, rad in enumerate(ha["radii"])]
table("TABLE S2. Handedness accuracy versus window radius *r* (window (2*r* + 1)^{2}) at σ_{θ} = 20°, for four domain sizes ξ.",
      ["*r*", "ξ = 2", "ξ = 4", "ξ = 8", "ξ = 16"], rows)

# ------------------------------------------------------------------------------------------------ S4
h("S4. Simulation and analysis protocol")
para("*Lattice and surfaces.* 128 × 128 periodic square lattice, unit spacing. Selective sites ΔE = 30 meV "
     "(e_{a} = tanh(ΔE/2k_{B}T) = 0.5257 at 298 K); other sites ΔE = 0. Islands: Gaussian white noise is smoothed with a "
     "periodic Gaussian of width ξ, and the top φN sites are taken (exact count). Networks: the φN sites with smallest "
     "|field| are taken. Dispersed (ξ = 0): φN sites chosen uniformly at random.")
para("*Independent test generators* (fixed before any development result was examined). Step edges: straight steps "
     "every 8 sites (uniform; 16 steps), or groups of three steps two sites apart with the groups 25 sites apart (bunched; "
     "15 steps, nearly the same mean density), random offset; along each row every step moves by ±1 site with "
     "probability 0.15 (meandering). Step-edge sites are selective. Voronoi grains: 1024 or 128 random seeds (periodic "
     "metric), each grain selective with probability 1/4. Ising domains: random initial spins, "
     "4 or 64 checkerboard Metropolis sweeps at *T* = 1.5*J*/*k*_{B} (below *T*_{c} ≈ 2.27). Up spins are selective.")
para("*Noise and scoring.* Two independent scans m_{1}, m_{2} = h_{M} ⊗ (H_{D} e) + η_{1,2} with η ~ N(0, σ^{2}), "
     "σ = e_{a}/Γ. Average precision (scikit-learn average_precision_score) ranks sites by score against the binary "
     "selective-site mask. Each test map comes from a new realization of its generator, so the 540 maps are independent "
     "and resampling maps is resampling realizations. Bootstrap: 4000 percentile resamples of the paired differences "
     "between scorers, for all 540 maps and separately for the 90 maps of each family.")
fz = J("frozen_settings.json")
para("*Frozen-settings record.* The file frozen_settings.json was written by the 'freeze' stage on " + fz["frozen_at"] +
     " (local time), after the development stage and before the test stage. The test stage refuses to run if "
     "test_results.json already exists, and the freeze stage refuses to overwrite its record. The record is reproduced "
     "verbatim:")
p = doc.add_paragraph()
rr = p.add_run(json.dumps({k: v for k, v in fz.items()}, indent=1))
rr.font.name = "Consolas"
rr.font.size = Pt(8)
p.paragraph_format.line_spacing = 1.0

# ------------------------------------------------------------------------------------------------ S5
h("S5. Development and test results")
S = J("summary.json")
meths = ["raw", "box3", "gauss1.0", "bilateral", "wiener_plugin", "spectral_rule", "wiener_oracle"]
names = ["raw", "3×3 box", "Gauss s_{C}=1", "bilateral", "plug-in Wiener", "spectral rule", "oracle Wiener"]
rows = []
for key, v in S["dev_family_means"].items():
    phi, xi = key.replace("phi=", "").split(",xi=")
    rows.append([phi, xi] + ["%.3f" % v[m] for m in meths])
table("TABLE S3. Development family: mean average precision per (φ, ξ), averaged over Γ, ℓ, s_{M} and six realizations "
      "(48 maps per row). The oracle Wiener filter uses the true spectrum and transfer function and is not attainable "
      "in practice.", ["φ", "ξ"] + names, rows, size=8)
dm = fz["dev_mean_ap"]
table("TABLE S4. Development family: overall mean average precision of every scorer (1440 maps).",
      ["scorer", "mean AP"], [[k, "%.4f" % v] for k, v in dm.items()])
T = S["test"]
rows = [[f.replace("_", " "), "%.3f" % T["phi_per_family"][f]] + ["%.3f" % T["per_family"][f][m] for m in meths[:-1]]
        for f in T["per_family"]]
rows.append(["all families", ""] + ["%.3f" % T[m]["mean_ap"] for m in meths[:-1]])
table("TABLE S5. Independent test families, frozen settings, evaluated once: mean average precision (90 maps per family; "
      "540 in all).", ["family", "φ"] + names[:-1], rows, size=8)
rows = []
for m, lab in zip(["raw", "box3", "gauss1.0", "bilateral", "wiener_plugin"], names[:5]):
    d = T["rule_minus_" + m]
    rows.append([lab, "%+.4f" % d["mean"], "%+.4f to %+.4f" % tuple(d["ci95"]), str(d["wins"]), str(d["losses"]),
                 str(d["n"] - d["wins"] - d["losses"])])
table("TABLE S6. Paired differences in average precision, spectral rule minus each comparator, on the test families "
      "(95% bootstrap intervals; ties are |ΔAP| below 10^{−9}).",
      ["comparator", "mean ΔAP", "95% CI", "wins", "losses", "ties"], rows)
para("Smoothing-sign agreement (development): the sign of the change in squared correlation predicted by Eq. ([#rhoF]) for "
     "Gaussian smoothing with s_{C} = 1 agreed with the sign of the observed change in average precision in %d of %d maps "
     "with |ΔAP| > %.3f (of %d maps in all)." % (S["dev_sign_agreement"]["agree"], S["dev_sign_agreement"]["n"],
                                                  S["dev_sign_agreement"]["threshold"], S["dev_sign_agreement"]["n_all"]))

# ------------------------------------------------------------------------------------------------ S6
h("S6. Topology and defect results")
tp_ = S["topology"]
rows = []
for g in ("islands", "network", "dispersed"):
    v = tp_[g]
    rows.append([g, str(v["n"]), "%.3f–%.3f" % tuple(v["rho2_range"]), "%.1f" % v["mean_intrinsic_b0"],
                 "%.1f" % v["mean_intrinsic_b1"], "%.3f" % v["median_ratio_components"], str(v["within_20pct_components"]),
                 "%.3f" % v["median_ratio_loops"], str(v["within_20pct_loops"]), str(v["guarantee_applies"]),
                 "%.3f" % v["bottleneck0_median_over_ea"]])
table("TABLE S7. Persistent-homology recovery from the affinely matched Wiener estimate (ℓ = 0–3, s_{M} = 0–2, "
      "Γ = 2, 4, 8, three realizations). Ratios are recovered/intrinsic numbers of features with persistence > e_{a}/2. "
      "'Guarantee' counts conditions with ‖ê − e‖_{∞} < e_{a}/2. Minimum sup-norm error over all conditions: %.3f e_{a}; "
      "the stability bound held in every condition." % tp_["min_sup_over_ea"],
      ["geometry", "n", "ρ_{W}^{2} range", "β_{0} intr.", "β_{1} intr.", "median β_{0} ratio", "β_{0} within 20%",
       "median β_{1} ratio", "β_{1} within 20%", "guarantee", "median d_{B}/e_{a} (H_{0})"], rows, size=7.5)
d = o["defects"]
rows = []
for sg, res in d["results"].items():
    for rad, v in res.items():
        rows.append([sg, rad, "%d/%d" % (v["planted_found"], v["planted_total"]), str(v["spurious_defects"]),
                     str(v["winding_on_walls"]), "%.3f" % v["mean_R_interior"], "%.3f" % v["mean_R_wall"]])
table("TABLE S8. Disclination detection versus coarse-graining radius (window mean of exp(2*i*θ) of radius *r*; "
      "six planted ±1/2 disclinations; ξ = 8). At *r* = 0 the R columns are trivially 1 (a single molecule).",
      ["σ_{θ} (deg)", "*r*", "planted found", "spurious", "charged wall plaquettes", "mean R domain", "mean R wall"],
      rows, size=8)

# ------------------------------------------------------------------------------------------------ S7
h("S7. Extensions")
X = J("summary_ext.json")
para("*Per-family intervals.* Table S9 breaks the paired comparison of the test down by family. Development results for "
     "all 1440 maps are in Table S4.")
rows = []
for fam, v in X["test_stratified"].items():
    for m, lab in (("raw", "raw"), ("gauss1.0", "Gauss s_{C}=1"), ("wiener_plugin", "plug-in Wiener")):
        d = v["rule_minus_" + m]
        rows.append([fam.replace("_", " "), lab, "%+.3f" % d["mean"], "%+.3f to %+.3f" % tuple(d["ci95"]),
                     "%d/%d/%d" % (d["wins"], d["losses"], d["n"] - d["wins"] - d["losses"])])
table("TABLE S9. Spectral rule minus comparator, per test family (90 maps each; 95% percentile bootstrap intervals, "
      "4000 resamples; wins/losses/ties, ties are |ΔAP| ≤ 10^{−9}).",
      ["family", "comparator", "mean ΔAP", "95% CI", "W/L/T"], rows, size=8)
para("*Spatial matching of topological features* (Fig. S1). Components of the intrinsic selective set and of the "
     "affinely matched Wiener estimate thresholded at e_{a}/2 were labeled with periodic connectivity; a component is "
     "matched when its intersection-over-union with some component of the other map is at least 0.5. Holes are the "
     "components of the complements.")
rows = []
for g, v in X["topomatch"].items():
    f = lambda x: "—" if x is None else "%.2f" % x
    rows.append([g, str(v["n"]), f(v["comp_recall"]), f(v["comp_precision"]), f(v["hole_recall"]),
                 f(v["hole_precision"]), str(v["n_rho2_ge_0.6"]), f(v["comp_recall_rho2_ge_0.6"]),
                 f(v["comp_precision_rho2_ge_0.6"])] +
                [f(v["within20_by_threshold"][t]) for t in ("0.25", "0.50", "0.75")])
table("TABLE S10. Spatial recovery of components and holes (mean recall and precision at IoU ≥ 0.5), and the fraction of "
      "conditions whose count of persistent components lies within 20% of the intrinsic count for three persistence "
      "thresholds (fractions of e_{a}).",
      ["geometry", "n", "comp. recall", "comp. precision", "hole recall", "hole precision", "n (ρ_{W}^{2} ≥ 0.6)",
       "comp. recall (ρ_{W}^{2} ≥ 0.6)", "comp. precision (ρ_{W}^{2} ≥ 0.6)", "within 20%, 0.25", "within 20%, 0.50",
       "within 20%, 0.75"], rows, size=7)
pic = doc.add_paragraph()
pic.add_run().add_picture(os.path.join(RES, "..", "figs", "FigS1_topology_matching.png"), width=Inches(6.5))
para("FIG. S1. (a) Component recall (circles) and precision (crosses) versus ρ_{W}^{2}; (b) the same for holes; (c) "
     "fraction of conditions with the persistent-component count within 20% of the intrinsic count, for persistence "
     "thresholds e_{a}/4, e_{a}/2 and 3e_{a}/4.", size=10)
para("*Robustness to noise models* (post hoc; not part of the frozen test). Same six families, Γ = 1, ℓ = 1, s_{M} = 0, "
     "five realizations per family and model (30 maps per model), frozen scorer settings, noise variance estimated from "
     "two repeat scans.")
rows = []
for model, v in X["noise"].items():
    rows.append([model.replace("_", " ")] + ["%.3f" % v["mean_ap"][m] for m in
                ("raw", "box3", "gauss1.0", "bilateral", "wiener_plugin", "spectral_rule")] +
                ["%+.3f" % v["rule_minus_raw"], "%d/%d/%d" % (v["wins"], v["losses"], v["n"] - v["wins"] - v["losses"]),
                 "%.2f" % v["rule_s0_frac"]])
table("TABLE S11. Mean average precision under four noise models of equal variance; spectral rule minus raw, "
      "wins/losses/ties against raw, and the fraction of maps on which the rule chose no smoothing.",
      ["noise", "raw", "3×3 box", "Gauss 1", "bilateral", "plug-in Wiener", "rule", "rule − raw", "W/L/T", "s_{C} = 0"],
      rows, size=8)
A = X["au110"]
para("*Au(110)-(1 × 2) case-study parameters.* Geometry: fcc Au lattice constant a = 0.408 nm, spacing along the [1−10] "
     "troughs a/√2 = 0.288 nm, trough spacing 2a = 0.816 nm. Kinetics: hop rate along the troughs ν exp(−E_{diff}/k_{B}T) "
     "with ν = 10^{13} s^{−1} (assumed), D_{∥} = νa_{∥}^{2}exp(−E_{diff}/k_{B}T), D_{⊥} = D_{∥}/A_{D}, lifetime "
     "τ = ν^{−1}exp(E_{des}/k_{B}T), observation window t_{obs} = 1000 s with constant deposition, so the residence-age "
     "weights are exp(−t/τ) on [0, t_{obs}] [Eq. ([#subord])]. Coarse-grained sites of 0.5 nm; probes as Gaussians of the "
     "stated FWHM; Γ = 2. No barrier for cysteine on Au(110) is known to us; E_{diff}, E_{des} and A_{D} are swept. Table "
     "S12 lists the hopping barrier at which ℓ_{⊥} equals a domain size ξ when desorption is negligible, "
     "E_{diff}^{*} = k_{B}T ln[νa_{∥}^{2}t_{obs}/(2A_{D}ξ^{2})].")
rows = []
for k, v in A["E_crit"].items():
    T_, xi_, A_ = [x.split("=")[1] for x in k.split(",")]
    rows.append([T_, xi_, A_, "%.3f" % v])
table("TABLE S12. Hopping barrier E_{diff}^{*} (eV) below which the transverse transport length exceeds ξ during a "
      "1000 s observation (ν = 10^{13} s^{−1}).", ["T (K)", "ξ (nm)", "A_{D}", "E_{diff}^{*} (eV)"], rows)


# ---- v1.2: finite resolution and template errors
para("*Enhancement hotspots under finite resolution* (stage psf). The probe blurs h_{M} ⊗ (Gc_{L}) and h_{M} ⊗ (Gc_{D}) "
     "before white noise is added to each of 64 channels and the spectra are unmixed (δ = 8, γ = 3, islands ξ = 4, "
     "φ = 0.25; ten realizations per condition, three hotspot correlation lengths ξ_{G} = 1, 2, 4 pooled for CV(G) > 0). "
     "Bias is the rms difference between the noiseless ratio R_{0} = h_{M} ⊗ (Ge)/h_{M} ⊗ G and h_{M} ⊗ e, relative "
     "to the standard deviation of h_{M} ⊗ e. Imprint is the squared correlation with h_{M} ⊗ G.")
PS_ = X["psf"]["by_sM_cv"]
rows = []
for k, v in PS_.items():
    sM_, cv_ = [x.split("=")[1] for x in k.split(",")]
    rows.append([sM_, cv_, "%.3f" % v["ratio_bias_rel"]] +
                ["%.3f" % v[m]["ap"] for m in ("single_band", "difference", "ratio", "difference_smoothed", "ratio_smoothed")] +
                ["%.3f" % v[m]["c2_G"] for m in ("difference_smoothed", "ratio_smoothed")])
table("TABLE S13. Average precision of five readouts under probe blur s_{M} and enhancement heterogeneity CV(G); bias of "
      "the noiseless ratio; hotspot imprint of the two smoothed readouts.",
      ["s_{M}", "CV(G)", "ratio bias", "AP band", "AP diff.", "AP ratio", "AP diff. sm.", "AP ratio sm.",
       "imprint diff. sm.", "imprint ratio sm."], rows, size=7)
para("*False chirality from spectral templates* (stage templates). Templates split by δ_{a} = 2 (γ = 3). Null: true "
     "spectra identical; genuine: true spectra equal to the templates. Nuisances as in the Methods of the paper; strength is "
     "CV(G) for hotspots, in units of γ for the offset and the shift field, and in units of the band peak for the background slope. "
     "Spread is the standard deviation of the smoothed difference map; nuisance is its squared correlation with the "
     "nuisance field (G, the shift field or the slope field).")
TP_ = X["templates"]
rows = []
for k, v in TP_.items():
    kind, a, case = k.split(",")
    rows.append([kind.replace("_", " "), a, case, "%.3f" % v["difference_smoothed"]["ap"], "%.3f" % v["ratio_smoothed"]["ap"],
                 "%.3f" % v["difference_smoothed"]["sd"], "%.3f" % v["difference_smoothed"]["c2_nuis"],
                 "%.3f" % v["ratio_smoothed"]["c2_nuis"], "%.3f" % v["c2_cm_cp"]])
table("TABLE S14. Template errors: AP of the smoothed difference and smoothed ratio, spread of the smoothed difference "
      "map, squared correlation with the nuisance field, and squared correlation between c_{−} and c_{+} (ten maps per row).",
      ["nuisance", "strength", "truth", "AP diff. sm.", "AP ratio sm.", "spread", "nuisance diff. sm.",
       "nuisance ratio sm.", "c_{−} vs c_{+}"], rows, size=7)
pic = doc.add_paragraph()
pic.add_run().add_picture(os.path.join(RES, "..", "figs", "FigS2_psf_templates.png"), width=Inches(6.5))
para("FIG. S2. (a) AP of the smoothed difference (solid) and smoothed ratio (dashed) versus probe width for CV(G) = 1 and "
     "2. (b) Relative error of the noiseless ratio against the blurred intrinsic map. (c) Spread of the smoothed difference "
     "map with identical true spectra under a uniform band offset with hotspots, a band-shift field and a sloped "
     "background, against the spread for genuine contrast (dashed) and for noise alone (dotted).", size=10)

# ------------------------------------------------------------------------------------------------ S8
h("S8. Code")
para("The calculations use Python 3.11.9 with NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, Numba 0.68.1, GUDHI 3.13.0 "
     "and Matplotlib 3.11.1 (pinned in requirements.txt). Six files reproduce every number and figure:")
for f, d_ in (("cd_core.py", "surfaces, transfer functions, filters, scorers, KMC, orientation and topology routines"),
              ("run_experiments.py", "stages baseline, kmc, detect, dev, freeze, test, orient, topo and readout; each writes a JSON "
                                     "file to results/"),
              ("make_figures.py", "Figs. 1–6 and summary.json (bootstrap intervals and summaries)"),
              ("cd_ext.py", "anisotropic transfer function and KMC, ribbon arrays, Au(110) residence model, spectroscopic "
                            "bands and unmixing, enhancement fields, periodic component matching"),
              ("run_extensions.py", "stages aniso, ribbons, au110, spectro, topomatch, noise, racemic, psf and templates"),
              ("make_figures_ext.py", "Figs. 7, 8, S1, S2 and summary_ext.json")):
    para("• " + f + ": " + d_)
para("The code, results and build scripts are archived at https://doi.org/" + C.CODE_DOI + " and available at "
     "https://github.com/sandlerleon/chiral-adsorption-domains (release v[[VERSION]]). Run order: python run_experiments.py "
     "baseline kmc detect dev freeze test orient topo readout; python make_figures.py; python run_extensions.py aniso "
     "ribbons au110 spectro topomatch noise racemic psf templates; python make_figures_ext.py. On an Intel Core i7-4770 (3.4 GHz) the "
     "first command took 9 min 57 s and the extensions [[EXT_RUNTIME]]. The test stage runs only once by design: delete "
     "nothing, but move test_results.json aside to rerun. The full listing follows.".replace("[[VERSION]]", C.VERSION)
     .replace("[[EXT_RUNTIME]]", C.EXT_RUNTIME))
FILES = ("cd_core.py", "run_experiments.py", "make_figures.py", "cd_ext.py", "run_extensions.py", "make_figures_ext.py")
for i_, f in enumerate(FILES):
    h("S8.%d %s" % (i_ + 1, f), 2)
    src = open(os.path.join(CODE, f), encoding="utf8").read()
    for line in src.splitlines():
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        rr = p.add_run(line if line else " ")
        rr.font.name = "Consolas"
        rr.font.size = Pt(7)
doc.save(OUT)
print("saved", OUT)
