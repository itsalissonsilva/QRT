# Higher curvature and the admissible deformations

## A Weyl identity for a round ball

Work to first order about Minkowski space, with signature $(-,+,+,+)$, $R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\cdots$, and a round ball $B_\ell$ in a flat $t=0$ slice. Write $u=\partial_t$, $E_{ij}=\delta C_{0i0j}$ and $n^i=x^i/\ell$ on its boundary. The Weyl symmetries make $E_{ij}$ symmetric and trace-free. Use the normal contraction continued from the Euclidean convention that sums both orders of the pair of unit normals. In Lorentz signature the normal projector is $-u^\mu u^\nu+n^\mu n^\nu$, so $\delta C_{abab}=-2E_{ij}n^in^j$. Changing to a Euclidean calculation throughout changes both the time component of the tensor and the normal-contraction rule consistently. Background Weyl curvature is zero, so variations of the normals or area measure multiply zero in the linear boundary term.

Define the Bach tensor by
$$
B_{\mu\nu}=\left(\nabla^\rho\nabla^\sigma+\tfrac12 R^{\rho\sigma}\right)C_{\mu\rho\nu\sigma}.
$$
In the reference spacetime, $\delta B_{00}=\partial_i\partial_jE_{ij}$. For $w=(\ell^2-r^2)/(2\ell)$, two spatial integrations by parts give
$$
\int_{B_\ell}w\,\partial_i\partial_j E_{ij}\,d^3x
=\oint_{\partial B_\ell}\left(w n_i\partial_jE_{ij}-(\partial_iw)n_j E_{ij}\right)dA
 +\int_{B_\ell}(\partial_i\partial_j w)E_{ij}\,d^3x
=\oint_{\partial B_\ell}E_{nn}\,dA .
$$
The cancellations use $w=0$ and $\nabla w=-n$ at the boundary and $\partial_i\partial_j w=-\delta_{ij}/\ell$ in the interior. Thus a **constant, local** coefficient multiplying the specified normal Weyl density gives
$$
\delta S_W=2\eta\gamma_C\oint_{\partial B_\ell}\delta C_{abab}\,dA
=-4\eta\gamma_C\int_{B_\ell}w\,\delta B_{00}\,d^3x.
$$
There is no unmatched bulk term at this order in this Weyl channel. The angularly averaged surface response vanishes for constant electric Weyl curvature even when the local tidal tensor is nonzero. A different surface or weight can leave the boundary-derivative term, a varying normal slope or the contraction with the trace-free part of the Hessian. Varying a position-dependent weight $\gamma_C(x)$ also introduces derivatives of it. A coefficient depending on a ball's size can be held fixed for this identity on that ball, but comparing such balls then requires a scale-dependent operator matching. These facts limit extrapolation to general cuts and actions.

For an independent check use static weak potentials in Cartesian coordinates. Then $E_{ij}=(\partial_i\partial_j-\delta_{ij}\nabla^2/3)(\Phi+\Psi)/2$ and $\delta B_{00}=\nabla^4(\Phi+\Psi)/3$. Taking $\Phi+\Psi=x^4+2x^2y^2+3z^4+0.2z^6+0.3x^3y$ gives $\delta B_{00}=(112+72z^2)/3$. Separate surface and bulk quadratures agree at $\ell=0.25,1,2$ to relative tolerance $3\times10^{-14}$. Their common values are 0.1228742960, 34.1486134790 and 684.2488532619. The test uses no matter-source measurements. [Executable continuum check](../code/ball_identity.py)

## Generalized volume and the small-ball equation

