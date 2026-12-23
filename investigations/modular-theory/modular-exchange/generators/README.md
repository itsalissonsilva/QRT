# An earlier clock phase can change matter entropy at identical readout rods

In the affine BCC sector, advancing the phase of one relationship before unforced evolution changes the matter state subsequently observed at the curved ball. Its final rod response vanishes to first order. On a period-24 lattice the measured balance defect is \(-0.00258403\) nats per radian of phase preparation. A separate smooth-source calculation gives a continuum example at and near the flat member of the affine family.

## Which dynamics and which comparison?

The microscopic clock tick is \(T\exp[-i\delta\sum_e J_e h_e]\), with the native Wilson edge terms, their onsite completions, and a simultaneous right-endpoint phase increment on every bond. On a product of sharp difference records the state factorizes exactly into the shifted bond pairs and the matter evolved by the resulting time-ordered Wilson Hamiltonian. This holds for arbitrary matter input. Changes of a phase difference are obtained by a unitary cyclic shift of the corresponding right endpoint in the preparation. The isolated-edge pulses available for rod tomography are unnecessary here. [Original controller](../../../emergent-geometry/common-state-sector/docs/controller.md) · [Affine geometry and vacuum](../../../emergent-geometry/common-state-sector/docs/affine_sector.md)

Use the original synchronized background
\[
 J_e(t)=1+\operatorname{clip}(0.12x_e,-0.25,0.25)\sin t .
\]
Prepare the homogeneous massless sea on the curved initial slice \(t_i=3\pi/8\). In the continuum it is the initial Cauchy state of the pulled-back conformal vacuum. In the reference history the Hamiltonian in the affine domain is a sum of energy and boost. The past of every region measured here remains inside that domain from initialization to \(t_*=\pi/2\). The largest proper radius is \(0.78\). Its material extent is below \(0.83\), and the maximal coordinate propagation over this interval is below \(0.50\), well inside the unclipped \(|x|<25/12\). The finite calculation retains the full clipping and solves for the actual evolved reference covariance. [Earlier evolved-sea controls](../../../emergent-geometry/common-state-sector/docs/evolved_sea.md)

At spacing \(a=0.2\) change only the phase of the edge from material site \((1,1,1)a\) to \((2,0,0)a\). Its ramp is \(0.036\). During evolution that edge reads \(1+0.036\sin(t+\lambda)\). Both preparations receive precisely the same subsequent global ticks. At the final snapshot \(J_e(t_*;\lambda)=1+0.036\cos\lambda\), so the gains agree exactly between opposite phase shifts and every readout gain has zero first derivative at \(\lambda=0\). The proper volume, the area and the weighted spectral curvature of the ball have zero first derivatives. The reference spatial curvature is \(-6(0.12)^2=-0.0864\). This varies preparation data on the same Hamiltonian. Time translation along one synchronized trajectory and this one-edge preparation are independent directions. The perturbed *prior* evolution leaves the exactly affine family.

Take a central proper radius \(0.48\), gap \(0.20\), and two shells of proper thickness \(0.20\) adjacent to the gap. There are 15 stations in the central ball and 8 and 33 in the inner and outer shells. We checked the near-boundary site choices against the original four-port metric and its geodesics. The selected edge has neither endpoint in the outer shell. Its outer controller marginal is identical between the two runs, including its support. The central matter reduction has a fixed algebra. Every changed clock’s fixed-mask entropy is phase independent. At fixed station masks the complete mutual information equals the sum of the clock and matter mutual informations. The matter contribution cancels identically in \(E_\epsilon\). This proves \(\mathcal R_B=0\) in this direction independently of the value assigned to the flat area calibration.

## Commutator test and independent spectra

Write \(U_0(t,s)\) for the unperturbed one-body Wilson evolution. The matter-state generator at the final time is the history of the native edge,
\[
 G_*=\int_{t_i}^{t_*} 0.036\cos(t)\ U_0(t_*,t)h_e U_0(t_*,t)^\dagger dt ,
 \qquad C'_*=-i[G_*,C_*].
\]
For the discrete controller use the midpoint coefficient of each tick, and evolve through the fraction of the exponential before and after the insertion. For each mask \(Z\), evaluate
\[
 S'_M(Z)=\operatorname{tr}\!\left[\log\big((1-C_Z)/C_Z\big)\,(C'_*)_Z\right] .
