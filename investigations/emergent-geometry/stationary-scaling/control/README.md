# A stationary control with a critical geometry-carrying field

A finite-range Hamiltonian on the connected three-dimensional BCC lattice admits stationary states with a nonzero, matter-subtracted information density that approaches \(K/u^2\). Their geometry-carrying field directly controls the hopping measured by a local rod. The massless and massive versions give very different answers to the same experiment. This construction replaces the original rotor sector with a Wilson fermion field. Its solvability comes from an on-site unitary transformation, and its critical point is chosen at the level of the local Hamiltonian.

## Physical registers and stationary state

Each station has a geometry field \(c\) with four Dirac components and two flavors, a geometry qubit \(b\), a matter qubit \(r\), and a propagating four-component test port \(p\). Thus \(C=(c,b)\) and \(M=(r,p)\). The two geometry flavors have the same nearest-neighbor BCC Wilson Hamiltonian \(H_W(m)\), with Wilson parameter \(1/2\). At each station include an on-site projector \(1-|\Phi\rangle\langle\Phi|_{br}\), where \(|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2\). Apply the fixed on-site unitary \(U_x=(-1)^{\hat r_x N_{c,x}}\), where \(\hat r_x\) is the matter bit occupation. The physical Hamiltonian is

\[
H=U\left[H_W(m)+\sum_x(1-|\Phi\rangle\langle\Phi|_{b_x r_x})\right]U^\dagger
 +\sum_{e}G_e h_e(p),\qquad U=\prod_x U_x .
\]

Here \(h_e(p)\) is the inherited number-conserving Wilson edge operator, including its assigned Wilson onsite terms. In the physical variables \(c_x^\dagger T_e c_y\) is multiplied by \(Z_{r,x}Z_{r,y}\). The on-site qubit term also depends on geometry parity. For the state before applying \(U\), fill all negative-energy orbitals of one flavor spinor \(|v\rangle\), leave its orthogonal flavor and the probe empty, and put each spin pair in \(|\Phi\rangle\). Applying \(U\) gives an exact pure eigenstate of the displayed Hamiltonian. The probe interaction annihilates its vacuum. On the invariant empty-probe sector, the state minimizes the energy at the specified flavor populations. Unrestricted filling would occupy the other flavor too. The preparation is stationary at every tested polarization and is a constrained ground state.

## Independent rod calibration

Let \(D_x=N_{c,x,\uparrow}-N_{c,x,\downarrow}\), \(e=xy\), \(s=1/16\), and \(\gamma=1/4\). Use the fixed local gain

\[
G_e=1+\gamma\left[(1-s)(D_x+D_y)/8+s(Z_{b,x}+Z_{b,y})/2\right].
\]

Its spectrum lies between 0.75 and 1.25. A particle injected at \(x\) has short-time arrival probability at \(y\) equal to the calibrated bare-edge probability times \(\langle G_e^2\rangle\), to leading order in time. All four rod orientations have the same readout \(J=\sqrt{\langle G_e^2\rangle}\) by homogeneous cubic symmetry. Both terms in \(G_e\) are physical geometry observables and commute with \(U\). The gain variance at nonzero \(\gamma\) matters for this experiment. Long-time probe propagation through these fluctuating gains has not been used to reconstruct a common spacetime.

Let \(z=\langle v|\sigma_z|v\rangle\) and \(P\) be the one-flavor occupied projector restricted to the two endpoint stations. Writing \(T=\operatorname{tr}P=4\) and \(V=\operatorname{tr}P^2\), the mean and variance of \(D_x+D_y\) are \(zT\) and \(T-z^2V\). The spin part has zero mean and variance \(s^2/2\) in the square bracket. These results follow from the Slater covariance and the independent on-site spin pairs. Alternatively each eigenmode of \(P\) gives a three-outcome distribution of charge \(-1,0,1\). The code convolves all eight distributions with the measured spin distribution and obtains the same RMS gain. At \(m=0\), \(V=2.962002884\). Solving the rod equation at \(J=0.9,1,1.1\) selects \(z=-0.8612522,-0.0151803,0.8466086\) before any entropy is calculated.

