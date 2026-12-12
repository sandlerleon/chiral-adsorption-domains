# -*- coding: utf-8 -*-
"""Manuscript content (The Journal of Chemical Physics, Article; special topic "Emerging Frontiers in Surface
Spectroscopy and Microscopy"). Markup: *italic*, _{sub}, ^{sup}, [@key,key] citations (AIP numbered, superscript)."""

TITLE = ("Survival of contrast, orientational order, and topology of chiral adsorption domains under surface transport "
         "and finite-resolution measurement")
AUTHOR = "Leon Sandler"
AFFIL = "Independent Researcher, Northbrook, Illinois 60062, USA"
EMAIL = "sandler.leon@gmail.com"
ORCID = "0009-0007-4584-808X"
CODE_DOI = "10.5281/zenodo.25110558"
GITHUB = "https://github.com/sandlerleon/chiral-adsorption-domains"
ARTICLE_TYPE = "Article"
SPECIAL_TOPIC = "Special Topic: Emerging Frontiers in Surface Spectroscopy and Microscopy"

ABSTRACT = (
    "Two chiral surfaces can carry identical distributions of enantioselective adsorption energies, and hence the "
    "same equilibrium enantiomeric excess, yet arrange their selective sites in compact islands, dispersed sites or "
    "connected networks. We ask which features of the arrangement survive molecular transport and finite-resolution "
    "measurement. For selection at the point of entry followed by enantiomer-independent transport, the local "
    "enantiomeric excess is the intrinsic site map filtered by the Laplace transform of the residence-time distribution, "
    "a Lorentzian in wavenumber for exponential residence; kinetic Monte Carlo confirms this within sampling noise, and equilibrated "
    "layers are not blurred. Adding an instrument point-spread function and "
    "detector noise gives closed-form expressions for the fraction of the arrangement recoverable by any linear filter "
    "and a Gaussian-channel bound on its information. These expressions predict the sign of the effect of smoothing on "
    "site-level average precision in 1322 of 1330 simulated conditions: smoothing helps compact domains and harms "
    "dispersed sites unless transport or the instrument has already blurred them. With settings frozen beforehand, a "
    "spectral rule that chooses the smoothing from the data alone never lost to the unprocessed map on six independent "
    "surface families. At molecular resolution, the local resultant length of adsorbate orientations separates mirror "
    "domains from their walls, and winding numbers separate walls, which carry no charge, from disclinations, which "
    "survive coarse-graining while noise-induced defects do not. Persistent homology shows that components of compact "
    "islands survive measurement, whereas networks fragment but keep their loops; the sup-norm stability bound "
    "guaranteed survival in only 9 of 405 conditions.")

KEYWORDS = ("enantioselective adsorption; chiral surfaces; surface diffusion; kinetic Monte Carlo; scanning tunneling "
            "microscopy; tip-enhanced Raman spectroscopy; image reconstruction; Wiener filter; persistent homology; "
            "topological defects")

B = []
h1 = lambda t: B.append(("h1", t))
h2 = lambda t: B.append(("h2", t))
p = lambda t: B.append(("p", t))
eq = lambda t, n: B.append(("eq", t, n))
fig = lambda f, c: B.append(("fig", f, c))
table = lambda c, h, r, w, note="": B.append(("table", c, h, r, w, note))

# =====================================================================================================================
h1("I. INTRODUCTION")
p("Chiral crystal surfaces adsorb the two enantiomers of a molecule with different free energies, and the selectivity "
  "is concentrated at steps, kinks and other sites of low symmetry.[@hazen2001,hazensholl2003,sholl2001,power2002] "
  "Molecular-resolution imaging has made the spatial side of this chemistry visible: scanning tunneling microscopy "
  "(STM) resolves the handedness of individual adsorbates and of their assemblies,[@kuhnle2002,lorenzo2000,raval2009,ernst2012] "
  "tip-enhanced Raman spectroscopy (TERS) maps vibrational signatures with nanometer and even sub-nanometer "
  "resolution,[@stockle2000,zhang2013,lee2019] nanoscale infrared methods reach tens of "
  "nanometers,[@huth2012,dazzi2017] and chiral second-order nonlinear spectroscopies report the handedness of an "
  "interface over an optical spot.[@shen1989,petralli1993,belkin2005] Questions about chiral surfaces, from "
  "enantioselective heterogeneous catalysis to the role of minerals in the origin of biological "
  "homochirality,[@gellman2010,hazensholl2003,blackmond2004,ozturk2023sa] are therefore increasingly asked of maps "
  "rather than of averages.")
p("A map, however, is not the surface. Between the intrinsic arrangement of selective sites and a measured image stand "
  "at least three operations: molecules move before they are observed or react, the instrument has a finite "
  "point-spread function, and the detector adds noise. Postprocessing then adds a fourth, usually some smoothing. "
  "Each operation removes spatial information, and they do not remove the same information. This paper asks a "
  "concrete question: if two surfaces share the same multiset of local adsorption energies, and hence the same "
  "equilibrium enantiomeric excess (ee), but arrange their selective sites differently, which features of the "
  "arrangement can still be recovered after transport and measurement, and by what processing?")
p("Three descriptions of the arrangement are used, because they answer different questions. The first is spectral: "
  "the arrangement determines the spatial power spectrum of the site map, of which the global ee is only the "
  "zero-wavenumber component. The second is orientational: at molecular resolution, the orientations of the adsorbates "
  "carry the handedness of their domains, and local order parameters from directional statistics[@mardia2000] "
  "distinguish domains, domain walls and defects. The third is topological: connected components and loops of the "
  "selective set, followed over all thresholds by persistent homology,[@edelsbrunner2002,cohensteiner2007] and winding "
  "numbers of the orientation field.[@mermin1979,chaikin1995] The contributions are: (i) a derivation of the transport "
  "transfer function for selection at entry followed by enantiomer-independent transport, verified by kinetic Monte "
  "Carlo (KMC), together with the statement that equilibrium transport does not blur; (ii) closed-form linear "
  "recoverability, an information bound and a criterion for when smoothing helps, tested against simulation and then "
  "against six independent surface families with settings frozen beforehand; (iii) the orientational and topological "
  "descriptors, including a test of whether the stability theorem of persistent homology predicts which features "
  "survive. All evidence is computational; the predictions for experiments are collected in Sec. V.")

# =====================================================================================================================
h1("II. THEORY")
h2("A. Independent-site baseline")
p("Let ΔE_{i} be the difference between the adsorption free energies of enantiomers A and B at site *i*, positive when "
  "A is favored. A site in equilibrium with a racemic solution holds an adsorbed population with local enantiomeric excess")
