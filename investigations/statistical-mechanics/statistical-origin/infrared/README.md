# Absolute equilibrium response at long wavelength

Two established collective controls answer different parts of the infrared question. In an occupied phase with a common flat cone, a virtual Gibbs variation retains a finite absolute ball modular response as the local energy density tends to zero. In the critical BCC hopping links a physical static load really does produce a curvature response proportional to the load at long wavelength. The equilibrium statistical mechanism in the second experiment is the inverse Hessian of the spring free energy. Its independent information measurement does not determine the pole residue.

## A virtual Gibbs perturbation of the occupied phase

Use the earlier two-flavor Wilson and acoustic model in lattice time and length units. Its interacting physical Hamiltonian is \(H=U(H_q+H_f)U^\dagger\), where \(U=\prod_x\exp[iq_x(n_{x,+}-n_{x,-})/2]\). The two dressed component Hamiltonians commute. The finite-temperature Gibbs state is therefore known exactly. The inclusive hopping meter sums over both outgoing flavors. Each link matrix \(V\) obeys \(V^\dagger V=1\), so the rod, proper volume, and area are independent of temperature or state on the same marked ball. The state is stable at half filling. The two limiting propagation speeds have already been set to one in this model. [Occupied model and actual regional algebras](../../../emergent-geometry/collective-geometry/common/README.md)

Take the thermodynamic limit with the selected acoustic mean and the ball far from the boundary. At each proper radius \(R\), compare Gibbs equilibria at \(T_R(\lambda)=\theta\lambda^{1/4}/R\), \(\theta=1/2\), to the vacuum. The derivative at \(\lambda=0^+\) specifies a fixed dimensionless perturbation. Both the ball and its proper volume are held fixed during that derivative. Increasing \(R\) afterward tests a perturbation whose wavelength grows with the diamond. The normalization follows the scaling dimension of energy in \(3+1\) dimensions. Heating a fixed finite gapped box to infinitesimal temperature before taking its thermodynamic limit gives a different response.

Use the operational matter algebra \(U_B{\cal A}_{f,B}U_B^\dagger\). These are the local dressed fermions for which propagation and the vacuum ball modular flow were derived. They can be measured by undoing the on-site dressing inside the ball. On that algebra the vacuum reference generator is exactly the transported Dirac generator. The bare matter algebra obtained by discarding the acoustic registers has a distinct, non-Gaussian marginal. An independent version of the test uses the **complete physical ball** and a virtual two-reservoir equilibrium \(U[\rho_q(0)\otimes\rho_f(T_R)]U^\dagger\). The separate conservation of the two component energies permits this preparation. The joint reference is \(U_B(K_q+K_f)U_B^\dagger\); its scalar contribution has unchanged expectation along this second variation. No choice of scalar surface term enters that comparison. Ordinary one-temperature Gibbs heating of the complete algebra also heats the scalar and is a different measurement.

