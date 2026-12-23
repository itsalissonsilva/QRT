# Native propagation and a moving two-flavour clock

The synchronous bond-clock sector gives the massless field and a massive Ramsey clock a time-dependent environment. We evolved both with the original four BCC port matrices. The probes use fresh carrier preparations, independently of the field vacuum used for modular flow. In the two prepared phases the oblique packet clocks accumulated different phases. Their changes follow the varying rod metric on the measured trajectories. This comparison concerns a high-frequency massive probe and a spatially integrated detector. [Reproduction script](../code/propagation.py) · [Full numerical record](../results/propagation.json) · [Original BCC ports and probe convention](../../QRT_curved_lorentzian_test/docs/curved_packet.md)

## Measurements

Set the speed unit at homogeneous \(J=1\). Write \(b\) for the microscopic spatial spacing, \(j(t)=1+0.25\cos(t+\phi)\), \(M=18\) for the massive clock, \(r_W=1/2\) for the Wilson parameter, and \(e\) for the four tetrahedral port vectors. A single spin-averaged native arm has squared short-time amplitude \((3+r_W^2)j^2/(64b^2)\) per unit pulse time squared. Comparing this onset with the unit material fixes the inverse-amplitude rod scale \(A(t)=1/j(t)\). Its proposed interval is \(ds^2=-dt^2+A^2d\mathbf x^2\). The clock splitting and rod calibration are fixed before comparing either state. Both sectors use a physical rest clock of unit rate.

For each Bloch momentum the probe Hamiltonian is

\[
h_m(t,p)=j(t)\boldsymbol\alpha\cdot d(p)+[m+j(t)W(p)]\beta,\quad
d=-\frac1{4b}\sum_e e\sin(be\cdot p),\qquad
W=\frac{r_W}{4b}\sum_e[1-\cos(be\cdot p)] .
\]

The \(j\) dependence of the local Wilson completion is included. In each interval of the controller update we exponentiate the constant native Hamiltonian corresponding to its midpoint phase. A shift of the initial phase by half a tick relates this convention to sampling at the left endpoint. For the free massless carrier the occupied positive eigenspinor is preserved at each momentum. We take the product of its microscopic phase advances and recover packet displacement from the momentum derivative of that phase using a symmetric difference of \(10^{-4}\). This is the change in the full position centroid, since the spinor Berry connection is the same at the two endpoints. In the continuum limit the ray travels the independently predicted conformal distance \(\int_0^Tdt/A(t)\).

The two massive components have \(m_\pm=18\pm0.006\). Start each in its instantaneous positive band, using the same phase convention and equal weights for the two spin polarisations. Evolve the two complex amplitudes without discarding negative-band leakage. At any fixed \(p\), the Clifford pair \(\boldsymbol\alpha\cdot d/|d|,\beta\) gives two identical invariant two-component blocks. Spin averaging cancels the transverse polarisation current. Each component contributes its native \(\langle\partial_p h_m\rangle\) to the mean packet current \(\mathbf v\). Its integral gives the centroid displacement. Three-point quadrature within each kick resolves the continuous microscopic trajectory for that constant Hamiltonian.

Use \(T=\pi/2\), mean \(p_0=13.5(2,-1,2)/3\), and a three-dimensional Gaussian momentum probability with standard deviation \(0.30\) on each axis. For the clock readout we integrate the complex flavour interference over the whole packet. Its phase increment divided by the rest splitting gives elapsed Ramsey time \(\tau_R\); this uses neither a geodesic energy nor the measured velocity. The independent rod prediction evaluated along the observed centroid is \(\tau_g=\int_0^T\sqrt{1-A^2|\mathbf v|^2}\,dt\). A separate Hamiltonian-ray calculation from \(E_m=\sqrt{m^2+j^2p^2}\) predicts the centroid prior to propagation. The initial phase and time window are measured relative to the same preparation event. Phase-shifted histories in isolation can be related by a translation of cosmic time.

## Results and controls

| Bond phase | Null travel, central ray | Null packet endpoint error | \(\tau_R/T\) | \(\tau_g/T\) on measured path | Fixed unit rods on same path |
|---|---:|---:|---:|---:|---:|
| \(0\) | 1.820796 | 0.050% | 0.754836 | 0.754649 | 0.636971 |
| \(\pi/2\) | 1.320796 | 0.050% | 0.845641 | 0.845423 | 0.889163 |

Here \(b=0.000125\), with 1024 ticks per controller period. The null endpoints move in opposite directions relative to the fixed-rod prediction of length \(T=1.570796\). The massive centroid distance errors against the prescribed continuum geodesics are 0.000479 and 0.000616 coordinate units. Both Ramsey visibilities exceed 0.9999999. The clock at rest reads one to \(9\times10^{-14}\) in the first background. The reported moving readout is a coherent sum across the full beam. A spatially gated interferometric measurement would require another detector calculation.

| Microscopic spacing | Relative clock error, \(\phi=0\) | Relative clock error, \(\phi=\pi/2\) |
|---:|---:|---:|
| 0.008 | +3.891% | +3.037% |
| 0.002 | +1.082% | +0.805% |
| 0.0005 | +0.242% | +0.184% |
| 0.000125 | +0.025% | +0.026% |
| Continuum symbols, same packet and ticks | −0.048% | −0.027% |

The errors in the table are \(\tau_R/\tau_g-1\). Finite Wilson-spacing and finite-width corrections have different signs. At the finest spacing doubling the number of ticks changes the measured rates by \(5.3\times10^{-8}\) and \(1.4\times10^{-7}\). In the first phase, changing the three-dimensional Gaussian quadrature from \(5^3\) to \(7^3\) nodes changes the rate by less than \(3\times10^{-14}\). Halving the mass splitting changes it by \(8\times10^{-9}\). A separate direct four-component matrix exponential and finite momentum derivative of its Hamiltonian reproduce the two-block current to \(2.3\times10^{-11}\) over 128 ticks.

At zero spacing and \(\phi=0\), the errors for momentum widths \(0.90,0.15,0\) are −0.429%, −0.0122% and −0.000244%. A packet includes multiple velocities and clock beating frequencies. The expectation of its clock reading and the proper time on its mean path can differ even in continuum field theory. A separate test at \(\phi=\pi/2\) keeps \(|p|/m\) fixed and takes a single momentum, thereby isolating the adiabatic approximation. Raising the mass from 2.25 through 4.5, 9, 18 and 36 decreases the relative discrepancy from \(3.77\times10^{-4}\) to \(1.41\times10^{-6}\). The largest instantaneous negative-band fraction over those runs drops from \(4.8\times10^{-4}\) to \(1.8\times10^{-6}\). These results support an infrared null cone and a massive semiclassical clock whose expansion time scale is long compared with its inverse energy. They leave physical clocks outside that regime unconstrained. [All spacings and sensitivity runs](../results/propagation.json)