eq("e_{i} = tanh(ΔE_{i} / 2k_{B}T),", 1)
p("and the adsorbed layer as a whole has")
eq("ee_{ads} = Σ_{i} n_{i}e_{i} / Σ_{i} n_{i},", 2)
p("with n_{i} the occupancy of site *i* (equal occupancy is assumed throughout). Equation (2) is invariant under any "
  "permutation of the sites, so two surfaces with the same multiset of energies have the same ee_{ads} however the sites "
  "are arranged. At T = 298 K a uniform surface with ΔE = 10, 20 or 30 meV has e = 0.192, 0.371 or 0.526. Gaussian "
  "disorder of standard deviation σ_{χ} lowers ee_{ads} only at second order, ee_{ads} ≈ tanh *a* − (σ_{χ}/2k_{B}T)^{2} "
  "sech^{2} *a* tanh *a* with *a* = ΔĒ/2k_{B}T; at ΔĒ = 20 meV, σ_{χ} = 16 meV lowers ee_{ads} from 0.371 to 0.344. The "
  "global ee is thus a weak witness of disorder and no witness of arrangement, which motivates the spatial descriptions "
  "that follow.")
h2("B. Arrangement as a spectrum")
p("On an *L* × *L* periodic lattice with unit spacing and *N* = *L*^{2} sites, write ê(**k**) = Σ_{**r**} e(**r**) "
  "exp(−*i***k**·**r**) and define the spectrum S(**k**) = ⟨|ê(**k**) − ê_{0}(**k**)|^{2}⟩/*N* of the mean-subtracted map, "
  "normalized so that white noise of variance σ^{2} has S = σ^{2}. The global ee is ê(0)/*N*; the arrangement lives "
  "entirely in S at **k** ≠ 0. A selective-site fraction φ with contrast e_{a} fixes Σ_{**k**≠0} S/*N* = e_{a}^{2}φ(1 − φ), "
  "so arrangements with the same energies differ only in how this fixed variance is distributed over wavenumbers "
  "[Fig. 1(d)]: dispersed sites spread it uniformly, and compact domains of correlation length ξ_{c} concentrate it "
  "below |**k**| ≈ 1/ξ_{c}.")
h2("C. Transport: selection at entry, enantiomer-independent migration")
p("Consider molecules that arrive at a uniform rate *J* per site, acquire their handedness at the site of entry, with "
  "probability (1 + e_{i})/2 of being A, then migrate without further discrimination with surface diffusion coefficient "
  "*D*,[@barth2000,alanissila2002] and leave (desorb or react) with a residence-time distribution of mean τ. The "
  "assumption is physical for enantioselective sticking or for products formed at selective sites that then migrate; "
  "what it excludes is re-selection along the path. With δ = ρ_{A} − ρ_{B} and exponential residence, the steady state "
  "satisfies")
eq("0 = D∇^{2}δ − δ/τ + J e(**r**),", 3)
p("while the total density ρ_{A} + ρ_{B} = *J*τ is uniform. The local ee of the adsorbed population, "
  "e^{loc} = δ/(ρ_{A} + ρ_{B}), is therefore the intrinsic map passed through a linear filter,")
eq("ê^{loc}(**k**) = H_{D}(**k**) ê(**k**),", 4)
p("whose transfer function is that of the screened Poisson equation,")
eq("H_{D}(**k**) = 1/(1 + ℓ^{2}k^{2}),  ℓ^{2} = Dτ,  [lattice: 1/(1 + 4ℓ^{2}λ_{**k**}), λ_{**k**} = sin^{2}(k_{x}/2) + sin^{2}(k_{y}/2)].", 5)
p("Its real-space kernel is K_{0}(r/ℓ)/2πℓ^{2} in the continuum, with a logarithmic cusp at the origin and an "
  "exponential tail. The general form follows by superposing diffusion over residence times. For an observable "
  "counted while molecules reside on the surface,")
eq("H_{D}(**k**) = ∫_{0}^{∞} φ(t) exp(−Dk^{2}t) dt,", 6)
p("where φ(*t*) is the survival function of the residence time normalized to unit integral; for an observable counted "
  "at the moment molecules leave, φ is replaced by the residence-time density. Exponential residence gives Eq. (5) for "
  "both. A fixed residence time τ gives a Gaussian kernel, exp(−ℓ^{2}k^{2}), for released molecules. Two consequences "
  "are exact. First, H_{D}(0) = 1, so transport preserves the global ee for any arrangement and any residence-time "
  "distribution. Second, the shape of the kernel is a measurable property of the kinetics, not a free modeling choice. "
  "On a curved or faceted surface the Fourier modes are replaced by eigenfunctions ψ_{n} of the Laplace–Beltrami "
  "operator, −Δ_{Σ}ψ_{n} = λ_{n}ψ_{n}, and the same derivation gives e^{loc} = Σ_{n} a_{n}ψ_{n}/(1 + ℓ^{2}λ_{n}) for "
  "e = Σ_{n} a_{n}ψ_{n}, so the analysis below carries over with λ_{n} in place of k^{2}.")
p("The blurring is a nonequilibrium effect. If, instead, each enantiomer equilibrates with the site energies while it "
  "migrates (hopping rates obeying detailed balance with enantiomer-specific binding), the stationary state is the local "
  "Boltzmann distribution, Eq. (1) holds site by site, and e^{loc} = e for any ℓ. Transport erases the arrangement from "
  "a map only when selection and migration are separated in time, as in the entry-selection model.")
h2("D. Measurement, linear recoverability and information")
p("The measured map is taken to be a signal linear in the local ee, observed through a point-spread function of rms "
  "width s_{M} and corrupted by white detector noise of variance σ^{2} per site,")
eq("m = h_{M} ⊗ e^{loc} + η,  H(**k**) = H_{D}(**k**) exp(−s_{M}^{2}k^{2}/2),", 7)
p("and Γ = e_{a}/σ denotes the contrast-to-noise ratio of a single site. Linearity in ee holds for a molecule-resolved "
  "handedness count, for vibrational bands of diastereomeric complexes formed with a chiral probe, and, to first order "
  "in the chiral susceptibility, for the interference terms measured in chiral second-harmonic and sum-frequency "
  "generation.[@petralli1993,belkin2005] For any real filter *F* applied to *m*, the expected squared correlation between "
  "the filtered map and the intrinsic map is")
eq("ρ_{F}^{2} = [Σ_{**k**≠0} S H F]^{2} / {Σ_{**k**≠0} S · Σ_{**k**≠0} (S H^{2} + σ^{2}) F^{2}}.", 8)
p("It is maximized by the Wiener filter F_{W} = S H/(S H^{2} + σ^{2}),[@wiener1949] which gives the recoverable fraction "
  "of the arrangement variance")
eq("ρ_{W}^{2} = Σ_{**k**≠0} [S^{2}H^{2}/(S H^{2} + σ^{2})] / Σ_{**k**≠0} S.", 9)
p("Because the linear minimum-mean-square-error estimator depends on second moments only, Eq. (9) is exact for the best "
  "shift-invariant linear estimate of any stationary arrangement, binary or continuous. A complementary, nonlinear "
  "limit is the mutual information between arrangement and measurement. For a Gaussian input with spectrum S,")
