# WP6C — Vacuum correlations, recovery and operational locality

28 November 2026. **Finding:** common cyclicity is compatible with operational locality because vector density is not deterministic or uniformly affordable preparation. Split inclusions permit independent preparations using a different state; they do not provide a vacuum-preserving projection. Approximate recovery is mathematically compatible with general local algebras precisely without needing the projection hypotheses.

Labels follow WP6A. New controls: [preparation_recovery.py](../06-information-flow/preparation_recovery.py) and [results](../06-information-flow/results/preparation_recovery.json).

## C1. What Reeh–Schlieder says, and what it does not

**[L,T]** In the vacuum sector of a suitable relativistic local field theory, positive-energy translation covariance and the usual locality/additivity or Wightman assumptions imply that the vacuum is cyclic for the algebra of a nonempty open region. When its causal complement contains a suitable open region, locality and cyclicity there imply separation. The statement requires the theory's hypotheses; it is not true for arbitrary channels or arbitrary states.

The analytic mechanism is visible in [Witten, §2.1–2.3](https://arxiv.org/pdf/1803.04993): positive energy supplies holomorphic continuation, and vanishing local matrix elements extend to the vacuum sector. This is an explicitly identified author exposition/proof, not a new audit of the original 1961 article.

**[P]** Separation follows directly: if $A\Omega=0$ and $A$ commutes with a cyclic complementary algebra, $AB\Omega=BA\Omega=0$ on a dense set, hence $A=0$. Fermionic field algebras use graded/twisted locality; even observables obey ordinary spacelike commutation.

Cyclicity says that for every vector and every positive tolerance some local bounded operator approximates it. It gives no common upper bound on that operator's norm, no success probability, no energy budget, and no implementable search algorithm. It also refers to a particular representation and vacuum sector.

An important refinement of the motivating contrast: a **single** finite type-I factor can be cyclic and separating on a bipartite Schmidt vector of equal finite dimensions. What is impossible is a **proper inclusion of finite-dimensional algebras with the required common cyclic/separating vector**. Indeed separation injects $M\to\mathcal H$, and cyclicity of finite-dimensional $N$ surjects $N\to\mathcal H$, so
$\dim M\le\dim\mathcal H\le\dim N$. Proper inclusion contradicts this. Cyclicity alone does not diagnose type III or relativistic locality.

The global irreducible QFT algebra $B(\mathcal H)$ does not have a separating vacuum vector. In modular inclusions, the ambient $M$ is itself a local/wedge algebra, not that full global type-I algebra. Replacing it with a global pure-state matrix model changes an essential hypothesis.

## C2. Postselection does not signal

For a local instrument with Kraus operators $K_i\in N$, $\sum_iK_i^*K_i=I$, and $B\in N'$,
$$
\sum_i\langle\Omega,K_i^*BK_i\Omega\rangle
=\langle\Omega,B\Omega\rangle.
$$
**[P]** Commute $B$ past each $K_i$ and sum. A particular success branch can change the conditional remote state, but the unconditioned statistics do not change. Using the conditioned result requires communication of the outcome. Reeh–Schlieder is not a superluminal signalling protocol.

For a normalized target $\psi=A\Omega$, implementation by $A/\|A\|$ succeeds with probability $1/\|A\|^2$. A general instrument may be harder to realize than this abstract contraction suggests. WP6A's bounds thus have a direct operational meaning while leaving energy and apparatus complexity as additional resources.

## C3. Explicit preparation-cost example

**[P]** On $\ell^2(\mathbb N)\otimes\ell^2(\mathbb N)$ let
$$
\Omega=\sum_{k\ge0}\sqrt{\lambda_k}|k,k\rangle,\qquad
\lambda_k=(1-q)q^k,\quad0<q<1,
$$
and $N=B(\ell^2)\otimes I$. Every finite matrix-unit target satisfies
$$
\left(\frac{|j\rangle\langle k|}{\sqrt{\lambda_k}}\otimes I\right)\Omega
=|j,k\rangle.
$$
Finite linear combinations are dense, so $\Omega$ is cyclic for $N$; full Schmidt support makes it separating. The displayed operator has minimum norm $1/\sqrt{\lambda_k}$ for that exact target, because its $k$th column is fixed by the equality. A contraction can prepare it with probability at most $\lambda_k$, attained by the matrix unit.

For $H_B=\sum_k k|k\rangle\langle k|$, preparing target energy $k$ has exponentially small success probability. This energy law belongs to the **specified Schmidt spectrum and Hamiltonian**, not a universal QFT estimate.

**[N]** The normalized ten-level control with $q=0.6$ gives:

| Target $B$ energy | Minimum operator norm | Success probability |
|---:|---:|---:|
| 0 | 1.57635 | 0.402433 |
| 2 | 2.62725 | 0.144876 |
| 5 | 5.65295 | 0.0312932 |
| 9 | 15.7026 | 0.00405560 |

Exact preparation errors vanish; the completed two-outcome instrument leaves the remote marginal unchanged to $5.1\times10^{-17}$. This is a resource/no-signalling illustration, not a relativistic local net or a counterexample to WP6A: taking the full ambient $B(\mathcal H_A\otimes\mathcal H_B)$ would lose separation.

## C4. Modular preparation bounds and domains

**[T,P]** With $K=-\log\Delta_N$, Tomita's identity gives
$$
\|\Delta_N^{1/2}A\Omega\|=\|A^*\Omega\|\le\|A\|.
$$
For normalized $A\Omega=\psi$ with finite modular-energy expectation, spectral Jensen implies
$\|A\|\ge e^{-\langle K\rangle_\psi/2}$.
The recent primary note [Blanco-Romero–Almenares Mendoza, Proposition 1](https://arxiv.org/pdf/2605.18640) explicitly derives this estimate and its postselection consequence. It is not claimed as a WP6 discovery.

A domain-safe approximate variant follows directly. If $\psi$ is supported in the spectral region $K\le-\kappa$ and $\|A\Omega-\psi\|\le\eta<1$, then
$$
\|A\|\ge e^{\kappa/2}\|1_{K\le-\kappa}A\Omega\|
\ge e^{\kappa/2}(1-\eta).
$$
This avoids assuming continuity of an unbounded energy expectation under mere Hilbert-norm approximation. Modular energy is not calibrated physical energy without a geometric/dynamical identification.

For a nuclear map $A\mapsto e^{-\beta H}A\Omega$, the image of the bounded operator ball is relatively norm compact. **[P]** Therefore it cannot approximate arbitrarily large sets of targets separated by a fixed $\delta>0$, at a fixed norm cost and accuracy $\eta<\delta/2$: the corresponding images would remain separated by $\delta-2\eta>0$, contradicting total boundedness. This concerns the energy-damped preparation map, not an energy bound extracted from cyclicity alone.

## C5. Split inclusions preserve the distinction

A split inclusion has $N_1\subset F\subset N_2$ with $F$ a type-I factor. In its spatial tensor representation, $N_1$ and $N_2'$ act on different factors. Normal product states for the two commuting algebras can then be constructed. **Their existence does not say the vacuum is a product state.**

**[T]** A standard sufficient phase-space criterion uses
$\Xi_{O,\beta}(A)=e^{-\beta H}A\Omega$, nuclear for every bounded $O$ and $\beta>0$, with small-$\beta$ growth bounded by $\exp[(\beta_0/\beta)^n]$. Together with the stated positive-energy vacuum-net assumptions it implies splitting for $O_1\Subset O_2$. The precise statement was checked in [Fewster, Theorem 2.1](https://arxiv.org/pdf/1601.06936), which explicitly attributes the result to Buchholz–Wichmann; the original scanned PDF was located but returned 403.

A modular version instead tests $A\mapsto\Delta_{N_2}^{1/4}A\Omega$ on $N_1$, with standardness and the relevant factor hypotheses. [Lechner–Sanders](https://arxiv.org/pdf/1511.09027), Eq. (1.1) and the subsequent formulation, distinguishes nuclearity, stronger $\ell^p$ conditions and their geometric inputs. Nuclearity is additional phase-space control, not a consequence of CP positivity.

**[P]** If $\Omega$ is cyclic for $N_1$, it is cyclic for $F$; if separating for $N_2$, it is separating for $F$. A proper $F\subset N_2$ therefore cannot admit a vacuum-preserving expectation from $N_2$, by WP6A. There is no contradiction: split independence permits other states and operations, not this forbidden projection.

Local type-III algebras have no intrinsic density matrix with a canonical finite trace entropy. Restriction to a chosen split factor can define a density matrix, but finite entropy needs further conditions and depends on that choice and collar. Relative entropy has an algebraic definition, possibly infinite. No universal entropy-area law follows from splitting.

**[C]** Decoherence might select practical type-I interfaces inside a pre-existing split collar while leaving the underlying local net intact. This is a plausible role for pointer algebras, but WP6 has not dynamically selected those interfaces in a continuum QFT. Existence of a split factor does not prove that selection.

## C6. Recovery can preserve a reference state without projecting

For faithful finite $\sigma$ and channel $\mathcal N$, let $\mathcal P_{\sigma,\mathcal N}$ be the Petz recovery map. Define
$$
\mathcal R^u(X)=\sigma^{-iu}\mathcal P_{\sigma,\mathcal N}
\big(\mathcal N(\sigma)^{iu}X\mathcal N(\sigma)^{-iu}\big)\sigma^{iu},
$$
$$
\overline{\mathcal R}=\int_{\mathbb R}
\frac{\pi\,dt}{2(\cosh\pi t+1)}\,\mathcal R^{t/2}.
$$
**[T]** [Junge et al., Theorem 2.1 and Remark 2.2](https://arxiv.org/pdf/1509.07127) supplies the reference-state-universal fidelity bound
$$
D(\rho\Vert\sigma)-D(\mathcal N\rho\Vert\mathcal N\sigma)
\ge-2\log F(\rho,\overline{\mathcal R}\mathcal N\rho),
$$
with support qualifications and root fidelity. The unrotated map is not generally entitled to this guarantee.

**[T]** [Faulkner–Hollands–Swingle–Wang, Theorem 1](https://arxiv.org/pdf/2006.08002) establishes a corresponding strengthened monotonicity for general von Neumann subalgebras and normal states, with faithful reference and rotated recovery. This is direct evidence that the recovery framework is not confined to isolated type-I subsystems. It assumes the inclusion; it does not select a local net.

**[N]** For amplitude damping with $\eta=0.7$ and
$\sigma=\left(\begin{smallmatrix}.6&.12\\.12&.4\end{smallmatrix}\right)$,
the integrated recovery composition $\Lambda=\overline{\mathcal R}\mathcal N$ fixes $\sigma$ within $7.3\times10^{-16}$ but has
$$
\|\Lambda^2-\Lambda\|_{2\to2}=0.247889.
$$
Its matrix-space rank is four, and its Heisenberg adjoint is unital. It is **not** a projection onto a proper algebra.

For $\rho=\sigma+\varepsilon Z/2$, errors $\varepsilon=.04,.08,.16$ give recovered trace distances $.00836348,.0167270,.0334539$. Relative-entropy losses exceed the computed fidelity lower bounds. Quadrature uses $|t|\le8$; the omitted probability mass is $2.44\times10^{-11}$, and the truncated average is normalized. No eigenvalue clipping is used for modular powers. The numerical fidelity margins are much larger than the tail error.

Recovery quality can be restricted to a code, state family or energy class. Overlapping authorized regions can share logical information without two disjoint copies. Neither complementary recovery nor conditional independence implies spacelike separation by itself.

## C7. Comparison of locality principles

| Principle | Independent task | Counterexample to sufficiency |
|---|---|---|
| Stability | Retain specified information over time | WP5 protected algebra has no spacetime |
| Accessibility | Prepare/read/recover with declared resources | Cyclicity can require arbitrarily costly postselection |
| Information flow | Detect influence and transmission under interventions | Generic history closure becomes global; a one-sided shift lacks common standardness |

These principles are complementary, not interchangeable. The collision process combines quantum retention and output access; the split property shows how practical independence can coexist with correlated continuum locality; recovery supplies approximate state-family control. None independently chooses the initial intervention class, universal causal speed or Lorentz group. This supports a distinction between effective classical interfaces and fundamental quantum local algebras, without proving their common microscopic origin.