\]
We integrate the insertion with two-point Gauss quadrature within each tick, computing the retarded propagators and occupied kernels at every transverse momentum. The nominal continuum-snapshot phase and the finite clock's midpoint interrogation have different timestamps. The geometry here uses the endpoint phase, equivalently a same-time zero-offset rod readout on another copy. The sharp controller complements factor out of the traces.

At the largest run the measured derivatives of the four matter entropies \(S_D,S_X,S_Y,S_{XY}\) are \(-0.0025840292,+0.0003736020,-0.0009234277,-0.0000307929\). They give \(I'_M(X:Y)=-0.0005190328\) and \(I'(Y:P)=-0.0013278226\), since the clock entropy derivatives vanish. Thus \(\mathcal L_B=L'/2=S'_Y\) and \(\mathcal J_B=S'_D+S'_Y\).

| Conventional periods \(N_x,N_\perp\) | Ticks | \(\mathcal J_B\) | \(\mathcal L_B\) | \(\mathcal R_B\) | Defect |
|---|---:|---:|---:|---:|---:|
| 10, 10 | 8 | −0.00350231 | −0.00091785 | 0 | −0.00258446 |
| 16, 16 | 8 | −0.00350659 | −0.00092285 | 0 | −0.00258374 |
| 24, 24 | 8 | −0.00350760 | −0.00092365 | 0 | −0.00258395 |
| 24, 24 | 16 | −0.00350746 | −0.00092343 | 0 | −0.00258403 |

All entries are in nats per radian. An independent three-dimensional calculation builds all native hopping blocks, diagonalizes the flat initial Hamiltonian, and applies the full sparse exponentials at both signs of the changed phase. At period 10, the allowed single phase increment \(\lambda=2\pi/128\) gives a central entropy slope \(-0.00258340\) from the two actual output spectra. The continuous-angle check at step \(0.001\) reproduces all four commutator derivatives to within \(3\times10^{-8}\). As the discrete regulator is refined, continuous preparation derivatives refer to the family of clock models. At period 24 the readout reference differs from the homogeneous sea by \(2.84\times10^{-6}\) in relative covariance norm in \(D\). These are finite-cutoff tests. Enlarging the box at fixed bond size does not establish that a single microscopic edge has a finite continuum signal.

## A smooth native history and the continuum limit

A compact gain quadrature can be encoded once in the two existing amplitude and phase registers. In the causal patch prepare
\[
 J_\lambda(t,\mathbf x)=1+b_0x\sin t+\lambda f(|\mathbf x|)\cos t .
\]
The fixed controller implements a sine plus cosine at one frequency by storing its resultant amplitude and phase. For small \(\lambda\) the amplitude bound has slack on the support. Use the original clipping outside the affine patch. At \(t_*=\pi/2\) the readout gain now agrees **exactly for every \(\lambda\)**. The radial gain is supported at material radii \(r_0=0.22<r<r_1=0.35\). It is \(f=[1-((r-0.285)/0.065)^2]^8\) inside and zero outside. The changed registers lie in the interior, separated from the outer detector. The initial matter vacuum is common to both histories.

Here we use the other previously studied aperture, with the whole exterior beyond the collar as \(Y\). Purity of the global matter state gives \(S_M(Y)=S_M(\overline Y)\), whose complement is a ball. Its radius is \(0.58\) at the flat reference. Thus the derivatives of \(S_M(D)\) and \(S_M(Y)\) can both be calculated from *ball* modular Hamiltonians.

