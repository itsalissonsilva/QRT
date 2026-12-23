# Modular relativity and compatibility with genuine resource geometry

Canonical **Theorems V and VI**. Mathematical proofs and exact obstruction certificates are in [the proof note](../proofs/operational_modular_theorems.md); [Audit 3](../audits/Audit_3_modular_reconstruction.md) and [Audit 4](../audits/Audit_4_physical_modular_first_law.md) distinguish imported results from physical premises. **D** denotes a proved implication, **L** an inspected imported theorem, **C** a physical application with unverified premises, **R** a specified realization, **N** actual computation, **O** obstruction and **H** an open physical hypothesis.

## F1. Standard objects and the canonical affine theorem

For a standard pair \((M,\Omega)\), \(S_Mx\Omega=x^*\Omega\) closes to \(S_M=J_M\Delta_M^{1/2}\). Our convention is \(\sigma_t^M=\operatorname{Ad}\Delta_M^{it}\). The positive operator \(\Delta_M\), antiunitary \(J_M\), standard generator \(-\log\Delta_M\), and a state modular Hamiltonian \(K=-\log\sigma\) are distinct. In the Hilbert–Schmidt representation of a faithful matrix density, \(\Delta=L_\sigma R_{\sigma^{-1}}\), so \(-\log\Delta=L_K-R_K\). A type-III regional algebra has no intrinsic reduced density matrix.

**Theorem V(a), imported affine reconstruction [L/C].** Let \(N\subset M\) share a cyclic separating vector and suppose

\[
\Delta_M^{it}N\Delta_M^{-it}\subset N\quad(t\le0).
\]

On \(\operatorname{Dom}\log\Delta_N\cap\operatorname{Dom}\log\Delta_M\), the symmetric logarithm difference is essentially self-adjoint, and

\[
P={1\over2\pi}\overline{\log\Delta_N-\log\Delta_M}\ge0,
\qquad U(a)=e^{iaP}.
\tag{V.1}
\]

It fixes \(\Omega\), satisfies

\[
\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a),\quad
J_MU(a)J_M=U(-a),\quad
N=U(1)MU(-1),
\tag{V.2}
\]

and \(U(a)MU(-a)\subset M\) for \(a\ge0\), \(J_NJ_M=U(2)\), \(\Delta_M^{-it}\Delta_N^{it}=U(e^{2\pi t}-1)\). Properness is equivalent to \(P\ne0\). These are the vector-state specialization of [Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061), including its domain theorem. No subtraction of unrelated reduced-state logarithms is permitted. GLW's sign name differs; the displayed inequality is authoritative.

Conversely an independently specified strongly continuous positive group \(T(a)\), fixing \(\Omega\) and compressing a standard \(M\) for \(a\ge0\), gives this inclusion for \(N=T(a_0)MT(-a_0)\), \(a_0>0\). Borchers supplies the dilation law. If the compression is proper, the canonical translation is \(U(a)=T(a_0a)\). A smooth-vector calculation identifies the log difference; Araki–Zsidó supplies its closure. This derives affine symmetry from physical compression **conditionally**, not a light ray, additional dimensions, or the origin of the reference/positive dynamics.

## F2. Standard inclusion and operational localization

