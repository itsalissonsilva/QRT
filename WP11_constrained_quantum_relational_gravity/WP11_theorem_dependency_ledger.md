# WP11 — Theorem and result dependency ledger

28 November 2026.

**Status labels:**
- **[P]** proved;
- **[N]** numerical (script and test);
- **[C]** conditional on stated hypotheses;
- **[O]** open;
- **[F]** failed test;
- **[W]** withdrawn.

The [sign audit](WP11_SIGN_AUDIT.md) is authoritative where it overrides earlier statements.

| ID | Statement | Status | Depends on | Where | Evidence |
|---|---|---|---|---|---|
| 0.1 | Optical inverse metric recovered by tomography is n²G^{ab} = v²h^{−1} (WP10 correction) | [P] | eikonal | WP11.0 | WP10 texts corrected |
| 0.2 | Weak-source BO lapse response is linear and contact once the vacuum tadpole is cancelled | [N] | exact E₀[n], Hellmann–Feynman | WP11.0 | `wp10_corrections.json`; test_wp11 |
| 0.3 | Gaussian α = 1 influence tracks the commutator-kernel envelope | [N] | Gaussian erasure | WP11.0 | peak times within 0.5, correlation > 0.9 |
| A.1 | Semigroup limit of the double commutator = Haar twirl = HS projection onto {J}′ | [P]+[N] | compact connected group | WP11A | 10⁻¹⁴ |
| A.2 | Dirac physical space = singlets; empty for n = 3, ℂ² with algebra M₂ for n = 4; protected ≠ Dirac | [P]+[N] | SU(2) representation theory | WP11A | test_wp11 |
| A.3 | Gauge ⇔ admissible operations commute with the group | [C] | admissible-operation principle | WP11A/B | J_z distinguishes gauge-related states |
| B.1 | Equivalence under a composition-closed admissible class is a congruence | [P] | closure of the class | WP11B | — |
| B.2 | Spectral divergences of admissible dichotomies descend to the gauge quotient | [P] | B.1, unitary invariance | WP11B | — |
| B.3 | Sector form of the Petz identity under centre-preserving erasure (Strassen endpoint = sector-averaged rank) | [P]+[N] | block-diagonal Choi states | WP11B/E | 6×10⁻¹⁴ |
| B.4 | Local deformation generators from path independence form the HDA | [C] | embeddability (Teitelboim) | WP11B/C | — |
| C.2 | Fixed-metric matter normal–normal bracket has structure coefficient = characteristic metric | [P]+[N] | matter energy densities on a specified metric | WP11C | O(a²) coefficient, O(a) defect |
| C.2a | Full PFT closure with embedding momenta | [C] | continuum framework (Varadarajan) | WP11C, audit §6 | not implemented on the lattice |
| C.3 | Closure onto one tangential generator forces a common characteristic metric (two species) | [N] | scalar ansatz, C.2 | WP11C | a-independent excess ≈ 0.10 |
| C.4 | Lattice Schwinger (central) term of the deformation algebra | [O] | Koo–Saleur-type construction | WP11C | naive densities give ∝ n only |
| C.5 | c_entropy ≈ 1 and c_Casimir = 1 for the c = 1 chain | [N] | free boson | WP11C | 0.988, 1.000 |
| C.6 | Dynamical HDA with metric structure function from relational structure | [O] | independent metric phase space | WP11C/G, audit §6 | — |
| E.1 | Modular generators of one state span only the conformal-Killing subalgebra | [P] (1+1 CFT) | vacuum modular Hamiltonians | WP11E | — |
| E.2 | Arrival, matter-bracket and BW modular metrics agree in 1+1 on a fixed metric | [N] | WP10C, C.2 | WP11E | 1.7%; < 1% / ≤ 2.3% |
| F.0 | WP10 non-covariance is caused by the coordinate-density regulator | [N] | covariant operator | WP11F | hard +0.010 vs −0.25 covariant |
| F.1 | Spectral-energy curvature coefficient B_F = (1/6 − ξ)M_F/(16π²) | [P], **restricted** | positive spectral weight; massless form is leading-UV only | WP11F, audit §1 | prescription-specific sign; **not** a positive-norm obstruction |
| F.2 | "Healthy induced gravitons require ξ > 1/6" | **restricted** to the spectral-energy functional | F.1 | WP11F | **not** a no-go for positive-norm induced gravity |
| F.3 | Proper-time determinant: 1/G_ind = (1 − 6ξ)J_ε/(12π) | [P]+[N] | covariant 4D regulator | audit §1 | same-operator comparison |
| F.4 | Same eigenvalues, opposite induced R coefficients (spectral energy vs proper time) | [N] | F.1, F.3 | audit §2 | `same_operator_comparison.json` |
| F.5 | Regulator variation must include the weight response | [P]+[N] | trace cyclicity | audit §3 | finite difference 4×10⁻¹⁰ |
| F.6 | 4D two-derivative induced action ∝ N√h(⁽³⁾R + K_abK^ab − K²); temporal = spatial TT; all-component Ward identities | [N]+[C] | supplied covariance | audit §5, WP11F/G | residual ≤ 1.1×10⁻¹⁹ |
| G.1 | Linearised GR constraints: rank 4, first class, two polarisations; reduced TT kinetic metric positive for all λ | [P] (symbolic) | assumed GR constraints | WP11G, `constraint_dynamics.py` | — |
| G.2 | Newtonian limit ∇²ψ = −4πGρ through the constraint | [C] | GR extension, G_total > 0 | WP11G | — |
| G.3 | Einstein equations from the model's admissible variations | [O] | independent metric | WP11G | Gate 7 open |
| H.1 | Opposite ξ-slopes ⇒ action–entropy no-go | **[W] withdrawn** | omitted regulator response; unmatched prescriptions | archive, audit §3 | — |
| H.2 | S_gen = −A/(4G_ind) under positive regulators | **[W] withdrawn** | H.1 | archive, audit §3 | — |
| H.3 | Matched cone/action: S = (1 − 6ξ)J_ε A/(48π) = A/(4G_ind) with contact and counterterm | [P]+[N] | common proper-time measure | WP11H, audit §4 | 1.6×10⁻¹³ |
| H.4 | Spectral Regge coupling calibration | [O] | — | WP11H | — |
| J.1 | Perfect fluid: full-rank velocity Hessian, no primary constraints | [P]+[N] | fluid EFT (Dubovsky et al.) | audit §7 | rank 3 |

## Dependency graph

**Spectral and gauge chain.** A.1 → A.2 → (A.3 principle) → B.1 → B.2 → B.3. B.3 gives the Petz–JV identity on constrained algebras (WP11E).

**Geometry chain (calibration).** WP10A tomography → C.2 → E.2 (three metrics); C.2 → C.3 (universality, conditional on the algebra).

**Induced-gravity chain (supplied covariance).** F.0 → {F.1 (restricted), F.3} → F.4 → F.6 → H.3.

**Gravity chain.** G.1 → G.2 (conditional), which **waits on C.6 and G.3** (open).

**Withdrawn:** H.1 and H.2 (archived in `archive/pre_sign_audit/`). They are not dependencies of any retained result.
