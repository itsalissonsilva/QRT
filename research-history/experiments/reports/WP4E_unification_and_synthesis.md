# WP4E — Unification, replica correspondence and synthesis

Research continuation, 27 November 2026. Read this report first for the consolidated conclusions; WP4A–D contain the supporting foundational, modular, geometric and thermodynamic analyses. Claim labels: **[L]** literature; **[P]** proof here, without historical novelty asserted; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture; **[I]** interpretation; **[A]** assumption.

**Main result.** A controlled simplicial replica family turns the three-dimensional spectral Regge identity into $L/(4G)$, and the four-dimensional $V_2$ identity into $A/(4G)$. All signs and boundary contributions can be tracked exactly. This establishes a geometric action–entropy operation. It does not derive the action from quantum spectral axioms or identify its entropy with an independently specified state's von Neumann entropy. A simple filtering counterexample prevents such an identification using only the existing restriction-invariant tensor spectrum.

## 1. Executive synthesis: ten conclusions

1. **Strongest candidate fundamental structure [I].** An operationally interpreted algebra–state–transformation system, augmented by a distinguished family of accessible subalgebras and their admissible relations, is the most developed surviving candidate. It supports both modular reconstruction and state-sensitive information. A process category remains a compatible alternative description. A bare algebra with a state is insufficient, and no final ontology is selected.

2. **Minimal proposed assumptions [A].** Positive normalized states and consistent interventions; composition with an explicit operational meaning; a distinguished relational algebra family with a common standard state; selected half-sided modular order and compatibility; a stability/continuum condition; and a calibration connecting modular evolution to physical clocks and matter. These are a staged sufficient research package, not a proved logically minimal independent axiom system. Gravitational dynamics further need a microscopic measure or an entropy–geometry principle.

3. **Mathematical consequences [L,P].** Standard modular pairs supply modular automorphisms. Proper half-sided modular inclusions supply nontrivial positive generators before interpreting them as translations. Stronger relative-commutant/intersection conditions reconstruct conformal or Poincaré groups. The classical alternating valuation and its replica derivative are proved below and in WP4C. None of these facts implies the next without its additional hypotheses.

4. **Still assumed [A].** Accessibility/subsystem structure, operational control, the selected state and algebra incidence, relevant continuum limits, physical time units, a local stress tensor, metric scale, universal matter coupling, Euclidean continuation, $G$, and the microscopic action–entropy dictionary. A manifold can be absent from some symmetry-reconstruction inputs, but geometric information remains encoded in modular incidence. A symmetry representation alone is not a reconstructed spacetime with dynamics.

5. **Literature connections [L, with access qualifications].** Araki–Zsidó gives a rigorous positive-generator theorem; Guido–Longo–Wiesbrock relates standard inclusions to conformal nets; BDFS provides a conditional geometric-modular stability route to the spectrum condition; Page–Wootters and Höhn–Smith–Lock clarify conditional evolution; classical curvature measures and replica methods explain the geometric bridge. Exact primary-text verification of Kähler–Wiesbrock and the full HKM paper could not be completed through the available sources. No detailed theorem from either inaccessible text is used as a verified premise. See the verification ledger.

6. **Potential contributions [P,N,I].** The useful new work in this continuation is the explicit hinge-link correction, boundary-complete simplicial replica calculation, graded-product obstruction for additive $V_2$ prices, controlled coarse-order comparison, massive modular benchmark, and concrete independence/counterexample audits. Most underlying identities have classical antecedents; historical novelty has not been established. These are reproducible research results, not a claim to a new quantum-gravity theory.

7. **Spectral geometry status [P,C].** Degree-one prices remain useful for Euclidean resource geometry and a three-dimensional curvature representation. Fixed linear prices cannot give the four-dimensional scaling. The Wills generating function motivates a hierarchy through graded convolution, but no compatible quantum resource functor or degree-two spectral point is known here. The current four-dimensional action is Regge calculus on reconstructed or supplied lengths.

