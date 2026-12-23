# WP13F — Microscopic entanglement equilibrium and its physical domain

28 November 2026. **Result:** fixed-volume entropy stationarity is exactly a condition on the physical tangent space. A finite algebra with independently specified charges and actual edge multiplicities admits a rigorous constrained Gibbs maximum, including a strictly negative constrained entropy Hessian. The same code can satisfy an exact entropy decomposition, modular compression identity and relative-entropy equality while failing stationarity at a different reference state. Neither complementary recovery, consistency of overlapping regions, nor an ordinary thermal state of the whole system supplies gravitational equilibrium for every region.

This report establishes a positive statistical theorem and stronger failure certificates. It does **not** derive a gravitational vacuum, a geometric entropy density, a coupled state–geometry constraint or Einstein dynamics. The critical-chain calculations use the same free-fermion matter family as the main WP13 investigation, with fixed independently declared links. Edge ancillas and sector labels are explicitly added structure. They are not an emergent three-dimensional geometry.

Labels: **P** proved here, without a historical-priority claim; **L** established primary literature; **N** new numerical evidence; **A** supplied physical/model input; **O** missing construction. Code: [equilibrium_domains.py](code/equilibrium_domains.py). Data: [Gaussian domains](data/equilibrium_gaussian_domains.json), [exact code and ensemble](data/equilibrium_code_ensemble.json), [overlap controls](data/equilibrium_overlap_control.json). Source inspection and baseline scope are recorded in [equilibrium_sources.md](ledgers/equilibrium_sources.md) and [equilibrium_baseline.md](ledgers/equilibrium_baseline.md).

## F1. What motivates Jacobson's hypothesis, and what it assumes

The following distinctions prevent an existing gravitational theorem from being used as its own microscopic explanation.

| Statement | Actual input and logical role |
|---|---|
| Local-horizon equation of state, 1995 | An area entropy density, Unruh temperature, boost heat flux and local equilibrium are supplied. Raychaudhuri and the Clausius relation then constrain curvature. This is not a proof that arbitrary fixed-volume quantum states extremize entropy. |
| Localization/backreaction motivation, 2016 | Adding localized information costs energy; the associated gravitational area decrease can compensate its entropy. The area deficit used in this motivation already invokes the gravitational relation being explained. |
| Vacuum thermodynamic motivation | Comparison with de Sitter thermodynamics motivates treating the vacuum as an entropy equilibrium. It does not construct an independent quantum-relational statistical measure. |
| Exact entanglement first law | At a faithful reference on a fixed algebra, the derivative of entropy equals the derivative of the expectation of its fixed modular Hamiltonian. It holds without gravity. |
| Fixed-volume entanglement equilibrium | Joint geometric and matter variations are postulated to leave total entropy stationary about a locally maximally symmetric vacuum. This is the additional physical hypothesis. |
| Conditional Einstein implication | The small-ball geometric response, matter modular input, entropy density and equilibrium hypothesis imply the relevant Einstein projection; nonconformal matter needs further assumptions. |

