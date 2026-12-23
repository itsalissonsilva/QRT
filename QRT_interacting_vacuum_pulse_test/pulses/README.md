# Energy-matched stress preparations in a Lorentzian vacuum

The two preparations in each comparison have the same positive total energy and the same unweighted future-horizon flux. Their affine-weighted fluxes differ. This permits a test of the wedge modular weight without using an energy difference as a proxy. A rotation of the source accesses each independent component of the spatial stress. All responses in the numerical archive are vacuum–excitation interference terms. The abstract preparation and its matching rules apply to the interacting theory, while the numerical light-field matrix elements are evaluated at its leading two-particle order.

## Physical preparation and energy control

In units \(\hbar=c=m_\phi=1\), let \(\Omega\) be the vacuum, take a real symmetric tensor \(B^{ij}\), and form the normalized state \(\Phi_B\) by acting on \(\Omega\) with the conserved stress \(B^{ij}T_{ij}\) smeared with a real weight \(W(P)\) on the future energy spectrum. The smearing is specified in momentum space. Its support has a strictly positive gap above the vacuum. We use a rotationally invariant spatial window with \(|\mathbf P|<0.24\) and three invariant-mass bands \(|\sqrt{P^2}-\omega_0|<0.24\) centered at \(2.6,3.2,3.6\). In each variable the window is \(b(x)=\exp[1-1/(1-x^2)]\) for \(|x|<1\) and zero elsewhere. The source is smooth and normalizable in all three spatial directions. Preparing it as stated entails an extended operation in space and time. In a weakly interacting, parity-even scalar theory the positive-frequency support excludes real heavy quanta and the four-light-particle continuum for the quoted bands.

For the two coherent preparations set

\[
 |\psi_\varphi\rangle =
 \frac{|\Omega\rangle+\epsilon e^{i\varphi}|\Phi_B\rangle}
      {\sqrt{1+\epsilon^2}},\qquad
 \varphi\in\{\pi/6,5\pi/6\}.
\]

Denote the excitation mean energy by \(\bar E_B=\langle\Phi_B|(H-E_\Omega)|\Phi_B\rangle\). Orthogonality to the vacuum and the energy eigenvalue equation give the exact preparation energy \(\epsilon^2\bar E_B/(1+\epsilon^2)\). We set \(\epsilon^2=10^{-4}/(\bar E_B-10^{-4})\) using the source energy alone, so all bands, tensors and phases carry the same positive mean energy. The two members of a phase pair also have identical complete energy distributions. Rotating \(B=uu^\mathsf T\) preserves \(\bar E_B\) by the spatial isotropy of both the window and the vacuum. To higher perturbative order one uses the physical \(\bar E_B\) with the same prescription.

## Independent half-flux and affine moment

