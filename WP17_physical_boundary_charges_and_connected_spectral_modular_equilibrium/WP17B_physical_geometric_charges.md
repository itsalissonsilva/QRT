# WP17B — Physical geometric charges

28 November 2026. **An independently conserved assembly number can become an area charge in a physically rigid, identical-tile phase. The implication is conditional on independently reconstructed geometry and actual gluing; neither entropy maximization nor a declaration that area is a charge supplies it. A common statistical potential then gives an exact entropy–area first law at a specified reference. Its coefficient is generally different from the exponential counting coefficient.**

This report establishes the charge mechanism before the statistical model is selected. The connected realization is specified in D/H, with its actual trace and regional tests in E/F/G. The mechanism is nongravitational: an internal number symmetry of a material interface is not a Lorentz boost, and a two-dimensional strip does not enclose a reconstructed three-volume. No historical priority is claimed for the elementary constrained-statistical arguments.

## B1. What makes a charge physical

A candidate charge must come with a declared observable algebra, preparation and measurement procedures, an independently specified action or exchange law, and its units. For a unitary symmetry use a strongly continuous representation, not an operator named after the desired entropy gradient. For a conserved quantity specify the Hamiltonian and verify its commutator, including interactions. For a regional charge specify its boundary flux. A Noether charge additionally presupposes an action and a symmetry of that action. These are related descriptions under additional hypotheses, not interchangeable definitions.

The following distinctions govern the analysis.

| Candidate | Independent structure and physical action | Route to area | Status here |
|---|---|---|---|
| Assembly number N | Occupation measurement; U(1) representation; charged insertion/removal and number-conserving exchange | Equal measured area per incorporated unit, additive compatible gluing | Positive restricted mechanism |
| Energy H | Physical clock and energy measurement; time evolution | Requires independent equation of state or geometric identity | In the rigid phase H0=εN gives energy–area correspondence; interacting H need not |
| Yang–Mills surface electric charge | Gauge field, boundary frame and symplectic form | No generic identity between electric flux and geometric area | Genuine nongravitational boundary symmetry, insufficient area mechanism |
| Geometric moment map | Actual symplectic form and physical group action | Must prove its differential equals the independently measured area differential | Conditional criterion, not reconstructed from ordinary tensor spectra |
| Gravitational corner boost/area charge | Gravitational action, normals, corner phase space and normalization | Established within the supplied gravitational structure | Conditional precedent, not a derivation from this interface |
| Matching or Gauss constraint | Shared representation and physical reduction | Relates the charges of two sides | Does not select populations or imply an entropy first law |
| Central sector function | Accessible sector label and physical trace | May equal area in a declared sector geometry | Can affect entropy without generating any nontrivial automorphism |
| State modular Hamiltonian −logσ | Algebra, trace and selected reference σ | Requires an independent operator/covector identity | A statistical generator, not by itself a physical conservation law |

An interface number is a **boundary** charge only relative to an independently specified interface: degrees of freedom reside on a material sheet or a declared separating interaction layer, with actual two-sided access. The same number on an unlocalized internal register is merely an assembly/internal charge. Calling a register geometric does not settle this distinction. D/H state precisely the material interface realized and its open-strip limitation.

## B2. Exact finite-dimensional charge–area criterion

Fix a physical support P, an algebra represented on Pℋ, and a faithful reference on that support. Let the physical preparation domain contain every sufficiently small Hermitian perturbation X satisfying

\[
X=PXP,\qquad \operatorname{Tr}X=0,\qquad
\operatorname{Tr}C_jX=0.
\tag{B1}
\]

The C_j are independently specified budgets, not residuals introduced after calculating entropy. Let Q and Â be independently measured observables after the same comparison/embedding. Then

\[
\operatorname{Tr}QX=\kappa\operatorname{Tr}\widehat A X
\quad\hbox{for every X in (B1)}
\]

if and only if

\[
\boxed{P(Q-\kappa\widehat A)P\in
\operatorname{span}_{\mathbb R}\{P,PC_1P,\ldots,PC_mP\}.}
\tag{B2}
\]

**Proof.** The tangent space in (B1) is the orthogonal complement, for the real trace pairing, of the displayed span. Its annihilator is exactly that span. Faithfulness makes every such sufficiently small perturbation positive, so the linear test is also a test of actual preparations. Linear dependencies among budgets do not change the argument. For a proper physical observable algebra the orthogonal complement is taken inside its Hermitian part; one cannot test inaccessible matrix directions.

If geometry is nonlinear or the algebra moves, replace (B2) by the covector condition

\[
d\langle Q\rangle-\kappa\,dA_{\rm spec}
\in\operatorname{span}\{dC_j\}
\tag{B3}
\]

on the independently defined smooth physical domain, including derivatives of comparison maps. Pointwise validity need not integrate to one global affine identity unless κ is constant and the constraints and domain have the requisite connectedness. Approximate claims require a dual norm on physical tangents and a uniform bound on the residual, not a scalar fit along one path.

