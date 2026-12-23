# A relative boost made from two banks of quantum hopping bonds

A pulse applied on only one side of an interface changes the Lorentz frame seen by a long-wavelength particle on that bank. An interference measurement across the interface detects the relative rapidity even in the vacuum. The signed sum of the two independently constructed pulse generators fixes the vacuum in a family of hopping ensembles. This yields an actual first-order interior–exterior charge balance. In the massless chain, the angular continuation of the same physical exterior pulse also predicts the response of a sewn vacuum to a physical energy source. These results identify the exterior frame operation and the statistical coefficient. Its generator has support throughout the exterior. A separate optimal-localization experiment quantifies how much of the charge a boundary collar can measure.

## 1. Physical pulses on a finite circle

Let a fermion hop between adjacent exchange ports with amplitude \(-t\), lattice spacing one and \(\hbar=1\). Place \(N\) sites at \(j+1/2\) on a ring, give the closing bond an antiperiodic sign and fill the negative energies. For \(N\) divisible by four there is a unique half-filled sea with one-body energies \(-2t\cos p\) and \(p=2\pi(m+1/2)/N\). The slopes of the two Fermi points, or elapsed-time packet flights, give \(v=2t\). The laboratory can clock an individual bond forward, or reverse its phase for a signed pulse. Its one-particle local energy \(h_j\) is the hopping term centered at bond \(j\). This pulse access is an operational assumption. It applies no new constraint to the states.

Mark two cuts at bonds \(0,r\), and use the following pulse schedule on the two banks:
\[
 w_r(x)=\frac{N}{\pi}\frac{\sin(\pi x/N)\sin[\pi(r-x)/N]}{\sin(\pi r/N)},\quad
 B_R=\sum_{0<j<r}w_r(j)h_j/v,\quad
 B_L=-\sum_{r<j<N}w_r(j)h_j/v .
\]
The circle profile was chosen to test the conformal interval. It can also be identified within the space of smooth homogeneous vacuum-preserving bond ramps: the constant and first Fourier harmonics preserve the sea, and within their three-dimensional real span the two zeros and unit slope at the first zero uniquely fix this profile. Algebra alone does not force nature to drive a specified bond ramp. The slope at a seam fixes the normalization before any statistical measurement. Since \(w_r'(0)=+1\) and \(w_r'(r)=-1\), a native wavepacket near either seam measures a unit-magnitude Rindler gradient. On the exterior the signed operation in the global increasing-time orientation is
\[
 U_\partial(\vartheta)=e^{+i\vartheta d\Gamma(B_L)},\qquad
 J_\partial=-\hbar d\Gamma(B_L)
\]
when \(B_L\) is in the dimensionless units above. \(d\Gamma\) denotes the number-preserving second quantization. \(J_{\rm in}=\hbar d\Gamma(B_R)\) in the same clock units. Pulsing only the exterior holds the interior probe frame fixed. Coherently conditioning the pulse on an ancilla compares its phase with a laboratory reference. In particular its derivative measures the expectation of the calibrated generator including its sign. Additive state-independent phase zeros drop from all variations.

For \(r=N/2\), let \(y>0\) measure exterior distance from the marked seam and \(u=\log\tan(\pi y/N)\). Then \(du/dy=1/|w|\). An outward chiral packet sees \(du/d\vartheta=-1\) under the oriented exterior operation. A pulse of \(+0.38\) gave the following results from exponentiating the actual hopping on the exterior. A separate uniform-time current measurement gives the packet speed. The algebra at a fixed seam is unchanged during the pulse, so this procedure measures relative frame evolution and does not move the membership of the entangling cut.

| Sites | Outward speed | Measured change in \(u\) | Imaginary coherence across seam after pulse |
|---:|---:|---:|---:|
| 128 | 0.957990 | −0.359313 | 0.020001 |
| 256 | 0.989324 | −0.374643 | 0.019993 |
| 512 | 0.997320 | −0.378648 | 0.019991 |
| 1024 | 0.999329 | −0.379661 | 0.019991 |

