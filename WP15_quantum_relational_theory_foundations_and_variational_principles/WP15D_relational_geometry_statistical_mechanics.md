# WP15D — Statistical mechanics of quantum relational geometry

28 November 2026. **A finite system with physical quantum shapes, vacancy motion and matter exchange admits independently counted joint statistical equilibrium and nonzero, compensating geometric and matter entropy responses. The cancellation is proved on its complete physical tangent space. It is a statistical shape result: neither a spectral-area law nor Jacobson equilibrium is derived.**

Status: **[P]** proved here; **[N]** reproducible computation; **[A]** supplied physical model or statistical premise; **[L]** established literature; **[O]** unresolved physical implication. These are not historical novelty labels. Source and reading scope are in [statistical_sources.md](ledgers/statistical_sources.md) and [statistical_baseline.md](ledgers/statistical_baseline.md).

## D1. A quantum geometry variable is an observable, not an external parameter

The microscopic model is fixed before its entropies are calculated. A geometry cell has physical Hilbert space

\[
\mathcal H_c=\mathbb C|\emptyset\rangle\oplus
\operatorname{Inv}_{SU(2)}[(\mathbb C^2)^{\otimes4}],
\qquad \dim\mathcal H_c=3.
\tag{D1}
\]

The empty state and two occupied singlets are distinct physical configurations. Four labeled ports support four such cells, and \(m\) matter qubits support ordinary excitations:

\[
\mathcal H_G=\mathcal H_c^{\otimes4},\qquad
\mathcal H_M=(\mathbb C^2)^{\otimes m}.
\]

The labels and permitted exchanges are supplied physical architecture; permutations are not declared gauge. Declaring them gauge would require changing the physical Hilbert space and its count. SU(2) is an internal frame redundancy imposed on each occupied cell. It does not supply spatial diffeomorphism or Hamiltonian constraints. **[A]**

In the singlet basis inherited from WP12,

\[
|0\rangle=|s_{12}s_{34}\rangle,\quad
|1\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3,
\]

\[
Q_{12}=\begin{pmatrix}-3/4&0\\0&1/4\end{pmatrix},
\quad Q_{13}=\begin{pmatrix}0&-\sqrt3/4\\-\sqrt3/4&-1/2\end{pmatrix},
\quad T=\frac{[Q_{12},Q_{13}]}i=\frac{\sqrt3}{4}\sigma_y .
\tag{D2}
\]

We set \(\hbar=\kappa=1\) for numerics. \(Q_{ij}\) are rotationally invariant area-normal correlators, so they are physical shape observables. They do not all commute. The occupation \(o_c\) projects onto the occupied cell and the shape excitation \(n_c=|1\rangle\langle1|\) obeys

\[
Q_{12,c}=n_c-\tfrac34o_c,\qquad
\widehat V_c=\sqrt{\tfrac29|T_c|}=v_0o_c,\quad
v_0=\sqrt{\sqrt3/18}=0.3102016197007.
\tag{D3}
\]

The \(2/9\) normalization comes from the classical tetrahedral identity \(V^2=2|\mathbf E_1\cdot(\mathbf E_2\times\mathbf E_3)|/9\), followed by the explicit positive spectral quantization. It is not an assertion about every LQG volume prescription. On an occupied spin-\(1/2\) cell positive volume is scalar, whereas the oriented triple and shape are not. **[P]**

The full four-cell volume is nonconstant. Its eigenvalues \(nv_0\), \(n=0,\ldots,4\), have multiplicities

| Occupied cells \(n\) | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| Multiplicity \(\binom4n2^n\) | 1 | 8 | 24 | 32 | 16 |

We select the independently measurable, nonextremal sector \(V=3v_0\). There is one vacancy at four possible ports, explaining the factor \(v=4\) below. Shape and vacancy position remain quantum degrees of freedom. A hard spectral-sector constraint has a smooth state domain on its support; one should not use the differential rank of \(V\), which is zero after compression, as though this were a regular level surface of the entire ambient density space.