This criterion detects genuine geometric content. If a shape deformation v changes A_spec while every physical charge and budget remains fixed, (B3) fails for every nonzero κ. Conversely, if the only admitted changes are number changes of truly identical rigid tiles, the charge–area identity can hold on all those changes without any gravitational interpretation.

## B3. Number symmetry and the rigid connected phase

Let ℋ_G=⊕_N ℋ_{G,N} be the physical assembly Hilbert space, including all independently counted internal states and the actual gluing restrictions. Set N|ℋ_{G,N}=N. Its definition is the counted number of incorporated constituents. The representation

\[
U_G(\theta)=e^{-i\theta N},\qquad
[N,B^\dagger]=B^\dagger
\tag{B4}
\]

assigns charge one to a physical insertion B†. Neither definition uses area. If θ is dimensionless, N is dimensionless and the corresponding action-valued generator is ħN. Its normalization is fixed by the elementary insertion, not by fitting an entropy coefficient.

Suppose a protocol independently reconstructs a rigid tile of area a>0, all overlaps identify the same physical edge algebra and calibration, interiors do not overlap, and admissible gluing preserves each tile's intrinsic geometry. The area of the connected intrinsic union is then

\[
\widehat A=aN
\tag{B5}
\]

on the selected phase. Shared edges have zero two-dimensional measure. This is ordinary geometric additivity after reconstruction; it is not a claim that a single global tensor spectrum automatically equals a sum of local areas. The local atlas and actual transition maps remain necessary. In D's equal-triangle realization, the fixed measured length calibration ξ gives a=√3 ξ².

If a matter reservoir has an independently counted excitation M and lowering b, a physical end-growth exchange

\[
H_{\rm ex}=g(B^\dagger\otimes b+B\otimes b^\dagger)
\tag{B6}
\]

conserves Q_tot=N+M wherever the bounded operators or their common invariant domains are defined. This follows from [N,B†]=B† and [M,b]=−b. A cutoff needs an actual blocked-end rule; it is not harmless to omit boundary matrix elements when proving conservation. Growth must preserve pre-existing shared quantum buses and append real new degrees of freedom. A symbolic change N↦N+1 alone supplies no physical gluing operation.

If only the N-diagonal observable algebra is accessible, N is central and (B4) acts trivially there. Charge exchange can nevertheless be operationally meaningful in the larger geometry–reservoir algebra: B†b preserves total charge while changing the subsystem number. Distinguish this relative phase/exchange action from a physically observable global phase, and distinguish a global gauge superselection rule from a global physical symmetry.

Changing the rigid geometry at fixed N, admitting a second species with a different area per charge, changing the length calibration between specimens, or allowing overlap defects generally breaks (B5). These changes are not covered by the identical-phase theorem. At fixed N the area's first variation is zero; a nontrivial positive result requires genuine number exchange or another independently allowed geometric response.

## B4. Several species and the obstruction from shape

For independently measured species numbers n_α, charges q_α and rigid areas a_α, let Q=Σq_αn_α and Â=Σa_αn_α. Suppose all number-exchange directions in the kernel of independent budgets C_j=Σc_{jα}n_α are physically accessible. Then (B2) reduces to

\[
(q_\alpha-\kappa a_\alpha)_\alpha
\in\operatorname{span}\{(c_{j\alpha})_\alpha\},
\tag{B7}
\]

with an additional affine constant if the allowed sector set imposes one. Necessity follows by testing every accessible population exchange; sufficiency follows by summation. For one conserved total constituent number and two species with unequal area, exchanging species changes area while leaving that number unchanged. An entropy-derived choice q_α=ηa_α would evade the test by redefining the charge and is not a physical explanation.

The continuous counterpart is equally restrictive. If a_α=a_α(χ) varies with physical shape χ, number conservation controls Σq_αdn_α but not Σn_α da_α. Shape rigidity, an independent mechanical constraint, or additional physical geometric charges must control that term. A full geometric charge theorem therefore needs more than the existence of a quantized area spectrum.

## B5. Common potentials give compensation, with a precise reference

Let σ_G and σ_M be faithful states with ordinary physical traces and

\[
K_G=-\log\sigma_G=\sum_a\lambda_a Q_a^G+c_GI,
\quad
K_M=-\log\sigma_M=\sum_a\lambda_a Q_a^M+c_MI.
\tag{B8}
\]

The same potentials λ_a have an independent preparation meaning, for example equilibration against one specified reservoir. At this reference, every normalized joint tangent X whose marginal expectations obey d⟨Q_a^G+Q_a^M⟩=0 satisfies

\[
dS_G+dS_M=\sum_a\lambda_a d\langle Q_a^G+Q_a^M\rangle=0.
\tag{B9}
\]

**Proof.** Differentiate each marginal entropy at the fixed reference, use dS=Tr K dρ, and pull the observables back to the same parent. The proof does not require X to be a product tangent and includes coherent tangent directions. A product reference is a sufficient construction, not a necessity if (B8) is independently verified.

For the number phase, σ_G=Z_G^−1e^−λN gives, on its entire finite-support state tangent,

