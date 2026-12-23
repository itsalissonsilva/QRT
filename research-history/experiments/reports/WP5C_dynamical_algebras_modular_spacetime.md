# WP5C — Dynamically selected algebras and modular spacetime

27 November 2026. **Main result:** exact state-preserving algebraic coarse-graining does not supply a proper common-standard modular inclusion. A direct proof below isolates the obstruction independently of finite-dimensionality. Finite selected algebras have well-defined intrinsic modular flows when their restricted states are faithful, but these cannot simply be compared as modular operators on one ambient Hilbert space.

Labels follow WP5A. This is the central consistency test of the pointer-algebra proposal. It gives a negative result for a precise selection mechanism, not an impossibility theorem for all continuum or nonequilibrium selection.

## C1. Intrinsic modular data versus a common standard representation

For faithful $\rho\in M_d$, the canonical GNS representation is left multiplication on Hilbert–Schmidt matrices with $\Omega=\rho^{1/2}$. It has
$$
\Delta_M=L_\rho R_{\rho^{-1}},\qquad
\log\Delta_M=L_{\log\rho}-R_{\log\rho},
$$
and $\sigma_t(x)=\rho^{it}x\rho^{-it}$. Both cyclicity and separation hold for $M_d$.

**[P]** For a subalgebra $N\subset M_d$, the map $x\mapsto x\rho^{1/2}$ is injective, so
$$
\dim\overline{N\Omega}=\dim_\mathbb C N.
$$
A proper $N$ has dimension less than $d^2$, hence is not cyclic in the ambient GNS space. It can have its own standard representation on $\overline{N\Omega}$, but its modular operator there cannot be subtracted from $\log\Delta_M$ as if both were operators on the same standard Hilbert space. Embedding by zeros or clipping eigenvalues does not fix this.

For a block algebra $\bigoplus_\alpha M_{l_\alpha}$, a faithful state is given by positive block weights and faithful conditional densities $\rho_\alpha$; its automorphism acts within each block as $\rho_\alpha^{it}x_\alpha\rho_\alpha^{-it}$. The centre has trivial intrinsic modular automorphisms. Classical record probabilities affect the state but cannot create a nontrivial modular flow on the centre alone.

## C2. Exact equilibrium projection obstruction

A conditional expectation $E:M\to N$ here means a unital positive projection onto a von Neumann subalgebra with the $N$-bimodule property. In the normal setting used below it is a normal CP map. Suppose
$$
\omega=\langle\Omega,\cdot\,\Omega\rangle,\qquad
\omega E=\omega,
$$
and $\Omega$ is separating for $M$.

**[P: direct theorem].** If $\Omega$ is also cyclic for $N$, then $N=M$.

For any $x\in M$ and $y\in N$,
$$
\langle y\Omega,(x-E(x))\Omega\rangle
=\omega(y^*x)-\omega(y^*E(x))
=\omega(E(y^*x))-\omega(y^*E(x))=0.
$$
Cyclicity for $N$ implies $(x-E(x))\Omega=0$. Separation for $M$ implies $x=E(x)$. Thus every $x\in M$ lies in $N$. This proof needs neither a finite-dimensional approximation nor a positive-generator fit.

**[I]** A proper selected subalgebra obtained by an exact equilibrium-preserving projection therefore fails a prerequisite for the half-sided modular reconstruction theorem. This is stronger than merely observing zero or inaccurate Lie coefficients in finite matrices. It also explains why “perfectly recoverable coarse-graining” is not automatically the desired causal inclusion.

