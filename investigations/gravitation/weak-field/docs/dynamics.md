# How the source moves the rods

The calculation evolves a quantum oscillator network with conserved heavy-particle occupations. The external gravitational prediction never enters the source force, oscillator Green function, length measurement or clock readout. The one-particle addition energy used in the external prediction does include the deformation energy measured in a separate calibration. This makes the source and the measured geometry two observables of the same Hamiltonian. The microscopic susceptibility was analytically accessible before the experiment. The holdout applies to the specified spatial field and its numerical readout. [Physical specification](specification.md) · [Source calibration](../code/source.py) · [Native calculation](../code/dynamics.py)

## Degrees of freedom, forces and constraints

The canonical brackets are $[X_i,P_j]=i\delta_{ij}$, with symplectic form $\sum_i dX_i\wedge dP_i$. Define $L_0 X_i=\sum_{j\sim i}(X_i-X_j)$ for six axial neighbours, and $D=K_a I+\kappa_a L_0$. In each pinned occupation sector, $M_a\ddot X_i=-(D X)_i-\sum_s g_s n_{is}$. For a force perturbation with Fourier convention $e^{-i\omega t}$,

$$
\left[K a^3+4\kappa a\sum_b\sin^2(k_b a/2)-M a^3(\omega+i0)^2\right]\delta X(\omega,k)
=-\sum_s g_s\,\delta n_s(\omega,k).
$$

The occupation numbers commute with the Hamiltonian. Dimer and probe vacancies do not shift the reference stiffness. The connected, retarded occupation commutator is identically zero for each momentum. The pinned sector therefore generates the displayed linear force and no additional dynamical polarization. An isothermal change of populations could still change the mean occupation. The isolated response keeps the preparation probabilities fixed. The optional coupled quantum dipole supplies an independently calculable nonzero polarization and a check of both cases. [Real-time and activated-dipole checks](dynamics_controls.md)

All normal modes have $\omega_k^2=D(k)/M_a>0$. The causal impulse response is $\theta(t)\sin(\omega_k t)/(M_a\omega_k)$, with oscillatory memory and no damping. Positive onsite stiffness also makes the uniform displacement observable and invertible. There is no gauge redundancy in this sector. The conserved heavy-particle number and time-independent total energy do not impose fixed ordinary or generalized volume on each region. The uniform background subtraction fixes a comparison convention for the torus and the potential. [Admissible volume variations](higher_curvature.md)

## Equilibrium in an occupied branch

For a particle at site $j$, completing the square gives the exact displaced vacuum with $x_{i|j}=-g(D^{-1})_{ij}$. The addition energy above the vacant vacuum is $E-g^2(D^{-1})_{jj}/2$. The independently assigned local energy has the onsite displacement cost, half the gradient energy of each incident bond, and the matter term at $j$. It sums to this total. A mixture of translated branches with position probabilities $w_j$ and occupancy $p$ is stationary. At fixed $p$, the uniform positional mixture has exactly the same total charge and energy. Subtracting its sitewise energy from the localized mixture yields $\delta\rho$ with zero spatial integral. The difference retains the elastic energy distribution around each occupied site. [Real-space cross-check](dynamics_controls.md)

The equal-site vacuum variance is $v=N^{-1}\sum_k(2\sqrt{M_a D(k)})^{-1}$. Denote the uniform background mean of the readout by $s_{\rm u}$. The full localized and clock readouts are

$$
s_i=\langle\sin X_i\rangle=p\,e^{-v/2}\sum_j w_j\sin x_{i|j},
\qquad \Phi_{\rm Ramsey}(i)=\frac{\nu(s_i-s_{\rm u})}{1+\nu s_{\rm u}}.
$$

This order of the nonlinear operator and the branch average follows from the measurement. The factor $e^{-v/2}$ is a measurable vacuum matrix element and varies with cutoff and inertia. Each edge price uses the mean of its two endpoint readouts. Regge hinge angles and dual volumes then determine the intrinsic curvature. At long wavelengths and small amplitudes the rods give $\Psi\simeq\nu\delta s$, $\delta g_{ij}\simeq-2\nu\delta s\,\delta_{ij}$ and $R^{(3)}\simeq4\nabla^2\Psi$. The coupled clock gives a candidate $\delta g_{00}\simeq-2\nu\delta s$. The independent free clock and free band have zero response. Assigning either candidate potential to all matter fails this direct check. [Geometry derivation and calibration](geometry.md)

## Long-wavelength prediction of the microscopic Hamiltonian

In the linear, weak single-particle-force limit, for occupation density $\delta n_{\rm phys}$ and dressed addition energy $E_d$, $\delta\rho(k)\simeq E_d\delta n_{\rm phys}(k)$ at small $k$. Consequently

$$
G_{\Phi}(k)\simeq\frac{\nu e^{-v/2}g}{4\pi E_d}\,\frac{k^2}{K+\kappa k^2}.
$$

The exact branch formula retains the full sine and source-energy form factors. The massive lattice Green function decays exponentially, so both localized kernels are summable. Their Fourier transforms are finite at zero momentum and the source energy transform there is nonzero before compensation. The **linear** clock coupling thus vanishes proportionally to $k^2$ even with the branch sine retained. The curvature coupling has the same leading momentum suppression in the linear spatial geometry. Nonlinear Regge terms are small at the tested amplitudes and are reported separately. The length $\sqrt{\kappa/K}=0.5$ is the continuum mechanical screening length. For a lattice-axis evanescent solution the exact lattice inverse length is $2\,\mathrm{asinh}(a\sqrt{K/\kappa}/2)/a$. Neither calculation produces a massless static pole. The clock and rod response can be compared directly with this mechanical prediction without a fitted normalization. [Measured comparisons](weak_field_results.md)
