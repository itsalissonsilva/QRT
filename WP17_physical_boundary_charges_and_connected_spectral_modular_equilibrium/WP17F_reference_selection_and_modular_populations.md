# WP17F — Reference selection and modular populations

28 November 2026. **The physical charge selects the modular area coefficient; the degeneracy exponent does not. In the frozen identical-tile phase, an independently prepared common-potential reference gives an exact full-tangent area first law. A different physical reference or a global matter-capacity restriction can destroy the required local relation.**

The principal model is [specification v2](MODEL_SPEC_v2.md). [V1](MODEL_SPEC_v1.md) is retained unchanged as the sole matter-capacity comparison. The version change supplies independently occupiable local matter ports; it changes a physical Hilbert space, not an entropy convention or fitted coefficient. Both specifications precede their numerical residual tests.

## F1. The population obstruction is retained exactly

For an actual block-uniform reference
\[
\sigma_G=\bigoplus_n p_n I_{g_n}/g_n,
\qquad
K_G|_n=\log g_n-\log p_n,
\tag{F1}
\]
the two terms must be kept together. Uniform microstate weights \(p_n=g_n/\sum_mg_m\) make \(K_G\) scalar, even when \(g_n\) grows exponentially with measured area. Equal sector weights would expose \(\log g_n\), but choosing those weights to obtain the desired area coefficient would supply the conclusion.

For conditionally nonuniform states \(\tau_n\), the further operator
\[
R_n=-\log(g_n\tau_n)
\]
appears in (F1). A multiplicity formula does not control this contribution or its first variation. The trace, accessible algebra, reference populations and conditional states remain separate physical inputs.

## F2. What fixes this reference before entropy is computed

The physical interface consists of five docking slots and legal occupied prefixes. Occupied flavors are actual readable boundary states; the local docking interlock forbids adjacent flavor 1. Their dimensions are
\[
g_n=(1,2,3,5,8,13),\qquad \dim\mathcal H_G=32.
\]
No magnetic, virtual-bond or hardware-ancilla multiplicity is appended to this trace.

The independent assembly number \(N_G\) counts occupied tiles. Its phase action and its raising/lowering processes are specified before geometric reconstruction. V2 supplies five matter qubits with \(N_M=\sum_i n_{M,i}\). Its independently fixed bare energy is
\[
H_0=\omega Q,\qquad Q=N_G+N_M,\qquad \omega=1.
\]
The preparation has \(\beta=1\), hence \(\lambda=\beta\omega=1\):
\[
\sigma=\frac{e^{-\lambda Q}}{Z}
=\frac{e^{-\lambda N_G}}{Z_G}\otimes
 \frac{e^{-\lambda N_M}}{Z_M}.
\tag{F2}
\]
The temperature/potential is a supplied physical preparation parameter. It was not obtained from the tile area or the Perron growth rate.

Equivalently, (F2) is the unique maximum-entropy state at its independently specified mean \(Q\). For every state with that same mean,
\[
S(\sigma)-S(\rho)=D(\rho\Vert\sigma)\ge0.
\tag{F3}
\]
This follows by expanding \(D\) and using \(-\log\sigma=\lambda Q+\log Z\). Adding the mean \(H\) budget at the reference value preserves the maximum. It does not turn \(Q\) into an entropy-designed constraint: its value and conservation are fixed by actual matter/assembly transitions.

This is an independently stated statistical preparation principle, not a proof that a small isolated system equilibrates. The selected Hamiltonian
\[
H=Q+H_{\rm ex}+H_{\rm hop}
\]
commutes with \(Q\), so (F2) is stationary under its dynamics. It is Gibbs for \(H_0\), and a stationary generalized equilibrium for \(H\); it is not the canonical state of \(H\). The distinction is tested in F6.

The faithful preparation includes the empty interface \(n=0\), with probability about \(0.38098\). Every nonempty branch is a connected strip; the vacuum has zero area and no normalized spectral geometry. It has not been removed by an unreported conditioning. The nontrivial local growth tests use only \(n=2\to3\).

## F3. The full charge-selected first law

Under (F2),
\[
p_n=\frac{g_ne^{-\lambda n}}{Z_G},
\qquad
K_G=\lambda N_G+\log Z_G\,I,\qquad
K_M=\lambda N_M+\log Z_M\,I.
\tag{F4}
\]
Thus degeneracy contributes to \(p_n\) and the partition function, but cancels from the nonconstant modular coefficient. The frozen geometric construction independently verifies
\[
\widehat A=aN_G,\qquad a=\sqrt3
\tag{F5}
\]
in the common length calibration. This follows from the measured genuine spectral triangles, their shared-edge atlas and the nonoverlapping connected union, not from (F4). The empty branch also satisfies (F5).