eq("I_{G} = (1/2N) Σ_{**k**≠0} log_{2}[1 + S H^{2}/σ^{2}]  bits per site,", 10)
p("and since a Gaussian input maximizes the mutual information of an additive Gaussian channel for a given input "
  "covariance,[@cover2006] I_{G} bounds the information that any processing can extract about the arrangement of a "
  "binary map with the same spectrum; the entropy of the binary map itself, 0.811 bits per site for φ = 0.25, is a "
  "second ceiling.")
p("Equation (8) also says when smoothing helps. For a Gaussian smoothing filter F = exp(−s_{C}^{2}k^{2}/2),")
eq("∂ ln ρ_{F}^{2} / ∂(s_{C}^{2}) |_{sC=0} = ⟨k^{2}⟩_{SH²+σ²} − ⟨k^{2}⟩_{SH},", 11)
p("where ⟨k^{2}⟩_{*w*} = Σ *w*k^{2}/Σ *w*. Smoothing improves the map if the measured power sits at higher wavenumbers "
  "than the signal power that correlates with the truth. White noise always pushes the first average up; a white "
  "arrangement (dispersed sites, S constant) measured without blur makes the two averages equal, and the second-order "
  "term then makes any smoothing harmful. The criterion depends on the measured spectrum, not on the intrinsic "
  "arrangement alone: dispersed sites that transport or the instrument has already blurred have a low-pass SH and "
  "benefit from smoothing.")
h2("E. Orientational order at molecular resolution")
p("When individual adsorbates are resolved, a second channel becomes available: their orientations. Chiral adlayers "
  "commonly form mirror domains rotated by ±θ_{0} relative to a substrate direction.[@lorenzo2000,raval2009,ernst2012] "
  "For molecules with *p*-fold symmetry about the surface normal (*p* = 2 for head–tail symmetric adsorbates), the "
  "local order at site *i* is the resultant length of the angle-multiplied orientations over a window W_{i},")
eq("z̄_{i} = |W_{i}|^{−1} Σ_{j∈Wi} exp(*i*pθ_{j}),  R_{i} = |z̄_{i}|.", 12)
p("For libration that is wrapped-normal with standard deviation σ_{θ}, the ensemble value is R = exp(−p^{2}σ_{θ}^{2}/2) "
  "inside a domain and R = |cos pθ_{0}| exp(−p^{2}σ_{θ}^{2}/2) on a wall where both mirror orientations are equally "
  "represented, while sgn Im z̄_{i} estimates the local handedness. Following directional statistics,[@mardia2000,banerjee2005] "
  "the von Mises concentration κ with I_{1}(κ)/I_{0}(κ) = R defines the information held in the local order,")
eq("H_{χ} = ln 2π − [ln(2πI_{0}(κ)) − κI_{1}(κ)/I_{0}(κ)]  nats per molecule,", 13)
p("the entropy deficit relative to uniformly random orientations. It is a statistical, not a thermodynamic, entropy, "
  "and as a monotone function of R it adds units rather than new ranking information; for feature vectors on "
  "S^{*d*−1} the ratio I_{*d*/2}(κ)/I_{*d*/2−1}(κ) replaces I_{1}/I_{0}.[@banerjee2005] Low R does not distinguish a "
  "domain wall from a topological defect. The winding number of ψ = pθ around each elementary plaquette,")
eq("q = (1/2πp) Σ_{plaquette} wrap(ψ_{j+1} − ψ_{j}),", 14)
p("does: it is zero on a wall between mirror domains and ±1/2 at a disclination of a head–tail symmetric "
  "director.[@mermin1979,chaikin1995] A continuum description of the orientation field would add an elastic (nonlinear "
  "sigma-model) energy (K/2)|∇**n**|^{2} for **n** on S^{1}; it is not needed for the descriptors used here, which are "
  "computed from measured angles.")
h2("F. Topology of the selective set")
p("For a field *f* on the lattice, the superlevel sets {*f* ≥ α} change their connected components (counted by β_{0}) "
  "and loops (β_{1}) as α decreases; persistent homology records each feature's birth and death "
  "levels.[@edelsbrunner2002,wagner2012] Features of the intrinsic binary map are born at e_{a} and die at 0. Diagrams "
  "of two fields on the same lattice obey the stability theorem[@cohensteiner2007]")
eq("d_{B}(D(f), D(g)) ≤ ‖f − g‖_{∞},", 15)
p("so every intrinsic feature is guaranteed a partner in the estimate if ‖ê − e‖_{∞} < e_{a}/2. For the noise-free "
  "transported and blurred field the worst case is ‖h ⊗ e − e‖_{∞} ≤ e_{a}[1 − K(0)], with K(0) the weight of the "
  "combined kernel at its own site; for exponential transport K(0) = 0.254, 0.094 and 0.031 at ℓ = 1, 2 and 4, so the "
  "guarantee is lost by ℓ ≈ 1 even before noise is added. Section IV F tests whether this sufficient condition is also a "
  "useful predictor.")

# =====================================================================================================================
h1("III. METHODS")
p("All calculations use a 128 × 128 periodic square lattice with unit site spacing. Selective sites have ΔE = 30 meV "
  "(e_{a} = 0.526) and the others ΔE = 0. Arrangements with an exactly fixed number of selective sites were generated "
  "from a Gaussian random field smoothed with a Gaussian of width ξ: islands take the top fraction φ of the field, "
  "networks take the band of fraction φ around its zero level set, and ξ = 0 gives random (dispersed) placement. The "
  "measured 1/e correlation lengths ξ_{c} of the island maps are 0.63, 1.34, 2.85, 5.75 and 11.4 sites for ξ = 0, 1, 2, 4 "
  "and 8. Ensemble spectra S were averaged over 16–32 realizations.")
p("*Kinetic Monte Carlo.* The entry-selection model of Sec. II C was simulated directly.[@voter2007] Each of "
  "2 × 10^{5} molecules carries its handedness from its site of entry, hops to a random nearest neighbor with probability "
  "0.5 per step and leaves with probability p_{d} = 0.5/(4ℓ^{2} + 0.5) per step, after which a new molecule enters at a "
  "random site; this discrete-time process has exactly the lattice transfer function of Eq. (5). After a burn-in of six "
  "mean lifetimes, occupancies and handedness were accumulated for 4000 steps. Two independent replicates per ℓ give "
  "the sampling noise from their difference. For the fixed-residence comparison, 3 × 10^{7} molecules per replicate "
  "walked exactly 4ℓ^{2}/0.5 steps and were counted where they left.")