This supplies quantum intrinsic shape data, not a sharply reconstructed classical tetrahedron at this smallest spin. WP12's larger-spin intertwiners establish a separate semiclassical route; they do not make this example semiclassical by assertion. No connected Regge complex, compatible Strassen metric, continuum ball or spectral area is constructed here. In particular, a changing \(Q_{12}\) is a genuine quantum shape response but is not already a measured variation of a continuum metric. **[O]**

## D2. Independent charges, dynamics and measure

Define

\[
Q=N_G+N_M,\qquad
N_G=\sum_{c=1}^4n_c,\qquad N_M=\sum_{a=1}^m n_a.
\]

The geometric excitation can be read by an invariant \(Q_{12}\) measurement. The matter excitation is read in its specified energy basis. We select \(Q=1\), jointly with \(V=3v_0\). These commuting observables have an exact joint eigenspace \(\mathcal S\). **[A]**

For concreteness take \(\omega=1,J=0.37,t=0.23\) and

\[
H=\omega Q+
J\sum_{c,a}(b_c^\dagger s_a^-+b_c s_a^+)
+t\sum_{\langle c,d\rangle,s=0,1}
\bigl(|\emptyset,s\rangle\langle s,\emptyset|_{cd}
+\mathrm{h.c.}\bigr),
\tag{D4}
\]

where \(b_c^\dagger=|1\rangle\langle0|_c\) vanishes on the vacancy, and the four geometry ports form a ring for the last term. The shape–matter exchange is a conditional complete bipartite coupling. Each term is an allowed operator on the physical singlet spaces. \(H\) preserves \(V,Q\), but not \(N_G\), individual shapes or vacancy position. The basis, couplings, clock and volume prescription are physical inputs, selected without consulting an entropy or area formula. **[A/P]**

Within \(\mathcal S\), every vacancy position has three geometry-excitation states and \(m\) matter-excitation states:

\[
\dim\mathcal S=D=4(3+m),\qquad
\sigma=P_{\mathcal S}/D.
\tag{D5}
\]

