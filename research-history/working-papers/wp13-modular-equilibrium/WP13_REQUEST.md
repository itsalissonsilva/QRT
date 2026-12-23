# WP13 — Spectral–Modular Foundations of Gravitational Entanglement Equilibrium

## From Strassen's asymptotic spectrum to relativistic modular geometry and Jacobson's equilibrium principle

# 1. Research mandate

Continue the research programme *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*, incorporating the established results of WP1–WP12 and WP-S/WP-S2.

The overall theoretical architecture has now been clarified.

The fundamental progression of the research programme is

\[
\boxed{
\underbrace{\text{Strassen}}_{\text{Intrinsic geometry}}
\longrightarrow
\underbrace{\text{Tomita--Takesaki}}_{\text{Relativistic structure}}
\longrightarrow
\underbrace{\text{Jacobson}}_{\text{Gravitation}}.
}
\]

These three mathematical structures have distinct and complementary roles.

- Strassen's asymptotic spectrum characterizes consistent asymptotic resource relationships and admits compatible geometric price systems.
- The spectral Regge identity connects these geometric prices to intrinsic spatial curvature.
- Modular theory provides a potential algebraic origin of translations, boosts, causal structure and local relativistic geometry.
- Jacobson's entanglement-equilibrium principle connects geometric entropy variation to the modular energy response of quantum matter.

Quantum Kähler geometry, protected observable algebras, symplectic reduction and spin networks provide candidate microscopic realizations of this architecture.

They are not additional indispensable foundational postulates.

The corrected WP11 induced Einstein–Hilbert action and common-measure entropy calculation provide independent consistency benchmarks.

WP12 has established a particularly important geometric bridge:

\[
\boxed{
\left.\delta A\right|_V
=
-2\pi\delta\mathcal S_{\mathrm{spec}}[w_\ell],
}
\]

under the stated linearized geometric, spectral-realization and continuum assumptions, where

\[
w_\ell(r)=\frac{\ell^2-r^2}{2\ell}.
\]

This is the same weighting function appearing in the conformal vacuum modular Hamiltonian of a spatial ball.

Consequently, the central candidate gravitational equilibrium equation is

\[
\boxed{
-2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_\ell]
+
\delta\langle K_B\rangle
=0.
}
\]

**The objective of WP13 is to establish the missing physical and mathematical connections required to make this equation a consequence of a quantum relational theory, rather than a conditional reformulation of Jacobson's hypothesis.**

In particular, investigate whether modular algebra can supply the missing connection between asymptotic spectral geometry and gravitational equilibrium.

Do not replace this architecture with a conventional quantum-gravity theory.

Do not introduce Einstein's equations, the ADM gravitational Hamiltonian or the desired entropy balance as microscopic definitions.

The principal unresolved problems are:

1. Physical selection of genuine compatible spectral descriptions.
2. Emergence of relativistic modular structure from operational quantum relationships.
3. Independent microscopic justification of fixed-volume gravitational entanglement equilibrium.

These should receive the overwhelming majority of the research effort.

---

# 2. Recover the established baseline

Read the relevant previous reports and their mathematical dependencies.

In particular, recover:

## Spectral geometry

- `WP3B_spectral_actions_discrete_gravity.md`
- `WP4C_spectral_invariants_geometric_gravity.md`
- WP8–WP9's operational spectral correspondence, information cuts and Regge curvature reports.
- WP10's local metric reconstruction and spectral curvature investigations.
- All WP-S2 reports on genuine spectral extensions, multipartite functionals and local spectral compatibility.

## Modular geometry

- `WP4B_emergent_locality_time_spacetime.md`
- `WP5C_dynamical_algebras_modular_spacetime.md`
- WP6's quantitative modular and operational locality obstructions.
- `WP10C_spectral_modular_unification.md`
- `WP11E_spectral_modular_geometry.md`
- `WP12G_modular_geometry_and_holography.md`

## Gravitational equilibrium

- `WPS2G_spectral_equilibrium_and_gravity.md`
- `WP11_SIGN_AUDIT.md`
- `WP12E_spectral_regge_curvature.md`
- `WP12F_spectral_jacobson_entanglement_equilibrium.md`
- `WP12I_induced_gravity_consistency.md`

## Physical realizations

- `WP12A_kahler_geometry_and_strassen.md`
- `WP12B_protected_collective_phase_space.md`
- `WP12C_quantum_relational_spin_networks.md`
- `WP12D_spectral_reconstruction_of_spin_geometry.md`
- `WP12H_canonical_gravity_and_collective_limits.md`

Read the WP12 final synthesis, theorem-dependency ledger and negative controls.

Maintain the distinctions between imported theorems, original derivations, supplied-geometry calibrations, numerical evidence and unresolved physical hypotheses.

The revised WP11 sign audit supersedes the original universal negative-Newton-coupling interpretation.

WP12's weighted area–volume identity is a geometric theorem. Its interpretation as an operational spectral identity remains conditional on the independent realization of the local compatible spectral prices.

Neither WP12's spin-network model nor its separate critical-chain calibration establishes a common microscopic relativistic vacuum.

Do not silently combine those calibrations into a claimed completed physical model.

---

# WP13A — Minimal spectral–modular relational foundations

## A1. Identify the fundamental mathematical object

Recover the quantum relational structure

\[
\mathfrak Q=
(\mathcal A,\omega,\mathcal T,\circ;
\mathscr R,\mathscr I).
\]

Here:

- \(\mathcal A\) is the observable algebra.
- \(\omega\) is the physical state.
- \(\mathcal T\) is the admissible transformation class.
- \(\circ\) describes composition.
- \(\mathscr R\) describes accessible regional relationships.
- \(\mathscr I\) describes admissible interventions.

Investigate whether the relevant spectral and modular structures can be recovered from a more economical common object.

Possible candidates include an operational net of observable algebras equipped with a state and admissible process relationships.

Do not presume the existence of an underlying manifold.

Nevertheless, distinguish the absence of a supplied metric from the absence of supplied relational incidence, locality or operational typing.

Identify the minimum data required for:

1. A meaningful asymptotic resource theory.
2. A regional modular structure.
3. Physical state variations.
4. A continuum geometric interpretation.
5. An equilibrium principle.

## A2. Clarify the logical structure of the theory

Separate the following claims:

- Algebraic existence of compatible spectral prices.
- Physical selection of those prices.
- Metric reconstruction.
- Intrinsic curvature reconstruction.
- Reconstruction of causal structure.
- Reconstruction of physical modular generators.
- Gravitational equilibrium.

Determine which implications have already been established and which remain conjectural.

In particular, ordinary spectral data cannot generally determine the physical state, its modular automorphisms or its symplectic structure.

The quantum relational theory must retain enough additional data to overcome these information-loss obstructions.

