# -*- coding: utf-8 -*-
"""Manuscript content (The Journal of Chemical Physics, Article; special topic "Emerging Frontiers in Surface
Spectroscopy and Microscopy"). Markup: *italic*, _{sub}, ^{sup}, [@key,key] citations (AIP numbered, superscript)."""

TITLE = ("Recoverability of chiral adsorption domains in surface spectroscopy and microscopy: Anisotropic transport, "
         "spectral identifiability, and topology")
AUTHOR = "Leon Sandler"
AFFIL = "Independent Researcher, Northbrook, Illinois 60062, USA"
EMAIL = "sandler.leon@gmail.com"
ORCID = "0009-0007-4584-808X"
CODE_DOI = "10.5281/zenodo.25125834"
VERSION = "1.2.2"
EXT_RUNTIME = "6 min 25 s"
GITHUB = "https://github.com/sandlerleon/chiral-adsorption-domains"
ARTICLE_TYPE = "Article"
SPECIAL_TOPIC = "Special Topic: Emerging Frontiers in Surface Spectroscopy and Microscopy"

ABSTRACT = (
    "Two chiral surfaces can carry identical distributions of enantioselective adsorption energies, hence the same "
    "equilibrium enantiomeric excess, yet arrange their selective sites as islands, dispersed sites, ribbons or "
    "networks. We ask when surface spectroscopy and microscopy can recover this arrangement and when apparent "
    "structure comes instead from transport, blurring or heterogeneous enhancement. For selection at entry followed "
    "by enantiomer-independent transport, the local enantiomeric excess is the site map filtered by the Laplace "
    "transform of the residence-time distribution; kinetic Monte Carlo confirms this for anisotropic hopping, where "
    "ribbons along the fast axis retain more contrast than ribbons across it. In the independent-site equilibrium "
    "model, detailed-balance diffusion does not attenuate local selectivity. Closed-form recoverability predicts "
    "whether smoothing helps in 1322 of 1330 conditions; a spectral rule frozen beforehand never lost to the "
    "unprocessed map on six independent families, although correlated noise removed its advantage. For vibrational "
    "intensity mapping, the model identifies the difference spectrum of distinguishable adsorbed states as the "
    "carrier of local contrast: with identical spectra, precision fell to chance, whereas enhancement hotspots "
    "produced domain-like maps, and for weakly split bands, a spatially varying band shift mimicked enantiomeric "
    "excess. A case study of cysteine on Au(110)-(1 × 2) provides barrier and temperature windows for scanning "
    "tunneling, tip-enhanced Raman and nanoscale infrared mapping. At molecular resolution, winding numbers separate "
    "domain walls from disclinations. Persistent homology with spatial matching recovers island components in place "
    "(recall 0.81, precision 0.92) but mostly not network loops; the stability bound guaranteed survival in 9 of 405 "
    "conditions.")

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
  "(STM) resolves the handedness of individual adsorbates and their assemblies,[@kuhnle2002,lorenzo2000,raval2009,ernst2012] "
  "tip-enhanced Raman spectroscopy (TERS) maps vibrational signatures with nanometer and even subnanometer "
  "resolution,[@stockle2000,zhang2013,lee2019] nanoscale infrared methods reach tens of "
  "nanometers,[@huth2012,dazzi2017] and chiral second-order nonlinear spectroscopies report the handedness of an "
  "interface over an optical spot.[@shen1989,petralli1993,belkin2005] Questions about chiral surfaces, from "
  "enantioselective heterogeneous catalysis to the role of minerals in the origin of biological "
  "homochirality,[@gellman2010,hazensholl2003,blackmond2004,ozturk2023sa] are therefore increasingly asked of maps "
  "rather than of averages.")
p("A map, however, is not the surface. Between the intrinsic arrangement of selective sites and a measured image stand "
  "at least three operations: molecules move before they are observed or react, the instrument has a finite "
  "point-spread function, and the detector adds noise. Postprocessing then adds a fourth step, usually some smoothing. "
  "Each operation removes spatial information, and they do not remove the same information. This paper asks a "
  "concrete question: if two surfaces share the same multiset of local adsorption energies and hence the same "
  "equilibrium enantiomeric excess (ee) but arrange their selective sites differently, which features of the "
  "arrangement can still be recovered after transport and measurement, and by what processing? Put more sharply: "
  "when can spatially resolved surface spectroscopy and microscopy recover genuine molecular organization, and when "
  "do apparent structures arise instead from transport, instrumental blurring or heterogeneous signal enhancement?")
p("Three descriptions of the arrangement are used because they answer different questions. The first is spectral: "
  "the arrangement determines the spatial power spectrum of the site map, of which the global ee is only the "
  "zero-wavenumber component. The second is orientational: at molecular resolution, the orientations of the adsorbates "
  "carry the handedness of their domains, and local order parameters from directional statistics[@mardia2000] "
  "distinguish domains, domain walls and defects. The third is topological: connected components and loops of the "
  "selective set, followed over all thresholds by persistent homology,[@edelsbrunner2002,cohensteiner2007] and winding "
  "numbers of the orientation field.[@mermin1979,chaikin1995] The contributions are as follows: (i) a derivation of the transport "
  "transfer function for selection at entry followed by enantiomer-independent transport, verified by kinetic Monte "
  "Carlo (KMC), with its extension to anisotropic hopping and its temperature dependence, and the scope of the "
  "complementary equilibrium statement; (ii) closed-form linear recoverability, an information bound and a criterion "
  "for when smoothing helps, tested against simulation and then against six independent surface families with settings "
  "frozen beforehand; (iii) a spectroscopic forward model that states when a vibrational map can carry chiral contrast "
  "at all, how enhancement hotspots imitate domains under finite resolution, and how imperfect spectral templates "
  "create false chirality; (iv) the orientational and topological descriptors, including "
  "spatial matching of recovered features and a test of whether the stability theorem of persistent homology predicts "
  "which features survive; and (v) a case study anchored in the geometry of cysteine on Au(110)-(1 × 2), with the "
  "unknown kinetic parameters treated as ranges. All evidence is computational; the predictions for experiments are "
  "collected in Sec. V.")
p("Each ingredient has precedents. Screened diffusion and residence-time arguments are standard in surface "
  "kinetics,[@barth2000,alanissila2002] the spectral theory of linear estimation is classical,[@wiener1949] "
  "persistent homology characterizes hierarchical order in amorphous and granular materials,[@hiraoka2016] and "
  "winding numbers classify defects in ordered media.[@mermin1979] Imaging studies of chiral adlayers have described "
  "their homochiral domains, walls and enantiospecific kink sites in detail.[@kuhnle2002,kuhnle2003,kuhnle2006,raval2009,ernst2012] "
  "What is new here is the connection between them: an explicit map from adsorption kinetics (entry selection, "
  "residence-time distribution, anisotropic hopping) through the instrument response to the fraction of a chiral "
  "arrangement that any linear estimate can recover; an identifiability condition that separates chiral contrast from "
  "enhancement hotspots and band shifts; a processing rule derived from that map and tested under a frozen protocol; and a direct test of "
  "whether topological descriptors outlive linear contrast.")

# =====================================================================================================================
h1("II. THEORY")
h2("A. Independent-site baseline")
p("Let ΔE_{i} be the difference between the adsorption free energies of enantiomers A and B at site *i*, which is positive when "
  "A is favored. A site in equilibrium with a racemic solution holds an adsorbed population with local enantiomeric excess")
eq("e_{i} = tanh(ΔE_{i} / 2k_{B}T),", "ee_site")
p("and the adsorbed layer as a whole has")
eq("ee_{ads} = Σ_{i} n_{i}e_{i} / Σ_{i} n_{i},", "ee_ads")
p("where n_{i} is the occupancy of site *i* (equal occupancy is assumed throughout). Equation ([#ee_ads]) is invariant under any "
  "permutation of the sites, so two surfaces with the same multiset of energies have the same ee_{ads}; however, the sites "
  "are arranged. At T = 298 K, a uniform surface with ΔE = 10, 20 or 30 meV has e = 0.192, 0.371 or 0.526, respectively. Gaussian disorder with standard deviation σ_{χ} lowers ee_{ads} only at second order, ee_{ads} ≈ tanh *a* − (σ_{χ}/2k_{B}T)^{2} "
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
  "probability (1 + e_{i})/2 of being A, then migrate without further discrimination with a surface diffusion coefficient "
  "*D*,[@barth2000,alanissila2002] and leave (desorb or react) with a residence-time distribution of mean τ. The "
  "assumption is physical for enantioselective sticking or for products formed at selective sites that then migrate; "
  "what it excludes is reselection along the path. With δ = ρ_{A} − ρ_{B} and exponential residence, the steady state "
  "satisfies")
eq("0 = D∇^{2}δ − δ/τ + J e(**r**),", "pde")
p("while the total density ρ_{A} + ρ_{B} = *J*τ is uniform. The local ee of the adsorbed population, "
  "e^{loc} = δ/(ρ_{A} + ρ_{B}), is therefore the intrinsic map passed through a linear filter,")
eq("ê^{loc}(**k**) = H_{D}(**k**) ê(**k**),", "filter")
p("whose transfer function is that of the screened Poisson equation,")
eq("H_{D}(**k**) = 1/(1 + ℓ^{2}k^{2}),  ℓ^{2} = Dτ,  [lattice: 1/(1 + 4ℓ^{2}λ_{**k**}), λ_{**k**} = sin^{2}(k_{x}/2) + sin^{2}(k_{y}/2)].", "HD")
p("Its real-space kernel is K_{0}(r/ℓ)/2πℓ^{2} in the continuum, with a logarithmic cusp at the origin and an "
  "exponential tail. The general form follows by superposing diffusion over residence times. For an observable "
  "counted while molecules reside on the surface,")
