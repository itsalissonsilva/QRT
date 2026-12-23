# WP16F — Spectral area and modular charges

28 November 2026. **The entropy–area first law is exactly a quotient-gradient condition on the physical comparison domain. A scalar state-counting law is insufficient unless sector probabilities, conditional states and all comparison terms satisfy the same condition with controlled first variations. The shared thermal spectral hub violates the condition for its internal controller entropy, even though it exhibits exact statistical compensation.**

This report proves criteria and tests independently constructed quantities. It does not define area from entropy or identify a central counting operator with a local boost charge.

## F1. Fixed-support operator theorem

Let \(P\mathcal H\) be a finite physical support, \(\sigma>0\) on that support, and let the actual geometric entropy functional have first derivative
\[
dS_{\rm geom,\sigma}(X)=\operatorname{Tr}X\,B_G.
\]
For example, a fixed geometric partial-trace channel \(\mathcal T_G\) and fixed physical extension term \(L\) give
\[
B_G=\mathcal T_G^*(-\log\mathcal T_G(\sigma)+L)
\]
on traceless variations. The trace, retained center and entropy prescription must be fixed in this definition. A general geometric entropy contribution need not be an ordinary subsystem entropy.

Let \(A_{\rm spec}=A_{\rm spec}^\dagger\) be an independently reconstructed **linear physical area observable** on the same domain, and independently specify fixed affine expectations of \(V,C_a\). Put
\[
\mathcal C=\operatorname{span}_{\mathbb R}\{P,PVP,PC_aP\},\qquad
\mathcal T=\mathcal C^\perp.
\]

**Theorem F.1 (exact modular-area criterion).**
\[
dS_{\rm geom}(X)=\eta\,d\langle A_{\rm spec}\rangle(X)
\quad\forall X\in\mathcal T
\]
if and only if
\[
\boxed{P(B_G-\eta A_{\rm spec})P\in\mathcal C.}
\tag{F1}
\]
*Proof.* Subtract the two derivatives. Their difference is the Hilbert–Schmidt pairing with the displayed operator. It vanishes on \(\mathcal T\) precisely when that operator belongs to \(\mathcal T^\perp=\mathcal C\). Faithfulness ensures all small supported tangent directions are physically integrable. No commutativity of expectation constraints is required.

At a boundary state, a changing rank, or a singular constraint level, the relevant integrable tangent cone must replace \(\mathcal T\). A first-order constraint kernel alone is then insufficient. A unique ground-energy state can make (F1) vacuous; the theorem cannot be advertised as a nontrivial area law on such a domain.

The certificate is a conclusion to check from independent geometric, statistical and constraint data. Taking it as the definition of \(A_{\rm spec}\), or of the allowed directions, assumes the desired result.

## F2. Nonlinear reconstructed area and changing algebras

The operational area may be a nonlinear function of measured state-dependent prices. Let the physical state/geometry domain be a smooth manifold \(y\mapsto\mathfrak Q_y\), with a specified common comparison and independent constraints \(\mathcal F_a(y)\), including volume when genuinely available. If the level is regular, the correct statement is
\[
\boxed{dS_{\rm geom}-\eta\,dA_{\rm spec}
\in\operatorname{span}\{d\mathcal F_a\}.}
\tag{F2}
\]
This is necessary and sufficient on the physical tangent kernel, by the same annihilator proof. The area is not required to be the expectation of a fixed operator.

For a differentiable state functional \(A(\rho)=f(\operatorname{Tr}\rho O_1,\ldots)\),
\[
dA_\sigma(X)=\operatorname{Tr}X\,A'_\sigma,\qquad
A'_\sigma=\sum_i(\partial_i f)_\sigma O_i.
\tag{F3}
\]
Use \(A'_\sigma\), not \(f(O_1,\ldots)\) or a sectorwise area operator, in (F1). \(A'_\sigma\) represents the derivative only. Nonlinear reconstruction of averaged prices and expectation of branchwise reconstructed area are different physical experiments; generally
\[
f(\langle O\rangle)\ne\langle f(O)\rangle.
\]

A useful explicit moving-comparison formula is obtained by pulling everything back to a fixed finite-dimensional trace space. Suppose
\[
\tau_y=\mathcal T_y(\rho_y),\qquad
S_{\rm geom}(y)=S(\tau_y)+\operatorname{Tr}(\tau_y L_y)+c_y.
\]
Here \(L_y\) and \(c_y\) must describe independently specified extension/measure contributions. Then
\[
\begin{split}
dS_{\rm geom}={}&\operatorname{Tr}(K_{\tau_y}+L_y)
\bigl[\mathcal T_y(d\rho_y)+(d\mathcal T_y)(\rho_y)\bigr]\\
&+\operatorname{Tr}\tau_y\,dL_y+dc_y.
\end{split}
\tag{F4}
\]
*Proof.* Differentiate \(-\operatorname{Tr}\tau\log\tau\). The trace-preserving normalization removes the identity term in its derivative; the remaining term is \(\operatorname{Tr}K_\tau d\tau\). Apply the product and chain rules to the other terms.