The objective is a common enriched structure supporting both resource-theoretic and modular descriptions, not a claim that the ordinary Strassen spectrum contains all quantum-mechanical information.

---

# WP13B — Physical realization of compatible Strassen geometry

## B1. Preserve the genuine spectral extension problem

For a finite operational site set \(V\), consider the geometric spectral fiber

\[
\Delta_p=
\left\{
F\in\Delta(\mathcal S_V):
F(\Delta_S(q))=q^{p(S)}
\right\}.
\]

In a Euclidean geometric realization,

\[
p(S)=
\frac{V_1(\operatorname{conv}S)}
{V_1(\operatorname{conv}V)}.
\]

Recover WP-S2's exact extension criterion:

\[
P(D)\leq Q(D)
\quad\Longrightarrow\quad
P(2^p)\leq Q(2^p)
\]

for every inherited polynomial resource inequality.

Also retain the constructive extension for laminar operational cut measures.

Do not return to the failed requirement that a genuine spectral point equal a geometric average of flattening ranks on every tensor.

The problem is to determine how physical operational data select consistent generator evaluations and, where possible, compatible full spectral descriptions.

## B2. Investigate a physical selection principle

Study whether actual quantum conversion tasks determine physically meaningful prices.

Possible inputs include:

- Asymptotic resource conversion rates.
- Success-probability exponents.
- Operational communication and preparation costs.
- Gauge-preserving resource transformations.
- Multipartite process distinguishability.
- Physically constrained local filtering.
- Modular distinguishability of operational interventions.

Distinguish task-dependent optimization over spectral points from a unique physical selection principle.

A physical theory may select an entire admissible spectral fiber instead of a distinguished point.

Determine whether uniqueness is actually required for the geometric quantities used in the theory.

If every point in a selected fiber agrees on the shared-label resources entering the Regge functional, full-fiber uniqueness may not be necessary for gravitational predictions based on those resources.

This possibility should be examined explicitly.

## B3. Select physically meaningful local regions

Investigate whether operationally selected regions admit local compatible spectral descriptions.

Use the normalized restriction maps established in WP-S2:

\[
\operatorname{res}_U^V(F)(T)
=
F(\iota T)^{1/e_U},
\]

where

\[
e_U=\log_2F(\Delta_U(2))>0.
\]

Determine whether overlapping regions agree on the geometric generator evaluations required for a piecewise-flat metric.

Investigate whether full overlap-semiring compatibility is physically necessary, or whether a weaker geometric compatibility condition is sufficient for the relevant gravitational observables.

Distinguish the following:

1. Local wire-price consistency.
2. Multipartite shared-label consistency.
3. Full spectral compatibility.
4. Compatibility of physical operational algebras.

These need not be equivalent.

## B4. Preserve the intrinsic Regge result

For a compatible piecewise-flat three-dimensional region,

\[
\mathcal S_{\mathrm{spec}}
=
\sum_TV_1(T)
-\sum_FV_1(F)
+\sum_eV_1(e),
\]

with

\[
\boxed{
2\pi\mathcal S_{\mathrm{spec}}
=
\sum_{e\in\mathrm{int}}l_e\epsilon_e
+
\sum_{e\in\partial}l_e\psi_e.
}
\]

In the appropriate continuum limit,

\[
\mathcal S_{\mathrm{spec}}^{\mathrm{int}}
\longrightarrow
\frac1{4\pi}\int R^{(3)}dV.
\]

The existing Regge identity is exact once the required geometric simplex data are supplied.

The remaining task is to realize these data physically and independently through quantum resource relationships.

Do not treat the original Euclidean-price existence theorem as a physical reconstruction algorithm.

---

# WP13C — From asymptotic spectra to relative modular operators

This is a principal mathematical priority.

## C1. Recover the exact spectral–modular correspondence

For a faithful operational dichotomy \((\rho,\sigma)\), define

\[
\Delta_{\sigma|\rho}
=
L_\sigma R_{\rho^{-1}}.
\]

The Petz family satisfies

\[
Q_\alpha^{\mathrm P}(\rho\|\sigma)
=
\langle
\rho^{1/2},
\Delta_{\sigma|\rho}^{1-\alpha}
\rho^{1/2}
\rangle.
\]

For the appropriate unitary Choi erasure dichotomies, WP9 established

\[
\boxed{
\overline D_\alpha
=
\log\frac{d_Ie_J}{d}
+
S_{2-\alpha}(\tau_{IJ}).
}
\]

At \(\alpha=2\), this recovers a genuine Strassen flattening-rank point.

Recover all hypotheses, support conventions and valid parameter ranges.

Distinguish the Petz family from the sandwiched Rényi spectrum associated with relative submajorization.

The exact correspondence is a starting point, not an identification of every Strassen point with a modular moment.

## C2. Determine what the scalar modular spectrum retains

The complete Petz moment family determines a scalar spectral measure,

\[
Q_\alpha^{\mathrm P}
=
\int\lambda^{1-\alpha}
\,d\mu_{\rho,\sigma}(\lambda).
\]

It does not generally determine the complete relative modular operator.

Recover the WP10 counterexample.

Investigate which supplementary data are needed to reconstruct:

- The relative modular operator.
- Its spectral projectors.
- Modular eigenspaces.
- Modular automorphisms.
- Relative positions of regional observable algebras.
- Connes cocycles.
- Common standard representations.

Determine whether these missing data can be obtained through physically admissible quantum relational interventions.

## C3. Operational modular tomography

WP-S2 identified a possible enriched reconstruction using cross-probe spectral measures.

For a known operator Hilbert space, consider measurements of

\[
\mu_v(B)
=
\langle v,E_\Delta(B)v\rangle
\]

for physically accessible probe vectors \(v\).

Polarization can reconstruct off-diagonal matrix elements if appropriate coherent combinations of probe vectors are accessible.

Investigate whether operational erasure dichotomies and coherent interventions can supply these probes.

A mathematical polarization identity alone does not establish physical accessibility.

Determine:

1. Which vectors arise from admissible state preparations.
2. Whether the relevant probes refer to the same modular operator.
3. Whether gauge constraints prevent the necessary superpositions.
4. Whether the reconstruction is stable under limited precision.
5. Whether a finite set of experiments suffices in the relevant finite model.

If full modular tomography is unnecessarily strong, identify the minimum modular information required to reconstruct the relevant flow and its commutators.

## C4. Relate operational and physical modular structures

The relative modular operator of an operational process comparison is not automatically the physical modular operator of a vacuum regional algebra.

Investigate the relationship between

\[
\Delta_{\sigma|\rho}
\]

for an intervention dichotomy and

\[
\Delta_{\mathcal A_R,\Omega}
\]

for a physical regional algebra.

Determine whether an operationally defined family of dichotomies can recover the physical modular data.