eq("H_{D}(**k**) = ∫_{0}^{∞} φ(t) exp(−Dk^{2}t) dt,", "subord")
p("where φ(*t*) is the survival function of the residence time normalized to unit integral; for an observable counted "
  "at the moment molecules leave, φ is replaced by the residence-time density. Exponential residence gives Eq. ([#HD]) for "
  "both. A fixed residence time τ gives a Gaussian kernel, exp(−ℓ^{2}k^{2}), for released molecules. Two consequences "
  "are exact. First, H_{D}(0) = 1, so transport preserves the global ee for any arrangement and any residence-time "
  "distribution. Second, the shape of the kernel is a measurable property of the kinetics, not a free modeling choice. "
  "On a curved or faceted surface, the Fourier modes are replaced by eigenfunctions ψ_{n} of the Laplace–Beltrami "
  "operator, −Δ_{Σ}ψ_{n} = λ_{n}ψ_{n}, and the same derivation gives e^{loc} = Σ_{n} a_{n}ψ_{n}/(1 + ℓ^{2}λ_{n}) for "
  "e = Σ_{n} a_{n}ψ_{n}, so the analysis below carries over with λ_{n} in place of k^{2}.")
p("The blurring is a nonequilibrium effect, and the complementary statement has a precise scope. Within the "
  "independent-site equilibrium model (no lateral interactions, equal site occupancy, both enantiomers exchanging with "
  "the same racemic reservoir), hopping rates that obey detailed balance with enantiomer-specific binding leave the "
  "local Boltzmann distribution stationary, so Eq. ([#ee_site]) holds site by site: diffusion satisfying detailed balance "
  "does not attenuate the equilibrium local selectivity field, e^{loc} = e for any ℓ. Lateral interactions, "
  "coverage-dependent binding or a reservoir out of equilibrium couple neighboring sites and lie outside this statement. "
  "The entry-selection model is the opposite limit, in which selection and migration are separated in time.")
p("Two extensions are needed for real surfaces. First, hopping is often anisotropic: on the missing-row reconstructed "
  "fcc(110) faces, adatoms move along the close-packed troughs and rarely across them.[@gunther1997] With diffusion "
  "coefficients D_{∥} and D_{⊥} along and across the fast axis, Eq. ([#HD]) becomes")
eq("H_{D}(**k**) = 1/(1 + ℓ_{∥}^{2}k_{∥}^{2} + ℓ_{⊥}^{2}k_{⊥}^{2}),  ℓ_{∥,⊥}^{2} = D_{∥,⊥}τ,  A_{D} = D_{∥}/D_{⊥}.", "aniso")
p("For selective ribbons of period *p* that run along the fast axis, the fundamental mode k_{⊥} = 2π/*p* keeps the "
  "fraction")
eq("Q_{1} = exp(−2π^{2}s_{M}^{2}/p^{2}) / (1 + 4π^{2}ℓ_{⊥}^{2}/p^{2})", "Q1")
p("of its amplitude after transport and a Gaussian probe of rms width s_{M}; ℓ_{∥} does not enter. Without blur, a ribbon "
  "array keeps half its fundamental amplitude only for *p* ≥ 2πℓ_{⊥}. Ribbons running across the fast axis are "
  "filtered by ℓ_{∥} instead, so the orientation of a pattern relative to the fast axis determines how much of it survives. Half-amplitude retention is a transport criterion, not a detection threshold, which also depends on noise and spectral contrast [Eqs. ([#rhoW]) and ([#Geff])]. "
  "Second, both lengths depend on temperature. With D = D_{0}exp(−E_{diff}/k_{B}T) and τ = τ_{0}exp(E_{des}/k_{B}T),")
eq("ℓ = (D_{0}τ_{0})^{1/2} exp[(E_{des} − E_{diff})/2k_{B}T],", "ellT")
p("so that ℓ *decreases* with temperature whenever E_{des} > E_{diff}, the usual case: heating shortens the residence "
  "faster than it speeds hopping. The opposite trend appears when the observation or reaction window t_{obs}, rather "
  "than desorption, ends the residence. For molecules deposited at a constant rate during t_{obs} and lost with "
  "lifetime τ, the residence-age weight in Eq. ([#subord]) is proportional to exp(−t/τ) on [0, t_{obs}], and "
  "ℓ^{2} = D⟨t⟩ with ⟨t⟩ = τ − t_{obs}/[exp(t_{obs}/τ) − 1]. Then, ℓ grows with T while τ ≫ t_{obs} because only hopping is activated and falls once desorption competes with the observation time; the transport length has a maximum "
  "between the two regimes.")
h2("D. Measurement, linear recoverability and information")
p("The measured map is taken to be a signal linear in the local ee, observed through a point-spread function of rms "
  "width s_{M} and corrupted by white detector noise of variance σ^{2} per site,")
eq("m = h_{M} ⊗ e^{loc} + η,  H(**k**) = H_{D}(**k**) exp(−s_{M}^{2}k^{2}/2),", "meas")
p("and Γ = e_{a}/σ denotes the contrast-to-noise ratio of a single site. Linearity in ee holds for a molecule-resolved "
  "handedness count, for vibrational bands of diastereomeric complexes formed with a chiral probe, and, to first order "
  "in the chiral susceptibility, for the interference terms measured in chiral second-harmonic and sum-frequency "
  "generation.[@petralli1993,belkin2005] For any real filter *F* applied to *m*, the expected squared correlation between "
  "the filtered map and the intrinsic map is")
eq("ρ_{F}^{2} = [Σ_{**k**≠0} S H F]^{2} / {Σ_{**k**≠0} S · Σ_{**k**≠0} (S H^{2} + σ^{2}) F^{2}}.", "rhoF")
p("It is maximized by the Wiener filter F_{W} = S H/(S H^{2} + σ^{2}),[@wiener1949] which gives the recoverable fraction "
  "of the arrangement variance")
eq("ρ_{W}^{2} = Σ_{**k**≠0} [S^{2}H^{2}/(S H^{2} + σ^{2})] / Σ_{**k**≠0} S.", "rhoW")
p("Because the linear minimum-mean-square-error estimator depends on second moments only, Eq. ([#rhoW]) is exact for the best "
  "shift-invariant linear estimate of any stationary arrangement, binary or continuous. A complementary, nonlinear "
  "limit is the mutual information between the arrangement and the measurement. For a Gaussian input with spectrum S,")
eq("I_{G} = (1/2N) Σ_{**k**≠0} log_{2}[1 + S H^{2}/σ^{2}]  bits per site,", "IG")
p("and since a Gaussian input maximizes the mutual information of an additive Gaussian channel for a given input "
  "covariance,[@cover2006] I_{G} bounds the information that any processing can extract about the arrangement of a "
  "binary map with the same spectrum; the entropy of the binary map itself, 0.811 bits per site for φ = 0.25, is a "
  "second ceiling.")
p("Equation ([#rhoF]) also says when smoothing helps. For a Gaussian smoothing filter F = exp(−s_{C}^{2}k^{2}/2),")
eq("∂ ln ρ_{F}^{2} / ∂(s_{C}^{2}) |_{sC=0} = ⟨k^{2}⟩_{SH²+σ²} − ⟨k^{2}⟩_{SH},", "smooth")
p("where ⟨k^{2}⟩_{*w*} = Σ *w*k^{2}/Σ *w*. Smoothing improves the map if the measured power sits at higher wavenumbers "
  "than the signal power that correlates with the truth. White noise always pushes the first average up; a white "
  "arrangement (dispersed sites, S constant) measured without blur makes the two averages equal, and the second-order "
  "term then makes any smoothing harmful. The criterion depends on the measured spectrum, not on the intrinsic "
  "arrangement alone: dispersed sites that transport or the instrument has already blurred have a low-pass SH and "
  "benefit from smoothing.")
h2("E. Spectroscopic readout: identifiability and enhancement hotspots")
p("Equation ([#meas]) assumes a signal linear in the local ee. In a vibrational map (TERS, SERS or nano-IR), the measured "
  "quantity at each pixel is a spectrum,")
eq("I(**r**, ω) = P_{s}G(**r**)[c_{L}(**r**)S_{L}(ω) + c_{D}(**r**)S_{D}(ω)] + η(**r**, ω),", "spec")
p("where c_{L,D} = (1 ± e^{loc})/2 are the local fractions of the two enantiomers, S_{L,D} are their area-normalized spectra in the adsorbed state, P_{s} is an overall scale, G(**r**) ≥ 0 is the local field enhancement of the tip or "
  "substrate, and η is white noise of variance σ_{ω}^{2} per spectral channel. With S_{±} = (S_{L} ± S_{D})/2, the signal is "
  "P_{s}G(S_{+} + e^{loc}S_{−}): in this intensity model, only S_{−} carries the ee. Per-pixel least squares in the basis (S_{+}, S_{−}) returns "
  "the coefficient P_{s}Ge^{loc} with noise variance σ_{ω}^{2}[(A^{T}A)^{−1}]_{−−}, A = (S_{+}, S_{−}). For two "
  "Lorentzian bands of half-width γ split by δ, S_{+} is even and S_{−} is odd about the band center, so the two are orthogonal, and the effective contrast-to-noise ratio is")