“Common standard” means cyclic and separating for each anchor. A **standard inclusion** additionally requires cyclicity for \(N'\cap M\). Under this stronger condition [Guido–Longo–Wiesbrock, Corollaries 1.7–1.9](https://arxiv.org/pdf/hep-th/9703129) give the canonical strongly additive Möbius net. Factoriality/irreducibility is additional; direct-integral and trivial components are allowed in the general classification.

**Theorem V(b), operational chiral reconstruction [D/L/C].** Suppose a physically generated isotone local net on a supplied real line has a strongly continuous positive covariant translation group \(T\), invariant \(\Omega\), and \(\Omega\) cyclic for every bounded interval. Half-line algebras \(M=\mathcal A_{\rm op}(0,\infty)\), \(N=\mathcal A_{\rm op}(1,\infty)\) are common standard by locality and interval cyclicity. Borchers makes the inclusion half-sided. Moreover \(\mathcal A_{\rm op}(0,1)\subset M\cap N'\) makes its relative commutant cyclic. The reconstructed translations equal \(T\), since both equal \(\Delta_M^{-it}\Delta_N^{it}\) at parameter \(e^{2\pi t}-1\). The canonical completion is

\[
\widehat{\mathcal A}(a,b)=T(a)MT(-a)\cap T(b)M'T(-b),
\quad\mathcal A_{\rm op}(a,b)\subset\widehat{\mathcal A}(a,b).
\tag{V.3}
\]

The reverse inclusion needs independent accessibility completeness. It may be proved by actual generators/duality, by bounded probe approximation to an ultraweakly dense unit-ball family, or by invariance of the independently accessible interval algebra under the reconstructed interval modular group: Takesaki's expectation theorem plus cyclicity and separation then forces equality. Assuming (V.3) as an equality is already assuming this completeness step. It does not diminish the derived affine/Möbius representation, but it is not a second derivation of accessibility.

In (1+1), a standard wedge algebra, invariant continuous translations with forward joint spectrum, and wedge compression form a Borchers triple. Wedge duality plus operational diamond intersection completeness are sufficient for equality with its translated-wedge modular net. The converse requires additional wedge exhaustion/additivity and is not asserted. Bounded geometric modular flow additionally requires the appropriate conformal vacuum structure.

For spacetime dimension (>2), [Brunetti–Guido–Longo, Theorem 2.3](https://arxiv.org/pdf/funct-an/9401002) repairs WP-M's incomplete group-law argument. Its input is a local isotone precosheaf on **supplied Minkowski space**, separable representation, local cyclic vacuum, additive wedge generation and geometric modular covariance. Its output is the canonical positive-energy representation of the **universal covering** Poincaré group with the required modular boosts. Descent and uniqueness among all covariant representations need further hypotheses. [Morinelli's §5 examples](https://arxiv.org/pdf/1703.06831) retain geometric modular covariance while another covariant representation fails the BW identification. They do not prove failure of geometric modular covariance itself. The full Kähler–Wiesbrock primary proof remains unverified and is not a premise of the canonical theorem.

## F3. Gauge reduction: the exact missing condition

Let a compact group act continuously, fix \(\Omega\), preserve the field algebras, and contain central fermion parity when present. Work on \(\mathcal H_0=\mathcal H^G\). For a standard invariant algebra \(M\), restriction \(\pi_0:M^G\to B(\mathcal H_0)\) is faithful and normal; its Tomita objects restrict. Consequently

\[
\pi_0(M^G)'=\pi_0((M')^G).
\tag{V.4}
\]

Twisted field duality transfers to ordinary neutral duality for the **full complementary field algebra**. For two complementary wedges put \(M_c=\mathcal F(W_l)\vee\mathcal F(W_r)\) and \(B_c=\mathcal F(W_l)^G\vee\mathcal F(W_r)^G\). Assuming the stated twisted duality and common standardness, the operational neutral diamond and separately neutral modular candidate are respectively \(\pi_0(M_c^G)'\) and \(\pi_0(B_c)'\). Therefore

\[
\boxed{\mathcal A_{\rm op}(D)=\mathcal A^{\rm ord}_{\rm mod}(D)
\iff\mathcal F(W_l)^G\vee\mathcal F(W_r)^G
=(\mathcal F(W_l)\vee\mathcal F(W_r))^G.}
\tag{V.5}
\]

For compact abelian charge and charged isometries in both components, it suffices and is necessary that one opposite-endpoint transporter per occurring charge be generated by the neutral component algebras. In a split pair with nontrivial matching charges an independent gauge rotation on only one component fixes the separately neutral join and changes the transporter, proving strict failure. Split without nontrivial charge does not imply failure. **D/O**

For WP14's specific conformal vacuum limit, the corrected WP-M2 argument verifies neutral generation. A single complex chiral fermion's neutral vacuum subnet is the current net ([Bischoff–Tanimoto, Proposition 3.8](https://arxiv.org/pdf/1111.1671)). Its logarithmic point cutoff proves strong additivity through conformal infinity. Local type-III factoriality supplies charged isometries; embedding one flavor/chirality supplies every integer-charge transporter for the full diagonal (U(1)) action. This uses the specific free net's standardness and [CAR twisted duality](https://arxiv.org/pdf/math-ph/0204029). It does **not** identify the full multiflavor/multichiral neutral net with a tensor product of currents: cross-chiral neutral bilinears remain. The complement-at-infinity mechanism does not transfer to separated massive split components. Collective neutral access and the limiting reference are supplied physical data. **D/L/R**, specific phase only.

## F4. Scaling: what converges

If \(0\le C_n\le1\), \(C_n\to C\) strongly on a common one-particle space and \(\ker C=\ker(1-C)=0\), then

\[
e^{-is\log((1-C_n)/C_n)}\to e^{-is\log((1-C)/C)}
\tag{V.6}
\]

strongly, uniformly for bounded \(s\). Endpoint values in the approximants may be arbitrary functions bounded uniformly in \(n\) and compact \(s\)-sets. Arbitrary endpoint functions need not define a group. Unitary exponential endpoint assignments give strong-resolvent convergence of the assigned generators, not convergence on every limiting generator-domain vector. The proof uses a continuous interior cutoff and vanishing limiting endpoint spectral tails. **D**

For faithful gauge-invariant quasifree CAR states, the KMS identity \(e^kC=1-C\), Wick extension and modular uniqueness identify the physical modular flow. In a common doubled Fock representation, square-root covariance maps and CAR norm continuity give convergence on each fixed field/polynomial. Regional implementers require actual GNS comparison and density; auxiliary occupation-(1/2) modes are comparison devices, not added physical matter. WP14 verifies this for its component-resolved reference; the original parity-erased half-band reference gives \(C=I/2\) on the operational section and trivial modular flow. **D/L/R/O**

For regular CCR, uniformly bounded occupations \(N_n\to N\) strongly, injective \(N\), and faithful approximants suffice, using \(D=N(1+N)^{-1}\) and the Araki–Woods maps. Weyl convergence is strong, generally not norm. Without occupation-form control, \(N_n=I+(n^4-1)|e_n\rangle\langle e_n|\) has bounded transforms and phases converging strongly but diverging occupation on the fixed vector \(f_j=\sqrt6/(\pi j)\); even its Weyl-state expectations fail to converge. Non-Gaussian relative modular convergence is conditional on actual common-representation strong-resolvent/form convergence, not supplied by two-point functions. **D/L/C/O**

Neither flow convergence nor spectral convergence determines \(J\), algebras or their intersections. Rotated standard finite MASAs can have identical \(\Delta=1\) and different \(J\). Even when \(J_n\to J\) and algebra-space projections converge, \(D\cap U_\theta DU_\theta^*=\mathbb C1\) for \(\theta\ne0\) while the limiting intersection is \(D\). Localization must be proved in the constructed limit. No general non-Gaussian physical scaling theorem is claimed.

## F5. Operational relative modular information

In a known finite Hilbert–Schmidt bimodule and for faithful densities,

\[
\Delta_{\sigma|\rho}=L_\sigma R_{\rho^{-1}},\qquad
Q_\alpha^{\rm P}=\langle\rho^{1/2},\Delta_{\sigma|\rho}^{1-\alpha}\rho^{1/2}\rangle.
\tag{V.7}
\]

This is one scalar spectral measure, not the full labelled operator. For example every equal pair \(\rho=\sigma\) gives \(Q_\alpha=1\), while the full relative operator contains all eigenvalue ratios. WP13C's coherent Kraus probes instead measure \(q(V)=\operatorname{Tr}V^*\sigma V\rho^{-1}=\langle V,\Delta V\rangle\), retaining the success probability. Polarization with \(V=E_a,(E_a+E_b)/\sqrt2,(E_a+iE_b)/\sqrt2\) identifies the full accessible operator. Controlled cyclic-copy measurements and Cayley–Hamilton can supply the inverse polynomial without prior eigenvectors. Faithfulness, labelled coherent controls, repeated copies and statistical conditioning are explicit assumptions; singular limits are ill-conditioned.

Partial supertraces then recover both states in a factor, and conditional blocks plus relative central weights in a direct sum. Absolute central populations need extra data. Unknown regional embeddings and continuum common standardness do not follow. The square-unitary flat-Choi identity links a particular Petz family to Schmidt moments and, for \(1\le\alpha\le2\), genuine Jensen–Vrana preparation points. It does not identify Petz quantities with the Perry–Vrana–Werner relative-submajorization spectrum. Output enlargement increases, rather than decreases, data-processing influence. **D/R/N/O**

## F6. The corrected compatibility theorem

**Theorem VI [D/C].** Independently establish a flat modular spatial section \(\Sigma\simeq\mathbb R^n\) with its Euclidean symmetry, and a genuine regional resource atlas with compatible full restrictions, physical calibrations \(c_U>0\), and a selected price distance inducing the ordinary topology. Require a common actual symmetry preserving preparations, operations, constructors, preorder, selection and calibrations. If the glued distance is a length metric, then

\[
d_{\rm spec}(x,y)=c_*|x-y|_{\rm mod},\qquad
h_{\rm spec}=c_*^2h_{\rm mod},\qquad c_*>0.
\tag{VI.1}
\]

Common symmetry gives \(d(x,y)=f(|x-y|)\). Subadditivity and continuity imply \(\lim_{r\downarrow0}f(r)/r=\sup_{r>0}f(r)/r=c_*\), possibly infinite. Curve lengths are \(c_*\) times Euclidean lengths. Finiteness and the length property exclude infinity and force (VI.1). This proves compatibility, not the origin of any antecedent. Snowflakes preserve Euclidean symmetry but fail lengthness. A fixed finite normalized spectral point with fixed \(c_V\) has \(d\le c_V\); it cannot supply an unbounded section. The regional law is \(c_U=c_Ve_{UV}\), \(F_U(T)=F_V(\iota T)^{1/e_{UV}}\), using the actual normalized restriction theorem rather than falsely treating padding as an additive unital semiring map.

Sectionwise scale agreement does not ensure a smooth spacetime metric. The factors must extend to one smooth positive ambient function; a foliation with a time-step factor is a counterexample to overlap agreement alone. One spatial section fixes no normal derivatives, extrinsic curvature, clock normalization or volume evolution. WP10's equal-speed/different-impedance comparison likewise separates causal propagation from other field normalization data.

## F7. A substantive fixed-party obstruction

Let \(\rho>0\) on finite \(A\otimes B\), with both dimensions at least two. If its physical inner lifts \(\rho^{it}\), up to phase, preserve **every** product preparation for all real \(t\), then

\[
\rho=\rho_A\otimes\rho_B.
\tag{VI.2}
\]

Differentiate the product variety at \(a\otimes b\). Its transverse component forces \(H=\log\rho=H_A\otimes1+1\otimes H_B\); exponentiation and normalization give the result. A representative-compatible unital automorphism of the fixed-party genuine bipartite tensor semiring implies the premise, because all product tensors are exactly the unit's mutual-restriction class. Conversely a product reference gives local lifts. This is a complete theorem in the fixed-party finite class, with no historical priority claimed. It does not equate \(\rho^{it}\) on the preparation space with \(\Delta^{it}\) on Hilbert–Schmidt space.

For \(\rho=e^{\beta Z\otimes Z}/(4\cosh\beta)\), the lift of \(|++\rangle\) has determinant \(\frac i2\sin(2\beta t)\). Genuine flattening rank rises from one to two for generic \(t\). The obstruction is to this overly restrictive resource symmetry, not to all regional resource–modular covariance. Transporting parties and free operations by definition makes any chosen group covariant and selects nothing. An independently measured regional covariance remains a possible route, not a completed spacetime theorem. **D/O/H**

## F8. Cones, diamonds and the scientific endpoint

Several strongly commuting positive HSM translations define an effective parameter group only after kernel/topology checks. Their joint spectral support defines a positivity cone; independently executable reachability need not equal it. Tensoring \(d\ge3\) nontrivial HSM systems yields an orthant, not a Lorentz cone. A clock split, a genuinely measured quadratic spatial norm, a proper reachability cone with compact base, and common sphere-transitive isotropy force that base to be a ball. Even then physical implementation of all boosts is additional. **D/O/C**

For the appropriate conformal vacuum diamond, the future field and central lapse are

\[
\zeta_D={\ell^2-t^2-r^2\over2\ell}\partial_t
-{tx^i\over\ell}\partial_i,
\qquad w_D={\ell^2-r^2\over2\ell}.
\tag{V.8}
\]

With \(\sigma_s=\operatorname{Ad}\Delta^{is}\), point velocity is \(-2\pi\zeta_D\). The positive-weight stress first-law pairing is \(\delta\langle K_B\rangle=(2\pi/\hbar)\int_Bw_D\delta T_{uu}\,dV\), after physical clock/stress/reference identification. It is not automatically a sharp-region affiliated operator in a type-III algebra, and it is not a generalized-entropy stationarity law. WP14 establishes the specific (1+1) limiting localization/line comparison. Since \(DR^*=0\) in one spatial dimension, it establishes no higher-dimensional scalar-curvature compatibility. No same-system realization of all higher-dimensional spectral, relativistic, statistical and gravitational premises has been supplied. This is the boundary between the conditional framework and strong QRT.
