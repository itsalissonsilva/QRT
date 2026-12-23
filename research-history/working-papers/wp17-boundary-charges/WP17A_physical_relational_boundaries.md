# WP17A — Physical relational boundaries

## Result and physical scope

A physical boundary is specified by accessible quantum relationships, admissible processes, a regional comparison and a physical trace. It need not begin as a surface in a spacetime manifold. It also cannot be inferred uniquely from a density matrix or Hamiltonian without identifying which interfaces and interventions are physically available.

WP17 supplies a connected operational interface, a genuine local spectral atlas, an actual constrained boundary state space and an independently defined assembly charge. Its entropy is the statistical entropy of the accessible interface degrees of freedom. A specified slot embedding additionally supplies regional extension entropies. Neither quantity is declared to be the vacuum entanglement entropy of an emergent spacetime region.

The distinction is consequential. Full quantum edge sharing, matching classical records, matching metric data and imposing a gauge constraint are different operations. Likewise, the compression of a regional factor to a constrained physical space need not remain an algebra. A correct entropy and first-law calculation requires these choices before a geometric interpretation.

## A1. Operational boundary data

Use a physical specification
\[
\mathfrak B=(\mathcal A_{\rm phys},\mathscr P,\omega;
\mathcal A_{\rm in},\mathcal A_{\rm out},
\mathcal B_\partial,\mathcal E,\mathscr G,\mathscr Q,\tau,\mathscr S).
\tag{A1}
\]
Here \(\mathscr P\) is the admitted process and intervention class; the two bank algebras distinguish the regional side and complement operationally; \(\mathcal B_\partial\) is an accessible interface algebra or, when explicitly stated, an interface operator system; \(\mathcal E\) is the physical extension/comparison; \(\mathscr G\) describes gluing; \(\mathscr Q\) gives independent charges and their transformations; \(\tau\) is the counting trace; and \(\mathscr S\) is the calibrated local resource structure.

These symbols are a record of actual physical data, not extra axioms silently extracted from a state. In a finite model, the data can be supplied as Hilbert spaces, matrix algebras, channels, isometries, Hamiltonians and measurements. For a gauge theory, the physical representation and trace must be defined after reduction or through a stated extension.

An operational boundary is justified when:

1. Its interface variables have independent preparation or readout procedures, with distinguishable outcomes and a declared access class.
2. Cross-interface influences are mediated through the specified physical interface processes. A measured change of an interface preparation can change admitted cross-bank output statistics.
3. The regional restriction and gluing are concrete maps, rather than a drawing or a name assigned to a tensor index.
4. The physical constraints and measure decide which interface configurations and multiplicities are real states.
5. Any intrinsic geometry comes from independently calibrated resource data on those same relationships and passes the local compatibility and overlap tests.

The first four requirements make an interface physically meaningful; the fifth gives it the additional geometric interpretation investigated here. A physical boundary can exist without a spectral geometry or area law.

This retains the foundational lesson of WP5G and WP7: stable or correctable algebraic structures can be calculated from specified dynamics, but their accessibility, interface family and operational locality require independent physical controls. A construction that supplies those controls is legitimate; a claim that they arose from the bare state is a different theorem.

## A2. A sufficient finite reconstruction statement

**Proposition A1 (realized finite boundary data).** Suppose the following finite data are independently given:

* a physical Hilbert space H_phys with a specified trace and a family of admissible preparation/readout channels;
* a physical isometry into an ambient regional/complement representation, or actual shared subsystem inclusions that satisfy the gluing constraints;
* accessible interface observables whose statistics distinguish at least two admissible physical preparations and whose associated process interventions can affect a cross-bank output;
* a finite connected two-dimensional simplicial or polyhedral complex with valid face incidence and closed face identifications, whose physical patches have nondegenerate Euclidean simplex metrics reconstructed from genuine local spectral points and calibrated scales;
* isometric metric overlap identifications, compatible shared observable/process maps and the cocycle conditions on multiple overlaps.

Then the construction defines a nontrivial operational boundary, a physical regional restriction channel, a statistical entropy for its chosen trace/extension, and a connected intrinsic piecewise Euclidean geometry with well-defined area. None of these conclusions requires an ambient spacetime manifold or a global Euclidean spectral point.

**Proof.** The admitted readout and intervention channels make the interface distinctions operational, rather than auxiliary labels. The physical isometry gives completely positive trace-preserving restrictions by partial trace; actual subsystem inclusions give the specified shared quantum observables without duplicating them. The physical trace counts the admitted states and defines their entropy.

