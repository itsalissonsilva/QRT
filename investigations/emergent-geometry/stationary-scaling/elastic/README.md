# A scale test on the quantized BCC hopping links

The earlier propagation experiment supplied a connected network of springs between **actual hopping coordinates**. Quantizing those coordinates makes their regional entropy computable. Keeping the original restoring force gives a short-ranged ground state. Removing that one force gives an acoustic mode, an inverse-square information density and entanglement between separated slabs. The acoustic construction has an important stability limitation when mobile fermions are present. [Original spring Hamiltonian and two calibrations](../../../numerical-experiments/bcc-lattice/reports/QRT_BCC_neighbor_Starobinsky_test.md)

## Hamiltonian and state

There are four independent link coordinates \(q_e\) per BCC station, one for each undirected bond counted once. Each has a canonical momentum \(p_e\). With spacing and \(\hbar\) set to one the Hamiltonian is

\[
 H=\sum_e\left[\frac{p_e^2}{2M}+\frac{K}{2}(q_e-q_0)^2+q_e h_e\right]
      +\frac{\kappa}{2}\sum_{\langle e,f\rangle}(q_e-q_f)^2 .
\]

Here \(h_e\) is the local number-conserving Wilson fermion bond and \(\langle e,f\rangle\) denotes two links meeting at a station. We retain \(M=0.2\) and both earlier, independently fixed neighbor springs \(\kappa=1.072219621216242,\ 10/14\). The inherited on-link stiffness is \(K=10\). We separately test **\(K=0\)** as a change of Hamiltonian. Its motivation is that a common displacement costs no gradient energy. The original spring experiment treated the link fluctuations semiclassically, measured a lapse perturbation and kept spatial rods fixed. Here the links are quantum subsystems; the independent inverse-onset rod experiment is imported from the subsequent common-sector model. These are explicit changes to that experiment. [Rod and port conventions](../../common-state-sector/docs/controller.md)

Prepare empty fermion ports and the Gaussian link ground state in that conserved particle-number sector. Every \(h_e\) annihilates the empty ports, so this is a stationary state of the coupled Hamiltonian. There is no factorization of the individual link oscillators. Matter has zero mutual information, and the full-minus-matter statistic is precisely the quantum link mutual information. The nonzero information is produced by the neighbor interactions in the ground state. A fermion injected into another copy can interrogate those same coordinates as hopping amplitudes. This experiment does not include an occupied, recoiling matter sea.

For \(K=0\) a finite periodic box has a free center displacement and no normalizable ground state of that zero mode. We select a bulk displacement \(\mu\) by a boundary condition. In finite calculations the fluctuation \(q-\mu\) is antiperiodic along \(x\); its momenta are shifted by half a step. This gives a normalizable Gaussian ground state at finite period. Increasing that period tests the infinite-volume bulk state with a selected mean. An unconstrained finite periodic oscillator wavepacket at nonzero mean would spread. For \(K>0\) the bulk mean is fixed by \(q_0\).

## Covariance calculation

Use the link midpoints to localize the canonical subsystems. The two observed [100] slabs each have material width \(w\), with \(u\) intervening layers; thus the material separation of their faces is \(u\). The translation-invariant limit in the two transverse directions is taken before comparing separations. Primarily \(w=u\); tests at \(w=2u,4u\) measure the dependence on the shape. All four link orientations are retained.

In midpoint Fourier coordinates the potential matrix is

\[
 V(k)= (K+16\kappa)\mathbf1-4\kappa vv^T,\qquad
 v_d=\cos(k\cdot d/2).
\]

One can orient all four bonds in the positive \(x\) direction. The acoustic eigenvalue is \(K+8\kappa(1-\cos k_x\cos k_y\cos k_z)\) and the three optical eigenvalues are \(K+16\kappa\). With \(K=0\) the acoustic frequency behaves as \(2\sqrt{\kappa/M}\,|\mathbf k|\) around the unique zero in a primitive Brillouin zone. For the pinned system the axial correlation length set by the nearest complex-momentum acoustic singularity is \(1/\operatorname{arcosh}(1+K/(8\kappa))\), or 0.710 and 0.599 coordinate steps for the two springs.