Seek a theorem, constructive representation or precise obstruction.

Do not merely identify these operators because both are called modular.

The strongest result would establish a physically motivated connection between asymptotic resource measurements and the modular structure of actual operational regions.

---

# WP13D — Emergence of relativistic modular geometry

This is the central foundational investigation.

## D1. Recover half-sided modular reconstruction

For two von Neumann algebras

\[
N\subset M
\]

with a common cyclic and separating vector \(\Omega\), suppose

\[
\Delta_M^{it}N\Delta_M^{-it}
\subseteq N,
\qquad t\leq0.
\]

Under the precise hypotheses of the half-sided modular inclusion theorem, recover the positive translation generator

\[
\boxed{
P=
\frac1{2\pi}
\overline{\log\Delta_N-\log\Delta_M}.
}
\]

Its modular covariance is

\[
\Delta_M^{it}P\Delta_M^{-it}
=
e^{-2\pi t}P.
\]

Equivalently, for the corresponding unitary group,

\[
\Delta_M^{it}U(s)\Delta_M^{-it}
=
U(e^{-2\pi t}s).
\]

Recover the exact domains, signs, positivity statements and properness requirements from the primary literature.

This establishes an algebraic route to null translations and boost-like transformations without introducing explicit point coordinates.

However, it remains a conditional reconstruction theorem.

## D2. Address the existing common-standardness obstruction

WP5 established that if a state-preserving conditional expectation

\[
E:M\to N
\]

satisfies

\[
\omega\circ E=\omega,
\]

and \(\Omega\) is separating for \(M\) and cyclic for \(N\), then

\[
N=M.
\]

Thus proper common-standard modular inclusions cannot be constructed simply through exact equilibrium-preserving projections.

Recover the proof and its quantitative extensions.

Investigate possible constructive alternatives:

- Continuum limits in which finite conditional expectations cease to exist.
- Operationally defined inclusions not arising from conditional expectations.
- Approximate local recovery without exact bimodule projections.
- Regional algebras obtained from causal histories.
- Increasing families of independently accessible observables.
- Standard representations of infinite-system states.

Do not attempt to evade the theorem by relabeling group averaging, decoherence or gauge projection.

The goal is to identify a selection mechanism satisfying the modular hypotheses without contradicting the established obstruction.

## D3. Construct a controlled modular continuum benchmark

Finite-dimensional systems cannot possess a nonzero bounded generator satisfying exact dilation covariance for every modular time.

Therefore, a finite spin network cannot establish the desired half-sided modular reconstruction merely by increasing its spin labels.

Construct or identify a controlled sequence of quantum relational systems approaching a nontrivial continuum modular structure.

A critical quantum chain may serve as an initial benchmark, but its role must be distinguished from the target three-dimensional spatial theory.

For any proposed sequence, specify:

- The local observable algebras.
- The reference state.
- The inclusion maps.
- The physical scaling.
- The topology of convergence.
- The domain of the limiting generators.
- How common standardness emerges.
- Which modular relations hold approximately before the limit.

Define an operationally meaningful modular-inclusion defect, where appropriate.

Test convergence on a specified family of low-energy vectors or observables.

Operator-norm convergence of bounded finite-dimensional generators to an unbounded dilation generator is not the appropriate default criterion.

A numerical approximation to one commutator is insufficient to establish a half-sided modular inclusion.

## D4. From one null translation to relativistic structure

Investigate the additional modular inclusion and intersection conditions needed to reconstruct conformal or Poincaré symmetry.

Recover the relevant results of Borchers, Wiesbrock, Araki–Zsidó, Guido–Longo–Wiesbrock and other modular reconstruction approaches.

Distinguish:

- One positive null translation.
- An affine translation–dilation group.
- Two independent null directions.
- Lorentz transformations.
- A complete local relativistic symmetry structure.
- Local quantum field algebras.

The eventual physical target is an approximately local \(3+1\)-dimensional Lorentzian structure.

Do not claim that several unrelated numerical modular fits establish the relevant group.

Check cross-relations, commuting translations, positivity and compatible regional intersections.

If the full four-dimensional theorem or its primary source cannot be verified, state that limitation explicitly.

## D5. Compare modular and spectral geometry independently

The central consistency condition is

\[
\boxed{
g_{\mathrm{spectral}}
\overset{?}{=}
g_{\mathrm{modular}}.
}
\]

These descriptions need not initially determine identical information.

Operational propagation may determine a causal cone or optical metric, while the modular structure may contain information about the state, measure, boundary conditions and impedance.

Recover the WP10 example in which identical propagation speeds coexist with different modular responses.

Investigate whether modular data supply additional conditions selecting a universal relativistic geometry rather than an arbitrary propagation medium.

In particular, distinguish reconstruction of:

- Causal order.
- Conformal metric.
- Spatial metric.
- Physical volume density.
- Clock normalization.
- Full Lorentzian metric.

A conformal symmetry representation does not independently determine the absolute metric scale or gravitational coupling.

---

# WP13E — Modular selection of weighted spectral curvature

This is the principal unification target between Strassen geometry and modular theory.

## E1. Recover the weighted geometric theorem

For a smooth first-order variation \(h_{ab}\) of a flat spatial ball \(B_\ell\),

\[
DR[h]
=
\partial_a\partial_bh_{ab}
-
\Delta h_{aa}.
\]

Let

\[
w_\ell(r)=\frac{\ell^2-r^2}{2\ell}.
\]

WP12 established

\[
\boxed{
\delta A-\frac2\ell\delta V
=
-\frac12
\int_{B_\ell}w_\ell DR[h]\,dV.
}
\]

Recover this result by independent integration by parts.

Track the boundary variation and reference geometry.

For the flat reference,

\[
DR^*[w]
=
\nabla_a\nabla_bw
-h_{ab}\nabla^2w.
\]

The required weight satisfies

\[
\boxed{
DR^*[w_\ell]
=
\frac2\ell h_{ab},
}
\]

with

\[
w_\ell|_{\partial B}=0,
\qquad
\nabla_n w_\ell|_{\partial B}=-1.
\]

Determine the mathematical role and uniqueness of these conditions.

Investigate their relation to the conformal Killing generator preserving a causal diamond.

## E2. The same weight in modular theory

For an appropriate relativistic conformal vacuum,

\[
K_B
=
\frac{2\pi}{\hbar}
\int_Bw_\ell(r)T_{00}(x)\,dV
+
\mathrm{constant}.
\]

The same function governs the geometric area–volume variation.

Investigate whether this agreement can be understood as the consequence of a common geometric generator.

In a spacetime description, the modular generator of the ball corresponds to a causal-diamond-preserving conformal flow.

The geometric adjoint equation and the modular lapse are therefore related to the same causal-diamond structure.

Recover the exact connection from the causal-diamond mechanics literature.

