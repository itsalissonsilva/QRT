# Actual modular data and propagation in the frozen incidence model

This note concerns only [frozen model v1](../FROZEN_MODEL_v1.md), SHA-256 68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5. It does not replace its reference by a free vacuum or infer a continuum theory from finite modular existence. The executable is [reproduce_modular.py](../code/reproduce_modular.py); the complete results are [modular_diagnostics.json](../data/modular_diagnostics.json) and [modular_validation.json](../data/modular_validation.json).

## 1. The same hopping arm gives the declared erasure channel

During the specified intervention, the selected controller is measured and clamped, competing arms are off, and the transverse controller drive is canceled. On the one-carrier two-port dual-rail space,

\[
H_{\rm arm}=g(z)\,X_{\rm port}\otimes I_{\rm rail},\qquad
U(1)=\cos g\,I-i\sin g\,X_{\rm port}\otimes I_{\rm rail}.
\]

Hence an arbitrary unknown encoded qubit transfers with amplitude \(-i\sin g\), independently of its rail state. The failed amplitude remains at the sender and is discarded under the declared reset convention. The receiver channel, including the empty receiver flag \(e\), is exactly

\[
\mathcal E_z(B)=p_z B\oplus(1-p_z)\operatorname{Tr}(B)|e\rangle\langle e|,
\qquad p_z=\sin^2g(z).
\]

The formula holds linearly for every qubit operator and therefore with an arbitrary reference ancilla. The four-element logical Hermitian basis is checked in the executable; this is stronger than checking only basis-state transfer probabilities.

| Controller record | Coupling | Success probability | Expected attempts per success |
|---|---:|---:|---:|
| \(z=+1\) | 0.8353981634 | 0.5499167083 | 1.8184572043 |
| \(z=-1\) | 0.7353981634 | 0.4500832917 | 2.2218109814 |

Independent repeated attempts give the geometric waiting-time mean \(1/p_z\). Preparing fresh halves of local Bell pairs and retaining successful pairs gives the corresponding reliable assisted entanglement supply. The shared-label converse, cut budgets, and genuine spectral extension require the separately specified resource argument. This calculation does not identify the declared budget with an unrestricted capacity of the autonomous Hamiltonian. The pulse protocol's switching, measurement and reset are physical interventions, not the unmeasured equilibrium evolution.

## 2. Physical regional restriction includes an exterior-particle block

Write the parent basis as \(|g,m\rangle\), with five controller bits \(g\) and one occupied matter mode \(m\in\{0,\ldots,15\}\). Let \(a,b\) denote the retained controller bits and \(e\) the discarded bits. For regional local modes \(i,j\in L_R\), the restriction is

\[
(\sigma_R)_{a i,b j}=\sum_e\sigma_{(a,e)i,(b,e)j},\qquad
(\sigma_R)_{a0,b0}=\sum_e\sum_{m\notin L_R}
\sigma_{(a,e)m,(b,e)m}.
\tag{1}
\]

The symbol \(0\) is a local vacuum, not an additional global particle state. Vacuum–particle matrix elements vanish because the parent has sharp total charge. No conditioning on particle presence or subsequent renormalization is performed.

Both specified regions retain four controllers and five matter ports. Their accessible algebra is

\[
\mathcal A_R=M_{16}\otimes(\mathbb C\oplus M_{10})
\simeq M_{16}\oplus M_{160}.
\tag{2}
\]

Its physical representation uses a 176-dimensional direct-sum Hilbert space. The ordinary physical block trace counts each local state once. Equation (1) is trace preserving, completely positive, and the restriction dual to the physical gauge-invariant algebra embedding. To see the last claim directly, a regional observable \(O=O_0\oplus O_1\) acts as \(O_1\) when the particle is inside and as \(O_0\) on the retained controllers when the particle is outside, with identities on discarded controller degrees of freedom. This is a unital *-homomorphism on (2). Arbitrary vacuum–particle off-block matrices are not in (2), and no multiplicativity claim is made for such matrices.

The executable verifies consistency with both independently implemented marginal reductions, trace preservation, trace adjointness, and multiplication preservation on the accessible algebra.

The two frozen regional algebras also have a literal common overlap. Their shared controllers are \(\{0,1,3\}\) and their shared matter ports are \(\{0,1,3\}\). In the parent one-particle representation,

\[
\mathcal A_{R_0}\cap\mathcal A_{R_1}
=M_8\otimes(\mathbb C\oplus M_6).
\tag{2a}
\]

