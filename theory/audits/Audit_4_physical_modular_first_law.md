# Audit 4 — Physical modular first laws

Canonical interfaces: **V, VII, VIII, X and XI**. The audit separates the finite information identity from physical stress response, equilibrium, geometry and gravitational normalization. See [F](../theorems/WPFinal_F_modular_relativity_and_compatibility.md), [G](../theorems/WPFinal_G_quantum_relational_statistical_mechanics.md) and the [operational modular proof note](../proofs/operational_modular_theorems.md).

## 1. Fixed-algebra identity and tangent domain

For a faithful density \(\sigma\) on a fixed finite physical algebra with a fixed trace, and a differentiable normalized path \(\rho_\epsilon=\sigma+\epsilon X+o(\epsilon)\),
\[
dS_\sigma(X)=\operatorname{Tr}(KX),\qquad K=-\log\sigma.
\]
The omitted identity term vanishes because \(\operatorname{Tr}X=0\). This is **D**. It is not equilibrium. Relative entropy has zero first derivative at equality and a positive second variation:
\[
D(\sigma+\epsilon X\Vert\sigma)
={\epsilon^2\over2}\int_0^\infty
\operatorname{Tr}X(\sigma+t)^{-1}X(\sigma+t)^{-1}\,dt+o(\epsilon^2).
\]
The resolvent formula is valid on the fixed faithful support. Support entry, nonfaithful reference and divergent continuum expressions require separate treatment.

On the full real tangent
\[
\mathcal T=\{X=X^*:\operatorname{Tr}X=0,\ \operatorname{Tr}(Q_aX)=0\},
\]
entropy stationarity holds iff \(K\) belongs to the real span of \(1,Q_a\), after compression to the actual support and removal of dependent constraints. On a smaller physical tangent, the exact statement is that \(K\) annihilates that tangent; equality modulo the full unconstrained span would be too strong. This is the quotient criterion in Theorem VII.

In particular, if independent matter variations at fixed geometry and volume include all traceless Hermitian matrices on an allowed block, generalized-entropy stationarity requires the corresponding modular Hamiltonian to be scalar on that block, unless another independently varying term compensates it. Allowed center-sector variations impose additional constraints on block constants. Neither HSMI nor a geometric modular flow supplies this compensation.

## 2. What changes when the subsystem or reference changes

The identity above fixes the comparison. If \(\rho(q)\) is transported through a specified algebra embedding/comparison \(\mathcal T_q\), its pulled-back derivative contains both \(d\rho\) and \(d\mathcal T_q\). If the physical trace itself varies, differentiation also contains the trace/measure derivative. If a reference changes, it must be differentiated as part of the chosen functional, rather than silently held fixed in a formula for a different problem.

For \(\rho=\bigoplus_z p_z\alpha_z\), \(\operatorname{Tr}\alpha_z=1\), the state modular Hamiltonian on the block is
\[
K_z=-\log p_z-\log\alpha_z.
\]
For the conditional maximally mixed block \(\alpha_z=1_{d_z}/d_z\), it becomes \(\log d_z-\log p_z\). Uniform microscopic trace weights \(p_z\propto d_z\) cancel the apparent dimension term. A count law \(\log d_z\simeq\eta A_z\) alone therefore does not prove the operator relation or first law \(dS=\eta\,dA\). Edge multiplicities, physical centers and changing comparison terms must be retained. This is the substantive WP16 correction carried into Final.

## 3. Standard generator, regional state and geometric sign

For a faithful matrix state in standard Hilbert–Schmidt form,
\[
\Delta_\sigma=L_\sigma R_{\sigma^{-1}},\qquad
-\log\Delta_\sigma=L_K-R_K.
\]
The operators \(K\) and \(-\log\Delta\) are not interchangeable. In type III there is no intrinsic regional trace-class density and no finite intrinsic von Neumann entropy. A sharp-region expression involving \(\int wT_{00}\) can be a formal/regulated regional modular-Hamiltonian expression or a finite first-law pairing. It is not automatically a local affiliated self-adjoint operator: modular automorphisms can be outer. The actual common-representation generator includes complementary action.

