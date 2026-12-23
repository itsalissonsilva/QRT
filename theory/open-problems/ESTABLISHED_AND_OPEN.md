# What is established and what remains open

Quantum Relational Theory asks whether the cost of sharing a quantum state, the propagation of a signal and the entropy of a region can all describe the same geometry.

**The framework gives conditions under which the linearized Einstein equation follows from entropy equilibrium.** Several models satisfy parts of the argument. We have yet to find one microscopic system that satisfies all of them.

## What the proofs establish

**Spatial geometry.** Four laboratories can measure six Bell pair costs. If the calibrated costs form the edge lengths of a Euclidean tetrahedron, they determine its volume and angles. We give tests for extending prices to a point of Strassen’s asymptotic spectrum and for matching the units of neighboring regions. When adjacent tetrahedra agree on their common faces, the angles around each interior edge determine its Regge curvature. [Geometry and curvature proofs](../proofs/spectral_geometry_and_curvature.md)

**Causality and time.** We can test whether an intervention at one laboratory changes the statistics of an observation at another. For suitable nested algebras of observables, modular flow generates translations along a line. Recovering the physical intervals on that line requires a further condition on which observables the laboratories can access. In higher dimensions we assume additional structure for the regions and their algebras. If the resource distance is a length metric with the usual topology and respects the same translations and rotations as the reconstructed space, one calibration fixes its scale. [Operational and modular proofs](../proofs/operational_modular_theorems.md)

**Entropy and gravitation.** For a ball of radius $\ell$ in a flat reference geometry, the same weight

$$
w_B(r)=\frac{\ell^2-r^2}{2\ell}
$$

appears in two independent calculations. It weights the change in spatial curvature that determines the area variation at fixed volume. In a conformal vacuum it also weights the change in energy density that determines the matter entropy variation.

The shared weight lets us compare the two changes. Whether they cancel is a separate question. The [statistical argument](../proofs/statistical_equilibrium.md) tests cancellation for every allowed perturbation and specifies when a conserved charge ties geometric entropy to area.

### When does the linearized Einstein equation follow?

The [gravitational equilibrium proof](../proofs/gravitational_equilibrium.md) requires all of the following conditions.

- Both calculations describe the same ball, reference state and physical perturbations.
- The change in geometric entropy is proportional to the change in area, with a universal coefficient. The matter entropy responds to the local stress tensor with the weight above.
- At fixed volume, the first variations of the two entropies cancel for all sufficiently small balls in an open set of observer frames.
- As the balls shrink, the errors vanish faster than the leading curvature and matter contributions.

## What individual models demonstrate

- **Geometry and propagation.** In a [quantum circuit with noisy links](../review/lorentziann.md), the minimum expected cost of a Bell pair at large distances is twice the earliest signal arrival time in the chosen units. As the number of internal variables increases, the common propagation front approaches a sphere. The circuit still supplies a clock and a prescribed set of connections.
- **Modular flow.** A free-field model recovers the modular action on wedges in a continuum limit with specified field observables and a chosen vacuum. Deriving those choices from the microscopic dynamics remains open.
- **Equilibrium.** A connected strip of triangular cells exhibits entropy compensation for the whole strip and for two overlapping regions under specified preparation constraints. It has no enclosed three-dimensional volume.

These results come from mathematical models and numerical calculations. The [model comparison](../physical-realizations/QRT_common_model_compatibility_matrix.md) lists the assumptions tested in the earlier constructions.

## What the counterexamples rule out

- Ordinary tensor rank data cannot determine the entropy of an arbitrary quantum state. Locally consistent prices can also fail to extend to one global spectral point.
- Entropy can change at fixed area. Even when entropy changes cancel for a whole system, they can fail to cancel within a smaller region.
- Agreement of dynamical phases alone does not establish that modular flow acts on the correct local observables.
- The partition function $Z_1$ alone does not specify the physical trace used to compute replica entropy. Stationarity of the ordinary action alone does not imply stationarity of that entropy.

## What one microscopic system still needs to explain

The same dynamics must select a reference state and local observables whose modular flow agrees with the geometry measured by resource costs and signal propagation. That geometry must admit a three-dimensional continuum limit in which volume and curvature vary in a controlled way.

The system must also explain why the same coefficient relates geometric entropy to area across regions and perturbations. Finally, the Newton constant inferred from that coefficient must agree with the one measured independently through gravitational dynamics. The present argument covers linear perturbations about equilibrium. Nonlinear gravity and departures from equilibrium remain open.

[Primary theorems and assumptions](../theorems/QRT_principal_theorems.md) · [Six open conjectures and their physical tests](QRT_open_conjectures.md)