eq("Γ_{eff} = e_{a}P_{s}G‖S_{−}‖/σ_{ω},  ‖S_{−}‖^{2} = (1/4πγ) δ^{2}/(δ^{2} + 4γ^{2}),", "Geff")
p("which replaces Γ in Eqs. ([#rhoW]) and ([#IG]). Two consequences are exact. First, enantiomers adsorbed on achiral "
  "sites and probed with an achiral field have identical spectra by symmetry: S_{−} = 0, Γ_{eff} = 0, and no processing "
  "can recover the arrangement. A spectral difference requires a diastereomeric environment (an intrinsically chiral "
  "site such as a kink,[@kuhnle2006] a chiral coadsorbate or a chirally functionalized tip) or a chiroptical "
  "observable such as Raman optical activity or chiral sum-frequency generation,[@barron2004,belkin2005] and for diastereomeric splitting, the recoverable signal grows as δ^{2}/(δ^{2} + 4γ^{2}). Second, a nonuniform enhancement "
  "multiplies both channels. A single-band map and the unmixed difference coefficient P_{s}Ge^{loc} both carry the "
  "enhancement pattern. The ratio of the difference to the sum coefficient cancels G exactly only when the probe "
  "resolves single sites. With a point-spread function h_{M}, the two coefficients are h_{M} ⊗ (Ge^{loc}) and "
  "h_{M} ⊗ G, so their ratio is an enhancement-weighted local average of e^{loc}, not h_{M} ⊗ e^{loc}, and its noise "
  "grows as 1/G. The sum coefficient is a pure map of P_{s}G only under the assumptions of Eq. ([#spec]), equal total "
  "occupancy and spectra that do not change across the surface; in measured maps, it also carries occupancy and "
  "structure. A third consequence concerns imperfect templates. For weakly split bands, δ ≲ γ, "
  "S_{−} ≈ (δ/2)dS_{+}/dω, so a local shift Δ of both bands projects onto the difference coefficient as an apparent ee of approximately 2Δ/δ, which no ratio removes. Site enhancements in surface-enhanced Raman scattering span orders of magnitude,[@fang2008] so we describe "
  "the enhancement by its coefficient of variation CV(G), or the uniformity U_{G} = 1/[1 + CV(G)].")
h2("F. Orientational order at molecular resolution")
p("When individual adsorbates are resolved, a second channel becomes available: their orientations. Chiral adlayers "
  "commonly form mirror domains rotated by ±θ_{0} relative to a substrate direction.[@lorenzo2000,raval2009,ernst2012] "
  "For molecules with *p*-fold symmetry about the surface normal (*p* = 2 for head–tail symmetric adsorbates), the "
  "local order at site *i* is the resultant length of the angle-multiplied orientations over a window W_{i},")
eq("z̄_{i} = |W_{i}|^{−1} Σ_{j∈Wi} exp(*i*pθ_{j}),  R_{i} = |z̄_{i}|.", "zbar")
p("For libration that is wrapped-normal with standard deviation σ_{θ}, the ensemble value is R = exp(−p^{2}σ_{θ}^{2}/2) "
  "inside a domain and R = |cos pθ_{0}| exp(−p^{2}σ_{θ}^{2}/2) on a wall where both mirror orientations are equally "
  "represented, while sgn Im z̄_{i} estimates the local handedness. Following directional statistics,[@mardia2000,banerjee2005] "
  "the von Mises concentration κ with I_{1}(κ)/I_{0}(κ) = R defines the information held in the local order,")
eq("H_{χ} = ln 2π − [ln(2πI_{0}(κ)) − κI_{1}(κ)/I_{0}(κ)]  nats per molecule,", "Hchi")
p("the entropy deficit relative to uniformly random orientations. It is a statistical, not a thermodynamic, entropy, "
  "and as a monotone function of R, it adds units rather than new ranking information; for feature vectors on "
  "S^{*d*−1} the ratio I_{*d*/2}(κ)/I_{*d*/2−1}(κ) replaces I_{1}/I_{0}.[@banerjee2005] Low R does not distinguish a "
  "domain wall from a topological defect. The winding number of ψ = pθ around each elementary plaquette,")
eq("q = (1/2πp) Σ_{plaquette} wrap(ψ_{j+1} − ψ_{j}),", "wind")
p("does: it is zero on a wall between mirror domains and ±1/2 at a disclination of a head–tail symmetric "
  "director.[@mermin1979,chaikin1995] A continuum description of the orientation field would add an elastic (nonlinear "
  "sigma-model) energy (K/2)|∇**n**|^{2} for **n** on S^{1}; it is not needed for the descriptors used here, which are "
  "computed from measured angles.")
h2("G. Topology of the selective set")
p("For a field *f* on the lattice, the superlevel sets {*f* ≥ α} change their connected components (counted by β_{0}) "
  "and loops (β_{1}) as α decreases; persistent homology records each feature's birth and death "
  "levels.[@edelsbrunner2002,wagner2012] Features of the intrinsic binary map are born at e_{a} and die at 0. Diagrams "
  "of two fields on the same lattice obey the stability theorem[@cohensteiner2007]")
eq("d_{B}(D(f), D(g)) ≤ ‖f − g‖_{∞},", "stab")
p("so every intrinsic feature is guaranteed a partner in the estimate if ‖ê − e‖_{∞} < e_{a}/2. For the noise-free "
  "transported and blurred field, the worst case is ‖h ⊗ e − e‖_{∞} ≤ e_{a}[1 − K(0)], with K(0) the weight of the "
  "combined kernel at its own site; for exponential transport K(0) = 0.254, 0.094 and 0.031 at ℓ = 1, 2 and 4, so the "
  "guarantee is lost by ℓ ≈ 1 even before noise is added. Section IV F tests whether this sufficient condition is also a "
  "useful predictor.")

# =====================================================================================================================
h1("III. METHODS")
p("All calculations use a 128 × 128 periodic square lattice with unit site spacing. Selective sites have ΔE = 30 meV "
  "(e_{a} = 0.526), and the others have ΔE = 0. Arrangements with an exactly fixed number of selective sites were generated "
  "from a Gaussian random field smoothed with a Gaussian of width ξ: islands take the top fraction φ of the field, "
  "networks take the band of fraction φ around its zero level set, and ξ = 0 gives random (dispersed) placement. The "
  "measured 1/e correlation lengths ξ_{c} of the island maps are 0.63, 1.34, 2.85, 5.75 and 11.4 sites for ξ = 0, 1, 2, 4 "
  "and 8, respectively. Ensemble spectra S were averaged over 16–32 realizations.")
p("*Kinetic Monte Carlo.* The entry-selection model of Sec. II C was simulated directly.[@voter2007] Each of "
  "2 × 10^{5} molecules carries its handedness from its site of entry, hops to a random nearest neighbor with probability "
  "0.5 per step and leaves with probability p_{d} = 0.5/(4ℓ^{2} + 0.5) per step, after which a new molecule enters at a "
  "random site; this discrete-time process has exactly the lattice transfer function of Eq. ([#HD]). After a burn-in of six "
  "mean lifetimes, occupancies and handedness were accumulated for 4000 steps. Two independent replicates per ℓ give "
  "the sampling noise from their difference. For the fixed-residence comparison, 3 × 10^{7} molecules per replicate "
  "walked exactly 4ℓ^{2}/0.5 steps and were counted where they left. For anisotropic hopping, a molecule that stays "
  "hops along *x* with probability p_{x} and along *y* with probability p_{y} (p_{x} + p_{y} = 1/2), with "
  "p_{d}/(1 − p_{d}) = 1/[4(ℓ_{x}^{2} + ℓ_{y}^{2})] and p_{x,y} = 2ℓ_{x,y}^{2}p_{d}/(1 − p_{d}), which gives the lattice form "
  "of Eq. ([#aniso]) exactly (supplementary material, Sec. S1).")
p("*Detection task and processing.* Measured maps followed Eq. ([#meas]). The task is to rank sites by the probability of "
  "being selective, scored by average precision (AP; chance level φ) with scikit-learn.[@pedregosa2011] Scorers were "
  "the raw map; Gaussian smoothing with s_{C} = 0.5–4 sites; a 3 × 3 box mean; a bilateral filter[@tomasi1998] "
  "(5 × 5 window, spatial width 1.5 sites, range width twice the estimated noise); a plug-in Wiener filter "
  "1 − σ̂^{2}/Ŝ_{m}, with σ̂^{2} estimated from a repeat scan as var(m_{1} − m_{2})/2 and Ŝ_{m} the periodogram smoothed "
  "over two wavenumber bins; a spectral rule that selects s_{C} from {0, 0.5, 1, 1.5, 2, 3, 4} by maximizing Eq. ([#rhoF]) "
  "with the plug-in estimates Ŝ_{y} = max(Ŝ_{m} − σ̂^{2}, 0), H = 1 and σ̂^{2}, choosing s_{C} = 0 when smoothing is not "
  "predicted to help; and, as an unattainable reference, the Wiener filter with the true S and H.")
p("*Development and frozen test.* The development family (islands; φ = 0.05 and 0.25; ξ = 0, 1, 2, 4, 8; "
  "Γ = 0.5, 1, 2, 4; ℓ = 0, 1, 3; s_{M} = 0, 1.5; six realizations; 1440 maps) was used to check Eq. ([#rhoF]) and the scorers. "
  "The scorer settings were then written to a settings file, and six independent families, written before any "
  "development result was seen and never used for tuning, were evaluated once: vicinal step edges with uniform spacing "
  "(8 sites) or bunched in groups of three at nearly the same mean density, with every edge site selective and steps "
  "meandering;[@jeong1999] Voronoi grains (1024 or 128 grains, each selective with probability 1/4); and Ising domains after 4 or "
  "64 Metropolis sweeps at *T* = 1.5*J*/*k*_{B},[@bray1994] each at Γ = 0.5, 1, 2, ℓ = 0, 1, 3, s_{M} = 0, 1.5 and five "
  "realizations (540 maps). Each test map was drawn from a new realization of its generator, so maps are independent; "
  "differences in AP are reported with percentile bootstrap intervals (4000 resamples) over maps, for all families "
  "together and within each family. A tie is a map on which two scorers differ by at most 10^{−9} in AP; all ties "
  "between the spectral rule and the raw map occurred when the rule selected s_{C} = 0 and returned the raw map.")
p("*Orientation maps.* Synthetic molecular-resolution maps (160 × 160, open boundaries) contain racemic mirror domains "
  "(θ = ±15°, *p* = 2) generated as above, Gaussian libration σ_{θ}, and, for the defect test, three ±1/2 disclination "
  "pairs separated by 36–60 sites. Winding numbers were computed on plaquettes of the raw field and of fields "
  "coarse-grained by window means of radius 1–24 sites; a planted defect counts as found when the net charge in a box "
  "of half-width *r* + 4 around it equals its charge, and other nonzero plaquettes are counted as spurious.")
