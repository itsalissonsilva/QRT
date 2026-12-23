# WPX2-05 — Boundary entropy, correlations and the exact conditional-area obstruction

## 1. Result and physical status

**D/O.** Conditional entropy does not provide a general repair of the missing microscopic area law. For an actual faithful finite Gibbs state on a full geometry–matter factor, a nonzero canonical interaction and the complete fixed-energy/fixed-volume preparation tangent imply
\[
dS(G|M)=\eta\,dA\quad\hbox{on the whole tangent}
\iff
\left\{\begin{array}{l}
\sigma_M=I_M/d_M,\\
\eta A_G\in\operatorname{span}_{\mathbb R}\{I_G,V_G\}.
\end{array}\right.
\tag{1}
\]
Here \(A=A_G\otimes I_M\) and \(V=V_G\otimes I_M\) are independently specified geometry observables. If \(\eta\ne0\), the second condition removes every nontrivial normalized fixed-volume area response. The result is necessary and sufficient, not an unsuccessful coefficient fit.

The proof and quantitative strengthening are in [the exact theorem](proofs/conditional_entropy_obstruction.md). They establish **YT2**, an analytical obstruction for a precisely stated class. They do not establish a new common physical architecture or Y0–Y6. No new large finite experiment or physical model has been introduced.

Classification used below: **D** proved mathematics; **L** an imported literature result with its hypotheses; **P** supplied physical input; **C** conditional application; **O** obstruction; **H** an outstanding physical mechanism. Definitions are identified explicitly.

## 2. The entropy prescription must precede the balance test

The choice of entropy determines the first-law covector. Several distinct choices occur in a geometry–matter system:

| Prescription | Exact finite-factor content | Physical question it leaves |
|---|---|---|
| \(S_G\) | Geometry marginal entropy | Why is this subsystem a physical boundary? |
| \(S_G+S_M\) | \(S_{GM}+I(G:M)\) | Is mutual information part of the proposed thermodynamic entropy? |
| \(S(G|M)\) | \(S_{GM}-S_M=S_G-I(G:M)\) | Which observer has matter as usable side information? |
| \(S_{GM}\) | Joint physical entropy | Why should its geometry dependence equal an area derivative? |
| Algebraic regional entropy | Entropy using an identified regional algebra and physical trace | Which center, sector populations and trace weights are measured? |
| Extended entropy | Entropy of an independently specified extension | What physical operation or representation supplies the additional states? |

**D.** These expressions are not interchangeable. In particular
\[
d(S_G+S_M)=dS_{GM}+dI(G:M).
\tag{2}
\]
An interacting Gibbs reference gives \(dS_{GM}=\beta\,dE\) for fixed Hamiltonian and trace. At fixed mean energy, the marginal sum therefore changes by \(dI\). Using \(S_G-I\) removes precisely this term by an entropy identity. It does not independently prove that the resulting quantity is geometric boundary entropy.

The [physical entropy prescription ledger](physical_entropy_prescription_ledger.md) separates these definitions, operational inputs and unresolved identifications. It does not select whichever prescription makes a desired equilibrium equation vanish.

## 3. What quantum state merging actually supplies

**L.** Quantum state merging assigns operational meaning to conditional entropy in an asymptotic task on many independent copies of a finite-dimensional bipartite state. One party transfers its subsystem to a receiver already holding quantum side information, preserving correlations with a purifying reference, with free classical communication and entanglement consumed or returned. The net entanglement cost per copy is \(S(G|M)\), in bits when logarithms are base two. Negative conditional entropy represents net entanglement generation. [Horodecki, Oppenheim and Winter](https://arxiv.org/abs/quant-ph/0512247)

**C/H.** A physical boundary application must identify the two operational parties, their admissible operations, the inaccessible purification, the independent-copy resource, and the cost convention. It must account for energy, gauge and geometry restrictions on that protocol. Matter being mathematically present in a Hilbert factor does not establish that it is usable side information for a boundary observer.

The merging theorem does not identify its cost with a spatial area, an area charge, a local gravitational entropy or a continuum modular generator. A negative value is not by itself an obstruction to a first-derivative law: derivatives can have either sign, and a value identity can involve a fixed reference offset. Conversely replacing the cost by its nonnegative part changes the operational quantity and generally destroys differentiability.

**L/C.** Algebraic smooth-entropy methods extend important information-theoretic tasks to von Neumann algebraic side information. This is relevant methodology, not a theorem that the finite iid merging protocol supplies an arbitrary type-III gravitational boundary entropy. [Berta, Furrer and Scholz](https://arxiv.org/abs/1107.5460)

## 4. Centers, edge states and the physical trace

**D/L.** For a finite algebra \(\mathcal A=\bigoplus_zM_{n_z}\) with its canonical block trace, a state specified by sector probabilities \(p_z\) and normalized block states \(\rho_z\) has
\[
S_{\mathcal A}=H(p)+\sum_zp_zS(\rho_z).
\tag{3}
\]
The central Shannon term remains statistical information even though central operators generate trivial intrinsic automorphisms. Algebra choice and center choice can therefore affect entropy without supplying a corresponding nontrivial modular flow. [Casini, Huerta and Rosabal](https://arxiv.org/abs/1312.1183)

**D/C.** If an actual extension assigns a state \(\chi_z\) to additional physical factors, its entropy adds \(\sum_zp_zS(\chi_z)\). The familiar \(\sum_zp_z\log d_z\) requires maximally mixed added factors of independently fixed dimensions \(d_z\). Gauge-theory edge decompositions and operator-algebra quantum error correction furnish specific such constructions; they do not authorize adding arbitrary degeneracies to manufacture a prescribed area response. [Donnelly](https://arxiv.org/abs/1109.0036), [Harlow](https://arxiv.org/abs/1607.03901)

In a weighted trace \(\tau_w=\sum_zw_z\operatorname{Tr}_z\), the same state functional is represented by \(D_z=p_z\rho_z/w_z\), giving
\[
S_{\tau_w}=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_z\log w_z.
\tag{4}
\]
The trace weights are physical statistical input. They cannot be fitted after a residual test. A central edge-entropy operator obtained from a code is not thereby an independently reconstructed spectral area operator.

If joint and matter restrictions both retain the same classical sector label,
\[
S(G|M)=\sum_zp_z\,[S(\rho_{GM,z})-S(\rho_{M,z})],
\tag{5}
\]
because the two Shannon terms cancel. Equation (5) requires those actual restrictions; it does not justify deleting the center entropy from a different regional prescription.

## 5. Exact full-factor proof

**P.** Take a fixed finite tensor factor \(\mathcal H_G\otimes\mathcal H_M\), ordinary physical trace, faithful Gibbs reference
\[
\sigma=e^{-\beta H}/Z,\qquad \beta\in\mathbb R\ \hbox{finite},
\]
and independent fixed geometry observables \(A_G,V_G\). The complete affine preparation tangent is
\[
\mathcal T=\operatorname{span}_{\mathbb R}\{I,H,V\}^{\perp}.
\tag{6}
\]
This is an explicitly supplied physical capability. Positivity of nearby densities does not prove native control synthesis.

**Definition.** The genuine interaction is the projection of \(H\) onto
\(\operatorname{Herm}_0(G)\otimes\operatorname{Herm}_0(M)\), denoted \(H_{\rm int}\). A named coupling term may contain only one-factor contributions; the theorem requires \(H_{\rm int}\ne0\).

**D.** The conditional entropy gradient at the reference is
\[
B_{\rm cond}=K_\sigma-I_G\otimes K_M,\qquad
K_\sigma=\beta H+\log Z\,I,\quad K_M=-\log\sigma_M.
\]
Hence compensation with matter is automatic:
\[
dS(G|M)+dS_M=dS_{GM}=\beta\,dE=0\quad\hbox{on }\mathcal T.
\tag{7}
\]
But the area law requires the separate annihilator condition
\[
I_G\otimes K_M+\eta A=aI+bH+cV.
\tag{8}
\]
The interaction projection of (8) is \(0=bH_{\rm int}\), so \(b=0\). Its pure-matter traceless projection forces \(K_M\) scalar. Its geometry projection then forces \(\eta A_G\) affine in \(V_G\). These are (1); they also suffice, by reversing the argument.

No assumption that all interacting marginals are nonmaximally mixed is made. Symmetry can yield a maximally mixed marginal. The area-affine-volume condition still makes the nonzero-coefficient law trivial at fixed volume.

## 6. Quantitative failure and a positive witness

**D.** Let \(\mathcal D_0=\operatorname{span}\{I,V\}\), and set
\[
h=\Pi_{\mathcal D_0^\perp}H=h_{\rm loc}+H_{\rm int},\qquad
b=\Pi_{\mathcal D_0^\perp}(I\otimes K_M+\eta A).
\]
The exact quotient residual \(r_\eta=\Pi_{\mathcal T}(I\otimes K_M+\eta A)\) obeys
\[
\|r_\eta\|_2^2
=\|b\|_2^2-\frac{\langle b,h_{\rm loc}\rangle^2}
{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}
\ge
\frac{\|H_{\rm int}\|_2^2}
{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}\|b\|_2^2,
\tag{9}
\]
\[
\|b\|_2^2=d_G\|K_M^0\|_2^2+
\eta^2d_M\|A_G^\perp\|_2^2.
\tag{10}
\]
Here \(K_M^0\) is traceless, and \(A_G^\perp\) is orthogonal to \(I_G,V_G\).

When \(r_\eta\ne0\), \(X=-r_\eta/\|r_\eta\|_2\) fixes every budget and gives
\[
[dS(G|M)-\eta dA](X)=\|r_\eta\|_2>0.
\]
The actual states \(\sigma+sX\) are positive for \(|s|<\lambda_{\min}(\sigma)\), with budgets fixed exactly. This provides a two-sided integrated density path. It does not add preparation operations to the physical model.

The bound is finite-dimensional and uses a stated Hilbert–Schmidt norm. It need not stay uniformly positive as the interaction vanishes or a regulator changes. It is not a substitute for a continuum response estimate on physical tangents.

## 7. Exceptions that change the problem

**D/C.** At \(\eta=0\), the exact criterion is only \(\sigma_M=I_M/d_M\). At \(\beta=0\), the conditional derivative vanishes, and a nonzero area coefficient still requires trivial fixed-volume area. There is no division by temperature in the proof. Zero-temperature nonfaithful limits need another domain.

With \(H_{\rm int}=0\), the coefficient of \(H\) in (8) need not vanish. The proof supplies a six-dimensional exact product-Gibbs exception with nonconstant volume and a fixed-energy/fixed-volume tangent having \(dA=1\). It demonstrates necessity of the interaction hypothesis, without claiming an independently physical geometric area.

Extra independently derived constraints, smaller preparation manifolds, nonfactor physical support, relational area or volume carrying interaction components, moving comparisons, and algebraic continuum settings may all alter the conclusion. Each requires its own complete operator criterion. Gauge terminology, a restricted path chosen after fitting, or a modular-expectation budget defined from the desired entropy does not establish an evasion.

**C/O.** The preserved WP-X finite reference lies inside the full-factor class despite its fixed one-particle matter sector: its physical support is \(G_{32}\otimes M_{16}\). Its nonzero interaction, purely geometric observables and nonmaximally mixed matter marginal make a conditional-area repair fail on its supplied full tangent, including at \(\eta=0\). This is a deduction from preserved definitions and proofs; none of its programs was rerun or its files changed.

## 8. Regional compensation and changing comparisons

**D.** For fixed physical maps from one parent,
\[
B_{{\rm cond},R}
=\Phi_{GM,R}^*K_{GM,R}-\Phi_{M,R}^*K_{M,R}.
\tag{11}
\]
The regional area test uses this full pullback on the actual common parent tangent. Conditional plus matter entropy equals the joint region's entropy, not the parent's entropy. Even for a tensor complement,
\[
dS(R)=dS(\Omega)-dS(\bar R)+dI(R:\bar R),
\tag{12}
\]
so global Gibbs stationarity leaves exterior and correlation terms.

Moving maps contribute \(\operatorname{Tr}K_R\,\dot\Phi_R(\sigma)\). Moving observables contribute \(\operatorname{Tr}\sigma\dot A\). For a differentiable physical trace \(\tau_s\) and normalized densities \(D_s\), the complete entropy derivative is
\[
\dot S=\tau_0(K\dot D)+\dot\tau[\sigma(1+K)].
\tag{13}
\]
The [physical variation-domain certificate](physical_variation_domain_certificate.md) proves these formulas, includes the energy-work term, and gives the correlation-aware gravitational residual with all signs.

**H.** A successful boundary mechanism must supply these physical restrictions, trace, comparison and preparation domain independently, then derive the area covector on that domain. Conditional compensation supplies only one algebraic part of this task. No such complete common mechanism has been established here.
