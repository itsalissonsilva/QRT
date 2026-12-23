# What the cut bonds measure on a moving geodesic ball

Consider the existing sharp affine preparation \(J=j+bx>0\). The proper center is the laboratory at the origin and \(j\) is its independently measured hopping gain. For a ball of proper radius \(\ell\), write \(s_b(r)=\sinh(br)/b\), extended by continuity at \(b=0\). Its proper volume, boundary area and coordinate radius are

\[
V=4\pi\int_0^\ell s_b(r)^2\,dr,\qquad
\mathcal A=4\pi s_b(\ell)^2,\qquad \rho=j s_b(\ell).
\]

In material coordinates the sphere center is displaced by \(j[\cosh(b\ell)-1]/b\). We keep \(V\) fixed by solving the first equation at each \(b\). The test uses the original conformal field state on the initial slice. The native matter vacuum entropy of a given material sphere is therefore the entropy of the flat sea on that same set of stations. [Affine sphere and lapse](../../../emergent-geometry/common-state-sector/docs/affine_sector.md)

## Counting and calibration

Write \(a\) for Cartesian coordinate spacing. The BCC component has station density \(1/(4a^3)\) and four oriented representatives of its undirected native links per station. Each link has coordinate length \(d=\sqrt3 a\). Translate the sphere relative to the lattice through a uniform fundamental cell and compute the entropy **separately at each registration**. No classical entropy of the registration is included. On each orientation the count of links crossing the sphere averages to the station density times the volume of the symmetric difference of two balls of radius \(\rho\) displaced by \(d\). Subtracting their lens intersection gives \(2\pi\rho^2 d-\pi d^3/6\) for \(d<2\rho\).

If each cut pair has one-end entropy \(s_e\), the result is

\[
\overline S_C=s_e\left[\frac{\sqrt3}{2a^2}\,4\pi\rho^2-\frac{\pi\sqrt3}{2}\right],
\qquad
\eta_C=\frac{\sqrt3}{2a^2}s_e .
\]

Here \(s_e=\log D\) for the finite Bell register. A pure rotor pair gives the Shannon entropy of its momentum probabilities. The coefficient follows independently from flat sphere counting: the slope of mean crossings against flat boundary area on any two radii above \(d/2\) eliminates the finite constant. It also follows by averaging the planar crossing density over surface normals. An individual plane has orientation-dependent density. Neither a prescribed gravitational coupling nor a curvature measurement enters this calculation.

It follows that at fixed proper volume the register entropy responds as

\[
d\overline S_C=\eta_C\,d(j^2\mathcal A).
\]

* When \(j=1\) stays fixed, \(\rho\) is the hyperbolic areal radius in the flat-calibrated material units. The bond entropy obeys the proposed law exactly for the registration average of the continuum-selected sphere. On a shared-lapse background \(d\mathcal A=-\tfrac12\int_Bw\,dR^{(3)}dV\). For a ball with the volume of the flat unit ball, \(b=0.12\) and \(a=0.2\), the integral gives \(d\mathcal A/db=0.60170224\). The flat calibration is 21.650635 crossing bonds per area unit and the actual count slope is 13.027236 bonds per unit \(b\). Multiplication by \(s_e\) gives nats. Direct counting over 2048 offsets provides a numerical check of the closed formula. [Exact counts, independent flat calibration and quadrature](../results/cut_density.json)
* When \(b\) stays fixed and \(j\) changes, the same proper ball still has precisely the same curvature, volume and area. Its coordinate radius changes in proportion to \(j\). More material degrees of freedom can enter the cut and \(d\overline S_C/dj=2\eta_C j\mathcal A\). The finite matter entropy also changes with which field modes the cut includes. The independently sampled native experiment gives both derivatives. [Native field and bond data](moving_cut.md)
* A fixed coordinate aperture gives a converse control with the proper center and volume held fixed. Set \(j(b)=\rho_0/s_b(\ell(b))\). The number of cut bonds averaged over registration is then constant for all \(b\). The same is true of the registration-averaged **complete** entropy, since translated spheres of one coordinate radius have the same distribution of station masks in the homogeneous sea. The proper boundary area still changes. This choice is set entirely by the laboratory aperture and rod volume. The separate fixed-algebra experiments remove the average over offsets. [Affine material cut](fixed_cut.md) · [Centered first-order experiment](centered_ball.md)

The exact average uses the limiting isotropic rod ball and the actual graph links at spacing \(a\). At a single finite registration its area derivative need not exist as an ordinary smooth function because membership changes in steps. The independent native moving-ball calculation checks finite rod stencils, registration dependence and radius averaging. First laws on a fixed field algebra do not automatically apply to entropy differences of different collections of modes. [Reproduction](../code/cut_density.py)