p("*Detection task and processing.* Measured maps followed Eq. (7). The task is to rank sites by the probability of "
  "being selective, scored by average precision (AP; chance level φ) with scikit-learn.[@pedregosa2011] Scorers were "
  "the raw map; Gaussian smoothing with s_{C} = 0.5–4 sites; a 3 × 3 box mean; a bilateral filter[@tomasi1998] "
  "(5 × 5 window, spatial width 1.5 sites, range width twice the estimated noise); a plug-in Wiener filter "
  "1 − σ̂^{2}/Ŝ_{m}, with σ̂^{2} estimated from a repeat scan as var(m_{1} − m_{2})/2 and Ŝ_{m} the periodogram smoothed "
  "over two wavenumber bins; a spectral rule that selects s_{C} from {0, 0.5, 1, 1.5, 2, 3, 4} by maximizing Eq. (8) "
  "with the plug-in estimates Ŝ_{y} = max(Ŝ_{m} − σ̂^{2}, 0), H = 1 and σ̂^{2}, choosing s_{C} = 0 when smoothing is not "
  "predicted to help; and, as an unattainable reference, the Wiener filter with the true S and H.")
p("*Development and frozen test.* The development family (islands; φ = 0.05 and 0.25; ξ = 0, 1, 2, 4, 8; "
  "Γ = 0.5, 1, 2, 4; ℓ = 0, 1, 3; s_{M} = 0, 1.5; six realizations; 1440 maps) was used to check Eq. (8) and the scorers. "
  "The scorer settings were then written to a settings file, and six independent families, written before any "
  "development result was seen and never used for tuning, were evaluated once: vicinal step edges with uniform spacing "
  "(8 sites) or bunched in groups of three at nearly the same mean density, with every edge site selective and steps "
  "meandering;[@jeong1999] Voronoi grains (1024 or 128 grains, each selective with probability 1/4); and Ising domains after 4 or "
  "64 Metropolis sweeps at *T* = 1.5*J*/*k*_{B},[@bray1994] each at Γ = 0.5, 1, 2, ℓ = 0, 1, 3, s_{M} = 0, 1.5 and five "
  "realizations (540 maps). Differences in AP are reported with 95% bootstrap intervals over conditions.")
p("*Orientation maps.* Synthetic molecular-resolution maps (160 × 160, open boundaries) contain racemic mirror domains "
  "(θ = ±15°, *p* = 2) generated as above, Gaussian libration σ_{θ}, and, for the defect test, three ±1/2 disclination "
  "pairs separated by 36–60 sites. Winding numbers were computed on plaquettes of the raw field and of fields "
  "coarse-grained by window means of radius 1–24 sites; a planted defect counts as found when the net charge in a box "
  "of half-width *r* + 4 around it equals its charge, and other nonzero plaquettes are counted as spurious.")
p("*Topology.* Superlevel persistence was computed on periodic cubical complexes with GUDHI[@maria2014,wagner2012] for "
  "three geometries with 4096 selective sites each (islands and networks at ξ = 4, dispersed), ℓ = 0–3, s_{M} = 0–2, "
  "Γ = 2, 4, 8 and three realizations (405 maps). The Wiener estimate was mapped onto the intrinsic scale by a "
  "least-squares affine fit (an oracle step used only to test Eq. (15)); intrinsic features were counted as recovered "
  "by the number of estimate features with persistence above e_{a}/2. All code and results are in the supplementary "
  "material and are archived on Zenodo;[@code2026] the complete set of calculations runs in under 30 min on a laptop CPU.")

# =====================================================================================================================
h1("IV. RESULTS")
h2("A. Identical energies, different arrangements")
p("Figure 1 shows three surfaces that each contain 4096 selective sites with identical energies, so that ee_{ads} = 0.1314 "
  "for all three. Their topology differs by orders of magnitude: compact islands have β_{0} = 25 components and β_{1} = 1 "
  "loop, dispersed sites have β_{0} = 1024 and β_{1} = 53, and the network has β_{0} = 7 and β_{1} = 21. Their spectra "
  "differ just as much [Fig. 1(d)]. The dispersed map has a flat spectrum; islands with ξ = 8 hold most of their "
  "variance below |**k**| ≈ 0.2. The network, despite its connectivity, has a spectrum close to that of islands with "
  "ξ = 2, a first sign that spectrum and topology are not interchangeable descriptors.")
fig("Fig1_arrangement.png",
    "FIG. 1. Identical site statistics, different arrangements. (a)–(c) 64 × 64 corners of 128 × 128 periodic surfaces "
    "with 4096 selective sites each (blue; φ = 0.25, ΔE = 30 meV) and identical global ee; Betti numbers of the selective "
    "set on the whole lattice. (a) Compact islands from a correlated field (ξ = 4); (b) dispersed (random) placement; "
    "(c) connected network (band around the zero level set, ξ = 4). (d) Radially averaged spectra S(k) of the site maps "
    "(16 realizations each). The global ee is the k = 0 component, common to all; the arrangement is the distribution of "
    "the same variance over k ≠ 0.")
h2("B. Transport: kinetic Monte Carlo versus Eq. (5)")
p("The KMC maps agree with the analytic filter within sampling noise (Fig. 2). For ℓ = 1, 2 and 4 the rms difference "
  "between the KMC local ee and Eq. (5) was 0.0059, 0.0072 and 0.0081, against replicate sampling noise of 0.0060, "
  "0.0073 and 0.0082, leaving no detectable model error (R^{2} = 0.999, 0.998, 0.995). The transfer functions measured "
  "from the KMC maps lie on 1/(1 + 4ℓ^{2}λ_{**k**}), and the fixed-residence simulation lies on the Gaussian form "
  "(rms difference 0.0161 against noise 0.0163). The global mean was preserved (0.1314 before, 0.1314, 0.1314 and 0.1311 "
  "after).")
p("The kernel shape matters at equal mean-square displacement. The exponential-residence kernel keeps a weight "
  "K(0) = 0.094 on the site of entry at ℓ = 2, against 0.020 for the Gaussian, and has a heavier tail [Fig. 2(e)]. "
  "Contrast survival, the fraction of sites with e^{loc} ≥ 0.2,[@stauffer1994] therefore depends on more than ℓ. "
  "Dispersed sites keep F_{surv} = 0.20 at ℓ = 1 with exponential residence but only 0.074 with a fixed residence time, "
  "whereas domains with ξ = 8 at ℓ = 12 keep 0.22 and 0.16 [Fig. 2(f)]. For compact domains F_{surv} first rises "
  "slightly above φ = 0.25, because sampling fills concave boundaries, before it falls once ℓ approaches the domain size.")
