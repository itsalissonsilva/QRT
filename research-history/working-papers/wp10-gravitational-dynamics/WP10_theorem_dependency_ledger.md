# WP10 — Theorem and result dependency ledger

28 November 2026.

**Status labels:**
- **[P]** proved (complete argument in a report or the manuscript);
- **[N]** numerical (reproducible script and test);
- **[C]** conditional (holds under stated hypotheses);
- **[O]** open;
- **[F]** failed test (a negative result, stated as such).

| ID | Statement | Status | Depends on | Where | Evidence |
|---|---|---|---|---|---|
| A.1 | Local identifiability of G^{ab} from arrival gradients iff {p⊗p} spans Sym²; stability bound κ(A) | [P] | eikonal equation for the arrival observable | WP10A §A.3 | `finsler_control` |
| A.2 | Offset invariance of inverse-eikonal tomography | [P]+[N] | gradients only | WP10A §A.2 | `offset_invariance` = 0 |
| A.3 | Arrivals identify only the optical inverse metric v²h⁻¹ (covariant h/v²) up to a uniform scale (inverse corrected in WP11) | [P] | eikonal | WP10A §A.4 | anisotropic control 1.607 / 1.6 |
| A.4 | Finsler and support-only light cones flagged (residual, rank) | [N] | A.1 | WP10A | residual 0.071; σ_min 3×10⁻¹⁴ |
| A.5 | Curvature by three methods (Brioschi, local Regge, Gauss–Bonnet) on 6 calibrations | [N] | A.1–A.3, WP9 Thm 6.1 (Regge) | WP10A §A.5 | `tomography2d.json` |
| B.1 | Global walls on S³ → 4πR, Regge → 3πR | [N]+[P] (continuum values) | counting measure, κ from pairs | WP10B §B.1 | `s3_walls.json` |
| B.2 | Local cut systems with shared-edge compatibility realise the Regge identity for any local family | [P] | WP9 Thm 6.1 | WP10B §B.2 | — |
| B.3 | Operational interior deficits from pair arrivals (2D, 3D) | [N] | B.2, offset estimator | WP10B §B.3 | `regge3d.json`, `regge2d.json` |
| B.4 | Curvature-scale error requirement: relative length error o(a²) in 3D | [P] | Regge scaling | WP10B §B.4 | — |
| B.5 | Convergence at curvature scale | [O] | B.4 | WP10B §B.4 | median length error not o(a²) |
| C.1 | Q_α(ρ‖σ) = ⟨ρ^{1/2}, Δ_{σ\|ρ}^{1−α}ρ^{1/2}⟩; the Petz family is the Laplace transform of one scalar spectral measure | [P]+[N] | support conventions (WP10.0 item 10) | WP10C | `petz_modular` (6.8×10⁻¹⁴) |
| C.2 | The Petz family does not determine Δ (explicit counterexample) | [P] | C.1 | WP10C | dims 2 vs 3, equal Q_α |
| C.3 | Half-chain modular temperature = 2π × operational optical distance (BCFT form): < 1% near the cut, ≤ 2.3% for a smooth matched inhomogeneity | [N] | conformal coupling (mJ = const), slowly varying medium, arrival protocol | WP10C | `modular.json` (`bw`, `bw_smooth`) |
| C.4 | Impedance mismatch: identical arrivals, deviating modular data (2.6–4.7% at the cut) | [N] | C.3 | WP10C | `modular.json` |
| C.4a | BW fails at lattice-scale gradients (13–15%); not precision, protocol or cutoff mismatch | [N]/[F] | C.3 | WP10C §C.3a | `bw_reversed`, `bw_smooth` |
| C.5 | Modular holonomy vs metric holonomy | [O] | — | WP10C | not computed |
| D.1 | Shift and lapse·speed from forward/backward arrivals | [N] | moving-medium Hamiltonian | WP10D | 0.288 / 0.3; 0.990 / 1 |
| D.2 | Causal order fixes conformal class (HKM/Malament) | [C] | distinguishing spacetime | WP10D | — |
| E.1 | Lapse concavity: H linear in n ⇒ E₀ concave, Hess ⪯ 0, zero on uniform rescaling | [P]+[N] | variational principle | WP10E | Hessian eigenvalues ≤ −4×10⁻⁸ |
| E.2 | BO kinetic positivity ⇒ λ_eff ≤ 1/d | [P]+[N] | adiabatic perturbation theory, positive norm | WP10E | λ_eff = −0.872, −0.773 |
| E.3 | Genuine BO backreaction of a dynamical lapse is a contact response | [N] | E.1, ultralocal H_Q | WP10E | tail weight < 0.7% |
| F.1 | Gradient coefficients are measure-independent; a₀ is not | [P] | local Jacobian | WP10F | — |
| F.2 | Induced static action is not covariant: a₂^TT/a₂^conf = +0.010 (+0.013) vs −1/4; a₀^TT > 0 | [N]/[F] | exact mode sums, two regulators | WP10F | `induced_action.json` |
| F.3 | No single κ relates the induced action to the spectral Regge functional | [P] | F.2 | WP10F | — |
| G.1 | Entanglement invariant under (m, J) → λ(m, J) and V → μV ⇒ entropic G ∝ e^{2c} | [P]+[N] | canonical rescaling | WP10G | deviation 4×10⁻¹⁴ |
| G.2 | G_spectral = G_action = G_entropy = G_response | [F] | F.2, F.3, G.1 | WP10G | 15.1 / −0.62 / 10.5 / 1.25 |
| G.3 | Jacobson Clausius route | [F]/[C] | BW (C.3) holds; universal η fails | WP10G | — |
| H.1 | No isolated massless spin 2 without independent tuning | [N]/[P] | F.2 | WP10H | a₀^TT = 0.377 |
| H.2 | 1/r only with U″ = −a₀ (conformal or TT separately); none for the lapse | [N] | E.1, F.2 | WP10H | 1.320 vs 1.247 |
| H.3 | No Newtonian limit for slow matter | [P] | E.1; σ-independence of rest frequency | WP10H | — |
| H.4 | Species universality not derived | [P] | coupling functions | WP10H | Eötvös table |

## Dependency structure

**Results that use WP9.**
- **Thm 6.1 (cut-section theorem)** is used by B.2 and B.3.
- **The Petz–JV identity** is used by C.1 as context: the scalar spectral measure is that of the WP9 influence family.

**Results that do not depend on WP9.** The tomography results (A.*) and the dynamical results (E.*–H.*).

**Retracted or superseded WP9 statements:** see `WP10_0_WP9_audit_and_corrections.md`, items 1–10.
