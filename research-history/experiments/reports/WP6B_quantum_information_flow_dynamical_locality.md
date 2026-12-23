# WP6B — Quantum information flow and dynamical locality

28 November 2026. **Constructive result:** a specified repeated-interaction process selects consistent nested and overlapping output algebras by observation windows. They remain quantum and operationally measurable while their correlated reference state admits no preserving expectation onto those factors. This avoids the equilibrium-projection mechanism, but finite common standardness still fails. Infinite shifts and minimal dilations do not by themselves cure that failure.

Labels follow WP6A. Calculations: [information_flow.py](../06-information-flow/information_flow.py), [data](../06-information-flow/results/information_flow.json). The principal decision is to retain **resource-qualified information access**, while rejecting unrestricted algebraic closure of temporal generators as a sufficient locality principle.

## B1. Endomorphisms are not generic channels

An $E_0$-semigroup is a suitably strongly continuous semigroup of normal unital *-endomorphisms, conventionally on $B(\mathcal H)$. Multiplication and adjoints are preserved:
$$
\alpha_s(xy)=\alpha_s(x)\alpha_s(y),\qquad \alpha_s(1)=1.
$$
A proper range describes loss of access to part of an enlarged algebra, while preserving the algebraic information in the embedded copy. A dissipative UCP map generally contracts distinguishability and fails multiplicativity. Its image need not be an algebra.

A proper unital endomorphism of $M_d$ into itself is impossible: its kernel is an ideal, so simplicity makes it injective, and dimension then makes it onto. Nontrivial one-sided ranges need an infinite algebra or a change of system. A semigroup parameter supplies an ordering; its interpretation as physical time, length or proper time is additional.

## B2. What the main frameworks assume

| Framework | Mathematical contribution | Structure supplied before reconstruction |
|---|---|---|
| CP semigroup | Consistent irreversible channel evolution | Algebra, forward parameter, generator and permitted preparations |
| Minimal endomorphic dilation | A larger multiplicative evolution whose compression reproduces the CP process | Original system, compression, state/noise representation and minimality criterion |
| Arveson product system | Intertwiner spaces $E_t=\{V:\alpha_t(x)V=Vx\}$, with associative multiplication $E_sE_t\to E_{s+t}$ | Time addition and endomorphism semigroup; its index counts noise multiplicity, not spatial dimension |
| Unitary dilation | Enlarged unitary process realizes reduced channels | A dilation equivalence class; no preferred physical environment follows |
| Quantum stochastic/input-output theory | Adapted noise, output processes, measurement filters | Past/future Fock factorization, noise state and clock |
| Repeated interactions | Explicit collision realization and scaling limit | Memory, ordered fresh probes, interaction and access to outputs |
| Quantum Markov process | Transition/recovery consistency | Interfaces and a causal/temporal indexing structure |
| Quantum causal histories | CP maps on event algebras with consistency conditions | Causal set and independent composition already present |
| Intervention-based causal models | Infer influence from changes under allowed operations | Laboratories, input/output types, intervention independence and model-class assumptions |
| Borchers triple | Wedge algebra, translation representation, invariant standard vector | Positive-energy translations and wedge-semigroup incidence |
| Algebraic scattering | Relate asymptotic particle dynamics and local/wedge observables | Vacuum, spectrum, localization and asymptotic assumptions |

