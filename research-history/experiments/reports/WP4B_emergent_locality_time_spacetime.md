# WP4B — Emergent locality, time and spacetime

Research continuation, 27 November 2026. **Conclusion:** compatible modular relations can reconstruct spacetime symmetry groups under strong algebraic hypotheses. The inherited finite-chain fit verifies neither those hypotheses nor a continuum limit. A new massive benchmark demonstrates why its failed Dirac fit is not a chirality obstruction. Controlled coarse-graining leaves the tested rewriting order near dimension two, while also showing why neither a single dimension estimator nor microscopic in-degree decides manifold emergence.

Labels: **[L]** literature; **[P]** proof here, without historical novelty asserted; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture; **[I]** interpretation; **[A]** assumption. New work is distinguished from inherited results.

## 1. Subsystems require operational information

The inherited `A/tps_from_spectrum.py` and `A/tps_binary_encoding.py` seek tensor-product structures in which a finite Hamiltonian is approximately one-local. They demonstrate spectral approximation after a global basis/TPS choice, with hierarchical local scales. They do not establish an exact representation of every spectrum or accessibility of the factors. **[N]**

**[P]** A two-qubit one-local Hamiltonian $H_A\otimes I+I\otimes H_B+cI$ has energies $c+a_i+b_j$. Their sorted values satisfy $E_1+E_4=E_2+E_3$. The spectrum $\{0,1,2,4\}$ violates this identity. Unitary basis changes cannot alter eigenvalues, so it has no exact two-qubit one-local representation. Allowing a single factor equal to the whole Hilbert space makes “one-locality” trivial, not emergent.

The stored squared residual/variance ratio is not the relative norm error: 0.003 corresponds to a relative Hilbert–Schmidt norm near 0.055. Local scale hierarchies around 13–17 are additional structure, not evidence for spatial homogeneity. A Hamiltonian spectrum omits the state, preparation operations and measured observables.

**[I]** A global TPS transformation is a representational equivalence only if states, observables and interventions transform consistently. Holding laboratory controls fixed while changing the TPS changes operational locality; it is not automatically a gauge redundancy.

## 2. Four different causal structures

| Structure | Defined by | Insufficient for |
|---|---|---|
| Microscopic dependency | Consumption of previous update outputs | Controllable signalling |
| Operational causality | Outcome changes under allowed interventions | A unique circuit decomposition |
| Effective order | A specified coarse-graining of events or operations | Manifold reconstruction |
| Lorentzian geometry | Manifold, conformal order and volume/scale data | Gravitational dynamics |

The inherited identity and SWAP examples correctly separate decomposition graphs from influence. But its signalling test fixes other systems maximally mixed, measuring only a restricted family of marginal channels.

**[P,N]** A CNOT with maximally mixed target has zero inherited-style control-to-target score. With target $|0\rangle$, control $|0\rangle$ versus $|1\rangle$ produces distinct target outputs. In the Heisenberg picture,

$$
U^\dagger(I\otimes Z)U=Z\otimes Z,\quad
[U^\dagger(I\otimes Z)U,X\otimes I]\ne0.
$$

`A/foundational_checks.py` obtains commutator Frobenius norm 4. Full no-signalling requires the output-$B$ Heisenberg algebra to lie in the input algebra excluding $A$, or the corresponding channel factorization for all allowed inputs and ancillas. One mixed background cannot certify it.

## 3. Standard modular data and a bounded-generator no-go

