# WP12 — Final scientific synthesis

28 November 2026. **WP12 constructs a nontrivial constrained quantum shape phase space and establishes the proposed spectral Regge–Jacobson coefficient as a conditional geometric result, with a stronger weighted formulation. It does not derive microscopic entanglement equilibrium or canonical gravitational dynamics.** The same finite model supplies explicit reasons why those remaining steps do not follow automatically.

The ten requested reports are complete as research reports, including negative outcomes. The six-stage physical programme is only partly realized; the exact status is tabulated below. All prior work packages are retained. The original request, executable calculations, datasets, verification ledgers and a focused manuscript draft are included in this directory.

## 1. The common model and its actual inputs

Start with four spin factors, collective SU(2) noise, an imposed singlet constraint and gauge-invariant exchange observables Qij=Ji dot Jj. The collective-noise commutant has dimension 14; its singlet block is M2. The singlet sector has projective state space CP1 with a rank-two quantum symplectic form. This is the same tensor family used for the spectral calculations, the starting point for exact coherent intertwiners at larger spins, and the logical geometry algebra coupled to two matter qubits in the entropy experiment.

Two projected coherent nodes are contracted on a fixed shared representation, producing a six-boundary-leg quantum network. The normalized contraction preserves the node product's symplectic form but has a flat single-edge Schmidt spectrum. Classical area-normal reconstruction supplies explicit tetrahedral interpretation and a shape-mismatch control. Graph adjacency, the SU(2) representation and closure sector are supplied; their invariant algebra and reduced dynamics are derived. A continuum spacetime and its gravitational equations are not supplied under the label of emergence.

This realizes Model II, spin networks as representations of selected relational algebras. Model III is partially supported by the collective-noise protection mechanism, but the noise does not select the singlet weight or spatial graph. Model I remains a possible separate assumption; the calculations do not demand it.

The curved-ball experiment is the explicitly authorized **supplied-triangulation calibration**. It shares the area/volume/Regge observables that a shape-matched spin network would have to reproduce, but no controlled map from the two-node quantum model to that ball has been obtained. The independent critical-chain modular and WP11 determinant calculations are similarly labelled calibrations, not hidden ingredients asserted to arise from the spin Hamiltonian.

## 2. Established mathematics and concrete numerical evidence

### Spectral and symplectic foundations

- The projective form Omega=2hbar Im<X|Y>, J=i, and the commutator Poisson bracket have consistent signs. The TDVP Berry one-form obeys d alpha=−Omega in this convention.
- Local unitary Hamiltonian and normalized filtering gradient directions are related by J. The dimensionless moment coordinates are rho_i−I/d_i, with hbar placed in the pairing. Kempf–Ness requires the specified semistable locus and linearization; it is not mutual tensor restriction.
- A new explicit certificate within this investigation distinguishes GIT S-equivalence from genuine spectral descent: T0=s12 tensor s34 and Tc=T0+c0000 share a semistable GIT class, while the 12|34 flattening spectral point is one and two respectively. Historical novelty is not certified.
- On the GHZ(p,phi) family the **complete** ordinary spectral profile is constant, yet Omega=hbar dp wedge dphi. Square-unitary maximally entangled Choi rays are Lagrangian; nonmaximal probes restore a generally degenerate form. These geometric facts have prior literature.
- Complete bipartite spectra still fail to determine multipartite quantum functionals: weighted GHZ(2/3,1/3) and W give identical cut spectra but uniform singleton F=2 and 1.88988157484231. The full WP-S2 distinction between upper laminar and lower orbit-entropy functionals is retained.

### Quantum geometry and the limits of spectral reconstruction

- [Q12,Q13]=i hbar J1 dot(J2 cross J3), with the triple product proportional to oriented volume squared. An independent area/action conversion is retained; no Planck-area normalization is imported.
- The exact exchange trajectory has Q12 range 0.47537 and energy drift below 3e−15. Thus the constrained sector has genuine shape-observable evolution.
- Exact coherent projection at j=1/2,1,2,4,8 shows convergence of geometric expectations and Berry curvature toward the two-dimensional fixed-area classical shape space. At j=8, Omega_dphi/j is about 1.050 and the normalized Q12 error is about 0.040. This is a finite sweep, not a uniform semiclassical theorem; the coherent ansatz's nonzero TDVP residual is reported.
- Schur's lemma makes all singleton marginals maximally mixed for every fixed-label intertwiner. Consequently all singleton quantum functionals remain constant across its shapes. Generic flattening ranks also fail on the tested family. **The complete four-party spectrum's shape dependence is not settled.**
- Pair-sector probability measurements recover Qij to numerical roundoff, while orientation requires extra information. This is an enriched operational reconstruction, not an independent ordinary spectral metric.
- Two equal-area tetrahedra have incompatible shared-face edge triples. A fixed shared representation and its full flat one-edge Schmidt spectrum do not enforce shape matching. Invariant gluing retains a rank-four product shape form. Agreement on every overlap operation remains a stronger untested condition.

