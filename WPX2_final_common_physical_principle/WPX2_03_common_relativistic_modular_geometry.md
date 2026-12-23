# WPX2 03 — Common relativistic modular geometry: an actual benchmark and its limits

## Decision

The neutral free massless scalar field in supplied \(3+1\)-dimensional Minkowski spacetime is a valid relativistic modular benchmark. It has actual local algebras, a vacuum representation and geometric double-cone modular action. It does **not** pass the common-system feasibility test: neither a physically priced three-dimensional directional quantum service nor an independently dynamical geometry and its boundary entropy has been established in this system. It is not frozen as a principal realization, and Y0 is not achieved.

This conclusion distinguishes an inspected example from a universal impossibility theorem. The exact finite-factor entropy obstruction in [the statistical proof](proofs/conditional_entropy_obstruction.md) has different hypotheses and is not transplanted to the scalar's type III algebras. Conversely, the scalar's modular theorem is not transplanted to the finite WP-X hardware.

The elementary compatibility arguments and exact channel control are in [the proof note](proofs/relativistic_compatibility_boundaries.md). Primary-source inspection depths are recorded in [the source ledger](ledgers/modular_sources.md).

## 1. One actual field, state and localization prescription

Set \(c=\hbar=1\) for this benchmark. The one-particle space is the positive-energy massless scalar space, representable as
\[
\mathcal H_1=L^2(\mathbb R^3,d^3p/(2|\mathbf p|)).
\]
The bosonic Fock representation has vacuum \(\Omega\). For real compactly supported test functions \(f\), let \(W(Ef)\) denote the Weyl observable, with \(E\) the causal propagator of the supplied Minkowski wave operator. Define
\[
\mathcal A(O)=\{W(Ef):\operatorname{supp}f\subset O\}''.
\]
The symplectic form, causal support, positive-frequency splitting and vacuum already use that background. They are physical inputs to this example, not geometry reconstructed from a resource spectrum.

This is a neutral real scalar observable net. No charged-fermion field algebra, parity twist, Gauss-law center, or identification of a full neutral net with a product of current nets is needed. A global sign symmetry can be imposed as an additional observable restriction, but it is not imposed here. Such a restriction would change the regional net and require a new audit.

The free conformal net has the locality, positive-energy and vacuum hypotheses needed for the modular theorem. Lledó's construction supplies a primary free-net reference; this report uses its vacuum-net statement and not an independent rederivation of the full representation-theoretic construction. [Lledó](https://arxiv.org/pdf/math-ph/0006018).

