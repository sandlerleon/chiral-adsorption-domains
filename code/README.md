# Chiral adsorption domains: transport, measurement, orientation and topology

Code for the manuscript "Recoverability of chiral adsorption domains in surface spectroscopy and microscopy:
Anisotropic transport, spectral identifiability, and topology" (submitted to The Journal of Chemical Physics).

## Requirements

Python 3.11 (results produced with 3.11.9). Pinned versions are in `requirements.txt`:

```
pip install -r requirements.txt
```

## Files

| file | content |
|---|---|
| `cd_core.py` | surfaces (islands, networks, dispersed; step edges, Voronoi grains, Ising domains), transfer functions, filters and scorers, kinetic Monte Carlo, orientation statistics, persistent homology |
| `run_experiments.py` | stages `baseline kmc detect dev freeze test orient topo readout`; each writes JSON/NPZ to `../results/` |
| `make_figures.py` | Figs. 1–6 (`../figs/`, PNG 300 dpi + TIFF 600 dpi) and `../results/summary.json` |
| `cd_ext.py` | v1.1 extensions: anisotropic transfer function and KMC, ribbon arrays, Au(110) residence model, spectroscopic bands, unmixing and enhancement fields, periodic component matching |
| `run_extensions.py` | stages `aniso ribbons au110 spectro topomatch noise racemic psf templates` (`psf` and `templates` added in v1.2: hotspots under finite resolution, false chirality from spectral templates); write `../results/ext_*.json` |
| `make_figures_ext.py` | Figs. 7, 8, S1, S2 and `../results/summary_ext.json` (per-family bootstrap intervals, noise-model and topology-matching summaries) |

## Run

```
python run_experiments.py baseline kmc detect dev freeze test orient topo readout
python make_figures.py
python run_extensions.py aniso ribbons au110 spectro topomatch noise racemic psf templates
python make_figures_ext.py
```

Measured on an Intel Core i7-4770 (3.4 GHz), Windows 10, Python 3.11.9: the first command takes 9 min 57 s (KMC
5.5 min) and the extensions 6 min 25 s. A clean rerun of the first command reproduced every result file exactly,
apart from timestamps and timings.

## Frozen test protocol

`freeze` writes `frozen_settings.json` after the development stage and refuses to overwrite it. `test` evaluates the
six independent surface families once and refuses to run if `test_results.json` exists. To repeat the test, move the
existing file to another folder first.

## License

MIT; see `LICENSE`.