p("*Topology.* Superlevel persistence was computed on periodic cubical complexes with GUDHI[@maria2014,wagner2012] for "
  "three geometries with 4096 selective sites each (islands and networks at ξ = 4, dispersed), ℓ = 0–3, s_{M} = 0–2, "
  "Γ = 2, 4, 8 and three realizations (405 maps). The Wiener estimate was mapped onto the intrinsic scale by a "
  "least-squares affine fit (an oracle step used only to test Eq. ([#stab])); intrinsic features were counted as recovered "
  "by the number of estimate features with persistence above e_{a}/2 and, as a sensitivity check, above e_{a}/4 and "
  "3e_{a}/4. Counts do not show whether the recovered features are the right ones, so components were also matched "
  "spatially: the intrinsic selective set and the estimate thresholded at e_{a}/2 were labeled with periodic "
  "connectivity, and a component counted as matched when its intersection-over-union (IoU) with some component of the "
  "other map was at least 0.5. Recall is the fraction of intrinsic components matched, precision the fraction of "
  "estimated components matched, and the same scores for components of the complement measure the recovery of holes "
  "(324 new maps: ℓ = 0, 1, 2 and 3; otherwise the same design).")
p("*Extensions.* Anisotropic transport was checked by KMC with ℓ_{x} = 3 and ℓ_{y} = 1 (islands, ξ = 4; two replicates of "
  "2 × 10^{5} molecules, 4000 steps). Ribbon arrays had width *p*/4 and period *p* = 8, 16 or 32 (fill factor 1/4, "
  "the same as the islands), with and without 20% of the ribbons missing. For matched-energy comparisons, the "
  "geometric-mean transport length was held at 2 sites while A_{D} varied from 1 to 100, with s_{M} = 1 and Γ = 2. The "
  "spectroscopic maps used Eq. ([#spec]) with 64 spectral channels, Lorentzian bands of half-width γ = 3 channels split "
  "by δ = 0–24 channels, islands (ξ = 4, φ = 0.25) and noise chosen so that Γ_{eff} → 2 for well-separated bands with "
  "G = 1. Enhancement fields were log-normal with mean 1, correlation length 2 sites and CV(G) = 0–2. Three readouts were "
  "compared: the intensity at the L band maximum (single band), the unmixed difference coefficient, and the ratio of "
  "difference to sum coefficients (sum floored at 0.05), each also after Gaussian smoothing of width 1.5 sites (for the "
  "ratio, both coefficients smoothed before division). At δ = 0, the pseudoinverse returns c_{−} ≡ 0, so AP was "
  "evaluated after breaking the ties with random perturbations of order 10^{−12}, which ranks the sites at random. Two "
  "further experiments (stages psf and templates) used the same model. First, the probe blurred the two weighted fields h_{M} ⊗ (Gc_{L}) and h_{M} ⊗ (Gc_{D}) before noise was added, and the spectra "
  "were unmixed, with s_{M} = 0, 0.5, 1, 2 and 4 sites, CV(G) = 0, 0.5, 1 and 2, hotspot correlation lengths ξ_{G} = 1, "
  "2 and 4 sites, δ = 8 and ten realizations per condition (530 maps). Second, the analyst's templates were "
  "split by δ_{a} = 2 channels (δ_{a}/γ = 2/3) while the true spectra were either identical (no chiral information) "
  "or equal to the templates (genuine contrast), with one nuisance at a time: hotspots (CV(G) = 1); a uniform offset "
  "of both bands by 0.05γ, 0.1γ or 0.2γ together with hotspots; a smooth field of band shifts (correlation length 4 "
  "sites, rms 0.05γ, 0.1γ or 0.2γ); or a linear background whose amplitude at the band edges varied smoothly across "
  "the surface (rms 2%, 5% or 10% of the band peak), with ten realizations each (220 maps). Finally, the frozen scorers were applied, after the frozen test "
  "and outside it, to the six test families at Γ = 1, ℓ = 1 and s_{M} = 0 with four noise models of equal variance: white; "
  "spatially correlated (white noise filtered by a Gaussian of width 1.5 sites); signal-dependent (variance "
  "proportional to 0.2 + |y|/e_{a}); and scan-line drift (half the variance as a random offset per scan line). The noise "
  "variance supplied to the scorers was estimated from two repeat scans, as before. All code and results are in the "
  "supplementary material and are archived on Zenodo.[@code2026] On one desktop CPU (Intel Core i7-4770, 3.4 GHz; "
  "Python 3.11.9), the original stages ran in 9 min 57 s, and a clean rerun reproduced all of their result files exactly "
  "apart from timestamps; the extension stages ran in 6 min 25 s.")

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
h2("B. Transport: kinetic Monte Carlo versus Eq. ([#HD])")
p("The KMC maps agree with the analytic filter within sampling noise (Fig. 2). For ℓ = 1, 2 and 4, the rms difference "
  "between the KMC local ee and Eq. ([#HD]) was 0.0059, 0.0072 and 0.0081, against replicate sampling noise of 0.0060, "
  "0.0073 and 0.0082, leaving no detectable model error (R^{2} = 0.999, 0.998 and 0.995). The transfer functions measured "
  "from the KMC maps lie on 1/(1 + 4ℓ^{2}λ_{**k**}), and the fixed-residence simulation lies on the Gaussian form "
  "(rms difference 0.0161 against noise 0.0163). The global mean was preserved (0.1314 before, 0.1314, 0.1314 and 0.1311 "
  "after).")
p("The kernel shape matters at equal mean-square displacement. The exponential-residence kernel keeps a weight "
  "K(0) = 0.094 on the site of entry at ℓ = 2, against 0.020 for the Gaussian kernel, and has a heavier tail [Fig. 2(e)]. "
  "Contrast survival, the fraction of sites with e^{loc} ≥ 0.2,[@stauffer1994] therefore depends on more than ℓ. "
  "Dispersed sites keep F_{surv} = 0.20 at ℓ = 1 with exponential residence but only 0.074 with a fixed residence time, "
  "whereas domains with ξ = 8 at ℓ = 12 keep 0.22 and 0.16 [Fig. 2(f)]. For compact domains, F_{surv} first rises "
  "slightly above φ = 0.25, because sampling fills concave boundaries, before it falls once ℓ approaches the domain size.")
fig("Fig2_transport.png",
    "FIG. 2. Transport by entry selection and enantiomer-independent migration. (a) Intrinsic e (islands, ξ = 4). (b) "
    "Local ee of the adsorbed population from kinetic Monte Carlo, ℓ = 2 (two replicates averaged). (c) Prediction of "
    "Eq. ([#HD]). (d) Transfer functions measured from the KMC maps (symbols) and Eq. ([#HD]) (lines) for ℓ = 1, 2, 4, and for a "
    "fixed residence time with ℓ = 2 (Gaussian form). (e) Real-space kernels with equal mean-square displacement 4ℓ^{2}. "
    "(f) Fraction of sites with local ee ≥ 0.2 versus ℓ for both kernels (8 realizations).")
h2("C. Detectability and information")
p("Figure 3 maps Eq. ([#rhoW]). For islands with ξ = 4 at Γ = 2, ρ_{W}^{2} = 0.83 without transport or blur and falls to 0.5 "
  "at ℓ = 6.8 sites (s_{M} = 0) or at s_{M} = 6.0 sites (ℓ = 0). Simulated Wiener reconstructions of 60 random conditions "
  "agree with Eq. ([#rhoW]) within 0.032 (mean absolute difference 0.009), and the raw-map correlations with Eq. ([#rhoF]) within "
  "0.026 [Fig. 3(c)]. The boundary ρ_{W}^{2} = 0.5 does not collapse when lengths are scaled by ξ_{c}: at s_{M} = 0, it lies at ℓ/ξ_{c} = 0.74 and 1.18 for ξ = 2 and 4, and beyond the computed range (ℓ/ξ_{c} > 1.4) for ξ = 8 [Fig. 3(b)]. Because the noise is per site, a larger domain averages "
  "more independent noise samples, so its effective contrast-to-noise ratio grows with its area, and the recoverable "
  "region in units of ξ_{c} grows with the domain.")
p("The information bound ranks the arrangements in the opposite order at high and low resolution [Fig. 3(d)]. Without "
  "blur, dispersed sites carry I_{G} = 0.40 bits per site against 0.14 for ξ = 4, because their variance occupies every "
  "wavenumber. A total blur of one site reverses the order (0.037 against 0.076 bits per site), and at two sites, the dispersed arrangement retains 0.009 bits per site against 0.047. The most informative arrangement is therefore also "
  "the most fragile one.")
fig("Fig3_detectability.png",
    "FIG. 3. Linear recoverability and information. (a) Recoverable fraction ρ_{W}^{2} [Eq. ([#rhoW])] for islands with ξ = 4 at "
    "Γ = 2 versus transport length ℓ and instrument width s_{M}; contours at 0.25, 0.5 and 0.75. (b) The ρ_{W}^{2} = 0.5 "
    "boundary for ξ = 2, 4 and 8 with lengths scaled by the measured correlation length ξ_{c} (the ξ = 8 boundary leaves the "
    "computed range at ℓ/ξ_{c} = 1.4). (c) Predicted versus simulated squared correlation for the Wiener filter and the raw map over 60 random conditions. (d) Gaussian-channel bound I_{G} [Eq. ([#IG])] versus total Gaussian blur at Γ = 2.")