\[
dS_G=\lambda\,d\langle N\rangle
=\eta_{\rm charge}\,d\langle\widehat A\rangle,
\qquad \eta_{\rm charge}=\lambda/a.
\tag{B10}
\]

The coefficient is a statistical potential per measured area. If H0=ε(N+M) and the reservoir is canonical for H0, λ=βε; ε is an energy quantum, not an angular frequency unless ħ has been included. For a particle reservoir one may instead have λ=β(ε−μ). Merely conserving N+M under H0+H_ex makes e^−λ(N+M) stationary; it does **not** make it the canonical Gibbs state of H0+H_ex. The latter generally has correlation and marginal mean-force terms. F/G test this distinction explicitly.

The first law is a local derivative at σ. The entropy value S_G(σ)=λ⟨N⟩+log Z_G does not mean that every other state has entropy η_charge times its area. Nor does B9 imply local compensation after arbitrary overlapping restrictions: C and G track the missing complement and completion terms.

## B6. Correlations are an operator defect

For a faithful reference σ on a physical support P embedded in geometry⊗matter, define

\[
L_\sigma=\log\sigma-P(\log\sigma_G\otimes I+I\otimes\log\sigma_M)P.
\tag{B11}
\]

Then the marginal entropy sum has gradient

\[
P(K_G\otimes I+I\otimes K_M)P=K_\sigma+L_\sigma.
\tag{B12}
\]

Thus even if K_σ is a linear combination of independently fixed conserved quantities, compensation requires L_σ to annihilate the physical tangent. In an unrestricted bipartite algebra Tr σL_σ is mutual information; the first variation of marginal sum minus global entropy is Tr X L_σ. With a nontrivial support compression this formula, rather than an unsupported tensor-factor identification, is the safe statement. At a product reference L_σ=0. At an interacting reference it generally does not vanish or become a conserved charge.

An operator residual belonging to the constraint span is enough; its being small in a few matrix entries or along one chosen population path is not. This makes the correlation test compatible with the complete quotient certificate of WP16F and the current model's G report.

## B7. A genuine moment-map route would be stronger

Suppose a reduced physical phase-space stratum carries a nondegenerate Ω and a physical action X_Q with a globally defined moment map Q satisfying ι_XQ Ω=dQ. If independent geometry satisfies dQ=κdA on that stratum, κ constant, then X_Q=κX_A. Conversely this vector-field identity implies the differential relation. On a connected stratum Q−κA is constant. For a constrained presymplectic space the statement is made after reduction, or modulo the null directions and independently fixed constraints.

This is a useful geometric mechanism: the independently identified area has the Hamiltonian flow of a real symmetry. It is not an existence proof for Ω or that symmetry. A symplectic action need only admit local Hamiltonians; global moment-map existence and integrability of charges must be checked. Boundary flux may prevent an integrable generator.

WP12's Hilbert-space Kähler form supplies genuine phase information when the microscopic quantum family and observable action are given. Its GHZ example has a constant ordinary spectral profile but nonzero Ω=ħ dp∧dφ. Therefore no form on that ordinary spectral image pulls back to the full physical Ω. A number-phase relation established in one material assembly cannot fill this missing implication for general spectral geometry.

## B8. What the literature does and does not supply

[Donnelly–Freidel, §§2.3–2.5](https://arxiv.org/pdf/1601.04744) distinguish a vanishing gauge generator from a dressed electric surface charge and construct charge-matching gluing. This is a real nongravitational example of boundary symmetry; its supplied Yang–Mills phase space does not identify electric charge with area.

[Freidel–Geiller–Pranzetti I, §2.3, (2.25)](https://arxiv.org/pdf/2006.12527) obtain a relative corner potential pairing a boost angle with an area form. Their calculation starts with gravitational potentials and boundary normals. [Part II, §§6.5–6.6](https://arxiv.org/pdf/2007.03563) relates the corner metric algebra and area Casimir after gravitational simplicity data; its proposed area quantization includes an explicitly qualified regularization. These are gravitational mechanisms, not evidence that an arbitrary QRT spectrum already contains the same symplectic structure.

[Bianchi, (6)–(9)](https://arxiv.org/pdf/1204.5122) uses γ-simple Lorentz representations and the gravitational area normalization to relate boost energy and area in specified horizon states. A matrix-element identity on that selected image is not an unrestricted operator equality on all states. These sources motivate a possible future stronger mechanism without changing B3's internal U(1) charge into a boost.

## B9. Scope of the positive result

The noncircular chain is: physical incorporated-particle number → actual symmetry/exchange → independently calibrated identical connected geometry → Â=aN → an independently selected common-potential reference → the full finite first-law and compensation tests. Every arrow has a separately inspectable hypothesis. D–H decide how much of this chain the common realization supplies regionally.

The chain leaves open variable intrinsic shape, enclosing three-volume, relativistic modular localization, a spacetime stress tensor and an independent Newton coefficient. The count coefficient η_count is calculated from the actual measure in E; it need not equal λ/a. I makes the critical matching and replica-normalization issue precise. A restricted statistical success must retain these distinctions rather than borrowing the missing ingredients from a different model.
