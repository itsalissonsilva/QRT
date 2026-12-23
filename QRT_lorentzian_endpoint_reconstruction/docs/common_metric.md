# The common flat metric in three space dimensions

**Existence result.** On the tetrahedral graph, take equal homogeneous hopping strengths in the four-port Wilson–Dirac Hamiltonian and choose its half-filled Gaussian vacuum. Equip the laboratories with the compulsory cut meter specified in this package and a calibrated physical clock. The meter's shared-label prices, the low-momentum matter dispersion and the vacuum modular action on continuum wedges determine the same flat Lorentzian metric. The constructions use the same translation addresses. The hopping law, the vacuum, the admissible relay operations and the charge for those operations are physical inputs. A separate controller with gains set by local hopping measurements also reproduces the spatial tensor for unequal homogeneous strengths. [Anisotropic spatial test](anisotropic_rods.md)

## Construct the metric in the laboratory's coordinates

Use three independent signed port counts $z=(n_1,n_2,n_3)$ with $n_4=0$ as a choice of coordinates on the translation quotient. Its affine structure comes from composing physical translations. Let coordinates $y=a z$ include the fixed reference-bond scale. From a bond price and the prices of the differences between two bonds, polarization gives the spatial Gram matrix in these coordinates:

$$
h=\begin{pmatrix}1&-1/3&-1/3\\-1/3&1&-1/3\\-1/3&-1/3&1\end{pmatrix}.
$$

The Gaussian meter derives these six numbers without requesting a time of flight. Its primitive-price formula also predicts every oblique separation independently of the matter Hamiltonian. The raw register labels, uniform threshold interval and cut-rank bound are given in the pricing report. [Meter and genuine spectral completion](random_cut_rods.md)

In the same primitive coordinates let $p$ be the momentum covector and write the infrared one-particle energies, with $\hbar=1$, as $E_m(p)^2=m^2+p^TDp$. Here $m$ denotes a rest energy in laboratory time units. $D$ is obtained by expanding the actual tetrahedral hopping matrices. Their internal Gram on port labels is $4I-\mathbf1\mathbf1^T$. As shown by the port projection, **$D=c^2h^{-1}$** for one speed $c$. This is an equality of tensors in the same coordinates. The scalar can be measured from a single low-momentum massless flight or from its group speed and the clock. The direction independence then predicts all other massless speeds. The lattice spacing convention and normalization of the hopping Hamiltonian can change the numerical value of $c$; the equality after one calibration is invariant.

For a massive band $v=Dp/E_m$. A coherent clock comparing nearby rest energies has moving-to-rest differential frequency $\partial_m E_m=m/E_m$. Substitution gives

$$
\frac{\nu_{\rm moving}}{\nu_{\rm rest}}
=\sqrt{1-h(v,v)/c^2}.
$$

Both signal propagation and this particular material clock are therefore described by

$$
g(\Delta,\Delta)=-c^2(\Delta t)^2+h_{ij}\Delta y^i\Delta y^j .
$$

The microscopic walk clock or Hamiltonian time and the choice of synchronized laboratory frame give the affine time coordinate. Time was not calculated by taking a logarithm of a resource price. On the homogeneous reference there is no shift in this synchronization; a change of synchronization can produce mixed space–time terms without changing the interval. The measured light shell and spatial Gram fix the translation-invariant quadratic form up to the remaining choice of units. A timing instrument coupled to another operator can count laboratory ticks even when moving. [Metric identification and two-speed counterexample](metric_theorem.md) · [Independent clock and directional tests](dirac_clock.md)

## Which modular transformations preserve this interval?

In the coordinates orthonormal for $h$, the continuum Cauchy dynamics obtained from the lattice Hamiltonian is the free Dirac equation. The occupied projectors of the lattice vacuum converge to its negative-energy projector on fixed smears. Multiplication by the spatial half-space indicator in the same lattice address chart converges to the corresponding projector on continuum Cauchy data. Faithfulness of the continuum wedge excludes eigenvalues at zero and one of its cut covariance. The bounded modular phases of the restricted lattice covariances therefore converge strongly at fixed modular time; the logarithms need not converge in norm. The free-field vacuum wedge theorem identifies that limiting modular action as the Lorentz boost of this very Dirac metric. The argument applies for each fixed wedge normal. Boosts about different normals belong to one continuum spin representation. The direct finite-spacing test evolves one nonzero transverse momentum channel for an axial wedge. [Wedge proof, phase measurements and resolution controls](dirac_wedge.md) · [Bisognano and Wichmann](https://doi.org/10.1063/1.522898)

In the continuum, the support regions of fixed smooth field probes and their boosted images carry the same station and clock coordinates. Assigning point endpoints uses a subsequent shrinking-region limit. The strong convergence argument alone makes no pointwise support claim at finite spacing. In a direction $u$ of unit spatial rod length, write $x_\parallel=h(u,\Delta y)$ and $x_\perp=\Delta y-u x_\parallel$. The two signed longitudinal lengths $c\Delta t\pm x_\parallel$ scale reciprocally. Their negative product plus $h(x_\perp,x_\perp)$ is the interval above. Spatial projections can be obtained by polarizing measured rod lengths. Once these rates and the transverse displacement are independently identified, invariance follows. Choosing arbitrary powers of the two longitudinal lengths would preserve a product but fail the serial composition and spatial calibration checks.

There are three distinct operational scopes:

* The modular limit is for the vacuum **field algebra** with access defined by localization on the actual lattice, with ordinary fermionic grading. The apparatus samples spatial endpoints in its fixed laboratory convention. Conjugation of the entire classical referee, cut counters and every allowed relay by the field's modular group has not been demonstrated.
* The three-dimensional tariff measures an optimal number of *charged crossings* with the cut announced before routing. Native hops on the same side still take time. The proof allows finite-duration routing without imposing a null deadline. An endpoint service executable exactly at every boosted null deadline would be a stronger result. The one-dimensional walk independently tests a null service with a real travelling carrier.
* This is an infrared, homogeneous, flat kinematic result. Arbitrarily small tails of a continuous-time lattice Hamiltonian do not define a strictly relativistic microscopic causal barrier. The exact full-lattice Lorentz symmetry, a universal choice of meter or clock, and a law for a curved metric remain open. Changing an unoccupied flavour's Hamiltonian scale while preserving its vacuum provides a concrete reason an unconditional reconstruction from equal-time prices and modular data alone would fail.

[One-dimensional endpoint comparison](event_intervals.md) · [Original alternative routing tariff](three_dimensions.md) · [Earlier weak-field gravity result](../../QRT_weak_field_prediction/README.md)