Do not claim novelty for the established geometric and modular weighting.

The new question is whether this common generator can be identified directly from the underlying operational algebraic structure.

## E3. Reconstruct the weight from modular data

Instead of supplying \(w_\ell\) through the spatial geometry, investigate whether it can be independently extracted from a reconstructed modular generator.

The desired direction is

\[
\boxed{
\text{Physical modular flow}
\longrightarrow
w_B
\longrightarrow
\mathcal S_{\mathrm{spec}}[w_B].
}
\]

Determine the conditions under which a regional modular Hamiltonian admits a local representation

\[
K_B
=
\frac{2\pi}{\hbar}
\int_Bw_B(x)\mathcal E(x)\,dV
+
\text{additional terms}.
\]

Here \(\mathcal E(x)\) must be an independently identified physical energy density.

Investigate whether the weight is uniquely identifiable from modular response experiments.

Do not fit a modular lapse against an energy density defined using that same lapse.

Compare the extracted weight against the independently reconstructed spectral geometry.

In particular, test

\[
DR^*[w_B]\overset{?}{=}\lambda_B h_{ab}
\]

with the appropriate boundary and normalization conditions.

Determine whether this can serve as a new spectral–modular compatibility criterion.

## E4. Weighted spectral curvature

Let

\[
dQ=\frac12R^{(3)}dV.
\]

Define

\[
\mathcal S_{\mathrm{spec}}[w]
=
\frac1{2\pi}\int w\,dQ.
\]

For piecewise-flat geometry, use

\[
\mathcal S_{\mathrm{spec},a}[w]
=
\frac1{2\pi}
\sum_{e\in\mathrm{int}}
\epsilon_e\int_e w\,ds.
\]

Preserve the distinction between this weighted curvature-measure observable and a genuine Strassen spectral homomorphism.

Investigate whether the complete modular structure can provide a natural weighting on local compatible spectral curvature measures.

Seek a noncircular construction in which:

1. Spectral measurements determine the local geometry.
2. Modular measurements determine the lapse or weighting.
3. The weighted Regge measure combines the two descriptions.
4. Boundary area and volume are independently measured.

The desired consistency relation is

\[
\boxed{
\left.\delta A\right|_V
=
-2\pi\delta\mathcal S_{\mathrm{spec}}[w_B].
}
\]

This is a substantially stronger physical test than repeating the supplied-geometry calculation of WP12.

## E5. A spectral–modular curvature relation beyond the flat reference

Recover WP12's space-form generalization.

For sectional curvature \(\kappa\), the appropriate weight is

\[
w_\kappa(r)
=
\frac{c_\kappa(r)-c_\kappa(\ell)}
{\kappa s_\kappa(\ell)}
\]

with its continuous flat limit.

Its adjoint relation is

\[
DR^*[w_\kappa]
=
\frac{2c_\kappa(\ell)}
{s_\kappa(\ell)}h.
\]

At nonzero reference curvature, use the correctly reference-subtracted curvature measure.

Investigate whether the corresponding modular flow independently selects this generalized weight in the appropriate maximally symmetric vacuum.

Track the limitations of finite regions, nonconstant curvature and nonconformal matter.

Do not extend the flat-reference formula unchanged to an arbitrary curved background.

---

# WP13F — Microscopic justification of gravitational entanglement equilibrium

This is the principal gravitational objective.

## F1. Recover Jacobson's actual justification

Read the primary sources:

- Jacobson, *Thermodynamics of Spacetime: The Einstein Equation of State*, arXiv:gr-qc/9504004.
- Jacobson, *Entanglement Equilibrium and the Einstein Equation*, arXiv:1505.04753.
- Jacobson and Visser, *Gravitational Thermodynamics of Causal Diamonds in (A)dS*, arXiv:1812.01596.

Distinguish:

1. The thermodynamic motivation for vacuum equilibrium.
2. The heuristic backreaction argument involving localization of quantum information.
3. The gravitational first law of causal diamonds.
4. The exact quantum entanglement first law.
5. The entanglement-equilibrium postulate.
6. The conditional derivation of Einstein's equations.

Identify which motivations already assume general relativity.

The goal is to derive an equilibrium principle from quantum relational physics independently of those gravitational assumptions.

## F2. Modular free-energy minimization

For a faithful reference state \(\rho_0\), define the dimensionless modular Hamiltonian

\[
K_0=-\log\rho_0.
\]

Then

\[
D(\rho\|\rho_0)
=
\Delta\langle K_0\rangle-\Delta S
\geq0.
\]

The reference state therefore minimizes the modular free-energy functional

\[
\mathcal F_0(\rho)
=
\langle K_0\rangle_\rho-S(\rho).
\]

At first order,

\[
\delta S
=
\delta\langle K_0\rangle.
\]

This is an exact quantum-statistical identity.

Investigate whether a physically justified extension of this minimum principle exists when the geometry is itself a quantum collective variable.

Do not identify modular free-energy minimization at fixed reference algebra and geometry with gravitational generalized-entropy stationarity.

The missing geometric contribution must be independently derived.

## F3. Investigate a total modular balance

The candidate gravitational equilibrium structure is

\[
K_{\mathrm{total}}
=
K_{\mathrm{geom}}+
K_{\mathrm{matter}}.
\]

Investigate whether a physical quantum constraint, algebraic relation or equilibrium principle implies

\[
\boxed{
\left.
\delta\langle K_{\mathrm{total}}\rangle
\right|_V
=0.
}
\]

The proposed geometric response is

\[
\boxed{
\delta\langle K_{\mathrm{geom}}\rangle
=
-2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B].
}
\]

Together these would give

\[
\delta\langle K_{\mathrm{matter}}\rangle
=
2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B].
\]

This is a research hypothesis, not an established operator identity.

Determine whether \(K_{\mathrm{geom}}\) can actually be realized as:

- A modular contribution associated with geometric degrees of freedom.
- A central or boundary operator.
- A charge generating geometric relational transformations.
- A collective thermodynamic potential.
- A quantity arising from an independently justified constrained quantum state.

An operator affiliated with the center of an algebra generates trivial intrinsic modular automorphisms on that algebra, although its expectation can contribute to entropy variations. Keep this distinction explicit.

Do not define the geometric modular operator by the required curvature response and then claim to have derived the balance.

## F4. Derive the admissible variation domain

WP12 demonstrated that protection, gauge invariance and fixed quantum volume do not generically imply entanglement equilibrium.

At fixed geometry, arbitrary traceless matter variations would require

\[
\operatorname{Tr}(K_B\delta\rho)=0
\]

for all allowed tangents.

If every traceless variation is allowed, this forces \(K_B\) to be scalar.

The physical vacuum has a nontrivial regional modular Hamiltonian.

Therefore, gravitational equilibrium requires an independently justified variation domain.