fig("Fig2_transport.png",
    "FIG. 2. Transport by entry selection and enantiomer-independent migration. (a) Intrinsic e (islands, ξ = 4). (b) "
    "Local ee of the adsorbed population from kinetic Monte Carlo, ℓ = 2 (two replicates averaged). (c) Prediction of "
    "Eq. (5). (d) Transfer functions measured from the KMC maps (symbols) and Eq. (5) (lines) for ℓ = 1, 2, 4, and for a "
    "fixed residence time with ℓ = 2 (Gaussian form). (e) Real-space kernels with equal mean-square displacement 4ℓ^{2}. "
    "(f) Fraction of sites with local ee ≥ 0.2 versus ℓ for both kernels (8 realizations).")
h2("C. Detectability and information")
p("Figure 3 maps Eq. (9). For islands with ξ = 4 at Γ = 2, ρ_{W}^{2} = 0.83 without transport or blur and falls to 0.5 "
  "at ℓ = 6.8 sites (s_{M} = 0) or at s_{M} = 6.0 sites (ℓ = 0). Simulated Wiener reconstructions of 60 random conditions "
  "agree with Eq. (9) within 0.032 (mean absolute difference 0.009), and the raw-map correlations with Eq. (8) within "
  "0.026 [Fig. 3(c)]. The boundary ρ_{W}^{2} = 0.5 does not collapse when lengths are scaled by ξ_{c}: at s_{M} = 0 it "
  "lies at ℓ/ξ_{c} = 0.74 and 1.18 for ξ = 2 and 4, and beyond the computed range (ℓ/ξ_{c} > 1.4) for ξ = 8 [Fig. 3(b)]. Because the noise is per site, a larger domain averages "
  "more independent noise samples, so its effective contrast-to-noise ratio grows with its area, and the recoverable "
  "region in units of ξ_{c} grows with the domain.")
p("The information bound ranks the arrangements in the opposite order at high and low resolution [Fig. 3(d)]. Without "
  "blur, dispersed sites carry I_{G} = 0.40 bits per site against 0.14 for ξ = 4, because their variance occupies every "
  "wavenumber. A total blur of one site reverses the order (0.037 against 0.076 bits per site), and at two sites the "
  "dispersed arrangement retains 0.009 bits per site against 0.047. The most informative arrangement is therefore also "
  "the most fragile one.")
fig("Fig3_detectability.png",
    "FIG. 3. Linear recoverability and information. (a) Recoverable fraction ρ_{W}^{2} [Eq. (9)] for islands with ξ = 4 at "
    "Γ = 2 versus transport length ℓ and instrument width s_{M}; contours at 0.25, 0.5, 0.75. (b) The ρ_{W}^{2} = 0.5 "
    "boundary for ξ = 2, 4, 8 with lengths scaled by the measured correlation length ξ_{c} (the ξ = 8 boundary leaves the "
    "computed range at ℓ/ξ_{c} = 1.4). (c) Predicted versus simulated squared correlation for the Wiener filter and the "
    "raw map, 60 random conditions. (d) Gaussian-channel bound I_{G} [Eq. (10)] versus total Gaussian blur at Γ = 2.")
h2("D. When smoothing helps: development and frozen test")
p("Smoothing raised the AP of compact domains and lowered that of dispersed sites [Fig. 4(a)]. At Γ = 1 and φ = 0.25 "
  "without transport or blur, the AP of dispersed sites fell from 0.53 to 0.37 at s_{C} = 1, whereas islands with "
  "ξ = 2 rose from 0.53 to 0.89 at s_{C} = 1.5. The optimum predicted by Eq. (8) (stars) moved to larger s_{C} with "
  "domain size, as the AP optimum did. Across the 1440 development maps, smoothing with s_{C} = 1 lowered the AP of "
  "dispersed sites in all 48 conditions without transport or blur, raised it in 85% of the dispersed conditions with "
  "ℓ > 0 or s_{M} > 0, and raised it in 99.4% of the conditions with ξ ≥ 2 [Fig. 4(b)]. The sign of the AP change "
  "predicted by Eq. (8) agreed with the observed sign in 1322 of the 1330 maps in which the change exceeded 0.005 "
  "[Fig. 4(c)], although Eq. (8) describes squared correlation rather than ranking. On the development family the "
  "spectral rule reached a mean AP of 0.576, against 0.362 raw, 0.546 for fixed smoothing with s_{C} = 1 and 0.628 for "
  "the oracle Wiener filter. The best fixed width chosen with hindsight on the same data, s_{C} = 2, reached 0.582; "
  "the rule does not need that choice to be made in advance.")
p("On the six independent families, evaluated once with frozen settings [Fig. 4(d)], the spectral rule had a mean AP of "
  "0.644, against 0.442 for the raw map (difference 0.202, 95% CI 0.188–0.216; 446 wins, no losses and 94 ties over "
  "540 maps), 0.578 for the 3 × 3 box (difference 0.066, CI 0.058–0.075), 0.607 for fixed Gaussian smoothing (0.037, "
  "CI 0.031–0.044) and 0.580 for the bilateral filter (0.064, CI 0.057–0.072). It did not differ resolvably from the "
  "plug-in Wiener filter (0.640; difference 0.005, CI −0.002 to 0.011). The ranking was not uniform. On step edges, "
  "which are thin lines with an anisotropic spectrum, the plug-in Wiener filter was best (0.27 and 0.32 against 0.22 and "
  "0.27 for the isotropic rule), and on small grains a fixed Gaussian was as good as the rule. Neither nonlinear "
  "smoothing (bilateral) nor a fixed window beat a choice made from the measured spectrum.")
fig("Fig4_smoothing.png",
    "FIG. 4. The smoothing crossover. (a) Site-level average precision versus Gaussian smoothing width s_{C} for islands "
    "of increasing ξ and for dispersed sites (Γ = 1, φ = 0.25, ℓ = s_{M} = 0; six realizations); stars mark the optimum "
    "predicted by Eq. (8). (b) Mean change in AP from smoothing with s_{C} = 1, by ξ and Γ (averaged over φ, ℓ and s_{M}). "
    "(c) Predicted change in squared correlation [Eq. (8)] versus observed change in AP for all 1440 development maps. "
    "(d) Independent surface families evaluated once with settings frozen on the development family (five realizations "
    "per condition, 90 maps per family).")
h2("E. Orientational order, handedness and defects")
p("The resultant length of Eq. (12) follows its wrapped-normal predictions to within 0.002 for libration up to 40° "
  "[Fig. 5(c)], with the wall value lower by the factor |cos 2θ_{0}| = 0.87. Averaged over a 3 × 3 window at "
  "σ_{θ} = 20°, R was 0.80 inside domains and 0.71 on walls; the information of Eq. (13) falls from 2.2 nats per "
  "molecule at σ_{θ} = 5° to 0.15 nats at 40° inside domains, and the difference between domain and wall shrinks with "
  "it [Fig. 5(d)].")