h2("D. When smoothing helps: development and frozen test")
p("Smoothing raised the AP of compact domains and lowered that of dispersed sites [Fig. 4(a)]. At Γ = 1 and φ = 0.25 "
  "without transport or blur, the AP of dispersed sites fell from 0.53 to 0.37 at s_{C} = 1, whereas that of islands with ξ = 2 rose from 0.53 to 0.89 at s_{C} = 1.5. The optimum predicted by Eq. ([#rhoF]) (stars) moved to larger s_{C} with increasing domain size, as the AP optimum did. Across the 1440 development maps, smoothing with s_{C} = 1 lowered the AP of "
  "dispersed sites in all 48 conditions without transport or blur, raised it in 85% of the dispersed conditions with "
  "ℓ > 0 or s_{M} > 0, and raised it in 99.4% of the conditions with ξ ≥ 2 [Fig. 4(b)]. The sign of the AP change "
  "predicted by Eq. ([#rhoF]) agreed with the observed sign in 1322 of the 1330 maps in which the change exceeded 0.005 "
  "[Fig. 4(c)], although Eq. ([#rhoF]) describes squared correlation rather than ranking. On the development family, the spectral rule reached a mean AP of 0.576, against 0.362 raw, 0.546 for fixed smoothing with s_{C} = 1 and 0.628 for "
  "the oracle Wiener filter. The best fixed width chosen with hindsight on the same data, s_{C} = 2, reached 0.582; "
  "the rule does not need that choice to be made in advance.")
p("On the six independent families, evaluated once with frozen settings [Fig. 4(d)], the spectral rule had a mean AP of "
  "0.644, against 0.442 for the raw map (difference 0.202, 95% CI 0.188–0.216; 446 wins, no losses and 94 ties over "
  "540 maps), 0.578 for the 3 × 3 box (difference 0.066, CI 0.058–0.075), 0.607 for fixed Gaussian smoothing (0.037, "
  "CI 0.031–0.044) and 0.580 for the bilateral filter (0.064, CI 0.057–0.072). It did not differ resolvably from the "
  "plug-in Wiener filter (0.640; difference 0.005, CI −0.002 to 0.011). The ranking was not uniform. On step edges, "
  "which are thin lines with an anisotropic spectrum, the plug-in Wiener filter was best (0.27 and 0.32 against 0.22 and "
  "0.27 for the isotropic rule), and on small grains, a fixed Gaussian was as good as the rule. Neither nonlinear "
  "smoothing (bilateral) nor a fixed window beat a choice made from the measured spectrum.")
p("Within each family, the gain over the raw map was resolved: uniform steps +0.027 (+0.019 to +0.035); bunched steps +0.080 (+0.065 to +0.097); 1024 grains +0.206 (+0.183 to +0.228); 128 grains +0.442 (+0.417 to +0.466); Ising, 4 sweeps +0.207 (+0.194 to +0.219); and Ising, 64 sweeps +0.251 (+0.217 to +0.287) (mean and 95% interval over 90 maps), so the overall result does not rest on one family. Against the plug-in Wiener filter, the rule was resolvably worse on both step families and resolvably better on both grain and both Ising families (Table S9). Over all 1440 development maps, the mean AP was 0.362 raw, 0.576 for the rule, 0.554 for the plug-in Wiener filter and 0.628 for the oracle. The sign agreement above relates a change in squared correlation, which Eq. ([#rhoF]) predicts, to a change in AP, which it does not; the link between the two is empirical."
  )
fig("Fig4_smoothing.png",
    "FIG. 4. The smoothing crossover. (a) Site-level average precision versus Gaussian smoothing width s_{C} for islands "
    "of increasing ξ and for dispersed sites (Γ = 1, φ = 0.25, ℓ = s_{M} = 0; six realizations); stars mark the optimum "
    "predicted by Eq. ([#rhoF]). (b) Mean change in AP from smoothing with s_{C} = 1, by ξ and Γ (averaged over φ, ℓ and s_{M}). "
    "(c) Predicted change in squared correlation [Eq. ([#rhoF])] versus observed change in AP for all 1440 development maps. "
    "(d) Independent surface families evaluated once with settings frozen on the development family (five realizations "
    "per condition, 90 maps per family).")
h2("E. Orientational order, handedness and defects")
p("The resultant length of Eq. ([#zbar]) follows its wrapped-normal predictions to within 0.002 for libration up to 40° "
  "[Fig. 5(c)], with the wall value lower by the factor |cos 2θ_{0}| = 0.87. Averaged over a 3 × 3 window at "
  "σ_{θ} = 20°, R was 0.80 inside domains and 0.71 on walls; the information of Eq. ([#Hchi]) falls from 2.2 nats per "
  "molecule at σ_{θ} = 5° to 0.15 nats at 40° inside domains, and the difference between domain and wall shrinks with "
  "it [Fig. 5(d)].")
p("Handedness classification shows the same crossover as Sec. IV D in the orientation channel [Fig. 5(e)]. A single "
  "molecule at σ_{θ} = 20° is classified correctly with probability 0.773; a 3 × 3 window raises this to 0.911 for "
  "ξ = 2 and 0.976 for ξ = 16. Larger windows help large domains and harm small ones: at radius 8, the accuracy is 0.98 "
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
    "(symbols, 2 × 10^{5} samples) and wrapped-normal theory (lines). (d) Order information H_{χ} [Eq. ([#Hchi])]. (e) "
    "Handedness accuracy versus window radius for four domain sizes; dashed line, single molecule. (f) Planted "
    "disclinations found (of six) and spurious defects versus coarse-graining radius.")
h2("F. Topology after transport and measurement")
p("Persistent homology separates three behaviors that ρ_{W}^{2} does not (Fig. 6). For compact islands, the number of "
  "persistent components in the Wiener estimate matched the intrinsic number within 20% in 107 of 135 conditions (median "
  "ratio 0.92), over a range in which ρ_{W}^{2} fell from 0.95 to 0.64. Networks, at comparable ρ_{W}^{2}, fragmented: "
  "their thin ribbons broke into a median of 6.3 times as many components, in only 3 of 135 conditions within 20%, while "
  "their loops were recovered within 20% in 45 of 135 conditions, mostly those with ρ_{W}^{2} ≳ 0.6 [Fig. 6(c)]. "
  "Dispersed sites lost both components and loops in all but 3 conditions. Topological recovery therefore depends on the "
  "geometry and on the homological dimension, not only on how much variance a linear estimate recovers. In no geometry "
  "did topology survive where contrast had failed: the components of islands, the most robust feature, were lost no "
  "earlier than ρ_{W}^{2} fell, and no regime with low ρ_{W}^{2} but intact topology appeared in the tested range.")
p("Counts do not show whether the recovered features are the right ones. Matching components spatially at the level e_{a}/2 (IoU ≥ 0.5; 108 new maps per geometry; Fig. S1, Table S10), island components were recovered in place with mean recall 0.81 and precision 0.92. Network components had recall 0.25 and precision 0.07: the estimate split each network into a median of 47 pieces against 8 intrinsic components. The holes of the network, its loops, were matched with recall 0.12 and precision 0.33 overall and 0.33 and 0.74 in the 36 conditions with ρ_{W}^{2} ≥ 0.6, so loop counts that agree within 20% overstate how many loops are recovered in the right place; thresholding instead at the quantile that keeps the known number of selective sites gave hole recall 0.13. Dispersed sites were recovered only without transport or blur at Γ ≥ 4 (6 of 108 conditions; component recall 0.97 there). The count agreement for island components depended on the persistence threshold: within 20% in 47%, 75% and 38% of conditions at e_{a}/4, e_{a}/2 and 3e_{a}/4, respectively."
  )
p("The stability theorem, Eq. ([#stab]), held in every case, as it must, but it was rarely informative. The sup-norm error "
  "of the affinely matched estimate was below the guarantee threshold e_{a}/2 in only 9 of 405 conditions, with a "
  "minimum of 0.41 e_{a} [Fig. 6(d)], whereas island components were in fact recovered in most conditions. The "
  "bottleneck distance itself saturated at its maximum, e_{a}/2, in most conditions, because one lost small feature "
  "fixes it. A worst-case sup-norm bound is therefore far too conservative to predict the survival of topological "
  "features under blur and noise; counts of persistent features above a threshold, or summaries less sensitive to a "
  "single feature, are the more useful measurements.")
fig("Fig6_topology.png",
    "FIG. 6. Topology after transport and measurement. (a) Betti numbers β_{0} (solid) and β_{1} (dashed) of the "
    "superlevel sets of the Wiener estimate versus threshold for one map of each geometry (ℓ = s_{M} = 1, Γ = 4); "
    "intrinsic β_{0} (filled circles) and β_{1} (open diamonds) at right. (b) Persistent components (persistence > e_{a}/2) "
    "recovered relative to the intrinsic number versus ρ_{W}^{2} for 405 maps. (c) Same for loops. (d) Sup-norm error of "
    "the affinely matched Wiener estimate; Eq. ([#stab]) guarantees recovery of all intrinsic features only to the left of the "
    "dashed line.")
h2("G. When the arrangement changes a global output")
p("Because H_{D}(0) = 1, transport and linear measurement never change the global ee. The arrangement reaches a global "
  "output only through a step that is nonlinear in the local ee or colocated with the selective sites. With recovery "
  "only at selective sites, E_{out} = Σ_{i} c_{i}e_{i}^{loc}/Σ_{i} c_{i} at ℓ = 2 is 0.391 for islands (ξ = 4) and 0.169 for "
  "dispersed sites; with a hypothetical threshold-type local step g(e) = e^{4}/(e^{4} + 0.3^{4}), the averages "
  "⟨g(e^{loc})⟩ are 0.186 and 0.047, respectively; with a hypothetical saturating step g(e) = tanh(6e)/tanh(6e_{a}), the order reverses: 0.416 and 0.646. All three coincide at ℓ = 0 (0.526, 0.226 and 0.250). The threshold step is not globally convex: "
  "it is convex below its inflection at e = 0.3(3/5)^{1/4} = 0.264 and concave above it. The direction of the effect "
  "therefore follows from where transport moves the local values relative to the inflection, not from Jensen's "
  "inequality alone: islands keep local values near e_{a}, above the inflection, whereas the local ee of dispersed sites is "
  "diluted far below it. The saturating step is concave for e > 0 and rewards dilution.")
