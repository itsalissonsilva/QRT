# WP15C — Fundamental quantum equilibrium principles

28 November 2026. **Result:** relative entropy, complete passivity and constrained information projection supply precise equilibrium principles once their physical comparison, dynamics, reference and measure are specified. They do not independently determine those inputs. Two exact results sharpen the missing step: a moving self-reference has an entire zero-relative-entropy valley, and normalized conditional states lose a scalar state-counting contribution that can change the force on relational geometry. Neither result is a no-go theorem for a genuinely joint geometry–matter statistical theory.

The positive information-projection theorem below applies to noncommuting constraints and a moving family with independently supplied comparison maps. Its geometric envelope derivative shows exactly which force information must be provided. WP15D constructs a separate physical joint-system example, F addresses local transfer, and E tests action/entropy mixed derivatives. No area-dependent prior is selected to manufacture Einstein equilibrium.

P = proved below; L = imported primary result; N = small reproducible illustration; A = physical input; O = unresolved. [Sources](ledgers/modular_equilibrium_sources.md), [baseline](ledgers/modular_equilibrium_baseline.md), [code](code/universal_modular_equilibrium.py), [data](data/equilibrium_information_controls.json). Known ingredients are identified as such; the package-specific organization and obstructions are not historical novelty certifications.

## C1. The exact principle and its domain

For normalized finite densities on a fixed declared algebra and faithful σ,

\[
K_\sigma=-\log\sigma,\quad
\mathcal F_\sigma(\rho)=\operatorname{Tr}\rho K_\sigma-S(\rho),\quad
\mathcal F_\sigma(\rho)-\mathcal F_\sigma(\sigma)=D(\rho\Vert\sigma)\ge0.
\tag{C.1}
\]

Thus \(\delta\mathcal F_\sigma=0\) at σ for every normalized tangent. The first law is
\(dS_\sigma(X)=\operatorname{Tr}K_\sigma X\), not \(dS_\sigma(X)=0\).
The quantum statistical Hessian is

\[
g_\sigma(X,Y)=\operatorname{Tr}[X\,D\log_\sigma(Y)],\qquad
D\log_\sigma(Y)=\int_0^\infty(\sigma+t)^{-1}Y(\sigma+t)^{-1}dt,
\tag{C.2}
\]

with \(D(\sigma+sX\Vert\sigma)=s^2g_\sigma(X,X)/2+O(s^3)\). It is positive on nonzero Hermitian X. This proves a distinguishability minimum, not maximum entropy, dynamical stability or a geometric equation.