## The complete-system subtraction

For disjoint regions \(A,B\), \(U\) factors over \(A,B\) and the complement. It preserves the complete mutual information, and the original on-site \((b,r)\) pairs contribute nothing across the gap. Moreover the matter bits alone are exactly a product of maximally mixed states. Tracing each physical \(b\) kills the off-diagonal branches of its \(r\) bit, and their joint probabilities are uniform. The ports are in the vacuum. Therefore

\[
 I(C_AM_A:C_BM_B)=I_{\rm Wilson}(A:B),\qquad I(M_A:M_B)=0 .
\]

No entropies have been assigned to individual links. The long-range signal is in the sector whose local densities set the rod transfer. The measured function uses access to the full regional system. A specific readout restricted to densities alone can have a different information content. The non-Gaussian physical state is amenable to an exact Gaussian calculation because the entire dressing acts within stations. A three-station pure-state check directly traces all physical registers and recovers this identity without using the covariance method.

## Distance, gain, and gap controls

Integrate the full transverse Brillouin zone and restrict the negative-energy covariance along [100]. Set \(a=1\) and use self-similar slabs of width \(u\) separated by material gap \(u\). Their aspect ratio is part of this definition of \(F\). All comparisons at given proper separation \(\epsilon\) use the measured rods to select \(u=J\epsilon\) layers. The material density is half the full-minus-matter mutual information per transverse material area. The table gives \(u^2 F_J(u)=\epsilon^2\eta_\epsilon(J)\) in nats.

| Proper gap \(\epsilon\) | Massless \(J=0.9\) | Massless \(J=1\) | Massless \(J=1.1\) | Massive \(m=0.12,\ J=1\) |
|---:|---:|---:|---:|---:|
| 10 | 0.00616601 | 0.00618047 | 0.00620719 | 0.00184012 |
| 20 | 0.00630923 | 0.00632215 | 0.00633179 | 0.000261418 |
| 40 | 0.00636089 | 0.00636421 | 0.00636668 | 0.000003490 |

At proper separation 40 the two held-out gains differ from the massless unit-gain value by at most 0.0524%. With \(J=1\), the measured two-scale exponent \(-\log[F(2u)/F(u)]/\log2\) is 1.9904 between 20 and 40. The gapped sample loses most of its scaled signal as the separation grows. Doubling the longitudinal period and refining transverse quadrature change the values tested at \(u=9,44\) by less than 0.001% each. At width twice the separation the coefficient is 0.008470 and 0.008628 for \(u=8,16\), respectively. A numerical half-space limit was not taken. [Calculation](critical_control.py) · [Data and controls](results.json)

The flavor preparation is an on-site rotation, so the information at *fixed material masks* is exactly independent of \(z\). The material distance dependence follows from the ground state of a local critical Hamiltonian. In its massless continuum limit, changing the transverse momentum integration variable to \(u\mathbf k_\parallel\) leaves only a dimensionless interval problem at fixed aspect ratio. The two transverse dimensions provide the factor \(u^{-2}\). Finite lattice and mass corrections are visible in the table. [Earlier BCC covariance method](../../relationship-density/bands/vacuum/README.md) · [Casini and Huerta on mutual information of disjoint regions](https://arxiv.org/abs/0812.1773)

This is an existence test for operational scaling in a modified stationary system. The local change of variables exposes the free critical field responsible for it. Neither criticality from the original finite-inertia Hamiltonian nor stationarity under general geometry–matter variations follows from this construction. Even here a spatially varying on-site flavor rotation leaves every fixed-material regional entropy invariant at the preparation time while altering local gains. Such a preparation generally leaves the stationary family. A curved fixed-volume entropy response requires an additional test and a physical choice of admitted variations.

Run from the workspace root with Python, NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/emergent-geometry/stationary-scaling/control/critical_control.py
~~~