On \(x=v(1,\mathbf n)\) at zero transverse displacement, put \(D=P^0-\mathbf P\cdot\mathbf n>0\). The vacuum–excitation matrix element is \(\int A_{\mathbf n}(P)e^{-iDv}\). Here \(A_{\mathbf n}\) includes the real preparation, the spectral measure and the vacuum stress–stress matrix element contracted with \(k^\mu k^\nu B^{ij}\), \(k=(1,\mathbf n)\). The latter is real in a parity-even, Lorentz-invariant vacuum. At timelike \(P\), conservation reduces the stress spectral matrix to scalar and traceless spin-two projectors of the massive little group, with real spectral coefficients. This reality argument also applies to the interacting spectral functions. [Karateev, stress-tensor spectral representations](https://arxiv.org/abs/2012.08538).

Writing \(h=2\epsilon/(1+\epsilon^2)\), the interference contributions to unweighted flux and affine moment are

\[
 E_{\rm half}^{\rm int}=h\sin\varphi\int A_{\mathbf n}/D,\qquad
 M_{\rm half}^{\rm int}=-h\cos\varphi\int A_{\mathbf n}/D^2 .
\]

These follow by integrating \(e^{-(a+iD)v}\) and \(v e^{-(a+iD)v}\) on \(v\ge0\) and sending \(a\downarrow0\). The two phases have the same sine and opposite cosines. They therefore have the same unweighted flux, including the common diagonal excitation term at order \(\epsilon^2/(1+\epsilon^2)\), and an affine-moment difference equal to twice the displayed single-state interference. The full finite-state moments need not be opposites. A difference between the two phase preparations cancels the diagonal term exactly for any fixed observable. These are coherent preparations of positive energy. Their pointwise vacuum-subtracted stress can have either sign.

The wedge modular generator uses the whole transverse integral of \(v T_{kk}\). For the same finite state, integrating its matrix elements across the plane inserts \((2\pi)^2\delta^2(\mathbf P_\perp)\), leaving a signed \(q=\mathbf P\cdot\mathbf n\) integral. The normalization of the original three-dimensional state is retained. The central ray and the full plane are separately archived. The central ray gives a local density along a generator. Only the full-plane result is used as the modular charge of this wedge. [Casini, Testé and Torroba, modular Hamiltonians on the null plane](https://arxiv.org/abs/1703.10656).

## Microscopic numerical matrix elements

Use metric signature \(+---\). For two equal-mass particles take \(p=P/2+\ell,\ p'=P/2-\ell,\ \ell\cdot P=0,\ r^2=P^2/4-m^2\). With relativistically normalized one-particle states the vacuum–pair matrix elements of \(Q_{\mu\nu}=:\partial_\mu\phi\,\partial_\nu\phi:\), the minimal conserved stress and \(:\phi^2:\) are

\[
 Q_{\mu\nu}=-\tfrac12P_\mu P_\nu+2\ell_\mu\ell_\nu,\quad
 T_{\mu\nu}=Q_{\mu\nu}+\tfrac12P^2\eta_{\mu\nu},\quad
 \langle 0|:\phi^2:|p,p'\rangle=2 .
\]

The actual angular weight is the source matrix element \(J=B^{ij}T_{ij}\). The calculated vector \(\Phi_B\) has unnormalized norm squared \(\int d\mu\,W^2\langle J^2\rangle_\ell\), where

\[
 d\mu=\frac{\sqrt{1-4m^2/\omega^2}}{16\pi(2\pi)^4}
       \frac{\omega}{P^0}\,d\omega\,d^3\mathbf P,\quad \omega=\sqrt{P^2}.
\]

This measure includes the identical-particle factor \(1/2\). Transition form factors are the integrals of \(W\langle J T_{\mu\nu}\rangle_\ell\), \(W\langle J Q_{\mu\nu}\rangle_\ell\) and \(2W\langle J\rangle_\ell\), each divided by the original ket norm. The relative-direction moments through order four are integrated analytically using their isotropic averages in the pair rest frame and boosted covariantly. All archived inputs for the optical calculation are microscopic matrix elements. Stress conservation is checked separately at every sampled total momentum.

The six \(u\) used in \(B=uu^\mathsf T\) point along \(x,y,z,(x+y)/\sqrt2,(x+z)/\sqrt2,(y+z)/\sqrt2\). The measured spatial stress at the spacetime origin spans all six symmetric components in every band. A trace, a pure \(xz\) shear, and a mixed source provide additional tests. The pure shear gives opposite signals on \((x+z)/\sqrt2\) and \((x-z)/\sqrt2\). At timelike total momentum the six-dimensional tensor space follows from \(P^\mu T_{\mu\nu}=0\). In a boosted frame the other components are determined by conservation.

## Numerical checks

For the \(xz\) shear in the middle band, on the whole wedge with normal \((x+z)/\sqrt2\), the two phase preparations give the same unweighted-flux slope \(0.055557012\). Their affine-moment slopes are \(-0.029921547\) and \(+0.029921547\). The common preparation amplitude is \(0.0055753703\). Across all sources and bands, the amplitudes range from \(0.0052607\) to \(0.0061848\).

| Check | Result |
|---|---:|
| Largest relative stress-conservation residual | \(1.47\times10^{-15}\) |
| Smallest/largest singular value of the six projected stress responses, by band | \(0.001295,\ 0.003261,\ 0.004467\) |
| Largest relative source-norm change on refining 44 mass and 24 radial nodes to 80 and 48 | \(4.11\times10^{-9}\) |
| Direct integral in null time, compared with its own frequency quadrature on the central \(z\) ray at \(\omega_0=3.2\) | \(4.59\times10^{-6}\) maximum relative difference |
| Full-aperture limit of the middle-band \(z\) source, relative error at Gaussian widths \(15,35,70,120\) | \(25.5\%,4.98\%,1.25\%,0.426\%\) |

## Reproduction

Run the following from the experiment directory.

~~~powershell
python pulses/packets.py
~~~

The script regenerates [packets.json](packets.json). Each flux–moment pair in this file is the derivative at \(\epsilon=0\). Multiply by \(\epsilon/(1+\epsilon^2)\) to obtain the finite-state interference contribution. The parent comparison applies this factor before comparing area and charge. The JSON includes a direct time-domain integral on a central ray, a test of the transverse delta function using finite Gaussian apertures, and independent radial and energy refinements of the spin-zero and spin-two source norms. The optional zero-spatial-momentum spectrum from \(\mathrm{nodes}(\ldots,\mathrm{rest}=\mathrm{True})\) is a plane-wave density benchmark. The pulse records all use finite three-dimensional packets.