Let the microscopic physical state space be \(\mathcal P_{\mathrm{phys}}\), with independently defined volume \(V\), geometric entropy \(S_{\mathrm{geom}}\) and matter entropy \(S_{\mathrm{matter}}\).

Investigate

\[
T_\psi\mathcal P_V
=
\{X\in T_\psi\mathcal P_{\mathrm{phys}}:dV(X)=0\}.
\]

The equilibrium target is

\[
dS_{\mathrm{gen}}(X)=0
\]

for every physically admissible \(X\in T_\psi\mathcal P_V\).

Determine whether this follows from independently established constraints or state-selection conditions.

On a regular constraint manifold defined by functions \(C_a\), stationarity may be expressed as

\[
dS_{\mathrm{gen}}
=
\lambda\,dV+\sum_a\lambda_a\,dC_a
\]

at the reference configuration.

Investigate the mathematical scope of this characterization and whether it gives a useful microscopic construction.

Do not choose the constraints to be precisely the desired equilibrium equation.

Separate the physical constraints from the mathematical characterization of their stationary states.

## F5. Search for microscopic equilibrium mechanisms

Investigate the following possibilities.

### Mechanism A — Modular constraint balance

A physical constraint may correlate geometric and matter modular charges.

Determine whether such a constraint follows from a gauge principle, operational equivalence or consistent local relational composition.

Study whether its generator has an independently justified physical action.

A constraint of the form

\[
K_{\mathrm{geom}}+K_{\mathrm{matter}}\approx0
\]

is not explanatory unless its origin is established without assuming Einstein dynamics.

### Mechanism B — Constrained quantum statistical mechanics

A physical vacuum may arise from a distinguished constrained ensemble.

Investigate whether independently fixed conserved quantities, volume or relational charges lead to generalized-entropy stationarity.

Specify the physical Hilbert space, accessible algebra, statistical measure and constraints.

Do not introduce an area-dependent Boltzmann weight solely to force the desired entropy coefficient.

### Mechanism C — Algebraic quantum error correction

Investigate whether the physical state space admits an encoding in which regional entropy naturally decomposes into geometric and matter contributions.

Study complementary recovery, operator-algebra quantum error correction, central area operators and modular Hamiltonian relations.

Read the relevant literature on the JLMS modular relation and algebraic entropy formulas.

These structures may provide a precise geometric–matter entropy decomposition.

However, an entropy decomposition or relative-entropy equality does not automatically establish fixed-volume stationarity.

Determine which additional microscopic constraint is needed.

### Mechanism D — Operational consistency of local vacua

Investigate whether compatible descriptions of overlapping operational regions require a particular equilibrium relation.

A candidate vacuum may need to satisfy a consistency condition simultaneously across many local regions rather than maximizing the entropy of one isolated region.

Determine whether the resulting compatibility conditions constrain the allowed joint variations of geometry and matter.

Distinguish genuine algebraic consistency from independently imposing an Einstein equation at each region.

### Mechanism E — Quantum symplectic and variational structure

Use the natural quantum symplectic form to identify physically admissible states and variations.

Investigate whether moment-map constraints, protected sectors or physical variational principles imply the required modular balance.

Recall that Hamiltonian evolution and entropy stationarity are different statements.

A symplectic structure alone does not establish an equilibrium ensemble.

Use symplectic reduction to clarify the physical tangent domain, not as a substitute for the equilibrium principle.

## F6. Establish the strongest possible equilibrium theorem

Seek a theorem of the following form:

Given an independently specified quantum relational state space, physical constraints, regional algebras and a distinguished vacuum, its physically admissible fixed-volume variations satisfy

\[
\boxed{
\left.
\delta\left[
S_{\mathrm{geom}}
+
S_{\mathrm{matter}}
\right]
\right|_V
=0.
}
\]

Identify precisely which assumptions are required.

Separate:

- Stationarity.
- A genuine local maximum.
- Stability.
- A dynamically attractive equilibrium.

For the immediate gravitational derivation, prioritize first-order stationarity.

If a stronger maximum statement is claimed, justify it with an appropriate constrained second-variation calculation.

Do not redirect the work toward dissipation, entropy production or nonequilibrium gravitational corrections.

Those investigations are explicitly deferred.

---

# WP13G — Spectral–modular Einstein equilibrium

## G1. Combine the established ingredients

Suppose the preceding investigations provide:

1. Independent spectral realization of intrinsic curvature.
2. A physical regional modular generator.
3. A common geometric weighting function.
4. An independently defined physical volume.
5. An independently justified equilibrium variation domain.
6. A universal geometric entropy coefficient.

Then recover

\[
\left.\delta S_{\mathrm{gen}}\right|_V
=
-2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B]
+
\delta\langle K_B\rangle.
\]

The central target is

\[
\boxed{
\delta\langle K_B\rangle
=
2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B].
}
\]

Determine which portions of this relation follow rigorously from the microscopic model and which remain additional physical assumptions.

## G2. Recover the Einstein projection

For the flat reference and the appropriate conformal matter regime,

\[
\delta\mathcal S_{\mathrm{spec}}[w]
=
\frac1{4\pi}
\int_Bw\,\delta R^{(3)}\,dV,
\]

and

\[
\delta\langle K_B\rangle
=
\frac{2\pi}{\hbar}
\int_Bw\,\delta T_{00}\,dV.
\]

The equilibrium equation gives

\[
\frac{\eta}{2}
\int_Bw\,\delta R^{(3)}\,dV
=
\frac{2\pi}{\hbar}
\int_Bw\,\delta T_{00}\,dV.
\]

At a reference slice with vanishing extrinsic curvature,

\[
\delta R^{(3)}
=
2\delta G_{\mu\nu}u^\mu u^\nu.
\]

With

\[
\eta=\frac1{4\hbar G},
\]

the weighted projection becomes

\[
\boxed{
\int_Bw
\left[
\delta G_{\mu\nu}
-
8\pi G\,\delta T_{\mu\nu}
\right]
u^\mu u^\nu\,dV
=0.
}
\]

Recover this result without assuming the Einstein equation.

Determine the additional conditions required to pass from weighted integral equations to pointwise local equations.

In particular, investigate the role of sufficiently small balls, sufficiently rich regional families and every local timelike normal.

## G3. Recover the tensor equation and its scope

Under the appropriate assumptions, investigate the passage to

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=
8\pi G\langle T_{\mu\nu}\rangle.
\]

Keep the following distinctions explicit:

- A linearized equation about a fixed reference.
- A local equation valid about every admissible reference vacuum.
- A full nonlinear field equation.
- A single energy projection.
- A complete tensor equation.

Stress-energy conservation and the consistency of the vacuum reference are required to obtain the cosmological-constant freedom.

Do not infer a complete nonlinear theory from one linearized spatial equilibrium relation.

