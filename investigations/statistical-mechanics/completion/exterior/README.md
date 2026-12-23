# A static exterior source in the Lorentzian completion vacuum

One ordinary perturbation of the Hamiltonian suffices to distinguish two claims. Summing over exterior preparations determines the vacuum modular cost of the matter in a ball. An observable perturbation confined to that exterior can change this cost at first order while every physical distance used to measure the ball stays fixed. The argument uses **nearby ground states**, two signs of the source, and the same matter algebra and same pricing apparatus throughout.

## One system and one readout

Use the stable half-filled BCC model \(H=U(H_q+H_f)U^\dagger\) with \(U=\prod_x\exp[iq_x(n_{x,+}-n_{x,-})/2]\). The two matter flavors have the Wilson Hamiltonian, and the acoustic mass and spring are 1 and \(1/4\). The independent limiting propagation speeds have been matched in this previously specified Hamiltonian. The microscopic interaction changes the physical hopping and momentum operators, although a local change of variables separates its two sectors. A dressed fermion is measured by undoing the on-site unitary. We use that algebra, which has the measured relativistic propagation and vacuum modular flow. Tracing out physical displacements without undoing the unitary yields a different matter algebra. [Native operations, clock and rods](../../../emergent-geometry/collective-geometry/common/README.md)

The complete regional heat kernel is obtained by projecting with the physical Hamiltonian and contracting exterior indices. The on-site factorization of \(U\) makes its matter part the occupied Wilson band projector. The Gaussian modular logarithm on each region follows by restriction to that region. This source changes the global state. No regional density or assumed lapse enters the Hamiltonian.

At a location \(y\) outside the ball, add \(-s O_y\) to the Hamiltonian. In dressed variables the actual one-flavor local energy is the second quantization of \(O_y=(P_y h+hP_y)/2\); here \(P_y\) selects the spinor at station \(y\), and \(h\) is its physical band Hamiltonian. Its sum over stations is \(H_f\). It uses only the onsite and adjacent hopping terms. Smooth distributions of these local sources give \(-s\int f(y)T_{00}(y)\,d^3y\) in the massless continuum. The source may modify the hopping at its support. All port gains in the ball and the entire measurement collar remain the reference gains when the support is sufficiently far away. Inside this patch the native inclusive meter has \(V_{xy}^\dagger V_{xy}=I\). Its price Gram is Euclidean and its geodesic sphere has identical volume and area at both signs of \(s\). With a finite gap to the source, sufficiently small perturbations cannot create a shorter path from the center to the measured sphere through its support.

The complete detector information is also available. On the two complete outputs \(X,Y\), the on-site \(U\)'s preserve their mutual information. For an undressed product of a scalar vacuum and *any* fermion state, subtracting the mutual information of the physically accessible **dressed** fermions therefore gives \(E_\epsilon=\tfrac12 I(q_X:q_Y)\). The same argument gives \(S(C_B|M_B)=S(q_B)\) when \(C_B,M_B\) are this pair of transported factors. Both have zero derivative for the exterior fermion source. In contrast, \(S_{\rm full}(B)=S(q_B)+S_f(B)\) can change. These are consequences of the Hamiltonian and the readout. They would cease to hold for a different matter subtraction or a coupling that changes the acoustic vacuum.

On separate flat slabs we computed the acoustic entropy directly from the native Gaussian \(X,P\) covariances over the transverse Brillouin zone. Each number is the half mutual information divided by material transverse area, which equals proper transverse area for the inclusive rod. Gap and width count normal layer spacings in the declared slab convention. At gap four, the measured densities for slab widths 2, 4 and 8 are \(0.00011335,\ 0.00013718,\ 0.00015412\) respectively. At equal width and gap 2 and 8 the densities are \(0.00049027\) and \(0.00003523\). Thus a positive, independently calibrated \(\eta_\epsilon\) is available in this very state. Its value cannot change a vanishing area response. [Actual slab calculations and overlap measurements](regions.py) · [Numerical data](regions.json)

## Separated-source theorem