**[T]** The corresponding modular-invariance theorem states that, for a faithful normal state, a state-preserving normal conditional expectation onto $N$ exists precisely when
$$
\sigma_t^\omega(N)=N\quad\text{for all }t\in\mathbb R.
$$
The primary proof was checked in [Accardi–Cecchini, §5, Theorems 5.1–5.2](https://www.academia.edu/14326746/Conditional_expectations_in_von_Neumann_algebras_and_a_theorem_of_Takesaki), including the distinction between a generalized state-compatible map and a genuine projection. Takesaki's original 1972 publisher PDF was inaccessible; the result is not being asserted on the strength of its abstract. Generalized Petz/Accardi–Cecchini maps need not fix the subalgebra pointwise or satisfy the bimodule property, so the direct theorem must not be applied to them without checking those hypotheses.

### Application to dynamical selection

**[P, finite case].** For a channel with faithful invariant state, its fixed algebra is ordinary by WP5A. Cesàro averages $E_N=N^{-1}\sum_{k=0}^{N-1}T^k$ converge in finite dimension to a UCP projection onto it. A fixed element is in the multiplicative domain of every iterate, giving the bimodule identity for the limit. The limit preserves the state. The obstruction applies.

For continuous finite dynamics the time average supplies the analogous projection onto fixed observables. The reversible algebra may support automorphisms instead of pointwise fixedness. In the collective-noise example its trace-preserving projection also preserves the chosen Gibbs state, so the same common-cyclicity obstruction applies. A general infinite-dimensional limit requires an actual normal expectation; finite Cesàro convergence is not a proof that such an expectation survives every scaling limit.

For nested selected algebras $N\subset M$, the theorem applies whenever their common state and selection provide such an $E:M\to N$. It is not enough that each separately has some stationary state or an expectation preserving a different state.

## C3. Relation to half-sided modular reconstruction

**[T, inherited primary verification retained].** For $N\subset M$ with a **common cyclic separating** vector and
$$
\Delta_M^{it}N\Delta_M^{-it}\subset N,\qquad t\le0,
$$
[Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061) constructs the positive self-adjoint closure
$$
P=\frac1{2\pi}\overline{\log\Delta_N-\log\Delta_M}
$$
with modular dilation covariance and translated-algebra relations. Properness distinguishes the nontrivial case. Domain statements are part of the theorem; a difference of unrelated finite reduced logarithms is not a substitute.

**[P]** If a bounded $P$ satisfies
$$
\Delta^{it}P\Delta^{-it}=e^{-2\pi t}P,
$$
unitary invariance of norm forces $P=0$. Also, a finite-dimensional subalgebra's image under an automorphism has the same dimension; inclusion into itself implies equality. Consequently exact finite half-sided preservation is two-sided, even before checking common standardness.

The new obstruction has different scope: an **unbounded** continuum generator is still insufficient if an exact common-state-preserving expectation onto a proper common-standard inclusion exists. Such an expectation cannot exist. Thus simply enlarging finite matrices while retaining all equilibrium-projection assumptions cannot establish the desired theorem.

## C4. Numerical state and regulator audits

[modular_selection.py](../05-algebra-selection/modular_selection.py) studies $N=M_2\otimes I_2\subset M_4$. Subspace leakage is the largest singular value of the orthogonal complement of $N$ applied to the modular-flowed orthonormal basis; this is a Hilbert–Schmidt induced subspace norm.

**[N]**

| State | Leakage at $t=-0.2,+0.2$ | Leakage at $t=-1,+1$ | Cyclic rank / ambient dimension |
|---|---:|---:|---:|
| $\operatorname{diag}(.7,.3)\otimes\operatorname{diag}(.6,.4)$ | below $5\times10^{-16}$ | below $5\times10^{-16}$ | 4 / 16 |
| Gibbs state of $.4ZI+.3IZ+.6XX$ | 0.237313 in both directions | 0.910557 in both directions | 4 / 16 |

The product state exhibits exact two-sided invariance; the correlated state loses preservation in both directions. Neither supplies a common-standard proper inclusion. The product-state preserving expectation weights the discarded factor with its actual density; it is not the unweighted partial trace unless that density is maximally mixed. No density eigenvalue clipping is used.

### A controlled domain benchmark, not selected spacetime

To separate a numerical regulator failure from a mathematical obstruction, use the prescribed representation on $L^2(\mathbb R,d\theta)$:
$$
B=i\partial_\theta,\qquad Q=\tfrac12e^\theta>0,\qquad
[B,Q]=iQ.
$$
On a smooth compact-support core this follows by differentiation. Finite boosts obey $e^{-iaB}Qe^{iaB}=e^aQ$, with suitable domains. This is a supplied affine representation, not a reconstructed algebra family.

**[N]** On a periodic rapidity box $[-8,8)$, a Gaussian packet of width $0.6$ gives:

| Grid | Packet Lie residual | Finite covariance residual | Global Lie residual |
|---:|---:|---:|---:|
| 48 | $2.91\times10^{-4}$ | $4.85\times10^{-6}$ | 6.32 |
| 96 | $5.15\times10^{-13}$ | $8.94\times10^{-14}$ | 12.63 |
| 192 | $1.22\times10^{-12}$ | $1.03\times10^{-13}$ | 25.84 |

Packet errors are normalized by $\|Q\psi\|$; global error is operator norm normalized by $\|Q\|$. The two are not interchangeable. The generator is positive at every grid but bounded there, with a nonzero growing global residual.

For width $1.2$ at fixed box, packet residuals reach a boundary floor around $10^{-6}$ and do **not** converge to zero with resolution. Expanding the box from 3 to 5 to 8 at fixed 128 points lowers its Lie error from 1.624 to 0.0366 to $8.68\times10^{-7}$. A real continuum statement would jointly control box size, resolution and a declared common domain; the analytic core calculation justifies the benchmark identities, not an empirical finite-matrix limit theorem.

This additional audit tests projection/domain dependence. WP4's already completed massive two-null-direction cross-relations are retained rather than rerun. No selected finite model here has a candidate sequence approaching a nontrivial HSMI.

## C5. Irreversibility, recovery and causal orientation

| Property | Mathematical content | Missing implication |
|---|---|---|
| Decoherence semigroup | CP dynamics for an imposed forward parameter | Lorentzian future direction |
| Relative-entropy monotonicity | Loss of distinguishability through a channel | Geometrical localization or positive translations |
| Markov recovery | Reconstructing one state or family through specified interfaces | Proper modular inclusion |
| State-preserving expectation | Exact coarse-graining with bimodule property | Common cyclicity for a proper inclusion |
| One-sided endomorphism | Algebra mapped into itself by a chosen semigroup | Modular identification unless hypotheses supplied |
| HSMI | One-sided action of a specific modular group, common standardness | Full Poincaré group or curved geometry from one pair |

These are independent statements about different structures. The integrated model has dissipation, relative entropy, recovery, records and intrinsic modular evolution, but fails the proper common-standard test. It is a counterexample to their unqualified equivalence.

## C6. More than one light ray

**[T, WP4 source audit retained].** [Guido–Longo–Wiesbrock, Corollary 1.7](https://arxiv.org/pdf/hep-th/9703129) connects **standard** half-sided inclusions, including the relative-commutant cyclicity condition, to strongly additive conformal nets. [Summers, Theorems 5.2–5.3](https://arxiv.org/pdf/math-ph/0511034) records the additional conjugation/intersection relations needed for $ISO^+(1,1)$, $PSL(2,\mathbb R)$ and $SO^\uparrow(1,2)$. WP4B lists those precise configurations. One cannot substitute several unrelated affine fits for the required cross-relations.

A separate [Buchholz–Dreyer–Florig–Summers construction](https://arxiv.org/pdf/math-ph/9805026), §3 and Theorem 5.1.2, uses wedge incidence, geometric modular action, transitivity, continuity and modular stability. The wedge relations are already geometric input.

**Source limitation.** Renewed searches and publisher access did not recover the full [Kähler–Wiesbrock paper](https://doi.org/10.1063/1.1327597). Its detailed $3+1$-dimensional configuration remains unverified here. No guessed finite-algebra checklist or theorem implementation is supplied. This access gap does not affect the expectation obstruction or the explicit finite controls.

If a selected model eventually passes the one-inclusion test, the next independent acceptance conditions are commuting translations, both boost/null commutators, the appropriate conjugation/intersection identities and nontrivial local intersections. In four dimensions all translation, boost and rotation cross-relations, domains and global representation properties must be checked. No WP5 selected model reaches the stage where such a reconstruction can be claimed.

## C7. Which escapes remain logically open?

**[C, conditional routes rather than results].**

1. A scaling limit may lose normal state-preserving expectations while acquiring common cyclicity and unbounded modular generators. The topology, state convergence and singular behavior must be demonstrated; finite expectations alone do not decide it.
2. Time-dependent, nonequilibrium or information-flow selection may produce inclusions without a common equilibrium projection. Such a mechanism must derive one-sided modular action independently, not put it in the loss function.
3. Operationally recoverable regions can be approximate and overlapping, with recovery maps that are not conditional expectations onto their algebras. This avoids the theorem's hypotheses but does not prove HSMI.
4. An infinite input/output process can supply a one-sided shift. Its imposed time orientation and shift covariance must then be distinguished from derived modular ordering.
5. A different spacetime route could bypass HSMI. Failure of this route is not failure of every relational theory.

**[P, conditional persistence].** If a proposed continuum limit actually has a proper $N\subset M$, a common separating/cyclic vector and a normal state-preserving conditional expectation, the direct theorem gives a contradiction. At least one of these properties must fail. The report makes no unsupported claim that a particular finite convergence mode automatically preserves all of them.

## C8. Milestone judgment

M1 has conditional noncommutative selection examples; M2 has genuine calculable operational relations with specified interfaces. **M3 is not achieved:** the strongest exact-equilibrium mechanism is obstructed, and the approximate models have no established modular scaling limit. M4 therefore has no common emergent Lorentzian geometry in these models. Known QFT representations remain calibrated reconstruction benchmarks. This is a substantive foundational constraint on the pointer-algebra hypothesis, not a reason to manufacture a spacetime interpretation for its finite observables.