8. **Relationship of the two routes [P,I].** The replica derivative is an exact common operation once a geometric action has been selected. Modular first laws and relative entropy provide independent quantum identities. Their equality in one microscopic relational model remains unproved. The routes are compatible conditional descriptions, not two independently completed derivations of gravity.

9. **Strongest negative results [P,N].** Nonzero bounded exact dilation generators are impossible; a Hamiltonian spectrum does not specify an operational tensor decomposition; complete passivity does not entail a positive thermal GNS Liouvillian or half-sided order; state entropy varies inside bipartite filtering orbits; universal clock rescaling is not forced by one Hamiltonian constraint; paired thinning does not repair the tested dimensional discrepancy. These results have stated hypotheses. Bounded microscopic in-degree, finite non-joining searches, Bell-braid revivals and a failed Dirac fit are not universal obstructions.

10. **Focused next programme [I].** After these WP4 conclusions, WP5 should first construct one explicit operational model linking modular algebra data to a state-sensitive replica functional, with calibrated generators and controlled limits. A second, narrower workstream should test the graded valuation proposal against a defined resource composition law. Larger hypergraph searches and scaling-only area constructions have lower evidential value. Detailed acceptance criteria appear in §9.

## 2. Replica conventions and normalization

For a positive unnormalized density operator $\widetilde\rho$,

$$
Z_n=\operatorname{Tr}\widetilde\rho^{,n},\quad
\rho=\widetilde\rho/Z_1,\quad
\operatorname{Tr}\rho^n=Z_n/Z_1^n.
$$

**[P]** If $I(n)=-\log Z_n$ is differentiable at one, then

$$
S(\rho)=-\left.\partial_n\log\frac{Z_n}{Z_1^n}\right|_1
=\left.(n\partial_n-1)I(n)\right|_1. \tag{1}
$$

For finite full-rank matrices this follows directly by differentiating eigenvalues; zero eigenvalues are handled by limits. In a gravitational saddle approximation $I$ is replaced by the appropriately normalized Euclidean on-shell action plus quantum corrections. That replacement is an additional physical dictionary, not part of the derivative identity.

**[A]** Use natural units and the Euclidean convention

$$
I_E^{\rm curv}(X)=-\frac{\mathcal R_d(X)}{8\pi G}
=-\frac{\mathcal S_d(X)}{4G},\quad
\mathcal R_d=\sum_{\mathrm{int}}v_h\epsilon_h+\sum_{\partial}v_h\psi_h.
\tag{2}
$$

Here $v_h$ is length in $d=3$ and area in $d=4$. Integrated scalar curvature is $2\sum v_h\epsilon_h$; its boundary partner has the same $1/(8\pi G)$ coefficient in hinge notation. Omitting either this factor two or the minus sign of $I_E$ gives the wrong entropy. Restoring $\hbar$ gives $v_\Sigma/(4\hbar G_d)$, with $c=1$; dimensional $G_d$ is appropriate to the spacetime dimension.

## 3. An explicit simplicial replica family

**[P: construction]** Let $h$ be a regular ((d-2))-simplex of edge length one. Join it to a cycle of (8n) vertices. Each adjacent pair of cycle vertices together with $h$ forms one $d$-simplex. Set the intrinsic edge lengths so each sector has transverse opening $2\pi/8$. Use the same local edge lengths for every sheet. This is implemented by `geometry.replica_join(d,n)`, not by a self-overlapping global embedding.

The complex $h*S^1$ is a PL $d$-ball. The link of the central hinge is a circle, so its relative interior is interior even though its lower-dimensional boundary lies on the outer boundary. The total transverse angle is $2\pi n$. Consequently

$$
\epsilon_\Sigma(n)=2\pi(1-n).
$$

All other local sectors and boundary hinge contributions repeat $n$ times. In particular the outer boundary term must be retained in each $I_E(n)$; it subsequently cancels in the normalized replica difference. The result is

$$
\mathcal R_d(n)=n\mathcal R_d(1)+2\pi(1-n)v_\Sigma,\quad
\mathcal S_d(n)=n\mathcal S_d(1)+(1-n)v_\Sigma. \tag{3}
$$

