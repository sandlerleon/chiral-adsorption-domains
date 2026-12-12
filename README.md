# Chiral adsorption domains: transport, measurement, orientation and topology

Code, results and manuscript for

> L. Sandler, "Survival of contrast, orientational order, and topology of chiral adsorption domains under surface
> transport and finite-resolution measurement" (manuscript prepared for *The Journal of Chemical Physics*).

Archived on Zenodo: code and data https://doi.org/10.5281/zenodo.25110558, manuscript preprint
https://doi.org/10.5281/zenodo.25110555.

## Contents

| folder | content |
|---|---|
| `code/` | `cd_core.py` (surfaces, transfer functions, KMC, filters, orientation, persistent homology), `run_experiments.py` (all stages), `make_figures.py` (Figs. 1–6 and `summary.json`); see `code/README.md` |
| `results/` | JSON/NPZ output of every stage, including `frozen_settings.json` (written before the independent test) and `test_results.json` |
| `figs/` | Figs. 1–6 (PNG 300 dpi, TIFF 600 dpi) |
| `build/` | `content.py` (manuscript text), `build_manuscript.py`, `build_si.py` (python-docx) |
| `manuscript/` | manuscript (docx, pdf) and supplementary material (pdf) |

## Reproduce

```
pip install numpy scipy scikit-learn numba gudhi matplotlib python-docx
cd code
python run_experiments.py baseline kmc detect dev freeze test orient topo readout
python make_figures.py
cd ../build
python build_manuscript.py ../figs ../manuscript/Manuscript_JCP.docx
python build_si.py ../results ../code ../manuscript/Supplementary_Material.docx
```

`freeze` and `test` refuse to overwrite their outputs: the independent test is meant to run once. Move
`results/frozen_settings.json` and `results/test_results.json` to another folder before a full rerun.

## Licenses

Code: MIT (`LICENSE`). Manuscript, supplementary material and figures: CC BY 4.0 (`manuscript/LICENSE`).