For a general von Neumann algebra use normal states in a common standard form and Araki relative entropy,
\(D(\rho\Vert\sigma)=-\langle\xi_\rho,\log\Delta_{\sigma|\rho}\,\xi_\rho\rangle\),
with the usual support and extended-positive-value convention. Positivity and monotonicity survive without regional density matrices. Separately writing \(S(\rho)\) and \(\langle K_\sigma\rangle\) can produce divergent terms in type III; finite relative entropy does not justify subtracting unspecified infinities. A finite first-law pairing requires its own state/domain/renormalization hypotheses. See [Araki 1976](https://www.jstage.jst.go.jp/article/kyotoms1969/11/3/11_3_809/_article/-char/en) and the nonfaithful extension [Araki 1977](https://www.wall.org/~aron/lectures/partII.pdf). **L/P**

Every faithful state has its own modular KMS structure. Defining physical dynamics to be the flow of the state one wishes to select therefore makes KMS satisfaction tautological. In a finite factor this is simply choosing \(H_\sigma=-\beta^{-1}\log\sigma\) after σ is known. A further physical dynamics, conservation law, admissible work process or prior is needed to turn the mathematical equilibrium into a selection rule.

## C2. Complete passivity: a strong physical theorem with explicit inputs

Let \((\mathcal A,\alpha_t)\) be a C*-dynamical system with independently fixed strongly continuous evolution and generator δ. Cyclic perturbations are bounded self-adjoint time-dependent controls that vanish before and after a finite interval, with the differentiability/domain assumptions of the theorem. The equivalent unitary test uses the identity-connected unitaries in \(\mathrm{Dom}\,\delta\):

\[
W_{\rm on}(U)=-i\,\omega(U^*\delta(U))\ge0.
\tag{C.3}
\]

For \(\delta(A)=i[H,A]\), this is
\(\operatorname{Tr}\rho(U^*HU-H)\ge0\).
A passive state cannot supply positive extracted work through the specified cycles. Complete passivity requires the same condition for **every finite tensor power**, with product reference states and the summed physical dynamics. The primary [Pusz–Woronowicz, Definitions 1.1/1.3 and Theorems 1.2/1.4](https://www.researchgate.net/publication/225232187_Passive_states_and_KMS_states_for_general_quantum_systems) characterize the completely passive states as nonnegative-temperature KMS states or ground states. The manuscript is author-uploaded; exact inspection depth is in the ledger. **L**

The theorem does not assume a spatial manifold, so it is available for an abstract relational dynamical algebra. It does assume a time-evolution group, an energy/work convention, copies and the full stated cyclic-operation class. It does not derive these structures. If one permits only unitaries commuting with H, work is identically zero for every state and the resulting restricted passivity condition has no selection power. If controls consume an external resource, its work cost must be included. Replacing tensor copies by a different constrained composition requires a new theorem.

In a nontrivial finite full matrix algebra, faithful completely passive states are Gibbs states \(Z^{-1}e^{-\beta H}\), β≥0. Complete passivity does not determine β; an infinite system can also have multiple KMS phases for the same β and dynamics. Chemical potentials concern independently defined charges and the appropriate work/charge combination; one cannot silently exchange passivity for H with passivity for \(H-\sum\mu_aQ_a\).

**Zero-H and degeneracy control.** If H=0, every state and every tensor power has zero extracted work. Every state is a ground state in the dynamical sense, while finite-β KMS for the trivial dynamics requires a trace. Thus the ground-state alternative matters: complete passivity does not select the maximally mixed state or force entropy stationarity. Degenerate ground spaces similarly allow ground-state distributions. These facts do not contradict Pusz–Woronowicz.

**Passivity is weaker than complete passivity.** For energies (0,1,2), \(p=(0.5,0.4,0.1)\) is diagonal with populations decreasing with energy, hence passive for one copy. In three copies, the ordered configuration (0,0,2) has energy 2 and probability 0.025, while (1,1,1) has energy 3 and probability 0.064. Swapping them extracts

\[
(0.064-0.025)(3-2)=0.039.
\tag{C.4}
\]

This is an explicit allowed three-copy cycle, not an asymptotic assertion. The code verifies the calculation and a Gibbs three-copy control. A finite list of unactivated copy numbers would not certify complete passivity. **P/N**

Passivity therefore supplies a non-tautological equilibrium requirement when dynamics and operations are independent. It can act on a joint Hilbert space containing physical relational geometry and matter, without a prior spatial Hamiltonian density. Whether that joint system reconstructs spectral geometry and has local generalized-entropy equilibrium is an additional question. WP15D/F investigate that stronger transfer; C does not equate it with (C.3).

## C3. What comparison is required when algebras vary

A family \((\mathcal A_R(q),\omega_R(q))\) is not automatically a family of density matrices on one physical sample space. Several valid comparison choices exist, with different meanings.

| Comparison | Independent data needed | Meaning and limitation |
|---|---|---|
| Fixed parent algebra | Actual regional embeddings and global states | Restrictions are physical; different regional algebras still need a comparison channel or transported observable frame for cross-q relative entropy |
| Fixed finite standard bimodule | Labelled left/right actions and faithful states | Gives actual relative modular operators; an abstract equal dimension does not select a physical map |
| Unitary transported subalgebras | Specified U(q) and which states/operations are transported | Changes only access if the global state is held fixed; simultaneous whole-diagram conjugation is relabelling |
| Direct-sum sectors | Physical sector labels, trace weights, probabilities and multiplicities | Can include quantum geometric labels and centers; hidden block probabilities affect entropy |
| Physical channel to a comparison algebra | Independently justified CPTP map and reference treatment | Relative entropy can decrease; equality requires a sufficiency condition, not mere overlap consistency |
| Relative modular cocycle | Two faithful states/weights on the same algebra | Transports modular flows there; does not manufacture an identification between unrelated regional algebras |

For finite dimensions, let a physical comparison channel \(\Phi_q\) send a regional density into a fixed parent/comparison matrix algebra, and put \(r=\Phi_q(\rho)\). For a specified faithful reference s(q), the derivative is

\[
dD(r\Vert s)=\operatorname{Tr}[dr(\log r-\log s)]
-\operatorname{Tr}[r\,D\log_s(ds)],
\quad dr=\Phi_q(d\rho)+(d\Phi_q)(\rho).
\tag{C.5}
\]

The channel/embedding term cannot be dropped. The formula follows by differentiating the trace logarithm and using normalization; it assumes r remains faithful on the declared fixed support. If the dimension/support changes, a direct-sum or other actual comparison must first be constructed.

Changing a comparison convention can change the functional. If both compared states and every relevant observable are conjugated by the same unitary, relative entropy, regional entropy and all physical expectation comparisons are unchanged. If only the accessible algebra moves relative to a fixed parent state, its marginal can change; this is an actual accessibility change **if** the operational controls specify it. In the saved two-qubit example, \(\rho_A=\mathrm{diag}(0.8,0.2)\), \(\rho_B=\mathrm{diag}(0.3,0.7)\), and a partial-swap rotation of the embedding changes regional entropy. Conjugating the whole state and embedding together recovers the original marginal to roundoff. Neither an arbitrary coordinate change nor an unconstrained choice of embeddings is gravitational backreaction. **P/N**

Petz sufficiency identifies when a specified coarse-graining preserves the relative distinguishability of an actual state family. For a normal-state pair with the required finiteness/faithfulness conditions, [Petz, Theorem 4](https://math.bme.hu/~petz/pdf/29suff.pdf) relates equality of restricted relative entropy to inclusion of the relative cocycle and equivalent sufficient-map conditions. This does not say that an arbitrary regional restriction preserves relative entropy, or that recovery implies entropy stationarity. A proper state-preserving conditional expectation in a common cyclic representation remains subject to WP6's obstruction; calling it a recovery map does not remove the hypotheses. **L**

## C4. A moving-reference null-direction theorem

**Theorem C.1 — self-reference cannot select a geometry along its own diagonal.** Let σ(q)>0 be any C2 family of normalized densities after an independently specified comparison. If the admissible domain contains the graph \(\rho=\sigma(q)\), then

\[
\mathcal F(q,\rho)=D(\rho\Vert\sigma(q))
\]

has a zero minimum at **every** point of that graph. For \(\rho(s)=\sigma_0+sX+O(s^2)\) and \(\sigma(q(s))=\sigma_0+sY+O(s^2)\),

\[
D(\rho(s)\Vert\sigma(q(s)))
=\frac{s^2}{2}g_{\sigma_0}(X-Y,X-Y)+O(s^3).
\tag{C.6}
\]

In particular geometry directions with \(X=Y\) have zero Hessian, even when their state entropies, accessible observables or reconstructed geometry change.

**Proof.** Relative entropy is nonnegative and vanishes for equal arguments, proving the entire diagonal valley. At a faithful common point the first derivatives in both normalized arguments vanish. The second derivative in the first argument is g. Differentiating the cross term \(-\operatorname{Tr}\rho\log\sigma\) gives \(-g(X,Y)\); symmetry of the logarithm differential makes the two mixed derivatives equal. Differentiating the identity \(D(\sigma(s)\Vert\sigma(s))=0\) fixes the second-argument Hessian to g. The quadratic form is therefore \(g(X,X)-2g(X,Y)+g(Y,Y)\). Terms involving path accelerations vanish because the first differential is zero. ∎ **P**

The finite example uses \(\sigma(q)\propto\exp[-(0.7+q)Z-0.2qX]\); its entropy changes while diagonal relative entropy is identically zero. A transverse noncommuting variation verifies (C.6) by symmetric finite differences. This is not an obstruction to a domain independently restricting q, or to a prior/reference specified by additional physics. It proves that the self-referenced relative-entropy functional itself supplies no force along that freely admissible graph. Adding a q-dependent term may remove the valley, but that term needs an independent physical origin.

## C5. Information projection and its geometric envelope

Jaynes' [1957 paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.106.620) formulates maximum entropy as inference from specified partial information. His [1968 paper, §§I–III](https://knuthlab.org/courses/2020/BayesianDataAnalysis/resources/papers/jaynes-1968.pdf), explicitly distinguishes constraint information from the extra invariant-measure issue on continuous parameter spaces. In WP15 the physical enumeration and measure must therefore be supplied or derived from additional physical structure; C.3 below proves a precise limitation of normalized conditional data. Quantum relative-entropy projection uses a faithful prior τ. The relation to quantum exponential families and sufficiency is developed by [Jenčová–Petz, §5](https://arxiv.org/pdf/math-ph/0412093). **L/P**

**Theorem C.2 — conditional information projection.** On a fixed finite matrix algebra let τ>0 be normalized, let Q_a be independently supplied self-adjoint constraints, and suppose real multipliers λ_a produce

\[
\sigma=\frac{\exp(\log\tau-\sum_a\lambda_aQ_a)}{Z},
\qquad\operatorname{Tr}\sigma Q_a=c_a.
\tag{C.7}
\]

For every normalized ρ with these same constraint expectations,

\[
D(\rho\Vert\tau)=D(\rho\Vert\sigma)+D(\sigma\Vert\tau).
\tag{C.8}
\]

Thus σ is the unique minimizing information projection. Noncommuting Q_a are allowed. Existence of an interior solution and feasibility of c are separate hypotheses; a boundary minimizer requires support analysis.

**Proof.** Subtract the first two relative entropies. Their difference is \(\operatorname{Tr}\rho(\log\sigma-\log\tau)=-\sum\lambda_ac_a-\log Z\), equal to the same expression with σ. Positivity gives the minimum and uniqueness. ∎ **P, standard identity**

Now let τ(q), Q_a(q) vary smoothly through a physically specified comparison, keep c_a fixed, and suppose the faithful minimizer and multipliers are differentiable. The optimized value \(F(q)=D(\sigma(q)\Vert\tau(q))\) satisfies

\[
\boxed{dF=-\operatorname{Tr}\sigma\,d\log\tau
+\sum_a\lambda_a\operatorname{Tr}\sigma\,dQ_a.}
\tag{C.9}
\]

**Proof.** From (C.8), \(F=-\sum\lambda_ac_a-\log Z\). Differentiating the trace exponential by the Duhamel formula and cyclicity gives
\(d\log Z=\operatorname{Tr}\sigma(d\log\tau-\sum\lambda_a dQ_a-\sum Q_a d\lambda_a)\).
The dλ terms cancel the derivative of the first term. ∎ **P**

Equation (C.9) is a genuine joint-variable envelope theorem. It makes no claim that q is dynamical merely because it is a parameter: q must represent independently identified physical relational degrees of freedom or collective coordinates with a statistical measure, as in D. Minimizing only over ρ at each q leaves the q-force unextremized. An extremum of F over physically admissible q is a further selection rule with the prior and constraint force shown explicitly, not an automatic consequence of the quantum first law.

For a positive **unnormalized** counting operator \(\Theta(q)=e^{L(q)}\), consider instead
\(\Psi(q,\rho)=\operatorname{Tr}\rho(\log\rho-L(q))\).
Its constrained minimizer is \(\sigma\propto e^{L-\sum\lambda Q}\), and its optimized derivative is

\[
d\Psi_*=-\operatorname{Tr}\sigma dL
+\sum_a\lambda_a\operatorname{Tr}\sigma dQ_a.
\tag{C.10}
\]

Writing \(\tau=\Theta/\operatorname{Tr}\Theta\) gives the **same conditional minimizer**, but

\[
F(q)=\Psi_*(q)+\log\operatorname{Tr}\Theta(q).
\tag{C.11}
\]

The additional scalar changes the geometric force. Information projection relative to a normalized prior and statistical extremization with an unnormalized counting measure are therefore different joint-q principles, even when they select identical conditional matter states.

The noncommuting test uses \(L(q)=qZ+0.4X\), \(Q=Z\), c=0.2 and q=0.3. The exact Pythagorean residual is approximately \(-2.1\times10^{-17}\). The optimized normalized-prior force is 0.0772703, the counting-measure force is −0.2, and the missing normalization force is 0.2772703. No area term is involved. This finite example tests the force distinction, not another conventional fixed-geometry Gibbs maximum. **N**

## C6. Scalar normalization invisible to conditional modular information

**Theorem C.3 — normalization ambiguity of a conditional-state reconstruction.** Let \(\Theta(q)>0\) be a smoothly varying finite counting/statistical operator and let φ(q) be real. Define

\[
\widetilde\Theta(q)=e^{\phi(q)}\Theta(q).
\tag{C.12}
\]

Then the normalized conditional density \(\Theta/\operatorname{Tr}\Theta\), all its state–algebra modular data in the same representation, and all conditional-state relative entropies remain unchanged. The same holds for normalized constrained states generated from \(\log\Theta-\sum\lambda_aQ_a\). However,

\[
\log\widetilde Z(q)=\log Z(q)+\phi(q),\quad
d\log\widetilde Z=d\log Z+d\phi.
\tag{C.13}
\]

Thus normalized conditional state/modular information alone cannot determine the geometric force of that unnormalized statistical measure.

**Proof.** The scalar factor cancels in every normalized density. In the constrained exponential it is a scalar identity contribution commuting with all operators and cancels identically on normalization. Modular operators and relative entropies of identical normalized pairs coincide. Taking the logarithm of the unnormalized trace gives (C.13). ∎ **P**

This is a statement of **missing physical data**, not a claim that two different measures are the same physical theory. If q is a dynamical degree of freedom, multiplying its statistical weight by \(e^{\phi(q)}\) changes its distribution, effective force and generally the joint theory. A measured joint state including q probabilities can detect the change. The theorem concerns reconstruction from conditional matter states and their modular data, which do not contain those weights. Actual integer multiplicities, microscopic energies, a trace convention, boundary contributions or a q-measure can remove the ambiguity when independently known. It does not license arbitrary geometry-dependent rescaling after the measure is specified.

The effect is also distinct from a q-independent global normalization, which changes no force. It is related to, but stronger than, the familiar fact that adding a scalar to a fixed modular Hamiltonian changes no automorphism: here the scalar depends on a physically varied coordinate and can change an equilibrium condition. E retains the additional requirement that action and replica entropy use the same fully specified measure. D's independently counted sector multiplicities are possible physical data of precisely the kind absent from conditional modular reconstruction.

## C7. What a viable relational equilibrium principle must supply

The preceding results support a hierarchy of valid, distinct principles:

| Principle | What it proves with its own inputs | What it does not select by itself |
|---|---|---|
| Relative-entropy minimum | Distinguishability minimum relative to a specified state | Reference state, geometry or counting force |
| KMS for physical dynamics | Analytic thermal equilibrium for that evolution and β | Evolution, β, phase or a unique vacuum |
| Complete passivity | Ground/KMS structure under all stated copy cycles | Geometry measure, local entropy stationarity or gravitational coupling |
| Conditional information projection | Unique constrained minimum and exact Pythagorean identity | Physical prior, accessible algebra or q-equilibrium |
| Joint counting ensemble | Genuine statistical force when q and multiplicities are physical | Spectral-area identification or regional transfer without further hypotheses |
| Joint action principle | Stationarity of an independently defined effective action | Replica derivative stationarity without E's mixed-derivative condition |
| Minimal gravitational equilibrium postulate | The conditional spectral–modular Einstein implication in G | Its deeper microscopic origin |

These can be formulated on relational algebras without a prior spatial metric. The necessary physical content lies in the allowed transformations, work accounting, actual q degrees of freedom, charges, comparison maps and measure. Supplying those inputs is not a defect; claiming that the information identities derive them would be.

A defensible candidate for a stronger QRT principle is therefore a **physically specified joint statistical system** with independently counted geometric sectors or dynamical collective variables, a common measure and charges, and a sufficient local-transfer theorem. Its conditional states may then be characterized by C.7 or by passivity, while D/F/E test the genuinely additional geometric and regional equations. It becomes a gravitational derivation only after independent spectral area/curvature, modular matter energy, nontrivial coupled variations and universal normalization have been identified. In their absence Jacobson equilibrium remains the minimal theory's explicit physical postulate, not an inferred consequence of self-KMS or D≥0.

None of the WP13/WP14 fixed-geometry failures refutes such a coupled physical construction. Conversely, a frozen reference, exact whole-diagram relabelling, or a prior chosen to force a target entropy balance does not count as that construction. The whole-region/global Gibbs obstruction is addressed by F's actual extension/conditional-entropy terms; Markov saturation controls a particular entropy combination rather than automatically extremizing every region.

## C8. Reproduction and contribution

~~~powershell
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/universal_modular_equilibrium.py
~~~

The script passes 15 small analytic-control checks across B/C and writes `data/modular_universal_controls.json` and `data/equilibrium_information_controls.json`. It uses NumPy/SciPy and no inherited implementation imports. The finite values check exact counterexamples and differential formulas; they do not establish universal physical equilibrium by simulation.

The strongest general contributions here are the explicit separation of conditional information projection from the joint measure force, the scalar-normalization reconstruction obstruction, and the moving-reference Hessian null directions. Their role is constructive: they identify precisely what additional physical information a successful relational variational theory must contain. They do not assume that this additional information is unavailable in every quantum-relational substrate.
