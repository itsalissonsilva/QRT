# WPM2I — Realizations and discriminating tests

28 November 2026. **Result:** two principal finite tests of the resource–modular link, plus a comparison catalogue of infinite candidates. There is no new relativistic spacetime realization. No results from different systems are added together to claim one.

## Principal realization 1: correlated two-qubit reference

The physical algebra is B(C^2 tensor C^2), with independently accessible qubit factors and the pure tensor-restriction preparation sector. The faithful reference rho proportional to exp(beta Z tensor Z) has a standard Hilbert–Schmidt representation. The generator of its physical modular automorphism is log rho. This choice of reference can be independently prepared as the Gibbs state of the explicitly declared ZZ Hamiltonian; Gibbs form is a preparation model, not a universal selection principle.

Theorem C.4 finds a rank-one resource whose modular image has genuine spectral rank two at generic times. This supplies an exact, pre-geometric negative test of modular resource preservation. The physical state and the preparation resource sector occur in the same system; the modular generator is not borrowed from a CFT. No proper common-standard inclusion exists in this finite realization. It passes a resource-incompatibility test, not M2-R1.

## Principal realization 2: product reference control

Keep the same physical factors and resource theory but independently prepare rho_A tensor rho_B with nontrivial local spectra. Its modular physical lift is local, has a consistent resource action and is invisible on ordinary tensor classes. It supplies a common resource–modular symmetry with no translation cone or manifold. Calling this a weak R2-type coexistence control is legitimate; it does not satisfy the intended R1 prerequisite of a nontrivial modular inclusion, so the cumulative M2-R2 realization gate is not passed.

The two cases discriminate a real mathematical restriction from an assumption that every modular group is resource-compatible. Both are implemented by [run_checks.py](code/run_checks.py); the [saved output](data/check_results.json) records Python/NumPy versions, script hash, tolerances and 20 passing checks. Analytical determinants and tangent arguments, not finite numerical rank tests alone, establish the theorems.

## Infinite candidates and comparison roles

| Candidate | Independently meaningful data | Supplied or unresolved structure | Current status |
|---|---|---|---|
| Positive controlled endomorphism in a standard factor | Compression operation, invariant ground reference | Common cyclicity and a nontrivial semigroup must be independently shown | Borchers bridge in B/G; no new physical realization |
| Standard subspaces and CCR/CAR second quantization | Explicit real subspaces and vacuum | Starting with a Poincare representation already supplies target symmetry; intersections require separate control | Algebraic recovery benchmark |
| Chiral U(1)/fermionic continuum nets | Established local observables and vacuum | Continuum, coordinate incidence and conformal theory supplied | Preserved WP14/WP-M benchmark, subject to audit corrections |
| Infinite spin systems/scaling phases | Local controls, independently selected dynamics and states | Lorentz-invariant scaling, common standardness, modular convergence and resource transport not derived generally | Candidate, no certification |
| Interacting conformal nets | Rich modular localization theory | Conformal covariance and physical net already given | Conditional comparison only |
| Error-correcting/gauge constrained systems | Accessible correctable algebras and neutral sectors | Multiplicity centers, transporter completeness, reference/scaling map | Algebra-selection input, not spacetime emergence |
| Quantum causal histories/dynamical tensors | Process composition and retained interventions | Chosen order may not be a Lorentzian continuum; tensor prices need genuine extension | No common realization established |
| Intertwiners/group field theories | Gauge invariant composition | Group/representation/geometric interpretation often supplied; same-system resource and modular proof absent | Not promoted by analogy |

The common mathematical methodology is to select accessible algebras, prove modular standardness/configuration properties, and test a resource action on that very realization. It is substrate-independent as a research procedure. It is not an independently motivated universal dynamical emergence principle.

## Evidence limits

Finite calculations illustrate exact obstructions and calibration checks. The code does not simulate an emergent continuum, evaluate arbitrary multipartite spectral points, prove a scaling limit or certify 2+1-dimensional localization. The existing WP16 spectral triangle remains a valuable two-dimensional resource construction; no relativistic modular structure has been independently derived for it. The WP14 line benchmark does not repair this missing common-system connection.