p("On a racemic surface, an odd step, g(−e) = −g(e), gives zero global output whenever the distribution of local ee is "
  "symmetric under e → −e, as it is for a mirror-symmetric arrangement of L- and D-selective sites. Equal global "
  "populations alone do not ensure this. In simulations with equal numbers of L- and D-selective sites (one eighth of "
  "the lattice each; eight realizations), a mirror-symmetric arrangement gave |⟨g(e^{loc})⟩| < 0.001 on average at "
  "ℓ = 1–4 (realization s.d. ≤ 0.01). When the L-selective sites formed islands and the same number of D-selective sites "
  "were dispersed, the global ee was exactly zero, but the odd threshold step gave ⟨g⟩ = +0.078 ± 0.001 at ℓ = 1, and the odd saturating step gave −0.152 ± 0.003 (mean ± s.d.). The arrangement of mirror sites can thus set the sign of a "
  "nonlinear global output on a racemic surface, and the curvature of the downstream step determines which sign. Whether "
  "a surface carries such an asymmetric arrangement is a structural question that the maps discussed here can answer; "
  "an external bias, such as a net magnetization in chirality-induced spin selectivity,[@banerjee2018,naaman2012] is "
  "a separate route.")

h2("H. Anisotropic transport and ribbon arrays")
p("The anisotropic KMC (ℓ_{x} = 3, ℓ_{y} = 1) agreed with the lattice form of Eq. ([#aniso]) within sampling noise: the rms "
  "difference was 0.0087 against replicate noise of 0.0086 (R^{2} = 0.997), and the transfer functions measured along "
  "the two axes lay on their separate curves [Fig. 7(a)]. For ribbon arrays, the continuum retention of Eq. ([#Q1]) agreed "
  "with the exact lattice value within 0.012 for periods of 8–32 sites, and KMC gave 0.866 for *p* = 16 against 0.868 "
  "[Fig. 7(b)]. Without blur, the minimum resolvable period is 2πℓ_{⊥}, and it grows roughly linearly with the probe "
  "width once s_{M} exceeds ℓ_{⊥} [Fig. 7(c)].")
p("Anisotropy separates arrangements that isotropic transport treats alike [Fig. 7(d)]. At a fixed geometric-mean "
  "length of two sites, s_{M} = 1 and Γ = 2, ribbons (*p* = 16, fill factor 1/4) along the fast axis gained "
  "recoverability as A_{D} rose from 1 to 100 (ρ_{W}^{2} = 0.879 to 0.920) because their transverse length shrank, "
  "whereas the same ribbons across the fast axis lost it (0.879 to 0.715). Islands of the same area fraction lost a "
  "little (0.718 to 0.617), and dispersed sites were unrecoverable at any A_{D} (≤ 0.008). Removing 20% of the ribbons "
  "cost 0.017–0.031. On anisotropic surfaces, the relevant transport length is therefore the one perpendicular to the "
  "features, and the same pattern can be preserved or erased depending on its orientation.")
h2("I. Case study: cysteine on Au(110)-(1 × 2)")
p("Cysteine on Au(110)-(1 × 2) is a well-characterized chiral adsorption system. STM resolves individual molecules, the "
  "racemate forms homochiral dimers,[@kuhnle2002] annealed layers form monodisperse homochiral "
  "clusters,[@kuhnle2003] adsorption at chiral kink sites is enantiospecific,[@kuhnle2006] and chiral symmetry breaking "
  "has been observed on this surface.[@kuhnle2011] The substrate fixes the geometry: fcc Au with a = 0.408 nm, missing-row "
  "troughs along [1−10] with a site spacing a/√2 = 0.288 nm and a trough spacing 2a = 0.816 nm.[@binnig1983] Kinetic "
  "parameters for the molecule are not available. Au adatoms hop along the troughs with a barrier of about 0.4 "
  "eV,[@gunther1997] which constrains the substrate but not the adsorbate, so the hopping barrier E_{diff}, the "
  "desorption barrier E_{des} and the anisotropy A_{D} were swept as ranges, with ν = 10^{13} s^{−1}, t_{obs} = 1000 s, "
  "0.5-nm coarse-grained sites and Γ = 2 (supplementary material, Sec. S7). The question is which ranges allow a map to "
  "recover homochiral domains with measured ξ_{c} = 2.1 nm, the scale of the clusters, or 8.7 nm.")
p("The transport length followed the window argument of Sec. II C [Fig. 7(e)]. For E_{diff} = 0.7 eV, ℓ_{∥} peaked at "
  "14 nm near 296 K when E_{des} = 0.9 eV and at 450 nm near 390 K when E_{des} = 1.2 eV: below the peak hopping is "
  "frozen; above it, desorption ends the residence. At 298 K with E_{des} = 1.2 eV, where desorption is negligible over "
  "1000 s, ρ_{W}^{2} ≥ 0.5 for 2.1-nm domains required E_{diff} ≥ 0.86 eV with STM or 1-nm TERS; a 5-nm TERS probe "
  "never reached 0.5 for these domains (at most 0.45), and 20-nm nano-IR reached at most 0.06 [Fig. 7(f)]. For 8.7-nm domains, the threshold fell to E_{diff} ≈ 0.74 eV, and nano-IR reached 0.66. An anisotropy A_{D} = 10 lowered the "
  "thresholds by 0.02 eV. At 77 K, every barrier in the range (≥ 0.3 eV) froze transport over 1000 s, so only the probe "
  "limited recovery. The case study therefore yields windows rather than a single number: a map made at room "
  "temperature preserves an arrangement imprinted at entry only if the hopping barrier exceeds about 0.74–0.86 eV, "
  "whereas at 77 K, a barrier of about 0.2 eV suffices (Table S12). Self-assembly after annealing, as reported for "
  "cysteine,[@kuhnle2003] requires migration over many sites, which places the barrier below the threshold for the "
  "annealing temperature; the arrangement is then set by lateral interactions, which the independent-site model "
  "omits.")
h2("J. Spectral identifiability and enhancement hotspots")
p("Per-pixel unmixing followed Eq. ([#Geff]) [Fig. 8(b)]: the squared correlation between the unmixed map and the "
  "intrinsic map agreed with the exact discrete prediction within 0.017 for δ/γ = 0.08–8, and the discrete "
  "‖S_{−}‖^{2} matched the continuum expression within 0.04%. With identical spectra (δ = 0), the AP was 0.251 against a "
  "chance level of 0.250, the correct failure [Fig. 8(c)]. Spatial pooling changes the outcome at small splittings. At δ/γ = 1/3, the per-pixel squared correlation was only 0.02, yet the spectral rule, which chose s_{C} ≈ 3 sites, raised "
  "the AP from 0.32 to 0.81, because a domain pools many pixels; at δ/γ ≥ 2/3, the rule reached 0.93–0.99.")
p("Enhancement heterogeneity imitates domains [Figs. 8(d)–8(f)]. With uniform enhancement, the unmixed difference "
  "coefficient gave AP 0.72 and the single-band map 0.38, since the band intensity also carries S_{+}. As CV(G) rose to "
  "2 (U_{G} = 1/3), the squared correlation of the single-band map with G rose to 0.82 and that of the difference map "
  "to 0.21, so both increasingly showed the hotspots, and their AP fell to 0.31 and 0.59, respectively. The ratio of difference to "
  "sum coefficients removed the imprint (squared correlation with G ≤ 0.001) but amplified noise at weakly enhanced "
  "pixels, and its AP fell from 0.68 to 0.36. Smoothing both coefficients before taking the ratio kept the imprint "
  "removed and raised the AP to 0.99 at CV(G) = 0 and 0.72 at CV(G) = 2, against 0.99 and 0.79 for the smoothed difference, whose squared correlation with G reached 0.25. The ratio therefore trades detection for robustness to hotspots; it is not uniformly better. In the null case of identical spectra with CV(G) = 1, the single-band map had chance AP "
  "(0.249) and a squared correlation of 0.86 with G: a structured map that contains no chiral information. The sum "
  "coefficient c_{+} is itself a map of P_{s}G, so comparing the c_{−} and c_{+} maps, and repeating the measurement "
  "with identical spectra (an achiral analog or a racemic, achiral environment), are the falsification controls for a "
  "claimed chiral domain pattern.")
p("Finite resolution changes what the ratio estimates but not its main property (Fig. S2, Table S13). With the probe "
  "blurring the enhanced signal before unmixing, the noiseless ratio departed from the blurred intrinsic map by a "
  "relative rms error of 0.13 at s_{M} = 1 and 0.40 at s_{M} = 4 for CV(G) = 2, the enhancement-weighted "
  "averaging of Sec. II E. Its squared correlation with the blurred enhancement stayed at most 0.012 at every width, "
  "against up to 0.18 for the smoothed difference. For 0 < CV(G) ≤ 1, the smoothed ratio kept a higher AP than the "
  "smoothed difference at every probe width (at s_{M} = 2 and CV(G) = 1, 0.88 against 0.85); at CV(G) = 2, the smoothed difference was ahead by 0.06 without blur, and the two were within 0.02 at "
  "s_{M} ≥ 2. Hotspots as large as the domains hurt the ratio most: at s_{M} = 2 and CV(G) = 2, its AP was 0.88, "
  "0.74 and 0.62 for ξ_{G} = 1, 2 and 4, respectively, against 0.83, 0.76 and 0.69 for the smoothed "
  "difference.")
