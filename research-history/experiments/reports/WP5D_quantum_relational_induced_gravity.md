# WP5D — Quantum relational operators and induced gravity

27 November 2026. **Result:** one specified real-scalar Gaussian measure produces both an induced curvature coefficient and the corresponding conical entropy counterterm, with consistent signs, mass thresholds and regulator dependence. This is a calibrated calculation on supplied geometry. The dynamically selected finite algebra model yields legitimate dissipative and response operators, but no derived spacetime Laplacian or Einstein–Hilbert action.

Labels follow WP5A. Calculations are in [induced_gravity.py](../05-algebra-selection/induced_gravity.py), [gaussian_replica.py](../05-algebra-selection/gaussian_replica.py) and [integrated_model.py](../05-algebra-selection/integrated_model.py).

## D1. What an induced action actually assumes

**[A]** Take a smooth four-dimensional Euclidean metric, a real scalar field, specified functional measure and boundary/domain conditions, and
$$
I[\phi,g]=\frac12\int\sqrt g\,\phi L_g\phi,\qquad
L_g=-\nabla_g^2+m^2+\xi R.
$$
Assume positivity of the regulated operator in the backgrounds used. Negative or zero modes require separate treatment; a formal determinant is not sufficient. On flat space $m>0$ avoids an infrared zero-mode ambiguity; the massless planar density used below has a convergent curvature integral in four dimensions, while finite-volume zero modes still need removal or an infrared prescription.

Gaussian integration gives
$$
W[g]=-\log Z[g]=\frac12\operatorname{Tr}\log L_g
$$
up to measure normalization and counterterms. A proper-time definition is
$$
W_{\epsilon}[g]=-\frac12\int_0^\infty\frac{ds}{s}\,
\chi_\epsilon(s)\operatorname{Tr}e^{-sL_g}.
$$
The relative signs follow from $\log \lambda=-\int ds\,e^{-s\lambda}/s$ after subtraction of a reference constant. An absolute determinant needs a reference scale.

