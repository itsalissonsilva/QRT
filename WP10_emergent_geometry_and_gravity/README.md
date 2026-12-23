# WP10 — Emergent Lorentzian geometry and gravitational dynamics: computational package

28 November 2026.

**Status:** nothing has been submitted, and no journal has been contacted.

## Layout

| Path | Content |
|---|---|
| `WP10_0_WP9_audit_and_corrections.md` | ten corrections to WP9 |
| `WP10A_…` to `WP10H_…` | work-package reports |
| `WP10_final_synthesis.md` | levels, gates and answers to Q1–Q20 |
| `WP10_research_log.md` | chronological log, including failed attempts |
| `WP10_theorem_dependency_ledger.md` | status and dependencies of every claim |
| `code/` | scripts, `results/` (JSON, logs, caches), `tests/`, `figures/` |
| `paper/` | `main.tex`, `references.bib`, `figures/`, and the compiled manuscript |

## Scripts

| Script | Purpose | Runtime (single core) |
|---|---|---|
| `tomography2d.py` | inverse-eikonal tomography, three curvature methods, anisotropic and Finsler controls, 2D local Regge | ~25 min (arrival maps cached in `results/tomo_cache_*.npz`) |
| `s3_walls.py` | global walls vs Regge on S³ | ~2 min |
| `regge3d.py` | 3D local Regge from pair arrivals | ~15 min |
| `modular.py` | Petz/relative-modular identity; BW modular temperature vs arrival times (mpmath, 320 digits) | ~30–40 min |
| `modular_reversed.py` | diagnostic: BW with the cut on the fast side (cutoff-mismatch test); appends `bw_reversed` to `modular.json` | ~15 min |
| `modular_smooth.py` | diagnostic: BW for a smooth (width 10) matched profile; appends `bw_smooth` | ~8 min |
| `induced_action.py` | exact induced static action (three sectors, two regulators), BO kinetic metric, area law, Newton constants | ~10 min |
| `dynamics.py` | BO backreaction of the lapse, point-source responses, moving-medium lapse and shift, species | ~2 min |
| `replica.py` | Rényi area coefficients, invariance check | ~1 min |
| `plot_results.py` | six-panel summary figure | seconds |

## Reproduce

Run from `code/`:

```powershell
python tomography2d.py
```

```powershell
python s3_walls.py
```

```powershell
python regge3d.py
```

```powershell
python modular.py
```

```powershell
python modular_reversed.py
```

```powershell
python induced_action.py
```

```powershell
python dynamics.py
```

```powershell
python replica.py
```

```powershell
python plot_results.py
```

```powershell
python -m pytest tests -q
```

`dynamics.py` reads `results/induced_action.json`, so run `induced_action.py` first. `regge3d.py` imports `V1_simplex` and `dihedral` from `../WP9_spectral_relational_curvature/code/regge_sections.py`.

## Dependencies

- Python 3.14, numpy, scipy, mpmath, matplotlib, pytest;
- Tectonic, to compile the paper.

## Regulators and conventions

- Lattice spacing 1 (dynamics) or δ (tomography), and ħ = 1.
- Matter mass μ² = 0.01 in the induced-action and entropy computations.
- Two lattice regulators: nearest-neighbour, and the improved fourth-order Laplacian (J₁ = 4/3, J₂ = −1/12).
- Arrival observable: time of peak |G| (commutator response) with sub-step parabolic refinement.
- Absorbing zones are part of the measurement protocol only. They never enter the modular computation.
