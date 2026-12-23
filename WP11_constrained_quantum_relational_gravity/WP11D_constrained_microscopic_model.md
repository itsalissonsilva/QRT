# WP11D — Constrained microscopic model

28 November 2026.

**Supplementary audit correction:** D3 is a continuum parametrized-field-theory framework with a numerical fixed-metric matter-bracket calibration. The code has no embedding momenta and does not establish full lattice PFT closure. Its metric is not an independent gravitational canonical variable. See [the sign audit](WP11_SIGN_AUDIT.md).

## D1–D4. Candidates examined

| Candidate | What was built | Positive-norm physical space | Nontrivial physical algebra | Spectral influence | Constraint structure | Dynamical metric | Geometric modes | Matter coupling | Controlled continuum |
|---|---|---|---|---|---|---|---|---|---|
| D1/D2 gauge-protected network (SU(2) Gauss law, penalty ΛΣC†C) | 3- and 4-spin singlet sectors; group averaging; DFS code (WP11A) | yes | yes (M₂) | yes (sector form, B.3) | first class, but global and finite (no structure functions) | **no** | **no** | internal only | no |
| D3 parametrised relational dynamics (1+1 lattice PFT) | normal and tangential generators; closure; structure function; Ward identity (WP11C) | yes | yes (field algebra) | yes (arrivals; h_spectral) | continuum PFT assumed; normal-normal matter bracket tested with O(a) defect | **no** (embedding target fixed) | no | yes, universal by closure | yes (O(a²)) |
| D4 emergent spin-2 sector | not built | — | — | — | — | — | — | — | — |
| Reference: WP10 coupling medium | WP10 | yes | yes | yes | **none** | yes | massive, extra modes | non-universal | no (non-covariant) |

**Energy penalty (D2).** H₀ + V + ΛΣC_a†C_a with C_a = J_a has, for large Λ, a low-energy sector equal to the singlet code (four spins: ℂ²). The Schrieffer–Wolff effective Hamiltonian is P(H₀ + V)P + O(1/Λ), and it preserves the sector to that order.

This is **energetic enforcement**, not a derivation of first-class gauge structure. Its constraint group is global and finite-dimensional; it is control J2/J4 (internal gauge, protected code).

**Emergent spin-2 (D4).** Not built. Constraints from WP10/WP11:
- Weinberg–Witten forbids a massless helicity-2 particle with a Lorentz-covariant conserved stress tensor. Emergent tensor gauge theories evade it by being non-relativistic (no Lorentz-covariant T_μν) or by gauge non-invariant T.
- A gapless rank-2 field would not be gravity without universal coupling and the deformation algebra.

## D5. Model selection

**Principal model: parametrised relational dynamics (D3).** Its continuum framework addresses criteria 1–4, 7 and 8, with the numerical constraint evidence restricted as stated above:
- positive norm;
- a nontrivial algebra;
- spectral influence;
- an assumed continuum embedding-constraint algebra, with a tested matter energy-density structure coefficient;
- universal coupling forced by closure;
- O(a²) continuum control.

It **fails criteria 5–6** (dynamical metric, propagating geometric modes): the geometry is the embedding of a fixed target.

**Secondary model: the WP10 coupling medium.** Retained only for the decisive failed tests (WP11J).

**Revised calibration used in WP11F–H:** scalar matter on the same spatial operator is evaluated with both positive spectral energy and the vacuum reduction of a covariant proper-time determinant. The latter extends to a supplied four-dimensional covariant operator and one common smooth/conical regulated measure. Continuum PFT constraints and covariance are assumed; neither a spatial regulator nor the numerical matter bracket derives time-reparametrization gauge constraints. The sign obstruction is removed in proper time, while the metric phase-space obstruction remains.

## Physical content of the selected sector

- **Physical Hilbert space:** the Fock space of matter on the embedded slice, positive. Physical observables are relational, i.e. matter fields evaluated at embedding values.
- **Continuum:** lattice closure defects O(a) and structure functions O(a²).
- **What the model cannot do:** produce h^{ab} as a dynamical variable. This is the obstruction separating Gate 3 (calibration) from Gates 6–8.
