# Experiment 3 (WP3): code and data

The reports are in `../../audits/WP3A_*.md`, `WP3B_*.md`, `WP3C_*.md` and `WP3D_*.md`. Run every script from this folder, for example `python A/confluence.py`. Outputs go to `<package>/results/*.json`.

| Path | Purpose | Runtime |
|---|---|---|
| `common/rewriting.py` | Binary-edge rewriting engine with events, dependency DAG, labels (matter), foliations | – |
| `common/causal.py` | Causal-set tools: closure, intervals, Myrheim–Meyer, chains, abundances, Benincasa–Dowker action and smeared curvature, sprinklings, Gromov δ, spectral and ball dimensions | – |
| `A/confluence.py` | Braid (Yang–Baxter) and Fibonacci pentagon quantum confluence; rigidity; classical confluence of rewriting rules | 1 min |
| `A/causal_spacetime.py` | Model zoo and controls: MM and chain dimension, abundances, spectral dimension, Gromov δ, foliation dependence | 5 min |
| `B/geometry_actions.py` | Spectral Regge identity and Schläfli check; parameter blindness of history ranks | 1 min |
| `B/curvature_calibration.py` | Causal-set curvature calibration (Minkowski, dS, AdS); Ollivier–Ricci calibration; simplicial reconstruction test | 4 min |
| `B/matter_response.py` | Matter-competition rewriting: lapse, expansion deficit, species universality | 3 min |
| `C/history_entanglement.py` | Entanglement versus history min-cut (brickwork, braid, rewriting with isometries); mutual information versus history distance | 6 min |
| `C/scalar_probe.py` | Free-scalar probe on emergent and reference graphs: BW modular fit, IR and front velocities | 4 min |
| `C/modular_first_law.py` | Critical-chain benchmark: full-state BW, modular flow of observables, first-order Clausius relation | 2 min |
| `D/audit_wp2_claims.py` | Audit of the WP2 holonomy law (general formula) and of generic rank against min-cut | 1 min |
