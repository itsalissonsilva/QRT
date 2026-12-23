# WP11 supplementary research log

28 November 2026. This log records the supplementary instruction, not a reconstruction of earlier unlogged work.

1. Read the supplementary brief, WP11C–H, the static regulator and thermodynamics code, and the WP5 common-measure benchmark. Identified the conflation of spectral-weight positivity with physical Hilbert-space norm, the missing regulator response, and the curvature-only HKT expression.
2. Derived the vacuum ultrastatic reduction, its finite-temperature qualification and its exact eigenvalue weight. Retained the same spatial operator. Included the finite-mass spectral moment omitted from the old leading-UV formula.
3. Implemented identical-eigenvalue conformal/TT comparisons for both prescriptions. Ran all six coupling/sector cases and two cutoffs. The minimal case confirms opposite signs; nonminimal conformal lattice artifacts remain explicitly reported.
4. Differentiated both regulated functionals, including noncommuting geometric variations. Verified finite differences and direct proper-time integration. Rebuilt the planar cone test with the same regulator, nonminimal contact, matter variance and nonzero curvature counterterm, plus an independent cutoff-shell check.
5. Derived the complete four-dimensional q-squared loop response using first and second operator vertices. Calculated temporal and spatial TT coefficients separately and checked all ten metric components against four gauge directions. Independently checked the curvature second vertex from Christoffel symbols.
6. Corrected the GR Hamiltonian and distinguished fixed-background matter brackets, full continuum PFT and dynamical gravitational constraints. The numerical PFT script does not contain embedding momenta. Derived a perfect-fluid velocity Hessian as a negative control for the proposed hydrodynamic mechanism.
7. Archived the previous WP11C/D/F/G/H reports and affected historical diagnostics; revised F–H and corrected C/D. Historical slope numbers remain available with corrected interpretation. The symbolic linearized gravitational constraint now has the correct potential sign. At conformal coupling the historical response script no longer inverts a lattice residual into a Newton constant.
8. Completed seven independent tests and the new same-operator computations. Validation, source-verification scope and a hash manifest record the resulting package. The achieved result is a covariant common-measure scalar calibration; the independent metric phase space remains open.

## Main WP11 work before the supplementary audit (reconstructed from the session record)

This section logs the pre-audit work. Interpretations later withdrawn or restricted by [the sign audit](WP11_SIGN_AUDIT.md) are marked as such.

1. **WP10 corrections** (`code/wp10_corrections.py`).
   - Corrected the optical inverse metric to n²G^{ab} = v²h^{−1} throughout the WP10 texts and manuscript.
   - Reworded the lapse-concavity corollary (a₂ ≤ 0, not a₂ = 0).
   - Scoped Born–Oppenheimer positivity to unconstrained kinetic terms.
   - Replaced WP10's large source (E_s = 1, δn = −7.8) by a nonlinear BO minimisation with exact E₀[n]. The first attempt ran to the n ≥ 0.5 bound for every source because the vacuum energy ⟨h_x⟩ = 0.64 acts as a linear **tadpole**. A cancelling linear bare term was added explicitly, as a cosmological-constant-type tuning; after that the response is linear for E_s ≲ 10⁻² and contact (0.65% beyond three sites).
   - Gaussian extension: Petz-2 was unstable under Fock truncation, so it was replaced by the exact Gaussian relative entropy. Its peak times track the commutator-kernel envelope (within 0.5; correlation 0.94–0.98).
2. **Protected algebras** (`code/protected_algebras.py`).
   - Collective noise on three and four spins: fixed algebras C ⊕ M₂ and C ⊕ M₃ ⊕ M₂.
   - The semigroup limit equals the exact Haar twirl.
   - The first state group-average used [0, 2π) Euler angles and missed the SU(2) double cover; fixed by using [0, 4π).
   - Dirac spaces are empty (three spins) and C² (four spins). The physical algebra M₂ has nontrivial dynamics.
   - Sector Petz identity checked.
3. **Spectral-energy regulator runs** (`code/covariant_regulator.py`, `code/refine_conformal.py`).
   - Positive spectral weights on the covariant spatial operator restored the static TT/conformal ratio (refined −0.249, −0.252, −0.238 vs −1/4; hard lattice +0.010).
   - They gave a negative induced curvature coefficient for ξ = 0. This was **originally interpreted as a positive-norm obstruction (F.1/F.2); the audit restricts it to the spectral-energy prescription**.
   - Conformal-sector nonminimal lattice artefacts were noted.
4. **PFT matter-bracket calibration** (`code/pft_constraints.py`).
   - Exact quadratic-form brackets of matter energy densities on a hidden 1D metric. A 1/a normalisation error in the tangential generator was found and fixed.
   - Structure coefficient converges at O(a²) (6.7×10⁻⁵ at n = 256); closure defect O(a). Arrival tomography agrees to 1.7%.
   - c_entropy = 0.988 and c_Casimir = 1.000.
   - The naive lattice Schwinger term was **inconclusive** (∝ n, no n³ term).
   - The 1D Ward identity holds with the covariant regulator and is violated 110× by the coordinate cutoff.
   - Two-species closure excess ≈ 0.10, independent of a.
   - **The audit clarified that this is the fixed-metric matter bracket, not full PFT closure** (no embedding momenta).
5. **Constraint counting** (`code/constraint_dynamics.py`). Symbolic linearised ADM: rank-4 first-class constraints, two polarisations, positive reduced TT kinetic metric for all λ. The original potential sign was later corrected by the audit.
6. **Slope argument, later withdrawn** (`code/thermo_consistency.py`). Compared the ξ-slope of 1/(4G) for the spectral-energy functional with the Wald contact slope −2π⟨φ²⟩ and found opposite signs. It was proposed as an action–entropy no-go (H.1) with S_gen = −A/(4G_ind) (H.2). **Withdrawn by the audit:** it omitted the regulator-variation term and compared unmatched prescriptions. The matched proper-time calculation recovers S = A/(4G_ind).
7. **Finishing work** (this session).
   - Aligned WP11B/E wording with the audit.
   - Added `code/tests/test_wp11.py` (11 tests; 18 total with the audit tests).
   - Added `code/plot_wp11.py` and `code/figures/wp11_summary.pdf`.
   - Wrote `WP11_final_synthesis.md` (Q1–Q20) and `WP11_theorem_dependency_ledger.md`.
