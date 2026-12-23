# A tilted three-dimensional receiver in the microscopic polar spinor

The three-component spinor vacuum admits a calculable modular Hamiltonian on a small set of unequal-time receiver modes. Its modular charge resolves the opposite shear of two equal-energy, zero-net-momentum phonon preparations. Translating a localized phonon out of the receiver also changes the measured charge. These statements refer to the dynamically stable quadratic Bogoliubov theory of the specified polar state.

## Region, algebra and modular measurement

The solver imports both microscopic quadratic matrices \(A(k),B(k)\) from the spinor calculation, with the same cubic hopping, anisotropy 0.6, filling 256, two contact couplings and explicit infrared pin. Write the Hamiltonian as \((Q^{\mathsf T}A Q+P^{\mathsf T} B P)/2\) at each momentum. Diagonalize \(B^{1/2} A B^{1/2}=O\omega^2O^{\mathsf T}\). The coefficients of vacuum annihilators in the six measured variables at site \(r\) and time \(t\) are

\[
 M_{(r,Q),ks}=\frac{e^{ik\cdot r-i\omega_s t}}{\sqrt{2L^3}}
 (B^{1/2}O\omega^{-1/2})_{\cdot s},\qquad
 M_{(r,P),ks}=\frac{-i e^{ik\cdot r-i\omega_s t}}{\sqrt{2L^3}}
 (B^{-1/2}O\omega^{1/2})_{\cdot s}.
\]

All three bands and all box momenta enter the vacuum, including the regulated uniform modes. Proper rest coordinates for the acoustic branch are \(X=(x,y,z/\sqrt{1.6})\). For receiver direction \(e=(1,0,\pm1)/\sqrt2\), take recordings at \(t=v\,e\cdot X\) wherever \(|X|^2-v^2(e\cdot X)^2<R^2\). This is the lattice sampling of a ball on a tilted acoustic plane. The measured variables are the physical lab-frame quadratures evaluated at those times. Their global BdG evolution determines their actual algebra. The finite lattice has dispersive tails and three distinct branches. This construction defines a regional Gaussian subalgebra with a symplectic complement. A finite receiver spanning it need not have an exactly local spatial complement on that tilted slice.

Form \(V=\mathrm{Re}(MM^\dagger)\) and \(\Omega=2\,\mathrm{Im}(MM^\dagger)\). Real skew-Schur reduction gives the Darboux transform \(T\Omega T^{\mathsf T}=J\). For \(T V T^{\mathsf T}=LL^{\mathsf T}\), put \(U=L^{-1}T\) and \(D=iL^{-1}JL^{-\mathsf T}\). The modular generator in the original measured variables is

\[
 K=\tfrac12 X_{\rm rec}^{\mathsf T}G X_{\rm rec}+\mathrm{const},\qquad
 G=U^{\mathsf T} f(D) U,\qquad f(d)=2\,\mathrm{artanh}(d/2)/d.
\]

In a Williamson mode with covariance \(\nu I\), \(d=\pm 1/\nu\), so its canonical modular frequency is \(2\,\mathrm{artanh}(1/(2\nu))\). This proves the matrix expression by symplectic reduction. Taking the canonical equal-time CCR for the raw receiver would change the answer. At \(L=16,\ R=1.45,\ v=.24\), the largest raw commutator change is .084924, while the normalized CCR residual is \(4.45\times10^{-15}\). The smallest symplectic eigenvalue is .50000310. No eigenvalue clipping is used.

## Directional and spatial tests

For a normalized phonon wavepacket \(\alpha\), a small added occupation has covariance derivative \(2\,\mathrm{Re}(f f^\dagger)\), \(f=M\alpha\), and \(\delta K=f^\dagger Gf\,\delta n\). Its incident energy per occupation is independently \(\sum_{ks}\omega_s|\alpha_{ks}|^2\). A first-order density-matrix mixture of vacuum with a one-phonon state realizes that tangent. An independent Gaussian thermal preparation of individual plane-wave modes yields the same covariance derivative. The entropy derivative of its restricted covariance provides a numerical first-law check on the complete modular calculation.

