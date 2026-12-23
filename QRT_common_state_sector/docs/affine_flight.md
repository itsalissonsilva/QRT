# A light pulse and a massive clock in the evolving curved slab

Two initially indistinguishable sets of spatial rods are realized by the sharp bond preparations with \(u=0\) and \(u(x)=\mathrm{clip}(0.48x,-1,1)\), both at phase \(-\pi/2\). The latter gives \(J=1+0.12x\sin t\) in the affine slab. We use the physical BCC Wilson Hamiltonian with \(r_W=1/2\) throughout the principal comparison. A separate numerical integration of the continuum Dirac equation checks the role of the Wilson cutoff. [Controller construction](controller.md) · [Geometric prediction](affine_sector.md)

## Wave and clock protocol

The background is translation invariant in \(y,z\). Select zero transverse momentum and a fixed eigenvalue of longitudinal spin. The resulting native BCC block is a two-component Wilson Hamiltonian, with a constant spin-basis choice giving homogeneous symbol

\[
H(k)=\sigma_x J\frac{\sin(a k)}{a}
  +\sigma_z\left[m+\frac{r_W J}{a}(1-\cos(a k))\right].
\]

Each bond uses its midpoint gain, and its contribution to the Wilson onsite term is shared between endpoints. At the initial flat slice we prepare a positive-band Gaussian with central momentum 28, longitudinal RMS width 0.2 and center \(x=0.2\). The timing branches have masses \(32\pm0.01\), and the light pulse has mass zero. We propagate each actual spinor to \(T=\pi/3\). The plane-front preparation is delocalized transversely. We read its longitudinal centroid, native current and the full-envelope interference phase. The phase difference divided by the independently fixed rest splitting and elapsed time gives the clock rate. Empty probe flavours are independent of the massless field used for the regional modular test.

Each native tick samples its prescribed midpoint phase. A fourth-order Runge–Kutta polynomial approximates the matrix exponential for that tick. We also halve the duration of the tick at fixed spacing. For the finest propagation the maximum norm drift was \(3.4\times10^{-9}\) and the minimum timing visibility exceeded 0.9999997. At most \(1.16\times10^{-4}\) of the wave probability lay outside the exact affine slab at a sampled time. The clipped continuation is included in the wave evolution. [Implementation](../code/affine_packet.py)

The rod reconstruction uses four independently computed spin-averaged native short-time transfer coefficients on each local star. The existing inverse-amplitude cut meter maps these to the price Gram. The clock prediction is \(\int_0^T\sqrt{1-h_{xx}(t,\bar x)v_x^2}\,dt/T\) on the **measured** trajectory. The predicted flight uses Hamilton's equations for \(E=\sqrt{m^2+p_x^2/h_{xx}}\) with the initial center and momentum fixed before comparison. Along the \(x\) axis the port stencil leaves \(x\) an eigenvector of the rod tensor. No flight time, velocity or clock phase supplies a normalization of the rods.

| BCC spacing | Massless flight error | Massive flight error | Measured Ramsey rate | Rod rate on measured path |
|---:|---:|---:|---:|---:|
| 0.01000 | −3.175% | +7.927% | 0.768444 | 0.695382 |
| 0.00500 | −0.799% | +4.853% | 0.756139 | 0.715426 |
| 0.00250 | −0.200% | +2.541% | 0.750537 | 0.729781 |
| 0.00125 | −0.050% | +1.188% | 0.747889 | 0.737913 |

Flight error is (measured displacement minus rod prediction) divided by the rod prediction. At the finest spacing the null displacement is **1.101100**, with rod prediction **1.101651** and homogeneous prediction **1.047198**. The massive values are **0.734086**, **0.725466** and **0.689584**. Using homogeneous rods on the measured massive trajectory gives a timing rate of **0.712239**. In the independent fixed-spacing timing control, halving the tick changes the measured rate by \(1.9\times10^{-6}\). Uniform-material results are included in the numerical record. [Measurements and controls](../results/affine_packet.json)

As a continuum check we integrated the two-component Dirac PDE using centered differences, without a Wilson term, on the two finest grids. This regulates the *continuum equation* separately while preserving the initial smooth momentum packet and the original native rod calibration. The two clock rates are 0.745632 and 0.745418, compared with 0.748332 and 0.747050 from rods on the measured paths. At the finer grid the remaining rate difference is about −0.22%. These checks expose the leading Wilson effect on the massive field. A wavepacket of nonzero width has an internal spread of proper times, and a time-dependent Hamiltonian can mix frequency branches. The proper-time result is exact in the geometric-optics, adiabatic limit for the specified clock.

## Curvature without using the flights

A separate reconstruction takes spatial derivatives of a spline through the measured \(3\times3\) price Gram at 121 positions. It includes the finite-star off-diagonal terms. At the origin the resulting \(R^{(3)}\) is \(0,-0.02159984,-0.06479854,-0.08639741\) at times \(0,\pi/6,\pi/3,\pi/2\), respectively. The continuum predictions from the independent affine formula are \(0,-0.0216,-0.0648,-0.0864\). Here curvature is reconstructed from the smoothly sampled local metric. The earlier oscillator experiment instead computed dihedral deficits of a particular mesh. The fixed price rule, independent signal and clock tests in the present model address what that earlier result left open. [Earlier oscillator pulse](../../QRT_state_dependent_geometry/docs/correlation_pulse.md)
