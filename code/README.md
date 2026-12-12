# Chiral adsorption domains: transport, measurement, orientation and topology

Code for the manuscript "Survival of contrast, orientational order, and topology of chiral adsorption domains under
surface transport and finite-resolution measurement" (submitted to The Journal of Chemical Physics).

## Requirements

Python 3.11, numpy, scipy, scikit-learn, numba, gudhi (3.13), matplotlib.

```
pip install numpy scipy scikit-learn numba gudhi matplotlib
```

## Files

| file | content |
|---|---|
| `cd_core.py` | surfaces (islands, networks, dispersed; step edges, Voronoi grains, Ising domains), transfer functions, filters and scorers, kinetic Monte Carlo, orientation statistics, persistent homology |
| `run_experiments.py` | stages `baseline kmc detect dev freeze test orient topo readout`; each writes JSON/NPZ to `../results/` |
| `make_figures.py` | Figs. 1–6 (`../figs/`, PNG 300 dpi + TIFF 600 dpi) and `../results/summary.json` |

## Run

```
python run_experiments.py baseline kmc detect dev freeze test orient topo readout
python make_figures.py
```

Total run time is under 30 min on a laptop CPU (KMC about 6 min).

## Frozen test protocol

`freeze` writes `frozen_settings.json` after the development stage and refuses to overwrite it. `test` evaluates the
six independent surface families once and refuses to run if `test_results.json` exists. To repeat the test, move the
existing file to another folder first.

## License

MIT.