## G4. Preserve the nonconformal limitation

Jacobson's conformal-matter argument has a particularly clear modular formulation.

For nonconformal matter, additional relevant-operator, trace and modular contributions can enter the small-ball response.

Review these limitations.

The principal objective of WP13 is the conformal or otherwise controlled equilibrium regime.

Do not obscure that objective by attempting to solve every possible matter-coupling problem simultaneously.

---

# WP13H — Physical realization and decisive tests

Use one common physical model wherever possible.

The model is a testbench for the spectral–modular theory, not the definition of the theory itself.

## H1. Retain the protected spin-network sector

WP12 established:

- A physical four-spin singlet algebra \(M_2\).
- A nondegenerate quantum shape phase space.
- Gauge-invariant exchange dynamics.
- Semiclassical coherent-intertwiner geometry.
- Symplectic retention under invariant gluing.
- Important shape-blindness and shape-mismatch obstructions.

Preserve these results.

Do not repeat the complete quantum tetrahedral calculation.

Instead, investigate whether an enriched constrained network can supply:

- Physically accessible regional algebras.
- Independent operational resource measurements.
- Coupled geometric and matter variables.
- A meaningful reference vacuum.
- Modular relationships between regions.
- A nontrivial constrained variation domain.

If the spin-network model proves unsuitable for the modular continuum limit, use a more appropriate physical realization.

The mathematical architecture must remain model-independent.

## H2. Prioritize a model with a meaningful modular limit

A physical model with good modular properties may be more useful at this stage than a model with a richer classical geometric phase space.

Consider critical quantum networks, algebraic field-theory scaling limits, protected relational systems or quantum error-correcting constructions.

Select the principal model according to its ability to test the missing spectral–modular connection and equilibrium principle.

Supplied relativistic matter models remain useful calibrations, but their geometry and modular symmetry must not be advertised as emergent.

## H3. Required spectral–modular compatibility experiment

In the same physical model:

1. Identify regions operationally.
2. Reconstruct geometric resource prices or characterize their compatible spectral fiber.
3. Obtain physical regional modular data.
4. Extract the candidate modular geometric weight.
5. Compare this weight against the spectral geometry through the adjoint curvature relation.

The target is a quantitative test of

\[
DR^*[w_B]=\lambda_Bh.
\]

Include controls in which propagation geometry agrees but modular structure differs.

This experiment should be attempted even if the complete gravitational equilibrium mechanism remains unresolved.

## H4. Required equilibrium experiment

For the same physical model, specify:

- The distinguished reference state.
- The physical regional algebra.
- The geometric observables.
- The volume observable.
- The allowed state–geometry variations.
- The matter modular Hamiltonian.
- The geometric entropy contribution.

Compute independently

\[
\delta V,
\]

\[
\delta S_{\mathrm{geom}},
\]

\[
\delta S_{\mathrm{matter}},
\]

and, where meaningful,

\[
\delta\mathcal S_{\mathrm{spec}}[w_B].
\]

Test the residual

\[
\boxed{
\mathcal E_B
=
-2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B]
+
\delta\langle K_B\rangle.
}
\]

Determine whether \(\mathcal E_B=0\) follows across the independently defined admissible tangent domain.

Do not fit \(\eta\) separately for every perturbation.

Do not discard unsuccessful variations merely because they violate the desired relation.

A successful equilibrium test must explain why the relevant physical variations are selected.

## H5. Required negative controls

Preserve and extend the decisive previous controls:

- A complete ordinary spectral profile constant on a nontrivial quantum symplectic sector.
- Identical scalar relative modular measures with inequivalent modular operators.
- Proper state-preserving conditional expectations failing common standardness.
- Finite bounded generators failing exact modular dilation covariance.
- Identical propagation metrics with differing modular responses.
- Spin-network shape variation invisible to singleton spectral functionals.
- Area-matched quantum regions with incompatible face shapes.
- A nontrivial modular Hamiltonian with arbitrary independent matter variations.
- WP12's nonstationary fixed-volume finite quantum model.
- A supplied equilibrium ensemble constructed to reproduce the desired area penalty.

The last control should expose circularity, not be counted as evidence for a microscopic gravitational principle.

---

# WP13I — Consistency with induced gravity and holography

## I1. Preserve the corrected WP11 common-measure correspondence

For the supplied covariant scalar calibration,

\[
D_g=-\nabla_g^2+m^2+\xi R_g,
\]

the dimensionless proper-time determinant gives

\[
G_{\mathrm{ind}}^{-1}
=
\frac{\hbar(1-6\xi)}{12\pi}
J_\epsilon(m),
\]

with

\[
J_\epsilon(m)=
\int_\epsilon^\infty
\frac{e^{-m^2s}}{s^2}\,ds.
\]

The associated entropy coefficient is

\[
\eta_{\mathrm{ind}}
=
\frac{1-6\xi}{48\pi}J_\epsilon(m)
=
\frac1{4\hbar G_{\mathrm{ind}}}.
\]

The nonminimal contact term is essential where applicable.

Preserve the distinction between induced and renormalized gravitational couplings.

## I2. Compare the gravitational entropy normalization

If the microscopic equilibrium investigation produces a geometric entropy coefficient \(\eta_{\mathrm{eq}}\), compare it against the independently computed action and entropy coefficients.

The target is

\[
\boxed{
\eta_{\mathrm{eq}}
\overset{?}{=}
\eta_{\mathrm{action}}
=
\eta_{\mathrm{entropy}}.
}
\]

Distinguish equality imposed by a common regulator from independent physical agreement.

Avoid double-counting ultraviolet matter contributions that have already been absorbed into the gravitational action.

Do not conduct another extensive supplied-background induced-gravity calculation.

Use WP11 as the established consistency benchmark.

## I3. Preserve the optional canonical test

If the physical model develops an independently dynamical geometric phase space, compare its collective symplectic form and constraints with the Einstein–Hilbert structure.

The full hypersurface-deformation algebra remains an important eventual consistency requirement.

However, deriving the complete ADM formulation is not a prerequisite for establishing the conditional spectral–modular equilibrium route.

Do not let this secondary investigation dominate WP13.

## I4. Preserve the holographic consistency target

The Ryu–Takayanagi relation remains a desirable stringent consistency test in an appropriate holographic regime:

\[
S(A)
\overset{?}{=}
\frac{\operatorname{Area}(\gamma_A)}
{4\hbar G}.
\]

Do not assume a holographic dictionary that has not been derived.

Do not identify tensor-network cut capacity with independently reconstructed physical area by definition.

Local gravitational entanglement equilibrium does not require an established RT relation.

The holographic investigation should remain secondary to the immediate spectral–modular foundations.

---

# 3. Research priorities and scope

Allocate the principal research effort as follows:

