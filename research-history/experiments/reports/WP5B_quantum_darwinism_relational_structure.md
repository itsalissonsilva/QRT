# WP5B — Quantum Darwinism, recoverability and relational structure

27 November 2026. **Finding:** stable quantum information and redundantly accessible classical records can coexist. Their relationships can be calculated from operational channels without assigning spatial coordinates. The channels, interventions and independence conditions still require justification; none of the tested information criteria determines a spatial metric or selects a relativistic local net.

Labels are defined in WP5A. New calculations: [records_recovery.py](../05-algebra-selection/records_recovery.py), [algebra_selection.py](../05-algebra-selection/algebra_selection.py), and the common model in WP5G. Entropies use nats.

## B1. Accessibility is a task with permitted operations

**[A,I]** A candidate record is a finite commutative algebra $\mathcal Z=\operatorname{span}\{P_i\}$, accompanied by independently permitted readout channels $\mathcal E_k$. A record is accessible to channel $k$ when a measurement on its output distinguishes the sector label with declared error. Repetition is meaningful only when outputs can be independently accessed, jointly implemented and read without disturbing the relevant record. This can be formulated using channel interfaces instead of primitive environmental tensor factors, but the interfaces and their compatibility remain operational inputs.

An operational redundancy count at tolerance $\delta$ is the largest number of jointly realizable output interfaces each admitting a decoder with worst-case label error at most $\delta$. This count is conditional on the permitted interface family. Counting arbitrary mathematical copies of the same readout is not physical redundancy.

For a stable algebra with centre $\mathcal Z$, the instrument
$$
\mathcal J(\rho)=\sum_i P_i\rho P_i\otimes |i\rangle\langle i|_{R_1}
\otimes\cdots\otimes |i\rangle\langle i|_{R_m}
$$
records the centre without changing expectations of any $x$ commuting with all $P_i$. In particular it preserves the selected block algebra. **[P]** Summing its output effects gives $I$, so it is trace preserving, and its block Kraus representation is CP. Its Heisenberg marginal sends $x$ to $\sum_iP_ixP_i=x$. The record devices and interaction realizing $\mathcal J$ are additional transformations; fixedness alone does not make them available.

## B2. Branching states and accessible classical information

**[P]** In a branching pure state
$$
|\Psi\rangle=\sum_i c_i|i\rangle\bigotimes_k|e_i^{(k)}\rangle,
$$
tracing an unobserved complement multiplies the $i,j$ coherence by
$\prod_{k\notin F}\langle e_j^{(k)}|e_i^{(k)}\rangle$.
A classical-quantum mixture is obtained exactly if these off-diagonal terms vanish, or approximately when the product is small. The complete pure state is not automatically a spectrum-broadcast mixed state. This distinction matters when every environment degree is retained.

Our record calculation uses the explicitly dephased classical-quantum state with equiprobable labels and two pure conditional fragment states of overlap $r^m$. Its Holevo information and total mutual information coincide:
$$
\chi_m=I(S:F_m)=h\!\left(\frac{1+r^m}{2}\right),
\quad h(p)=-p\log p-(1-p)\log(1-p).
$$
The Helstrom measurement has error
$$
p_{\rm err}=\frac{1-\sqrt{1-r^{2m}}}{2}
$$
and yields classical mutual information $\log2-h(p_{\rm err})$. This is an explicit implementable measurement comparison; the code does not numerically optimize general POVMs.

**[N]** At overlap $r=0.6$:

| Fragments jointly read | Holevo/total information | Helstrom-readout information | Error |
|---:|---:|---:|---:|
| 1 | 0.500402 | 0.368064 | 0.100000 |
| 2 | 0.626869 | 0.546361 | 0.033524 |
| 3 | 0.669634 | 0.629014 | 0.011803 |

Orthogonal records give $\log2$ information and zero error even for one fragment. Increasing the size of one joint fragment is not the same as increasing the number of independent observers with accurate records.

### A mutual-information false positive

**[P,N]** Let
$$
\rho_{SF}=p|\Phi^+\rangle\langle\Phi^+|+(1-p)I_4/4.
$$
Both marginals are maximally mixed. Choosing $p=0.7476138334$ makes $S(SF)=\log2$, hence $I(S:F)=S(S)=\log2$. Nevertheless the optimized one-way classical correlation for this isotropic two-qubit state is
$\log2-h((1+p)/2)=0.314061876$, leaving discord $0.379085305$. Every rank-one local projective basis has the same conditional eigenvalues; refinement and entropy concavity give the same bound for arbitrary POVMs. Thus saturation of the usual information target alone is not objectivity. This is a bipartite false-positive control, not a claim that it realizes an extended redundant plateau.

