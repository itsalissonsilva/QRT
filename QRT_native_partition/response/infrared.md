# Exterior energy response in the half-filled docking band

In the controlled projected sector of the common Hamiltonian, the static ground-state response to an energy source outside a ball survives the infrared limit. Its absolute normalization can be predicted independently from the number and speed of the Dirac fermions. The measurement below uses the native energy observable. The direct calculation of the regional modular logarithm at smaller radii is a separate comparison. [Projected Hamiltonian and regional calculation](dirac.py)

## Prediction without a measured amplitude

Set the dressed hopping \(tJ=1\) and \(\hbar=1\), use the pure uncharged half-filled ground state, and hold the calibrated reference metric fixed. A four-site magnetic unit cell can be chosen with periods \(2,2,1\). The single-particle dispersion has squared energy \(4(\cos^2 k_x+\cos^2 k_y+\cos^2 k_z)\). At fixed magnetic momentum there are two positive and two negative branches away from zero. The reduced Brillouin zone has one zero in each of \(k_x,k_y\) modulo \(\pi\), and two distinct choices of \(k_z=\pm\pi/2\). This counts two four-component Dirac fields with velocity \(v=2\). In the stress-tensor convention \(\langle T_{\mu\nu}(x)T_{\rho\sigma}(0)\rangle=C_T{\cal I}_{\mu\nu,\rho\sigma}(x)/|x|^8\), a single four-component complex Dirac field contributes \(2/\pi^4\). Hence \(C_T=4/\pi^4\) is fixed before measuring the response. [Stress-tensor normalization](https://arxiv.org/abs/hep-th/9307010)

Add \(+s\sum_y f(y)e_y\) with \(f\geq0\) smooth and compactly supported beyond the ball and its collar. The source and readout use the same native symmetric energy, \(e_y=d\Gamma(\{|y\rangle\langle y|,h\}/2)\). The Euclidean zero-frequency response has a minus sign for this choice of source. With \(z=v\tau\) the separated stress integral contains
\[
 \int_{\mathbb R}\frac{[1-2z^2/(r^2+z^2)]^2-1/4}{(r^2+z^2)^4}\,dz
 =\frac{\pi}{8r^7}.
\]
The physical energy response therefore has kernel \(-v\pi C_T/(8r^7)\). Multiplying by the vacuum ball modular weight \(2\pi w_B/v\) cancels the measured speed. Writing \(d=|y-c_B|\), direct radial integration of the kernel over the ball gives the prediction
\[
 M_B^{\rm cont}
 =-\frac{\pi^3 C_T R^4}{15}
    \int_{\rm source}\frac{f(y)\,d^3 y}{d(d^2-R^2)^3}.
\]
There is no coincident contact term. A homothetic increase of all radii, widths and separations leaves this absolute dimensionless number unchanged. For this continuum Dirac vacuum it is the actual reference modular expectation derivative. [Conformal ball modular generator](https://arxiv.org/abs/1102.0440)

## Measured lattice observable

The calculation forms the actual zero-temperature derivative of the occupied band projector. Its Laplace integral contains the denominator \((E_{\rm positive}-E_{\rm negative})^{-1}\). At the origin, the kernel of a function of \(|h|\) has support only on even-even-even displacements, since \(|h|\) has period \(\pi\) in each momentum. A single application of \(h\) adds the three single-odd parity classes. This permits a half-grid Fourier transform with the same antiperiodic twists as the full magnetic Hamiltonian. Translation of the gauge-invariant energy kernel is valid throughout the torus, including changes of magnetic cell. The independently implemented compact calculation gives \(-0.01195390603233647\) for the finite \(L=8\) point-source audit, against \(-0.01195390603233637\) from the full projector code. The uniform energy source has zero kernel sum to numerical precision, as it simply rescales the Hamiltonian.

The source profile is \(f(y)=\exp[-u^2/(1-u^2)]\) for \(u=|y-y_0|/\sigma<1\), and zero elsewhere. The two source centers in units of the common scale \(S\) are \((2.35,0.14,0.08)\) and \((1.55,1.86,-0.32)\), with widths \(0.62S\) and \(0.67S\). Three overlapping balls have centers \((0,0,0),(0.22,0.32,-0.14),(-0.22,-0.18,0.16)\) in the same units and radii \(S,0.90S,1.12S\). Both sources are strictly outside all balls in each experiment. On the lattice the measured quantity is \(\pi\sum_{x\in B}w_B(x)\partial_s\langle e_x\rangle\), using the unperturbed readout and direct convolution with the actual sampled source. The continuum comparison integrates the supplied continuous bump, without matching the discrete source strength by hand. [Implementation](infrared.py) · [Raw kernels integrated on the balls](infrared.json)

For the first source the three unfit continuum predictions are \(-1.42481\,10^{-4},-1.84196\,10^{-4},-1.12775\,10^{-4}\). At \(L=96,S=8\) the corresponding measured slopes were \(-1.55045\,10^{-4},-2.02773\,10^{-4},-1.20402\,10^{-4}\). The ratios for the first source at \(L/S=12\) illustrate the finite lattice error:

| \(S\) | Ball 1 | Ball 2 | Ball 3 |
|---:|---:|---:|---:|
| 4 | 1.5933 | 1.5541 | 1.4333 |
| 6 | 1.1681 | 1.1843 | 1.1091 |
| 8 | 1.0882 | 1.1009 | 1.0676 |
| 10 | 1.0526 | 1.0587 | 1.0459 |
| 12 | 1.0391 | 1.0428 | 1.0353 |

The rotated source gives ratios \(0.9864,0.9786,0.9914\) at \(S=8\) and \(0.9964,0.9892,1.0012\) on the largest \(L=144,S=12\) lattice. Increasing the temporal quadrature from 32 to 44 nodes in the \(S=6,L=72\) control changes the first-source slopes by less than \(1.1\,10^{-13}\). Increasing \(L/S\) from 12 to 16 at fixed \(S=6\) shifts the respective ratios by 0.0038, 0.0021 and 0.0066. The signed response persists for both profiles and all three regions. The continuum prediction depends on source orientation and distance, so these ratios are comparisons with six different absolute predictions.

## Which limit is tested

At fixed twists and nonzero gap the finite-lattice point kernel is exact up to the stated temporal quadrature. A smooth source suppresses transfer between inequivalent valleys as its spatial scale grows. The single-valley dispersion has leading nonlinear correction cubic in the momentum deviation, giving corrections of relative order \(S^{-2}\) in its long-wavelength expansion. The symmetric energy vertex has the same derivative accuracy. The quadratically weighted ball vanishes at the boundary; a one-lattice-spacing boundary layer in a centered-cell sum contributes at order \(S^{-2}\) for a smooth induced density. These scaling estimates concern fixed shape with a positive fractional source separation. They supply no rigorous error bar on the coarsest absolute measurements. The infinite-space comparison requires the ratio \(S/L\) also tend to zero; at fixed \(L/S\) a residual torus response survives. The size and quadrature controls isolate these effects.

Particle-hole symmetry fixes each projected local occupation to \(1/2\) even with this bipartite hopping source. The pooled rod response and the fixed-volume spectral-area response accordingly vanish to this projection order. This leaves a nonzero continuum defect of the ordinary-source relation on all six comparisons. The large-ball calculation measures the energy-lapse integral. Equality with the logarithm of the actual regional density matrix is exact in the continuum conformal vacuum and tested separately on smaller finite balls. Projection to the common low-energy band precedes the long-wavelength and infinite-volume limits; finite-gap virtual changes of eliminated frames have not been included in the large-ball kernel.