**Theorem F.1 — charge-selected boundary area at a reference.** For all supported Hermitian state tangents at the faithful reference,
\[
dS_G=\lambda\,d\langle N_G\rangle
=\frac{\lambda}{a}\,d\langle\widehat A\rangle.
\]
On the independently fixed-total-charge tangent space,
\[
dS_G+dS_M=0.
\tag{F6}
\]
Additional independent budgets, including mean \(H\), may be imposed without weakening either conclusion.

**Proof.** The first law is \(dS_G=\operatorname{Tr}(d\rho_GK_G)\). Insert (F4), use normalization, and then the independently verified operator identity (F5). Summing the two modular gradients leaves \(\lambda Q+\log Z\,I\), annihilated by the declared charge budget. This proves the statement on all quantum tangents, not only diagonal population paths. ∎

The exact finite-change identity also states its limitation:
\[
S(\rho_G)-S(\sigma_G)
=\frac{\lambda}{a}
 \bigl(\langle A\rangle_{\rho_G}-\langle A\rangle_{\sigma_G}\bigr)
-D(\rho_G\Vert\sigma_G).
\tag{F7}
\]
Consequently (F6) is a reference first law, not an absolute affine entropy function on the whole state space. At fixed total mean charge,
\[
\Delta(S_G+S_M)=-D(\rho_G\Vert\sigma_G)-D(\rho_M\Vert\sigma_M)\le0.
\]
Different correlated joint states can share the maximizing marginals; joint and marginal-sum uniqueness are different claims.

The observed area response is the mean of recorded branch areas through real tile assembly. It is not a smooth classical shape deformation at fixed tile number. No three-dimensional volume, fixed-volume response or boost interpretation follows from the internal U(1) relation.

## F4. Complete quotient and actual nontrivial domain

For a fixed physical support \(P\), write
\[
\mathcal C=\operatorname{span}_{\mathbb R}\{P,PQP,PHP\},
\qquad \mathcal T=\mathcal C^\perp .
\]
The exact criteria are
\[
P(B_G-\eta A)P\in\mathcal C,\qquad
P(B_G+B_M)P\in\mathcal C,
\tag{F8}
\]
with \(B_G=K_G\otimes I\), \(B_M=I\otimes K_M\), and \(\eta=\lambda/a\). They follow immediately from (F4)–(F5). They apply to the full faithful quantum state space, including coherent variations.

V2 has joint dimension \(1024\). Exact integer elimination of the diagonal budgets, plus the independent nonzero off-diagonal part of \(H\), gives constraint rank three. Thus the global real tangent dimension is \(1024^2-3=1{,}048{,}573\). The implementation computes the complete operator residual, rather than sampling a handful of tangents:

| Certificate | Hilbert–Schmidt residual |
|---|---:|
| Global geometry entropy minus \((1/\sqrt3)\) area | \(6.52\times10^{-13}\) |
| Global geometry-plus-matter entropy | \(1.33\times10^{-11}\) |

The proof gives exact zero; these residuals check the actual trace and embedding. No fitted coefficient is used. G constructs two independent integrable growth directions, compatible with the same overlapping regions, with
\[
dS_G=1,\qquad dS_M=-1,\qquad d\langle A\rangle=\sqrt3.
\tag{F9}
\]
The positive-state radius for each normalized path is about \(0.0277332\). Hence stationarity is not caused by eliminating all geometry response.

## F5. Count density, thermal density and critical limits

For the formal uncapped connected-word geometry, E gives
\[
g_n=F_{n+2}\sim\frac{\varphi^2}{\sqrt5}\varphi^n,\qquad
\varphi=\frac{1+\sqrt5}{2}.
\]
With \(z=e^{-\lambda}\),
\[
Z_G(\lambda)=\sum_{n\ge0}g_nz^n
=\frac{1+z}{1-z-z^2}
\quad\text{iff }\lambda>\log\varphi.
\tag{F10}
\]
At or below the threshold the series diverges; the rational expression outside its convergence domain is not a partition function.

The densities are
\[
\eta_{\rm count}=\frac{\log\varphi}{\sqrt3}
=0.2778277767\ldots,\qquad
\eta_{\rm charge}=\frac1{\sqrt3}
=0.5773502692\ldots .
\tag{F11}
\]
They differ in the frozen reference. Setting \(\lambda=\log\varphi\) solely to match them would change the selected preparation, and in the uncapped primitive-word ensemble it would destroy normalizability.