## B3. Spectrum broadcasting and the independence correction

**[T]** [Le–Olaya-Castro, main theorem and Appendix A](https://arxiv.org/pdf/1803.08936) relate Strong Quantum Darwinism plus strong independence to
$$
\rho_{SE_1\ldots E_m}
=\sum_i p_i|i\rangle\langle i|\otimes
\rho_i^{E_1}\otimes\cdots\otimes\rho_i^{E_m},
\qquad
\rho_i^{E_k}\rho_j^{E_k}=0\ (i\ne j).
$$
The system and fragment structure, the pointer observable and the operational definition of objectivity must be specified. The orthogonal supports permit separate nondisturbing record readout.

**[L: correction essential].** The [authors' 2021 reply](https://arxiv.org/pdf/2101.10756) replaces pairwise conditional mutual information by **multipartite** conditional independence. In the classical pointer setting the correct condition is
$$
\sum_k S(E_k|S)-S(E_1\cdots E_m|S)=0,
$$
which forces the conditional joint states to factorize. Pairwise conditions are insufficient for three or more fragments.

**[P,N: explicit test].** Let each fragment contain a copy of $s$ and one extra bit. Conditional on $s$, set those three bits to $x,y,x\oplus y$, with $x,y$ independent uniform bits. Every fragment reads $s$ perfectly, and every pair is independent conditional on $s$. Yet the joint conditional total correlation is $\log2$: the parity constraint remains. The code obtains pairwise conditional information below $3\times10^{-16}$ and total correlation $0.693147181$. This prevents the incorrect independence criterion from entering the relational reconstruction.

## B4. Quantum recovery supplies a different relation

**[T]** [Barnum–Caves–Fuchs–Jozsa–Schumacher](https://arxiv.org/pdf/quant-ph/9511010), the theorem on pp. 2–3 and its proof, shows that a pair of states can be broadcast by one physical channel exactly when they commute. A full matrix algebra includes noncommuting states, so arbitrary quantum information cannot be duplicated into independently recoverable disjoint outputs.

**[P]** If both disjoint outputs could independently decode every state of a logical qubit, applying the two decoding channels would broadcast it, contradicting this theorem. Overlapping authorized regions in an error-correcting code can both represent logical information without two independent copies; their overlap and access structure matter.

**[T]** [Kretschmann–Schlingemann–Werner, Theorem 3](https://arxiv.org/pdf/quant-ph/0605009) quantitatively relates full-system recovery error to closeness of a complementary channel to a constant-output channel, using completely bounded norms in the Heisenberg convention. This is stronger than testing one state or marginal. It assumes a specified channel, dilation and decoding problem. Algebra-specific recovery requires the corresponding code/subsystem formulation.

Our three-qubit repetition code is a decisive small control:
$$
V|0\rangle=|000\rangle,\quad V|1\rangle=|111\rangle,
$$
with errors $I,X_1,X_2,X_3$ of probabilities $0.55,0.15,0.17,0.13$. The four syndrome spaces are orthogonal and the recovery maps $R_i=V^*X_i$ satisfy $\sum_iR_i^*R_i=I_8$. On the code, $V^*X_i^*X_jV=\delta_{ij}I_2$, so every logical matrix is correctable. **[P,N]** The Knill–Laflamme residual is zero and normalized Choi trace distance from identity is $1.2\times10^{-16}$. An uncorrected $Z_1$ flips logical phase and sends logical $|+\rangle$ to $|-\rangle$, trace distance 1. The code protects quantum information, not just the computational classical bit. Its support and noise model are supplied.

## B5. Markov structure and Petz recovery

For faithful reference $\sigma$ and channel $\mathcal N$, define on the support of $\mathcal N(\sigma)$
$$
\mathcal R_{\sigma,\mathcal N}(x)=
\sigma^{1/2}\mathcal N^\dagger\!\left[
\mathcal N(\sigma)^{-1/2}x\mathcal N(\sigma)^{-1/2}
\right]\sigma^{1/2}.
$$
Outside the support, a trace-preserving extension must be specified. Exact equality in relative-entropy data processing is equivalent to recovery of both compared states. **[T]** The finite statement and formula are given in [Hayden–Jozsa–Petz–Winter, Theorem 3](https://arxiv.org/pdf/quant-ph/0304007).

Their Theorem 6 characterizes $I(A:C|B)=0$:
$$
\mathcal H_B=\bigoplus_j\mathcal H_{b_L^j}\otimes\mathcal H_{b_R^j},
\qquad
\rho_{ABC}=\bigoplus_jp_j\rho_{Ab_L^j}\otimes\rho_{b_R^jC}.
$$
The decomposition of $B$ follows, but the initial $A,B,C$ split is assumed. One cannot use this theorem to infer the entire universe's first decomposition.

**[T]** [Fawzi–Renner, main result (3)](https://arxiv.org/pdf/1410.0664) gives, in natural logarithms,
$$
I(A:C|B)\ge-2\log F\big(\rho_{ABC},(\mathrm{id}_A\otimes\mathcal R)(\rho_{AB})\big)
$$
for some recovery channel, with root fidelity $F=\|\sqrt\rho\sqrt\sigma\|_1$. This is not a universal guarantee for the unrotated Petz map, nor a guarantee of closeness to an exact Markov state.

**[N]** The implemented controls use an invertible $B$ marginal and therefore need no inverse-eigenvalue clipping:

| State | Conditional information | Petz trace distance |
|---|---:|---:|
| Classical binary Markov chain, independent endpoint errors 0.1 and 0.2 given $B$ | $4.4\times10^{-16}$ | 0 |
| Same distribution plus a small parity perturbation | 0.00126424 | 0.012 |
| Bell pair $A b_L$ times Bell pair $b_R C$, with $B=b_Lb_R$ | $1.1\times10^{-16}$ | $1.7\times10^{-16}$ |

The last state is genuinely quantum and conditionally Markov; its full density is not faithful. The support square root handles exact zero modes, and the $B$ inverse remains well defined. This support treatment is not a claim of ambient modular standardness.

## B6. Deriving relational data without calling it distance

For selected matrix algebras, inclusion and intersection are linear-algebra tests; commutation is a bilinear test. A state-preserving conditional expectation gives a particular coarse-graining; a correctable channel gives an information-preservation relation. These are independently defined operations, not geometrical fits.

For $\mathcal B_L=M_2\otimes I_2$ and $\mathcal B_R=I_2\otimes M_2$, the intersection is scalar, the algebras commute, and their join is $M_4$. Independent product preparation is possible if its preparation channels are admitted. An entangled state can correlate them without changing these algebraic relations. Globally conjugating all data preserves the relations and operational predictions. **[P]**

**[N]** In a prescribed three-spin hopping chain,
$$
H=\tfrac12\sum_{(i,j)}(X_iX_j+Y_iY_j),
$$
the normalized commutator witness between the evolved endpoint $Z$ and a near-site $X$ is approximately $2t$, while that for the far endpoint is approximately $t^2$. At $t=0.001$, they are $0.002$ and $10^{-6}$. Adding the direct end-to-end edge makes both approximately $0.002$. This detects the order at which the supplied interactions enable influence. It neither assigns a universal propagation speed nor proves Lorentz invariance. The operational factors and their controls were given.

| Principle | Independently tests | Relation to the others |
|---|---|---|
| Einselection | Record stability | Does not guarantee redundant readout |
| Noncommutative stability | Survival of a quantum algebra | Can occur without classical records |
| Darwinism | Multiple readable classical records | Cannot broadcast full matrix information |
| Error correction | Recovery under specified errors | Can need active control and nonlocal decoding |
| Markov structure | Conditional recovery/independence | Presupposes interfaces; gives no metric |
| Autonomy | Approximate internal dynamics over a window | Strong exact fixedness may freeze dynamics |
| Modular compatibility | Specific state-dependent algebra positions | Not implied by any preceding property |

**[I]** The strongest candidate for effective locality combines controllable algebras, stable preparation independence, restricted signalling under the actual dynamics, and conditional recovery over multiple scales. A local net would additionally need consistent incidence, nontrivial intersections, continuum limits and a causal interpretation. None is supplied by correlation or commutation alone.

## B7. Result

The selected centre and quantum factors play complementary roles: the centre may be repeatedly recorded while a matrix sector remains protected. The common model demonstrates coexistence once those instruments are permitted. Thus some $\mathscr I$ can be computed from $\mathcal T$, but a privileged family of operational interfaces and controls is not eliminated. No level-4 emergence or metric reconstruction is established. The modular test, rather than a graph visualization, decides the next stage.

