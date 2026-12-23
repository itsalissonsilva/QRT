# WP12G — Modular geometry, matter and holography

28 November 2026. **Outcome:** the constrained tetrahedron supports well-defined regional algebras, central sectors, state replicas and modular response. It does not select a spacetime modular net. An explicit gauge-preserving evolution changes regional entropy while its positive tetrahedral volume and four face areas remain fixed. A separate, clearly supplied 1+1-dimensional critical-matter calibration reproduces the conformal interval weight in its low modular spectrum without fitting a velocity. Neither calculation derives the 3+1-dimensional ball modular Hamiltonian or microscopic gravitational entanglement equilibrium.

Labels: **P** = proved below, without historical priority claimed; **N** = new computed evidence; **L** = imported literature with verification depth in [the source ledger](ledgers/modular_sources.md); **A** = supplied model input; **O** = unresolved. Code and all numerical choices: [modular_matter.py](code/modular_matter.py). Data: [finite common model](data/modular_finite_matter.json), [critical chain](data/modular_chain_calibration.json), [Berry control](data/modular_berry_control.json).

## G1. One finite constrained model, including matter

Use the same four-spin singlet sector as WP12B–C. In the recoupling basis

\[
|0\rangle_g=|s\rangle_{12}|s\rangle_{34},\quad
|1\rangle_g=(|t_+t_-\rangle+|t_-t_+\rangle-|t_0t_0\rangle)/\sqrt3,
\]

the invariant matrices, at \(\hbar=1\), are

\[
Q_{12}=\begin{pmatrix}-3/4&0\\0&1/4\end{pmatrix},\qquad
Q_{13}=\begin{pmatrix}0&-\sqrt3/4\\-\sqrt3/4&-1/2\end{pmatrix}.
\]

Add two matter qubits \(a,b\), transforming trivially under the internal SU(2). This is a genuine common model: the matter interacts with the geometric exchange operators, instead of being an unrelated entropy number. The supplied Hamiltonian is

\[
\begin{split}
H={}&(Q_{12}+0.37Q_{13})\otimes I_a\otimes I_b
+0.4I_g Z_a+0.3I_gZ_b+0.2I_gX_aX_b\\
&+0.31Q_{13}X_a+0.27Q_{12}Z_b .
\end{split}
\]

Identity factors in the second line and matter-only terms are understood. All couplings are fixed before entropy is calculated. Every term preserves the singlet constraint. The reference is the faithful state \(\rho=e^{-0.9H}/\operatorname{Tr}e^{-0.9H}\). Its physical dimension is eight. The four-spin embedding is explicitly constructed from the singlet/triplet vectors, rather than identifying an arbitrary qubit with a tetrahedron by fiat. **A/P**

The mixed reference can be purified without changing any regional result: if \(\rho=\sum_r p_r|r\rangle\langle r|\), add an inaccessible eight-level register \(R\) and take \(|\Psi\rangle=\sum_r\sqrt{p_r}|r\rangle|r\rangle_R\). The code verifies the marginal identity. Regional entropies below are then entanglement entropies of this pure constrained state relative to the declared extended cut. This does not turn the Gibbs preparation into a vacuum or supply a spatial ball. **P/N**

### Regional centre and the extended Hilbert space

Declare accessible the first two spin legs and matter qubit \(a\), with operations commuting with their collective rotation. The two-spin representation is \(V_0\oplus V_1\), each with multiplicity one. Thus

\[
\mathcal A_R=(\operatorname{End}(V_0)^{SU(2)}\oplus
\operatorname{End}(V_1)^{SU(2)})\otimes M_2
\cong M_2\oplus M_2,
\quad Z(\mathcal A_R)\cong\mathbb C\oplus\mathbb C.
\]