For $M\subset B(\mathcal H)$ with cyclic separating vector $\Omega$, close $S_0A\Omega=A^*\Omega$ and write $S=J\Delta^{1/2}$. Modular automorphisms are $\sigma_t(A)=\Delta^{it}A\Delta^{-it}$. Positive $\Delta$ does not mean positive physical energy: $\log\Delta$ generally has both signs. **[L]** See [Araki–Zsidó](https://arxiv.org/pdf/math/0412061), §§1–2.

**[P]** If bounded $P$ obeys $\Delta^{it}P\Delta^{-it}=e^{-2\pi t}P$ for nonzero real $t$, invariance of operator norm gives $\|P\|=e^{-2\pi t}\|P\|$, hence $P=0$. Finite dimension is sufficient, not necessary, for this obstruction. Nontrivial continuum translations are unbounded. Finite regulators can approximate relations on selected vectors while failing globally.

## 4. A positive generator before a light ray

**[L]** Suppose $N\subset M$ have common cyclic separating $\Omega$ and

$$
\Delta_M^{it}N\Delta_M^{-it}\subset N,\qquad t\le0. \tag{1}
$$

[Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061), gives the positive self-adjoint closure

$$
P=\overline{(\log\Delta_N-\log\Delta_M)/(2\pi)},\quad U(s)=e^{isP},
$$

with

$$
\Delta_M^{it}U(s)\Delta_M^{-it}=U(e^{-2\pi t}s),\quad
J_MU(s)J_M=U(-s),\quad N=U(1)MU(-1),
$$

and $U(s)MU(-s)\subset M$ for $s\ge0$. Their proof supplies domain control and closes a gap in Wiesbrock's original argument; the weight version adds faithful normal semifinite-weight hypotheses.

**[I]** Thus abstract modular order can precede positivity and geometric translation. However, (1) is a strong relational axiom, not a generic property of quantum states. Properness is needed for a nonzero generator; $N=M$ is trivial.

Conversely, Borchers starts with a standard $M,\Omega$, a continuous positive-generator unitary group fixing $\Omega$, and a one-sided endomorphism property. Modular covariance follows. **[L]** See [Borchers](https://norlx65.nordita.org/~brandenb/print/Borchers00.pdf), §II.5. An arbitrary positive Hamiltonian does not supply the semigroup inclusion.

## 5. Multiple inclusions and intersections

A standard *inclusion* additionally requires $\Omega$ cyclic for $N'\cap M$; separate standardness of $M,N$ is weaker.

**[L]** [Guido–Longo–Wiesbrock](https://arxiv.org/pdf/hep-th/9703129), §1 and Corollary 1.7, associate a unique strongly additive conformal net on the circle to a standard half-sided inclusion, realizing the specified algebras as half-lines. Theorem 1.2 uses three commuting algebras in a cyclic half-sided factorization. Corollary 1.8 separates trivial components from type $\mathrm{III}_1$ factors. A type-III conclusion needs these qualifications; it does not apply to every inclusion.

The following configurations are stated in [Summers, Theorems 5.2–5.3](https://arxiv.org/pdf/math-ph/0511034). **[L]** Common standard data are understood:

| Configuration | Compatibility | Connected group |
|---|---|---|
| $(M,N_1)$ negative and $(M,N_2)$ positive half-sided inclusions | $J_{N_1}J_{N_2}=J_MJ_{N_2}J_{N_1}J_M$ | (ISO^+(1,1)) |
| Standard intersection $M\cap N$, opposite half-sided inclusions into $M,N$ | (J_NMJ_N=M) | $PSL(2,\mathbb R)$ |
| ((M,N)), ((N',L)) negative modular intersections; ((M,L)) positive | Intersection definition includes asymptotic conjugation compatibility | $SO^\uparrow(1,2)$ |

A modular intersection includes same-sign half-sided inclusions of the intersection into both algebras and compatibility of strong limits of modular-group products with modular conjugation. Arbitrary overlaps do not qualify. Trivial configurations must be excluded for faithful nontrivial reconstruction.

Explicitly, for the standard intersection and the chosen half-sided sign, the compatibility is

$$
J_N\left[\operatorname*{s-lim}_{t\to\mp\infty}\Delta_N^{it}\Delta_M^{-it}\right]J_N
=\operatorname*{s-lim}_{t\to\mp\infty}\Delta_M^{it}\Delta_N^{-it}.
$$

This is a relation among the actual modular objects, not a fit imposed on arbitrary self-adjoint matrices. Sign labels must be translated when comparing authors' parameter conventions.

**[I]** Algebra position carries incidence and orientation without point coordinates. It does not prove that generic states satisfy those relations, that bounded-region intersections are nontrivial, or that a stress tensor exists.

### Four dimensions

[Kähler–Wiesbrock, JMP 42 (2001), 74–86](https://doi.org/10.1063/1.1327597) is directly relevant to finite-algebra $3+1$ reconstruction. **Access limitation:** its full primary text was not accessible despite publisher/archive searches. Bibliography and abstract do not verify its detailed relative-position hypotheses. No invented six-algebra checklist is used here.

**[L]** A different verified route is [Buchholz–Dreyer–Florig–Summers](https://arxiv.org/pdf/math-ph/9805026), §3 and Theorem 5.1.2. It assumes Minkowski-wedge indexing, order/intersection correspondence, modular conjugations permuting the net, transitivity and continuity. Requiring modular unitaries to belong to the conjugation-generated group then places the translation spectrum in either the future or past cone. Time orientation selects a sign. Wedge incidence is already input; this is not reconstruction from an arbitrary algebra family.

**[P]** Once the appropriate strongly continuous Poincaré representation is established, differentiation on the common smooth-vector domain gives

$$
[P_\mu,P_\nu]=0,\quad
[M_{\mu\nu},P_\rho]=i(\eta_{\nu\rho}P_\mu-\eta_{\mu\rho}P_\nu),
$$
$$
[M_{\mu\nu},M_{\rho\sigma}]=i(\eta_{\nu\rho}M_{\mu\sigma}-\eta_{\mu\rho}M_{\nu\sigma}
-\eta_{\nu\sigma}M_{\mu\rho}+\eta_{\mu\sigma}M_{\nu\rho}). \tag{2}
$$

One affine relation supplies only a small part of this algebra. Independent translations, rotations/boosts and cross-relations remain necessary. Velocity matching supplies none of those missing commutators. Global group and domain issues also remain distinct from finite matrix fitting.

**[P: explicit full-algebra control, not reconstruction]** For comparison, a massive scalar representation on $L^2(\mathbb R^3,d^3p/E)$ has $E=(m^2+|p|^2)^{1/2}$, $P_0=E$, $P_i=p_i$, and on a smooth compact-support core

$$
M_{0i}=iE\partial_{p_i},\qquad
M_{ij}=i(p_i\partial_{p_j}-p_j\partial_{p_i}).
$$

These conventions give (2) with $\eta=\operatorname{diag}(-1,1,1,1)$. For example $[M_{0i},P_j]=i\delta_{ij}E$, $[M_{0i},E]=ip_i$, and $[M_{0i},M_{0j}]=iM_{ij}$; the remaining relations follow from vector-field commutators. The invariant measure makes the boost vector fields divergence-free, and the joint translation spectrum is the positive mass shell. This exhibits all required cross-relations in a consistent massive model. It assumes momentum space, its measure and the generators; it does not derive a four-dimensional algebra configuration from primitive relational data.

## 6. Audit of the inherited modular numerics

The quoted fits are stored in `B/results/modular_lie_algebra.json` and `modular_lie_algebra_scaled.json`, but **their generating script is missing**. Existing `modular_inclusion.py` tests different finite flows and does not generate these JSON files. These are inherited observations, not exactly reproduced new results.

**[N, inherited]** Scaled chiral coefficients at sizes 64, 128, 256, 512, 768 are (-0.97750,-0.99131,-0.99488,-0.99554,-0.99566). Residuals are (0.0687,0.0842,0.0906,0.0881,0.0877). The coefficient approaches (-1); the residual does **not** approach zero over this sequence. Dirac coefficients stay near zero with residual near one. Gapped/random controls also fail the selected fit. A controlled continuum claim needs a declared projection, norm, domain and error scaling.

The available Gaussian implementation uses a global correlation projector and local one-particle matrices $k_R=\log[(1-C_R)/C_R]$, combined with complements and eigenvalue clipping near zero/one. For a pure finite global state, unequal bipartition dimensions prevent a vector from being cyclic and separating for both full factor algebras: Schmidt rank cannot exceed the smaller dimension. Complement blocks can have exactly pure modes. Clipping makes logarithms finite but does not establish standardness. **[P, code audit]** Fermionic field algebras additionally need graded locality/twisted-commutant care before translation to ordinary observable algebras.

Nested equal-time intervals in a two-chirality theory move both null endpoints. They need not satisfy the one-sided relation appropriate to a chiral half-line. The failed construction diagnoses that configuration and regulator, not nonchiral fields in general.

## 7. Massive two-direction benchmark

**[P: explicit known representation]** On $L^2(\mathbb R,d\theta)$, on a common smooth compact-support core, set

$$
H=m\cosh\theta,\quad p=m\sinh\theta,\quad B=i\partial_\theta,
\quad Q_\pm=(H\pm p)/2=(m/2)e^{\pm\theta}>0.
$$

Differentiation gives

$$
[B,H]=ip,\quad[B,p]=iH,\quad[B,Q_\pm]=\pm iQ_\pm,
\quad[Q_+,Q_-]=0,\quad H^2-p^2=m^2.
$$

For $U_\pm(a)=e^{iaQ_\pm}$, the translated boost generators are

$$
B_+=U_+(a)BU_+(a)^*=B+aQ_+,\qquad
B_-=U_-(a)BU_-(a)^*=B-aQ_-.
$$

Their differences recover both null translations and $[B_+,B_-]=ia(Q_--Q_+)$. This is massive $1+1$ Poincaré kinematics. With Bisognano–Wichmann wedge data, translated wedges give the corresponding modular configurations.

**[L]** [Brunetti–Guido–Longo](https://arxiv.org/pdf/math-ph/0203021), §§2–3, construct standard-subspace localization from a Poincaré representation. Theorems 3.2–3.4 connect positivity, modular relations and isotony; second quantization supplies free-field algebra examples. The starting representation is an input. Our benchmark demonstrates consistency beyond chirality, not spontaneous emergence of the representation.

**[PS]** A nonchiral massless example uses independent chiral nets with $M=\mathcal A_R(0,\infty)\bar\otimes\mathcal A_L(-\infty,0)$. Shifting one half-line at a time supplies opposite half-sided directions and commuting sector translations; their sum/difference gives energy and momentum. Two nets, their vacuum and independence are inputs. This differs from translating an equal-time interval.

**[N]** New `B/multiple_modular.py` regulates rapidity by a periodic Fourier grid on ([-10,10)), with $m=1$ and a localized smooth width-0.7 packet:

| Grid | Lie cross-relation residual scale | Finite null-boost covariance residual |
|---:|---:|---:|
| 32 | $10^1$, under-resolved | full value in JSON |
| 64 | $10^{-6}$ | $4.60\times10^{-8}$ |
| 128 | $10^{-11}$ | $1.32\times10^{-12}$ |
| 256 | $10^{-11}$ | $9.16\times10^{-13}$ |

Translations commute to roundoff. This is convergence on selected packets with negligible boundary tails, not global operator-norm convergence or a finite exact HSMI. The analytic common-core calculation supports the continuum identities.

## 8. Coarse-grained causal-order experiment

### Recovered run

**[N, inherited]** `B/results/coarse_order.json` exists and contains:

| Model | MM median, retention 1 | 0.5 | 0.25 |
|---|---:|---:|---:|
| Wolfram-style model, 3073 events | 1.876 | 1.753 | 2.293 |
| Alternating-star model, 2001 events | 1.878 | 1.916 | 2.032 |
| 2D Minkowski control | 1.998 | 1.999 | 2.014 |
| 3D Minkowski control | 3.038 | 3.008 | 3.004 |

Both last-four-generation restrictions return `null`, meaning no eligible intervals. Mean reduced-order in-degree rises modestly, about 1.83 to 1.95 for the first model. The old procedure reselects intervals with retention-dependent size cuts; the final rewriting sample has only 65 intervals versus 150 earlier. Its apparent shift toward 2.29 is confounded by selection.

### Paired continuation

`B/coarse_order_continuation.py` holds original interval endpoints fixed and draws uniform fixed-cardinality subsets of interiors, with four repeats for retention below one. Seed 2771, 100 original intervals per case, and controls are saved. **[N]**

| Model | MM median, 1 | 0.5 | 0.25 |
|---|---:|---:|---:|
| Same rewriting history | 1.9623 | 1.9713 | 1.9289 |
| 2D sprinkling, 1500 points | 1.9934 | 2.0001 | 2.0075 |
| 3D sprinkling, 1500 points | 2.9914 | 2.9958 | 2.9882 |
| Transitive percolation, 900 points, edge probability 0.008 | 2.9038 | 2.9230 | 2.9445 |

The rewriting order fraction changes from 0.52408 to 0.51940 and 0.52708. No robust drift toward three occurs. Percolation has no imposed manifold embedding yet produces a near-three MM estimate, illustrating that one estimator is not a manifold test. Intervals overlap; their dispersion is not an independent-sample confidence interval.

**[P]** For $R$ comparable unordered pairs in a fixed $n$-element interval, each pair survives a uniform $k\ge2$ subset with probability $k(k-1)/[n(n-1)]$. Thus

$$
\mathbb E[R_k/\tbinom k2]=R/\tbinom n2. \tag{3}
$$

Bernoulli thinning conditioned on cardinality has the same property. The nonlinear MM inverse can still exhibit bias and changing medians. Random order-preserving deletion is nevertheless not a systematic mechanism for changing the original comparability density. Reselecting intervals addresses a different statistic.

### Independent estimators and late-time restrictions

The longest-chain/cardinality fits do **not** provide reliable independent dimensional agreement. Rewriting intervals requested in the range 40–300 actually span only 40–55 elements. Inferred chain dimensions 4.02, 2.91, 1.47 are unstable. Even the 2D controls show finite-size bias, giving 1.72, 1.68, 1.64. These slopes must not be promoted to continuum dimensions.

Width-four late windows have maximum interior size six and no eligible intervals at minimum ten. Width six has only sizes 10–15, MM about 2.03 and a near-zero chain slope: the saved reciprocal $1.22\times10^{16}$ is meaningless as a dimension. Width eight gives MM about 1.83. Such cuts remove temporal depth rather than isolate a demonstrated bulk scaling regime.

The inherited spatial estimate near 2.16 is from a different graph diagnostic. Adding one assumes a common continuum interpretation that has not been established with matched estimators. The result is a persistent discrepancy for the tested order/maps, not a proof against every physical coarse-graining.

### Why bounded in-degree is not a universal obstruction

**[P]** Any finite DAG can be encoded in a DAG of in-degree at most two preserving exactly the induced order on marked original vertices. Process original vertices topologically. Combine predecessor markers in a binary tree of auxiliary merge vertices before each new marker. Original edges become paths. Every encoded path projects to original dependency chains, so no new marked comparabilities arise.

**[N]** An 80-event 3D sprinkling encodes into 783 vertices with in-degree at most two and exact equality of the marked closure. This is a counterexample to a universal obstruction. It is not a natural dynamics or coarse-graining for the actual rewriting model, a uniform random thinning, an efficiency claim, or a continuum theorem.

A physically motivated map might group operationally indistinguishable histories or use accessible algebra relations instead of event deletion. It needs an independent physical criterion before dimensional fitting. Selecting markers merely to force a target geometry demonstrates representational freedom only.

## 9. Causal reconstruction theorems

**[L]** [Malament's original paper](https://www.scribd.com/document/490611872/Malament-D-The-CLass-of-Continuous-Timelike-Curves-etc-Spacetime-1977-pdf), §§2–4, distinguishes preservation of continuous future timelike curves from preservation of chronology alone. A bijection preserving those curves in both directions is a homeomorphism; the null-geodesic result gives smooth conformality. The chronological-order theorem requires both past and future distinguishability. Work in the original smooth four-dimensional Lorentzian setting here. One-sided distinguishability is insufficient in his counterexample.

**[L, primary excerpt only]** HKM's Theorem 6 says a homeomorphism of their path topology is a smooth conformal diffeomorphism; Theorem 5 concerns a manifold homeomorphism preserving null geodesics. The actual theorem/proof excerpt is visible in the [indexed original scan, p. 180](https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V17/JMP1976V17N02.pdf). The full scan timed out; the [Caltech copy](https://authors.library.caltech.edu/records/6apqj-ep466) returned expired redirects. The complete HKM hypothesis audit remains limited. Malament's accessible original statements provide the primary basis for the conclusion used here.

**[I]** These are uniqueness statements inside a suitable manifold class, not existence theorems turning arbitrary posets into manifolds. They do not fix conformal scale or identify dependency with operational causality. A compatible volume measure can fix scale after a conformal manifold exists; that measure is extra data. Finite MM agreement establishes none of those hypotheses.

## 10. Outcome

Subsystems and physical time need operational calibration. Multiple modular configurations give a serious conditional symmetry route, including massive examples. The inherited lattice fit has standardness, convergence and provenance limitations. Paired thinning diagnoses the particular rewriting model while correcting its claimed universal obstruction. WP4A states the remaining foundational axioms, WP4D audits physical clocks and thermodynamics, and WP4E derives the qualified replica bridge.