For a conformally covariant vacuum net, Brunetti–Guido–Longo identify local modular groups with the associated geometric one-parameter subgroups under explicit covariance, spectrum, locality, additivity and vacuum assumptions. Their general duality theorem refers to the conformal covering spacetime; its essential-duality statement in Minkowski space must not be silently strengthened. The neutral free scalar in four spacetime dimensions is a specifically identified case with ordinary spacelike double-cone duality. [Brunetti–Guido–Longo, Theorem 2.3 and the free-field discussion](https://arxiv.org/pdf/funct-an/9302008).

Hislop–Longo is the original scalar double-cone reference. Its publisher abstract and metadata were accessible, but its full proof was not obtained in this task. The inspected BGL theorem, rather than an alleged fresh full reading of Hislop–Longo, is the theorem dependency used here. [Hislop–Longo](https://doi.org/10.1007/BF01208372).

## 2. What the ball modular theorem actually supplies

Let \(D_\ell\) be the causal completion of the ball \(B_\ell\) at time zero. Write
\[
\zeta_{D_\ell}
=\frac{\ell^2-t^2-r^2}{2\ell}\,\partial_t
-\frac{t}{\ell}x^i\partial_i,
\qquad
w_{B_\ell}=\frac{\ell^2-r^2}{2\ell}.
\]
In the convention inherited from the WP-Final/WP-M2 audit,
\(\alpha_s(A)=\Delta_{D_\ell}^{is}A\Delta_{D_\ell}^{-is}\)
has point-flow orientation \(-2\pi\zeta_{D_\ell}\); the inverse modular parameter gives the future-directed orientation \(+2\pi\zeta_{D_\ell}\). This sign is fixed by the wedge convention and is not adjusted by fitting a positive lapse.

The theorem concerns the actual standard modular operator of
\((\mathcal A(D_\ell),\Omega)\). The full generator
\(-\log\Delta_{D_\ell}\) acts in the common vacuum representation and includes complementary action. A sharp type III local algebra has no intrinsic trace-class density \(\rho_{D_\ell}\) and no ordinary local von Neumann entropy.

More explicitly, if a vacuum-preserving conformal unitary \(U(g)\) maps the standard wedge pair to the diamond pair on the appropriate conformal cover, then
\[
S_D=U(g)S_WU(g)^*,\qquad
\Delta_D=U(g)\Delta_WU(g)^*,\qquad
J_D=U(g)J_WU(g)^*.
\]
These are the actual Tomita operator, modular operator and modular conjugation of the transformed algebra/reference pair. The elementary closed-operator and polar-decomposition argument is in R1 of the proof note; it involves neither a charged-field projection nor a sharp regional density.

The frequently used expression
\[
K_{B_\ell}^{\mathrm{reg}}
=2\pi\int_{B_\ell}w_{B_\ell}T_{00}^{\mathrm{conf}}\,d^3x
+\text{normalization term}
\]
is a regulated regional modular-Hamiltonian expression, or a justified finite first-law pairing. It is not automatically a self-adjoint operator affiliated with the sharp local algebra. Its scalar-field stress tensor, improvement and possible boundary terms must match the chosen prescription. No convergence of absolute regional entropy or additive constants follows from geometric modular covariance. [Casini–Huerta–Myers, section 2.1 and equation (2.20)](https://arxiv.org/pdf/1102.0440).

This benchmark therefore supplies a real \(3+1\) modular localization result, but its geometric meaning is conditional on an already specified conformal vacuum spacetime. It does not derive that spacetime from modular matrices, from a finite commutator fit, or from a common-standard inclusion fabricated from independently represented finite regions.

## 3. Split inclusions and operational access are different results

For strictly nested double cones with a collar, the free finite-helicity theorem gives a type I intermediate factor; the scalar is the helicity-zero case. The proof uses conformal energy trace estimates. Its conclusion is a split inclusion, not a canonical zero-collar tensor decomposition or a boundary density of states. [Longo–Morinelli–Preta–Rehren, Theorem 5.6](https://arxiv.org/pdf/1806.04967).

A chosen split factor permits a density-matrix description of its restricted normal state. That does not guarantee finite entropy, finite-energy preparation of arbitrary split states, a unique factor choice, or free local ancillas with unlimited accuracy. A collar and its preparation cost cannot disappear when a continuum protocol is called operational.

The local-probe framework gives a stronger physical meaning to some measurements. With a specified probe state \(\nu\), compactly localized coupling and scattering morphism \(\Theta\), the induced system observable is
\[
\varepsilon_\nu(B)=(\operatorname{id}\otimes\nu)\Theta(I\otimes B).
\]
It is unital and completely positive, generally not multiplicative. Causal factorization controls composition of actual measurement instruments. It does not prove that every local observable is measurable by the available apparatus, or assign a coherent quantum communication price. [Fewster–Verch, Theorems 3.2–3.5](https://arxiv.org/pdf/1810.06512).

Thus the physically generated operational algebra is at most the local net algebra until a completeness theorem for the allowed probes, controls and limiting costs is supplied. The equality \(\mathcal A_{\mathrm{op}}(O)=\mathcal A(O)\) is not inferred from using the same letter for both. Restricted gauge-invariant probes would require their own observable-generation argument.

## 4. Directional quantum service: feasible ingredients, missing equality

The same scalar field can carry signals and can couple to quantum probes. The relevant question is substantially stronger: does one independently specified service have reliable coherent shared-label cost
\[
C_n(S;q)=c\,\bigl[\max_{i\in S}u_n(i)-\min_{i\in S}u_n(i)\bigr]\log q
\]
with an attainable protocol, matching converse, physical context ensemble and a genuine resource-theoretic extension?

| Possible service ingredient | Physically meaningful content | Missing implication |
|---|---|---|
| Arrival times of field wavefronts | Clocks and localized probes can test a specified propagation law | Arrival time is not a coherent label-distribution price |
| An ordered line of bounded laboratories | Charged neighboring channels can implement an interval-spanning service under the assumptions of report 02 | Its embedding as every projected direction of one three-dimensional field is not supplied |
| A planar directional interface | The coordinate \(u_n=t-\mathbf n\cdot\mathbf x\) organizes null wavefronts on supplied Minkowski space | A whole transverse plane is not a bounded party; free redistribution over it would hide resources |
| Finite-energy wavepacket transmission | A legitimate field-based protocol candidate | Angular width, localization error, switching, energy, time and decoding must enter an actual rate and converse |
| Isotropic orientation sampling | A physical rotor and repeated experimental contexts could prescribe an ensemble | Rotational symmetry alone does not force users to pay the average rather than optimize a direction or route |
| Vacuum correlations and split structure | A real correlated reference and collared algebraic independence | Neither yields an unlimited free Bell supply or removes preparation and success-probability costs |

An exact plane wave is delocalized and is not a finite-energy localized carrier. A realistic directional protocol can use approximate wavepackets, but its error and resource bounds must be established before the exact mean-width identity can be identified with its price. No lower bound equating those independent operational quantities has been derived here.

There is an instructive exactly solved negative control using this same field class. For sequential gapless two-level detectors coupled through a fixed detector component to a scalar field, Landulfo obtains an entanglement-breaking sender-to-receiver channel despite possible causal classical transmission. Its output depends only on the sender's populations in the coupling basis. Hence this particular mechanism has zero unassisted quantum capacity. This is not a no-go for other detector couplings, encoded wavepackets, coherent control sequences or entanglement-assisted protocols; assistance would itself need a budget. [Landulfo, equations (72)–(77), (92)](https://arxiv.org/pdf/1603.06641).

The field commutator controls causal influence, while covariance and detector details control noise. Geometry alone therefore does not determine this channel's quantum resource price. The exact elementary measure-and-prepare proof is given in the supporting note. It supplies a discriminating analytical mechanism check, not another finite hopping model.

## 5. Same-system geometric deformation is absent

Changing the normal state of a free scalar changes correlation functions. It leaves the field equation, principal symbol and c-number commutator fixed. Moving laboratories changes their positions in that same supplied geometry. An invertible coordinate pullback remains flat as a spacetime metric; on a fixed Euclidean slice the corresponding spatial pullback also remains flat. A different curved slicing of flat spacetime is not a new dynamical ambient gravitational field.

A new constitutive or kinetic tensor can change propagation, but then one must specify its quantum dynamics, detector couplings, reference and regional comparisons. A generic change need not preserve the conformal-vacuum theorem's hypotheses. This is not the claim that all interactions destroy conformal modular geometry: an interacting conformal theory satisfying the same axioms can have the same structural theorem. It still does not obtain an independently dynamical spacetime metric merely from conformal covariance.

The acoustic/constitutive alternative discussed in report 04 is therefore a genuine comparison, not a dismissed illusion. It fails the present feasibility audit because its variable effective geometry, quantum regional modular structure, directional resource costs and boundary statistics have not been established together. A free scalar theorem on fixed Minkowski space cannot fill that gap.

## 6. Physical gluing and its limited consequences

The scalar's local algebras glue by one field equation and one symplectic space: common test functions define the same Weyl observables, additivity uses unions of localization regions, and time-slice relations arise from the actual equation of motion. A probe coupling produces actual scattering and state/instrument maps. These statements are stronger than assigning the same formal operator to two diagrams.

They are nevertheless gluing on supplied spacetime. They do not prove that a resource spectrum reconstructs that spacetime, that gluing changes its curvature, or that a physical boundary multiplicity equals its area. Geometric movement of local algebras under a conformal unitary also does not by itself transport a priced operation set: detectors, switching functions, states, success flags and budgets must be transformed by the same independently admissible physical comparison.

A free Dirac alternative would add an observable-net issue. Charged fields, the even net and the full \(U(1)\)-neutral net are different; neutral charge transporters can straddle disconnected components. Taking fixed points does not generally commute with taking the join of separately invariant component algebras. The corrected WP-M2 net distinctions remain mandatory. The neutral scalar avoids that particular bookkeeping burden but supplies no missing geometry or entropy mechanism.

## 7. Boundary entropy and the final compatibility boundary

No physical geometric subsystem \(G\), sharp-region trace, gravitational corner charge or independently normalized area response is selected by this scalar benchmark. Its entanglement across a spatial boundary is not automatically an entropy of independently dynamical geometry. A split, cutoff or relative-entropy prescription can make specific comparisons meaningful, but its reference, support, comparison map and differentiability must be fixed. Even a finite relative entropy does not itself identify its derivative with independently measured geometric area.

For a moving region or representation, the derivative includes the changing comparison map. The finite first law on one fixed faithful density is insufficient. Any intended entropy–area and compensation laws must be tested on the same physically allowed tangent, with the same regulator/trace prescription and independent energy and volume budgets.

The established result is therefore limited but useful: exact relativistic modular localization is available as a supplied-geometry benchmark, and actual local quantum measurement theory is available in that setting. Their coexistence does not establish the directional service, independently variable curvature, physical geometric boundary entropy or full-domain equilibrium required for a common realization. The [compatibility certificate](common_system_compatibility_certificate.md) marks these missing implications without combining strengths from different models.