**[L,I]** This realizes the induced-gravity idea: integrating out matter generates metric-dependent local terms. [Visser, §§2–4](https://arxiv.org/pdf/gr-qc/0204062) carefully distinguishes one-loop effective couplings, induced scenarios and ultraviolet assumptions. The background metric, covariant matter operator and possible variation/integration over metrics are not supplied by the determinant itself.

## D2. Curvature coefficient, cosmological term and higher corrections

Use the mass-factored expansion
$$
\operatorname{Tr}e^{-sL_g}\sim
\frac{e^{-m^2s}}{(4\pi s)^2}\int\sqrt g
\left[1+s(1/6-\xi)R+s^2 b_2+\cdots\right].
$$
Here the report's $s^1$ coefficient corresponds to the conventional $a_2$ notation in [Vassilevich, (4.26)–(4.28)](https://arxiv.org/pdf/hep-th/0306138); the leading index conventions must not be mixed. For a closed smooth manifold, up to total derivatives,
$$
b_2=\frac1{180}(R_{\mu\nu\rho\sigma}^2-R_{\mu\nu}^2)
+\frac12(1/6-\xi)^2R^2 .
$$
This follows by inserting $E=-\xi R$ into the Laplace-type formula. Boundary conditions produce additional surface and half-integer terms, and cones need their own defect coefficients.

Define
$$
J_\epsilon(m)=\int_0^\infty ds\,\chi_\epsilon(s)\frac{e^{-m^2s}}{s^2}.
$$
Then
$$
W_\epsilon\supset
-\frac{1}{32\pi^2}(1/6-\xi)J_\epsilon(m)\int\sqrt g\,R
=-\frac1{16\pi G_{\rm ind}}\int\sqrt g\,R,
$$
so
$$
\boxed{\frac1{G_{\rm ind}}=\frac{1-6\xi}{12\pi}J_\epsilon(m).}
$$
**[P, independently worked normalization].** This is the induced shift in inverse Newton coupling, not necessarily a positive independently physical $G$. It vanishes at $\xi=1/6$ and is negative for $\xi>1/6$ in this cutoff convention.

The same determinant generates
$$
W_{\rm volume}=-\frac1{32\pi^2}
\left(\int_0^\infty ds\,\chi_\epsilon(s)e^{-m^2s}s^{-3}\right)\int\sqrt g
$$
and curvature-squared terms weighted by $\int ds\,\chi_\epsilon e^{-m^2s}/s$. Vacuum-energy subtraction and the cosmological renormalization condition are independent of the $R$ term. A positive Newton shift does not solve the cosmological-constant problem or establish a stable metric path integral.

## D3. Regulator, mass and coarse-graining audit

For a sharp proper-time cutoff, $\chi_\epsilon(s)=1_{s\ge\epsilon^2}$,
$$
J_\epsilon(m)=
\frac{e^{-m^2\epsilon^2}}{\epsilon^2}
-m^2E_1(m^2\epsilon^2),
\qquad J_\epsilon(0)=\epsilon^{-2}.
$$
The small-$m\epsilon$ expansion is
$$
J_\epsilon(m)=\epsilon^{-2}
+m^2[\log(m^2\epsilon^2)+\gamma-1]+O(m^4\epsilon^2).
$$
Large $m\epsilon$ suppresses the contribution exponentially. This is a proper-time Wilsonian threshold statement, not a regulator-independent absolute prediction for a physical coupling.

A second regulator,
$$
\chi_\epsilon(s)=(1-e^{-s/\epsilon^2})^3,
$$
suppresses the small-$s$ end sufficiently for the curvature integral. At zero mass
$$
J_\epsilon(0)=3\log(4/3)\,\epsilon^{-2}.
$$
**[P]** Integrating by parts reduces the dimensionless integral to
$3\int_0^\infty(e^{-x}-2e^{-2x}+e^{-3x})dx/x
=3\log(4/3)$.
This regulator is used as a common spectral regularization of the same action and replica expressions; it is not claimed to define a literal finite-dimensional density matrix by itself.

**[N]** For one minimally coupled massless scalar:

| Regulator | $\epsilon$ | $1/G_{\rm ind}$ | Entropy area coefficient |
|---|---:|---:|---:|
| Sharp | 0.1 | 2.652582385 | 0.663145596 |
| Sharp | 0.2 | 0.663145596 | 0.165786399 |
| Smooth | 0.1 | 2.289301193 | 0.572325298 |
| Smooth | 0.2 | 0.572325298 | 0.143081325 |

The ratio of the two columns is four within each prescription; the individual values differ between prescriptions. The suite also computes $m=0.5,2$, $\xi=0,1/6,1/4$, and a finite mixture of scalar species with distinct masses/couplings. The mixture has $1/G_{\rm ind}=8.778291856$ and generalized entropy density $2.194572964$. These are additive scalar species; this is not a numerical fermion/gauge-field comparison.

For a sharp shell $\epsilon_1<\epsilon_2$,
$$
\Delta(1/G)=\frac{1-6\xi}{12\pi}
\int_{\epsilon_1^2}^{\epsilon_2^2}\frac{ds}{s^2}e^{-m^2s}.
$$
The entropy shell must use the identical interval. Mixing a lattice entropy cutoff with an unrelated proper-time action cutoff would not be a coupling comparison.

## D4. Independent smooth-curvature heat-trace calibration

**[P,N]** On the supplied product $S^2_a\times\mathbb R^2$, per unit flat area,
$$
K(s)=\frac{e^{-m^2s}}{4\pi s}
\sum_{\ell=0}^\infty(2\ell+1)
e^{-s[\ell(\ell+1)+2\xi]/a^2}.
$$
The scalar curvature is $R=2/a^2$. Thus
$$
\frac{(4\pi s)^2e^{m^2s}K(s)-4\pi a^2}{s}
\longrightarrow8\pi(1/6-\xi).
$$
This checks a curvature coefficient using actual eigenvalues rather than merely reevaluating the target heat formula. The sum is truncated only beyond an exponential-tail threshold recorded in code.

For $a=0.8,\xi=0$, the target is $4.188790205$; extracted values at $s=0.01,0.005,0.002,0.001$ are $4.201919285,4.195344948,4.191409758,4.190099591$. The errors decrease linearly with $s$, as the next coefficient predicts. Radius $1.3$ and nonminimal $\xi=0.1$ are separate controls. No field geometry is inferred from these supplied sphere spectra.

## D5. One microscopic Gaussian determinant, not an inserted action

The oscillator benchmark starts with
$$
H=\tfrac12(p^Tp+q^TVq),\qquad V>0,
$$
on a prescribed four-oscillator graph. Its real-time dynamics and Euclidean measure are fixed by the same $V$. A periodic Euclidean time lattice with spacing $a_\tau=\beta/M$ has
$$
I_M(q)=\frac12\sum_j\left[
\frac{\|q_{j+1}-q_j\|^2}{a_\tau}
+a_\tau q_j^TVq_j\right],
\quad
D_M=\text{cycle Laplacian}+a_\tau^2V.
$$
With the transfer-kernel normalization $(2\pi a_\tau)^{-2M}$ for four oscillators, Gaussian integration gives
$$
\log Z_M=-\tfrac12\log\det D_M.
$$
Eigenvalues are $4\sin^2(\pi k/M)+a_\tau^2\omega_r^2$, $\omega_r^2\in\operatorname{spec}V$. The continuum result is
$$
\log Z(\beta)=-\sum_r\log[2\sinh(\beta\omega_r/2)].
$$
Replica gluing to $n\beta$ uses $nM$ slices and the **same spacing**, so normalization cancels correctly in $\log Z(n\beta)-n\log Z(\beta)$.

**[N]** With $\beta=1.3,m=0.7$, edge coupling $0.8$, determinant errors at $M=16,32,64,128$ are $2.4290\times10^{-3},6.0800\times10^{-4},1.5205\times10^{-4},3.8015\times10^{-5}$, consistent with second-order discretization. WP5E independently evaluates the vacuum reduced-state replica by gluing its Gaussian density kernel.

This is an actual fluctuation determinant from a specified quantum Hamiltonian, not a determinant of an arbitrarily chosen modular matrix. The graph and oscillator degrees of freedom are inputs.

## D6. What can be transferred to the selected algebra model?

In the collective-noise model of WP5G, the dissipative operator on observables is
$$
D_{\rm diss}=-\mathcal L_{\rm diss}^\dagger
=\tfrac12\sum_a[J_a,[J_a,\cdot]],
$$
positive and self-adjoint in the Hilbert–Schmidt inner product. Its Dirichlet form is the sum of commutator squares. This follows from the supplied dynamics and selects the protected kernel. Its positive finite spectrum supplies a legitimate heat trace.

**[P,N: independence test].** Rescaling all noise rates by $\gamma>0$ leaves the selected kernel, Gibbs state, modular data and state replicas unchanged but changes
$$
\operatorname{Tr}e^{-sD_{\rm diss}}\mapsto
\operatorname{Tr}e^{-s\gamma D_{\rm diss}}.
$$
At $s=1$, rates $\gamma=0.5,1,2$ give heat traces $27.3031,16.1948,8.7161$. Therefore neither the state nor the selected algebra alone fixes this spectral operator's physical scale. A finite heat trace tends to 64 as $s\to0$, not to a four-dimensional Weyl singularity. Fitting it to continuum curvature coefficients would be unjustified.

The same finite Gibbs measure defines
$$
w(J)=\log\operatorname{Tr}\exp[-\beta H+\sum_aJ_aO_a].
$$
Its Hessian $C_{ab}=\partial_a\partial_bw(0)$ is the Kubo covariance, an independently meaningful static response. For nonsingular $C$, the Legendre transform has quadratic Hessian $C^{-1}$, a collective thermodynamic fluctuation operator. **[P]** This follows from differentiating $m_a=\partial_aw$ and inverting its Jacobian. It is not automatically a local spacetime differential operator, a physical propagator, or a classical joint probability measure for noncommuting $O_a$. A further Gaussian auxiliary-field integral would require an additional physical construction.

**[N]** In the common model the finite-difference source Hessian agrees with the independently evaluated Kubo integral to $1.84\times10^{-8}$. Its inverse is positive. This is the justified extent of transfer: selected quantum algebra, microscopic partition function and collective response coexist, but no $L_g=-\nabla_g^2+\cdots$ is derived.

## D7. Species, boundaries and physical interpretation

For multiple real scalars, inverse-coupling shifts add with their multiplicities and $(1-6\xi_a)$. Fermions involve Grassmann determinants and, when squaring Dirac operators, their spin connection, curvature endomorphism and determinant prefactors. Gauge fields require gauge fixing, ghosts, constraints and possible boundary/edge degrees. Scalar coefficients must not simply be multiplied by a polarization count.

**[L]** [Donnelly–Wall](https://arxiv.org/pdf/1412.1895), pp. 1–3, explicitly recovers the Maxwell contact contribution from electric-flux edge modes with a declared brick-wall prescription. Its regulator dependence prevents interpreting a negative leading heat-kernel term as a negative finite statistical entropy.

A gravitational effective theory would further require a dynamical metric variable, diffeomorphism constraints or equivalent Ward identities, universal matter propagation, a controlled Lorentzian continuation and a valid low-energy expansion. A curvature term does not establish these. Boundary terms must be computed with the same matter boundary conditions; the present sphere calibration has no boundary, and the planar cone isolates a local defect density.

## D8. Status

The induced scalar coefficient, smooth-curvature calibration, common quantum determinant and regulator/contact audit are complete. The finite relational model supplies selected algebras and response operators, but the missing modular/causal continuum identified in WP5C prevents assigning their coefficients a gravitational meaning. M5 is achieved as a supplied-background quantum benchmark, not as an emergent-gravity result of the selected model.