The central label is the intermediate charge \(j_{12}=0,1\), not a free qubit accessible to arbitrary regional rotations. In the logical basis write the global state in geometry blocks \(\rho_{jj'}\). Tracing over the other spin pair removes \(j\ne j'\) blocks. Define

\[
r_j=\operatorname{Tr}_b\rho_{jj},\qquad p_j=\operatorname{Tr}r_j,
\qquad \widehat\rho_j=r_j/p_j .
\]

The abstract algebraic density is \(\sigma_R=r_0\oplus r_1\). With the ordinary matrix trace in each accessible block,

\[
S_{\rm alg}=H(p)+\sum_jp_jS(\widehat\rho_j),\qquad
K_R=\bigoplus_j[-\log p_j\,I-\log\widehat\rho_j].
\]

The explicitly chosen spin tensor-product extension instead has

\[
\rho_R^{\rm ext}=\bigoplus_{j=0,1}
\frac{I_{2j+1}}{2j+1}\otimes r_j,
\qquad S_{\rm ext}=S_{\rm alg}+\sum_jp_j\log(2j+1).
\]

This follows by listing eigenvalues \(p_j\lambda_{j\alpha}/(2j+1)\), each repeated \(2j+1\) times. The central Shannon term is retained in both prescriptions. Conditional entropy at fixed charge omits that Shannon term and is a different quantity. The extension's \(p_1\log3\) is a representation-multiplicity edge contribution, not a measured gravitational area entropy. **P**

The regional algebra, trace, charge-preserving interventions and embedding are physical input. Exchanging a charge with a boundary reservoir would enlarge the operation class; it must be declared. A physical constrained Hilbert space is not silently factorized into four faces. This finite realization is consistent with the general boundary-extension logic of [Donnelly–Freidel, §§2.5, 4](https://arxiv.org/pdf/1601.04744), whose gravitational edge variables require a separate gravitational phase space. **L/A**

Numerically,

| Quantity | Value |
|---|---:|
| \((p_0,p_1)\) | \((0.6605436115,0.3394563885)\) |
| Smallest eigenvalue of \(\sigma_R\) | 0.1069163929 |
| \(S_{\rm alg}\) | 1.270868115 |
| \(S_{\rm ext}\) | 1.643799075 |
| \(p_1\log3\) | 0.372930960 |
| Error in the entropy decomposition | \(4.45\times10^{-16}\) |

No small-eigenvalue clipping is used.

## G2. Modular first law and what equilibrium would additionally require

For a faithful algebraic density \(\sigma\), set \(K=-\log\sigma\). For a traceless Hermitian tangent \(a\), differentiating \(-\operatorname{Tr}\rho\log\rho\) at \(\sigma\) gives

\[
dS_\sigma(a)=-\operatorname{Tr}(a\log\sigma)=\operatorname{Tr}(aK).
\]

The derivative of the logarithm follows from its resolvent integral:

\[
D\log_\sigma(a)=\int_0^\infty(\sigma+s)^{-1}a(\sigma+s)^{-1}ds.
\]

Using this derivative twice gives, along any smooth normalized state path with initial tangent \(a\),

\[
D(\rho(t)\|\sigma)=\Delta\langle K\rangle-\Delta S
=\frac{t^2}{2}g_{\rm BKM,\sigma}(a,a)+O(t^3),
\]

\[
g_{\rm BKM,\sigma}(a,a)=\sum_{mn}|a_{mn}|^2
\frac{\log p_m-\log p_n}{p_m-p_n},
\]

with the coincident-eigenvalue value \(1/p_m\). The coefficient is positive; it is not a gravitational kinetic coefficient. **P**

### A necessary condition on the physical variation domain

Let a proposed generalized entropy be \(S_{\rm gen}=S_{\rm UV}(q)+S(\rho_R)\), with geometric variables \(q\) and volume \(V(q)\). Suppose its admissible tangent space includes independent matter directions \((\delta q=0,a)\) at fixed volume. Stationarity on that space requires

\[
\operatorname{Tr}(Ka)=0\quad\hbox{for every allowed matter tangent }a.
\tag{G.1}
\]

This is an annihilator condition, not a consequence of the entropy first law. If all traceless Hermitian perturbations in a factor are allowed, their Hilbert–Schmidt orthogonal complement consists of scalar matrices; hence \(K\) must be scalar and the reference maximally mixed on that factor. For \(\bigoplus_jM_{d_j}\) at fixed central weights, unrestricted conditional state variations force each \(K_j=c_jI_j\), equivalently each conditional density is maximally mixed. If central weights can also vary independently, then the constants \(c_j\) must be equal for the algebraic trace convention. Thus \(p_j\propto d_j\). In an extension with multiplicities \(m_j\), the additional edge derivative shifts the constants by \(\log m_j\), and stationarity instead gives \(p_j\propto m_jd_j\). **P**

If energy or charges are fixed, the allowed tangents are smaller; Gibbs-form modular Hamiltonians can lie in the span of those constraint gradients. On a unitary orbit alone, \(\delta\rho=-i[A,\rho]\), a full entropy is constant for kinematic reasons and does not imply attraction to equilibrium. In gravitational entanglement equilibrium, matter and geometry variations must be correlated by additional physics or constrained in an independently justified way. Choosing only directions that solve the desired entropy equation is circular. Jacobson's small-ball vacuum hypothesis supplies a special domain and a UV/IR split; equation (G.1) explains why it cannot be applied to every unconstrained finite perturbation. **P/O**

### Fixed-volume, nonstationary entropy in the common model

Use the independent gauge-preserving quench

\[
H_q=Q_{13}Y_aX_b+0.17I_gY_aZ_b,\qquad
\rho(t)=e^{-itH_q}\rho e^{itH_q}.
\]

The positive quantum tetrahedral volume, with area vectors \(E_i=\kappa J_i\), is

\[
\widehat V=\sqrt{\frac29\kappa^3|\widehat T|},\quad
\widehat T=\frac{[Q_{12},Q_{13}]}{i\hbar},\quad
\operatorname{spec}\widehat T=\left\{-\frac{\sqrt3}{4}\hbar^3,
+\frac{\sqrt3}{4}\hbar^3\right\}.
\]

Therefore \(\widehat V=v_0I_g\) on this two-dimensional sector. In the numerical units \(\kappa=\hbar=1\), \(v_0=0.3102016197\). Each face area is \(\sqrt3/2\), also fixed. These are quantum operator facts; the spin-1/2 state is not a controlled classical tetrahedron with sharply reconstructed lengths. **P**

Nevertheless,

\[
\left.\frac{dS_{\rm alg}}{dt}\right|_0=-0.02697893522,
\qquad
\left.\frac{dS(\rho_a)}{dt}\right|_0=-0.02625187345.
\]

The independent central finite difference agrees with the first value within \(2.3\times10^{-12}\). At \(t=0.0025\), \(2D/t^2=0.0131209901\), approaching the calculated BKM norm \(0.0133166880\); the residual is 1.47%, consistent with a finite \(O(t)\) correction. The exact relative-entropy identity holds below \(2\times10^{-16}\); volume changes stay below \(3\times10^{-17}\). **N**

This falsifies the inference “protected singlets + fixed quantum volume + entropy first law imply entanglement equilibrium.” It does **not** falsify Jacobson's theorem: there is no local maximally symmetric vacuum, continuum causal diamond, universal UV area coefficient or admissible gravitational variation domain here. The internal \(j_{12}\) cut is not asserted to be the boundary of a spatial ball. Fixed area of the four physical faces does not define the geometry of every algebraic cut. **P/O**

### Physical equilibration versus entropy maximization

A positive control supplies an actual quantum Markov mechanism. On a matter qubit let \(\tau\propto\exp[-0.7(0.4Z+0.25X)]\) and

\[
\mathcal L(\rho)=\tau\operatorname{Tr}\rho-\rho,
\quad \rho_t=e^{-t}\rho_0+(1-e^{-t})\tau.
\]

The reset channel is completely positive and trace preserving; its Poisson jump construction gives the stated semigroup. It has a unique attractive stationary state. For observables, the resetting projection is orthogonal in the \(\tau\)-weighted inner product, so this simple generator satisfies the corresponding detailed-balance symmetry. Data processing makes \(D(\rho_t\|\tau)\) nonincreasing. The experiment obtains \(0.519988\) at time zero and \(6.01\times10^{-8}\) at time eight. This is genuine equilibration with a **supplied bath, target, clock and rate**, which can act on the matter factor while preserving the geometric singlet constraint. It supplies no equation tying the bath to a geometric area or Regge curvature. **A/P/N**

## G3. A matter modular weight tested after constructing the state

For a separate supplied infinite hopping chain,

\[
H_m=-t_0\sum_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i),
\quad \epsilon(k)=-2t_0\cos k,
\]

the half-filled ground covariance on an interval of \(L\) sites is

\[
C_{ij}=\begin{cases}1/2&i=j,\\
\sin[\pi(i-j)/2]/[\pi(i-j)]&i\ne j.
\end{cases}
\]

Gaussian reduction then gives the exact one-body modular matrix
\(h=\log[(I-C)C^{-1}]\). This is computed from the covariance at 90-digit precision; the smallest covariance eigenvalue is about \(10^{-35}\) at \(L=48\), so clipping in ordinary precision would be unacceptable. Physical velocity comes from the independently known dispersion, \(v_F=2t_0\) in lattice units. The conformal prediction is

\[
K_{\rm CFT}=\frac{2\pi}{v_F}\int_0^L
\frac{x(L-x)}L\,T_{00}(x)\,dx+\text{constant}.
\]

Its nearest-neighbor matrix at \(t_0=1\) has off-diagonal entries
\(-\pi i(L-i)/L\), \(i=1,\ldots,L-1\). No coefficient, velocity or interval size is fitted. The test compares the eigenvalues satisfying \(|\varepsilon|<3\), using the same threshold at every size. **A/P/N**

| Interval sites | Low modular modes | Maximum relative low-mode error | Full matrix relative error |
|---:|---:|---:|---:|
| 8 | 2 | 0.003430 | 0.04034 |
| 16 | 4 | 0.000891 | 0.05108 |
| 24 | 4 | 0.000402 | 0.05388 |
| 32 | 4 | 0.000228 | 0.05505 |
| 48 | 4 | 0.000102 | 0.05601 |

The low-mode discrepancy decreases while full matrix norm agreement does not. This matters: the exact lattice modular Hamiltonian retains longer hoppings. The conformal limit is an infrared statement. The analytic continuum treatment must combine all hoppings, as explicitly derived by [Eisler–Tonni–Peschel, §§II–III](https://arxiv.org/pdf/1902.04474). Our low-spectrum numerical result is consistent with that theorem; it is not a proof of operator-norm convergence. The covariance commutes with the parabolic tridiagonal matrix to below \(5\times10^{-17}\) in the normalized numerical test. **N/L**

This chain is a declared calibration of a possible matter ingredient. It is not a spatial refinement of the eight-dimensional model, and its lattice geometry is supplied. No claim joins these two successes into a common 3+1 continuum. In particular it does not derive

\[
K_B=\frac{2\pi}{\hbar}\int_B\frac{\ell^2-r^2}{2\ell}T_{00}\,d^3x+c.
\]

That ball formula requires a suitable relativistic conformal vacuum and the continuum geometrical identification. Nonconformal theories generally need additional modular terms. The chain checks normalization against its physical time; there is no independently established equality of modular, spin-network transport and gravitational lapse times. **O**

## G4. Half-sided modular geometry remains a separate theorem gate

For a faithful finite state on \(M_d\), its intrinsic standard representation is Hilbert–Schmidt space with \(\Omega=\sqrt\rho\), \(\Delta=L_\rho R_{\rho^{-1}}\). A proper subalgebra \(N\) has cyclic span of dimension \(\dim N<d^2\). Having its own faithful density does not make it cyclic on the ambient GNS space. Padding a reduced logarithm with zeros would not repair this defect. **P**

The exact imported result needed for a negative half-sided inclusion is: \(N\subset M\) on a common Hilbert space, a common cyclic and separating vector (or the precise common faithful normal semifinite weight setup), and

\[
\Delta_M^{it}N\Delta_M^{-it}\subset N\quad(t\le0).
\]

Then the difference \((\log\Delta_N-\log\Delta_M)/(2\pi)\) on the intersection of its domains is essentially self-adjoint with positive closure \(P\), and

\[
\Delta_M^{it}e^{isP}\Delta_M^{-it}=e^{i e^{-2\pi t}sP}.
\]

This is [Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061). Properness is required for a nontrivial translation. Relative-commutant cyclicity and additional intersections/conjugation relations enter stronger conformal-net or multidirectional reconstructions; one inclusion does not supply them. **L**

The WP5–WP7 obstruction is retained with its hypotheses: if an expectation \(E:M\to N\) is bimodular and preserves \(\omega\), then

\[
\langle y\Omega,(x-E(x))\Omega\rangle=0\quad(y\in N).
\]

Cyclicity for \(N\) and separation for \(M\) force \(x=E(x)\), hence \(N=M\). Group averaging does not bypass this argument. Its application requires preservation of the **same** state; arbitrary projections or Petz recovery maps are not necessarily expectations. In finite dimensions a bounded \(P\) obeying the displayed dilation law must be zero by invariance of operator norm. **P**

The WP12 finite algebras consequently provide no positive modular translations or common-standard local net. Changing to large spins or many vertices does not establish the needed singular continuum limit. WP10's optical/BW agreement and WP11's fixed-target matter bracket remain supplied-geometry calibrations, not a proof that \(g_{\rm spin}=g_{\rm spectral}=g_{\rm modular}\) in this model. **O**

## G5. Modular Berry data contain more than entropy, but do not fix a spacetime

For a smooth faithful family with spectral projectors \(P_\alpha(\lambda)\), the modular zero-mode projection is

\[
\mathcal P_0(X)=\sum_\alpha P_\alpha XP_\alpha.
\]

An eigenframe \(U(\lambda)\) is ambiguous under rotations within those blocks. Its projected connection \(\mathcal P_0(U^\dagger dU)\) therefore has a commutant-valued gauge freedom. Degeneracy crossings require new charts. Comparing different regions additionally requires compatible embeddings of their algebras; it is not defined by a list of density spectra alone. The spacetime interpretation of the region-dependent construction in [Czech–Lamprou–McCandlish–Sully](https://arxiv.org/html/1712.07123v2) uses particular CFT and holographic hypotheses. **P/L**

The code supplies a deliberately weaker negative control: keep spin geometry fixed and let one matter density have eigenvalues \((3/4,1/4)\), with its positive Bloch eigenvector

\[
|n_+\rangle=\cos(\theta/2)|0\rangle+e^{i\phi}\sin(\theta/2)|1\rangle.
\]

Its eigenline Berry connection is \(i\langle n_+|dn_+\rangle=-\sin^2(\theta/2)d\phi\), and its curvature is \(-\tfrac12\sin\theta\,d\theta\wedge d\phi\). A latitude has holonomy \(-\pi(1-\cos\theta)\). Overlap products at 32–2048 segments converge to that value at \(\theta=0.8\), while every entropy and modular eigenvalue stays constant. **P/N**

This is modular-*eigenspace* Berry transport for a state family, not the full region-zero-mode gravitational construction. It illustrates both lost eigenbasis information and the failure of nonzero Berry curvature to imply spatial curvature. No equality to the tetrahedral KKS form or to Regge holonomy has been shown. **O**

## G6. Entanglement connectivity, holography and prior art

Van Raamsdonk's [entanglement-connectivity argument](https://arxiv.org/abs/1005.3035) concerns states with an established gravitational dual. It motivates testing correlations against an independently reconstructed geometry, rather than defining a geometric area from entropy. In this finite model no asymptotic boundary theory, holographic code subspace, extremal-surface prescription or gravitational saddle has been derived. Thus \(S(A)=\operatorname{Area}(\gamma_A)/(4\hbar G)\) is not presently a testable prediction. A tensor-network rank/min-cut upper bound remains an information capacity bound. **L/O**

Close existing programmes must constrain any novelty claim:

* [Bianchi–Myers](https://arxiv.org/abs/1212.5183) already proposed a broad smooth-spacetime entanglement-area hypothesis, supported by several quantum-gravity settings. This is conjectural context, not a derived law for every spin state.
* [Chirco–Rovelli–Ruggiero, §§II–IV](https://arxiv.org/pdf/1408.0121) construct thermal link/spin-network states using Lorentz representation and simplicity data, with a chosen Bisognano–Wichmann analogue. Those additional boost/simplicity structures are absent in the present protected SU(2) sector; putting them in would be a new physical assumption.
* [Baytaş–Bianchi–Yokomizo, §§2–3](https://arxiv.org/pdf/1805.05856) use Bell-network entanglement to correlate polyhedra. Their distinction between vector geometries and shape-matched Regge geometries is essential: back-to-back normals do not in general enforce shared-face shape equality. Entanglement-assisted gluing is therefore not novel to WP12, and does not alone supply gravitational dynamics.

Failure to obtain holography does not obstruct the conditional local thermodynamic route of WP12F. Its remaining issue is the independent microscopic equilibrium domain and the 3+1 matter modular regime, not an RT formula.

## G7. Stage and gate assessment

| Target | Result |
|---|---|
| Stage 5 regional matter/modular response in the constrained model | Explicit model, faithful state, charge sectors, purification and quench computed |
| Algebraic versus extended entropy | Exact decomposition, independently checked |
| Fixed-volume microscopic equilibrium | Not generic; explicit finite nonstationarity certificate |
| Actual dissipative equilibration | Supplied reset mechanism works; no gravitational equation follows |
| Conformal modular weight | Low-spectrum 1+1 calibration passes without fit; 3+1 spin-derived ball absent |
| Modular causal symmetry | No selected HSMI or geometric modular flow in the finite model |
| Modular Berry curvature | Nontrivial matter eigenline example; no spatial-curvature identification |
| Holography | No justified setting; no RT claim |
| Gate 7 | Remains a physical hypothesis; mathematical necessary conditions now explicit |

Reproduce with `python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/modular_matter.py`. The script performs 13 substantive checks and writes only new WP12 data. It includes the shared WP11 continuum consistency rerun described in WP12I.