For the controller part, expand in the five-qubit Pauli basis: only strings supported on the common three controllers occur in both algebras. For each such coefficient, a matter matrix in both algebras has arbitrary entries inside the six common modes and no off-diagonal entries elsewhere. Its diagonal entries outside \(R_0\) must be constant, as must those outside \(R_1\). These constants agree because port 7 lies outside both regions. Their union is the complement of the common modes, proving (2a). This is a finite physical algebra intersection, not an identification with modularly reconstructed localization. It illustrates exactly what literal shared ports do supply.

| Region | Exterior/local-vacuum probability | Local-particle probability | Matter vacuum potential \(-\log p_{\rm vac}\) |
|---|---:|---:|---:|
| \(R_0\) | 0.3912344577 | 0.6087655423 | 0.9384482627 |
| \(R_1\) | 0.3915794352 | 0.6084205648 | 0.9375668845 |

These are restrictions of the single actual reference \(\sigma=e^{-0.8H_{\rm total}}/Z\). Their population terms are physical contributions to the entropy first law. A normalized particle compression would discard roughly 39 percent of the regional probability and change that first law.

## 3. Actual finite GNS and standard-form modular objects

For a faithful finite algebra state, identify its GNS standard Hilbert space with

\[
\mathcal H_R^{\rm std}
=\operatorname{HS}(\mathbb C^{16})\oplus
\operatorname{HS}(\mathbb C^{160}),
\quad
\Omega_R=\sigma_R^{1/2}.
\]

The algebra acts by left multiplication. On this actual direct-sum standard representation,

\[
\Delta_R(X)=\sigma_R X\sigma_R^{-1},\qquad
J_R(X)=X^\dagger,\qquad
S_R=J_R\Delta_R^{1/2}.
\tag{3}
\]

The state modular Hamiltonian is \(K_R=-\log\sigma_R\). It is distinct from the standard-form generator \(-\log\Delta_R\). For an algebra observable,

\[
\alpha_t^R(O)=\sigma_R^{it}O\sigma_R^{-it}
=e^{-itK_R}Oe^{itK_R}.
\tag{4}
\]

To verify the domains and signs here requires no unbounded-operator assumption: the state is faithful and finite. In an eigenbasis of a single actual block with eigenvalues \(\lambda_i>0\),

\[
\Delta_R E_{ij}=\frac{\lambda_i}{\lambda_j}E_{ij},\quad
J_RE_{ij}=E_{ji}\ \text{antilinearly},\quad
S_RE_{ij}=\sqrt{\frac{\lambda_i}{\lambda_j}}E_{ji}.
\tag{5}
\]

Thus \(S_R^2=1\), \(J_R\Delta_RJ_R=\Delta_R^{-1}\), and the complete nonzero matrix-unit KMS pair satisfies
\(\operatorname{Tr}\sigma_R E_{ij}\alpha_{-i}^R(E_{ji})
=\operatorname{Tr}\sigma_RE_{ji}E_{ij}\).
All other matrix-unit pairings vanish on both sides. The implementation exhausts every matrix unit in both blocks: \(16^2+160^2=25{,}856\) units per region. It also verifies the parent standard-form formula on \(M_{512}\).

| Region | Smallest eigenvalue of actual regional state | Largest blockwise \(\Delta_R\) eigenvalue |
|---|---:|---:|
| \(R_0\) | 0.0005386598320 | 30.04007294 |
| \(R_1\) | 0.0005107994112 | 32.86773619 |

Inverse and Tomita identities have errors below \(2.3\times10^{-16}\); the complete matrix-unit KMS error is below \(7\times10^{-18}\). These numerical values check the realized finite state and conventions; the exact identities follow from (5).

Central block populations cancel from ratios within a block and therefore are not recoverable from modular automorphisms alone. They remain in \(\Omega_R\), \(K_R\), physical entropy, and its variations. This is another reason to retain the vacuum block and its actual weight.

Separate regional standard representations do not constitute a common-standard modular inclusion. In the parent Hilbert–Schmidt representation, the cyclic subspace of a proper regional algebra acting on the faithful parent vector has the regional algebra's smaller dimension. It is not the whole parent standard space. No relative-commutant, half-sided-inclusion, modular-conjugation intersection, or geometric-boost theorem is inferred from (3). This limitation is not used as the principal architectural failure; the full spectral-volume mismatch occurs earlier.

## 4. A model-specific reason the covariance logit is invalid

The frozen reference is a canonical state in the sharp one-particle sector. Its matter marginal \(C=\sigma_M\), regarded as the one-particle covariance, is positive definite. For distinct physical modes \(i,j\),

\[
\langle n_i n_j\rangle_{\sigma_M}=0.
\]

A gauge-invariant quasifree CAR state with that same covariance would instead have

\[
\langle n_i n_j\rangle_{\rm quasifree}
=C_{ii}C_{jj}-|C_{ij}|^2>0,
\tag{6}
\]

