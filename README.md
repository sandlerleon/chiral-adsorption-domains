# Chiral adsorption domains: transport, measurement, orientation and topology

Code, results and manuscript for

> L. Sandler, "Recoverability of chiral adsorption domains in surface spectroscopy and microscopy: Anisotropic
> transport, spectral identifiability, and topology" (manuscript prepared for *The Journal of Chemical Physics*;
> titled "Survival of contrast, orientational order, and topology of chiral adsorption domains under surface transport
> and finite-resolution measurement" up to v1.1.0).

Archived on Zenodo (concept DOIs resolve to the latest version): code and data
https://doi.org/10.5281/zenodo.25110557 (v1.2.2: https://doi.org/10.5281/zenodo.25125834; v1.1.0:
https://doi.org/10.5281/zenodo.25110823; v1.0.0:
https://doi.org/10.5281/zenodo.25110558), manuscript preprint https://doi.org/10.5281/zenodo.25110554.

## v1.2.2

Language edit of the manuscript (Rubriq), merged selectively; corrected the extension runtime stated in Methods (6 min 25 s). Code and results unchanged.

## v1.2.1

Added a short outlook (Sec. V E) on geometry-dependent persistence on prebiotic surfaces; version labels updated.

## v1.2.0 (final revision before submission)

Added: enhancement hotspots under finite instrument resolution (stage `psf`: the ratio readout becomes an
enhancement-weighted local average but still removes the hotspot imprint) and false chirality from imperfect spectral
templates (stage `templates`: a spatially varying band shift mimics enantiomeric excess for weakly split bands and is not
removed by the ratio); Fig. S2, Tables S13-S14. Qualified: ribbon survival, temperature dependence and spectroscopic
identifiability claims; documented tie-breaking in the identical-spectra null. New title; `code/LICENSE`. All earlier
stages are unchanged and reproduce exactly.

## v1.1.0 (revision after review)

Added: anisotropic transport (exact lattice filter, KMC check) and ribbon detectability; a case study anchored in the
geometry of cysteine on Au(110)-(1x2) with unknown barriers swept as ranges and the temperature dependence of the
transport length; a spectroscopic forward model (diastereomeric difference spectrum, identifiability, enhancement
hotspots, falsification controls); spatial matching (IoU) of topological features and persistence-threshold
sensitivity; post hoc robustness of the frozen scorers to correlated, signal-dependent and scan-line noise; per-family
bootstrap intervals; racemic surfaces on which the arrangement sets the sign of a nonlinear output; pinned
`code/requirements.txt`. Corrected: scope of the equilibrium statement, the convexity (Jensen) argument, and the
lifetime conventions and second derivative in the supplementary derivations. The v1.0 stages and the frozen test are
unchanged and reproduce exactly.

## Contents

| folder | content |
|---|---|
| `code/` | `cd_core.py` (surfaces, transfer functions, KMC, filters, orientation, persistent homology), `run_experiments.py` (v1.0 stages), `make_figures.py` (Figs. 1–6 and `summary.json`), `cd_ext.py` + `run_extensions.py` + `make_figures_ext.py` (v1.1-v1.2 extensions, Figs. 7, 8, S1, S2, `summary_ext.json`), `requirements.txt`; see `code/README.md` |
| `results/` | JSON/NPZ output of every stage, including `frozen_settings.json` (written before the independent test) and `test_results.json` |
| `figs/` | Figs. 1–8, S1 and S2 (PNG 300 dpi, TIFF 600 dpi) |
| `build/` | `content.py` (manuscript text), `build_manuscript.py`, `build_si.py` (python-docx) |
| `manuscript/` | manuscript (docx, pdf) and supplementary material (pdf) |

## Reproduce

```
pip install -r code/requirements.txt
cd code
python run_experiments.py baseline kmc detect dev freeze test orient topo readout
python make_figures.py
python run_extensions.py aniso ribbons au110 spectro topomatch noise racemic psf templates
python make_figures_ext.py
cd ../build
python build_manuscript.py ../figs ../manuscript/Manuscript_JCP.docx
python build_si.py ../results ../code ../manuscript/Supplementary_Material.docx
```

`freeze` and `test` refuse to overwrite their outputs: the independent test is meant to run once. Move
`results/frozen_settings.json` and `results/test_results.json` to another folder before a full rerun.

## Licenses

Code: MIT (`LICENSE`). Manuscript, supplementary material and figures: CC BY 4.0 (`manuscript/LICENSE`).
