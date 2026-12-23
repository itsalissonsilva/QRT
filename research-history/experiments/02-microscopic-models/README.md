# Experiment 2: comparative probes of microscopic frameworks (WP2)

One script per probe. Each reuses `../01-spectral-geometry/sgeom` and writes to `results/`. The write-up is `../reports/WP2_comparative_report.md`.

| Script | Report section | What it tests | Runtime |
|---|---|---|---|
| `quotient_geometry.py` | §2 | Quotients of spectral flats (circle, torus, CP¹ = S³/U(1)): four-point violations; holonomy-sensitive shared-label prices; GHY identity W = (1/2π)∫K dA in ℝ³ | ~20 min |
| `multipartite_resources.py` | §3 | (a) exact hypergraph cut LP with unit-price 3-body resources; (b) interface-priced collective resource (min-cut domains) in 2D and 3D | ~4 min |
| `relational_rewriting.py` | §4 | Wolfram rule {{x,y},{x,z}} → {{x,z},{x,w},{y,w},{z,w}}: dimension across update orders; history min-cuts versus boundary and volume | ~2 min |
| `rewriting_history_geometry.py` | §4 | History distance versus spatial distance (hyperbolic bulk test) | ~1 min |
| `entanglement_algebraic.py` | §5 | N = 12 regional entropies of all bipartitions; graph-cut fit; CMI screening; reconstruction quality | ~3 min |
| `modular_velocities.py` | §6 | v_CFT (finite-size E₀), v_OTOC at T = ∞ and in the ground state, v_Bethe. Its operator-fit v_BW is superseded: ill-conditioned for odd cuts | ~12 min |
| `bw_entanglement_spectrum.py` | §6 | v_BW from matching the lowest 10 entanglement-spectrum gaps to the BW/boundary-CFT boost generator (N = 14, 16) | ~2 min |
| `history_interior_test.py` | §4 | Shared-label increments for interior sites, priced through the history metric versus the spatial metric | ~1 min |
| `quantum_graphity.py` | §7 | 5 matter + 10 link qubits: ground-manifold symmetry, matter→connectivity response | ~2 min |

Run each script from this folder, for example:

```powershell
python quotient_geometry.py
```
