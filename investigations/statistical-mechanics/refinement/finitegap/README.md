# Neutral energy and the native spatial rod at finite latch gap

A neutral change in energy moves a remote spatial rod already at the first finite-gap order of the native docking model. In infinite space the static rod and energy responses to a smooth, separated source have the same leading spatial dependence. Their ratio is \(+0.0208906\) in the original energy units. An unscreened curvature response would require this ratio to grow as \(1/k^2\). The result is a coefficient of an expansion about weak hopping. The thermodynamic ground state at fixed hopping and the possibility of another phase remain open.

## Microscopic experiment

The microscopic parameters, closed-port spatial readout \(a\), clock latch \(b\), and local hopping gain are those of the [native partition experiment](../../native-partition/README.md). Within the exchange-symmetric (bright) sector,

\[
 H_m^0=.35a+.55b-.4X_a-.3X_b +m(1+.3b)(.70+.4a),\qquad
 G=(1+.3b)(1+.4a).
\]

Here \(m\) is the conserved fermion occupation. A sign \(u_{ij}=\pm1\) with plaquette product minus one multiplies each hopping term \(-t(c_i^\dagger c_j+\mathrm{h.c.})(G_i+G_j)/2\). Write \(g_m\) and \(|m,r\rangle\) for the latch ground vector and eigenvectors in occupation sector \(m\), with \(d_{mr}=E_{mr}-E_{m0}\). The neutral energy readout assigns half a hopping bond to each end and includes the onsite energy relative to the half-filling charge threshold. The source multiplies this *entire* local energy by \(1+s f_i\). Thus a uniform source rescales the Hamiltonian on the fixed-charge space and cannot change its ground state. Energy and rods are read with their original operators. For static response we use \(\chi_{AB}=2\operatorname{Re}\sum_{n>0}A_{0n}B_{n0}/(E_n-E_0)\). A positive source in the Hamiltonian gives \(\delta A=-s\chi_{AB}\).

The source probes the local conserved energy, including latch onsite energies and charge subtraction. A matter-only drive can exchange energy with the latches and defines another observable. Even for the conserved energy, a lattice divergence added to its density preserves the total while changing an inhomogeneous source. A term proportional to the lattice Laplacian of the charge density would change the \(D\) term below, including its contribution to the remote ratio. The specified endpoint allocation therefore belongs to this prediction.

The dimensionless hopping matrix element \(J=1.08742679\) differs from the measured logarithmic spatial gain \(j\). The rod obeys \(\delta j=-\delta\langle a\rangle/[2-(p_0+p_1)/2]\) at the reference order, where \(p_m=\langle g_m|a|g_m\rangle\). We keep the same gain calibration for all sources. The coupled bright latch gap is \(0.81394103\). Dark sectors are conserved by the Hamiltonian and these probes. All calculations select the native bright vacuum and hold the flux fixed. The exact ring computation retains every excitation in its fixed-number, bright/docked sector. Dark sectors are neither excited by these sources nor included in a trace.

## Which finite-gap terms survive

Define the two-end matrix element for a \(10\rightarrow01\) hop by

\[
 v_{rs}=\tfrac12\big[
 \langle0,r|G|g_1\rangle\langle1,s|g_0\rangle+
 \langle0,r|g_1\rangle\langle1,s|G|g_0\rangle\big].
\]