The measure is the ordinary physical Hilbert trace. Equivalently \(\sigma\) is the Haar average of pure states in this supplied subspace. Neither that identity nor maximum entropy proves that this specific small closed Hamiltonian thermalizes. Equal statistical weighting of the physical shell is the statistical premise, independent of any geometric entropy target. This is the distinction already emphasized in [Jaynes's maximum-entropy construction](https://journals.aps.org/pr/abstract/10.1103/PhysRev.106.620); typicality gives a further kinematic justification only with appropriate environment and dimension hypotheses. [Popescu–Short–Winter, §§II–III](https://arxiv.org/pdf/quant-ph/0511225).

Here \(V,Q\) are **sharp**, but energy is fixed **in expectation**:

\[
\operatorname{Tr}\sigma H=\omega,\qquad
\operatorname{Var}_\sigma H=0.5165\quad(m=3).
\]

Thus this is an exact charge/volume shell and the \(\beta=0\) member of a charge-resolved energy ensemble; it is not a sharp-energy microcanonical ensemble. Since \([H,P_{\mathcal S}]=0\), the reference is dynamically stationary. Neighboring variational states need not commute with \(H\). They are physical preparations preserving the declared budgets, not additional equilibrium states.

For any state supported in \(\mathcal S\),

\[
\log D-S(\rho)=D(\rho\Vert\sigma)\ge0.
\tag{D6}
\]

Consequently the reference is the unique joint entropy maximum even after imposing the independent mean-energy budget. Its Hessian on normalized affine tangents is

\[
d^2S_\sigma[X,X]=-D\,\operatorname{Tr}X^2.
\]

The algebraic theorem is standard. Its new physical use here is that the optimization includes actual shape and occupancy observables and a matter-coupled physical Hamiltonian, rather than a family \(\rho(q)\) with an external c-number geometry. On the \(m=3\) shell the real tangent dimension at fixed normalization and mean \(H\) is \(24^2-2=574\); it contains a positive two-sided neighborhood and is not a frozen vacuum.

## D3. Exact count-derived compensation on the complete tangent space

The useful theorem is more general than the example. Suppose the physical charge-one shell is

\[
\mathcal S=(\mathcal G_1\otimes\mathcal M_0)
\oplus(\mathcal G_0\otimes\mathcal M_1),
\]

with

\[
\dim\mathcal G_0=v,\quad\dim\mathcal G_1=vg,\quad
\dim\mathcal M_0=1,\quad\dim\mathcal M_1=m.
\]

These are physical dimensions, not area-dependent weights. Let \(D=v(g+m)\) and \(\sigma=P_{\mathcal S}/D\). Its marginal eigenvalues are

\[
\sigma_G|_{\mathcal G_1}=I/D,\quad
\sigma_G|_{\mathcal G_0}=mI/D,\quad
\sigma_M|_{\mathcal M_0}=g/(g+m),\quad
\sigma_M|_{\mathcal M_1}=I/(g+m).
\]

For reference marginal modular Hamiltonians \(K_G=-\log\sigma_G\), \(K_M=-\log\sigma_M\), direct multiplication gives

\[
P_{\mathcal S}(K_G\otimes I+I\otimes K_M)P_{\mathcal S}
=a_G P_G+a_M P_M,
\]

\[
a_G=\log\frac{v(g+m)^2}{g},\qquad
a_M=\log\frac{v(g+m)^2}{m},\qquad
a_G-a_M=\log(m/g).
\tag{D7}
\]

**Theorem D.1.** The joint uniform-shell equilibrium is stationary for \(S(\rho_G)+S(\rho_M)\) on **every** traceless Hermitian supported tangent if and only if \(g=m\). If equal counts hold, adding independent constraints such as fixed mean \(H\) preserves this conclusion. If \(g\ne m\) and the branch-transfer tangent preserves the physical budgets, it disproves that stationarity. **[P]**

*Proof.* The first law gives the derivative as the trace of the tangent against (D7). All traceless supported tangents are annihilated exactly when that operator is scalar. Equation (D7) is scalar precisely for \(g=m\). This is a consequence of independently counted spaces and their embedding. We have not defined the physical domain as the kernel of an entropy derivative.

An explicit integrable family is

\[
\rho(p)=\frac p{vg}P_G+\frac{1-p}{vm}P_M,\qquad 0<p<1.
\tag{D8}
\]

Because the off-diagonal exchange/transport terms have zero expectation in these diagonal states, \(\operatorname{Tr}\rho(p)H=\omega\) exactly. \(V,Q\) are fixed sharply. The equilibrium value is \(p_*=g/(g+m)\). Its entropies, with \(h(p)=-p\log p-(1-p)\log(1-p)\), are

\[
\begin{aligned}
S_{GM}(p)&=h(p)+\log v+p\log g+(1-p)\log m,\\
S_G(p)&=h(p)+\log v+p\log g,\\
S_M(p)&=h(p)+(1-p)\log m,\\
I(G:M)&=h(p).
\end{aligned}
\tag{D9}
\]

For \(g=m=3,v=4\), at \(p_*=1/2\),

\[
\boxed{dS_G=\log3\,dp,\qquad dS_M=-\log3\,dp,\qquad dS_{GM}=dI=0.}
\tag{D10}
\]

The full joint entropy and sum of marginal entropies are different functions. Their first derivatives agree here because the mutual information is itself stationary. In fact the sum has a global maximum at this reference's marginals: pinching into the charge blocks can only increase each entropy, and maximally mixing each block gives the upper bounds in (D9); their sum is maximized at \(p=1/2\) when \(g=m\). This does not make the joint state the unique maximizer of the sum, since distinct correlations can share marginals.

The quantum geometry responds:

\[
\frac{d}{dp}\left\langle\sum_cQ_{12,c}\right\rangle=1,\qquad
\frac{d}{dp}\left\langle\sum_cQ_{13,c}\right\rangle=-\tfrac12,\qquad
\frac{d\langle V\rangle}{dp}=0.
\tag{D11}
\]

The second identity concerns the diagonal preparation family; \(Q_{13}\) retains its noncommuting off-diagonal part in the physical algebra. No classical nonlinear length is inferred by substituting these small-spin means.

This demonstrates the requested nonzero compensation as **geometric-subsystem statistical entropy plus matter entropy**. It does not identify \(S_G\) with a gravitational UV entropy. Both quantities are ordinary von Neumann entropies of explicitly specified physical tensor factors. There is no extra edge factor and no renormalized continuum entropy in this construction.

## D4. The unequal-count control identifies the missing condition

Keep exactly the same geometry and Hamiltonian prescription, but use \(m=2\) or \(m=4\) matter qubits. At the corresponding global maximum \(p_*=3/(3+m)\),

\[
\left.\frac{dS_G}{dp}\right|_*=\log m,\quad
\left.\frac{dS_M}{dp}\right|_*=-\log3,\quad
\left.\frac{d(S_G+S_M)}{dp}\right|_*=\log(m/3).
\tag{D12}
\]

| Matter modes \(m\) | Shell dimension | \(dS_G/dp\) | \(dS_M/dp\) | Sum |
|---:|---:|---:|---:|---:|
| 2 | 20 | 0.69314718 | −1.09861229 | −0.40546511 |
| 3 | 24 | 1.09861229 | −1.09861229 | 0 |
| 4 | 28 | 1.38629436 | −1.09861229 | 0.28768207 |

The nonzero sum equals \(dI/dp\), while \(dS_{GM}=0\) in every row. Unlike a fixed-geometry counterexample, these controls retain genuine geometry response and coupling. They show exactly why arbitrary joint statistical equilibrium is insufficient for the desired additive decomposition. Equal accessible mode counts are a meaningful finite model condition, not a universal quantum-gravity law. No symmetry of the full unequal-dimensional geometry/matter Hilbert spaces is asserted.

The Shannon term \(h(p)\) is the uncertainty in which subsystem carries the charge. The terms \(p\log g,(1-p)\log m\) count ordinary excitation locations; \(\log v\) counts the vacancy position. The branch projectors are **not** central in the full physical shell algebra: the exchange Hamiltonian mixes them. Regional charge-neutral algebras may have a center; that does not turn all these conditional multiplicities into boundary edge modes. In particular, neither \(\log3\) nor \(\log4\) has been assigned an area.

An actual finite count is available without interpreting a continuous probability as a number of states. For \(L\) independent copies with exactly \(k\) geometry-excitation branches,

\[
\Omega_L(k)=\binom Lk(vg)^k(vm)^{L-k}.
\tag{D13}
\]

The uniform trace gives a binomial branch distribution, with mean \(k/L=g/(g+m)\) and variance \(gm/[(g+m)^2L]\). Stirling's formula yields (D9)'s joint entropy density, up to \(O(\log L/L)\), and its count maximum selects the same population. The code checks \(L=20,100,500\). This is a finite charge-counting derivation and a controlled many-copy statistical limit; it is not a continuum spatial or gravitational limit.

## D5. General ensembles and the genuine force question

On a fixed full physical Hilbert space containing geometry, independently specified operators \(H,V,Q_a\) give the joint maximum-entropy state

\[
\sigma=Z^{-1}\exp[-\beta H-\nu V-\sum_a\lambda_aQ_a],
\tag{D14}
\]

or the corresponding expression compressed to hard sectors. Noncommuting charges are allowed as expectation constraints. Their simultaneous sharp eigenspaces may not exist; they must not be multiplied as commuting projectors without proof. For example, \(\sigma_x,\sigma_z\) have no common eigenstate, and \(\mathrm{Var}(\sigma_x)+\mathrm{Var}(\sigma_z)\ge1\). Approximate microcanonical constructions for averaged noncommuting charges require additional many-copy hypotheses. [Yunger Halpern–Faist–Oppenheim–Winter, Definition 2 and Theorem 5](https://arxiv.org/pdf/1512.01189).

If an independently justified coarse description separates geometric configurations \(q\) into physical blocks, the multiplicities and conditional matter trace can generate an effective \(q\)-weight. A saddle of that weight can then give a statistical force equation. If instead \(q\) merely labels externally supplied Hamiltonians, the old missing condition remains

\[
\operatorname{Tr}\sigma(q)
\left(dL(q)-\sum_a\lambda_a\,dQ_a(q)\right)
=d_q\log Z(q)=0
\]

at fixed multipliers. Nothing in relative-entropy positivity across each separate fiber makes this derivative vanish. Quantizing geometry supplies an enlarged physical domain and a trace to optimize; it does not universally select a smooth saddle, local effective action or spectral-area law. Here (D13) supplies a real population saddle, and (D7) separately decides whether its marginal entropies balance. The two steps are logically distinct.

The selected \(\beta=0\) state is not a vacuum. One may purify it in an ancilla to represent marginal entropies as entanglement, but that changes neither the statistical premise nor the missing vacuum and locality inputs. An isolated unitary orbit preserves full entropy and cannot carry \(\sigma\) into the preparations (D8), because \(\sigma\) is invariant under all shell unitaries. The variations are changes of ensemble preparation. This is exactly the appropriate distinction between a variational domain and a single equilibrium trajectory.

## D6. Dynamics, locality and evidence

For the actual Hamiltonian (D4), \([H,N_G]\ne0\) and the commutator with a vacancy-position projector is also nonzero. Starting from \(\rho(0.72)\), numerical unitary evolution changes geometric excitation and \(\sum Q_{12}\), while preserving total mean energy and joint entropy to numerical precision. The evolution develops correlations; compensation at the equilibrium reference does not claim entropy conservation separately or constant marginal-sum entropy along every remote trajectory. No ergodicity or approach to equilibrium is inferred from this short finite evolution.

The script independently checks the exact shape commutator, volume spectrum, physical shell, marginal density matrices, full projected modular-gradient certificate, randomly sampled coherent admissible tangents, positivity intervals, finite differences, negative BKM Hessian, shape responses, unequal-count controls and actual exchange dynamics. The full balanced gradient residual after removing normalization and physical \(H\) is \(5.55\times10^{-15}\). The \(p\)-path exists on \(-1/2<t<1/2\), and the first-law slopes agree with finite differences to below \(10^{-9}\).

A fixed-occupancy six-site ring with geometry at sites \(0,2,4\) and matter at \(1,3,5\) is a simpler submodel, using \(H=I+0.37A_{C_6}\), where \(A_{C_6}\) is the ring adjacency matrix in the charge-one basis. WP15E evaluates replicas of this same trace. WP15F uses it to construct explicit charge-preserving local extensions for bounded regions containing one, two or three geometry/matter pairs. The local compensation follows from its count-derived modular coefficients and an independently fixed local charge budget, not from overlapping marginals alone. The full vacancy model and the fixed-occupancy ring have different Hamiltonians; their identities are not combined as though they were one matrix.

Run:

~~~text
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/dynamical_relational_equilibrium.py
~~~

Outputs are [relational_joint_equilibrium.json](data/relational_joint_equilibrium.json), [relational_exchange_trajectories.json](data/relational_exchange_trajectories.json) and [relational_local_transfer.json](data/relational_local_transfer.json).

**Assessment.** Gates 4 and 8 have an explicit finite quantum-shape realization with actual nontrivial allowed responses. Gate 5 has an independently declared physical Hilbert measure and charge-resolved statistical principle, not a derivation of equilibration from this Hamiltonian. Gate 7 has the exact local sufficient conditions in F and a bounded-region illustration. Gate 6 remains open: fixed face Casimir areas coexist with changing \(S_G\), so this model itself provides no area law. Gates 9–10 do not follow. The model advances the joint statistical question while leaving the gravitational identification separate.