- **15%:** Physical selection and realization of compatible Strassen geometry.
- **20%:** Operational reconstruction of relative and physical modular structures.
- **25%:** Modular inclusions, relativistic reconstruction and the controlled continuum limit.
- **15%:** Modular selection of the weighted spectral curvature functional.
- **20%:** Microscopic justification of gravitational entanglement equilibrium.
- **5%:** Induced-gravity consistency, synthesis and final audit.

These percentages are indicative.

The most important mathematical problem is the spectral–modular connection.

The most important physical problem is the microscopic origin of equilibrium.

WP13 should deliberately deprioritize:

- Nonequilibrium gravitational thermodynamics.
- Entropy production.
- Dissipation and transport coefficients.
- Full nonlinear gravitational perturbation theory.
- Construction of a complete conventional loop quantum gravity model.
- Repetition of the supplied-background Einstein–Hilbert determinant.
- Large-scale simulations without a precise mathematical hypothesis.

The objective is to establish equilibrium foundations first.

---

# 4. Decision gates

## Gate 1 — Physical spectral realization

Obtain an independently justified operational selection of compatible spectral generator values or geometric spectral fibers.

Full-fiber uniqueness is desirable but not mandatory if the relevant gravitational observables are already determined.

## Gate 2 — Spectral–modular reconstruction

Establish a nontrivial connection between operational spectral data and physical modular operators or modular transformations, going beyond one scalar relative modular measure.

## Gate 3 — Relativistic modular structure

Construct a controlled physical realization or scaling limit satisfying the relevant modular inclusion and symmetry conditions.

Precisely state the dimension and scope achieved.

## Gate 4 — Modularly selected spectral curvature

Independently extract a modular weight and establish its compatibility with spectral geometry through the weighted curvature and area–volume relation.

## Gate 5 — Physical variation domain

Identify a nontrivial, independently justified coupled state–geometry variation domain at fixed operational volume.

## Gate 6 — Microscopic entanglement equilibrium

Derive or independently justify generalized-entropy stationarity on that physical variation domain.

A state defined by imposing the desired stationarity is insufficient.

## Gate 7 — Spectral–modular Einstein equilibrium

Obtain the weighted gravitational equation from the established spectral, modular and equilibrium structures.

Identify all remaining assumptions in the passage to Einstein's equations.

## Gate 8 — Gravitational normalization and consistency

Compare the equilibrium coupling against independently obtained action and entropy coefficients.

Distinguish genuine physical agreement from common definitions.

Failure of any later gate must not invalidate independently established earlier results.

---

# 5. Levels of scientific success

## Level I — Enriched spectral–modular correspondence

Operational spectral measurements provide more than a scalar modular measure and support a mathematically meaningful reconstruction of modular data.

## Level II — Physical spectral–modular geometry

The same operational quantum relationships admit compatible intrinsic spectral geometry and a physically calibrated modular structure.

## Level III — Relativistic spectral geometry

The modular structure supplies nontrivial relativistic transformations and causal geometry compatible with the independently reconstructed spectral metric.

## Level IV — Modularly weighted spectral curvature

The regional modular generator independently selects the weighting entering the spectral Regge area-response relation.

## Level V — Microscopic gravitational equilibrium

A physical principle or constraint independently explains the stationarity of generalized entropy at fixed operational volume.

## Level VI — Spectral–modular gravitational dynamics

The independently established structures yield the weighted Einstein equilibrium equation and its justified local spacetime interpretation.

## Level VII — Unified equilibrium gravity

The same microscopic quantum relational theory supplies compatible spectral geometry, relativistic modular structure, gravitational equilibrium and induced-action normalization.

State the highest level actually achieved.

Do not collapse these levels into a single successful numerical calibration.

---

# 6. Literature investigation

Read and verify the relevant primary sources on:

- Strassen's asymptotic spectrum and spectral extensions.
- Euclidean geometry in the asymptotic spectrum of tensors.
- Genuine multipartite quantum functionals.
- Probability-sensitive asymptotic LOCC.
- Relative submajorization.
- Tomita–Takesaki modular theory.
- Araki relative entropy.
- Relative modular operators and Connes cocycles.
- Borchers' modular covariance results.
- Wiesbrock's half-sided modular inclusions.
- Araki–Zsidó's extension of the modular structure theorem.
- Modular intersections and reconstruction of spacetime symmetries.
- Bisognano–Wichmann theory.
- Conformal modular Hamiltonians of causal diamonds.
- Modular geometry and modular Berry transport.
- Jacobson's 1995 and 2016 papers.
- Jacobson–Visser causal-diamond mechanics.
- Relative entropy and gravitational canonical energy.
- Operator-algebra quantum error correction.
- Complementary recovery and geometric entropy operators.
- JLMS modular Hamiltonian and relative-entropy relations.
- Entanglement and semiclassical gravitational constraints.
- Spin-network thermal and modular states.
- Induced gravity and common-measure entropy.

Pay particular attention to existing work that connects:

1. Modular inclusions to emergent spacetime.
2. Relative entropy to gravitational field equations.
3. Causal-diamond first laws to generalized entropy.
4. Algebraic quantum error correction to geometric entropy.
5. Quantum constraints to modular balance.

Determine precisely what the present research adds beyond these established programmes.

The likely originality of our approach lies in the spectral Regge representation and its physical connection to modular algebra, not in the independent rediscovery of known gravitational thermodynamics.

---

# 7. Methodological requirements

Maintain the following distinctions:

- A genuine spectral point versus a geometric average of spectral points.
- Algebraic existence versus physical selection.
- Ordinary restriction versus probability-sensitive operational transformations.
- Resource equivalence versus physical gauge equivalence.
- Scalar modular measures versus complete modular operators.
- Relative modular operators versus physical regional modular operators.
- Modular flow versus physical time evolution.
- Approximate finite-dimensional modular behavior versus genuine continuum modular inclusions.
- A causal cone versus a fully calibrated metric.
- A supplied conformal vacuum versus an emergent relativistic vacuum.
- A weighted Regge curvature measure versus a spectral homomorphism.
- Entanglement first law versus generalized-entropy stationarity.
- Modular free-energy minimization versus gravitational equilibrium.
- A geometric entropy decomposition versus a physical equilibrium mechanism.
- Symplectic constraints versus thermodynamic stationarity.
- Conditional Einstein projections versus derived gravitational dynamics.
- A microscopic physical realization versus a supplied calibration.

For every substantive result:

1. State the mathematical hypotheses.
2. Identify the physical inputs.
3. Identify the independent derivation or measurement.
4. Verify the relevant consistency conditions.
5. Include a meaningful negative control.
6. State the scope of the conclusion.
7. Identify any circular assumptions.
8. Distinguish original contributions from prior mathematics and physics.

Prioritize exact theorems and controlled physical constructions.