Then \(J=v_{00}\). Virtual hops returning along the same bond give \(\sum' v_{rs}^2/(d_{0r}+d_{1s})=0.11708872\); the prime excludes \(r=s=0\). A path through a previously empty central site has amplitude \(A_0=\sum_{s>0}v_{0s}^2/d_{1s}=0.09724937\). The corresponding occupied-site path has \(A_1=\sum_{r>0}v_{r0}^2/d_{0r}=0.01870133\). Exchanging the two fermions reverses the latter path amplitude, giving the factor \(A_0(1-m_j)-A_1m_j\) on a two-bond hop through \(j\). Writing \(h_{ij}=-u_{ij}\) for neighbors, its particle–hole-odd part is the one-body operator \(-t^2 C(h^2-zI)\) with \(C=(A_0-A_1)/2=0.03927402\) and coordination \(z\). The remaining terms at this order are particle–hole even. They can renormalize energy correlations at subleading order but give zero leading mixed number–energy response by symmetry.

At a Dirac node the odd term shifts the half-filling threshold from \(\mu_0=E_{10}-E_{00}=0.81803941\) to \(\mu_0+zCt^2+O(t^3)\). This fixes the charge subtraction independently of the rod. In a nonuniform energy source the central intermediate energy denominator is multiplied by \(1+s f_j\), canceling the central \(f_j\) in the product of the two bond amplitudes. The surviving two-hop source has the average of the two outer \(f\)'s. The return hop on a single bond has an additional energy gradient. Its odd part is \(-t^2 D\sum_i(-\Delta_{\rm lat} f)_i m_i\) with

\[
 D=-\sum_{rs}'\frac{v_{rs}^2(d_{0r}-d_{1s})}{2(d_{0r}+d_{1s})^2}
 =0.03934402 .
\]

Finally a uniform detuning \(u a\) gives \(\partial_u\log J=-2L_a/J=-0.05626132\), where

\[
 L_a=\sum_{r>0}\frac{\langle0,r|a|g_0\rangle v_{r0}}{d_{0r}}
 +\sum_{s>0}\frac{\langle1,s|a|g_1\rangle v_{0s}}{d_{1s}}=0.03059003 .
\]

The two hopping endpoints have equal detuning derivatives at the homogeneous reference. Thus to this order the effective readout is \(p_0+\Delta p\,m_i+(\partial_u\log J)e_i^{(1)}\) with \(\Delta p=p_1-p_0=-0.14442794\) and \(e_i^{(1)}\) the first-order bond energy. These formulas follow from second-order degenerate perturbation theory in each finite box. The [Schrieffer–Wolff expansion](https://arxiv.org/abs/1105.0675) provides a general treatment. The coefficients here are evaluated for this specific latch.

## Separating physical propagation from local source responses

Use twist angles \(\pi\) in all three directions, a conserved half-filled sea and cubic lattice spacing one. Let \(d(p)=(\cos p_x,\cos p_y,\cos p_z)\), \(x=2|d(p)|,\ y=2|d(p+q)|,\ w=(1-\hat d(p)\cdot\hat d(p+q))/2\), and \(K=4\sum_i\sin^2(q_i/2)\). Angular brackets below denote the normalized full-zone sum. Define

\[
 N(q)=\left\langle \frac{w}{x+y}\right\rangle,\qquad
 E(q)=\left\langle\frac{w(y-x)^2}{4(x+y)}\right\rangle,\qquad
 U(q)=\left\langle\frac{wxy}{x+y}\right\rangle .
\]

The nearest-neighbor correlator with its flux sign is \(b_1=\langle|d|\rangle/6\). The leading energy response is \(tJ E(q)\). The mixed response through its first nonzero order is

\[
 \chi_{ae}=t\,b_1 L_a K+tJ(\partial_u\log J)E
 -\frac{t\,\Delta p}{J}\,[C U+D K N]+O_q(t^2).
\]

The first term comes from transitions into the gapped latch sectors. The term in \(U\) is the particle–hole asymmetry of the two-hop band *and* of its neutral energy vertex and energy denominator. In particular the opposite-band ratio \((e_++e_-)/[2(e_+-e_-)]\) for \(e_\pm/(tJ)=\pm x-(Ct/J)x^2\), evaluated at the two external momenta, has its first asymmetric term \(-(Ct/J)xy/(x+y)\). The \(D\) term is the asymmetric local-energy allocation above. The notation \(O_q\) holds box and external momentum fixed.

An exact finite-box identity is \(U+E=\langle w(x+y)\rangle/4=b_1K/2\). The first equality is algebraic. For the second, periodic shifts and inversion reduce the expression to a sum over \(d_i(p)d_i(p+q)/|d(p)|\). Reflection removes the sine term and cubic symmetry gives the same \(\langle d_i^2/|d|\rangle=\langle|d|\rangle/3\) in each direction. Thus the analytic \(K\) term in \(\chi_{ae}\) couples sites at most one bond apart. It vanishes for the separated-source measurement exactly.

At a smooth small momentum transfer each Dirac valley has velocity two in bandwidth units. In the annulus \(q\ll |p-p_\star|\ll1\), \(w\simeq q^2(1-\cos^2\theta)/(4|p-p_\star|^2)\). The \(q^4\log(1/q)\) coefficient of \(K N\) divided by that of \(E\) equals \(4\langle1-\cos^2\theta\rangle/[2^2\langle(1-\cos^2\theta)\cos^2\theta\rangle]=5\). Polynomial parts of these functions give local derivatives. The nonanalytic response has a \(1/r^7\) tail in three spatial dimensions. Intervalley oscillations require separate treatment for lattice-sharp probes.

The ratio of the smooth, separated leading tails follows without any fitted subtraction or amplitude,

\[
 \frac{\delta\langle a\rangle}{\delta e}=
 \partial_u\log J+\frac{\Delta p}{J^2}(C-5D)=-0.03703115,\qquad
 \frac{\delta j}{\delta e}=+0.02089059.
\]

These are ratios of the first nonzero hopping coefficients, evaluated in infinite space. In the strict projected operator algebra the neutral rod response is zero. The finite-gap rod signal calculated here is \(O(t)\) for a fixed dimensionless energy source and vanishes when the excitation energies of the latches are scaled to infinity. A finite rod/energy ratio produces a curvature/energy ratio suppressed by \(k^2\).

## Numerical checks

We summed the band matrix elements for every longitudinal Fourier component of a smooth compact source slab and read the response with a second compact slab. Both have radius \(R\), their centers are \(3R\) apart, and the readout is normalized to unit weight. Here the entries are coefficients from cubic band sums, not full many-body diagonalizations at these volumes.

| Period | Radius | \(\delta j/\delta e\) | Separated \(KN/E\) |
|---:|---:|---:|---:|
| 64 | 4 | 0.0205360 | 5.1308 |
| 128 | 8 | 0.0209598 | 4.9745 |
| 192 | 12 | 0.0210812 | 4.9297 |
| 256 | 16 | 0.0210968 | 4.9239 |
| 192 | 8 | 0.0207908 | 5.0368 |
| 256 | 8 | 0.0207566 | 5.0494 |
| 256 | 12 | 0.0209422 | 4.9810 |

Fixed aspect ratio retains periodic-image and transverse finite-size effects. The extra fixed-radius rows separate this dependence from lattice smoothing. The identity for \(U+E\) held to \(2\times10^{-16}\); the local \(K\) contact vanished at the receiver to roundoff.

For comparison, in Fourier space the *actual upper-sector energy response* at order \(t^2\) can overwhelm the first-order Dirac energy term. Its matrix element for an intermediate \(r,s\) is proportional to \(v_{rs}\big[\tfrac12(f_i+f_j)-(f_i d_{0r}+f_jd_{1s})/(d_{0r}+d_{1s})\big]\). Thus it vanishes for a uniform rescaling. Wick contraction in the half-filled sea gives

\[
 \chi_{ee}^{\rm upper}=t^2\left[
 \frac{A_0+A_1}{2}(K/2+b_1^2K^2)
 +2D_2 K(1/2+2b_1^2)\right]+O_q(t^3),
\]

where \(D_2=\sum_{r,s>0}v_{rs}^2(d_{0r}-d_{1s})^2/[4(d_{0r}+d_{1s})^3]=5.28815\,10^{-6}\). Single excited endpoints on neighboring bonds interfere through their shared site. Two excited endpoints fix the bond. At \(t=.001,\ q_x=2\pi/L\), the ratio of this contribution to \(tJE\) is \(0.11159,\ 0.32283,\ 1.01336\) at \(L=32,64,128\). These are separate terms in an expansion. Other low-band \(O(t^2)\) terms also enter the full energy denominator. A quotient of the mixed small-\(q\) Fourier response by the projected energy response alone can give a spurious pole.

We independently diagonalized the full half-filled four-site flux ring in its 1,536-dimensional bright sector, including all latch excitations. The ring uses the same charge subtraction prescription \(\mu_0+2Ct^2\) and permits \(q=\pi/2,\pi\). Its band has \(|h|=\sqrt{2}\), so its leading projected energy vertex vanishes. At \(q=\pi/2\) the following ratios compare the native Lehmann sums with independent perturbative coefficients.

| \(t\) | Upper energy / prediction | Upper mixed / prediction | Lower mixed / prediction |
|---:|---:|---:|---:|
| .001 | .99185 | 1.01087 | .99994 |
| .0125 | .90521 | 1.12805 | 1.00170 |
| .05 | .69404 | 1.42843 | 1.04025 |

The six states adiabatically connected to the latch-vacuum manifold stay separated in all five ring runs. The discrepancies at the largest hopping measure higher-order effects. Ring data alone cannot settle a three-dimensional phase.

## Actual same-region vacuum sewing

We diagonalized the same finite-hopping ring and evaluated the full spatial interval entropies from Schmidt spectra. We compared them to the matter marginal on the same interval after the fixed onsite controlled decoder that maps \(|g_1\rangle\) to \(|g_0\rangle\) by a Householder reflection in the occupied sector. This fixes the decoder on virtual excited states as well. Only the vacuum action is uniquely determined by the strict projected encoding. With the two-site interval and the native \(q=\pi/2\) energy source,

| \(t\) | \(S_{\rm full}-S_{\rm decoded\,matter}\), nats | \(\operatorname{Tr}\rho_{\rm full}^2/\operatorname{Tr}\rho_{\rm decoded\,matter}^2\) | Source slope of the difference |
|---:|---:|---:|---:|
| .001 | \(-3.83348\,10^{-8}\) | 1.0000000400 | \(1.43\,10^{-8}\) |
| .0125 | \(-7.25850\,10^{-6}\) | 1.0000064771 | \(2.43796\,10^{-6}\) |
| .05 | \(-1.44389\,10^{-4}\) | 1.0001142573 | \(4.89947\,10^{-5}\) |

The entropy difference is a quantum conditional entropy and may be negative. The state derivative uses the exact Lehmann ground-state tangent; the entropy derivative uses a symmetric normalized tangent step of \(2\times10^{-4}\). These are actual regional sewings of the chosen native vacuum. An optimization over global completions with an energy record, or a cubic ball's fixed-volume response, is a different experiment. No equality of the measured swap ratio to a geometric susceptibility follows.

## Reproduction and boundary of the result

Run `python -B investigations/statistical-mechanics/refinement/finitegap/finitegap.py --write` from the project root. The [solver](finitegap.py) uses NumPy, SciPy and threadpoolctl, and writes the [full data](finitegap.json), including both wavevectors, all intervals and all fixed-size controls. It selects one flux and latch sector and performs no fit. The calculations do not bound higher orders uniformly in volume. Establishing or excluding an unscreened phase at a fixed positive \(t/\Delta\) in the thermodynamic limit, a common ordinary/replica Ward identity, and the proposed curvature normalization would require additional evidence.