The first row follows [Jacobson 1995](https://arxiv.org/html/gr-qc/9504004). The remaining Jacobson distinctions are explicit in [Jacobson 2016, §§II, IV–V](https://arxiv.org/html/1505.04753v3), particularly the numbered assumptions and the discussion surrounding equations (13)–(17). **L**

The gravitational first law of causal diamonds has a different direction of explanation. [Jacobson–Visser, §3.2](https://arxiv.org/html/1812.01596v3#S3.SS2), explicitly restrict the variational identity to backgrounds and linearized constraint-satisfying variations of a gravitational theory. Their §4.3 obtains generalized-entropy stationarity at fixed volume and cosmological constant from that setting. Importing the resulting matter–area balance cannot establish the missing gravitational constraints in this programme. The geometric area–volume identity used in WP12 is independently proved without a gravitational field equation; its addition to the quantum first law still leaves physical stationarity unproved. **L/P**

## F2. The precise statistical identity

Fix a finite algebra, its trace convention and a faithful reference \(\sigma\). Entropies are in nats and \(K_\sigma=-\log\sigma\) is dimensionless. Then

\[
D(\rho\Vert\sigma)=\Delta\langle K_\sigma\rangle-\Delta S\geq0.
\tag{F.1}
\]

Consequently \(\langle K_\sigma\rangle-S\) has its unique minimum at \(\sigma\), and for any normalized differentiable path through it,

\[
dS_\sigma(X)=\operatorname{Tr}(K_\sigma X).
\tag{F.2}
\]

Here the derivative varies the state and holds the reference operator fixed. Differentiating a newly defined \(K_{\rho(t)}\) instead would change the variational problem. Relative entropy has no first-order term for **every** tangent; entropy generally does. No stationarity of \(S\), area, volume or weighted Regge curvature follows from (F.1) alone. **P**

The exact second variation is

\[
D(\sigma+tX\Vert\sigma)
=\frac{t^2}{2}g_\sigma(X,X)+O(t^3),\qquad
g_\sigma(X,Y)=\operatorname{Tr}\!\left[X\,D\log_\sigma(Y)\right],
\]
\[
D\log_\sigma(Y)=\int_0^\infty
(\sigma+sI)^{-1}Y(\sigma+sI)^{-1}\,ds.
\tag{F.3}
\]

For \(\sigma\) eigenvalues \(s_i>0\),

\[
g_\sigma(X,X)=
\sum_{ij}|X_{ij}|^2
\frac{\log s_i-\log s_j}{s_i-s_j},
\]

with \(1/s_i\) at coincidence. This is the Bogoliubov–Kubo–Mori metric, strictly positive on nonzero Hermitian tangents. Our convention is that the coefficient in relative entropy is \(g/2\), not \(g\). It is not the symmetric-logarithmic-derivative Fisher metric. Its positivity is quantum statistical information, not a measured gravitational kinetic coefficient. **P**

The gravitational canonical-energy correspondence of [Lashkari–Van Raamsdonk, §§2.1, 3](https://arxiv.org/html/1508.00897v2) concerns holographic CFT ball states and corresponding perturbations of an AdS wedge. It relies on the bulk dictionary and gravitational variational identities. Computing (F.3) in a finite code does not establish that dictionary or supply an Einstein–Hilbert symplectic form. **L**

## F3. A necessary and sufficient tangent-domain theorem

**Proposition F.1 — Regular physical domain.** Let \(\mathcal P\) be a smooth real physical state manifold near a reference \(x_0\). Its coordinates may include quantum states and independent geometry. Let
\[
F=(V,C_1,\ldots,C_r)
\]
have constant rank there, and let the allowed fixed-value manifold be \(F^{-1}(F(x_0))\). A differentiable \(S_{\rm gen}\) is stationary on that manifold at \(x_0\) if and only if
\[
dS_{\rm gen}|_{x_0}\in
\operatorname{span}\{dV,dC_1,\ldots,dC_r\}|_{x_0}.
\tag{F.4}
\]

**Proof.** The constant-rank theorem identifies its tangent as \(\ker dF\). A covector vanishes on that kernel exactly when it lies in the image of the transpose map \(dF^*\). This gives (F.4), with redundant constraints allowed after choosing an independent local basis. ∎ **P**

This is a characterization, not a method for declaring the desired entropy balance to be a constraint. The microscopic theory must specify \(\mathcal P,V,C_a\) and the reference before applying it. If only a smaller intervention tangent space \(\mathcal T\) is accessible, replace the kernel by \(\mathcal T\); restricting it by the equation \(dS_{\rm gen}=0\) would be circular.

For a fixed finite algebra \(\mathcal M=\bigoplus_zM_{n_z}\), use the trace that is ordinary matrix trace in each block. Let \(L=L^\dagger\in Z(\mathcal M)\) be an independently specified edge-entropy observable and put
\[
\mathcal S(\rho)=S_{\mathcal M}(\rho)+\operatorname{Tr}(\rho L).
\]
For a faithful reference, all Hermitian algebra tangents obeying normalization and independent expectation constraints
\[
\operatorname{Tr}X=0,\qquad
\operatorname{Tr}(Q_aX)=0
\tag{F.5}
\]
are admissible for sufficiently small positive and negative parameter. Proposition F.1 becomes the exact operator criterion
\[
\boxed{K_\sigma+L\in
\operatorname{span}_{\mathbb R}\{I,Q_1,\ldots,Q_r\}.}
\tag{F.6}
\]

If an operational algebra excludes some Hermitian directions, (F.6) holds after projection to that algebra. If central probabilities are fixed, include their projectors among the constraints. With no charges and \(L=0\), stationarity requires the maximally mixed algebra state. With fixed sector probabilities only, it requires maximally mixed conditional states. The edge multiplicity modifies sector weights; it does not remove the conditional requirement. **P**

A useful failure certificate is
\[
R=P_{\mathcal T}(K_\sigma+L).
\]
For the Hilbert–Schmidt metric on a specified tangent space, \(R\neq0\) gives a normalized admissible direction \(X=R/\|R\|_2\) with
\[
d\mathcal S(X)=\|R\|_2>0.
\tag{F.7}
\]
The norm depends on the chosen tangent normalization; its vanishing does not. This is the diagnostic used below.

**Regularity matters.** At a boundary state, entropy derivatives may be singular and a two-sided tangent space may not exist. Holding the exact total energy at a nondegenerate ground-state minimum permits only that ground state, so its entropy stationarity would be vacuous. On pure-state rays the energy differential itself vanishes at a ground state: imposing only \(dE=0\) there falsely treats every first-order ray direction as an integrable fixed-energy direction. The level set is singular and higher-order energy constraints matter. We use faithful reduced states and explicit positive paths, and never replace this issue by a formal gradient count.

## F4. The strongest independent positive theorem obtained

**Proposition F.2 — Constrained code-entropy maximum.** Fix \(\mathcal M,L\), and self-adjoint charge observables \(Q_a\in\mathcal M\), independently of the state to be selected. For real multipliers \(\lambda_a\), define
\[
\sigma=\frac{\exp(L-\sum_a\lambda_aQ_a)}{Z},
\qquad
Z=\operatorname{Tr}_{\mathcal M}\exp(L-\sum_a\lambda_aQ_a).
\tag{F.8}
\]
On all algebra states having the same \(Q_a\) expectations as \(\sigma\),
\[
\boxed{\mathcal S(\sigma)-\mathcal S(\rho)
=D_{\mathcal M}(\rho\Vert\sigma)\geq0.}
\tag{F.9}
\]
Equality holds only for \(\rho=\sigma\). Thus \(\sigma\) is stationary and the unique global maximum on this affine constraint set. Its constrained Hessian is
\[
\delta^2\mathcal S(X,X)=-g_\sigma(X,X)<0
\]
for every nonzero allowed tangent. **P**

**Proof.** Insert
\(\log\sigma=L-\sum_a\lambda_aQ_a-\log Z\)
in relative entropy. Equal charge expectations cancel the linear terms and leave (F.9). For a linear state path the edge term has no second derivative, and (F.3) gives the Hessian. For any curved path inside the same affine constraints, the first derivative paired with its acceleration also vanishes by (F.6). ∎

No commutativity of the \(Q_a\) is required for this mathematical proof. To interpret them as independently conserved quantities of a chosen Hamiltonian requires a separate physical account; the examples here use commuting energy and number charges. The statistical choice of ensemble and the ability to prepare its states remain inputs. The maximum-entropy prescription itself is established statistical mechanics, not a new gravitational postulate; see the primary [Jaynes paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.106.620). **L/A**

### Why the positive example is not a fitted area penalty

For maximally entangled edge ancillas of actual integer dimensions \(d_z\), the regional edge density is \(I_{d_z}/d_z\), so
\[
L=\bigoplus_z(\log d_z)I_{n_z}.
\]
If \(H_{\rm phys}=\bigoplus_z(H_z\otimes I_{d_z})\) and similarly for \(N\), the ordinary physical Gibbs density
\[
\rho_R^*=
\frac{\exp[-\beta H_{\rm phys}-\mu N_{\rm phys}]}{Z_{\rm phys}}
\]
belongs to the encoded regional family. Its logical sector weights are
\[
p_z^*=\frac{d_z\,\operatorname{Tr}e^{-\beta H_z-\mu N_z}}
{\sum_y d_y\,\operatorname{Tr}e^{-\beta H_y-\mu N_y}}.
\tag{F.10}
\]
The factor \(d_z\) counts physical edge states; it was not inferred from a target curvature response. The logarithm of this count produces \(L\). If arbitrary nonmaximal edge densities \(\chi_z\) are fixed instead, the entropy theorem still applies with \(L_z=S(\chi_z)\), but a physical Gibbs interpretation additionally needs their edge Hamiltonian/constraint prescription. **P/A**

This realizes a nontrivial entropy maximum at fixed supplied geometry and charges. It does not show that the critical-chain vacuum is thermal with respect to its regional physical energy, that an area is \(\log d_z/\eta\), or that any \(d_z\) was selected by the microscopic chain. These are limitations of the mechanism.

### What remains when geometry can vary

Suppose \(q\) is an independent smooth geometric coordinate with a fixed algebra identification on the patch, and \(L(q),Q_a(q)\) are independently constructed. At the conditional ensemble (F.8), along joint variations one obtains
\[
d\mathcal S
=\sum_a\lambda_a\,d\langle Q_a\rangle
+\operatorname{Tr}\sigma
\left(dL-\sum_a\lambda_a\,dQ_a\right).
\tag{F.11}
\]
This follows directly from \(dS=\operatorname{Tr}K\,d\rho\), including the explicit \(q\)-variation of the observables. Consequently, at fixed charges and volume, the **additional necessary condition** is
\[
\operatorname{Tr}\sigma
\left(dL-\sum_a\lambda_a\,dQ_a\right)=0
\quad\text{on the allowed geometric tangents.}
\tag{F.12}
\]
At fixed multipliers this one-form is \(d_q\log Z\); cyclicity of the trace proves the derivative even for noncommuting operators. A Gibbs maximum in the density matrix alone does not impose (F.12). An independently supplied mechanical equilibrium principle might do so, but no physical model here identifies this force condition with the weighted spectral curvature relation. **P/O**

Stationarity, a strict entropy maximum and dynamical attraction are separate claims. Proposition F.2 proves the first two on its stated domain. No bath, mixing mechanism or convergence in time is inferred; nonequilibrium dynamics is outside WP13's scope.

## F5. Exact error correction provides a decomposition, not equilibrium

The general operator-algebra structure and its entropy formula are established in [Harlow, §§5.1–5.3](https://arxiv.org/html/1607.03901v2). We use a particularly transparent finite encoding and prove its identities directly; there is no claim to have rediscovered that theorem. **L**

Let
\[
\mathcal H_{\rm code}=\bigoplus_z\mathcal H_{a_z},
\quad
\mathcal H_A=\bigoplus_z(\mathcal H_{a_z}\otimes\mathbb C^{d_z}),
\quad
\mathcal H_{\bar A}=\bigoplus_z\mathbb C^{d_z}.
\]
The isometry is
\[
V|z,i\rangle=
\frac1{\sqrt{d_z}}\sum_{e=1}^{d_z}
|z,i,e\rangle_A|z,e\rangle_{\bar A}.
\tag{F.13}
\]
It reconstructs \(\bigoplus_zM_{n_z}\) on \(A\); the commutant on this code is its centre, reconstructed on \(\bar A\). Logical operators have a direct physical realization \(O_z\otimes I_{d_z}\). Central projectors are accessible on either side. This is complementary recovery for the declared algebra; the complement is intentionally only a sector/edge register.

For a logical block density \(r_z=p_z\rho_z\), tracing the complement gives
\[
\rho_A=\bigoplus_z p_z\rho_z\otimes\frac{I_{d_z}}{d_z}.
\tag{F.14}
\]
Off-diagonal sector coherences, if present in the global code state, are absent from its restriction to this algebra and from \(\rho_A\). Its eigenvalues are \(p_z\lambda_{zj}/d_z\), each repeated \(d_z\) times. Therefore
\[
\boxed{S(\rho_A)=
\underbrace{-\sum_zp_z\log p_z}_{\text{centre}}
+\underbrace{\sum_zp_zS(\rho_z)}_{\text{conditional logical}}
+\underbrace{\sum_zp_z\log d_z}_{\text{edge}}.}
\tag{F.15}
\]

For any two faithful logical algebra states with this **same** encoding,
\[
D(\rho_A\Vert\sigma_A)=D_{\mathcal M}(\rho\Vert\sigma).
\tag{F.16}
\]
To prove it, subtract the logarithms blockwise; the identical edge terms cancel, and tracing their normalized densities returns the algebraic trace. If the encoding or edge states vary between the two arguments, the stated cancellation no longer follows.

For a fixed reference \(\sigma\),
\[
V^\dagger(K_{\sigma_A}\otimes I)V=K_{\sigma,\mathcal M}+L.
\tag{F.17}
\]
The edge term follows by tracing \(-\log(I_{d_z}/d_z)\). Equations (F.15)–(F.17) entail
\[
dS_A(X)=\operatorname{Tr}[(K_{\sigma,\mathcal M}+L)X],
\]
not its vanishing. A central \(L\) has \([L,O]=0\) for every \(O\in\mathcal M\). It affects entropy when sector probabilities change but generates **trivial intrinsic modular automorphisms** on that algebra. It cannot by itself generate a boost or translation.

The [JLMS relation](https://arxiv.org/html/1512.06431v1), equations (1.2)–(1.4), concerns an existing semiclassical bulk/boundary dictionary, with gravitational area and bulk modular contributions and controlled perturbative scope. Its relative-entropy equality cancels the area terms; it is not a constraint setting the total modular charge to zero. Our exact finite identities test the algebraic distinction without presupposing a holographic geometry. **L/P**

### Finite density-matrix experiment

Each sector's logical system is a four-site chain block with Fock dimension 16. We choose \(d_0=2,d_1=3\), so \(V:\mathbb C^{32}\to\mathbb C^{80}\otimes\mathbb C^5\). The logical reference in each sector is the reduced half-filled chain vacuum; sector probabilities are \(p=(0.4,0.6)\). These edge probabilities remove an unnecessary centre imbalance, leaving a pure conditional-state obstruction.

The implementation constructs the full isometry, encodes the density matrix and takes an actual partial trace. It also evaluates the full physical matrix logarithm; it does not obtain the modular-compression check by substituting (F.17).

| Diagnostic | Computed value |
|---|---:|
| Isometry error | \(1.26\times10^{-15}\) |
| Direct partial trace versus (F.14) | \(8.60\times10^{-17}\) |
| Centre entropy | 0.6730116670 |
| Conditional logical entropy | 1.1868170226 |
| Edge entropy | 0.9364262454 |
| Physical regional entropy | 2.7962549350 |
| Decomposition error | \(2.89\times10^{-15}\) |
| Modular compression error | \(1.65\times10^{-11}\) |
| Relative-entropy equality error | \(5.34\times10^{-16}\) |

Nevertheless, a normalized Hermitian number-preserving logical density tangent \(X\), projected orthogonally to \(I,H_B,N_B\), and used identically in both sectors has
\[
\boxed{dS_A(X)=1.8936276722\neq0.}
\tag{F.18}
\]
The central finite difference gives 1.8936244181. Energy and number derivatives are below \(3\times10^{-14}\); all centre probabilities, links, volumes and edge multiplicities are unchanged. The exact positive density interval is approximately
\[
-2.05483\times10^{-4}<t<7.08414\times10^{-5}.
\]
The test uses \(t=1.41683\times10^{-6}\). Algebraic and physical BKM values are both 4147.8964253 within \(1.1\times10^{-8}\). The finite interval is obtained by whitening the density, not by clipping failed eigenvalues. This is a nonstationarity counterexample **inside** an exact code satisfying the entropy and relative-entropy identities. **N/P**

For a separate centre-only control, take the same logical state in both sectors, \(p=(1/2,1/2)\), and \(dp=(1,-1)\). All energy and number expectations stay fixed, whereas
\[
dS_A=\log(2/3)=-0.4054651081.
\]
If the operation class fixes central probabilities, this latter direction is excluded; (F.18) survives. The choice of operation class is material, but fixing the centre does not resolve the obstruction.

### Positive ensemble control on the same code

Use the independently specified four-site hopping \(H_B\), number \(N_B\), \(\beta=0.8\), \(\mu=0.2\), and the physical edge multiplicities already chosen. Equation (F.10) still gives \(p=(0.4,0.6)\). The density is now Gibbs rather than the reduced vacuum. In the two-sector number-preserving Hermitian algebra, the real dimension is
\[
2\sum_{q=0}^4\binom4q^2=140.
\]
Normalization, total mean energy and total mean number leave 137 independent tangent directions. A complete orthonormal basis, followed by an explicit null-space construction, yields:

| Diagnostic | Computed value |
|---|---:|
| Maximum absolute stationarity component | \(6.22\times10^{-15}\) |
| Minimum BKM eigenvalue on constrained tangents | 8.220776629 |
| Maximum BKM eigenvalue | 356.3000217 |
| Example exact constrained entropy second derivative | −50.21868005 |
| Independent finite-difference second derivative | −50.21940397 |
| Entropy-deficit/relative-entropy identity error | \(3.24\times10^{-16}\) |

The full constrained Hessian is negative definite. The code supplies real stationary statistical states; it supplies no reason to identify them with the chain vacuum or a gravitational vacuum. **N/P/A**

## F6. Gaussian vacuum tangents at independently fixed energy and number

For the infinite uniform hopping chain \(H=-\sum_i(c_i^\dagger c_{i+1}+{\rm h.c.})\), its half-filled vacuum covariance restricted to \(n\) sites is
\[
C_{ij}=\frac12\operatorname{sinc}\!\left(\frac{i-j}{2}\right),\qquad
(h_B)_{ij}=-\delta_{i,j+1}-\delta_{i,j-1},
\]
with \(\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)\). The physical link geometry and time normalization are supplied; the covariance is calculated from occupied momenta.

Every Hermitian matrix \(0<C<I\) defines a faithful number-conserving Gaussian state. Its entropy and modular matrix are
\[
S(C)=-\operatorname{tr}[C\log C+(I-C)\log(I-C)],\qquad
k=\log(I-C)-\log C.
\tag{F.19}
\]
Thus
\[
dS_C(X)=\operatorname{tr}(kX),\qquad
dN=\operatorname{tr}X,\qquad
dE_B=\operatorname{tr}(h_BX).
\]
Project \(k\) onto the complement of \(\operatorname{span}\{I,h_B\}\). The resulting normalized \(X\) is a direction in the **whole Hermitian covariance tangent space**, not a few preselected amplitudes. Its number and energy expectation constraints hold exactly along \(C+tX\).

| Sites | \(\|P_\perp k\|_2\) | Relative gradient norm | Entropy gain of same-\((E_B,N)\) Gibbs maximum |
|---:|---:|---:|---:|
| 2 | 0 | 0 | roundoff |
| 3 | 0 | 0 | roundoff |
| 4 | 0.9468138361 | 0.144331 | 0.0435108445 |
| 6 | 2.9638171485 | 0.241529 | 0.1254459798 |
| 8 | 5.4899272594 | 0.288356 | 0.2162908950 |
| 10 | 8.4395135442 | 0.315889 | 0.3086640680 |

The smallest blocks accidentally have modular matrices proportional to the local hopping matrix. They are retained as positive exceptions rather than removed from the sweep. From four sites onward the regional vacuum is not a stationary entropy point on this domain. The comparison Gibbs state is independently determined by its energy constraint, not by an entropy-residual fit; at half filling its number multiplier is zero. Its entropy gain equals \(D(C_{\rm vac}\Vert C_{\rm Gibbs})\), as Proposition F.2 requires. **N**

To verify genuine paths, let \(Y=C^{-1/2}XC^{-1/2}\). Positivity of \(C+tX\) is equivalent to \(1+t\lambda_i(Y)>0\), and the second condition \(I-C-tX>0\) gives a second interval. Their intersection is the exact faithful covariance interval. It is recorded for every counterexample, together with the finite-difference step. For \(n=4\) it is
\[
(-0.0504211823,\;0.4744231426);
\]
the derivative is 0.9468138361 analytically and 0.9468141612 by symmetric difference. At \(n=10\) the interval is much narrower on its negative side,
\[
(-1.38053\times10^{-6},\;0.0092408668),
\]
and the step is \(2.76106\times10^{-8}\). No eigenvalue clipping is used. Increasing size is a finite diagnostic, not a uniform continuum theorem about these increasingly narrow full-state neighborhoods.

The Gaussian entropy Hessian is independently available:
\[
-d^2S_C(X,X)=\sum_{ij}|X_{ij}|^2
\left[
\frac{\log c_i-\log c_j}{c_i-c_j}
+\frac{\log(1-c_i)-\log(1-c_j)}{(1-c_i)-(1-c_j)}
\right]>0.
\tag{F.20}
\]
It is the pullback BKM metric on this family. At \(n=4\) the tested direction has value 14.49049369. Positivity of this metric does not set the first derivative to zero.

**Physical domain qualification.** \(H_B\) is an independently specified regional energy observable. It is not separately conserved while the block remains coupled to the rest of the infinite chain. Holding its expectation fixed is an energy-budget preparation constraint; it is not a claim about a freely isolated time evolution. Number-conserving states commute with total number, but their fixed mean number need not be a sharp charge sector. The varied statistical states may require reservoirs/preparation operations; we do not claim that every tangent is generated by an energy-preserving unitary on the reference alone. The geometric response is zero because links and the operational volume \(V=n\) are fixed. Taking any predeclared \(\eta\), for example \(\eta=1\), leaves the residual equal to \(dS\); no area coefficient can cancel it here.

## F7. Mechanisms A–E: what survives the tests

### A. Modular constraint balance

If independently established physical constraints imply that \(K_{\rm geom}+K_{\rm matter}\) lies in the annihilator of the fixed-volume domain, stationarity follows by Proposition F.1. A first-class gauge generator could supply such a relation only after its physical action, constraint surface and relation to the regional modular operator are derived.

Neither internal SU(2) invariance, the code's central \(L\), nor (F.17) provides that constraint. In particular a central entropy operator is a state-counting term; its centrality removes intrinsic automorphisms instead of proving a Hamiltonian constraint. Defining a constraint \(K_{\rm geom}+K_{\rm matter}=0\) without an independent gauge mechanism merely inserts the desired answer. **P/O**

For the intended spectral identification the sign is fixed:
\[
d\langle K_{\rm geom}\rangle=\eta\,dA|_V
=-2\pi\eta\,d\mathcal S_{\rm spec}[w_B].
\tag{F.21}
\]
This is a required independent map, not the definition of \(L\). If it existed and the total modular expectation were stationary, then
\[
d\langle K_{\rm matter}\rangle
=2\pi\eta\,d\mathcal S_{\rm spec}[w_B].
\]
The present code derives neither (F.21) nor a relation between \(\log d_z\) and an independently measured area.

### B. Constrained quantum statistical mechanics

Proposition F.2 supplies a strict maximum with independent \(H,N\) and an actual edge-state counting measure. It establishes more than a formal first law. Its physical prerequisites are substantive: the chosen Hilbert/algebra structure, edge extension, statistical constraints and thermal preparation.

A full-system Gibbs maximum also fails to imply a regional maximum. The code tests a faithful six-site Gibbs covariance \(C_\Gamma=(I+e^{1.4h_\Gamma})^{-1}\). A Gaussian tangent preserves the **total six-site** hopping energy and number exactly, so the total entropy derivative vanishes, while a four-site regional entropy derivative is \(2.0782910043\), with symmetric-difference value \(2.0783034367\). The faithful covariance interval is \((-0.2323490144,0.2228397691)\). This is a stronger control than merely fixing \(H_B\); the total charges here are those of the actual finite Hamiltonian. Regional entanglement has its own tangent condition even when conventional thermodynamics works globally.

### C. Operator-algebra error correction

The exact construction supplies the centre/logical/edge decomposition, complementary recovery, modular compression and relative-entropy equality. Equations (F.18) and the centre-only direction prove that all these structures can coexist with nonstationarity. The additional condition required is precisely (F.6) on the physically allowed domain, or an independently derived coupled geometric analogue. A code is a useful entropy architecture, not a sufficient equilibrium mechanism.

### D. Compatible local vacua and overlaps

Take the six-site restriction of the infinite-chain covariance and two overlapping four-site regions, \(A=\{0,1,2,3\}\), \(B=\{2,3,4,5\}\). Embed the regional modular gradient into the six-site space and project it off total \(I,h_\Gamma\). This produces one actual positive Gaussian family, so its two marginals agree on their overlap by construction.

The overlap discrepancy is exactly zero, but the entropy derivatives are
\[
dS_A=4.2132354455,\qquad dS_B=-3.3186762002.
\]
Number and total finite-patch energy derivatives are below \(10^{-15}\). The positive covariance interval is approximately \((-0.00325067,0.01435153)\). Thus overlap consistency of physical marginals, even with these charge constraints, does not imply stationarity in each region. **N/P**

This does not rule out a stronger vacuum-selection theorem using additional modular inclusion, spectrum, analyticity or dynamics conditions. Those conditions would have to be shown to restrict the variations; an infinite list of overlapping partial traces alone is not enough. A unique selected vacuum can still have nonzero first derivatives toward nearby physical states. Imposing “each marginal is the same vacuum” would freeze or preselect the variation rather than establish the gravitational balance.

### E. Quantum symplectic and variational structure

WP12 already constructs nontrivial protected singlet dynamics and an explicit invariant quench with
\[
dS_{\rm alg}/dt=-0.02697893522
\]
at fixed positive quantum volume and fixed face areas. The spin-half volume is scalar; its level condition removes no state direction. We retain that calculation without rerunning it. A quantum symplectic form determines Hamiltonian vector fields, not an entropy maximum. Moment-map reduction identifies physical directions but supplies no general annihilation of an entropy covector. **P/N, inherited**

The present theorem sharpens the use of symplectic reduction: after deriving the reduced physical tangent space, evaluate \(dS_{\rm gen}\) on it. If the reduced space is smooth, (F.4) applies. If a constraint is singular, has stabilizers or changes rank, it requires a stratum/tangent-cone analysis. None of these mathematical operations supplies the missing equilibrium ensemble.

A relevant constructive precedent is [Chirco–Rovelli–Ruggiero, §§II–IV](https://arxiv.org/pdf/1408.0121). At fixed spin they construct link states proportional to \(\sum_m e^{-\pi\gamma m}|j,m\rangle_{\mathbf n}\otimes|j,m\rangle_{\mathbf n'}\), with thermal marginals proportional to \(e^{-2\pi\gamma\mathbf L\cdot\mathbf n}\), and then impose node gauge invariance by group averaging. Their physical boost interpretation uses an SL(2,\(\mathbb C\)) covariant embedding and the weak simplicity relation \(\mathbf K=\gamma\mathbf L\), in addition to a supplied graph. It is therefore an instructive thermal-state construction, not a derivation of boosts from SU(2) invariance alone. The noncentral spin generator gives genuine modular automorphisms of the link algebra; a central edge-entropy term gives none intrinsically. Gauge projection and fixed-spin link thermality do not by themselves establish the coupled fixed-volume stationarity criterion (F.4), and the cited fixed-spin construction leaves extrinsic semiclassicality open. **L/O**

## F8. Circular ensembles and normalization

A deliberately manufactured control assigns two sector “areas” \(A=(1,2)\) and chooses
\[
p_z(\eta)\propto e^{\eta A_z}.
\]
Then the functional \(H(p)+\eta\langle A\rangle\) is stationary by construction. For \(\eta=0.2\) and \(0.9\) the code obtains residuals below \(4\times10^{-16}\), with different sector probabilities. Any chosen coefficient works. This is a **negative control** showing why a fitted area reward or an area-dependent Boltzmann factor cannot be evidence for microscopic gravity.

The independently given edge multiplicities instead produce \(L=(\log2,\log3)\). For the same arbitrary area assignments their ratios are \(0.693147\) and \(0.549306\); they do not even define a common \(\eta\). Relabeling \(A_z=L_z/\eta\) would manufacture agreement rather than measure it.

The corrected WP11 common-measure result remains
\[
\eta_{\rm ind}=\frac{1-6\xi}{48\pi}J_\epsilon(m)
=\frac1{4\hbar G_{\rm ind}}.
\]
It is a matched supplied-covariance action/replica benchmark, including the nonminimal contact term and common counterterms. There is no \(\eta_{\rm eq}\) measured by this report to compare with it. Positive-norm matter does not create the withdrawn universal negative-coupling obstruction. UV entropy already absorbed into a renormalized gravitational coupling must not be added a second time as edge or matter entropy. No determinant is repeated here.

## F9. Decision, reproduction and next physical requirement

**Obtained:** a necessary and sufficient regular-domain criterion; a strict constrained entropy maximum with an exact relative-entropy deficit; complete constrained BKM verification in a finite supplied code; nonstationary fixed-charge vacuum directions with explicit positivity intervals; and overlap/global-thermal controls. The general Gibbs and code entropy theorems are known mathematics. The contribution here is their explicit combination with the programme's physical-domain test and reproducible separation of sufficient statistical assumptions from insufficient geometric/modular identities.

**Not obtained:** an independently dynamical geometry coupled to this same matter vacuum, a physical family with nonzero geometric and matter responses constrained together, an operational area law for \(L\), or a gravitational stationarity theorem. Gate 5 has a concrete fixed-geometry preparation domain but not the requested coupled state–geometry domain. Gate 6 is passed only as the stated conventional constrained-statistical theorem; **microscopic gravitational equilibrium and Level V remain unestablished.**

The decisive next construction must independently supply both terms in (F.11) and a physical reason for (F.12), while the same state/algebra admits the required modular and spectral geometry. It must permit nontrivial coupled tangents rather than freeze the vacuum or select only entropy-preserving directions. Finding an actual code/constraint mechanism with that property would be new physical progress; repeating a first-law identity would not.

Reproduce from the workspace root:

~~~powershell
python -X utf8 research-history/working-papers/wp13-modular-equilibrium/code/equilibrium_domains.py
~~~

The script writes only its three equilibrium JSON files. It uses NumPy and SciPy, checks positivity without clipping, evaluates the independent full-matrix code identities, and asserts the negative and positive controls. It imports no previous work-package implementation and makes no network calls. Numerical norms depend on the stated finite basis and units; they are not continuum gravitational observables.