If the base hinge is already curved with total angle $\Theta_1$, the same argument uses $\epsilon_n=2\pi-n\Theta_1=n\epsilon_1+2\pi(1-n)$. Flatness of the base hinge is convenient, not necessary for this local replica difference.

Combining (2) and (3),

$$
\boxed{I_E(n)-nI_E(1)=(n-1)\frac{v_\Sigma}{4G}.} \tag{4}
$$

**[A,P]** For noninteger $n$ choose the local cone family with opening $2\pi n$, fixed hinge measure and replicated regular/boundary density. This specifies the analytic continuation used in (4). Integer samples alone never determine a unique analytic continuation: one can add a function vanishing at every integer but with nonzero derivative at one. With the specified cone continuation,

$$
\boxed{S_{\rm geometric}=\left.(n\partial_n-1)I_E(n)\right|_1
=\begin{cases}L_\Sigma/(4G_3),&d=3,\\A_\Sigma/(4G_4),&d=4.\end{cases}} \tag{5}
$$

In three dimensions the inherited shared-label $V_1$ representation lets us call this a replica derivative of the **spectral representation of a Regge action**. It is not a derivation of (2) from the spectral axioms. In four dimensions the input is the classical $V_2$ valuation proved in WP4C; its quantum spectral origin remains missing.

The volume term for a fixed local replicated construction is linear in $n$ and cancels from (1). So do boundary counterterms that replicate identically. Boundary reference subtractions, replica fixed points on other boundary strata, nonidentical boundary data or varying hinge measures require a new calculation. No claim about null boundaries follows from this Euclidean test.

### Numerical verification

**[N]** `E/replica_bridge.py` constructs actual integer complexes for $n=1,2,3,4$, with 8, 16, 24 and 32 top simplices, and evaluates the full alternating action. With $G=0.7$:

| Dimension | Hinge measure | Predicted entropy | Maximum integer excess error | Continuation derivative error |
|---|---:|---:|---:|---:|
| 3 | (1) | (0.3571428571) | below $4\times10^{-15}$ | $2.17\times10^{-12}$ |
| 4 | $\sqrt3/4$ | (0.1546473935) | below $4\times10^{-15}$ | $7.45\times10^{-12}$ |

The derivative check uses step $10^{-5}$ on the explicitly defined continuation. Separate regression tests check the replicated boundary sum and central deficit, so agreement is not just a test of equation (4) substituted into itself.

## 4. Cover, quotient and established replica gravity