The exterior coherence with the first interior site was measured at the second site outside. It was zero to roundoff before the pulse. The change in the entire exterior covariance had Frobenius norm below \(2.5\,10^{-12}\); the interior covariance was fixed. Comparing the two banks accordingly distinguishes a relative boost, while a local observer in the vacuum of just one bank sees a stationary marginal. In ordinary elapsed-time evolution, a narrow packet advances by an additive distance \(v\,dt\) independent of its distance from the seam. The ramp transports it by \(dy\simeq-|w(y)|d\vartheta\), a different clock experiment. The [earlier half-line work](../../../emergent-geometry/lorentzian-reconstruction/docs/boost.md) establishes independent counterpropagating packet clocks and applies the exact lattice modular identity to a single bank.

## 2. Why the physical charges compensate

The one-body difference \(B_R-B_L=\sum_j w_r(j)h_j/v\) has only its constant and first Fourier harmonics. The constant piece commutes with the full Hamiltonian. Each first harmonic transfers momentum by \(2\pi/N\); its hopping vertex contains \(\cos[(p+p')/2]\). The only transfers that could cross the occupied–empty boundary then have midpoint exactly at a Fermi point, where this cosine vanishes. Consequently for the vacuum covariance \(P\),
\[
 [B_R-B_L,P]=0,\qquad
 d\Gamma(B_R-B_L)|\Omega\rangle=b_\Omega|\Omega\rangle .
\]
The number \(b_\Omega\) can be nonzero for unequal banks. Differentiating any normalized pure preparation through that eigenstate gives
\[
 \delta\langle J_{\rm in}+J_\partial\rangle=0 .
\]
This derivation uses the independently pulsed physical Hamiltonians, the dispersion, and occupation selected by ground-state energy. No modular operator was involved. A unique reference, operators kept fixed, a specified energy filling, and a differentiable pure state tangent are essential. For an explicitly changing generator its expectation derivative also includes \(\langle\delta J\rangle\). There is no equilibrium requirement on arbitrary later instants of the unitary trajectory. The charge balance holds simultaneously for translated, unequal, and overlapping intervals because the proof applies to every \(r\). These intervals live on the same time slice.

In the massless conformal scaling limit the modular Hamiltonian of a proper interval on the circle is \(K_R=2\pi d\Gamma(B_R)+c_R I\) on smooth observables, with the corresponding formula on the left. For example, the conformal coordinate \(\log[\sin(\pi x/N)/\sin(\pi(r-x)/N)]\) has derivative \(1/w_r(x)\); transporting the vacuum wedge modular flow gives the stated interval weight. On the infinite half-line the independently solved discrete sine kernel has exactly the same dimensionless \(2\pi\) multiplying the linear physical ramp, even before the continuum limit at half filling. On a finite interval the modular Hamiltonian contains additional hoppings. [Exact half-line calculation](https://arxiv.org/abs/2410.16433) · [Finite-interval entanglement Hamiltonian](https://arxiv.org/abs/1805.00078) · [Conformal interval geometry](https://arxiv.org/abs/1608.01283)

An explicit nonzero virtual variation comes from redetermining the ground state after weighting the *ordinary* bonds by \(1+s\cos(2\pi m j/N)\). Let \(k_B=\log[(1-P_R)/P_R]\). The solver derives \(\delta P_{ph}=-\langle p|\partial_s h|h\rangle/(e_p-e_h)\) independently from occupied–empty transitions, then computes \(\delta S_R=\operatorname{tr}(k_B\delta P_R)\). It also rediagonalizes two perturbed chains at \(N=64\) and directly differences their two regional entropies. With \(m=2\), \(r=N/2\):

| Sites | \(\delta\langle B_R\rangle\) | \(\delta\langle-B_L\rangle\) | \(\delta S_R/\delta\langle B_R\rangle\) | Absolute \(S_{\max}(L\mid R)\) |
|---:|---:|---:|---:|---:|
| 32 | +0.05400007 | −0.05400007 | 6.275062 | −1.500111 |
| 64 | +0.05328669 | −0.05328669 | 6.281164 | −1.730878 |
| 128 | +0.05311028 | −0.05311028 | 6.282680 | −1.961857 |
| 256 | +0.05306630 | −0.05306630 | 6.283059 | −2.192889 |
| 384 | +0.05305816 | −0.05305816 | 6.283129 | −2.328040 |

For even fixed \(m\ge2\) the low-momentum coefficient can be obtained directly. For a cosine source, each Fermi point contributes \(m\) particle–hole transitions with matrix element magnitude \(t(2\pi/N)|j-(m-1)/2|+O(N^{-3})\), \(0\le j<m\), and energy denominator \(v(2\pi m/N)+O(N^{-3})\). The static susceptibility of its local bond energy is \(v\pi(m^2-1)/(3N^2)+o(N^{-2})\), in the convention that \(+s h[f]\) gives a negative response. The sum of \(w(j)\cos(2\pi mj/N)\) over the half-ring is \(N^2/[2\pi^2(1-m^2)]+O(1)\). Hence \(\delta\langle B_R\rangle\to1/(6\pi)\) and \(\delta S_R\to1/3\) nats. Varying the bare uniform hopping from 0.3 to 0.9 gives the same ratio after calibrating the speed by the band. At \(r=3N/8\) and \(N=256\), the independently computed ratios for harmonics 2 and 3 both give 6.283075. The physical selection of the sine schedule, the smooth source, and finite-aperture corrections should be retained when using these limits.

With the measured original energy of a smooth pure preparation, the finite nondegenerate ground state has \(O(s^2)\) excess energy. Any compatible joint state has total excited probability \(O(s^2/\Delta)\) in that finite sector. Its entropy is \(o(|s|)\). Therefore \(\delta S_{\max}(L|R)=-\delta S_R\) for the fixed bank. At the reference the unique optimum is the vacuum itself. The actual joint and optimized conditional entropy derivatives agree in this energy-tracking protocol. The procedure takes the state derivative before enlarging the system. Combining the independent spectral calculation with charge balance gives
\[
 \delta S_{\max}(L|R)=\frac{2\pi}{\hbar}\delta\langle J_\partial\rangle
\]
in the indicated smooth-conformal regime. The \(2\pi\) is tested by regional vacuum statistics and an independently calibrated rapidity. The absolute completion measured here is negative, and its magnitude grows with interval length. In one spatial dimension the two boundary points have constant zero-dimensional area.

The ordinary partition gives an independent interpretation. For a static source \(sO\) and an independent signed rapidity charge bias \(g(B_R-B_L)\), the mixed derivative \(\partial_s\partial_g E_0|_0\) vanishes by the occupied–empty calculation for every \(O\). It is the zero-temperature limit of the corresponding mixed grand-potential derivative at fixed finite size. The same microscopic pulse does not give a gauge null direction in the thermal trace. For a source \(s(2\pi v/N)(B_R-B_L)\), the grand-canonical thermal slope of the signed charge on the 128-site half-filled reference is \(-0.4024284,-0.0834053,-0.0037322\) at \(\beta v/N=0.5,1,2\), tending to \(-2.4\,10^{-11}\) at ratio 8. These readings use the physical Fermi occupation susceptibility including diagonal thermal fluctuations.

## 3. Conditional replicas from an independently movable exterior

Let \(\chi_s(\vartheta)=\operatorname{Tr}\rho_{L,s} e^{i\vartheta d\Gamma(B_L)}\) be the characteristic function of the exterior operation, with the ramp held at its reference setting throughout the source experiment. Its angular continuation at \(\vartheta=i\tau\) is a moment of the *measurable energy distribution of that pulse*. At finite regulator it can be calculated directly from that distribution. If the reference marginal equals \(e^{-2\pi d\Gamma(B_L)}/Z_L\), the ordinary derivatives of the physical conditional replica \(Q_n=1/\operatorname{Tr}\rho_R^n\) for the pure preparation obey
\[
 \delta\log Q_n=-n\,\delta\log\chi\big(i\,2\pi(n-1)\big).
\]
Indeed both sides pair the change in the exterior marginal with its \((n-1)\)-st power. No thermal form for the perturbed preparation is required. In the actual finite ring we calculate each side independently. The covariance and exterior ramp commute at the reference by the exact charge argument. In their common eigenbasis with occupations \(c_j\) and ramp eigenvalues \(b_j\), the logarithmic derivative of the angular moment pairs \(\delta c_j\) with \((e^{-\tau b_j}-1)/(1-c_j+c_j e^{-\tau b_j})\). The physical conditional swap derivative is separately computed from the *interior* covariance spectrum.

| \(N=384\) | Actual \(\delta\log Q_n\) | Exterior angular prediction | Using half the calibrated angle |
|---:|---:|---:|---:|
| \(n=2\) | 0.25096568 | 0.25096696 | 0.18530485 |
| \(n=3\) | 0.45315917 | 0.45316065 | 0.37645044 |

For \(n=2\) the discrepancy at \(N=32\) was 0.0002324, falling to 0.0000013 at \(N=384\). The absolute von Neumann entropy of the measured interior is 2.32804046, compared with 2.32802005 calculated from the Gibbs statistics of the bare exterior ramp. This is a transverse, nonzero response to a physical source, unlike the vanishing derivatives along an unmarked subdivision. The relation uses a half-filled sea, fixed ramp and specified seam. It does not derive a curvature term from a simplicial partition function; the geometric angle defect and an experimentally measured angular generator still have to be identified there.

## 4. Is the charge localized at the interface?

There is an exact finite-regulator way to ask whether any operator on the seam can duplicate the exterior charge on *all* pure first variations. For a Hermitian \(A\) the relevant vector is \((A-\langle A\rangle)|\Omega\rangle\). In the present Gaussian sea a bilinear has only one particle and one hole in this vector, with norm squared \(\operatorname{tr}[(QbP)^\dagger QbP]\), \(Q=1-P\). Any number-preserving operator supported on collar \(C\) is a sum of local fermion polynomials. Its one-particle–one-hole component after normal ordering about the sea is that of a Hermitian bilinear supported on the same \(C\); Wick contractions remove fields without enlarging the set of remaining sites. Higher particle–hole components are orthogonal. The number-changing terms of a general operator are also orthogonal and can be averaged away. Thus the least possible unexplained variance, even over all collar observables, is attained by collar bilinears. Permitting an observable spanning both seams makes this a generous test.

Take \(b=B_R\), which has the same fluctuation vector as \(B_L\) on the vacuum. In the eigenbasis of \(P_C\), set
\[
 M=\left[(QbP+PbQ)/2\right]_{C},\qquad
 g_{ij}=\tfrac12[c_i(1-c_j)+c_j(1-c_i)] .
\]
Expanding the squared error for a Hermitian collar matrix \(X\) yields a constant plus \(\sum g_{ij}|X_{ij}|^2-2\operatorname{Re}\sum X_{ij}^*M_{ij}\). Hence the minimum residual variance is \({\rm Var}(d\Gamma(b))-\sum |M_{ij}|^2/g_{ij}\) on the supported modes. The program tests collars with 1–4 cells on each side of each cut. At \(N=256\), the unexplained fractions are 0.65809, 0.54929, 0.48060 and 0.42925. At two cells' depth the fractions are 0.2357, 0.3815, 0.4812 and 0.5493 on 32, 64, 128 and 256 sites. Thus the physical relative operation supplies the statistical charge but no strictly local corner representative on these entire finite-volume tangent spaces. The result permits a more restricted physical preparation domain, an observer accessing relationships over many scales, or a distinct interacting phase. It does not establish their existence.

## 5. Three-dimensional planar cuts

There is an independent extension of the physical charge balance to an infinite translationally invariant lattice of Clifford hopping ports. Let the entire one-body Bloch Hamiltonian be \(h(p)\), with opposite bands \(\pm e(p)\), equal absolute energy pointwise, and the lower band filled. Suppose \(h^2=e^2I\) and use the measured common cone speed \(v\) in the massless isotropic case. Clock each bond by the signed distance of its midpoint to a given plane and include the onsite terms with the local distance. This produces \(B_{\bf n}=\{X_{\bf n},h\}/(2v)\) before a split into banks. Writing \(X_{\bf n}=i\partial_{\bf n}\), its commutator with the filled projector is
\[
 [B_{\bf n},P]=\frac{i}{2v}\{h,\partial_{\bf n}P\}=0 .
\]
Differentiating \([h,P]=0\) gives the first equality. \(P^2=P\) implies the derivative has only interband blocks, so the anticommutator vanishes for paired energies. This identity holds on smooth Bloch probes off nodes and extends across isolated linear nodes in three dimensions in the weak sense. Vacuum-subtracted charges and finite-energy wave packets are appropriate in infinite volume. For an axis-aligned nearest-neighbor plane halfway between layers all crossing bonds have zero midpoint weight, so the signed full ramp is the sum of the interior and oriented exterior ramps. This supplies stationarity for every allowable differentiable pure tangent where the smeared charge limit exists. The low-energy physical current and boost have their ordinary Lorentz interpretation for the isotropic Dirac dispersion; for a gapped or arbitrary ultraviolet band the same commutator result is an algebraic identity. The [earlier three-dimensional wedge study](../../../emergent-geometry/lorentzian-reconstruction/docs/dirac_wedge.md) constructs the physical spinorial Lorentz limit of the wedge modular action in a homogeneous Wilson–Dirac model.

For an oblique plane at finite spacing, the exact decomposition also includes \(\sum_{i\in R,j\in L}[(x_i+x_j)/2]h_{ij}/v\) including the conjugate hopping. Its charge and matrix elements cannot be discarded solely because the seam has zero continuum coordinate. For comparison, adding \(d_0(p)I\) to the dispersion while keeping opposite bands on either side of the Fermi level leaves the vacuum projector and its entropy exactly unchanged. The independently clocked physical generator then has \([B_{\bf n},P]=i\,d_0\partial_{\bf n}P/v\). In a simple-cubic Wilson model the explicit non-axis-aligned derivative check gave an RMS residual of \(0.1918940\) for \(d_0=.35 r_W\sum_i(1-\cos p_i)\), against the same analytic prediction. For the paired model and two changes of mass or Wilson coefficient the maximum absolute finite-difference discrepancy was below \(4.3\,10^{-8}\). The tilt vanishes quadratically at the node, so this control diagnoses finite-cutoff charge balance and does not exclude low-energy restoration.

Finally we measured the *absolute flat conditional entropy* in the simple-cubic vacuum. In a torus of longitudinal length twice the slab width, use the graded matter algebra on all four spinor components of the left slab, antiperiodic in all directions. Fourier transforming the two transverse coordinates and restricting the filled projectors gives the exact finite Gaussian entropy. The complement is pure conditioned jointly with this bank and the exact ground-energy record, so the maximum conditional entropy is its negative. At \(r_W=0.5\) its value per transverse material cell per seam is \(-0.396057,-0.397400,-0.397784\) for width/transverse periods \((6,8),(10,12),(16,16)\). At \((16,16)\), changing \(r_W\) to 0.3 or 0.8 gives \(-0.537899\) and \(-0.272100\) while the linear cone speed is unchanged. These are entropy readings per counted flat cell. Establishing an entropy derivative per independently changing proper area at fixed volume requires another measurement. No absolute geometric \(\eta\) or \(Z_{\rm stat}\) follows.

The positive result is a physical signed balance and a tested statistical angular normalization in one vacuum. Its assumptions encompass accessible local energy pulses, a phase-coherent interface, independent velocity and orientation calibration, a paired-band vacuum and a conformal matter limit. A common geometry-bearing interacting sector, a corner observable that measures independently priced area, and a curved-ball gravitational response are additional requirements. [Solver](boost.py) · [Raw numerical results](boost.json)

Run \(\texttt{python -B investigations/gravitation/transformation-charge/boundary/boost.py --write}\) from the workspace root with NumPy, SciPy and threadpoolctl.