For a scalar $f$ on the same ball, Green's identity instead gives
$$
\oint_{\partial B_\ell}f\,dA
=\int_{B_\ell}w\nabla^2 f\,d^3x+\frac3\ell\int_{B_\ell}f\,d^3x .
$$
Here the trace of a tidal tensor no longer supplies the cancellation. With $f=\delta R^{(4)}$, the Wald density $1+2\beta_R R^{(4)}$ produces the residual $6\eta\beta_R\int f/\ell$. A variation at fixed $W_\alpha=\int (1+\alpha R^{(4)})dV$ contributes $-2\eta\alpha\int f/\ell$ because $dA/dV=2/\ell$ at the reference sphere. The combined residual is
$$
\frac{\eta(6\beta_R-2\alpha)}{\ell}\int_{B_\ell}\delta R^{(4)}\,dV .
$$
Cancellation for arbitrary scalar perturbations within this ansatz selects $\alpha=3\beta_R$. In a smooth shrinking ball the residual starts at order $\ell^2$, while the lapse-weighted local response starts at $\ell^4$. The Weyl identity above requires no additional first-order correction to $W_\alpha$ in this flat-ball calculation. [Earlier volume audit](../../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md) · [Higher-curvature entanglement equilibrium, including the generalized volume](https://arxiv.org/abs/1612.04374)

Under *additional* assumptions of generalized-entropy stationarity, a common operational spacetime and a local modular stress response on all sufficiently small balls with an open set of timelike normals, the combined local terms yield
$$
\delta G_{\mu\nu}
+2\beta_R(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\delta R
+4\gamma_C\,\delta B_{\mu\nu}=8\pi G\,\delta T_{\mu\nu}.
$$
For a ball with normal $u$, one obtains only its $uu$ contraction. Promoting it to a tensor equation uses the assumptions on the family of balls and common perturbations. This expression also follows independently by varying the stipulated local scalar Lagrangian $R+\beta_R R^2+\gamma_C C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma}$ about flat spacetime. In that check the derivative of $C^2$ with respect to the Riemann tensor is $2C^{\mu\nu\rho\sigma}$, yielding the same Wald surface normalization and the $+4\gamma_C\,\delta B_{\mu\nu}$ term in our Bach convention. Neither derivation supplies the microscopic action or entropy stationarity of the oscillator model.

The microscopic oscillator has canonical pairs, a restoring term and a gradient energy. A uniform coherent translation $X_i\mapsto X_i+d$ is kinematically admissible at fixed number of sites and fixed matter occupations. It preserves oscillator covariance and hence its gaussian cut entropy. At the symmetric reference it changes the service expectation $\langle\sin X_i\rangle$ at first order by $d\langle\cos X_i\rangle$. All measured simplicial lengths rescale uniformly, their intrinsic Regge curvature stays zero, and the volume of every fixed cell region changes. This is a comparison of static preparations; applying a sudden displacement can additionally excite time dependence. The microscopic phase space contains uniform initial data with arbitrary displacements and momenta. No gauge constraint in the Hamiltonian imposes regional volume stationarity. If a spacetime metric existed and the uniformly rescaled, time-independent geometry had zero spacetime curvature, the same countervariation would change every $W_\alpha$ identically. In the measured model the spacetime curvature and a generalized-volume charge would themselves require independent identification. Removing the periodic density zero mode defines the external Newtonian comparison. It does not impose a regional volume constraint on the dynamics.

## What the conditional gravity theories would predict

In an asymptotically flat static pressureless experiment, define $U_m(\mathbf x)=-G\int d^3x'\,\delta\rho(\mathbf x')\,e^{-m|\mathbf x-\mathbf x'|}/|\mathbf x-\mathbf x'|$, including $U_0$ for the massless kernel. For a periodic compensated source use $U_m(\mathbf k)=-4\pi G\delta\rho(\mathbf k)/(k^2+m^2)$ on the nonzero modes with the constant potentials fixed by convention. These formulas apply to smooth extended sources as well as to the point-source limit. They are external benchmarks.

For the scalar-only theory, positive $\beta_R$ gives $m_0^2=1/(6\beta_R)$, $\Phi=U_0+U_{m_0}/3$ and $\Psi=U_0-U_{m_0}/3$. Hence $\Phi-\Psi=2U_{m_0}/3$ and the lensing sum $\Phi+\Psi=2U_0$. A negative $\beta_R$ gives a tachyonic scalar about flat space. In the local theory including a Weyl-squared term, the TT equation in vacuum has operator proportional to $\Box(1+2\gamma_C\Box)$. A real additional massive pole has $m_2^2=-1/(2\gamma_C)>0$ for $\gamma_C<0$. Its residue has the opposite sign from the massless pole, as is seen by partial fractions. Taking the finite polynomial as an exact fundamental theory makes this a ghost. A pole outside the validity range of a derivative expansion has no established particle interpretation. For $\gamma_C>0$ the additional local-polynomial pole is tachyonic. In the real-mass classical benchmark one obtains
$$
\begin{aligned}
\Phi&=U_0+\tfrac13U_{m_0}-\tfrac43 U_{m_2},&
\Psi&=U_0-\tfrac13U_{m_0}-\tfrac23 U_{m_2},\\
\Phi-\Psi&=\tfrac23(U_{m_0}-U_{m_2}),&
\Phi+\Psi&=2(U_0-U_{m_2}).
\end{aligned}
$$
A sector absent from the action is omitted from these expressions. The opposite signs of the scalar potential contributions cancel from lensing. A spin-two modification can contribute to lensing as well as slip. [Stelle's linearized spectrum and potentials](https://inspirehep.net/literature/119488) · [Giacchini and de Paula Netto on extended higher-derivative propagators](https://arxiv.org/abs/1806.05664)

## Can the Weyl logarithm determine a causal spin-two kernel?

The earlier BCC entropy calculation probed a gapless Dirac sea with prescribed lapse and transverse spatial perturbations. Independent two-probe measurements found a Weyl combination growing close to the Dirac logarithm and a finite Ricci combination sensitive to the source prescription. That matter, cutoff and probe definition differ from the present oscillator and boundary dimers. The previous coefficients cannot normalize a prediction here. In particular, a static surface measurement does not fix a transverse-traceless bulk source vertex, its local counterterm, or its real-time spectral density. [BCC entropy audit and vertex control](../../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md) · [Continuum surface logarithm](https://arxiv.org/abs/0802.3117)

A covariant term $C\log(-\Box/\mu^2)C$ would require a bulk response with a spin-two projection and a continuous absorptive spectrum. For a Lorentz-invariant massless vacuum and the Fourier convention $e^{-i\omega t+i\mathbf k\cdot\mathbf x}$, analytic continuation from the upper $\omega$ half-plane gives $Q^2=k^2-(\omega+i0)^2$. Away from the light cone,
$$
\log(Q^2/\mu^2)
=\log(|k^2-\omega^2|/\mu^2)
-i\pi\,{\rm sgn}(\omega)\,\Theta(\omega^2-k^2).
$$
If one postulates such an operator its spin-two inverse propagator contains an additional term proportional to $(Q^2)^2\log(Q^2/\mu^2)$; the overall coefficient, scale-dependent local $(Q^2)^2$ term and pole residues must be matched independently. A retarded function is analytic in the upper half-plane subject to stability. Causality alone fixes neither the coefficient nor the existence of this cut. An in-in evolution requires a retarded prescription in its response equation.

The model actually specified here gives a different independently calculable retarded kernel. With $\hbar=a=1$ during this display and a source $-j X$, oscillator commutators give
$$
\chi_{XX}^R(\omega,\mathbf k)=
\frac{1}{K+4\kappa\sum_i\sin^2(k_i/2)-M(\omega+i0)^2}.
$$
Restoring lattice spacing replaces $k_i$ in the sine by $a k_i$; further factors follow the force and field normalization in the physical Hamiltonian. For positive stiffness and inertia each momentum has a stable scalar oscillator with positive absorption spectral weight $1/(2M\Omega_{\mathbf k})$ at its positive frequency in this source convention. The Gaussian commutator identity makes the linear response of $\sin X_i$ to a force on $X_j$ proportional to $\langle\cos X_i\rangle\chi_{X_iX_j}^R$. Conserved source occupations do not supply a particle-hole decay channel. The microscopic kernel above has no logarithmic branch cut and no propagating massless tensor polarizations. A scalar conformal deformation of an isotropic spatial metric has zero spatial TT projection in the leading long-wavelength map. Tetrahedral discretization can introduce direction-dependent scalar responses without creating independent TT degrees of freedom. No measured $\beta_R$ or $\gamma_C$ from the present geometric-entropy experiments yields a covariant propagator, slip or lensing prediction. The conditional kernels above are not fitted to the source measurement.