We restrict the ground-state covariances \(X=(MV)^{-1/2}/2,\ P=(MV)^{1/2}/2\) to the slabs and their union. Their symplectic eigenvalues give \(I(A:B)/2\). The log determinant of the position covariance independently gives half the classical mutual information of a joint measurement of signed link coordinates. Reversing the momenta in the second slab gives the logarithmic negativity. A positive value certifies nonseparability of the two link regions even after the intervening layers are traced. The signed-coordinate measurement uses local access to the link registers; the hopping-onset rod measures a second moment. [Gaussian correlation-matrix methods](https://arxiv.org/abs/0905.2562) · [Derivation of logarithmic negativity](https://arxiv.org/abs/quant-ph/0102117)

At fixed transverse momenta, \(v\) lives in a two-dimensional orientation subspace as \(k_x\) varies. The two decoupled constant optical modes have no correlations between slabs. The code retains the remaining two, integrates over the full surface Brillouin zone with measure \(d^2k/(2\pi)^2\), and checks against the uncompressed four-orientation matrices. A separate real-space construction builds the unsigned station–link incidence matrix on a period-six BCC lattice, including the boundary sign. For all 216 oscillators the directly restricted covariances agree with the Fourier result for quantum information, signed-gain information and negativity to \(1.7\times10^{-14}\). [Fourier solver](slabs.py) · [Real-space verification](stability.py)

## Measurements

Define \(F(u)=I(A:B)/(2A_{\rm mat})\). For equal width and gap the bare acoustic vacuum has one linear low-energy field and no bulk length scale. In this limit the transverse phase-space integral scales as \(u^{-2}\) once longitudinal lengths and transverse momenta are expressed in units of \(u\) and \(u^{-1}\). This predicts the power before calculating the covariances. It fixes no numerical coefficient and supplies no Einstein-equilibrium condition.

| Gap \(u\) | \(u^2 F(u)\) | \(u^2 I(q_A:q_B)/(2A_{\rm mat})\) | \(u^2\log\|\rho_{AB}^{T_B}\|_1/A_{\rm mat}\) |
|---:|---:|---:|---:|
| 4 | 0.00219159 | 0.00096783 | 0.00037233 |
| 8 | 0.00225071 | 0.00112162 | 0.00065015 |
| 16 | 0.00226520 | 0.00120527 | 0.00063490 |
| 32 | 0.00226877 | 0.00124812 | 0.00057671 |

These rows use longitudinal period \(56u\). The two-point slope \(-\Delta\log F/\Delta\log u\) is 1.962, 1.991 and 1.998 on successive doublings. The quantum information is exactly independent of the overall neighbor stiffness when \(K=0\): changing \(\kappa\) squeezes \(X,P\) by reciprocal constants, an on-link canonical operation. At \(u=8\), increasing the slab width from \(u\) to \(4u\) changes \(u^2F\) from 0.00225 to 0.00266. A value quoted without the shape protocol would be ambiguous.

With the inherited \(K=10\), \(u^2F\) falls from \(1.04\times10^{-4}\) at \(u=1\) to \(9.24\times10^{-8}\) at \(u=4\) for the first neighbor spring. For the second it falls from \(6.02\times10^{-5}\) to \(1.14\times10^{-8}\). These are the **bare quantum link** ground states with empty matter; the previously reported filled-sea dressed poles were different observables. [All widths, both springs, and numerical controls](results.json)

## Independent gain comparison

Inject a particle at one end of an edge and measure its short-time transition probability on an independent preparation. At leading order this probability equals the known bare matrix factor times \(\langle q_e^2\rangle t^2\). With the reference bulk mean set to one, the normalized RMS gain read by the fixed inverse-onset rod is

\[
 J=\sqrt{\frac{\mu^2+\sigma_q^2}{1+\sigma_q^2}},\qquad
 \sigma_q^2=\frac18\left\langle
    \frac{3}{\sqrt{16M\kappa}}+
    \frac{1}{\sqrt{8M\kappa(1-\prod_i\cos k_i)}}\right\rangle_{\rm BZ}.
\]

This variance is 0.306216 for the primary unpinned spring. Choose \(\mu\) by this independent relation before looking at entropy. The means 0.72785, 1 and 1.25488 give \(J=0.8,1,1.2\). Changing only \(\mu\) is a product displacement on every region, so material entropy is gain-independent. Match the two slab widths and their gap using the rods. At proper gap 20 the material gaps are 16, 20 and 24. The measured \(J^2F(J\epsilon)\) values are \(5.6630,\ 5.6673,\ 5.6696\) in units of \(10^{-6}\) nats per proper area. The maximum relative change from unit gain is 1.282%, 0.310% and 0.076% for proper gaps 5, 10 and 20. This is a comparison at each resolution. The proper density itself decreases as the proper gap increases.

The absolute values have a small longitudinal-size dependence. Increasing the period from \(56u\) to \(224u\) and increasing transverse quadrature changes the flat \(u=20\) scaled information from 0.00226692 to 0.00227105. In the same refined calculation the two held-out proper-density ratios are 0.99924225 and 1.00041084, compared with 0.99924126 and 1.00041073 in the primary calculation. The gain comparison is more precise than the quoted absolute coefficient. Since displacements preserve material entropy exactly, agreement across gains here tests the same inverse-square behavior using independently calibrated rods; it is not independent evidence for structural reorganization with gain.

The variance of a hopping link is finite at the chosen reference. A coherent amplitude probe reads its mean, whereas a short-pulse probability probe reads its RMS value. The gain scan tests the rod protocol and entanglement of the gain coordinates. It does not establish that long-time matter propagation in this fluctuating state shares those rods. Gaussian coordinates can take either sign. A larger common boundary displacement suppresses relative fluctuations in the empty-sector acoustic model without changing any material entropy.

## Why simply unpinning the filled model fails

This is an independent variational test. On a periodic graph with \(K=0\), choose a normalized product trial state of finite-width oscillator wave packets and a homogeneous half-filled fermion sea. Translate every link by the same positive \(b\). Both the link kinetic energy and every neighbor spring are invariant. The expectation of the linear matter coupling changes by \(b\langle\sum_e h_e\rangle=bE_{\rm sea}(1)\). The filled massless Wilson spectrum gives \(E_{\rm sea}(1)<0\). Hence the full half-filled periodic Hamiltonian is unbounded below. This argument uses a normalized variational family, so it also applies before taking the thermodynamic limit. It is stronger than the free-zero-mode qualification in the empty sector.

Pinning at the outside boundary can select a bulk displacement in the empty sector. It cannot supply extensive bulk stability in this filled linear model. On a region of linear size \(L\), take a nonnegative smooth displacement \(b f(x/L)\) vanishing at the boundary and equal to a positive constant in the interior. A homogeneous sea trial state gives matter energy change of order \(-bL^3\). The spring cost scales as \(b^2 L\). Choosing \(b\) proportional to \(L^2\) sends the variational energy per volume to \(-\infty\) with \(L\). Even adding a uniform linear force to cancel the sea slope at positive displacement cannot stabilize a two-sided, unbounded \(q\): at negative displacement the opposite half of the fermion spectrum supplies the minimizing trial sea, yielding an energy term proportional to \(-|b|\). A bulk pin, nonlinear elasticity or a bounded matter gain changes the argument and the model.

The period-128 Bloch sum gives \(E_{\rm sea}(1)/|E|=-1.5770241\) in the earlier linear-link convention. The later compact-rotor Wilson block is four times smaller in energy magnitude, giving \(-0.3942560\). These figures check the sign and units independently of any entropy. In the bounded rotor model a uniform clamped angle gives \(E_{\rm sea}=E_{\rm sea}(1)[1+t\cos\theta]\) in the massless sector. For \(t=1/4\) its curvature at \(\theta=0\) is \(0.0985640\) per bond. This is a static external-angle derivative and does not give the interacting rotor excitation gap. The compact native model avoids the unbounded linear-gain mechanism; it also lacks a symmetry under uniform shifts of the *relative* angle in the presence of this sea. [Band sum and real-space data](stability.json)