p("Imperfect spectral templates create false chirality (Fig. S2(c), Table S14). With identical true spectra and centered "
  "templates, hotspots alone produced none (squared correlation of the smoothed difference with G 0.001; AP "
  "0.25), because S_{+} is even and S_{−} odd about the band center. A uniform offset of the bands by 0.05γ, 0.1γ "
  "and 0.2γ turned the hotspots into an apparent ee pattern, with squared correlations of 0.34, 0.65 and 0.83 with G and spreads of 0.19, 0.30 and 0.51 in the smoothed difference map, against 0.24 for genuine contrast and 0.16 for noise "
  "alone. The ratio removed this pattern (squared correlation ≤ 0.001), and a check of whether c_{−} and "
  "c_{+} are correlated flagged it (squared correlation 0.03, 0.14 and 0.35, against zero for genuine contrast with "
  "uniform enhancement). A spatially varying band shift of the "
  "same rms is not removed by either: the smoothed difference and the smoothed ratio both followed the shift field "
  "(squared correlation 0.46, 0.77 and 0.92) with spreads of 0.21, 0.33 and 0.58, within 0.04 of the estimate 2Δ/δ_{a} "
  "of Sec. II E combined in quadrature with the noise, while c_{−} and c_{+} stayed uncorrelated; on surfaces with "
  "genuine contrast it lowered the AP from 0.89 to 0.80, 0.66 and 0.46. A sloped background with 2%, 5% and 10% edge "
  "amplitude was milder (squared correlation 0.02, 0.10 and 0.32; genuine AP 0.90, 0.88 and 0.83). In every null case, the AP against the "
  "intrinsic map stayed at chance (0.25–0.26): the false patterns are structured but unrelated to the arrangement, and "
  "in a measurement, where no intrinsic map is available, only a repeat with identical spectra or an independent "
  "map of band positions can expose them.")
h2("K. Robustness to other noise models (post hoc)")
p("After the frozen test, the frozen scorers were applied to four noise models of equal variance (Table S11). The rule "
  "kept its advantage over the raw map for white noise (28 wins, no losses), signal-dependent noise (30 wins, no "
  "losses) and scan-line drift (29 wins, one loss of 0.001), but not for spatially correlated noise, where neither the "
  "rule nor fixed smoothing helped (mean AP 0.435 raw, 0.439 rule; 15 wins and 15 losses, the largest loss 0.027). "
  "Correlated noise occupies the same wavenumbers as the domains, and a repeat-scan variance estimate treats it as "
  "white. Under scan-line drift, a fixed Gaussian beat the rule (0.563 against 0.512), and the plug-in Wiener filter "
  "barely improved on the raw map (0.442). The no-loss result of the frozen test therefore holds for white and "
  "signal-dependent noise; with correlated noise, the noise spectrum itself has to be estimated, for example, from repeat scans of a featureless region.")
fig("Fig7_anisotropy_au110.png",
    "FIG. 7. Anisotropic transport and the Au(110) case study. (a) Transfer functions along the fast (x) and slow (y) "
    "axes measured from anisotropic KMC (symbols; ℓ_{x} = 3, ℓ_{y} = 1) and the lattice form of Eq. ([#aniso]) (lines). "
    "(b) Fundamental-mode retention of ribbon arrays: exact lattice value (circles) and KMC (star) versus Eq. ([#Q1]). "
    "(c) Smallest period with Q_{1} ≥ 1/2 versus probe width, in units of ℓ_{⊥}. (d) Recoverable fraction of "
    "matched-energy arrangements (φ = 0.25) versus anisotropy at fixed geometric-mean length 2, s_{M} = 1, Γ = 2. (e) "
    "Transport length along the troughs of Au(110)-(1 × 2) versus temperature for three hopping barriers and two "
    "desorption barriers (solid E_{des} = 0.9 eV, dashed 1.2 eV; ν = 10^{13} s^{−1}, t_{obs} = 1000 s); dotted lines at 2 "
    "and 10 nm. (f) Recoverable fraction at 298 K versus hopping barrier for four probes (Gaussian point-spread functions "
    "of the stated FWHM) and two domain sizes (solid ξ_{c} = 2.1 nm, dashed 8.7 nm; E_{des} = 1.2 eV, A_{D} = 1, Γ = 2). Kinetic parameters are assumptions swept as ranges, not measured "
    "values for cysteine.")
fig("Fig8_spectroscopy.png",
    "FIG. 8. Spectroscopic readout. (a) Diastereomeric band pairs (Lorentzian, half-width γ) for two splittings. (b) "
    "Squared correlation of the per-pixel unmixed map with the intrinsic map versus δ/γ: continuum theory [Eq. ([#Geff])], "
    "exact discrete prediction and simulation (three realizations; islands, ξ = 4, φ = 0.25). (c) Average precision of "
    "the unmixed map, raw and with the spectral rule; dashed line, chance (φ). At δ = 0, both fall to chance. (d) Average "
    "precision of five readouts versus the coefficient of variation of a log-normal enhancement field (δ/γ = 2.7). (e) "
    "Squared correlation of each readout with the enhancement field. (f) Single-band map with identical spectra "
    "(δ = 0) and CV(G) = 1 (64 × 64 corner); orange contours mark the true domains, which the map does not show.")

# =====================================================================================================================
h1("V. DISCUSSION")
h2("A. What each technique can recover")
p("Table I places common surface probes on the length axis of Fig. 3. Taking the rms width as FWHM/2.35, and using the "
  "finding that ρ_{W}^{2} ≥ 0.5 at Γ = 2 requires s_{M} ≲ ξ_{c} (0.8–1.3 ξ_{c} over the tested domain sizes), a probe "
  "resolves the arrangement of domains with ξ_{c} ≳ FWHM/2.35. STM and TERS resolve single adsorbates and hence also "
  "the orientation and topology channels; nanoscale infrared methods resolve domains of roughly 10 nm and larger; "
  "far-field Raman and nonlinear optics see only domains of hundreds of nanometers or larger and otherwise report a "
  "spatial average, in which the arrangement is invisible by Eq. ([#ee_ads]). The transport length is an independent axis: ℓ "
  "ranges from below one site for strongly chemisorbed species to far beyond any resolution for mobile physisorbed "
  "ones,[@barth2000,alanissila2002] and a map can lose the arrangement to transport however fine the probe. "
  "Temperature moves a surface along this axis, but not monotonically: by Eq. ([#ellT]), ℓ falls with temperature when "
  "desorption ends the residence and rises when the observation window does, and on anisotropic surfaces the relevant "
  "length is the one perpendicular to the features (Secs. IV H and IV I). For vibrational probes, the contrast-to-noise "
  "ratio itself is set by the splitting of diastereomeric bands, Eq. ([#Geff]), and is zero for identical spectra.")
table("TABLE I. Lateral resolution of surface probes and the smallest domains whose arrangement they can recover "
      "(ρ_{W}^{2} ≥ 0.5 at Γ = 2 needs s_{M} ≲ ξ_{c}; s_{M} ≈ FWHM/2.35). Order-of-magnitude values.",
      ["Probe", "Lateral resolution (FWHM)", "Smallest recoverable ξ_{c}", "Channels available"],
      [["STM[@binnig1982,kuhnle2002]", "≈ 0.1–0.2 nm", "single molecules", "handedness count, orientation, topology"],
       ["TERS[@stockle2000,zhang2013,lee2019]", "≈ 0.5–10 nm (sub-nm demonstrated)", "≈ 0.2–4 nm", "vibrational (diastereomeric) contrast; orientation in favorable cases"],
       ["Nano-FTIR/AFM-IR[@huth2012,dazzi2017]", "≈ 10–20 nm", "≈ 4–9 nm", "vibrational contrast"],
       ["Confocal Raman (visible)", "≈ 300 nm (diffraction)", "≈ 130 nm", "vibrational contrast"],
       ["Chiral SHG/SFG[@shen1989,petralli1993,belkin2005]", "optical spot (diffraction-limited in microscopy)", "≳ 0.2–1 µm", "interfacial handedness, linear in ee to first order"]],
      [3.6, 4.2, 3.6, 5.0])
h2("B. Hypotheses and outcomes")
p("Table II states the hypotheses that the calculations tested, the falsification control for each, and what they "
  "showed. Several outcomes were negative or partial: topology did not outlive contrast, the stability theorem did not "
  "predict topological survival, the rule's advantage did not extend to correlated noise, the hotspot-free ratio readout "
  "paid for its invariance in noise and became an enhancement-weighted average under blur, imperfect spectral "
  "templates created false chirality, and a racemic surface did not guarantee a zero nonlinear output. They are reported "
  "because they bound what the descriptors and the processing can add to the analysis of measured maps.")