Glue the independently reconstructed simplices through the declared isometries. The cocycle conditions identify the same geometric points consistently on triple overlaps. With the stated finite nondegenerate complex and valid incidence, the quotient carries the usual intrinsic length metric obtained by infimizing lengths of piecewise patch paths. Connected incidence gives a connected geometry. Area is the sum of face measures after counting each physical face once; identified lower-dimensional edges have zero two-dimensional area. These constructions use geometric and process data, not entropy values. □

The statement does not prove that an arbitrary interface has such data, or that the intrinsic path metric equals unrestricted network preparation cost. D provides an explicit failure of that last implication in the principal construction. It also does not infer a three-dimensional filling from a two-dimensional surface.

## A3. Full quantum sharing is stronger than record matching

Two neighboring patches can share the same physical edge subsystem. Then their edge observables are literally the same operators, and transition maps preserve products, adjoints, states and processes.

Alternatively one can take separate edge registers and impose matching basis labels. The map
\[
|z\rangle\longmapsto |z\rangle_L|z\rangle_R
\]
is a valid isometry, but it copies only the specified orthogonal record structure. It does not make arbitrary noncommuting edge operators simultaneously available on both sides. On the matched code, local compressions retain the diagonal center; an off-diagonal logical operation generally needs a joint operation. Confusing these constructions would turn a classical gluing constraint into a fictitious shared matrix factor.

The principal strip uses actual shared vertex buses on every identified edge. Its counted flavor registers are additional physical interface states subject to a joining interlock. They are not copies of an auxiliary graph label.

## A4. Constraint compression need not produce a regional algebra

Let \(P=P^*=P^2\) be the orthogonal physical support projection on \(\mathcal H_{\rm ext}\), with range \(\mathcal H_{\rm phys}\), and consider a regional factor \(\mathcal A_R\) in the extended space. The map
\[
X\longmapsto PXP
\]
is completely positive, but is generally not multiplicative. Its image can be an operator system rather than a C*-algebra.

**Exact example.** In two qubits retain the blockade subspace
\[
P\mathcal H=\operatorname{span}\{|00\rangle,|01\rangle,|10\rangle\}.
\]
For \(X=\sigma_x\otimes I\), the compressed operator swaps |00⟩ and |10⟩ and annihilates |01⟩. Thus
\[
(PXP)^2=|00\rangle\langle00|+|10\rangle\langle10|
\ne PX^2P=P.
\tag{A2}
\]
Moreover this square is not in the image of the first-qubit algebra: every diagonal compressed first-qubit operator has equal first two diagonal entries, whereas (A2) has entries (1,0,1). The image is not closed under multiplication.

Three legitimate prescriptions must therefore be distinguished:

1. The actual regional density matrix obtained by the specified physical extension and partial trace.
2. The constraint-preserving local algebra
\[
\mathcal A_R^{\rm pres}=
\{X_R\in B(\mathcal H_R):[X_R\otimes I,P]=0\},
\]
represented on the physical support, with its actual trace convention.
3. A restricted-access operator system with a measurement/statistical interpretation, for which an algebraic entropy cannot be assumed without additional structure.

In the strip, literal slot restrictions always give the first prescription. Local seam sectors and controlled interior operations can define the second. The entropy gradients must be calculated with the prescription actually used. At a diagonal faithful reference some first-law gradients can coincide after a seam dephasing, even though the entropies differ away from that reference. Such agreement is a result to check, not a reason to identify the algebras.

## A5. Boundary entropy choices

For a physically realized regional extension
\[
\rho_R^{\rm ext}=\bigoplus_zp_z\rho_z\otimes\tau_z,
\]
the exact entropy is
\[
S_R^{\rm ext}=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_zS(\tau_z).
\tag{A3}
\]
The proof is the spectral decomposition of the blocks: their eigenvalues are products of p_z and the conditional eigenvalues. If \(\tau_z=I/d_z\), the interface term is \(\sum_zp_z\log d_z\). Maximal mixing must follow from the physical extension/state, not from a desire to display an area term.

With fixed \(\tau_z\), the central entropy operator
\[
L_R=\bigoplus_zS(\tau_z)I_z
\]
accounts for that interface contribution only. It is not automatically the entire boundary entropy, a physical boost generator or an independently reconstructed area operator.