The tested pairs occupy \(\pm(k_x,0,k_z)\) or \(\pm(k_x,0,-k_z)\), each sign in a pair with half the added occupation. Their momenta cancel, their band energies coincide by reflection, and their shear components have opposite signs. The charge ratio below uses the first shear divided by the second. A reversible unitary change of a pure vacuum cannot lower a previously empty mode occupation. These occupations give right derivatives along two physically preparable states, with independently equal incident energy. Their difference is a contrast between preparations, rather than a two-sided fixed-energy variation at the pure vacuum.

| Box \(L\) | Radius \(R\) | Tilt \(v\) along \(x+z\) | Opposite-shear modular charge ratio |
|---:|---:|---:|---:|
| 12 | 1.45 | 0 | 1.000000 |
| 12 | 1.45 | .12 | 1.001270 |
| 12 | 1.45 | .24 | 1.007445 |
| 16 | 1.45 | 0 | 1.000000 |
| 16 | 1.45 | .12 | 1.000917 |
| 16 | 1.45 | .24 | 1.005127 |
| 16 | 1.75 | .24 | 1.007810 |

These rows use pin .001 and \(k_x=|k_z|=2\pi/L\). An independent fixed-wavelength comparison doubles the box from 12 to 24 sites per side and keeps \(k_x=|k_z|=2\pi/12\). At \(v=.24\) the ratio changes from 1.007445 to 1.007495. The changed aperture includes 29 sites in place of 19. Reducing the pin to .0001 gives 1.004864 at \(L=16,R=1.45,v=.24\). Reversing the tilt velocity gives the same ratio for the paired states. Mirroring the tilt gives its reciprocal, 0.994900 in the 19-site \(L=16\) case. These controls separately test odd directional flux and even shear. The corresponding two paired absolute modular charges per unit material energy density are 119.46450 and 118.85517. The independently differentiated von Neumann entropy of the thermal Gaussian perturbation agrees with the modular derivative per incident energy to \(7.9\times 10^{-10}\) across all cases. A singly directed packet and its reversed partner give different charges, .0251408 and .0331915 per unit incident energy for \(k_x=k_z>0\) in this receiver.

For comparison, a single exactly conformal acoustic species with a local ball modular generator would give the homogeneous paired stress projection ratio

\[
 \frac{1+v^2(e\cdot\hat k_+)^2}{1+v^2(e\cdot\hat k_-)^2},
 \qquad \hat k_\pm=(1,0,\pm\sqrt{1.6})/\sqrt{2.6}.
\]

This follows directly by Lorentz transforming the homogeneous stress tensors. The \(T_{0e}\) terms cancel within each pair. At \(v=.24\) this benchmark is 1.056002. The lattice vacuum's modular matrix includes both other branches, and this ball spans only a few lattice spacings. The measured sign and symmetry support directional sensitivity. A universal continuum coefficient or a local conformal modular generator in this spinor model would require further evidence.

For a spatial check, prepare a normalized positive-frequency wavepacket on the lowest band, excluding its uniform mode, by a Gaussian in material momentum centered at \((2\pi/L,0,2\pi/L)\) with width parameter .34. Fix its polarization phase by the sign of the density quadrature. Translate it by 0, 1 and 3 sites in \(y\) with a phase in momentum space. All three have identical energy .920703 at \(L=16\). In the 19-site receiver at \(v=.24\), their modular charges per energy are .915625, .780354 and .206775. At rest the corresponding values are 1.05336, .89434 and .23142. Two orthogonal phases of an actual coherent displacement give the same charge after phase averaging. An individual coherent displacement has modular excess quadratic in its amplitude and leaves the entropy of a fixed Gaussian subalgebra invariant.

## Interpretation and reproducibility

The receiver uses the same microscopic spinor modes that produced the orientational shear response. Its finite-size modular charge therefore provides a direct test of a statistical structure in that system. The calculation uses the uniform pinned background. It neither follows the receiver through a backreacted texture nor defines a complete entropy-maximization problem or measures a fixed-volume area response. The chosen tilts are at most .24 in acoustic units, and the sampled subalgebras all remain nonsingular. The model has no exact boost symmetry on the cubic lattice.

Run from the workspace root with Python, NumPy, SciPy and threadpoolctl:

~~~powershell
python investigations/gravitation/null-focusing/tilted_order/receiver.py
~~~

[Solver](receiver.py) · [Receiver sites, raw charges and numerical diagnostics](results.json) · [Microscopic quadratic matrices](../order/collective.py)
