# WP5A — Generalized einselection and pointer algebras

Research continuation, 27 November 2026. **Conclusion:** quantum dynamics can select noncommutative observable algebras without specifying a spatial tensor decomposition. This is a conditional construction from supplied dynamics, not a derivation of the dynamics or operational accessibility. Generic mixing can select only scalars. Preservation of an algebra with internal evolution is a better candidate than pointwise fixedness alone.

Throughout WP5: **[L]** established literature, with primary statements checked where the ledger says so; **[T]** theorem statement independently checked against its source, not a claim to have re-proved its entire external proof; **[P]** proof supplied here, without historical novelty asserted; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture; **[I]** interpretation; **[A]** explicit input. Source-access limitations are in [the ledger](../05-algebra-selection/LITERATURE_VERIFICATION.md). All logarithms are natural.

## A1. Starting data and inherited corrections

**[A]** Start with a unital observable algebra, a positive normalized state and specified admissible completely positive transformations. In finite examples these are matrices on one Hilbert space; an algorithm can receive their full matrices without a list of microscopic sites. Composition and a semigroup parameter already encode operational and temporal structure. A Stinespring representation explains how a channel can be realized with an environment, but its existence does not select a physically preferred environment.

WP4's bounded-generator, filtering and clock-coupling obstructions remain in force. Computational dependencies are not automatically signalling; globally conjugating a known tensor decomposition is a covariance control; positive modular operators do not imply positive physical modular generators. No rewriting or XXZ sweep is needed for WP5.

**[L]** Zurek's predictability sieve ranks initial states by persistence under a specified interaction over a specified time window. His exact pointer criterion and entropy-based generalization appear in [§IV and §V.C](https://arxiv.org/pdf/quant-ph/0105127). The system, environment and interaction are inputs. Extending the selected objects from states to algebras preserves this useful stability idea but does not remove those inputs by terminology.

## A2. When fixed observables form an ordinary algebra

Write $T=\Phi^\dagger$, so $T$ is unital and completely positive, and suppose a **faithful invariant state** $\omega$ satisfies $\omega T=\omega$.

**[P: faithful fixed-point theorem, standard result independently proved].** For $x=T(x)$, Schwarz positivity gives
$$
D_x=T(x^*x)-T(x)^*T(x)\ge0.
$$
Invariance gives $\omega(D_x)=0$; faithfulness implies $D_x=0$. Apply the same argument to $xx^*$. Thus $x$ belongs to the multiplicative domain:
$$
T(xy)=T(x)T(y),\qquad T(yx)=T(y)T(x)
$$
for every $y$. These equalities follow by writing the Schwarz defect through a Stinespring isometry and using that its positive quadratic form vanishes. If $x,y$ are fixed, their product is fixed. Fixed points are adjoint closed and contain the identity, hence form a C*-algebra; for a normal map on a von Neumann algebra they are also ultraweakly closed.

For a finite-dimensional continuous semigroup $T_t=e^{t\mathcal L^\dagger}$, its common fixed algebra equals $\ker\mathcal L^\dagger$. The proof applies to each $t$. A shared faithful stationary state is a sufficient hypothesis, not a necessary condition for every individual channel to have algebraic fixed points.