Set \(c=\hbar=1\) in this calculation. In a unitary four-dimensional CFT the separated Euclidean stress correlation on the reference vacuum is fixed up to the positive stress normalization \(C_T\),
\[
 \langle T_{00}(\tau,\mathbf x)T_{00}(0,\mathbf y)\rangle_c
 =\frac{C_T}{(\tau^2+r^2)^4}
 \left[\left(1-\frac{2\tau^2}{\tau^2+r^2}\right)^2-\tfrac14\right],
 \qquad r=|\mathbf x-\mathbf y|>0.
\]
The two Euclidean temporal signs cancel for two energy insertions. The normalized vacuum derivative for the perturbation \(-s O\) integrates the connected correlator over both signs of Euclidean time. This is the static ground-state susceptibility. The elementary integral gives \(+\pi C_T/(8r^7)\). Coincident-point counterterms, improvements already fixed by the physical Dirac stress, and possible explicit variations of a local energy convention must be distinguished. For this specified stress and disjoint supports there is no source contact term in the ball. [Stress-tensor normalization and conformal two-point functions](https://arxiv.org/abs/hep-th/9307010)

The unperturbed CFT modular generator of a ball is \(2\pi\int_B w_B T_{00}\). Center the ball at \(c\) and let \(d=|y-c|>R\). Direct angular and radial integration gives
\[
 \int_B \frac{w_B(x)}{|x-y|^7}d^3x
 =\frac{4\pi R^4}{15d(d^2-R^2)^3}.
\]
Consequently, for a smooth nonzero \(f\ge0\) supported outside the ball and its collar, the signed equilibrium defect is
\[
 \boxed{\quad \mathfrak E_B[\partial_s]
 =\frac{\pi^3 C_T R^4}{15}
 \int\frac{f(y)\,d^3y}{|y-c|(|y-c|^2-R^2)^3}>0,\qquad
 \partial_s V_B=\partial_s A_B=\partial_s E_\epsilon=0 .\quad}
\]
Here \(\mathfrak E_B[\partial_s]\) denotes the first-order defect per unit applied source. The result applies to the sourced Dirac flavor in the continuum limit of the common microscopic model. The second flavor and the acoustic contribution to the full ball expectation are spectators **along this variation**. The matter and complete-ball modular derivatives coincide. This is an interior polarization of a ground state. First-order change of the expectation of the full *reference* Hamiltonian on its own vacuum is zero, which is compatible with a nonzero energy change in a subregion. The stress-kernel integral over *all space* would encounter the contacts excluded in this experiment. [Ball modular generator](https://arxiv.org/abs/1102.0440)

For an explicit infrared protocol set \(R=L\) or \(7L/8\) and centers \(0\) and \(L/2\) on the same axis. Center the source at \(5L/2\), with profile \(f=(1-(|y-y_0|/(L/2))^2)^4_+\). Both balls see the **same source**, and it overlaps neither ball. The absolute modular responses divided by \(C_T\) are \(0.000365158\) and \(0.001228415\) nats per unit \(s\). Direct quadrature gives the same values at \(L=1,3,8\); scale invariance proves this for all \(L\) in the continuum. The local stress perturbation falls as \(L^{-4}\), while its integrated modular effect stays finite without rescaling the answer. The thermodynamic limit is taken with the box much larger than the entire apparatus. Holding \(y_0\), the source width or a finite box fixed while sending \(L\) to infinity defines a different experiment. [Integrated continuum and microscopic calculations](response.py) · [Unrounded data](results.json)

## Finite lattice test and its accuracy

The compact polynomial profile used for the quoted quadrature is \(C^3\) across its edge. The integration kernels are smooth on its support, and a nonnegative \(C^\infty\) profile with the same separation gives the same strict positivity and the same scaling with \(L\).

For a point source we propagated the band projectors in Euclidean time and summed the products linking the source to the ball. A positive band energy \(e_p\) and a negative energy \(-e_h\) enter the static occupied-projector derivative as \(\langle p|O_y|h\rangle/(e_p+e_h)\). The tested quantity was \({\rm tr}[\log((1-C_B)/C_B)\,\partial_s C_B]\). A separate period-eight real-space Hamiltonian diagonalization at \(s=\pm0.0005\) gave \(-8.31306\,10^{-6}\), compared with \(-8.31330\,10^{-6}\) from the reference logarithm. These small-box values carry periodic and cutoff effects.

At period 40, taking the source at \((6,0,0)\), centers \((0,0,0),(0,2,0)\) and radii 2.3 and 2.7, the two measured rates were \(+0.000474250\) and \(-0.0000044705\). No changed hopping term touches either matter region. The second finite-regulator response even has the opposite sign to the separated continuum prediction. These small staircase balls resolve a nonzero modular response; their point-source values do **not** establish convergence to the continuum ball coefficient. The separate long-distance check measures the energy density itself before introducing a small-ball modular cutoff. It evaluates two native energy insertions from the actual Wilson sea and compares \(r^7\chi_{xy}/4^2\) with \(\pi C_T/8\), where 4 is the material volume per site and \(C_T=2/\pi^4\) for the single four-component Dirac field in this convention. At period 192, the resulting ratios are 0.794, 0.930 and 0.965 at separations 16, 24 and 32 respectively. The table retains the short-distance sign changes and finite-period dependence. [Independent two-energy computation](stress.py) · [Scaling measurements](stress.json)

## Compatibility on overlaps

For the two larger-period balls the parent occupied covariance restricted in either order agrees on their intersection. At period 32 the regions contain 15 and 15 stations, share 6, and their union contains 24. The one-body modular commutator on the union has norm 8.82736. The one-body norm of \(k_A+k_B-k_{A\cap B}-k_{A\cup B}\) is 1.34944. The restricted logarithms generate nontrivial transformations and the two regions have consistent marginals. These spacelike windows are not a null Markov configuration.

The partial trace on states is always consistent. A reference-preserving conditional expectation onto a chosen subalgebra is stronger: it requires invariance of that subalgebra under the parent modular group. In a finite faithful full tensor factor, invariance of a tensor factor for all modular times forces factorization of the reference across that split. The continuous normalizer implements factor transformations by tensor products and its generator has the form \(k_A\otimes I+I\otimes k_{\bar A}\). The measured occupied cross-covariances inside the union rule out this product property. This separates two different uses of “conditional” in the completion proposal. [Conditional expectations and modular invariance](https://doi.org/10.1016/0022-1236(72)90004-3)

There is a stronger continuum control. For vacuum cuts on the same null plane the modular weights for two cuts at each transverse position are simply permuted on taking the minimum and maximum of the cuts. Hence the modular inclusion–exclusion relation holds as an operator under its regulator conventions. Its expectation in a state with an integrable local flux can obey that relation with nonzero modular cost on each individual region. True half-sided inclusions likewise constrain modular groups and translations. None of these relations determines the area response to the flux. [Null-plane modular and Markov theorem](https://arxiv.org/abs/1703.10656)

For spatial balls the analogous statement is quantitative. If the shared-lapse and geometric first variations hold, put \(D(x)=2\pi\,\delta T_{00}(x)/\hbar-\eta\,\delta R^{(3)}(x)/2\). Every continuum ball defect is a weighted integral of the *same* \(D\). Multiply the ball integral by \(15/(4\pi R^4)\); its Fourier multiplier is \(15 j_2(kR)/(kR)^2\), tending to one. The spherical Bessel equation gives
\[
 (\partial_R^2+6R^{-1}\partial_R)\overline D_R(c)=\nabla_c^2\overline D_R(c).
\]
All overlapping balls can satisfy this consistency equation for **any** smooth \(D\). Conversely, if every individual ball response vanishes for radii approaching zero within a smooth continuum description, the approximate identity gives \(D=0\) locally, also distributionally. A single radius can miss Fourier modes at zeros of \(j_2\). The exterior source supplies an explicit nonzero \(D\) in the measured neighborhood. This argument identifies the missing local information without imposing new restrictions on physical preparations.