For smooth faithful fixed-rank variations,
\[
dS_R^{\rm ext}
=\sum_zdp_z[-\log p_z+S(\rho_z)+S(\tau_z)]
+\sum_zp_zdS(\rho_z)+\sum_zp_zdS(\tau_z).
\tag{A4}
\]
The last term is present if the physical interface state changes. Changing the regional embedding, trace or regulator adds its own comparison terms.

The required distinctions are:

| Quantity | Physical meaning | What it does not establish |
|---|---|---|
| Physical interface multiplicity | Distinguishable allowed bridge states after joining constraints | An area dependence by itself |
| Representation dimension | A factor in a specified gauge representation | The dimension of the invariant physical subspace |
| Gauge-invariant multiplicity | Actual independent invariant states | An extra edge factor to add again |
| Sector probability | Weight selected by the actual ensemble/preparation | A freely adjustable normalization |
| Conditional-state entropy | Mixedness inside a physical sector | The entropy of its support unless maximally mixed |
| Regional extension entropy | Entropy after the actual regional trace | A unique regulator-independent gravitational quantity |
| Statistical interface entropy | Entropy of the accessible boundary subsystem with its actual trace | The entanglement entropy of an entire spacetime region |

The gauge and code decompositions motivating this distinction are recorded with their verified scope in the WP16 source ledgers and the new C/I ledgers. WP17 retains them rather than importing a gravitational interpretation.

## A6. The selected entropy in the principal model

The v2 interface Hilbert space is the span of legal occupied prefix words with physically measured flavors and a local docking interlock. Its dimension and trace come from accessible configurations. Hardware probes and frozen ancillas are separate fixed preparations and are not extra counted modes.

The global selected geometric entropy is
\[
S_{\rm geom}=S(\rho_G)
\]
for this actual interface subsystem, with matter treated separately. This choice is more specific than the entropy of all geometric control variables in WP16: the number and flavor states are physical assembled bridge/interface states, with real joining restrictions and charge-changing processes. The identification is still a model assumption about the physical operational boundary; it is not a derivation that this is the unique gravitational geometric entropy.

The local calculations use the declared slot extension and its reductions. Their completion probabilities and endpoint terms are kept. Any comparison with a smaller constraint-preserving local algebra must identify the algebra and trace explicitly.

The area/number identity will be established geometrically and by the independent U(1) representation. Reference populations will then be calculated from the independent physical charge ensemble. No equal-sector-weight choice or area-dependent dimension is inserted.

## A7. Why the boundary compatibility hypothesis remains conditional

The proposed hypothesis is that gravitational entropy measures a distinguished statistical capacity of relationships that can be consistently glued across a physical boundary. The present model tests a narrower, well-defined statement: connected bridge states have an independently counted trace, a geometric area and a charge-selected first law.

Three mechanisms prevent a universal conclusion:

* Extra physical flavor registers can change the number of boundary states without changing the calibrated geometric service.
* Even at fixed counts, the sector weights can cancel a degeneracy contribution to the modular Hamiltonian.
* One operational interface can support several service classes; compatible local geometry need not be the geometry of unrestricted global resource costs.

WP16's fiber obstruction still applies. If a candidate entropy changes along a physical tangent invisible to the selected area data, it cannot satisfy an area-only first law on that domain. A charge mechanism can avoid this at a specific reference by making the full entropy gradient equal to a physical charge, but it must independently demonstrate the charge–area relation and its domain.

For the identical-tile phase, number is a plausible independent symmetry charge. Its relation to area follows only if the physical geometry verifies equal constituent area, nonoverlapping gluing and fixed calibration. Allowing arbitrary shape or species changes can break that relation while preserving the same particle-number symmetry.

## A8. What has and has not been reconstructed

The physical process/interface specification precedes the geometric reconstruction. A connected intrinsic geometry and actual statistical boundary degrees can then coexist without a predetermined spacetime manifold. The global Hilbert space and the physical operations still contain substantive structure; this is not a unique reconstruction from a bare quantum state.

The current boundary is an open connected two-dimensional interface. Its charge is an internal assembly U(1), and its reference is a physically selected charge ensemble. No enclosing three-volume, Lorentz boost, relativistic vacuum or gravitational normalization has been supplied by these definitions.

The purpose of B–I is to test the nontrivial implications that remain: physical charge/area matching, connected counting, reference populations, actual local flux, overlap-compatible variations and the complete tangent certificates. J states what would additionally be needed for the gravitational theorem.