### The Regge–Jacobson bridge

For compatible piecewise-flat three-manifolds,

\[
2\pi S_{\rm spec}=\sum_{e\rm\ int}l_e\epsilon_e+\sum_{e\rm\ boundary}l_e\psi_e,
\qquad
2\pi S_{\rm spec}^{\rm int}\to\tfrac12\int R^{(3)}dV.
\]

This inherited exact identity is recovered with the correct boundary and manifold hypotheses. When its V1 inputs are independently realized by compatible shared-label spectral prices, it is a spectral representation. The present ball code supplies geometric inputs, not independently measured prices.

For a smooth first variation about a flat ball,

\[
\boxed{\delta A-\frac2\ell\delta V=-\frac12\int_B
\frac{\ell^2-r^2}{2\ell}\,\delta R^{(3)}dV.}
\]

Integration by parts proves this without any gravitational equation. With a weighted interior Regge measure and the additional convergence/realization assumptions,

\[
\boxed{\delta A|_V=-2\pi\delta S_{\rm spec}[w_\ell].}
\]

For nearly constant curvature variation, this yields the requested coefficient

\[
\boxed{\delta A|_V\simeq-\frac{2\pi\ell}{5}\delta S_{\rm spec}^{\rm int}.}
\]

WP12F supplies the nonflat-reference extension, extrinsic-curvature conditions and a symbolic nonconstant-curvature counterexample to exact unweighted equality. The underlying area–volume identity is related to existing causal-diamond mechanics; the conditional spectral measure formulation and its error/failure audit are the focused contribution of this investigation.

Refined supplied balls use positive/negative/zero curvature, anisotropy and nonconstant curvature, a physical-volume root solve, independently computed boundary area, and 20–81,920 tetrahedra. At k=0.01 and ell=1:

| Quantity | Coarsest | Finest |
|---|---:|---:|
| Interior curvature relative error | 47.14% | 7.42% |
| Unweighted bridge relative residual | 79.42% | 7.91% |
| Weighted bridge residual / area response | 9.80% | 0.0943% |

The finest first-variation weighted residuals are 0.123% for isotropic curvature and 0.157% for the nonconstant ell=1 control. The exact alternating identity is accurate to 1.21e−11; fixed volume to 2.05e−14. Stronger precision in a geometric identity does not erase the remaining curvature-discretization error. The plot and raw data make that distinction visible.

### Entropy and the corrected induced benchmark

The physical regional algebra for faces 1,2 and one matter qubit is M2 direct-sum M2, including its j12 centre. Its algebraic entropy differs from the chosen magnetic extended-Hilbert entropy by p1 log 3. A faithful reference state obeys the entropy first law and the relative-entropy second-order test.

Yet an invariant quench has regional entropy slope −0.02697893522 while the chosen positive quantum volume and all four areas remain fixed. Thus a protected symplectic shape model plus fixed volume does **not** enforce generalized-entropy stationarity. A nontrivial vacuum modular generator requires a restricted/correlated variation domain and an actual equilibrium mechanism.

The separate, supplied critical one-dimensional fermion chain reproduces low modular energies with no fitted coefficient: error decreases from about 0.343% at interval length 8 to 0.0102% at length 48. The full-matrix error remains about 5.6%. This is not a 3+1 conformal-ball limit of the spin network.

The corrected WP11 common-measure action/replica agreement is preserved and rechecked. Restoring hbar gives G_ind^−1=hbar(1−6xi)J/(12pi) and eta_ind=(1−6xi)J/(48pi), so eta_ind=G_ind^−1/(4hbar). Generalized cone entropy includes the nonminimal contact term. The common-measure mismatch is about 1.60e−13; these are supplied-covariance calculations, not independently emergent gravity.

## 3. Stage and gate decisions

