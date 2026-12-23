# The normal transformation at long wavelength

We test the same microscopic assignment of local time and bond energy in three ways. The first uses a single incoming excitation, the second acts on the vacuum, and the third applies an independently specified static energy load. They measure different matrix elements even when the low-energy cones agree.

## Model and choice of clocks

There is one compact angle at each BCC station. A link reads \(J_e=1+g\cos(\theta_y-\theta_x)\) and multiplies the original Wilson–Dirac bond \(h_e\), summed over \(N_f\) identical occupied species. We set \(\hbar=1\), \(g=1/4\), Wilson coefficient \(1/2\), and take the reference BCC step as one. A primitive cell has four material volume units. In the ordered expansion the band fixes \(v_0=-\langle h_e\rangle_{\text{one species}}=0.3942560\). The tree-level gain is \(J=1+g\), the phase stiffness is \(V=N_f g v_0\), and the frame Hamiltonian is
\[
 H_\theta=\sum_x\frac{L_x^2}{2I}+\frac V2\sum_{xy}(\theta_y-\theta_x)^2 .
\]
This elastic term is the expansion of the occupied hopping energy. Adding it once and normal-ordering the residual bond energy relative to that sea avoids double counting. The quadratic calculation neglects the residual vertex \((\Delta\theta)^2(h_e-\langle h_e\rangle)\), higher powers of the phase difference, and compact defects. It describes the ordered fixed-point approximation. A small bond variance diagnoses phase localization. It gives no uniform error bound on interacting infrared residues.

We use \(N_f=32,64\) and choose \(I=4V/J^2\) **using only the two tree-level dispersion relations**. The frame speed is \(2\sqrt{V/I}\) and the band slope is \(J\). The bond variances at these two settings are \(0.0687,0.0344\). The coherent and RMS gains have the same leading angular correction. Their common reference receives a relative correction \(g\langle(\Delta\theta)^2\rangle/(2J)\); the formulas below consistently quote tree-level proper units and leading rod slopes. Finite-coupling equality of the renormalized speeds is untested. A control quadruples \(I\) at fixed stiffness. There is no choice of inertia from any modular or curvature measurement.

## Do physical normal transformations agree on soft carriers?

Weight station kinetic energies by \(f_x\), and every bond energy by \((f_x+f_y)/2\). For \(Y_f=[H,H[f]]\), the exact energy-eigenstate matrix element is \((E_b-E_a)\langle b|H[f]|a\rangle\). Use a lapse Fourier component with momentum \(q\) parallel to the incoming carrier momentum \(p\), between states of momenta \(p\pm q/2\). Divide by \(qp\). On the fermion divide out the overlap of the two transported positive-energy spinors; summing spins gives a basis-independent form factor. For a locally linear lapse \(q/p\to0\), these two observables tend to \(E(p)\partial_p E(p)/p\) for each species. The limits are \(c_D^2\) and \(c_\theta^2\). This is the time translation–boost commutator in the forward channel. It tests a specific component of the normal transformation algebra.

| Incident \(p\) | \(q=p^2/4\) | Frame / Dirac, matched | Frame / Dirac, slower frame |
|---:|---:|---:|---:|
| 0.4 | 0.0400 | 1.06174 | 0.26544 |
| 0.0125 | 0.00003906 | 1.000057 | 0.250014 |
| Forward continuum limit | | 1 | 1/4 |

In the product continuum limit, each free relativistic sector's wedge modular group is a physical boost in its own units. Writing \(\epsilon_\alpha\) for its physical energy per material volume, the joint vacuum wedge charge, up to an additive constant and with the same material coordinate \(x\), has the weights
\[
 K_W = 2\pi\int_{x>0}x\left(\frac{\epsilon_D}{c_D}+\frac{\epsilon_\theta}{c_\theta}\right)\,d^3x .
\]
Here the expression is for the regional generator with a regulator, or its action on interior observables. A common time unit and \(c_D=c_\theta\) give a single physical boost of the effective product theory. Its charge is the **sum of both energies**. This leaves each species' independent excitation content intact. A finite-region ball requires its specified algebra, vacuum, and in the conformal construction the appropriate stress tensor and boundary prescription. [Bisognano and Wichmann](https://doi.org/10.1063/1.522605) · [Casini, Huerta and Myers](https://arxiv.org/abs/1102.0440)

## Price and energy on a temporal pulse