**[L,T]** [Arveson, Corollary 4.21](https://arxiv.org/pdf/funct-an/9705006) proves that bounded-generator unital CP semigroups on $B(H)$, excluding automorphism semigroups, have minimal dilations cocycle conjugate to positive-index CAR/CCR flows. This does not classify arbitrary unbounded generators or general von Neumann algebras. Bhat's dilation theorem is identified there; the original Bhat PDF returned 403 and its complete proof was not independently audited here.

**[T]** [Attal–Pautrat, Theorems 13 and 16](https://arxiv.org/pdf/math-ph/0311002) specify blockwise scaling, bounded coefficients, a common Fock embedding and convergence conditions for repeated interactions. The bath's temporal factorization is part of the construction. The explicit reduced-channel limit below is independently derived and is narrower than their full stochastic theorem.

**[L]** [Hawkins–Markopoulou–Sahlmann](https://arxiv.org/pdf/hep-th/0302111), definition of quantum causal history, begins with a locally finite causal order. [Costa–Shrapnel](https://arxiv.org/pdf/1512.07106), operational setup and quantum causal models, begins with typed interventions. Neither supplies a theorem that an unlabelled global channel determines spacetime. These are useful consistency frameworks after their inputs are justified.

## B3. Explicit output-window construction

**[A]** Supply a qubit memory $S$, fresh qubit probes $Q_1,Q_2,\ldots$, an ordered interaction schedule and readout/coherent-storage access to probes after they leave. Each collision is
$$
U_j(\theta)=\exp[-i\theta(\sigma_+^S\sigma_-^{Q_j}
+\sigma_-^S\sigma_+^{Q_j})],\qquad
W_T=U_T\cdots U_1.
$$
The operational resource is the set of output registers an observer can retain and jointly control, not a spatial coordinate.

For a finite output window $I\subset\{1,\ldots,T\}$ define
$$
\mathcal A_I=W_T^*
\big(B(\mathcal H_{Q_I})\otimes I_{\rm remaining}\big)W_T.
$$
**[P]** These are exact ordinary matrix algebras. Later collisions commute with observables on already emitted probes, so the pullback of an old output does not change when $T$ increases. They form a consistent history family. Unitary conjugation preserves
$$
I\subset J\Rightarrow\mathcal A_I\subset\mathcal A_J,\quad
\mathcal A_I\cap\mathcal A_J=\mathcal A_{I\cap J},
\quad
\mathcal A_I\vee\mathcal A_J=\mathcal A_{I\cup J}.
$$
For disjoint windows the algebras commute; overlapping windows share their common output algebra. Products are physically available because coherent access to the retained registers is explicitly permitted. If only a restricted readout is permitted, its accessible effects can be merely an operator system and the full matrix algebra must not be asserted.

Thus the model derives relationships from its transmission process and declared capabilities. It does not derive the probe interfaces, their independent composition or the ordering. A global conjugation of every matrix and control leaves the relationships unchanged; this is representation covariance.

## B4. Correlations prevent the relevant preserving expectation

At three collisions use $\theta=0.43$,
$$
\rho_S=\begin{pmatrix}0.5&0.2\\0.2&0.5\end{pmatrix},\qquad
\rho_{Q_j}=\operatorname{diag}(0.9,0.1).
$$
The total input and output states are faithful. In the output representation, compare each retained factor $A$ with its complement $B$.

**[P]** Every conditional expectation from $B(H_A\otimes H_B)$ onto $B(H_A)\otimes I_B$ has the form
$E_\tau(a\otimes b)=a\,\tau(b)\otimes I_B$.
Indeed bimodularity makes $E_\tau(I\otimes b)$ commute with every $a\otimes I$, so it is scalar in that factor. Positivity and unitality make $\tau$ a state. Preservation of $\rho_{AB}$ forces $\rho_{AB}=\rho_A\otimes\tau_B$, and taking its marginal forces $\tau_B=\rho_B$.

**[N]** The product-state differences below therefore certify the absence of **any** preserving expectation, rather than merely failure of one arbitrarily chosen map:

| Outputs retained | Algebra dimension | $\|\rho_{AB}-\rho_A\otimes\rho_B\|_1$ | Mutual information |
|---:|---:|---:|---:|
| 1 | 4 | 0.351308 | 0.123763 |
| 2 | 16 | 0.452789 | 0.195555 |
| 3 | 64 | 0.505799 | 0.234794 |

These norm errors are not asserted to be the optimal nonzero error over all $\tau$. They are a decisive test of exact preservation because a preserving $\tau$ would be fixed by the marginal.

The two tested disjoint pulled-back output observables commute to $7.1\times10^{-16}$. They need not have independent statistics. Their cyclic ranks in the faithful ambient GNS space are $4,16,64$ of $256$: avoiding the expectation hypothesis has **not** produced common standardness.

## B5. Transmission, retention and a controlled reduced limit

With vacuum probes and initial excited memory, the one-excitation amplitudes are
$$
a_S(T)=\cos^T\theta,\qquad
a_j(T)=-i\sin\theta\,\cos^{j-1}\theta.
$$
Their squared magnitudes sum to one. **[P]** This follows by induction: each step transfers a fraction $\sin^2\theta$ of the remaining memory population. The finite matrix evolution agrees to $1.2\times10^{-16}$.

A quantum input superposition is transmitted coherently into memory plus emitted probes. Joint reversal of $W_T$ recovers it; no assertion gives two disjoint outputs separate perfect decoders. The reduced memory channel is amplitude damping with survival $\eta=\cos^2\theta$, and it has a nonzero Schwarz defect for $0<\eta<1$. It is not an endomorphism.

Choose $\theta=\sqrt{\gamma h}$ and $T=\lfloor t/h\rfloor$. Then
$$
\cos^{2T}\sqrt{\gamma h}\longrightarrow e^{-\gamma t},
\qquad
\cos^T\sqrt{\gamma h}\longrightarrow e^{-\gamma t/2}.
$$
The logarithm expansion proves convergence of the finite-dimensional reduced superoperator to the amplitude-damping semigroup. At $\gamma=0.7,t=1$, population errors for $T=20,40,80,160$ are
$0.00204264,0.00101757,0.000507857,0.000253697$.
This is a controlled open-system continuum, not a relativistic spacetime continuum. Its clock scale and forward probe stream were supplied.

## B6. Why unrestricted history closure is rejected

Suppose instead one takes $\operatorname{alg}\{U^{-j}X_0U^j,U^{-j}Z_0U^j:0\le j<T\}$ without resource restrictions. The three-qubit controls give:

| Dynamics | One history time | Two times | Three times |
|---|---:|---:|---:|
| Prescribed cyclic shift | 4 | 16 | 64 |
| Generic global unitary, fixed seed | 4 | 64 | 64 |
| Onsite rotation | 4 | 4 | 4 |

**[N]** Closure is checked below $3\times10^{-16}$; the scrambled two-time shift projector agrees below $1.4\times10^{-15}$. These finite controls distinguish propagation structure from generic controllability.

Algebraic generation permits arbitrary products and arbitrary amplification of small coefficients. It does not price long protocols, measurement backaction, preparation probability or precision. Temporal observables at different times are not automatically jointly implementable as nondisturbing measurements. The generic example therefore fails the locality gate. A restricted linear span also fails unless its algebraic closure and operational interpretation are checked separately.

## B7. Infinite one-sided flow: explicit but insufficient

**[P]** On the one-sided quasilocal tensor algebra $\bigotimes_{j\ge0}M_2$, the shift $\alpha(x)=I\otimes x$ is a proper unital endomorphism. In the tracial product-state GNS representation it has a normal expectation onto the tail, obtained by averaging the first site. The state is faithful and invariant. But a first-site traceless excitation is orthogonal to the tail orbit of $\Omega$, so the tail is not cyclic. The infinite dimension does not evade WP6A.

A continuous CCR flow on $\Gamma(L^2(\mathbb R_+;\mathbb C^r))$ similarly uses
$$
\Gamma(L^2(\mathbb R_+))
\simeq\Gamma(L^2[0,s))\otimes\Gamma(L^2[s,\infty)),
\qquad \alpha_s(X)=I_{\rm past}\otimes X_{\rm shifted}.
$$
Its vacuum is a product across that split; the future algebra acting on it cannot create past excitations. On the full type-I algebra that vacuum is not separating either. The noise multiplicity $r$ is not a Lorentzian dimension.

These are explicit one-sided processes, with positive-norm quantum information and proper ranges, but no independent modular half-sidedness. A minimal dilation cannot be promoted to a physical spacetime by renaming its noise parameter.

## B8. Decision

Retain output-window algebras as an explicit conditional solution to M2–M3: quantum information can be identifiable through transmission without vacuum-preserving equilibrium projection. Reject exact history closure, generic mixing, and bare endomorphic shifts as sufficient locality laws. The WP5 collective-noise model remains a preservation-only negative control, using its saved results rather than rerunning it.

The missing principle must constrain the **physically admissible interfaces and histories**, with robust resource bounds, while explaining a continuum incidence structure. Neither a preferred environment nor relativistic time follows from a dilation theorem alone.