There are two qualifications:

1. A finite cap is normal at every finite \(\lambda\), including the critical value. Its first-law coefficient could equal the count exponent if that physical potential were independently selected; this is not the frozen choice.
2. Approaching the threshold from above leaves each state normal. If \(\epsilon=\lambda-\log\varphi\downarrow0\), then \(Z_G\sim c/\epsilon\), \(\langle N\rangle\sim1/\epsilon\), and
   \[
   \frac{S_G}{a\langle N\rangle}
   =\frac{\lambda}{a}+\frac{\log Z_G}{a\langle N\rangle}
   \longrightarrow\eta_{\rm count}.
   \]
   This is a divergent-size nearcritical limit, not an exact normal state at the threshold or a small-ball vacuum limit.

The divergence statement is not universal for every constrained ensemble. If a different independently reduced physical count has \(g_n\sim c\nu^n n^{-\gamma}\), its critical trace can converge for \(\gamma>1\), and its critical mean number/entropy can be finite for \(\gamma>2\). Such gauge or nonlocal corrections are not present in the frozen primitive finite-state strip. They cannot be excluded by applying (F10) beyond its hypotheses.

Changing species area, temperature, charge normalization or physical joining rules can change the coefficient. A common reservoir supplies the same \(\lambda/a\) within this fixed identical-species phase; it does not supply a universal Newton constant.

## F6. The same Hamiltonian's actual Gibbs state is a negative reference control

Compute the genuine canonical state
\[
\tau=\frac{e^{-H}}{\operatorname{Tr}e^{-H}}
\tag{F12}
\]
using the same frozen exchange and hopping couplings. Its partial traces generally have nontrivial mean-force and correlation contributions. The finite calculation gives

| Quantity | Value |
|---|---:|
| \(I_\tau(G:M)\) | \(0.02373226365\) |
| Marginal-sum residual modulo \(I,Q,H\) | \(5.289853254\) |
| Geometry-area residual at the frozen coefficient \(1/\sqrt3\) | \(0.5623705170\) |

The normalized first residual is an explicit Hermitian tangent \(X\) preserving normalization and the two independent budgets. Since \(\|X\|_\infty\le\|X\|_2=1\), \(\tau+tX>0\) for \(|t|<\lambda_{\min}(\tau)/2\). An independent finite difference of the reduced entropies confirms the nonzero derivative. The joint entropy is stationary because \(K_\tau=H+\log Z_\tau I\).

The exact identity explaining the failure is
\[
K_{\tau_G}+K_{\tau_M}=K_\tau+\mathcal L_\tau,\qquad
\mathcal L_\tau=\log\tau-\log\tau_G\otimes I-I\otimes\log\tau_M,
\]
with \(\langle\mathcal L_\tau\rangle=I_\tau(G:M)\). Global Gibbs equilibrium does not force this correlation operator into the independent constraint span. Reduced Gibbs operators contain the Hamiltonians of mean force; the primary definition and its scope were audited in WP16's [source ledger](../WP16_quantum_geometric_entropy_and_spectral_area/ledgers/equilibrium_sources.md).

Thus the positive result is tied to a stated physical preparation. It is not a theorem that arbitrary thermalization of the full interacting Hamiltonian produces the same area first law.

## F7. Local populations and vacuum interpretation

Regional restrictions of (F2) need not retain its simple form. G computes the actual geometric completion weights and the v1 matter-capacity term. No probability is discarded to obtain a convenient regional coefficient.

Nor does a family \(D(\rho\Vert\sigma(q))\) select physical geometry merely because it vanishes at \(\rho=\sigma(q)\). The frozen model specifies its Hilbert trace, number, energy, assembly interaction and reference independently; it does not search over modular references until an area fit appears.

The internal phase action \(e^{-i\theta N_G}\), the reference modular flow and a relativistic boost remain different physical notions. A central contribution acts trivially on its center; the full interface process algebra contains charged growth operations. Neither fact derives Lorentz symmetry or a vacuum regional modular Hamiltonian. A future WP-M realization must identify the actual local algebras, physical vacuum, clock and common comparisons before this statistical mechanism can be used in a gravitational argument.

**Result.** The frozen connected model has a full-tangent charge-selected entropy–area first law and global matter compensation. The count coefficient is independently calculable and different. Conditional local transfer is proved and tested in G; arbitrary-region, fixed-volume and gravitational conclusions remain unproved.