Thus a fixed-reference modular expectation alone does not capture changing embeddings, traces or extension data. A classical block dimension is discrete and cannot be differentiated as a smooth integer without a separately justified asymptotic/coarse-grained construction. Work within a constant-rank stratum or account for transitions explicitly. For type-III regions, use a common regulator, relative-entropy variation or a justified renormalized prescription; finite matrix logarithms cannot simply be carried over.

## F3. Approximate certificates and the norm that matters

Write \(D_\eta=P(B_G-\eta A'_\sigma)P\). For Hilbert–Schmidt normalized tangents,
\[
\sup_{\substack{X\in\mathcal T\\\|X\|_2\le1}}
|\operatorname{Tr}XD_\eta|
=\|\Pi_{\mathcal T}D_\eta\|_2.
\tag{F5}
\]
The upper bound is Cauchy–Schwarz; choosing the normalized projected residual attains it. This turns a numerical residual into an explicit failing physical direction.

For trace-norm controlled tangents the sharp corresponding quotient norm is
\[
\sup_{\substack{X\in\mathcal T\\\|X\|_1\le1}}
|\operatorname{Tr}XD_\eta|
=\inf_{Y\in\mathcal C}\|D_\eta-Y\|_\infty.
\tag{F6}
\]
The inequality follows from trace/operator duality; equality is finite-dimensional duality between restriction of a functional to a subspace and its quotient norm. In particular, any independently established decomposition \(D_\eta=Y+R\), \(Y\in\mathcal C\), gives
\[
|dS_{\rm geom}(X)-\eta\,dA(X)|\le\|R\|_\infty\|X\|_1.
\tag{F7}
\]
The physical norm must be stated. A small normalized Hilbert–Schmidt residual in a growing space need not imply a small dimension-independent trace-norm error.

If one asks whether **any** constant \(\eta\) works at a fixed reference, let
\(b=\Pi_{\mathcal T}B_G\), \(a=\Pi_{\mathcal T}A'_\sigma\). If \(a\ne0\), the least-squares diagnostic is
\[
\eta_{\rm LS}=\frac{\langle a,b\rangle_2}{\|a\|_2^2},\qquad
\min_{\eta\in\mathbb R}\|b-\eta a\|_2^2
=\|b\|_2^2-\frac{\langle a,b\rangle_2^2}{\|a\|_2^2}.
\tag{F8}
\]
A nonzero minimum disproves every coefficient. A zero minimum at one state/domain does not establish universality across states, regions, species or cutoffs. If \(a=0\), a zero \(b\) is a vacuous first-order area test; a nonzero \(b\) fails every coefficient.

For continuum small-region use, the combined residual must be \(o(\ell^4)\) in the 3+1 weighted-curvature normalization, uniformly on the relevant perturbation family after comparison and renormalization. An unnormalized absolute error or a leading entropy density alone is insufficient.

## F4. Combining independent equilibrium and area theorems

Let \(B_M\) represent the full retained matter first variation in the same comparison. Assume **independently proved**
\[
P(B_G+B_M)P\in\mathcal C,\qquad
P(B_G-\eta A'_\sigma)P\in\mathcal C.
\]
Subtract the second relation from the first:
\[
\boxed{P(B_M+\eta A'_\sigma)P\in\mathcal C,\qquad
dS_M+\eta\,dA_{\rm spec}=0\text{ on }\mathcal T.}
\tag{F9}
\]
This is the precise conditional bridge. With approximate residuals \(\epsilon_{\rm eq}\) and \(\epsilon_A\) in the same dual norm, the resulting error is at most their sum. Different norms, regulators or physical tangent domains cannot be combined without a conversion estimate.

For changing geometry use the covector versions of both premises, including every term in (F4). If \(B_G\) is merely a central edge-count term while equilibrium was proved for the whole geometry subsystem entropy, subtracting these unrelated quantities is invalid.

No Einstein equation enters this algebra. To turn it into the established spectral–modular gravitational implication still requires the appropriate physical boundary entropy, operational volume, area, relativistic vacuum modular response, common units and controlled rich family of regions. The remaining WP-M localization work is not assumed completed.

## F5. Why a scalar count law is not a modular operator law

Consider a geometric algebra with explicitly distinguishable sectors and density
\[
\rho_G=\bigoplus_z p_z\tau_z,\qquad \dim\mathcal H_z=d_z.
\]
For a fixed matrix trace,
\[
K_G|_z=-\log p_z\,I-\log\tau_z
=\log d_z\,I-\log p_z\,I+R_z,\qquad
R_z=-\log(d_z\tau_z).
\tag{F10}
\]
Suppose an independent count actually establishes
\(\log d_z=\eta A_z+\sum_a\lambda_a C_{a,z}+c+r_z\).
Even then the modular-area residual contains
\[
r_zI-\log p_z\,I+R_z.
\tag{F11}
\]
Its class in the physical constraint quotient must vanish or satisfy a uniform bound. A state-count law alone says nothing about the \(p_z\) or the conditional states.

If an explicit edge extension contributes a maximally mixed factor of physical dimension \(m_z\), its entropy contains the additional \(\sum_zp_z\log m_z\). Its gradient adds the corresponding central term on the appropriate algebra. If \(d_z\) already counted those same factors, adding it again double counts. If only conditional entropy at fixed sector is used, the Shannon term is omitted by definition; that is a different entropy functional and must not be called the full geometric entropy.

**Exact cancellation control.** For a uniform physical microscopic trace on \(\bigoplus_z\mathbb C^{d_z}\),
\[
p_z=d_z/\sum_wd_w,\qquad \tau_z=I_{d_z}/d_z,
\qquad K_G=\log\Bigl(\sum_wd_w\Bigr)I.
\tag{F12}
\]
The count-dependent term is cancelled exactly by \(-\log p_z\). Thus even an exact \(\log d_z=\eta A_z+c\) does not give a nonconstant modular area generator for this reference.

The code uses a transparent algebraic fixture \(d=(2,4,8)\), assigned comparison values \(A=(1,2,3)\), and \(\eta=\log2\). Uniform sector probabilities preserve the linear modular slope; uniform microscopic probabilities erase it. This verifies the conditional logic; it is not a physical construction deriving spectral areas or their degeneracies.

For an asymptotic family, sufficient information includes both a **uniform derivative** count estimate and control of the other terms:
\[
\sup_{\|v\|_{\rm phys}\le1}|d(\log\Omega-\eta A-\lambda_aC_a)(v)|
\le\epsilon_N,
\]
plus corresponding bounds on sector-probability, conditional-state, trace and embedding variations, modulo independently fixed constraints. Alternatively establish the operator quotient bound (F7) directly. Pointwise \(\log\Omega/A\to\eta\), or even uniform \(o(A)\) values, does not imply either statement.

The second physical realization in [D3a](WP16D_boundary_statistical_area_laws.md) supplies a stronger positive statement than a value-only count: for its fixed spectral patch spectrum and fixed smooth resolution kernel, the actual shell state \(\rho_A=\psi(\widehat A-A)/W_\psi(A)\) satisfies \(dS(\rho_A)/d\langle\widehat A\rangle\to\eta\). The renewal proof controls that specified one-parameter preparation family. On its support, however, \(K_A=\log W_\psi-\log\psi(\widehat A-A)\), generally nonlinear in \(\widehat A\). Neither a full constraint-quotient operator identity nor compensation with a common matter sector follows. This positive shell-family law is kept distinct from the controller entropy and variation domain tested next.

## F6. Shared thermal spectral hub: the complete area test fails

For E's actual thermal controller system, the service area is the nonlinear function
\[
A(p)=\sqrt{s\,r_1r_2r_3},\quad r_i=(1-p_i/2)^{-1},\quad s=\sum_i r_i.
\]
Its independently differentiated gradient is
\[
\frac{\partial A}{\partial p_i}
=\frac A4\left(\frac{r_i^2}{s}+r_i\right),\qquad
\frac{\partial s}{\partial p_i}=\frac{r_i^2}{2}.
\tag{F13}
\]
The code verifies these derivatives against the nonlinear reconstruction itself. The physical comparison preserves E's four pair/spectator charge expectations, the mean exchange Hamiltonian, and \(s\). The reference is faithful and the nonlinear perimeter level is regular. Its tangent annihilator therefore contains the actual perimeter gradient, not an arbitrarily chosen entropy constraint.

On the full joint state space, use
\[
A'_\sigma=\sum_{i=1}^3(\partial_{p_i}A)n_{C_i},\qquad
s'_\sigma=\sum_i(r_i^2/2)n_{C_i},
\]
and the pulled-back controller entropy gradient \(B_G=K_{\sigma_G}\otimes I_M\). All physical constraints are fixed before calculating their entropy pairings.

The most favorable Hilbert–Schmidt coefficient is
\[
\eta_{\rm LS}=14.58058510,
\]
but its residual remains
\[
\|\Pi_{\mathcal T}(B_G-\eta_{\rm LS}A'_\sigma)\|_2
=0.28899362,\qquad
\frac{\|\text{residual}\|_2}{\|\Pi_{\mathcal T}B_G\|_2}
=0.09585305.
\tag{F14}
\]
This fitted value is a **failure diagnostic**, not an estimated Newton constant or a calibrated physical area density.

The two explicit integrable paths of E14 already suffice: their entropy/area slopes are unequal (approximately \(14.75\) and \(17.19\)). Both preserve the same declared budgets and genuinely vary service area. Thus the result does not depend on access to an abstract numerical residual direction or on permitting correlated controller preparations. The full quotient calculation additionally excludes one coefficient on the entire regular tangent domain.

The path mismatch also has an **exact rational interval certificate**, independent of floating-point eigensolvers. Interpret the specified decimal parameters exactly: \(x_i=\beta\epsilon_i=(12/25,22/25,34/25)\). Then
\[
r_i=\frac{2(1+e^{x_i})}{1+2e^{x_i}},\qquad
\frac{dS_G}{dt}=2\sum_i\frac{x_iv_i}{r_i^2},\qquad
\frac{dA}{dt}=\frac A2\sum_i\frac{v_i}{r_i}.
\tag{F15}
\]
The last formula uses \(\sum_i v_i=0\). For \(x>0\), the degree-\(N\) exponential Taylor sum \(T_N(x)\) has the rigorous enclosure
\[
T_N(x)\le e^x\le T_N(x)+
\frac{x^{N+1}}{(N+1)!}\frac1{1-x/(N+2)}
\quad (x<N+2).
\tag{F16}
\]
Indeed every successive positive tail ratio is at most \(x/(N+2)\). The implementation uses \(N=40\), outward rational rounding, exact interval arithmetic and integer-square-root bounds for \(A=\sqrt{s r_1r_2r_3}\). It certifies
\[
\begin{aligned}
14.7501495254
&\le\frac{dS_G(v_1)}{dA(v_1)}
\le14.7501495255,\\
17.1887043015
&\le\frac{dS_G(v_2)}{dA(v_2)}
\le17.1887043016.
\end{aligned}
\tag{F17}
\]
Every displayed terminating decimal in (F17) is a rational endpoint, not a rounded estimate. In particular the broader rational intervals \((14.74,14.76)\) and \((17.18,17.20)\) are disjoint. Their exact comparisons prove that no scalar \(\eta\) can satisfy both physical first variations; the floating-point full-quotient norm is supplementary evidence. Exact intermediate bounds are saved with the hub data.

The conclusion concerns **internal controller entropy**, whose state controls real spectral services. It lacks a derived interpretation as a spatial boundary entropy. The model also lacks independently reconstructed three-volume. Consequently this is a constructive obstruction to the automatic identification “statistical geometric-control entropy equals spectral area,” not a universal no-go for gravitational boundary entropy.

The physical channel depends on single-link marginal \(p_i\) under the independently fresh global-copy convention stated in B/C/E. If correlated controllers were reused jointly in one multi-link protocol, the service problem and its resource completion would have to be rederived. That is not the operation class used for (F14).

## F7. QEC and boundary charges: useful roles and missing implications

An explicitly specified complementary-recovery architecture can give
\[
S_A(\rho)=S_{\rm logical}(\rho)+\operatorname{Tr}\rho L_A.
\]
Differentiating this identity gives the corresponding compressed reference modular relation, with the chosen logical algebra and central terms included. This can justify an entropy separation. It neither determines a geometrically reconstructed \(A_{\rm spec}\) nor makes \(L_A-\eta A_{\rm spec}\) vanish in the physical constraint quotient. Those are separate applications of F1/F2. The WP13 exact-QEC counterexample is retained by reference, not rerun or promoted to a different gravitational claim.

Likewise, a central state-counting operator acts trivially by commutator on each block. A local boost or physical boundary symmetry generator generally has a nontrivial action and requires an independently defined representation, charge normalization and symplectic structure. Matching their expectation values on one state does not identify the operators or their generated processes.

Gauge edge modes and gluing can supply real boundary factors after a physical extension is chosen. Gravitational boundary-charge constructions can relate their charges to area or Wald entropy **within a gravitational theory**. The previously audited [Donnelly–Freidel](https://arxiv.org/pdf/1601.04744) and [Kabel–Brukner–Wieland](https://arxiv.org/abs/2302.11629) constructions rely on supplied gauge/gravitational dynamics. Importing that dynamics and then claiming that the resulting charge independently derives gravity would be circular.

The standard-form relation \(K_R-K_{\bar R}=-\log\Delta_R\) and its annihilation of the reference vector is kinematic. It has the wrong logical role to furnish the geometry-plus-matter sum in (F9). A genuine common physical area theorem, a separate statistical charge equilibrium theorem, and a valid regional comparison are all still required.

**Result.** F1–F9 give exact and approximate necessary/sufficient criteria with all comparison terms exposed. F10–F12 identify the state-counting gap. F14 is a full physical-domain failure certificate in the same variable spectral-service model as B/C/E. The requested gravitational operator identification remains a conditional theorem, not an achieved universal law.