because every principal \(2\times2\) minor of a positive definite matrix is positive. Thus the actual state is not quasifree on the full CAR algebra. The executable checks all 120 two-mode minors. This failure already follows from the fixed-charge preparation; controller fluctuations add a further reason not to assume Gaussianity.

Consequently \(\log[(1-C)/C]\) would describe a different grand-canonical Gaussian density operator on Fock space. It is not the logarithm of the actual physical canonical density or its regional restriction. Every modular calculation here uses the actual matrix from (1). This scope agrees with the inspected [Peschel derivation](https://arxiv.org/pdf/cond-mat/0212631), which requires the corresponding Gaussian/Wick structure.

## 5. Complete physical-port flow diagnostic

A modular flow may move regions; requiring it to leave every old resource party fixed would impose the wrong test. We instead ask a much narrower, explicit finite question: does the modular image of a physical matter-port algebra equal an algebra localized at **any** single port in the same region?

For one port \(x\), its gauge-invariant one-particle algebra is
\(\mathbb C I_{\rm outside}\oplus M_2\). Use its five-element Hilbert–Schmidt orthonormal Hermitian basis: the four \(2\times2\) Pauli operators, including identity, normalized by \(\sqrt2\), and the complementary occupancy projector normalized by the square root of its rank. In the joint regional model, use \(I_{16}/4\) on controllers. For each candidate target port \(y\), the test projects onto the larger algebra

\[
M_{16}\otimes(\mathbb C I_{\rm outside\ y}\oplus M_2).
\]

Allowing **all** regional controller operators makes this a conservative test of single-matter-port support. Its Hilbert–Schmidt orthogonal projection retains the target \(2\times2\) matter block and replaces the complementary block by its mean trace times identity, for every pair of controller indices.

For the complete source basis \(B_{x,a}\), define

\[
\varepsilon_x(t)=\min_y
\left[\frac15\sum_{a=1}^5
\left\|\alpha_t^R(B_{x,a})
-\mathbb E_y\alpha_t^R(B_{x,a})\right\|_2^2\right]^{1/2}.
\tag{7}
\]

The minimization allows port relabeling. No resource automorphism or invariance of a fixed party is demanded. All five basis operators, all five sources, all five candidate targets, both regions, and the independently computed matter-only and actual joint modular flows are included.

| Region, actual joint state | \(t=0.1\), range over source ports | \(t=0.5\) | \(t=1\) |
|---|---:|---:|---:|
| \(R_0\) | 0.081441–0.146492 | 0.386325–0.639272 | 0.663633–0.878764 |
| \(R_1\) | 0.081442–0.146484 | 0.386326–0.639246 | 0.663632–0.878755 |

At \(t=0\), the residual vanishes to numerical precision. These nonzero results exclude exact transport of a physical port algebra to any single physical port at the tested times. They do **not** prove that no continuum localization, smeared-field interpretation, multiport transported region or appropriate scaling limit exists. No independent geometric modular transport law or continuum scaling family is available for this frozen finite model. Accordingly the conclusion is that the required geometric modular identification remains unestablished; the finite port calculation is a bounded diagnostic, not a universal modular-locality no-go.

## 6. Unmeasured propagation uses the same full Hamiltonian

The autonomous unitary is \(U(t)=e^{-itH_{\rm total}}\), with the transverse controller dynamics retained. Let \(P_x\) project onto the one-particle port \(x\), leaving both rails and all controllers available. If the incidence graph distance from \(x\) to \(y\) is \(d\), then

\[
P_yH^kP_x=0\quad(k<d),\qquad
P_yU(t)P_x=\frac{(-it)^d}{d!}P_yH^dP_x+O(t^{d+1}).
\tag{8}
\]

Each hopping term crosses one incidence edge; controller-only terms do not cross any. At the minimal order \(d\), only shortest paths contribute. Their products of the positive diagonal coupling operators have positive coefficients and cannot cancel. Thus the leading block is nonzero. The power series proves nonzero influence at arbitrarily short positive times along every connected pair, although it is suppressed by its graph distance.

The executable exhausts all 28 unordered port pairs, checks every lower power, and evaluates the full interacting unitary. The maximum graph distance is three. At \(t=0.05\), the largest transition probability over source controller/rail states ranges from \(5.3009\times10^{-9}\) to \(1.7388\times10^{-3}\), and is nonzero for every pair. The quoted probability is \(\|P_yU(t)P_x\|_{\rm op}^2\), not a fitted velocity.

Continuous-time graph hopping has no strict relativistic light cone in this finite sense. This does not contradict approximate finite-speed bounds or a possible relativistic low-energy scaling limit. Neither such a bound with a calibrated geometric speed nor such a limit is derived here. The autonomous evolution and the reset-assisted arm service share hardware but use different allowed interventions; their distinction is physical, not a choice of notation.

## 7. Realization boundary and reproduction

The actual state, physical regional algebras, shared-port embeddings, modular objects, and propagation are computed in one system. These establish specified finite quantum data, not an emergent Lorentzian geometry. The independent all-subset \(V_1\) service discrepancy already prevents the genuine spectral Euclidean cell identification required at X1. No later finite modular or statistical calculation raises the cumulative score above X0.

Run from the workspace:

    python research-history/working-papers/wp-x-common-realization/code/reproduce_modular.py

The current output reports **95/95 checks passed**. Passing a diagnostic means the reported identity or obstruction was reproduced, not that the physical realization gates passed. The code writes only inside WP-X and verifies the frozen specification hash before using the model cache.

Fresh and retained source inspection is recorded in [modular_sources.md](../ledgers/modular_sources.md), and actual predecessor reads in [modular_baseline_inventory.md](../ledgers/modular_baseline_inventory.md). No half-sided modular theorem is newly imported to cover the missing model-specific geometry.

## 8. Preparation-domain audit and a conditional control lemma

**Additional premise, not established by the frozen service:** the following lemma requires coherent isolation of a controlled hopping arm without compulsory measurement of its controller, together with coherent local controller \(SU(2)\), local dual-rail unitary/phase controls, and the usual closure under arbitrarily accurate pulse concatenation. The actual calibrated service measures \(Z_v\) before clamping. Switching used in that instrument does not by itself certify the extra coherent-isolation premise.

Under that additional premise, the finite system is approximately unitarily controllable on its 512-dimensional physical charge sector. Here is an elementary Lie-algebra proof, stated only to locate the missing control assumption.

1. For an isolated arm, discard known controller-only terms from the Lie span, since the local controller generators are available. The remaining generator is \((g_0I+\alpha Z_v)\otimes A\), where \(A\) is the two-rail hopping matrix and \(g_0,\alpha\ne0\). Conjugation by the local \(X_v\) pulse gives \((g_0I-\alpha Z_v)\otimes A\). Their sum and difference supply \(I\otimes A\) and \(Z_v\otimes A\) in the generated Lie algebra.
2. Local rail phases select individual rail edges from \(A\) by commutators with a rank-one mode projector. A second commutator gives the symmetric hopping generator, while the first gives its antisymmetric partner. Local rail rotations connect the two rails. Since the port incidence graph is connected, successive edge commutators generate all mode matrix units and hence \(I\otimes\mathfrak{su}(16)\).
3. Commuting \(Z_v\otimes A\) with this full matter algebra spans \(Z_v\otimes\mathfrak{su}(16)\): its span is a nonzero adjoint-invariant ideal of the simple algebra \(\mathfrak{su}(16)\). Local controller rotations give all three Pauli choices at controller \(v\).
4. Inductively, for a controller Pauli string \(P_S\) and a distinct controller \(v\),
   \([P_S\otimes A,\sigma_v\otimes B]=P_S\sigma_v\otimes[A,B]\),
   with the conventional factors of \(i\) for skew-Hermitian generators. Since \(\mathfrak{su}(16)\) is perfect, this supplies every nonidentity controller Pauli string tensored with every traceless matter generator.
5. Choose a traceless Hermitian matter involution \(D\), with \(D^2=I_{16}\). Commutators of anticommuting controller strings tensored with \(D\) supply every nonidentity controller Pauli string tensored with \(I_{16}\). These strings, together with all strings tensored with traceless matter matrices, form a basis of \(\mathfrak{su}(512)\).

Finite-dimensional product and commutator formulas then approximate exponentials of this generated algebra; compact recurrence can supply inverse evolutions in the reachable closure where a drift is available only for positive time. This is approximate control in the ideal pulse closure, not a bounded-time or finite-bandwidth synthesis guarantee. With independently available reset/preparation of a product controller state and a localized single carrier, universal unitary control plus classical mixing prepares arbitrary density operators to arbitrary accuracy. It does not follow from unitary control alone, which preserves spectra.

For frozen v1, the operational conclusion is narrower: §8 **supplies** the rich physical preparation domain. Positive affine paths \(\sigma+tX\) can be certified as valid states with the declared constraints. A native gate-level realization of every such path under the minimally stated measure-then-clamp service has not been established. Statistical all-tangent negatives therefore apply to that declared preparation domain, and are not silently asserted on an unknown smaller reachable manifold. This qualification does not weaken the earlier service/solid-angle obstruction, which does not depend on arbitrary state preparation.
