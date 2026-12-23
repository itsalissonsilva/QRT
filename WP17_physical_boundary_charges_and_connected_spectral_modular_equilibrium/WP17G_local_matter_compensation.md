# WP17G — Local matter compensation on the connected boundary

28 November 2026. **The frozen connected interface has one nontrivial local preparation domain on which two overlapping regions satisfy the same entropy–area and matter-compensation identities. The proof retains physical seam conditions, actual regional algebras, reservoir completion terms and nonzero unrestricted flux. It does not establish arbitrary-cut or fixed-volume gravitational equilibrium.**

The regions are \(R_1=\{1,2,3,4\}\) and \(R_2=\{2,3,4,5\}\). They are restrictions of one five-slot parent. V2 fixed the endpoint occupation/flavor budgets at slots \(1,2,4,5\), both regional total charges, and global normalization, mean \(Q\) and mean \(H\), before any local residual was calculated.

## G1. Literal restriction and the accessible local algebra

The geometry code space is embedded in five physical qutrit slots with alphabet vacuum, flavor 0, flavor 1. Its projector \(P_G\) is diagonal in the legal prefix/no-adjacent-1 basis. Partial trace over exterior slots gives a regional extension state \(\rho_R^{\rm slot}\).

The compression \(P_G(B(\mathcal H_R)\otimes I)P_G\) is generally only an operator system. The constraint-preserving local algebra must be derived from
\[
[X_R\otimes I,P_G]=0. \tag{G1}
\]
For a local slot configuration \(x\), let
\[
\mathcal E(x)=\{e:(x,e)\text{ is a legal global configuration}\}.
\]

**Theorem G.1 — completion-support algebra.** The matrix unit \(|x\rangle\langle y|\) preserves \(P_G\) iff \(\mathcal E(x)=\mathcal E(y)\). Thus the supported physical local algebra is
\[
\mathcal A_{G,R}\simeq\bigoplus_b B(\mathcal H_{R,b}), \tag{G2}
\]
where \(b\) labels identical exterior-compatibility sets.

**Proof.** On an exterior basis vector \(e\), the commutator coefficient is \(\mathbf1_{e\in\mathcal E(y)}-\mathbf1_{e\in\mathcal E(x)}\). It vanishes for every \(e\) exactly when the sets agree. Entries with different local input/output pairs cannot cancel that condition. Grouping the allowed matrix units gives the direct sum; empty compatibility sets are removed from the accessible support. ∎

No probability or entropy enters this construction. The actual geometry algebras are
\[
\mathcal A_{G,R_1}\simeq M_{11}\oplus M_5\oplus M_3,\qquad
\mathcal A_{G,R_2}\simeq\mathbb C\oplus M_{11}\oplus M_7. \tag{G3}
\]
Both literal local supports have dimension 19. The selected block trace counts each accessible regional basis state once; exterior multiplicities are not counted again as regional edge dimensions.

The algebraic state is the pinching \(\mathcal D_R(\rho_R^{\rm slot})\) into (G2), with entropy \(H(p_b)+\sum_b p_bS(\rho_b)\). It need not have the slot-extension entropy. A physical coherent superposition of the all-vacuum branch and four flavor-0 tiles, with vacuum exterior, has pure \(R_1\) slot restriction and entropy zero. Its configurations have different completion sets, so its algebraic restriction has entropy \(\log2\).

At the selected diagonal reference, \(\mathcal D_R(\sigma_R)=\sigma_R\) and the pinching fixes its modular gradient. Hence
\[
dS_{\rm alg}
=\operatorname{Tr}K_{\sigma_R}\mathcal D_R(d\rho_R)
=\operatorname{Tr}K_{\sigma_R}d\rho_R
=dS_{\rm slot}. \tag{G4}
\]
This proves equality of first variations, not equality of the finite entropy functions. All regional first-law certificates below apply to both stated prescriptions. V2 matter has the ordinary full local qubit algebra.

## G2. Actual regional populations and completion potentials