Let the state tangent be \(Y_f|\Omega\rangle\). For an observable \(O\),
\[
 D_f\langle O\rangle=2\,\mathrm{Re}\sum_{n\ne0}(E_n-E_0)
 \langle0|O|n\rangle\langle n|H[f]|0\rangle .
\]
The scalar price reads the four-bond mean \(C\) assigned symmetrically to the stations. At leading order \(\delta j=\delta\log J_{\rm rms}=(g/J)\delta C\). Write \(k'=q-k\), \(d_e(k)=2\sin(k\cdot e/2)\), \(w_e=\cos(q\cdot e/2)\), \(\omega_k^2=(V/I)\sum_e d_e(k)^2\), \(s=\sqrt{\omega_k\omega_{k'}}\) and \(D=\sum_e w_e d_e(k)d_e(k')\). The two-phonon vertices after summing both orderings are
\[
 F_{kk'}=-\tfrac12[s+(V/I)D/s],\qquad C_{kk'}=D/(8 I s).
\]
The rotor energy and price derivatives per station are Brillouin-zone averages of \((\omega_k+\omega_{k'})|F_{kk'}|^2\) and \((\omega_k+\omega_{k'})C_{kk'}F_{kk'}\). The factor two in the first law cancels the identical-particle counting factor. For matter we evaluate the band projector particle–hole sum with the native endpoint-weighted Wilson vertex. The full pulse energy includes both sectors. The symmetric vertices vanish between the vacuum and excited states at \(q=0\). At small \(q\) the energy creation vertex starts at \(q^2\) at fixed generic internal momentum; the price vertex is finite. This yields the observed \(\delta j\sim q^2\) and \(\delta E_{\rm site}\sim q^4\). The calculation integrates over internal lattice momenta, including the ultraviolet part of the band.

For a separate static experiment the incident bare bond energy is \(u\cos(qx_{\rm mid})\). The induced perturbation of the frames is \(g u\sum_e C_e\cos(qx_{\rm mid})\). At fixed incident energy the corresponding spectral weight has \(1/(\omega_k+\omega_{k'})\) and two price vertices. Its uniform susceptibility per site in our averaged convention is \(\langle(\Delta\theta)^2\rangle/(16V)\). At \(N_f=64\) it equals \(0.000340475\); direct quadrature at \(q=0.025\) gives \(0.000340393\). The static calculation is the response to a clamped incident load at leading order. The [independent source calculation](../infrared/README.md) constructs this type of load with occupied matter modes.

We express both tests as \(Z(q)=-q_{\rm proper}^2\,\delta j/\delta\rho_{\rm proper}\), since \(R^{(3)}=4\nabla_{\rm proper}^2j\) to first order. We use \(q_{\rm proper}=Jq\) and proper cell volume \(4/J^3\). The temporal denominator is the energy density of the perturbed state. The static denominator is the independently deposited energy with the rods initially clamped.

| \(q\) | Temporal \(Z\), 64 species | Static \(Z\), same parameters |
|---:|---:|---:|
| 0.4 | \(-1.59855\,10^{-3}\) | \(6.69034\,10^{-6}\) |
| 0.1 | \(-1.57973\,10^{-3}\) | \(4.34664\,10^{-7}\) |
| 0.05 | \(-1.57829\,10^{-3}\) | \(1.08880\,10^{-7}\) |
| 0.025 | \(-1.57876\,10^{-3}\) | \(2.72335\,10^{-8}\) |

At the smallest \(q\), the temporal ratio on increasing the quadrature from \(24^3\) to \(48^3\) to \(72^3\) is \(-0.00158183,-0.00157923,-0.00157876\). Its value at 32 species is \(-0.00621828\) on the finest mesh. The nonzero ratio on this pulse is a quotient of two vanishing responses. The static experiment shows directly why reading it as a gravitational pole gives a wrong inference. Residual interactions can change the soft behavior of an energy-weighted pulse sum. These numbers do not determine the strict interacting limit.

## Regional generators on the same lattice

The finite real-space calculation diagonalizes both quadratic Hamiltonians and reduces their covariance matrices to fixed sets of material stations. For frame coordinates and momenta, the state transformation has \(X'=MX+XM^\mathsf{T}\), \(P'=-M^\mathsf{T}P-PM\), with \(M=(B_f-\mathrm{diag}(f)B_1)/I\) for the potential matrices. For fermions \(C'=[[h,h[f]],C]\). The full modular slope is the sum of the frame slope and \(N_f\) fermion slopes in this product approximation. Independent centered entropy differences on exactly exponentiated Gaussian states check both derivatives. Real-space and momentum-space computations independently reproduce the price and energy derivatives with the same boundary conditions.

A weak frame pin regulates the uniform angle on the finite periodic torus; a boundary twist removes the zero-energy Wilson ambiguity. The axial pulse is \(\cos(2\pi x/L)\). On the \(L=10\) torus, pin \(m=0.035\), the ball of material radius \(2.35\) contains 15 stations. The actual frame and one-species matter modular slopes are \(+0.22824\) and \(-2.38173\). Using the bare local lattice energies with the continuum weight \(2\pi (R^2-r^2)/(2JR)\) gives \(+0.70147\) and \(+0.65139\). All three radii give the opposite sign for the finite-cut matter comparison. A ball this small and a microscopic pulse can resolve individual bond energies. These discrepancies test the literal finite-lattice identification. They do not refute the continuum modular theorem. Frame slopes retain sensitivity to the finite-volume zero-mode prescription. The comparison concerns modular charge on fixed regions; it assigns no area coefficient to a moving cut.

Run **normal_charge.py**, **pulse.py** and **regions.py** with Python, NumPy, SciPy and threadpoolctl. Each writes its data alongside the source. [Forward current data](normal_charge.json) · [Bulk response data](pulse.json) · [Regional response data](regions.json)