At \(b_0=0\) the perturbation couples to the material conformal stress density as \(\int f(r)\cos t\,T_{00}\,d^3x\). The ball generator is \(2\pi\int w_R T_{00}\,d^3x\), \(w_R=(R^2-r^2)/(2R)\) in the ball. The four-dimensional vacuum stress two-point function in the normalization of Osborn and Petkou implies
\[
 \langle T_{00}(t,\mathbf x)T_{00}(0)\rangle
 =\frac{C_T}{480}(\nabla^2)^2
   \big[|\mathbf x|^2-(t-i0)^2\big]^{-2},\qquad C_T=2/\pi^4
\]
for a single four-component free Dirac field, away from contact. In Euclidean time this follows by differentiating the scalar denominator and comparing with the traceless stress tensor projector. The sign of the response uses \(i\langle[G(t_i),K(t_*)]\rangle\). Spatial transformation of the denominator gives \(\pi^2 e^{-k(\varepsilon+it)}/(\varepsilon+it)\). The retarded response therefore contains \(-k^4\cos(k\tau)/\tau\) for positive time separation \(\tau\), with the displayed positive normalization. At \(\tau=0\) the source and the detector boundary have disjoint support. Local contact terms paired with \(\Delta^2 w_R\) on the source vanish. [Osborn and Petkou, stress two-point function](https://arxiv.org/abs/hep-th/9307010) · [Casini, Huerta and Myers, vacuum ball generator](https://arxiv.org/abs/1102.0440)

The radial three-dimensional wave propagator sends \(r f(r)\) to the average of its values at \(r+\tau\) and \(r-\tau\), with odd extension at the origin. Integrating the fourth spatial derivative against \(w_R\) gives a surface expression. Both crossing times \(R-r\) lie inside the observation interval. More precisely \(0<R-r_1<R-r_0<\pi/8<R+r_0\) for each detector. Two further integrations by parts give, writing \(s(\tau)=\sin(\tau)/\tau\),
\[
 S'_R=-\frac{\pi^4 C_T}{60}\int_{r_0}^{r_1}r f(r)
 \left[R\,s''(R-r)-3s'(R-r)+\frac{3}{R}s(R-r)\right]dr .
\]
The code independently integrates the spatial Fourier response with the ball transform \(4\pi R^4 j_2(kR)/(kR)^2\). At the largest cutoff the real-space and Fourier results differ by less than \(4\times10^{-12}\) nats per unit \(\lambda\). This gives
\[
 \mathcal J_B=-0.00423462628,\qquad
 \mathcal L_B=-0.00192410156,\qquad
 \mathcal R_B=0,\qquad
 \mathcal J_B-\mathcal L_B-\mathcal R_B=-0.00231052471 .
\]
These numerical continuum values are for **zero background slope** and a smooth source of fixed physical width.

They also give a weak-curvature existence test. For small \(b_0\), the affine reference embeds each source slice into Minkowski space by a smooth, spatially constant boost and the readout spheres remain Euclidean spheres in the final auxiliary hyperplane. The source and the entropy weights, integration volumes and stress contractions change continuously with \(b_0\). One can justify continuity of the commutator by first integrating its light-cone delta derivatives across the source times. On the support the relevant characteristics cross transversely, their near-side tangencies lie strictly between the time endpoints, and their far-side tangencies stay beyond the initial slice by the strict inequalities above. The compact profile has seven continuous derivatives, adequate for these integrations. No coincident-point insertion crosses the readout boundary. Consequently the nonzero sign persists for sufficiently small nonzero slope. The calculation gives no numerical size for that interval. The finite-lattice \(\,b_0=0.12\) example above supplies a separate measurement with the two-shell aperture and a one-edge source.

The native coherent preparation freedom thus admits perturbations for which the final reference is a shared-lapse ball and the balance fails. These histories preserve the final spatial metric and generally change the geometry along the past evolution. Their perturbed matter state need not share the vacuum modular lapse. The strict class of histories for which matter remains the conformal vacuum throughout imposes a stronger physical restriction. A regional modular unitary acting on its own vacuum reduction also leaves that reduction unchanged, so its vanishing local entropy slope alone supplies no exchange law.

## Reproduction

Use NumPy, SciPy and threadpoolctl from the workspace root. The first program imports the original Wilson block and fibre representation, together with the original finite-star geodesic calculator for the mask check.

~~~powershell
python -B investigations/modular-theory/modular-exchange/generators/phase_memory.py
python -B investigations/modular-theory/modular-exchange/generators/smooth_limit.py
~~~

[Finite BCC solver](phase_memory.py) · [Measured regional spectra and finite differences](results.json) · [Continuum integrals](smooth_limit.py) · [Smooth-source results](smooth_limit.json)
