# A stress Ward identity measured with a fermion correlator

There is a class of changes in a vacuum for which the regional modular response is determined by an independent two-point measurement. Both measurements use the same occupied band. One can also recover the local null stress from the variation of the two-point measurement as one endpoint moves. This provides a controlled example of the proposed common statistical origin. The operational length in this example runs along a null coordinate. The particle wavefront and the number of transverse directions stay fixed.

## The continuum result

Take one chiral sector of a unitary \(1+1\) dimensional conformal vacuum on a circle of circumference \(L\), with central charge \(c\) and propagation speed one. Use laboratory length coordinates \(a,b\). Prepare the vacuum orbit of a smooth orientation-preserving reparameterization \(f\), with the convention that a primary of chiral weight \(h\) transforms by \(f'^h O(f)\). A normalized primary two-point measurement with known \(h\) gives
\[
 D_f(a,b)=\frac{L}{\pi}\frac{\sin[\pi(f(b)-f(a))/L]}{\sqrt{f'(a)f'(b)}} .
\]
One takes the power \(-1/(2h)\) of the magnitude of the correlator and calibrates its prefactor in the flat vacuum. This prescription needs no energy or entropy data. The quantity is bilocal. For example it does not add when two neighboring intervals are joined. In a free complex fermion the fermion itself supplies \(h=1/2\).

The replica twist field of this same chiral theory has weight \(h_n=c(n-1/n)/24\). Transforming its two-point function, differentiating in \(n\), and subtracting the reference at the same laboratory cutoff gives \(\Delta S_{\rm ch}=(c/6)\log(D_f/D_0)\). The chiral stress transforms with the Schwarzian,
\[
 \langle T(b)\rangle_f=-\frac{\hbar c}{24\pi}
       \left[\{f,b\}+2(\pi/L)^2 f'(b)^2\right].
\]
A derivative of the measured bilocal at its right endpoint gives the independent identity
\[
 \frac{\partial_b^2D_f}{D_f}=\frac{12\pi}{\hbar c}\langle T(b)\rangle_f,
 \qquad
 S_{\rm ch}''+\frac6c(S_{\rm ch}')^2=\frac{2\pi}{\hbar}\langle T(b)\rangle_f .
\]
The absolute cylinder stress includes the vacuum Casimir term. Constants in the entropy disappear on differentiation. For example, set \(F=\tan(\pi f/L)\). The two independent functions \(1/\sqrt{F'}\) and \(F/\sqrt{F'}\) obey \(y''=-\{F,b\}y/2\) in a local chart. Their antisymmetric product gives \(D_f\), with \(D_f(a,a)=0\) and \(\partial_bD_f(a,a)=1\). The Virasoro anomaly fixes the coefficient in the stress transformation. This derivation uses no metric field equation. The sign with our energy convention is positive in \(D''/D\). Treating \(D\) as a transverse Jacobi separation of a focusing congruence would change the interpretation and, for positive stress in the line vacuum, the sign.

These continuum identities use established conformal field theory. Their realization here is a lattice test that predicts entropy and stress from independent readouts on the same state. The saturation is restricted to this vacuum orbit. [Sheikh-Jabbari and Yavartanoo, interval excitation entropy](https://doi.org/10.1103/PhysRevD.94.126006) · [Ecker and collaborators, two-dimensional QNEC and Hill's equation](https://arxiv.org/abs/1901.04499)

For both chiralities transformed equally at \(t=0\), the sum has \(\Delta S_B=(c/3)\log(D_f/D_0)\). The first law about the vacuum then gives \(\delta\langle K_B\rangle=(c/3)\delta\log D_f\). On smooth pure preparation tangents with the measured original-energy budget, the finite-system completion bound gives \(\delta S_{\max}=-(c/3)\delta\log D_f\) in the scaling limit. At finite cutoff this first-variation bound follows because a unitary perturbation costs \(O(s^2)\) above the unique ground state. The total entropy of any other feasible completion is bounded by \(h_2(e)+e\log(d-1)\), where \(e\) is the energy excess divided by the finite-system gap, and \(d\) the total Hilbert-space dimension. The actual pure completion attains zero total entropy. Take the derivative before increasing system size. At finite pulse strength the measured entropy difference need not equal the vacuum modular energy difference.

The same distinguished family has a spatial inverse-derivative relation. On the line let \(r=\delta\log f'\). Then \(\delta T=-(\hbar c/24\pi)\partial^2r\). The inferred \(r(k)\) contains \(1/k^2\) at fixed stress for \(k\ne0\). On the circle the operator is \(\partial^2+4\pi^2/L^2\); rigid projective transformations of the vacuum carry no information in \(D\). This identity relates prepared states on a symmetry orbit. It measures neither an equilibrium susceptibility under a static Hamiltonian source nor a gravitational scalar potential. Evolving matter with the same free hopping Hamiltonian after the pulse gives a retarded fermion anticommutator independent of its state, exactly on the lattice.

## The microscopic measurement

Use a half-filled hopping ring, with antiperiodic boundary conditions, circumference \(L\) sites and \(\varepsilon(k)=-\cos k\). Its Fermi velocity sets the clock. A Hermitian current with band \(P(k)=-\sin(2k)/2\) vanishes at both Fermi points and has unit slope at each. Apply the local Hermitian operation \(D_v=\{v,P\}/2\) for pulse duration \(0.032L\). Here \(v(x)=0.63\sin(4\pi x+0.3)+0.28\cos(6\pi x-0.2)\) with \(x\) in periods. This is an explicitly specified imaginary second-neighbor hopping pulse on the material sites. It is removed before propagation measurements. The continuum comparison integrates \(\dot f=-v(f)\). State preparation, lattice stress measurement and interval spectra never use that continuum solution.

1. Evolve the occupied single-particle orbitals. For odd lattice separations measure \(D_{\rm op}=1/(\pi|\langle c_a^\dagger c_b\rangle|)\). The reference gives the circle chord exactly. For the stress test keep \(a=L/8\) fixed, and move \(b\) between \(a+L/8\) and \(a+L/2\). Take a centered second difference of the observed chord.
2. Read the change of the energy of each real nearest-neighbor bond, split equally between its two endpoints. The state is time-reversal invariant at readout so each chirality carries half the energy density. Compare \(L^2(D_{\rm op}''/D_{\rm op}+\pi^2/L^2)\) with \(6\pi L^2\Delta e\) in units \(c=\hbar=1\). No stress is inferred from the entropy.
3. At zero pulse calibrate the coefficient from exact restricted-covariance entropies at two interval lengths, \(L/8,L/4\), against their log-chord difference. Without changing it, predict four entropy responses, using only the measured change of the two-point chord at the cuts. Interpolate the cuts by taking the mean log ratio of the two nearest odd separations. As a separate first-order check, take the logarithm of the reference interval covariance and apply it to the measured covariance derivative. Compare to the weighted integral of local hopping energy, with the circle vacuum lapse.

| Sites | Flat slope, theory \(1/3\) | RMS mismatch of local stress | Max relative chord error vs continuum |
|---:|---:|---:|---:|
| 96 | 0.333477 | 0.007893 | 0.002324 |
| 192 | 0.333369 | 0.001933 | 0.000587 |
| 384 | 0.333342 | 0.000478 | 0.000147 |
| 768 | 0.333336 | 0.000119 | 0.0000368 |

At 768 sites the four directly measured entropy changes in nats are \(-0.0094944,\ +0.0174328,\ -0.0233061,\ +0.0088014\). The flat slope and the correlator predict \(-0.0094910,\ +0.0174313,\ -0.0233080,\ +0.0088041\). The signed modular slope on the first interval is \(-0.357422\) compared with \(-0.357261\) from the local stress. Other intervals include opposite signs. All four first-order measurements and logarithmic-cutoff controls are in the data.

A separate preparation tests the restriction to the conformal orbit. Apply a smooth onsite charge phase supported strictly inside the interval, or leave the vacuum untouched, with respective probabilities \(s\) and \(1-s\). The endpoint fermions outside its support have identical correlations for every \(s\). The first derivative of regional entropy at \(s=0\), evaluated by the vacuum modular Hamiltonian, is about \(+0.72\) nats at 768 sites. The range is \(0.7184\) to \(0.7198\) across three spectral clips of \(K_B\). The added state costs positive energy. The mixture is generally non-Gaussian, but \(K_B\) at the reference is exactly quadratic, which suffices for this derivative. This is a one-sided variation with linear energy cost. It tests the correlator/entropy correspondence outside the orbit and makes no claim about the optimum completion with that energy budget.

A stronger control uses pure, smooth, number-conserving rotations of two low-energy orbitals and their time reversals. They satisfy the same completion energy hypothesis as the current pulse. Label a transition by the nonnegative integer offsets \((h,p)\) of the filled and empty orbitals from a Fermi edge. Their momenta relative to that edge are \(-2\pi(h+1/2)/L\) and \(+2\pi(p+1/2)/L\). The transitions \((0,4)\) and \((1,3)\) have identical momentum transfer, five level spacings. In the linear band their matrix elements of the physical stress are in the ratio two, because stress weights the midpoint momentum. Their difference with coefficient two therefore cancels local stress pointwise to first order while the bilocal fermion correlator can distinguish them. Each source is prepared as an actual occupied-to-empty rotation with the same fixed phase. At 768 sites the measured modular derivative of this combined tangent is \(-0.00002066\) nats per unit rotation, down from \(-0.0014883\) at 96 sites. The flat coefficient times the measured log-chord derivative gives \(+2.21144\). This failure persists on vacuum tangents where optimization is controlled. It also shows why one two-point experiment, even if it works on every reparameterized vacuum, cannot be declared a geometric representative of all modular changes.

[Solver](test_orbit.py) · [Readouts at four resolutions, including the local stress arrays](orbit.json)

