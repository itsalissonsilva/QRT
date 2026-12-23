# Curvature and the integrability of a priced rod

Use the Cartesian tetrahedral station coordinates and the clock unit in which the homogeneous low-momentum speed at unit hopping is one. Write the common, positive hopping amplitude as $J(x)=1+0.30\sin(x/L)$, where $x$ is the first Cartesian coordinate. The rest gap $m$, the laboratory clock, and the four spin matrices are fixed. Only the links vary.

## Geometry of the matter sector

At wavelengths large compared with the lattice spacing, the local Dirac dispersion has principal part $E^2=m^2+J(x)^2|p|^2$. The coefficient and the homogeneous calibration give the ultrastatic line element

$$
ds^2=-dt^2+J^{-2}(dx^2+dy^2+dz^2).
$$

The symmetric midpoint hopping also fixes the gradient term. Let $D_0$ denote the flat kinetic Dirac operator with the spinor sign convention of the hopping Hamiltonian. In the flat lattice density, the continuum kinetic operator is $\tfrac12\{J,D_0\}=J^{1/2}D_0J^{1/2}$. For the spatial metric $h=J^{-2}\delta$ the spatial Dirac operator in the geometric density is $J^2D_0J^{-1}$. The unitary map from that density to flat density multiplies spinors by $J^{-3/2}$, giving precisely the symmetric kinetic operator. This check uses an isotropic local multiplication of all four hoppings and the standard spin identification. More general variable triads require their own spin-connection audit. [Conformal transformation law, Proposition 2.1](https://arxiv.org/abs/math/0309061)

To compute the curvature, set $d\rho=dx/J$ and $f(\rho)=1/J(x(\rho))$. The spatial metric is $d\rho^2+f^2(dy^2+dz^2)$. Its radial-transverse sectional curvatures are $K_{\rho y}=K_{\rho z}=-f_{\rho\rho}/f=JJ''-(J')^2$ and its transverse sectional curvature is $K_{yz}=-(f_\rho/f)^2=-(J')^2$. Primes on $J$ denote Cartesian $x$ derivatives. The time direction is a direct factor, so the space-time scalar curvature equals the spatial one,

$$
R=4JJ''-6(J')^2 .
$$

The dimensionless values $L^2R$ at $x/L=-\pi/2,0,+\pi/2$ are respectively $+0.84,-0.54,-1.56$. In particular, straightening the speed of an axial ray using $\rho$ leaves the curved transverse geometry intact. Clock rates at rest are the same throughout this profile because the lapse is one.

## Signals and the moving-clock check

In geometrical optics, $H(x,p)=\sqrt{m^2+J^2|p|^2}$ is conserved. Its Hamilton equations give $\dot{\mathbf x}=J^2\mathbf p/H$, $\dot p_x=-JJ'|p|^2/H$, and constant $p_y,p_z$. A massless packet directed along $x$ has $dt=|dx|/J$. Oblique trajectories bend; for $p_z=0$ on a forward segment their trajectory satisfies

$$
\frac{dy}{dx}=\frac{p_y}{\sqrt{(E^2-m^2)/J(x)^2-p_y^2}}.
$$

The derivative of the positive-branch energy with respect to $m$ at fixed local momentum is $m/E$. Equivalently, differentiating the classical action at fixed endpoints gives the accumulated proper time for a nearby-mass interferometer, to first order in the mass splitting. On a central ray,

$$
\frac{d\tau}{dt}=\sqrt{1-|\dot{\mathbf x}|^2/J(x)^2}=m/E .
$$

The constant rate is a consequence of the static profile and unit lapse. A clock ratio alone at one energy cannot distinguish this example from homogeneous motion with the same initial proper speed. Transverse bending and the variation of coordinate speed along the measured flight provide independent checks. A finite packet and finite detector can differ from the central-ray result.

## The global height forces a flat spatial metric

More generally, let $A(x)$ denote the invertible three-by-three local matrix that maps coordinate momentum into the three Dirac currents, in homogeneous clock units. The kinetic co-metric is $A^TA$. In the frozen inverse-amplitude instrument a single random drive determines a vector $b$ in the three-dimensional current space. The common port offset removes the fourth, redundant drive component. The ideal tangent height increment and its induced spatial metric are

$$
\omega_b=b^T e,\qquad e=A^{-T}d\mathbf x,\qquad h=\sum_{I=1}^3 e^I\otimes e^I.
$$

The accepted Gaussian has an absolutely continuous, radially symmetric projection spanning all three current directions. The ensemble mean of $|\omega_b(v)|$, divided by the homogeneous meter constant, equals $\sqrt{h(v,v)}$. This is the tangent rod. A spatially constant, equal-gain controller without local hopping feedback instead retains its original spatial units. [Prior controller and calibration](../QRT_lorentzian_endpoint_reconstruction/docs/anisotropic_rods.md)

To prepare one cut for an entire chart, each station also needs a single height for the same realization of $b$. Suppose the voltage integral from a base station is path independent for almost every $b$ on an open, contractible chart. Then $d\omega_b=0$ and $b^Tde=0$. Three linearly independent drives can be chosen from the full-measure set; the resulting linear equations force $de^I=0$ for every $I$. Locally $e^I=dF^I$. Invertibility of $e$ makes $F$ a local coordinate map and $h=F^*\delta$ has identically vanishing Riemann curvature. This argument covers all smooth invertible triads for which the fixed linear drive rule and its pointwise agreement with the matter co-metric hold. It supplies a *necessary* flatness condition. A flat metric in a rotating, nonintegrable coframe can also fail to supply the required heights.

For the tested profile, $e^I=dx^I/J(x)$. The $y$ and $z$ components obey $de^y=-J'J^{-2}dx\wedge dy$ and $de^z=-J'J^{-2}dx\wedge dz$. Consider the two sides of a rectangle traversed from $(x_0,0)$ to $(x_1,Y)$, taking the transverse leg last or first. Their height difference is exactly $b_yY[J(x_1)^{-1}-J(x_0)^{-1}]$. The two raw expected endpoint widths divided by the homogeneous constant are

$$
\sqrt{\left(\int_{x_0}^{x_1}\!dx/J\right)^2+Y^2/J(x_1)^2}
\quad\text{and}\quad
\sqrt{\left(\int_{x_0}^{x_1}\!dx/J\right)^2+Y^2/J(x_0)^2}.
$$

Thus a profile with different endpoint hoppings can change even a pair's mean raw width when a routing convention is imposed. The circulation is first order in the hopping gradient and second order in loop size at small loops. Curvature depends also on second derivatives. A zero infinitesimal circulation at one extremum does not certify local flatness.

For a concrete comparison take $(x_0,x_1,Y)=(0,L,L)$. The two routed mean widths are $1.19018428L$ and $1.33380329L$. The actual continuum spatial geodesic distance between the same endpoints is $1.24556790L$. To obtain it, write $u=x/L$ and $n(u)=1/(1+0.30\sin u)$. The equation $\int_0^1 k/\sqrt{n(u)^2-k^2}\,du=1$ fixes $k=0.6175658875$ by the endpoint positions alone. The covector $\sqrt{n^2-k^2}\,dx+k\,dy$ is everywhere exact on the covering space and has unit dual norm, since $k<1/1.30$. Its integral gives a lower bound on every connecting curve's length. The ray with $dy/dx=k/\sqrt{n^2-k^2}$ attains that bound. Hence $d/L=k+\int_0^1\sqrt{n^2-k^2}\,du$ is the shortest length, and the earliest continuum arrival time in clock units. No parameter of the material, meter, or ray equation was adjusted. These numbers are continuum calculations.

The conclusion concerns the inherited linear three-drive height underlying one chart-wide interface. Local rods can still be glued as ordinary differential lengths and integrated to give path length; minimizing that length gives the Riemannian distance. Operationally that uses a succession of local tasks and an additional rule for composing their prices. A specified spanning tree, redrawing the drive at each step, or replacing the voltages by distance-to-a-reference would also define different global experiments. The proof puts no restriction on models with other cut ensembles, patchwise pricing, a varying lapse, or time-dependent geometry.
