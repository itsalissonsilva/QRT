# Experiment 1 code: spectral geometry of geometry-free qubit models

Code for work package 1 and Experiment 1 of
`../emergent_spacetime_research_proposal.md`. The findings are in `../reports/WP1_Experiment1_report.md`.

## Layout

| Path | Contents |
|---|---|
| `sgeom/meanwidth.py` | Exact mean width W(S) = V₁(conv S) in ≤3 dimensions, Monte Carlo above that; classical MDS |
| `sgeom/network_price.py` | Network prices: shortest-path wire metric, Steiner cut LP, Held–Karp LP, exact TSP, Steiner tree |
| `sgeom/metrics.py` | Triangle inequality, CAT(0) four-point inequality (paper eq. 4.5), Euclidean defect, Hausdorff and spectral dimension, causal residual |
| `sgeom/behrend.py` | Brute-force check that a k-cycle of wires restricts to a shared label on arithmetic progressions |
| `sgeom/hamiltonians.py` | XXZ Hamiltonian from a coupling matrix only; coupling ensembles |
| `sgeom/quantum.py` | Exact diagonalisation, mutual information, infinite-temperature OTOC arrival times |
| `sgeom/control.py` | GRAPE with exact gradients; minimal preparation time under always-on couplings |
| `scripts/test_core.py` | Sanity checks (all must print `ok`) |
| `scripts/run_geometry_benchmarks.py` | Benchmark A: network price vs mean width on point sets |
| `scripts/run_xxz_ensembles.py` | Experiment 1, quantum part (N = 10 by default; set `SGEOM_N`) |
| `scripts/run_network_geometry_largeN.py` | Benchmark B: large-N network wire geometry (N ≈ 400–512) |
| `scripts/run_control.py` | Single-copy optimal-control costs versus the spectral axioms |
| `scripts/analyse_xxz_results.py` | Post-processing of the quantum run (mutual information normalised by I₀ = 2 bits) |
| `scripts/run_continuum_limit.py` | Benchmark C: continuum limit of the network wire metric, N = 200–3200 |
| `scripts/run_theoremA_demo.py` | Illustration of Theorem A (Schmidt rank versus entropy; LOCC α-prices) |
| `results/` | JSON outputs and figures |

## Running

From this folder (Python ≥ 3.10 with numpy, scipy, matplotlib, networkx):

```powershell
python scripts/test_core.py
```
```powershell
python scripts/run_geometry_benchmarks.py
```
```powershell
python scripts/run_xxz_ensembles.py
```
```powershell
python scripts/run_network_geometry_largeN.py
```
```powershell
python scripts/run_control.py
```

```powershell
python scripts/analyse_xxz_results.py
```
```powershell
python scripts/run_continuum_limit.py
```
```powershell
python scripts/run_theoremA_demo.py
```

Approximate runtimes on an 8-core laptop:

| Script | Runtime |
|---|---|
| `test_core.py` | 15 s |
| `run_geometry_benchmarks.py` | 80 s |
| `run_xxz_ensembles.py` | 14 min |
| `run_network_geometry_largeN.py` | 3 min |
| `run_control.py` | 12 min (8 parallel workers) |
| `analyse_xxz_results.py` | 5 s |
| `run_continuum_limit.py` | 3 min |
| `run_theoremA_demo.py` | 5 s |