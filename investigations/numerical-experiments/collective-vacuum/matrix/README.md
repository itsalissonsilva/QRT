# Collective optical response on a matrix brane

A real, straight Moyal brane of the Lorentzian IKKT commutator model gives a useful control for the six-stress test. Its native gauge mode has a massless propagator. Its optical susceptibility to stress is frequency independent in the leading derivative expansion. The two metric vertices each contain a derivative, and their product cancels the pole at fixed timelike momentum direction. Normal fluctuations of the brane supply an additional, direct coupling to a probe. Including both mechanisms gives six independent stress responses and opposite signs for inequivalent shear orientations. [Matrix branes and the scalar kinetic operator](https://arxiv.org/abs/0806.2032)

## Native dynamics and massive optical probe

Use units of the noncommutativity length. Choose the Poisson tensor \(\theta^{01}=\theta^{23}=1\), its antisymmetric partners, and zero remaining components. The flat embedding metric in this coordinate order is \(g=\operatorname{diag}(-1,1,-1,-1)\). The scalar inverse mass-shell metric is \(\gamma=\theta g\theta^{\mathsf T}=\operatorname{diag}(1,-1,-1,-1)\). Thus \(x^0\) is time in the scalar probe frame. The background solves the undeformed equations because its matrix commutators are central. A fixed \(\theta\) selects a preferred spatial axis in this frame. This saddle supplies a Lorentzian propagation cone, while full microscopic boost invariance and a stable Lorentz-invariant quantum vacuum are extra conditions.

Take two parallel branes separated in one transverse direction. The off-diagonal mode \(\chi\) in a second transverse direction has mass \(M\) from the commutator with the separating matrix. A common normal displacement \(\phi\) in a third direction carries the pulse. For this polarization the quadratic matrix probe equation has kinetic density \(\rho\,\gamma^{ab}\) and mass density \(\rho M^2\), where \(\rho=\sqrt{\det\theta^{-1}}\). The common density cancels in the calibrated mass shell. To leading order in the commutator expansion and the pulse amplitude, a gauge fluctuation \(F\) and the vacuum–pair matrix element \(Q_{ab}=\delta\langle\partial_a\phi\partial_b\phi\rangle\) give

\[
\theta_F=(\theta^{-1}+F)^{-1},\qquad
\gamma_\chi=\theta_F(g-Q)\theta_F^{\mathsf T}.
\]

The minus sign follows from a spacelike normal in the mostly-minus target signature. The \(Q\) term comes directly from the matrix commutator of the matter and probe fields. Normalizations of the common scalar and gauge sector are set by fixing the positive overall trace coefficient to one in these units. The result holds at tree order and first order in a vacuum–pair coherence. Quantum corrections, higher Moyal derivatives and dynamics of the compactification are outside this approximation.

The semiclassical action density for the background is

\[
L_0=-\tfrac14\rho_F\theta_F^{ab}\theta_F^{cd}g_{ac}g_{bd},\qquad
L_\phi=+\tfrac12\rho_F(\theta_F g\theta_F^{\mathsf T})^{ab}Q_{ab}.
\]

At timelike \(P\), choose temporal gauge and let \(F=P\wedge A\), using real Fourier amplitudes for \(F\) with the conventional derivative phase absorbed into \(A\). The retarded gauge response uses the matrix Hessian \(H_{ij}=P^2\delta_{ij}+P_iP_j\) and \(A=-H^{-1}\partial_A L_\phi\). A finite-difference check varies the original commutator action. Each vertex from \(\partial_A\gamma\) is linear in \(P\), whereas \(H^{-1}\) has degree \(-2\) in \(P\). Thus the induced susceptibility is homogeneous of degree zero. The direct vertex is local and also has degree zero. This scaling statement compares a fixed tensor source at fixed momentum direction and applies away from the light cone.

At rest \(P=(\omega,\mathbf0)\), stress conservation sets \(T_{0a}=0\). A massless, minimally coupled scalar obeys \(Q=T-\gamma^{-1}\mathrm{tr}(\gamma T)/2\). On the six-dimensional basis \(xx,yy,zz,\sqrt2xy,\sqrt2xz,\sqrt2yz\), the combined map from the spatial stress to the positive spatial optical strain is

\[
 \begin{pmatrix}
 -3/2&1/2&1/2&0&0&0\\
 1/2&1/2&-1/2&0&0&0\\
 1/2&-1/2&1/2&0&0&0\\
 0&0&0&-1&0&0\\0&0&0&0&-1&0\\0&0&0&0&0&1
 \end{pmatrix}.
\]

The gauge part has rank three, the direct term rank four and the combined map rank six. Rotating the shear from \(xy\) to \(yz\) reverses its susceptibility. No scalar coefficient can change their relative sign. A trace-reversed Lorentz-invariant response would give the same traceless susceptibility in both orientations and an overall \(1/\omega^2\).

## Normalizable, equal-energy pulses

The solver uses the smooth stress-prepared packet quadrature from the previous investigation, with the normal field mass set to zero. These are new states in the leading fluctuation theory of this brane. In noncommutativity units the frequency scale is \(u=1/32\), the band centers are \(2.6u,3.2u,3.6u\), both frequency and spatial-momentum half-widths are \(0.24u\), and the matched mean excitation energy is \(10^{-4}u\). Ten source tensors include six independent rotations, pure shears, a trace and a mixed source. The two phases \(\pi/6,5\pi/6\) have equal total energy and equal unweighted half-horizon flux, with opposite interference in the first affine moment. The calculation integrates the full transverse plane of the same normalized wave function for six screen normals.

The detector launches \(\chi\) at rest and along both signs of two transverse directions, with \(M=0.05\) and moving momentum \(0.36\). Its two driven frequency sidebands differentiate the full densitized wave equation, including the mass density. Averaging the sidebands removes terms odd in \(P\); the two launch signs remove mixed clock–spatial contributions. Subtracting the clock reading isolates the transverse spacings. This directly computes a tree-level interferometric area from the wave operator. Integration of the local metric area gives an independent implementation check. Both routes use the same microscopic matrix response.

For a pure \(yz\) source and the \((y+z)/\sqrt2\) aperture, use \(c=-2\pi\int_0^\infty v\,\delta T_{kk}\,dv\,d^2y\) as a reference. At leading order the canonically normalized massless fluctuation has the ordinary scalar wedge boost. The full interacting matrix theory has no independently computed regional modular generator or vacuum entropy density here.

| Band center in units of \(u\) | Reference \(c\), first phase | Optical area change, first phase | \(c/\delta A\) |
|---:|---:|---:|---:|
| 2.6 | \(+0.00214309\) | \(-1.12736\times10^{-6}\) | \(-1900.98\) |
| 3.2 | \(+0.00193148\) | \(-1.53839\times10^{-6}\) | \(-1255.52\) |
| 3.6 | \(+0.00182091\) | \(-1.83523\times10^{-6}\) | \(-992.20\) |

All phase-odd readings reverse for the second phase. The quotients are diagnostics. No entropy density entered the optical calculation. Even an arbitrary constant fails the frequency comparison in this one channel. At the middle band, jointly rotating source and detector from \(yz\) to \(xz\) leaves \(c=+0.00193148\) while changing the area from \(-1.53839\times10^{-6}\) to \(+1.54112\times10^{-6}\). This same-frequency failure also holds independently of the normalization. [Source](brane.py) · [360 packet readouts and shell matrices](brane.json)

## Other IKKT candidates

The older workspace verifier checks that a four-coordinate ansatz satisfies \(\Box X^\mu=3r^2X^\mu\). The undeformed bosonic matrix equations require \(\Box X^\mu=0\). Extra matrices or a deformation are needed to cancel this nonzero residual. Suite I3 assigns the same regulator moment to input spin coefficients whose generalized entropy and action combinations agree algebraically. Suite I5 supplies the radial metric response \(2G\delta m/R\). The resulting identities are conditional checks of a continuum effective description. They do not measure a matrix-vacuum entropy density and an independent optical susceptibility. [Workspace verifier](../../../microscopic-models/lorentzian-ikkt/code/verify_ikkt_and_induced_G.py)

A stronger published candidate has an expanding quantum spacetime and fuzzy internal dimensions stabilized by a large internal angular momentum. A native one-loop term is available on appropriate compactified backgrounds. The resulting response retains contributions from the classical matrix action and extra geometrical modes. The stationary vacuum, regional information, and common aperture response requested here require additional calculations. The bilocal construction on a Lorentz-invariant background reaches a gravitational low-energy description with assumptions on unitarity constraints and a gap to higher-spin modes. Neither result supplies a six-stress vacuum entropy calibration. [Compactified backgrounds](https://arxiv.org/abs/2509.24753) · [Induced matrix action](https://arxiv.org/abs/2303.08012) · [Full one-loop equations and modes](https://arxiv.org/html/2601.08031v2) · [Bilocal matrix theory, Sections 7–10](https://arxiv.org/html/2509.06646v2)

Run \(\texttt{python investigations/numerical-experiments/collective-vacuum/matrix/brane.py}\) from the workspace root. The only shared numerical dependency is the previous package's scalar packet quadrature. The solver reads no archived numerical results.
