# WP11C — Hypersurface-deformation algebra

28 November 2026.

**Supplementary audit correction:** the lattice code tests the fixed-metric matter energy-density bracket, not a full phase space containing embedding momenta or an independently dynamical metric. Continuum PFT closure remains a supplied framework. See [the sign audit](WP11_SIGN_AUDIT.md), section 6.

**Code:** `code/pft_constraints.py`, `code/constraint_dynamics.py`.

**Results:** `results/pft_constraints.json`, `results/constraint_dynamics.json`.

## C1. What the literature supplies, and what the relational framework can motivate

Background:
- Dirac's constrained Hamiltonian theory;
- ADM;
- Teitelboim (1973): commutators of deformation generators reflect the spacetime structure;
- Hojman–Kuchař–Teitelboim (1976): *Geometrodynamics regained*;
- parametrised field theory (Kuchař 1989; Varadarajan 2007);
- Page–Wootters relational time;
- gravitational closure of matter field equations (Düll–Schuller–Stritzelberger–Wolz 2018);
- Deser self-coupling; Weinberg–Witten.

| Hypothesis of the reconstruction route | Motivated by the quantum relational framework? |
|---|---|
| Path independence of composition across relational slices | **Yes**, as operational consistency (B3) |
| Slices are hypersurfaces of some Lorentzian manifold (embeddability) | No; a principle |
| Normal generators are local energy densities (Tomonaga–Schwinger) | Yes, for matter; this fixes h_constraint (C2) |
| Structure function h^{ab} is itself a canonical variable with conjugate momentum | **No**; it is the decisive missing ingredient |
| HKT assumptions (locality, second derivative order, time-reversal, representation on (h, π)) | No; conditions for uniqueness, not consequences |

## C2. Structure function from closure equals the spectral metric (calibration)

**Proposition C.2.** Let the normal generators be H[N] = ∫N ½(π²/√γ + √γ γ^{xx}φ′²) and the tangential generators D[ξ] = ∫ξπφ′, with an arbitrary positive density γ. Then {H[N], H[M]} = D[γ^{xx}(NM′ − MN′)] exactly.

The same tensor γ^{ab} sets the matter's principal symbol, ω² = γ^{ab}k_ak_b (unit lapse). Therefore the structure function and the characteristic metric coincide. The analogous statement in any dimension is the standard closure computation for a scalar field.

**Lattice test** (hidden metric h_xx = e^{2σ(x)}, σ = 0.3 sin x + 0.15 cos 2x):

1. *Constraint side.* The structure function s_j is extracted from the exact quadratic-form Poisson bracket by least squares, using no metric.

   | n | Closure defect (relative) | s vs hidden h^{xx}: median / max error |
   |---|---|---|
   | 64 | 0.237 | 1.0×10⁻³ / 6.3×10⁻³ |
   | 128 | 0.120 | 2.6×10⁻⁴ / 2.0×10⁻³ |
   | 256 | 0.060 | 6.7×10⁻⁵ / 5.3×10⁻⁴ |

   The closure defect is O(a): it comes from lattice-scale terms. The structure function converges at O(a²).

2. *Spectral side.* Arrival-time tomography (WP10 protocol, unit lapse) of the same chain recovers h^{xx}_spectral to a median error of 1.7%, with a uniform dispersive factor of 0.983.

So **h_constraint = h_spectral** to 1.7%, from independent extractions. This is a *calibration*: the equality is a theorem whenever deformation generators are matter energy densities. The parametrised theory has fixed geometry; this is control J3.

## C3. Universality from closure

Two species with different characteristic metrics (h₂ = h₁/(1 + 0.3 cos x)) have total normal generators that close onto a single tangential generator only up to an **a-independent** excess defect:
- equal metrics: defects 0.237 (n = 64) and 0.120 (n = 128), tending to 0;
- mismatched metrics: 0.256 and 0.155, i.e. an excess of 0.097 and 0.098 in quadrature.

**Closure of a common deformation algebra forces a universal characteristic metric.** This is the constraint-algebra route to universal coupling, conditional on the algebra (WP11G).

## C4. Quantum closure and anomalies

**Ring free boson (c = 1).**
- *Entanglement:* c_entropy = 0.988 (open chain, N = 400).
- *Casimir:* c_Casimir = 1.000 (ring, fitted).

**Not established: the lattice Schwinger term.** With naive lattice energy and momentum densities, ⟨[H_n, P_{−n}]⟩ = (2π/N)²·n/6 to 0.1%, and **no n³ central term is isolated**. A Koo–Saleur-type lattice Virasoro construction would be needed. We do not claim a lattice anomaly of the deformation algebra.

**Classical lattice closure.** The defect is O(a), and the structure function converges at O(a²).

**Diffeomorphism Ward identity in 1D.** For a spatially covariant positive regulator, the static vacuum functional must depend only on proper length.
- With the covariant regulator, the k-dependence of e₂ is 4.6×10⁻⁶ and a₂ = −4.8×10⁻⁴ (zero within the k⁴ fit).
- The coordinate-lattice cutoff gives a₂ = −0.053, a 110× violation.

This is the 1+1 version of WP10's failure. The cutoff density fixed in coordinate units is Weyl-preserving but diffeomorphism-breaking.

## C5. Einstein dynamics, conditionally

**Separate achievements.**
1. Path-independent relational composition plus embeddability gives the HDA. This is *conditional*.
2. If the normal generators are matter energy densities, the structure function is the characteristic metric (*proved*; lattice check to O(a²)). Closure of a common algebra forces a universal characteristic metric (*lattice check*).
3. If an independent canonical pair (h_ab, π^{ab}) and the HKT representation hypotheses are supplied, the GR branch has H_perp = (16πG/√h)(π^{ab}π_ab − π²/2) − (√h/16πG)(R − 2Λ) + H_matter. This displayed split assumes minimally coupled remaining matter; explicit nonminimal fields require the full coupled canonical treatment. The momentum-dependent gravitational kinetic term is essential. G and Λ remain free at this reconstruction step.
4. Their values require matching the effective action and counterterms. The ξ > 1/6 sign condition belongs only to the positive spectral-energy functional. The covariant proper-time induced inverse Newton shift is positive for ξ < 1/6, including positive-norm minimally coupled scalar matter (revised WP11F).

**Not obtained:** a microscopic relational model in which h^{ab} is a dynamical canonical variable *and* the deformation algebra closes with it as structure function. In the calibration, h is supplied by the embedding of a fixed target spacetime.

## Verdict for Gate 3

Supported only as a **matter-bracket calibration** within the parametrized-theory framework (control J3):
- the tested normal-normal matter bracket has the expected structure function; full embedding constraints were not implemented in the numerical phase space;
- h_constraint = h_spectral;
- universality from closure.

The continuum HDA with a dynamical structure function is not derived.