**[L]** [Fursaev–Solodukhin](https://arxiv.org/pdf/hep-th/9501127), equations (2.29)–(2.30), give the distributional scalar-curvature contribution $4\pi(1-\alpha)\delta_\Sigma$ for a cone with opening $2\pi\alpha$, in their conical regularization. Equation (3) is its simplicial counterpart. Higher-curvature actions need additional treatment; one cannot multiply distributional curvatures without a regulator.

The present fixed-sector family is **off shell**: its $n$-fold cover has opening $2\pi n$ and an excess angle. In the [Lewkowycz–Maldacena construction](https://arxiv.org/pdf/1304.4926), §§4.1–4.3, the replica-symmetric integer cover is smooth, and its quotient has opening $2\pi/n$. The quotient action is taken without an extra singular-tip contribution and multiplied by $n$. Their near-tip field equations and regularity conditions select an extremal surface. These saddle and continuation assumptions are absent from our fixed-sector calculation. **[L]**

**[P: bookkeeping consequence]** A quotient deficit is $2\pi(1-1/n)$, corresponding in Einstein gravity to a cosmic-brane tension $T_n=(n-1)/(4nG)$ via deficit $=8\pi GT_n$. Substituting that deficit into the off-shell-cover formula while also multiplying by $n$ changes the construction. Including both a distributional tip action and a brane term without specifying the excision prescription risks double counting. Equation (5) does not require either operation: it uses the full fixed-sector cover and its Regge boundary term consistently.

There are three separate achievements:

| Statement | WP4 status |
|---|---|
| Replica variation of an already specified curvature action gives a hinge measure over (4G) | **Proved and tested** |
| Tensor spectral axioms select this physical action, normalization and replica family | **Not derived** |
| The result equals entropy of a separately specified quantum state or observable algebra | **Not established** |

An extremal-area formula in a holographic theory requires a boundary-state dictionary, saddles and boundary conditions. No Ryu–Takayanagi theorem follows from the local deficit calculation alone.

## 5. What a microscopic replica calculation actually needs

**[P]** For any finite density matrix,

$$
Z_n=\operatorname{Tr}\rho^n
=\operatorname{Tr}_{\mathcal H^{\otimes n}}(\rho^{\otimes n}V_{\rm cycle}). \tag{6}
$$

The second expression uses a cyclic permutation contraction. Preparing a reduced density matrix additionally requires a subsystem/algebra, a state, adjoints, a positive inner product and a partial trace or suitable algebraic replacement. Tensor products of $n$ identical resources alone are not the replica gluing.

Indeed a spectral point has $F(T^{\otimes n})=F(T)^n$. If one simply declares $I(n)=-\log F(T^{\otimes n})$, then $I(n)=nI(1)$ and (1) gives zero. Nonzero replica entropy resides in the cyclic contraction and the state-dependent weights, not in tensor-product multiplicativity by itself.

**[N]** For the independently chosen probabilities $p=(0.57,0.28,0.15)$, the direct entropy is 0.9614061703 nats and the finite-difference replica entropy agrees within $7.7\times10^{-13}$. Moreover

$$
\left.\partial_n^2\log Z_n\right|_1=\operatorname{Var}_\rho(-\log\rho)=0.2493887391,
$$

reproduced to $2\times10^{-6}$. This checks the microscopic replica identity, with no geometry fitted to it.

### A spectral-data obstruction

**[P]** Any two bipartite pure tensors with the same nonzero Schmidt rank are interconvertible by invertible local linear maps. A monotone for unrestricted local linear restriction must therefore have identical value on them. Yet the corresponding normalized state's entropy depends on the Schmidt probabilities. The state above and the uniform rank-three state have entropies 0.9614061703 and $\log3=1.0986122887$, respectively, while all such spectral evaluations agree within their common filtering orbit.

Therefore no function of these filtering-invariant bipartite spectral data alone can equal the von Neumann entropy for all normalized pure states. The objection applies to the existing resource preorder, not to all quantum spectral invariants. Including normalization, success probabilities, state-sensitive operations or a different preorder can evade it by adding information. A universal area/entropy dictionary must explain precisely where that information enters.

### Why direct sums are not yet partition functions

**[P,I]** If $P=a\log F$, direct-sum addition gives

$$
P(T\oplus U)=a\log\big(e^{P(T)/a}+e^{P(U)/a}\big).
$$

This is a log-sum-exp identity. A thermal partition function instead requires a specified Hamiltonian, state-counting measure, temperature and dimensionless exponent $\beta E$. Formally choosing $E=-P$ and $\beta=1/a$ supplies none of those independently, and reverses the energy sign relative to a positive resource cost. Direct-sum sectors do not acquire Born probabilities merely from semiring addition. The WP3 free-energy language is therefore an algebraic analogy unless a statistical ensemble is independently derived.

## 6. Other possible action–entropy bridges

**[P]** For faithful finite states $\rho,\sigma$, with $K_\sigma=-\log\sigma$,

$$
D(\rho\|\sigma)=\Delta\langle K_\sigma\rangle-\Delta S\ge0.
$$

Its first variation at $\sigma$ is zero; its Hessian is the Bogoliubov–Kubo–Mori metric. For a perturbation $X=X^\dagger$, $\operatorname{Tr}X=0$,

$$
g_\sigma(X,X)=\int_0^\infty\operatorname{Tr}\left[X(\sigma+s)^{-1}X(\sigma+s)^{-1}\right]ds.
$$

This is one quantum Fisher metric, not an identification of every quantum Fisher definition. `A/foundational_checks.py` verifies the noncommuting finite example and the quadratic limit. Neither positivity nor its Hessian contains Newton's constant or a spacetime metric without an extra dictionary.

**[L]** [Lashkari–Van Raamsdonk](https://arxiv.org/pdf/1508.00897), §§1–3, identify this relative-entropy quadratic form for vacuum ball regions in a holographic CFT with gravitational canonical energy in the corresponding AdS region. The result assumes a holographic state/geometry and entropy dictionary, appropriate perturbations and gravitational identities. It is a model of a meaningful consistency test, not a consequence for an arbitrary algebra–state pair.

**[L]** [Iyer–Wald](https://arxiv.org/pdf/gr-qc/9403028), Theorem 6.1, relates Noether-charge entropy and the first law for a diffeomorphism-invariant theory around an asymptotically flat stationary solution with bifurcate Killing horizon, including perturbations satisfying the linearized field equations. The Lagrangian and geometric horizon structure are inputs. For Einstein gravity the entropy reduces to area over (4G); other Lagrangians generally change it.

**[PS,C]** Integrating out microscopic fields is another route. For a Gaussian bosonic fluctuation operator $L_g$, a specified Euclidean integral gives $I_{\rm eff}[g]=I_{\rm bare}[g]+\tfrac12\operatorname{Tr}\log L_g$, with a regulator and counterterms. Its heat expansion can induce curvature terms. Replicating the *same* regulated integral then relates its conical response to matter entropy and renormalization of gravitational couplings. This is a genuine common origin when the microscopic measure and geometry dictionary are supplied. Here neither is derived from $\mathfrak Q$. One must also match species dependence, gauge/edge contributions, boundary conditions and $G\$'s renormalization. Choosing an action after fitting an entropy is not an independent test.

In continuum type-III local algebras there is generally no local trace-class density matrix or finite raw von Neumann entropy. Relative entropy is the safer intrinsic quantity; cutoff entropies, split inclusions and generalized entropy require a regulator and a consistent subtraction prescription. The finite examples do not resolve this continuum issue.

## 7. Which arrows are established?

| Arrow | Logical status |
|---|---|
| Positive state on an algebra → representation | GNS construction; operational interpretation still needed |
| Standard algebra–vector pair → modular automorphisms | Mathematical theorem; physical time uncalibrated |
| Selected half-sided inclusions → abstract positive translation generator | Theorem with non-generic inclusion assumptions |
| Compatible modular configurations → larger spacetime symmetry group | Conditional reconstruction; local-net existence/nontriviality adds conditions |
| Arbitrary dependency poset → Lorentzian manifold | No theorem here; causal reconstruction theorems assume suitable manifolds |
| Existing tensor prices → four-dimensional curvature valuation | Not derived; classical lengths/geometry currently supplied |
| Euclidean simplicial geometry → alternating curvature action | Proved identity; choice as physical action assumed |
| Selected curvature action + specified cone continuation → geometric entropy | Proved and tested |
| Microscopic state → its replica and relative entropies | Quantum identities, with continuum qualifications |
| Microscopic replicas → the selected geometric effective action | Open for the proposed relational foundation |
| Geometric entropy = independent microscopic entropy | Open; filtering-invariant data alone are insufficient |

There is consequently no completed closed derivation from the proposed quantum relational structure to Einstein dynamics. This conclusion is stronger than a vague appeal to “emergence”: the missing arrows are specific and testable.

## 8. Answers to Q1–Q7

**Q1. Strongest surviving fundamental structure?** An operational algebra–state–transformation system with a selected family of accessible subalgebras, relations and a state-sensitive composition theory. It is more informative than a Hamiltonian spectrum, tensor network or rewrite graph. Its modular incidence is currently an assumption, not a derived ontology.

**Q2. A common principle for positivity, modular order and time?** Not established. Half-sided order plus standard modular data derives an abstract positive generator. Complete passivity classifies equilibrium relative to a given dynamics but does not derive that order. Modular stability unifies some requirements inside already structured nets, with the spectrum cone determined up to time orientation. Physical clock calibration is still independent.

**Q3. Symmetries without a primitive spatial manifold?** Yes, conditionally: compatible abstract modular configurations can reconstruct Lie-group representations without starting with point coordinates. One inclusion gives only an affine group; stronger standardness/intersection data give larger groups. This does not establish arbitrary-state emergence, select $3+1$ dimensions, guarantee nontrivial local intersections, or derive a curved metric and dynamics. The detailed Kähler–Wiesbrock primary hypothesis list remains an explicitly unresolved source-verification item.

**Q4. Natural higher quantum spectral curvature valuations?** Not yet. The classical $V_2$ identity and graded product law are established. A quantum realization retaining appropriate restriction monotonicity, direct-sum semantics and composition is missing. The restricted degree-one no-go leaves generalized constructions open.

**Q5. Does replica give a meaningful connection?** Yes: with the Euclidean sign, $1/(8\pi G)$ Regge normalization and specified cone continuation, it exactly produces $L/(4G)$ or $A/(4G)$. This is a controlled action–entropy bridge, with a clear distinction between off-shell covers and smooth-cover quotients. It does not by itself identify an entropy of matter.

**Q6. Are the two gravity routes independently derived from one theory?** No. Their conditional agreement is established at the geometric replica level, and known holographic/effective-action examples show what a stronger bridge could look like. No microscopic relational model in this repository supplies both routes with a common derived $G$, regulator and state dictionary.

**Q7. Indispensable principles versus model limitations?** Within the selected route, operational accessibility, nontrivial continuum modular structure, compatibility, physical calibration and an action–state dictionary cannot currently be omitted. Universality must be imposed or derived from extra dynamics. These are route-dependent requirements, not universal axioms for every possible theory. Bounded microscopic in-degree, a finite search cutoff, special braid revivals, velocity matching and one failed lattice algebra configuration are model limitations or insufficient diagnostics, not universal no-go theorems.

## 9. WP5 recommendations after completion of this investigation

1. **One common microscopic test.** Specify a state, observable algebras, allowed operations and a replica contraction before choosing geometry. Derive modular generators and an effective action from the same data. Acceptance criterion: compare entropy variations or relative entropy with geometric variations using a single independently calibrated coupling, over more than one state. A failed comparison is an informative result.

2. **Multiple modular configurations with controlled limits.** Use a continuum model with known wedge data as a benchmark, then test a regulator on a declared domain of states/observables. Require cross-relations, positive generators, nontrivial intersections and a quantitative convergence statement. A fitted coefficient near one with a persistent norm residual is insufficient. Obtain and audit the full Kähler–Wiesbrock theorem before implementing its finite algebra configuration.

3. **A precise graded resource proposal.** Choose whether independent composition corresponds to Cartesian product, another body operation or a genuinely non-geometric object. Test normalization, monotonicity and direct-sum behavior before interpreting the degree-two coefficient as gravity. If no such structure survives, retain spectral reconstruction as a geometric encoding and stop calling the $V_2$ term a derived quantum spectral action.

4. **Physical universality tests.** Use inequivalent clock spectra with covariant readout, matched full matter-energy distributions, and calibrated relative rates. Seek a Ward identity or symmetry that forces the same coupling across sectors. Do not use computational scheduling delays as the observable.

5. **Keep the rewriting model diagnostic.** An operational coarse-graining map with independent physical justification is needed before further dimension fits. The current evidence does not motivate a large rule sweep. A non-manifold control can reproduce one dimensional estimator, so multiple independent diagnostics and finite-size control are essential.

## 10. Deliverables and reproducibility

The five reports are `WP4A_quantum_relational_foundations.md`, `WP4B_emergent_locality_time_spacetime.md`, `WP4C_spectral_invariants_geometric_gravity.md`, `WP4D_modular_thermodynamic_gravity.md`, and this report. New code, JSON outputs, source-verification ledger, research log and regression tests are under `research-history/experiments/04-locality/`. See its README for exact commands.

Completing WP4 means completing these investigations, proofs, audits and qualified conclusions. It does not mean solving the open quantum spectral extension, deriving Einstein gravity, or silently treating inaccessible primary sources as verified.