p("Handedness classification shows the same crossover as Sec. IV D in the orientation channel [Fig. 5(e)]. A single "
  "molecule at σ_{θ} = 20° is classified correctly with probability 0.773; a 3 × 3 window raises this to 0.911 for "
  "ξ = 2 and 0.976 for ξ = 16. Larger windows help large domains and harm small ones: at radius 8 the accuracy is 0.98 "
  "for ξ = 16 and 0.67 for ξ = 2, below the single-molecule value.")
p("Winding numbers separate walls from defects [Figs. 5(b) and 5(f)]. On the raw field, libration alone created 146 "
  "spurious plaquette defects at σ_{θ} = 20° and 1787 at 30°, and 20 and 92 of them lay on walls. Coarse-graining "
  "removed all spurious defects from radius 1 (20°) or 2 (30°) on, and no wall plaquette carried charge after "
  "coarse-graining, whereas all six planted ±1/2 disclinations kept their charge up to radius 12. They were lost only "
  "when the window approached the separation of opposite charges (five of six at radius 16, two at 24). Local disorder "
  "1 − R is high on walls and at defect cores alike; only the winding number tells them apart, and it is the quantity "
  "that survives coarse-graining.")
fig("Fig5_orientation.png",
    "FIG. 5. Orientational order in synthetic molecular-resolution maps of racemic mirror domains (θ = ±15°, head–tail "
    "symmetric molecules, p = 2). (a) Angle 2θ (cyclic color) with σ_{θ} = 20° and three ±1/2 disclination pairs; white "
    "lines mark domain walls. (b) Local resultant length R (5 × 5 window) with plaquette winding numbers (circles; "
    "orange +1/2, red −1/2); dotted lines mark walls. (c) R inside domains and on walls versus libration: simulation "
    "(symbols, 2 × 10^{5} samples) and wrapped-normal theory (lines). (d) Order information H_{χ} [Eq. (13)]. (e) "
    "Handedness accuracy versus window radius for four domain sizes; dashed line, single molecule. (f) Planted "
    "disclinations found (of six) and spurious defects versus coarse-graining radius.")
h2("F. Topology after transport and measurement")
p("Persistent homology separates three behaviors that ρ_{W}^{2} does not (Fig. 6). For compact islands the number of "
  "persistent components in the Wiener estimate matched the intrinsic number within 20% in 107 of 135 conditions (median "
  "ratio 0.92), over a range in which ρ_{W}^{2} fell from 0.95 to 0.64. Networks, at comparable ρ_{W}^{2}, fragmented: "
  "their thin ribbons broke into a median of 6.3 times as many components, in only 3 of 135 conditions within 20%, while "
  "their loops were recovered within 20% in 45 of 135 conditions, mostly those with ρ_{W}^{2} ≳ 0.6 [Fig. 6(c)]. "
  "Dispersed sites lost both components and loops in all but 3 conditions. Topological recovery therefore depends on the "
  "geometry and on the homological dimension, not only on how much variance a linear estimate recovers. In no geometry "
  "did topology survive where contrast had failed: the components of islands, the most robust feature, were lost no "
  "earlier than ρ_{W}^{2} fell, and no regime with low ρ_{W}^{2} but intact topology appeared in the tested range.")
p("The stability theorem, Eq. (15), held in every case, as it must, but it was rarely informative. The sup-norm error "
  "of the affinely matched estimate was below the guarantee threshold e_{a}/2 in only 9 of 405 conditions, with a "
  "minimum of 0.41 e_{a} [Fig. 6(d)], whereas island components were in fact recovered in most conditions. The "
  "bottleneck distance itself saturated at its maximum, e_{a}/2, in most conditions, because one lost small feature "
  "fixes it. A worst-case sup-norm bound is therefore far too conservative to predict the survival of topological "
  "features under blur and noise; counts of persistent features above a threshold, or summaries less sensitive to a "
  "single feature, are the more useful measurements.")
fig("Fig6_topology.png",
    "FIG. 6. Topology after transport and measurement. (a) Betti numbers β_{0} (solid) and β_{1} (dashed) of the "
    "superlevel sets of the Wiener estimate versus threshold, for one map of each geometry (ℓ = s_{M} = 1, Γ = 4); "
    "intrinsic β_{0} (filled circles) and β_{1} (open diamonds) at right. (b) Persistent components (persistence > e_{a}/2) "
    "recovered relative to the intrinsic number, versus ρ_{W}^{2}, for 405 maps. (c) Same for loops. (d) Sup-norm error of "
    "the affinely matched Wiener estimate; Eq. (15) guarantees recovery of all intrinsic features only to the left of the "
    "dashed line.")
h2("G. When the arrangement changes a global output")
p("Because H_{D}(0) = 1, transport and linear measurement never change the global ee. The arrangement reaches a global "
  "output only through a step that is nonlinear in the local ee or co-located with the selective sites. With recovery "
  "only at selective sites, E_{out} = Σ_{i} c_{i}e_{i}^{loc}/Σ_{i} c_{i} at ℓ = 2 is 0.391 for islands (ξ = 4) and 0.169 for "
  "dispersed sites; with a hypothetical threshold-type local step g(e) = e^{4}/(e^{4} + 0.3^{4}) the averages "
  "⟨g(e^{loc})⟩ are 0.186 and 0.047; with a hypothetical saturating step g(e) = tanh(6e)/tanh(6e_{a}) the order reverses, "
  "0.416 and 0.646. All three coincide at ℓ = 0 (0.526, 0.226 and 0.250). The direction of the arrangement effect "
  "follows the curvature of the downstream step (Jensen's inequality), and on a racemic surface with odd *g* no "
  "arrangement can supply a sign; that requires an external bias, such as a net magnetization in chirality-induced spin "
  "selectivity.[@banerjee2018,naaman2012]")

# =====================================================================================================================
h1("V. DISCUSSION")
h2("A. What each technique can recover")
p("Table I places common surface probes on the length axis of Fig. 3. Taking the rms width as FWHM/2.35, and using the "
  "finding that ρ_{W}^{2} ≥ 0.5 at Γ = 2 requires s_{M} ≲ ξ_{c} (0.8–1.3 ξ_{c} over the tested domain sizes), a probe "
  "resolves the arrangement of domains with ξ_{c} ≳ FWHM/2.35. STM and TERS resolve single adsorbates and hence also "
  "the orientation and topology channels; nanoscale infrared methods resolve domains of roughly 10 nm and larger; "
  "far-field Raman and nonlinear optics see only domains of hundreds of nanometers or larger and otherwise report a "
  "spatial average, in which the arrangement is invisible by Eq. (2). The transport length is an independent axis: ℓ "
  "ranges from below one site for strongly chemisorbed species to far beyond any resolution for mobile physisorbed "
  "ones,[@barth2000,alanissila2002] and a map can lose the arrangement to transport however fine the probe. Since "
  "ℓ^{2} = Dτ is thermally activated, temperature offers a controlled way to move a surface across the boundary of "
  "Fig. 3(a).")