**[T]** [Carbone–Jenčová, §2, Proposition 1](https://arxiv.org/pdf/1905.00857) gives the fixed-point/commutant characterization when the fixed space is an algebra, and explicitly discusses the faithful-invariant-state case. The paper separately defines the multiplicative domain and its iterated intersection. Its infinite-dimensional atomicity results have further hypotheses; they are not assertions about arbitrary type-III QFT nets.

**[P: failure without faithfulness].** On $M_3$, consider
$$
T(x)=\operatorname{diag}\!\left(x_{00},x_{11},\frac{x_{00}+x_{11}}2\right).
$$
Schrödinger Kraus operators are
$$
|0\rangle\langle0|,\quad |1\rangle\langle1|,\quad
|0\rangle\langle2|/\sqrt2,\quad |1\rangle\langle2|/\sqrt2.
$$
Their $K_j^*K_j$ sum to $I$, so $T$ is UCP and idempotent. Its fixed space consists of $\operatorname{diag}(a,b,(a+b)/2)$. The fixed $D=\operatorname{diag}(1,-1,0)$ has $D^2=\operatorname{diag}(1,1,0)$, which is not fixed: $T(D^2)=I$. Every stationary state has zero transient population on $|2\rangle$, so none is faithful. The range can acquire the projected product $x\circ y=T(xy)$; that is not the original observable multiplication. **[N]** The product fixedness error is exactly 1.

## A3. Seven notions that must remain separate

| Object | Definition or condition | What it does not imply |
|---|---|---|
| Fixed observable | $T_t(x)=x$ | Ability to prepare or measure it |
| Conserved expectation | $\operatorname{Tr}\rho_t x$ constant | Fixedness unless quantified over all input states |
| Multiplicative domain | Both Schwarz defects vanish | Fixedness or persistence under later iterates |
| Decoherence-free algebra | $\bigcap_{t\ge0}\mathrm{MD}(T_t)$, with reversible action in the regime used | Every observable is time independent |
| Noiseless subsystem | Matrix factor whose information noise preserves, possibly in a rotating frame | A spatial location |
| Correctable algebra | A common recovery restores its observables on a declared code support | Stability without recovery, or unique code support |
| Metastable sector | Small operational error between relaxation scales | Exact product closure or asymptotic conservation |

A Hamiltonian automorphism has the whole algebra in its multiplicative domain, but its fixed algebra is only the Hamiltonian commutant. Pointwise stability can discard genuine quantum dynamics.

**[T]** For finite code projection $P$, [Bény–Kempf–Kribs, Theorem 2](https://arxiv.org/pdf/quant-ph/0608071) states that $\mathcal B\subset B(P\mathcal H)$ is correctable for Kraus errors $E_a$ precisely when
$$
[PE_a^*E_bP,x]=0\quad\text{for all }x\in\mathcal B,a,b.
$$
The code support, channel and admissibility of recovery matter. The theorem permits classical and quantum sectors; it does not choose an optimal code without a task or resource constraint.

## A4. What is actually selected

**[P, finite algebra structure].** Once an ordinary finite C*-subalgebra $\mathcal B\subset M_d$ is determined, its central minimal projections and irreducible representations yield
$$
\mathcal H\simeq\bigoplus_\alpha(\mathbb C^{l_\alpha}\otimes\mathbb C^{r_\alpha}),
\qquad
\mathcal B\simeq\bigoplus_\alpha(M_{l_\alpha}\otimes I_{r_\alpha}).
$$
The centre is $\bigoplus_\alpha\mathbb C P_\alpha$. The $l_\alpha$ factors carry protected information; the $r_\alpha$ factors are multiplicity/gauge degrees invisible to $\mathcal B$. This decomposition is unique up to block permutations and unitary equivalence, not a preferred basis or a further decomposition into spatial sites.

For Hermitian Lindblad jumps $J_a$ without a Hamiltonian,
$$
-\operatorname{Tr}x^*\mathcal L^\dagger(x)
=\frac12\sum_a\|[J_a,x]\|_2^2.
$$
Therefore the kernel is exactly $\{J_a\}'$. This is a selection algorithm using only global matrices. The trace state is faithful and stationary. A Hamiltonian in this commutant preserves the algebra while generating internal dynamics.

**[P]** For three spin-$\tfrac12$ representations and collective $J_x,J_y,J_z$,
$$
\mathcal H\simeq \mathbb C^4\oplus(\mathbb C^2_L\otimes\mathbb C^2_R),
\qquad
\{J_x,J_y,J_z\}'\simeq\mathbb C I_4\oplus(M_2\otimes I_2).
$$
Angular-momentum addition gives one spin-$\tfrac32$ irreducible representation and two spin-$\tfrac12$ copies. Schur's lemma gives this commutant. A classical spin-sector label coexists with a logical qubit. WP5G uses this same model for records, dynamics, state, replicas and fluctuations.

A global Hermitian noise matrix with multiplicities $2,3,1$ instead selects $M_2\oplus M_3\oplus\mathbb C$, dimension $14$. Its degeneracies are inputs. This demonstrates non-spatial block selection, not spontaneous or robust production of degeneracy.

## A5. Genericity and symmetry obstructions

**[P]** Two independent Haar unitaries have scalar joint commutant almost surely. The first has simple spectrum almost surely; a commuting operator is diagonal in that basis. The second has all entries nonzero almost surely, forcing all those diagonal entries equal. Their random-unitary mixture therefore has scalar fixed algebra. This concerns this ensemble, not every physically structured interaction.

**[P]** A single-subalgebra selection rule covariant under every unitary cannot select a nontrivial proper subalgebra from fully unitary-invariant data such as the trace state and depolarizing channel. Any non-scalar invariant subalgebra contains a nonzero traceless component; the span of its unitary orbit is the full traceless matrix space, hence the algebra is $M_d$. Scalars and the full algebra remain possible. Returning *all* subalgebras evades this single-output result but supplies no distinguished local network.

**[I]** Exact protected degeneracies are fragile under unrestricted perturbations. Weak logical depolarization converts exact protection into metastability; a primitive channel erases it at infinite time. A physical stability claim must specify perturbations and observation times.

## A6. Approximation and hierarchy

For a declared observable set and norm measure both stability and closure:
$$
\epsilon_{\rm stab}(\mathcal V,t)=
\sup_{\substack{x\in\mathcal V\\\|x\|\le1}}\|T_t(x)-x\|,
\quad
\epsilon_\times(\mathcal V)=
\sup_{\substack{x,y\in\mathcal V\\\|x\|,\|y\|\le1}}
\operatorname{dist}(xy,\mathcal V).
$$
For evolving sectors replace $x$ by a justified internal automorphism $\alpha_t(x)$. Operator norm bounds worst-case observable error; dual trace norm and ancilla-stable diamond norm control channels. State-weighted $L^2(\omega)$ may hide errors on low-weight states. Our numerical closure values are maxima on an orthonormal **basis**, not the full unit-ball suprema. Exact examples have accompanying proofs.

**[P: slow does not mean algebraic].** With $A=\operatorname{diag}(0,1,2)$ and $\mathcal L^\dagger=-[A,[A,\cdot]]/2$, matrix units decay at $(a_i-a_j)^2/2$. A cutoff at $0.5$ keeps $E_{01},E_{12}$, but excludes $E_{01}E_{12}=E_{02}$, whose rate is 2. Product leakage is 1.

**[P,N: restricted successful example].** On a hidden $2\times2$ decomposition take
$$
\mathcal L^\dagger=(E_R-I)+\varepsilon(E_L-I),\qquad \varepsilon=0.01,
$$
where $E_R$ depolarizes the right factor and $E_L$ the left. Rates are $0$, $0.01$ (three modes), $1$ (three), and $1.01$ (nine). The slow four-dimensional space is exactly $M_2\otimes I$, although the true fixed algebra is scalar. At $t=5$, logical retention is $0.951229$, fast retention $0.006738$. Weak generic Hamiltonian perturbations move this space and introduce measured product leakage; the JSON records the dependence.

**[L]** [Macieszczak et al.](https://arxiv.org/pdf/1512.05801), main text and perturbative supplement, derive metastable reductions from separated generator scales and analyze disjoint states, noiseless subsystems and decoherence-free subspaces. This does not turn every eigenvalue cutoff into an algebra, especially for nonnormal generators with Jordan blocks or large spectral-projector norms.

An operational hierarchy requires tolerances, time windows, recovery/control capabilities and perturbation classes fixed before selecting feasible algebras. Exact intersections obey
$$
\operatorname{Fix}(\mathcal T_1\cup\mathcal T_2)=
\operatorname{Fix}(\mathcal T_1)\cap\operatorname{Fix}(\mathcal T_2)
$$
when a common faithful state makes them algebras. Approximate scale-dependent sectors need not be nested. No arbitrary weighted geometry objective is introduced.

## A7. What “without a split” means here

| Model | Selected algebra | Background-independence level |
|---|---|---|
| Random global channels | Scalars in tested cases | Global input, negative control; no locality |
| Known $2\times3$ noiseless model | $M_2\otimes I_3$ | Level 1: prescribed split |
| Conjugated two-qubit dephasing | Commutative dimension 4 | Level 1/2: hidden encoding |
| Collective three-spin noise | $\mathbb C\oplus M_2$ | Level 2: representation encoded in interactions |
| Global degenerate Hermitian jump | $M_2\oplus M_3\oplus\mathbb C$ | Limited level 3: global interaction, supplied degeneracy |
| Competing $X,Z$ decoherence | Scalars | Level 1 negative control |
| Weakly broken noiseless model | Metastable $M_2$ | Level 1/2 |
| Three-qubit error correction | Recoverable $M_2$ | Level 1: code and errors supplied |
| Chain versus complete interactions | Different short-time signalling orders | Level 1: known operational factors |

**[N]** Algebras were reconstructed from full channel/generator matrices using null spaces, then checked for products, adjoints, commutation and centre. Conjugation projector errors are below $10^{-13}$. This validates covariance, not spontaneous emergence. Data and seed are in [algebra_selection.json](../05-algebra-selection/results/algebra_selection.json).

**[T,I]** [Zanardi–Lidar–Lloyd, axioms and Proposition 1](https://arxiv.org/pdf/quant-ph/0308043) obtain tensor structure from accessible commuting complete observable algebras. Accessibility is an input. [Giacomini–Castro-Ruiz–Brukner](https://arxiv.org/pdf/1712.07207), §I.A, transform states, observables and dynamics consistently between quantum frames; these transformations do not choose the first accessible controls.

## A8. Result

Generalized einselection is a useful effective selection mechanism derived from specified dynamics. It is insufficient as a standalone foundation for physical subsystems, locality or spacetime. The strongest surviving version selects **recoverable algebras with internal dynamics**, treating classical record formation as a separate compatible property of their centre. The decisive modular obstruction is proved in WP5C.