With \(\sigma_t=\operatorname{Ad}\Delta^{it}\), the standard conformal-diamond formula has modular velocity \(-2\pi\zeta\), where \(\zeta\) is future pointing at the central slice. The independently normalized stress response is
\[
\delta S_B={2\pi\over\hbar}\int_B w_B\,\delta\langle T_{ab}\rangle u^au^b\,dV
\]
under the conformal-vacuum, stress-tensor, domain, regulator and comparison assumptions that justify it. Flipping a geometric flow parameter does not flip this positive response coefficient. The conventions are compatible with the Borchers dilation law used in Audit 3.

## 4. Conditions for a physical stress first law

The following are distinct premises, not outputs of the finite entropy derivative:

| Premise | Why it is needed | Final status |
|---|---|---|
| Actual accessible algebra and faithful/standard reference | Determines which modular objects exist | R in verified models; P/C otherwise |
| Physical selection of that reference relative to independently specified dynamics/charges | Prevents self-KMS from being used as a vacuum-selection principle | P, or conditional VII |
| Local net and geometric modular covariance | Identifies algebra automorphisms with a physical region flow | L/C; specific free R |
| Stress tensor generating the same physical symmetry, with fixed clock and \(\hbar\) | Converts dimensionless modular response into physical energy response | C outside stated QFT realizations |
| Same comparison map, support, regulator and measure | Makes the variations refer to one physical problem | P/C |
| Complete allowed tangent and boundary/center data | Makes a projected numerical residual an actual first-law certificate | D criterion, model-dependent R/N |
| Matched gravitational entropy/action normalization | Needed for a Newton coupling identification | C; not supplied by modular theory |

The conformal vacuum ball formula is an imported QFT result, not a consequence of an arbitrary lattice covariance. The microscopic WP14 result is a \(1+1\)-dimensional chiral limit with a supplied reference. Its interval weight supplies neither a nonzero higher-dimensional scalar-curvature adjoint nor a \(3+1\) gravitational derivation.

## 5. Physical realizations and exact failure controls

WP17 verifies a connected material-interface conditional entropy/charge first law. Its actual word-interface algebra, faithful reference, physical number charge and rigid face area give a conditional charge-area relation. The stated seam constraints are essential; the geometry has macroscopic area rank one, and the reference is not generically the Gibbs state of the full interacting Hamiltonian. Material-interface entropy is not automatically bank-vacuum entanglement entropy, a boost charge or gravitational entropy.

WP15's correlated relational equilibrium and WP16's variable-area statistical shell are separate models. Their successes cannot be combined into a single model by identifying their measures, tangents or geometric observables after the fact. In particular, a scalar statistical slope is weaker than a full modular-operator equality modulo the physical constraints.

For a fixed physical trace family \(Z_n(q)=\tau_{\rm phys}(W(q)^n)\), scalar changes \(W\mapsto e^{-f(q)}W\) leave normalized conditional states and their modular automorphisms unchanged while changing the unnormalized effective action and the physical \(q\)-force. Thus conditional modular data cannot determine absolute gravitational normalization. The full dynamics differs; this is not a gauge equivalence of complete theories.

## 6. Final verdict

The finite fixed-reference first law and its constraint quotient are **D**. Geometric modular reconstruction is **L/C**, with specified low-dimensional **R** cases. A physical diamond stress first law is **C** with explicit QFT, clock, regulator and domain premises. Entropy stationarity, charge-selected area, weighted geometry and Einstein's equation are later conditional interfaces; none follows by renaming \(K\), fitting one weight, or observing a vanishing first derivative of relative entropy. This audit leaves those stronger hypotheses visible rather than upgrading them to derived facts.