table("TABLE II. Hypotheses tested in this work, with the control that would falsify each.",
      ["Hypothesis", "Test and falsification control", "Outcome"],
      [["H1. Surfaces with identical energies and global ee differ in measurable spatial statistics", "Spectra and Betti numbers of matched surfaces (Fig. 1); control: equal ee_{ads}", "Supported: spectra and β_{0}, β_{1} differ by orders of magnitude"],
       ["H2. Entry selection plus enantiomer-independent transport acts as the linear filter of Eqs. ([#HD]), ([#subord]) and ([#aniso])", "Isotropic and anisotropic KMC versus analytic filters (Figs. 2, 7); control: residual versus replicate noise", "Supported: residual equal to sampling noise; mean preserved"],
       ["H3. The benefit of smoothing changes sign and is predictable from spectra", "1440 development maps; frozen test on 540 maps (Fig. 4); control: settings fixed before the test", "Supported: sign predicted in 1322/1330; rule never lost to the raw map"],
       ["H4. Orientation descriptors add information beyond a scalar ee map", "Synthetic molecular-resolution maps (Fig. 5); control: noise-only defects", "Supported: winding separates walls from defects and survives coarse-graining"],
       ["H5. Topological features survive where linear contrast fails", "405 + 324 maps, persistence and IoU matching (Figs. 6, S1); control: dispersed sites", "Not supported in the tested range; island components recovered in place, network loops mostly not"],
       ["H6. The sup-norm stability bound predicts which features survive", "Same maps", "Not useful: guarantee applies in 9/405 conditions"],
       ["H7. Anisotropic transport filters ribbons only through the transverse length", "Lattice, continuum and KMC retention; ribbons along versus across the fast axis (Fig. 7)", "Supported: Q_{1} within 0.012 of the lattice value; orientation sets the retention"],
       ["H8. A vibrational map carries chiral contrast only through S_{−}", "Unmixing at δ/γ = 0–8 (Fig. 8); control: identical spectra", "Supported: chance AP at δ = 0; Eq. ([#Geff]) followed"],
       ["H9. Enhancement hotspots imitate domains, and a ratio readout removes them", "CV(G) = 0–2 (Fig. 8); control: identical spectra with hotspots", "Partly: the ratio removes the imprint, also under blur, but becomes an enhancement-weighted average; smoothed, it leads the smoothed difference up to CV(G) = 1 and trails it at CV(G) = 2"],
       ["H10. The rule's advantage holds beyond white noise", "Four noise models, post hoc (Table S11)", "Not for correlated noise (15 losses in 30 maps)"],
       ["H11. On a racemic surface an odd nonlinear step gives zero output", "Mirror-symmetric versus islands-versus-dispersed arrangements (Sec. IV G)", "Not supported in general: zero only for mirror-symmetric arrangements"],
       ["H12. Imperfect spectral templates do not create false chiral contrast", "Identical true spectra with band offset, band-shift field or sloped background (Fig. S2); control: genuine contrast at equal noise", "Not supported: a band-shift field of 0.1γ gives false contrast larger than the genuine one, and the ratio does not remove it"]],
      [5.4, 5.4, 5.6])
h2("C. Experimental tests")
p("The calculations suggest five measurements. (1) Matched surfaces: two surfaces with the same chemistry and the same "
  "distribution of selective sites but different arrangements, for example, vicinal crystals with uniform versus bunched "
  "steps at the same miscut,[@jeong1999] should give the same area-averaged ee [Eq. ([#ee_ads])] but different spectra, Betti "
  "numbers and maps. (2) Transport versus equilibrium: in the entry-selection regime, maps of the adsorbed layer or of "
  "products should blur according to Eq. ([#subord]) as the transport length increases, with its temperature "
  "dependence set by the competition of activated hopping, desorption and the observation window [Eq. ([#ellT])], and "
  "the kernel shape, cusped for exponential "
  "residence and Gaussian for a fixed delay, is itself a kinetic observable; if the layer is equilibrated, the map should "
  "not blur at all. (3) Processing: smoothing or denoising of TERS or nano-IR maps should be chosen from the measured "
  "spectrum and a noise estimate from a repeat scan, as in the spectral rule, rather than fixed in advance; and in STM "
  "images of chiral domains, winding numbers of coarse-grained orientation fields distinguish disclinations from walls "
  "and from noise. (4) Temperature windows: for cysteine on Au(110)-(1 × 2), maps made after deposition at low "
  "temperature and again after stepwise warming should show any arrangement imprinted at entry fading once the "
  "transverse transport length reaches the domain size; the temperature at which it fades bounds the hopping barrier "
  "through Eq. ([#ellT]), and patterns aligned with the troughs should outlast those across them. (5) Spectroscopic "
  "controls: a claimed chiral domain pattern in TERS or SERS should appear in the difference coefficient c_{−} and not "
  "in the sum coefficient c_{+}, should vanish for an achiral analog or an achiral environment in which the two "
  "enantiomers have identical spectra, and should be reported with the band splitting and linewidth that set "
  "Γ_{eff}, together with a map of band positions, since a band-shift field of a tenth of a linewidth can imitate the "
  "pattern when δ ≲ γ.")
h2("D. Limitations")
p("Everything here is simulated. The surfaces are lattice models with two site types and equal occupancy; there are no "
  "lateral interactions, no coverage dependence of diffusion and no trapping, all of which real surfaces "
  "show,[@barth2000,alanissila2002] and anisotropy enters only as two constant diffusion coefficients. The measurement "
  "model is linear in ee with a Gaussian point-spread function; tip convolution is absent, and correlated, "
  "signal-dependent and scan-line noise were tested only after the frozen test. The spectroscopic model uses "
  "Lorentzian bands, a log-normal enhancement field with an assumed correlation length rather than an electromagnetic "
  "calculation of the tip or substrate field, and no coverage-dependent band shifts or orientation-dependent selection "
  "rules. The Au(110) case study takes its geometry from the literature but sweeps the kinetic parameters, which are not "
  "known for cysteine, and assumes a single attempt frequency. The development and test families were written by the "
  "author, so the frozen test shows robustness across generator families rather than across instruments. The "
  "orientation maps assume measured molecular angles. The topological results cover three geometries and three "
  "persistence thresholds. Analysis of measured STM, TERS and nano-IR maps of chiral adlayers is the necessary next "
  "step.")

h2("E. Outlook: persistence on prebiotic surfaces")
p("The transfer function also describes what the surface itself keeps, independently of any probe. Without "
  "measurement, the fraction of the arrangement variance that survives transport is Σ_{k≠0} S H_{D}^{2}/Σ_{k≠0} S, "
  "which is larger for compact domains than for dispersed sites and, on anisotropic surfaces, larger for patterns whose "
  "wavevectors lie along the slow axis, such as ribbons running along the fast axis. Mineral surfaces adsorb amino "
  "acids enantioselectively,[@hazen2001,hazensholl2003] so geometry-dependent persistence could determine how long "
  "enantioenriched regions remain locally concentrated before further reactions. Persistence alone is physical sorting, "
  "not selection: an evolutionary role would further require arrangements that template their handedness or geometry "
  "in newly formed domains, an amplification mechanism[@blackmond2004] and a source of initial asymmetry, none of which "
  "is modeled here.")

# =====================================================================================================================
h1("VI. CONCLUSIONS")
p("The global enantiomeric excess of a chiral surface is the zero-wavenumber part of its site map, and the arrangement "
  "of selective sites is everything else. For selection at entry followed by enantiomer-independent migration, transport "
  "filters the map by the Laplace transform of the residence-time distribution, which kinetic Monte Carlo confirms "
  "within sampling noise for isotropic and anisotropic hopping; within the independent-site equilibrium model, diffusion "
  "obeying detailed balance does not attenuate the local selectivity. On anisotropic surfaces, the transport length "
  "perpendicular to a pattern determines how much of it survives, and the transport length can depend nonmonotonically "
  "on temperature when a finite observation window, rather than desorption, ends the residence. Closed-form linear recoverability and an information "
  "bound then say how much of the arrangement a probe can recover, and the same expression predicts when smoothing "
  "helps: it helps compact domains, harms dispersed sites measured sharply, and is best chosen from the measured "
  "spectrum, as long as the noise is close to white. In vibrational intensity maps, the local chiral signal is carried "
  "by the difference spectrum of distinguishable adsorbed states; enhancement hotspots and spatially varying band "
  "shifts produce domain-like maps, and controls with identical spectra expose them. At molecular resolution, orientational order distinguishes domains from walls, and winding numbers "
  "distinguish walls from defects robustly. Persistent homology separates geometries that linear measures do not, but "
  "in the tested range, topology did not outlive contrast, and the worst-case stability bound was too conservative to "
  "predict it.")

SUPP = ("See the supplementary material for the derivation of the lattice transfer functions and the smoothing criterion, "
        "the kinetic Monte Carlo algorithm, the frozen settings record, full development and test tables, and the Python "
        "code that reproduces every figure and number (also archived at https://doi.org/10.5281/zenodo.25125834).")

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
        "https://doi.org/10.5281/zenodo.25125834, reference number [[REF]], and within the article and its supplementary "
        "material. The code is also available at https://github.com/sandlerleon/chiral-adsorption-domains (release v1.2.2).")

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
    "code2026": "L. Sandler, Code and data for: Recoverability of chiral adsorption domains in surface spectroscopy and microscopy: Anisotropic transport, spectral identifiability, and topology, version 1.2.2, Zenodo (2026), https://doi.org/10.5281/zenodo.25125834.",
    "binnig1982": "G. Binnig, H. Rohrer, Ch. Gerber, and E. Weibel, Phys. Rev. Lett. **49**, 57 (1982).",
    "kuhnle2003": "A. Kühnle, T. R. Linderoth, and F. Besenbacher, J. Am. Chem. Soc. **125**, 14680 (2003).",
    "kuhnle2006": "A. Kühnle, T. R. Linderoth, and F. Besenbacher, J. Am. Chem. Soc. **128**, 1076 (2006).",
    "kuhnle2011": "A. Kühnle, T. R. Linderoth, and F. Besenbacher, Top. Catal. **54**, 1384 (2011).",
    "gunther1997": "S. Günther, A. Hitzke, and R. J. Behm, Surf. Rev. Lett. **4**, 1103 (1997).",
    "binnig1983": "G. Binnig, H. Rohrer, Ch. Gerber, and E. Weibel, Surf. Sci. **131**, L379 (1983).",
    "hiraoka2016": "Y. Hiraoka, T. Nakamura, A. Hirata, E. G. Escolar, K. Matsue, and Y. Nishiura, Proc. Natl. Acad. Sci. U.S.A. **113**, 7035 (2016).",
    "barron2004": "L. D. Barron, *Molecular Light Scattering and Optical Activity*, 2nd ed. (Cambridge University Press, Cambridge, 2004).",
    "fang2008": "Y. Fang, N.-H. Seong, and D. D. Dlott, Science **321**, 388 (2008).",
}


def eqnums():
    """Equation numbers in order of appearance; text refers to equations as [#label]."""
    return {b[2]: i + 1 for i, b in enumerate([b for b in B if b[0] == "eq"])}


def resolve(text):
    import re as _re
    EQ = eqnums()
    return _re.sub(r"\[#(\w+)\]", lambda m: str(EQ[m.group(1)]), text)