table("TABLE I. Lateral resolution of surface probes and the smallest domains whose arrangement they can recover "
      "(ρ_{W}^{2} ≥ 0.5 at Γ = 2 needs s_{M} ≲ ξ_{c}; s_{M} ≈ FWHM/2.35). Order-of-magnitude values.",
      ["Probe", "Lateral resolution (FWHM)", "Smallest recoverable ξ_{c}", "Channels available"],
      [["STM[@binnig1982,kuhnle2002]", "≈ 0.1–0.2 nm", "single molecules", "handedness count, orientation, topology"],
       ["TERS[@stockle2000,zhang2013,lee2019]", "≈ 0.5–10 nm (sub-nm demonstrated)", "≈ 0.2–4 nm", "vibrational (diastereomeric) contrast; orientation in favorable cases"],
       ["Nano-FTIR / AFM-IR[@huth2012,dazzi2017]", "≈ 10–20 nm", "≈ 4–9 nm", "vibrational contrast"],
       ["Confocal Raman (visible)", "≈ 300 nm (diffraction)", "≈ 130 nm", "vibrational contrast"],
       ["Chiral SHG / SFG[@shen1989,petralli1993,belkin2005]", "optical spot (diffraction-limited in microscopy)", "≳ 0.2–1 µm", "interfacial handedness, linear in ee to first order"]],
      [3.6, 4.2, 3.6, 5.0])
h2("B. Hypotheses and outcomes")
p("Table II states the hypotheses that the calculations tested and what they showed. Two outcomes were negative: "
  "topology did not outlive contrast, and the stability theorem did not predict topological survival. They are reported "
  "because they bound what topological descriptors can add to the analysis of measured maps.")
table("TABLE II. Hypotheses tested in this work.",
      ["Hypothesis", "Test", "Outcome"],
      [["H1. Surfaces with identical energies and global ee differ in measurable spatial statistics", "Spectra and Betti numbers of matched surfaces (Fig. 1)", "Supported: spectra and β_{0}, β_{1} differ by orders of magnitude"],
       ["H2. Entry selection plus enantiomer-independent transport acts as the linear filter of Eqs. (5) and (6)", "KMC versus analytic filter (Fig. 2)", "Supported: residual equal to sampling noise; mean preserved; no blurring in equilibrium (by construction of the argument)"],
       ["H3. The benefit of smoothing changes sign and is predictable from spectra", "1440 development maps; frozen test on 540 maps (Fig. 4)", "Supported: sign predicted in 1322/1330; data-driven rule never lost to the raw map"],
       ["H4. Orientation descriptors add information beyond a scalar ee map", "Synthetic molecular-resolution maps (Fig. 5)", "Supported: R separates walls; winding separates walls from defects and survives coarse-graining"],
       ["H5. Topological features survive where linear contrast fails", "405 maps, persistent homology (Fig. 6)", "Not supported in the tested range; recovery depends on geometry and homological dimension"],
       ["H6. The sup-norm stability bound predicts which features survive", "Same maps", "Not useful: guarantee applies in 9/405 conditions although island components usually survive"]],
      [5.6, 4.6, 6.2])
h2("C. Experimental tests")
p("The calculations suggest three measurements. (1) Matched surfaces: two surfaces with the same chemistry and the same "
  "distribution of selective sites but different arrangements, for example vicinal crystals with uniform versus bunched "
  "steps at the same miscut,[@jeong1999] should give the same area-averaged ee [Eq. (2)] but different spectra, Betti "
  "numbers and maps. (2) Transport versus equilibrium: in the entry-selection regime, maps of the adsorbed layer or of "
  "products should blur according to Eq. (6) as ℓ grows with temperature, and the kernel shape, cusped for exponential "
  "residence and Gaussian for a fixed delay, is itself a kinetic observable; if the layer is equilibrated, the map should "
  "not blur at all. (3) Processing: smoothing or denoising of TERS or nano-IR maps should be chosen from the measured "
  "spectrum and a noise estimate from a repeat scan, as in the spectral rule, rather than fixed in advance; and in STM "
  "images of chiral domains, winding numbers of coarse-grained orientation fields distinguish disclinations from walls "
  "and from noise.")
h2("D. Limitations")
p("Everything here is simulated. The surfaces are lattice models with two site types and equal occupancy; there are no "
  "lateral interactions, no coverage dependence of diffusion, no anisotropic transport along steps and no trapping, all "
  "of which real surfaces show.[@barth2000,alanissila2002] The measurement model is linear in ee with a Gaussian "
  "point-spread function and white noise; tip convolution, drift, shot noise that depends on signal, and spatially "
  "correlated background are absent. The development and test families were written by the author, so the frozen test "
  "shows robustness across generator families rather than across instruments. The contrast-to-noise ratios and "
  "selectivities are illustrative, not calibrated to a specific adsorbate–substrate pair. The orientation maps assume "
  "measured molecular angles. The topological results cover three geometries and one persistence threshold. Analysis of "
  "measured STM, TERS and nano-IR maps of chiral adlayers is the necessary next step.")

# =====================================================================================================================
h1("VI. CONCLUSIONS")
p("The global enantiomeric excess of a chiral surface is the zero-wavenumber part of its site map, and the arrangement "
  "of selective sites is everything else. For selection at entry followed by enantiomer-independent migration, transport "
  "filters the map by the Laplace transform of the residence-time distribution, which kinetic Monte Carlo confirms "
  "within sampling noise; equilibrated layers are not blurred. Closed-form linear recoverability and an information "
  "bound then say how much of the arrangement a probe can recover, and the same expression predicts when smoothing "
  "helps: it helps compact domains, harms dispersed sites measured sharply, and is best chosen from the measured "
  "spectrum. At molecular resolution, orientational order distinguishes domains from walls, and winding numbers "
  "distinguish walls from defects robustly. Persistent homology separates geometries that linear measures do not, but "
  "in the tested range topology did not outlive contrast, and the worst-case stability bound was too conservative to "
  "predict it.")

SUPP = ("See the supplementary material for the derivation of the lattice transfer functions and the smoothing criterion, "
        "the kinetic Monte Carlo algorithm, the frozen settings record, full development and test tables, and the Python "
        "code that reproduces every figure and number (also archived at https://doi.org/10.5281/zenodo.25110558).")

ACK = ("The author used Claude (Anthropic), an AI assistant, to help write and test the simulation code, run the "
       "analyses, draft the text and prepare the figures. The author reviewed and edited all content and takes full "
       "responsibility for the publication. This work received no external funding.")

DECL = [
    ("Conflict of Interest", "The author has no conflicts to disclose."),
    ("Author Contributions", "**Leon Sandler**: Conceptualization (lead); Formal analysis (lead); Investigation (lead); "
     "Methodology (lead); Software (lead); Validation (lead); Visualization (lead); Writing – original draft (lead); "
     "Writing – review & editing (lead)."),
]