Write \(z=e^{-\lambda}\). Summing the global weight \(z^{N(w)}/Z_G\) over actual compatible exteriors gives
\[
\sigma_{G,R}(x)=\frac{z^{N_R(x)}}{Z_G}Z_{\bar R}(x),\qquad
Z_{\bar R}(x)=\sum_{e\in\mathcal E(x)}z^{N_{\bar R}(e)}. \tag{G5}
\]
The nearest-neighbor constraints are vacuum followed only by vacuum, and no adjacent flavor 1. Conditional on the endpoint states of an interval, its left and right completions factor. Therefore
\[
K_{G,R}=\lambda N_{G,R}
-\log L_R(s_{\rm first})-\log R_R(s_{\rm last})
+\log Z_G I. \tag{G6}
\]
The endpoint functions are physical exterior partition weights, not discarded normalizations.

| Region | Endpoint state | Exterior partition factor |
|---|---|---:|
| \(R_1\) | Slot 4 vacuum | \(1\) |
| \(R_1\) | Slot 4 flavor 0 | \(1+2z\) |
| \(R_1\) | Slot 4 flavor 1 | \(1+z\) |
| \(R_2\) | Slot 2 vacuum | \(1+2z\) |
| \(R_2\) | Slot 2 flavor 0 | \(2z\) |
| \(R_2\) | Slot 2 flavor 1 | \(z\) |

For example, occupied slot 2 requires occupied slot 1. There is no vacuum alternative in its \(2z\) or \(z\) factor. V2's independently occupiable matter ports instead have
\[
K_{M,R}=\lambda N_{M,R}+|R|\log(1+z)I. \tag{G7}
\]
This uses the actual v2 trace and is false in v1.

## G3. The common-domain local theorem

Let \(\mathcal T_{\rm common}\) be the full parent Hermitian tangent space annihilating the predeclared normalization, \(Q,H,Q_{R_1},Q_{R_2}\), and the three physical state-projector expectations at each endpoint slot \(1,2,4,5\). Exact integer elimination handles dependent budgets: the total rank is 13, including the independent off-diagonal Hamiltonian direction. For joint dimension 1024, the real common tangent dimension is \(1{,}048{,}563\).

**Theorem G.2 — connected conditional local compensation.** For every \(X\in\mathcal T_{\rm common}\), both regions satisfy
\[
dS_{G,R}(X)=\lambda\,dN_{G,R}(X)
=\frac{\lambda}{a}dA_R(X),\qquad
dS_{G,R}(X)+dS_{M,R}(X)=0. \tag{G8}
\]
Here number and area differentials denote expectation variations.

**Proof.** The independently calibrated nonoverlapping face union has \(A_R=aN_{G,R}\). Each endpoint potential in (G6) is a linear combination of the physical endpoint projectors. Their expectation variations vanish by the declared budgets. The remaining geometry derivative is \(\lambda dN_{G,R}\). Adding (G7) leaves \(\lambda dQ_R=0\). Pulling the operators back through the same parent restriction proves the statement on the complete quantum tangent space. Equation (G4) proves it also for physical algebra entropy. ∎

The endpoint observables were chosen before the residual. Their role is to hold seam occupation/flavor preparations fixed. Their potential coefficients may depend on the reservoir without changing those physical observables. The regional charge budgets are also preparation conditions, not consequences of global conservation under unrestricted transport.

| Parent domain | \(R_1\) area residual | \(R_2\) area residual | Compensation |
|---|---:|---:|---|
| Global budgets only | \(6.03248\) | \(12.11932\) | Fails |
| Global plus both regional charges | \(5.84953\) | \(11.95414\) | Same completion defects |
| Declared common domain, including endpoints | \(5.38\times10^{-12}\) | \(4.27\times10^{-12}\) | Both below \(5.44\times10^{-11}\) |

These are full Hilbert–Schmidt operator quotient norms. The exact proof gives zero in the final row. It does not imply arbitrary-cut stationarity.

## G4. Physical reservoir extensions and transfer

Refine the regional algebra by its endpoint states \(b\). This is constraint-preserving because fixed endpoints have the same completion set. The exterior geometry reference in block \(b\) has physical weights \(z^{N_{\bar R}}/Z_{\bar R}(b)\); exterior v2 matter is product thermal. Call their product \(\tau_{\bar R,b}\). The actual compatible-slot extension is
\[
\mathcal E_R(\rho_R)=\bigoplus_b\rho_{R,b}\otimes\tau_{\bar R,b}. \tag{G9}
\]

**Proposition G.3.** This map is CPTP on the seam-block algebra, preserves its regional restriction, and sends the regional reference to the parent reference.