| Requested stage | Actual achievement | Remaining physical gap |
|---|---|---|
| 1. Exact finite quantum model | Full singlet algebra, symplectic form, commutators, spectral tests and exchange dynamics | Sector/graph selection supplied |
| 2. Semiclassical tetrahedron | Exact projected coherent family, fluctuations, Berry form, operational pair observables | Independent genuine spectral price geometry and uniform limit |
| 3. Glued network | Two-node quantum contraction, conserved shared representation, symplectic form and shape-mismatch control | General shape-matched curved network, physical transport/extrinsic dynamics |
| 4. Curved spatial ball | Explicit supplied-geometry refinement datasets and weighted/unweighted bridge | Spin-derived ball and operational curvature-scale errors |
| 5. Matter/equilibrium | Same finite geometric algebra coupled to matter; first/second entropy variations and failure certificate | Vacuum, 3D local CFT modular generator and physical stationarity selection |
| 6. Extended gravity | Canonical/measure/constraint dependency audit and corrected induced benchmark | Independent metric/momenta, deformation algebra and universal backreaction |

| Gate | Verdict |
|---|---|
| 1. Spectral–symplectic foundations | Established over complex Hilbert models, with precise quotient obstructions |
| 2. Collective phase space | Established for selected finite constrained observables |
| 3. Relational spin geometry | Established at finite and tested semiclassical intrinsic-shape level |
| 4. Independent spectral compatibility | Not established; exact restricted-invariant obstructions and enriched-data reconstruction obtained |
| 5. Spectral Regge curvature | Exact identity and supplied-geometry convergence evidence; microscopic realization remains conditional |
| 6. Spectral Jacobson bridge | Conditional geometric theorem proved; weighted extension and finite-size validation obtained |
| 7. Physical equilibrium | Not derived; explicit finite-model failure and tangent-domain condition |
| 8. Gravitational canonical variables | Intrinsic shape pairs obtained; full gravitational interpretation unresolved |
| 9. Gravitational deformation algebra | Not derived; internal SU2 closure is insufficient |
| 10. Unified gravitational dynamics | Not established; consistency targets and necessary assumptions made explicit |

## 4. Answers to the twenty-one scientific questions

| Question | Answer |
|---|---|
| Q1. Common Kähler origin? | Complementary structures coexist over complex quantum states. J relates unitary/filtering directions, and moment polytopes determine selected spectral data. Kähler geometry does not derive the entire algebraic spectrum over all fields. |
| Q2. Lost information and supplements? | Filtering can erase amplitudes, success probability, coherent phase, time and symplectic tangent pairings. Normalized state/process data, sector probabilities, commutators, coherent overlaps and physical time/control records restore selected information. |
| Q3. Protected collective phase space? | Yes, after an explicit constraint/sector choice. The full physical qubit has an exact Poisson/symplectic structure; protection alone does not choose it. |
| Q4. Spin-network interpretation/emergence? | Model II is constructed; Model III has a protection mechanism but no derived graph or singlet-sector selection. Fundamental Model I is neither required nor excluded. |
| Q5. Genuine shape dynamics? | Yes for invariant exchange observables and semiclassical shape families, with finite-ansatz errors quantified. It is not gravitational dynamics. |
| Q6. Independent operational spectral reconstruction? | No complete positive result. Singleton quantum functionals and generic ranks miss shape. Pair-sector probabilities recover geometric correlators but use enriched data, not the ordinary spectrum alone. |
| Q7. Spectral compatibility enforces shape matching? | Equal area/representation and one-edge spectra do not. Exact shared edge lengths with declared labels do fix triangular shape. Complete overlap semiring/operation compatibility has not been shown to force it. |
| Q8. Genuine prices reproduce independently measured curvature? | Conditional local shared-label realization gives the identity; no physical spin-network price experiment independently supplies it here. |
| Q9. Convergence to intrinsic curvature? | An imported controlled-refinement theorem supports the geometric limit under its hypotheses. Our numerical sequence improves at integrated-curvature level; a quantum/operational convergence theorem remains absent. |
| Q10. Area-response bridge with errors? | Yes as a conditional first-order geometric result. Weighted form is exact about flat space; unweighted form has explicit curvature-gradient corrections and measurable mesh errors. |
| Q11. Physical volume and variation domain? | Finite quantum volume and invariant tangent domain are defined independently. Spin-one-half volume is scalar; the continuum operational volume and required coupled vacuum tangents remain unestablished. |
| Q12. Microscopic equilibrium regime? | Not derived for the constructed dynamics. A quench is nonstationary at fixed volume. Supplied thermalization illustrates extra input rather than a gravitational mechanism. |
| Q13. Jacobson equation from spectral equilibrium? | Conditionally yes with universal eta, CFT ball generator, physical stationarity, correct extrinsic assumptions and all-normal calibration. These physical inputs are not derived from the finite model. |
| Q14. Modular causal symmetry? | Finite modular response and state-family Berry data are calculated; a separate 1D continuum calibration succeeds. Common-standard half-sided inclusions and calibrated boosts for the spin geometry remain absent. |
| Q15. Independent metric and momenta? | Intrinsic shape variables have canonical partners, but both describe intrinsic tetrahedral shape. Independent field metric/extrinsic momentum pairs are not obtained. |
| Q16. Emergent gravitational constraints? | No. The implemented Gauss constraints and external-time exchange Hamiltonians do not realize hypersurface deformations. |
| Q17. Four geometry reconstructions agree? | Only limited spin/probability-sensitive observable agreement is established. No independent equality of full spectral, spin, modular and gravitational-constraint metrics. |
| Q18. Consistent with induced EH phase space? | No demonstrated contradiction, but no independently defined pullback equality of symplectic forms or common matter measure. Absence of a contradiction is not a match. |
| Q19. Four gravitational couplings equal? | Action/entropy equality is established within the supplied common determinant. Equilibrium coupling is conditional and gravitational response coupling is not measured in the common model. No four-way independent equality. |
| Q20. What needs new physics? | Graph/sector selection, admissible gauge-preserving resource interventions, physical scale and transport, controlled continuum matter, universal measure, coupled equilibrium tangent domain, and gravitational generators. The algebraic/Kähler/reduction/geometric identities do not supply these. |
| Q21. Strongest original contribution? | The most substantive output of WP12 is the conditional weighted spectral-Regge bridge with explicit gradient corrections, reproducible area-response/convergence tests, and same-model obstruction certificates. The GIT rank counterexample is an exact focused result. The underlying geometric laws, coherent intertwiners and edge entropy have prior art; historical novelty of the combined formulation is unverified. |