DATA = ("The data that support the findings of this study are openly available in Zenodo at "
        "https://doi.org/10.5281/zenodo.25110558, reference number [[REF]], and within the article and its supplementary "
        "material. The code is also available at https://github.com/sandlerleon/chiral-adsorption-domains (release v1.0.0).")

REFS = {
    "hazen2001": "R. M. Hazen, T. R. Filley, and G. A. Goodfriend, Proc. Natl. Acad. Sci. U.S.A. **98**, 5487 (2001).",
    "hazensholl2003": "R. M. Hazen and D. S. Sholl, Nat. Mater. **2**, 367 (2003).",
    "sholl2001": "D. S. Sholl, A. Asthagiri, and T. D. Power, J. Phys. Chem. B **105**, 4771 (2001).",
    "power2002": "T. D. Power, A. Asthagiri, and D. S. Sholl, Langmuir **18**, 3737 (2002).",
    "kuhnle2002": "A. Kühnle, T. R. Linderoth, B. Hammer, and F. Besenbacher, Nature **415**, 891 (2002).",
    "lorenzo2000": "M. Ortega Lorenzo, C. J. Baddeley, C. Muryn, and R. Raval, Nature **404**, 376 (2000).",
    "raval2009": "R. Raval, Chem. Soc. Rev. **38**, 707 (2009).",
    "ernst2012": "K.-H. Ernst, Phys. Status Solidi B **249**, 2057 (2012).",
    "stockle2000": "R. M. Stöckle, Y. D. Suh, V. Deckert, and R. Zenobi, Chem. Phys. Lett. **318**, 131 (2000).",
    "zhang2013": "R. Zhang, Y. Zhang, Z. C. Dong, S. Jiang, C. Zhang, L. G. Chen, L. Zhang, Y. Liao, J. Aizpurua, Y. Luo *et al.*, Nature **498**, 82 (2013).",
    "lee2019": "J. Lee, K. T. Crampton, N. Tallarida, and V. A. Apkarian, Nature **568**, 78 (2019).",
    "huth2012": "F. Huth, A. Govyadinov, S. Amarie, W. Nuansing, F. Keilmann, and R. Hillenbrand, Nano Lett. **12**, 3973 (2012).",
    "dazzi2017": "A. Dazzi and C. B. Prater, Chem. Rev. **117**, 5146 (2017).",
    "shen1989": "Y. R. Shen, Nature **337**, 519 (1989).",
    "petralli1993": "T. Petralli-Mallow, T. M. Wong, J. D. Byers, H. I. Yee, and J. M. Hicks, J. Phys. Chem. **97**, 1383 (1993).",
    "belkin2005": "M. A. Belkin and Y. R. Shen, Int. Rev. Phys. Chem. **24**, 257 (2005).",
    "gellman2010": "A. J. Gellman, ACS Nano **4**, 5 (2010).",
    "blackmond2004": "D. G. Blackmond, Proc. Natl. Acad. Sci. U.S.A. **101**, 5732 (2004).",
    "ozturk2023sa": "S. F. Ozturk, Z. Liu, J. D. Sutherland, and D. D. Sasselov, Sci. Adv. **9**, eadg8274 (2023).",
    "mardia2000": "K. V. Mardia and P. E. Jupp, *Directional Statistics* (Wiley, Chichester, 2000).",
    "edelsbrunner2002": "H. Edelsbrunner, D. Letscher, and A. Zomorodian, Discrete Comput. Geom. **28**, 511 (2002).",
    "cohensteiner2007": "D. Cohen-Steiner, H. Edelsbrunner, and J. Harer, Discrete Comput. Geom. **37**, 103 (2007).",
    "mermin1979": "N. D. Mermin, Rev. Mod. Phys. **51**, 591 (1979).",
    "chaikin1995": "P. M. Chaikin and T. C. Lubensky, *Principles of Condensed Matter Physics* (Cambridge University Press, Cambridge, 1995).",
    "barth2000": "J. V. Barth, Surf. Sci. Rep. **40**, 75 (2000).",
    "alanissila2002": "T. Ala-Nissila, R. Ferrando, and S. C. Ying, Adv. Phys. **51**, 949 (2002).",
    "wiener1949": "N. Wiener, *Extrapolation, Interpolation, and Smoothing of Stationary Time Series* (MIT Press, Cambridge, MA, 1949).",
    "cover2006": "T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed. (Wiley, Hoboken, NJ, 2006).",
    "banerjee2005": "A. Banerjee, I. S. Dhillon, J. Ghosh, and S. Sra, J. Mach. Learn. Res. **6**, 1345 (2005).",
    "wagner2012": "H. Wagner, C. Chen, and E. Vuçini, in *Topological Methods in Data Analysis and Visualization II*, edited by R. Peikert, H. Hauser, H. Carr, and R. Fuchs (Springer, Berlin, 2012), pp. 91–106.",
    "voter2007": "A. F. Voter, in *Radiation Effects in Solids*, edited by K. E. Sickafus, E. A. Kotomin, and B. P. Uberuaga (Springer, Dordrecht, 2007), pp. 1–23.",
    "pedregosa2011": "F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg *et al.*, J. Mach. Learn. Res. **12**, 2825 (2011).",
    "tomasi1998": "C. Tomasi and R. Manduchi, in *Proceedings of the Sixth International Conference on Computer Vision* (IEEE, Bombay, 1998), pp. 839–846.",
    "jeong1999": "H.-C. Jeong and E. D. Williams, Surf. Sci. Rep. **34**, 171 (1999).",
    "bray1994": "A. J. Bray, Adv. Phys. **43**, 357 (1994).",
    "maria2014": "C. Maria, J.-D. Boissonnat, M. Glisse, and M. Yvinec, in *Mathematical Software – ICMS 2014*, Lecture Notes in Computer Science Vol. 8592 (Springer, Berlin, 2014), pp. 167–174.",
    "stauffer1994": "D. Stauffer and A. Aharony, *Introduction to Percolation Theory*, 2nd ed. (Taylor & Francis, London, 1994).",
    "banerjee2018": "K. Banerjee-Ghosh, O. Ben Dor, F. Tassinari, E. Capua, S. Yochelis, A. Capua, S.-H. Yang, S. S. P. Parkin, S. Sarkar, L. Kronik *et al.*, Science **360**, 1331 (2018).",
    "naaman2012": "R. Naaman and D. H. Waldeck, J. Phys. Chem. Lett. **3**, 2178 (2012).",
    "code2026": "L. Sandler, Code and data for: Survival of contrast, orientational order, and topology of chiral adsorption domains under surface transport and finite-resolution measurement, version 1.0.0, Zenodo (2026), https://doi.org/10.5281/zenodo.25110558.",
    "binnig1982": "G. Binnig, H. Rohrer, Ch. Gerber, and E. Weibel, Phys. Rev. Lett. **49**, 57 (1982).",
}