**Proof.** For each endpoint block and each allowed exterior basis state, append that state with amplitude equal to the square root of its conditional probability. Compatibility is identical for every regional basis vector in the block, so each append map is isometric there. Summing the exterior probabilities gives the identity on each block. Reference reconstruction follows from (G5). These are conditional reservoir maps, not copying maps for unknown shared quantum edges. ∎

The exact entropy and modular identities are
\[
S(\mathcal E_R(\rho_R))=S(\rho_R)+\sum_bp_bS(\tau_{\bar R,b}), \tag{G10}
\]
\[
\mathcal E_R^*(K_\sigma)-K_{\sigma_R}
=\bigoplus_bS(\tau_{\bar R,b})I_b. \tag{G11}
\]
The complement factors between its two ends, so its entropy and mean charge are sums of endpoint functions. Fixed endpoint projector expectations control those quantities; no additional entropy budget is needed.

Cross-boundary hopping has zero expectation in the diagonal exterior reservoir, as do exterior growth/hopping terms. Fixing the regional internal interaction expectation together with charge and endpoints consequently controls mean \(H\). The displayed diagonal paths already have zero interaction expectation.

For the following identity use the literal slot restrictions of one parent state, and write \(\Omega=R\cup\bar R\). Define \(F_r(\rho)=S(\rho_{G,r})+S(\rho_{M,r})\), for \(r=R,\Omega\), and the fixed-reference correlation operator
\[
\mathcal L_r=\log\sigma_r-\log\sigma_{G,r}\otimes I-I\otimes\log\sigma_{M,r},
\]
with logarithms on their accessible supports. This operator is distinct from the scalar left-completion factor \(L_R\) in (G6). The first law gives \(dF_r=dS(\rho_r)+d\langle\mathcal L_r\rangle\) at \(\sigma\). Here \(S_{\bar R}=S(\rho_{G\bar R,M\bar R})\) is the **joint** exterior entropy, and \(I(R:\bar R)=S(\rho_R)+S(\rho_{\bar R})-S(\rho_\Omega)\) concerns the spatial region/exterior split, not the geometry/matter split.

Differentiating that entropy identity therefore gives
\[
dF_R=dF_\Omega-dS_{\bar R}+dI(R:\bar R)
+d\langle\mathcal L_R\rangle-d\langle\mathcal L_\Omega\rangle. \tag{G12}
\]
At this diagonal reference (G4) transfers the regional first-law pairing to the physical block-algebra entropy; it does not identify their finite entropy identities. The reservoir explicitly controls the complementary terms. Geometry/matter marginal compensation still requires the separate common-coefficient argument G8. The global and regional references factorize between geometry and matter, so \(\mathcal L_\Omega=\mathcal L_R=0\) and their geometry/matter mutual-information first derivatives vanish; geometry's exterior correlations are a different split.

The code constructs the reservoir Kraus maps through their basis embeddings and probabilities. It verifies trace preservation, the same reference, the seam-valued modular defect, and reconstruction of both common paths under both extensions. Reference errors are below \(3\times10^{-17}\) and path errors below \(7\times10^{-18}\).

## G5. Two independent positive paths across the same overlap

Use physical end growth at slot 3. For \(d=0,1\), the initial word is \((d,0)\); final words are \((d,0,c)\), with \(c=0\) or \(1\). All joins obey the interlock. The equal average over \(d\) is the actual conditional exterior reference for \(R_2\), not a fitted entropy weight.

Let \(\tau_{M,\ne3}\) be the product thermal state on the other four matter ports. Define
\[
X_c=\frac12\sum_{d=0}^1
\left[
|d,0,c\rangle\langle d,0,c|\otimes|0\rangle_3\langle0|
-
|d,0\rangle\langle d,0|\otimes|1\rangle_3\langle1|
\right]\otimes\tau_{M,\ne3}. \tag{G13}
\]
Each positive/negative pair has the same total charge. Endpoint distributions and both regional charges remain fixed; diagonal preparations keep mean interaction/hopping energy unchanged.

The tangents are linearly independent and \(\sigma+tX_c>0\) for
\[
|t|<t_*=0.0277331659\ldots .
\]
There is a two-parameter neighborhood as well: \(|t_0|,|t_1|<t_*/4\) is safely positive since the shared depleted populations lose at most half their reference weight.