Avoid broad speculative unification claims.

---

# 8. Deliverables

Create the directory

`WP13_spectral_modular_gravitational_equilibrium/`

Preserve all previous work packages and their results.

Produce the following reports.

### `WP13A_minimal_spectral_modular_foundations.md`

The minimal quantum relational architecture and its mathematical dependencies.

### `WP13B_physical_spectral_realization.md`

Physical selection of compatible spectral descriptions, operational resources and local geometric compatibility.

### `WP13C_operational_modular_reconstruction.md`

Relative modular spectra, enriched tomography and the relationship to physical regional modular structure.

### `WP13D_emergent_relativistic_modular_geometry.md`

Modular inclusions, common standardness, continuum limits and relativistic reconstruction.

### `WP13E_modularly_weighted_spectral_curvature.md`

Independent modular weight extraction, the adjoint curvature compatibility condition and weighted Regge geometry.

### `WP13F_microscopic_entanglement_equilibrium.md`

Physical variation domains, modular free-energy principles, geometric modular contributions and microscopic equilibrium mechanisms.

### `WP13G_spectral_modular_einstein_equilibrium.md`

The conditional or derived gravitational equilibrium equation and its connection to Einstein dynamics.

### `WP13H_common_physical_model_and_tests.md`

The principal microscopic realization, independent reconstruction experiments and negative controls.

### `WP13I_induced_gravity_and_consistency.md`

Independent coupling and entropy normalization, together with the remaining gravitational consistency requirements.

### `WP13_final_synthesis.md`

A concise and mathematically explicit statement of the resulting theory, its strongest established results and unresolved implications.

Maintain:

- Complete analytic derivations.
- Reproducible code.
- Operational reconstruction datasets.
- Modular inclusion and continuum diagnostics.
- Physical variation-domain calculations.
- Equilibrium residuals.
- Explicit counterexamples.
- Literature-verification ledger.
- Theorem-dependency ledger.
- Research log.
- Reproduction instructions.

If a substantive new mathematical or physical result is established, prepare a focused manuscript.

Potential titles:

**Spectral–Modular Geometry and the Foundations of Gravitational Entanglement Equilibrium**

**From Asymptotic Tensor Spectra to Modular Spacetime**

**Weighted Spectral Regge Curvature and Modular Entanglement Equilibrium**

The manuscript should be organized around the strongest actual contribution.

Do not produce another broad manuscript consisting primarily of known results from several disciplines.

Do not submit or contact journals without explicit researcher approval.

---

# 9. Final scientific questions

WP13 must answer the following questions.

**Q1.** What is the minimal common mathematical object supporting both asymptotic resource geometry and physical modular algebra?

**Q2.** Can physical quantum relationships independently select compatible geometric spectral fibers?

**Q3.** Is selecting an individual spectral point necessary, or is the geometric restriction of a fiber sufficient?

**Q4.** Can the operational Petz–Strassen correspondence be extended beyond scalar relative modular spectral measures?

**Q5.** Which physically admissible interventions reconstruct the modular data needed for spacetime?

**Q6.** Can physical regional modular operators be related to operational process dichotomies?

**Q7.** Can proper common-standard modular inclusions emerge without violating the established conditional-expectation obstruction?

**Q8.** Can a controlled microscopic scaling limit realize nontrivial modular translations and boosts?

**Q9.** Do independently reconstructed spectral and modular geometries agree?

**Q10.** Can modular theory supply geometric information missing from operational propagation?

**Q11.** Can the causal-diamond weight be reconstructed independently from modular flow?

**Q12.** Does the reconstructed weight satisfy the adjoint scalar-curvature compatibility equation?

**Q13.** Can a physical modular generator select the appropriate weighted spectral curvature observable?

**Q14.** Can geometric and matter contributions to modular energy be independently identified?

**Q15.** Does the microscopic quantum theory supply a meaningful fixed-volume state–geometry variation domain?

**Q16.** Can modular statistical mechanics and physical constraints explain Jacobson's equilibrium principle?

**Q17.** Can an independently justified geometric entropy contribution be derived from the physical quantum model?

**Q18.** Does the physical equilibrium satisfy

\[
\delta\langle K_B\rangle
=
2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B]?
\]

**Q19.** Can this relation be established for a sufficiently rich family of regions and timelike normals?

**Q20.** Does the resulting equation imply the appropriate local Einstein equation under independently established conditions?

**Q21.** Does the gravitational entropy normalization agree with the corrected WP11 induced-action coefficient?

**Q22.** Are spin networks an adequate realization of the spectral–modular architecture, or does another microscopic model provide a more natural realization?

**Q23.** What is the strongest genuinely original mathematical connection established between Strassen geometry and modular algebra?

**Q24.** What is the strongest independently justified gravitational principle established by WP13?

**Q25.** What remains missing before the framework constitutes a complete equilibrium theory of emergent general relativity?

---

# 10. Guiding scientific hypothesis

The asymptotic spectrum of quantum resources encodes consistent relationships among quantum systems.

Under the appropriate compatibility conditions, these relationships admit intrinsic geometric descriptions.

The spectral Regge identity connects this geometry to spatial curvature.

The modular structure of the physical observable algebras may provide the corresponding relativistic and causal structure.

In particular, modular inclusions may generate the translations and boosts needed to interpret spectral spatial geometry as part of Lorentzian spacetime.

The physical modular generator of a local region may also determine the weighting of its spectral curvature measure.

This produces a possible direct connection between the original Strassen formalism and Jacobson's entanglement-equilibrium principle.

The proposed central relation is

\[
\boxed{
\left.
\delta S_{\mathrm{gen}}
\right|_V
=
-2\pi\eta\,
\delta\mathcal S_{\mathrm{spec}}[w_B]
+
\delta\langle K_B\rangle.
}
\]

The question is whether an independently justified microscopic equilibrium principle requires its vanishing.

Quantum symplectic geometry and constrained networks provide possible physical realizations.

The induced Einstein–Hilbert action provides an independent consistency benchmark.

The desired outcome is

\[
\boxed{
\begin{aligned}
&\text{Quantum relational structure}\\
&\downarrow\\
&\text{Compatible asymptotic spectral geometry}\\
&\downarrow\\
&\text{Physical modular and relativistic structure}\\
&\downarrow\\
&\text{Modularly weighted spectral curvature}\\
&\downarrow\\
&\text{Gravitational entanglement equilibrium}\\
&\downarrow\\
&\text{Einstein dynamics}.
\end{aligned}
}
\]

The objective is not to assume this progression.

The objective is to establish each missing implication, or identify a precise mathematical reason why it cannot hold.

**WP13 should establish the equilibrium foundations of the theory. Departures from equilibrium, entropy production and nonequilibrium gravitational dynamics are reserved for future work.**