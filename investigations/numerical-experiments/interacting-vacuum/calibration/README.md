# Vacuum calibration of the planar entropy density

The calibration uses the vacuum pole mass of the light scalar as a length standard. Set the proper separation of two parallel half-spaces to one light-field Compton wavelength, \(\epsilon=1/m\). With natural logarithms, define

\[
\eta_\epsilon=\lim_{A\to\infty}\frac{I_{\rm vac}(x<-\epsilon/2:x>\epsilon/2)}{2A}.
\]

The factor of two is the split-entropy convention adopted before the optical comparison. At positive separation, this mutual information has a continuum limit. The choice of separation and of operational entropy both affect the answer. Identifying it with the entropy coefficient in the gravitational equation is the hypothesis being tested. A sharp-cut half-space entropy by itself is ultraviolet divergent.

## Same-vacuum perturbation expansion

The three real fields have vacuum pole masses \(1,24,512\) in units of \(m\). Denote the cubic derivative coupling by \(d\). Changing the sign of the mediator field takes \(d\to-d\) and preserves the regional algebras. The vacuum split entropy is even in \(d\). Holding the pole masses fixed gives \(\eta=\eta^{(0)}+O(d^2)\) in perturbation theory. The first matter-dependent optical area occurs at order \(d^2\). Consequently \(\eta^{(0)}\delta A^{(2)}\) is the full order-\(d^2\) term of the product. This calculation leaves the order-\(d^2\) correction to the interacting vacuum entropy and higher-order propagation corrections undetermined. It supplies a calibration for the order of the optical calculation.

## Computation and convergence

For a free real field of mass \(\mu\) the transverse Fourier transform gives independent one-dimensional modes of mass \(\sqrt{\mu^2+p_\perp^2}\). Set \(t=\epsilon\sqrt{\mu^2+p_\perp^2}\). Purity of the vacuum gives \(I_{1D}=2S_{\rm half}-S_{\rm interval}\). Thus

\[
\eta^{(0)}_{\epsilon,\mu}=\frac{1}{4\pi\epsilon^2}\int_{\mu\epsilon}^\infty t I_{1D}(t)\,dt .
\]

We discretize only the longitudinal direction. The covariance of an interval of \(N\) oscillators follows from the Fourier kernels \(1/(2\omega)\) and \(\omega/2\), with \(\omega^2=(t/N)^2+4\sin^2(k/2)\). The symplectic eigenvalues give its von Neumann entropy. The half-chain entropy follows independently from the known oscillator spectrum with single-particle levels \((2j+1)\pi K(1-k^2)/K(k^2)\), where \(K\) takes the elliptic parameter and \(k=[2/(\sqrt{4+(t/N)^2}+t/N)]^2\). [Half-chain spectrum](https://arxiv.org/abs/cond-mat/9906224)

| Longitudinal cells per collar | Light-field density in units of \(m^2\) |
| ---: | ---: |
| 16 | 0.000715583648 |
| 32 | 0.000713868484 |
| 64 | 0.000713438503 |
| 128 | 0.000713331040 |
| 256 | 0.000713304180 |

The last two successive quadratic extrapolations give 0.000713295219 and 0.000713295227. At 128 cells, raising the order of the transverse quadrature from eight to twelve changes the result by \(4.7\times10^{-14}\,m^2\). Moving the join with the large-distance asymptotic from \(t=8\) to \(t=7\) changes it by \(2.1\times10^{-11}\,m^2\). These differences are numerical convergence checks.

The large-\(t\) scalar result \(-t I'_{1D}(t)\sim tK_1(2t)/4\) gives \(I_{1D}(t)\sim K_0(2t)/8\). Its contribution from \(t_0\) to infinity is \(t_0 K_1(2t_0)/(64\pi\epsilon^2)\). At \(t=8\) the direct 128-cell mutual information agrees with this leading pointwise asymptotic to about 0.3%. The leading tail estimates for the fields with masses 24 and 512 are \(3.10\times10^{-23}\,m^2\) and \(10^{-445.72}\,m^2\). These are asymptotic estimates. There is also an exact tail-independent check at this perturbative order. Positivity of \(I_{1D}\) and the ordering of the three lower integration limits place the total between one and three times the light-field density. [Scalar entropic function and dimensional reduction, Eqs. 88 and 98–100](https://arxiv.org/abs/cond-mat/0511014)

For the optical test the common input for every frequency, stress preparation and ray is **\(\eta^{(0)}=0.00071330\,m^2\)**. Run `python investigations/numerical-experiments/interacting-vacuum/calibration/vacuum_collar.py` from the workspace root to reproduce `vacuum_collar.json`. The script reads only field masses and vacuum covariance kernels.

## Independent modular charge on a spacelike slice

For the right wedge with inward unit spatial normal \(n\), the vacuum boost generator at \(t=0\) gives the response through \(2\pi\int_{n\cdot x>0}(n\cdot x)\,\delta T_{00}(0,x)\,d^3x\). We use the minimal scalar stress and the leading vacuum-to-two-particle transition in the interacting expansion. The identification of modular flow with a boost uses Lorentz covariance, vacuum spectrum and locality. [Bisognano and Wichmann, *On the duality condition for a Hermitian scalar field*](https://denebola.if.usp.br/~jbarata/leituras-recomendadas/BisognanoWichmann-01-DualityConditionHermitianScalarField_985_1_online.pdf)

The spacelike solver reconstructs the pair matrix elements of \(T_{00}\) and the source \(B^{ij}T_{ij}\) from the two constituent momenta. Its common inputs with the null solver are the physical packet envelope, ket normalization and quadrature nodes. Integrating over the transverse plane leaves a signed total pair momentum \(q\) along \(n\). The transition energy density has the explicit factor

\[
M_{00}=-\frac{q^2}{2}\left(1-\frac{4r^2z^2}{\omega^2}\right),\qquad r^2=\omega^2/4-m^2,
\]

where \(\omega\) is the invariant pair mass and \(z\) the rest-frame direction cosine of the relative momentum. The regulated spacelike integral \(\int_0^\infty x e^{(iq-0^+)x}dx\) consequently contributes \(-M_{00}/q^2\) with a regular limit at zero. For a separate real-space check we Fourier transform \(M_{00}\) to obtain the half-space energy density, then integrate it with the weight \(x\) and a smooth large-distance cutoff.

`boost.py` compares the spacelike charge against the entire transverse-plane null moment for every source, ray and phase. The archived charges are derivatives at zero preparation amplitude. For the normalized vacuum-plus-pair preparation with amplitude \(a\), half the difference between the two finite-amplitude phase readings is \(a/(1+a^2)\) times half the difference of their slopes. The diagonal pair contributions cancel in that difference. `boost.json` includes both the slopes and this finite-amplitude observable for the axial test. Run `python investigations/numerical-experiments/interacting-vacuum/calibration/boost.py` after generating `pulses/packets.json`.