For both colors, globally and in both regions,
\[
dS_G/dt=1,\qquad dS_M/dt=-1,\qquad dA/dt=\sqrt3. \tag{G14}
\]
Finite differences of actual reduced entropies verify these values. Both regional restrictions extend back to the *same* parent \(X_c\) through (G9). The overlap statement therefore has explicit common preparations, not separately selected regional responses.

These are ensemble-preparation variations. The equilibrium unitary orbit is constant. A separate off-equilibrium preparation evolved with the frozen \(H\) exhibits real assembly transfer, with area amplitude about \(0.001039\) over the saved interval and conserved total charge. No irreversible equilibration or entropy-production law is inferred.

## G6. Actual flux and exact seam-failure controls

Growth consumes a matter excitation at the same port, preserving \(n_{G,i}+n_{M,i}\). The unrestricted charge flux is from crossing matter hopping. If \(i\in R\), \(j\notin R\), and the crossing term is \(t(b_i^\dagger b_j+b_j^\dagger b_i)\), its contribution is
\[
i[H,Q_R]=it(b_j^\dagger b_i-b_i^\dagger b_j),
\]
summed over the boundary. The code evaluates the commutator directly. For both v2 regions its Hilbert–Schmidt norm is \(3.84666089\), while its reference expectation is zero. Zero mean current does not mean operator isolation.

Endpoint and regional-charge budgets describe controlled preparation/isolation. The full hopping dynamics does not preserve them. The positive local theorem is not a law for every seam-crossing process.

Dropping endpoint conditions has exact failure witnesses even if global and regional charges and mean \(H\) are fixed:

- For \(R_1\), move probability from word \((0,0,0,0)\) to \((0,0,0,1)\), with matter vacuum. Area is unchanged but
  \[
  dS_{G,R_1}=\log\frac{1+2e^{-1}}{1+e^{-1}}>0.
  \]
- For \(R_2\), move from \((0,0)\) to \((0,1)\). Area is again unchanged but \(dS_{G,R_2}=\log2>0\).

Both integrate to positive states near the faithful reference. They change actual seam flavor and are excluded by the predeclared endpoint budgets for that physical reason. Thus the unrestricted failure is proved analytically, not only through floating-point quotient norms.

## G7. V1: the physical matter-capacity comparison

V1 contains vacuum or one matter particle across all five ports. On a region with \(r\) ports,
\[
\sigma_{M,R}(0)=\frac{1+(5-r)e^{-\lambda}}{1+5e^{-\lambda}},\qquad
\sigma_{M,R}(i)=\frac{e^{-\lambda}}{1+5e^{-\lambda}}.
\]
Therefore, on its zero/one-particle support,
\[
K_{M,R}=c_RI+
\left[\lambda+\log(1+(5-r)e^{-\lambda})\right]N_{M,R}. \tag{G15}
\]
The extra term counts the exterior alternatives to a regional vacuum. It cannot be removed as a normalization.

Geometry and its seam law are unchanged. An end-growth path preserving \(Q_R\) has
\[
d(S_{G,R}+S_{M,R})
=-\log(1+(5-r)e^{-\lambda})\,dt. \tag{G16}
\]
For both four-port regions and \(\lambda=1\), this is exactly
\[
-\log(1+e^{-1})=-0.3132616875\ldots .
\]
Global compensation still holds in v1, but local compensation fails even with the same geometric endpoint budgets. V2 explicitly changes the physical reservoir capacity; it does not reinterpret this calculation. V1 remains the sole developed comparison.

## G8. Scientific scope

Every nonempty geometric branch is connected through the actual shared-bus atlas. Vacuum is retained, while the nontrivial paths use connected two- and three-tile branches. Their response is recorded mean area changing through assembly number, not a fixed-number smooth classical shape deformation.

The result includes overlapping regions, one faithful reference, a full common quantum tangent domain, actual constraint-preserving local algebras, compatible reservoir extensions and nonzero area/matter responses. It does not identify this physical interface entropy with an entire bank's vacuum entanglement or renormalized gravitational entropy.

The open strip has no independently reconstructed enclosing three-volume. Its charge is internal U(1), its reference is thermally prepared, and its conditional region family is finite. There is no all-normal spacetime comparison, relativistic modular stress law, continuum locality theorem or independently measured Newton coupling. The achievement is connected conditional statistical area–matter equilibrium with the stated seam and reservoir hypotheses. Fixed-volume gravitational equilibrium remains unproved.