In the massless Dirac continuum the vacuum weight is \(w=(R^2-r^2)/(2R)\). The thermal excitation energy density of one four-component Dirac field is \(4\int d^3k\, |k|n_F(|k|/T)/(2\pi)^3=7\pi^2T^4/60\). Also \(\int_Bw\,d^3x=4\pi R^4/15\). For \(N_f=2\) the original equilibrium defect is therefore
\[
 {\partial\over\partial\lambda}\left[\Delta\langle K_D\rangle+\eta_\epsilon\Delta A\right]_{0^+}
 = N_f\,{14\pi^4\over225}\theta^4
 = \mathbf{0.7576262636}\ {\rm nats}.
\]
This statement needs no value of \(\eta_\epsilon\) because \(\Delta A=0\). The derivative of local energy density scales as \(R^{-4}\). The unscaled modular derivative remains finite. For a fixed physical radius with \(T\to0\), the actual finite difference instead decays as \(R^4T^4\). The virtual family changes the mean energy; an isolated specimen undergoing time translation stays stationary. [Conformal vacuum ball modular generator](https://arxiv.org/abs/1102.0440)

### Direct BCC modular measurement

We restricted the occupied Wilson projector to all spinor orbitals in each material sphere, diagonalized \(C_B\), and evaluated \(\operatorname{Tr}\{\log[(1-C_B)/C_B]\,\partial_\lambda C_B\}\). The Gibbs perturbation uses the whole spinor band. In the infinite BCC system, for any fixed separation \(d=x-y\), the exact low-temperature coefficient is
\[
\lim_{T\to0}\frac{C_T(d)-C_0(d)}{T^4}
=4\,\frac{7\pi^2}{240}\left[\frac{\beta}{4}-\frac{i\,d_j\alpha_j}{3}\right].
\]
The leading Wilson mass is \(k^2/4\), and the site volume is four. The odd spinor integrand combines with the linear Fourier phase; neither an onsite-only perturbation nor a linearized energy measurement would suffice for a regional modular result. Direct integration over the primitive momentum domain checks the energy, onsite \(\beta\), and nearest-site \(i\alpha_x\) coefficients separately. We used a period-48 and a period-80 projector for the vacuum logarithm and the thermodynamic thermal tangent. The displayed largest ball has 459 BCC stations. Varying the occupation floor between \(10^{-10}\) and \(10^{-14}\) changes its answer by less than \(4\times10^{-9}\) nats.

| Material and proper radius | Period 48 defect | Period 80 defect | Continuum infrared prediction |
|---:|---:|---:|---:|
| 4.5 | 0.897896 | 0.897935 | 0.757626 |
| 5.5 | 0.703615 | 0.703674 | 0.757626 |
| 6.5 | 0.720151 | 0.720268 | 0.757626 |
| 7.5 | 0.783105 | 0.783346 | 0.757626 |

The discrete site masks vary with radius. The finite data resolve the positive response and their radius dependence; they do not supply a monotone continuum extrapolation. The continuum value above follows from the known low-energy field in this model. The common metric of this control is flat for the entire virtual family. A theory which gravitationally responds to thermal stress would have to leave this flat sector. [BCC modular and band solver](thermal_ball.py) · [Raw data and cutoff checks](thermal.json)

## What an infrared statistical mechanism would have to supply

For a scalar rod perturbation \(h_{ij}=(1-2j)\delta_{ij}\), the linear scalar curvature is \(4\nabla^2j\). Suppose a genuine energy perturbation \(\delta\rho\) sources its static equilibrium response on a flat reference. Write \(j(k)=-[Z/k^2+c_0+o(1)]\,\delta\rho(k)\) at small \(k\). A ball at fixed proper volume has \(\delta A=-\tfrac12\int w\,\delta\mathcal R\,d^3x\). Where matter also has the common conformal weight and \(\delta\langle K_D\rangle=2\pi\int w\,\delta\rho\), the leading balance for a plane wave is
\[
 \mathfrak E_B=\left(2\pi\!\int_B w\,\delta\rho\right)
 \left[1-\frac{\eta_\epsilon Z}{\pi}+O(\eta_\epsilon k^2c_0)+o(k^2)\right].
\]
The pole gives the right derivative order. Its residue must independently satisfy \(\eta_\epsilon Z=\pi\). A screened gain with a finite static susceptibility has \(Z=0\). For \(\delta\rho=R^{-4}\cos(x/R)\), proper collar fixed and \(kR=1\), the leading modular source equals 4.89809138 nats per unit source variation, for all \(R\). If the coefficient identity were established, an analytic contact correction would give an absolute \(O(R^{-2})\) residual on this family. For a fixed source amplitude and a growing ball, the same relative correction multiplies an \(O(R^4)\) modular weight. These are different limits.

### Directly loading the critical geometry-carrying links

Return to the original unpinned four-link spring network with \(M=0.2\), \(\kappa=1.072219621216242\), reference bond mean one and empty matter ports. Apply a small static term \(+\sum_e f_e q_e\) to the *actual hopping coordinates*. This is a family of equilibrium ground states in an applied mechanical load. The static force can alternatively be recorded by conserved external loads. It is not a claim that an occupied massless field supplies the load. Coherent displacement leaves every fixed-material covariance and its entropy unchanged. The source travels along [100], gives each of the four midpoint orientations the same \(f=R^{-4}\cos(x/R)\), and has zero mean. There is one undirected bond per material volume in these units.

Translation of the Gaussian joint ground state gives \(\delta\langle q_e\rangle=-f/[K+8\kappa(1-\cos k)]\). We also solved the static periodic difference equation in real space. Boundary selection of the free mean fixes only the zero mode. The flat hopping meter has measured variance \(\sigma_q^2=0.306216\) and hence slope \(\zeta=\partial_\mu\sqrt{(\mu^2+\sigma_q^2)/(1+\sigma_q^2)}|_{\mu=1}=1/(1+\sigma_q^2)\). The four forward endpoints contribute a midpoint factor \(\cos(k/2)\) to the scalar curvature. Their off-diagonal perturbation has zero scalar projection for this axial wave. We used the smooth interpolation of these native readings, as in the earlier spectral rod test. [Native quantum coordinates, plane calibration, and stability domain](../../../emergent-geometry/stationary-scaling/elastic/README.md)

Thus the equilibrium geometry really does respond to the load:
\[
 \frac{\delta\mathcal R^{(3)}}{f}
 =\frac{4\zeta k^2\cos(k/2)}{K+8\kappa(1-\cos k)}
 \ \longrightarrow\
 \begin{cases}\zeta/\kappa=0.7140050,& K=0,\\0,&K>0.\end{cases}
\]
Here the arrow is an infrared limit of the specified linearized meter. A separate fixed-volume area calculation integrates the radial mean of the rod wave over the material ball and its sphere. It agrees with the lapse integral. At fixed proper gap and slab width eight, the previously measured flat vacuum has \(\eta_\epsilon=3.51673655\times10^{-5}\). At \(K=0\) this gives the following absolute limits:

| Quantity in the fixed-\(kR\) load experiment | Nats per unit source variation |
|---|---:|
| \(\eta_\epsilon\delta A\) | −0.00000978719 |
| Actual empty-port modular response | 0 |
| Required matter modular response **if** the load density were a conformal energy perturbation | +4.89809138 |
| Residual under that hypothetical identification | +4.89808159 |

The first two rows belong to the actual prepared sector. The last two test the prospective normalization of a unit reciprocal energy vertex. Under this identification the needed \(\eta_\epsilon=4\pi\kappa/\zeta=17.59984\) follows from the rod susceptibility; it was never used for calibration. The numerical control with nonzero \(K\) changes only the response kernel while holding the displayed detector normalization for comparison. A pinned ground state's own information changes and would need its own calibration.

There is an independent reason why an acoustic pole, even with a matched propagation speed, cannot fix the area coefficient on its own. Scale **both** elastic mass and stiffness by \(c\). The normal mode frequencies stay fixed. The vacuum of the oscillator network changes by a product of canonical squeezes localized on the links, preserving every link-region entropy and the proper-area calibration at unit reference gain. Its variance becomes \(\sigma_q^2/c\), while the measured curvature per direct load becomes \(1/[\kappa(c+\sigma_q^2)]\). For \(c=1/2,1,2\) this is \(1.15682,0.71400,0.40440\) respectively. A Ward identity, emergent constraint or comparable microscopic relation between the energy vertex, rod and information density must supply the residue if equilibrium is to follow. [Static response and fixed-volume area solver](pole.py) · [Periodic solutions and independent-calibration checks](pole.json)

### Can an occupied direct gain stay critical?

In the one-species spring control a uniform gain multiplies the negative energy of the occupied sea. Removing the onsite stiffness destabilizes that sector. A tentative repair adds two identical filled flavors with opposite bounded gains \(1\pm g\sin q\), \(0<g<1\). A uniform clamped \(q\) then leaves the sum of their zero-temperature sea energies unchanged, and flavor exchange combined with \(q\mapsto-q\) forbids an odd tadpole. This symmetry makes the direct load *odd* in flavor while total energy is even. Heating both equally exerts zero first-order odd force, and the two species read different gains away from the origin.

There is a further thermal stability check. For each uniform frozen branch \(H_\pm=(1\pm g\sin q)H_W\), differentiating the actual matter partition function gives \(\partial_q^2(F_++F_-)|_0=-2\beta g^2\operatorname{Var}_{\beta}(H_W)\). This is negative at any positive temperature with energy fluctuations. An onsite even term is allowed by the exchange symmetry. Spatial stiffness alone cannot stabilize arbitrarily large, nearly uniform patches against this negative curvature at fixed temperature. Quantum corrections beyond the clamped calculation can also lift the zero-temperature flat direction. Flavor balancing therefore illustrates the distinction between canceling a mean force, protecting a massless mode, and coupling a common geometry to total physical energy. The protected one-temperature Gibbs experiment above uses the original unitarily dressed phase and is independent of this tentative extension.

## Reproduction

From the extracted workspace root with NumPy, SciPy and threadpoolctl:

~~~powershell
python -B investigations/statistical-mechanics/statistical-origin/infrared/thermal_ball.py
python -B investigations/statistical-mechanics/statistical-origin/infrared/pole.py
~~~

The option \(\texttt{--quick}\) on the first program recomputes two physical ball logarithms and checks the independent thermal integrals. The second program reads the prior flat calibration at its original relative path.