## 5. What the final claims do and do not depend on

**Proved in this package:** convention-fixed quantum geometry, explicit quotient/information-loss counterexamples, finite-algebra projectability failures, elementary volume normalization, the weighted area–volume identity and its nonconstant correction. These include independent derivations of known mathematics; proof is not priority.

**Imported theorems:** Kempf–Ness, moment/entanglement polytopes, genuine quantum functionals and recent laminar extension results, quantum-polyhedron/symplectic reduction structure, curvature-measure convergence, and conditional modular/gravitational reconstruction theorems. Their hypotheses and access limits are in the ledgers.

**Numerical evidence:** exact finite matrix calculations up to floating-point errors, coherent spin sweeps, quantum gluing, fixed-volume tetrahedral refinements, entropy/relative-entropy responses, the critical-chain comparison and supplied-covariance audits. These computations do not prove an infinite-size limit.

**Conditional physics:** compatible resource prices as measured spatial geometry; spectral equilibrium as Einstein projection; a common continuum matter measure; an EH symplectic match. **Unresolved:** the microscopic mechanism selecting those conditions, full canonical constraints and four-way coupling equality.

The flat-torus topology counterexample, nongeometric protected algebra, mismatched-face network, nonstationary fixed-volume quench, WP10 medium and WP11 supplied target prevent successful mathematical calibrations from being promoted to a universal gravitational derivation. All twelve requested controls are indexed in `WP12_negative_results_and_obstruction_certificates.md`.

## 6. Reproduction and research handoff

From the workspace root, run:

```powershell
python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/run_all.py
```

For existing outputs only, run `code/audit_package.py` with the same package prefix. The full run includes the 81,920-tetrahedron calculation and the high-precision fermion check. Dependencies and exact tested versions are recorded in `requirements.txt` and the validation JSON. No network access is required to rerun the calculations; the induced audit imports preserved local WP11 code.

**Final verification:** the complete reproduction command finished successfully. All seven experiment/control scripts exited with code zero; 53 spectral checks, 13 modular checks and 42 integration/package checks passed, together with the spin, coherent and Regge assertions. This certifies the reported computations and artifact integrity, not the unresolved physical hypotheses. Full current-source review covered 126 prior Python implementations; exact inventories and historical qualifications are retained in the baseline ledgers.

Start review with WP12F, then A/D's spectral obstructions and B/C's finite model. The manuscript `manuscript_spectral_regge_entanglement.md` focuses on what is actually demonstrated. No journal submission or external correspondence has occurred.

The next physical test should enlarge the same constrained network with independently motivated transport and gauge-preserving interventions, specify a genuine state-selection/relaxation mechanism, and measure weighted curvature and modular response on the actual coupled fixed-volume tangents. It should not impose the desired equilibrium or gravitational Hamiltonian as the microscopic rule. The canonical branch can continue in parallel.
