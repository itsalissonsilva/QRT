# Which metric is common to the occupied acoustic model?

**The occupied fermions, their neutral clocks, the acoustic field and the full regional modular group admit one flat infrared metric when their two limiting speeds are matched.** The inclusive short-hop rod also assigns that metric. A rod that accepts only one output flavor assigns a strain-dependent scale. The same packet, clock and modular experiments disagree with that scale. In particular the construction does not turn a winding of the geometry field into curvature of the matter cone.

## Specimen and instruments

Use the protected model on one connected BCC component. Its physical Hamiltonian and state are \(H=U(H_q+H_f)U^\dagger\), \(|\Omega_s\rangle=U(|\Omega_{q,s}\rangle|\Omega_f\rangle)\), with \(U=\prod_x e^{i\gamma q_x D_x}\), \(D_x=n_{x,\uparrow}-n_{x,\downarrow}\). Both four-spinor flavors of the massless Wilson field are half filled. Here \(M=1,\ \kappa=1/4,\ \gamma=1/2,\ r_W=1/2\). The real acoustic coordinate has boundary-selected mean \(\langle q_x\rangle=s x_1\). In the bulk its fluctuations have the zero-temperature acoustic ground-state covariance. Mean strain is held fixed during each experiment. The spatial step and rest-clock time unit are one. The bulk statements use the selected-mean state. Periodic box approximations need a separate treatment of the acoustic zero mode. [State, interaction and stability](../protected/README.md)

The polarizations in the hopping matrix are physical. For a bond \(xy\), the flavor factor is \(V_{xy}=\exp[i\gamma(q_x-q_y)\tau_z]\). A fresh \(\tau_x=+1\) input can be read in two ways. Accepting both final flavors gives unit gain because \(V_{xy}^\dagger V_{xy}=1\). Accepting only \(\tau_x=+1\) gives the squared gain

\[
p(s)=\langle\cos^2[\gamma(q_y-q_x)]\rangle
  =\tfrac12[1+e^{-2\gamma^2 V_e}\cos(2\gamma s)],\qquad
  V_e=\operatorname{Var}(q_y-q_x).
\]

All four native orientations have \(|y_1-x_1|=1\). We calculate the spin-averaged hopping probability relative to the same bare Wilson bond. The short-pulse protocol uses a distinguishable empty test rail with the same charge and hopping, or a measurement of the link matrix itself. An added diagnostic rail can be included in \(U\) through its number difference. On its initial vacuum it leaves the occupied specimen unchanged. Injection into an arbitrary occupied orbital requires Pauli blocking factors.

Direct integration of \(\omega^2=8\kappa(1-\cos k_1\cos k_2\cos k_3)/M\) gives \(V_e=0.69366897\) and \(\operatorname{Var}(q_x)=0.38442226\). For the retained flavor, relative gain \(J(s)=\sqrt{p(s)/p(0)}\) fixes the price without using any propagation measurement. In the frozen cut service, write \(E\) for the four direction rows, \(r_a=1/J_a\) and \(L=\operatorname{diag}(r)-rr^T/\sum r_a\). The price Gram \(E^T L^2 E/4\) is \(J^{-2}\mathbf1\) for equal gains. This absolute calibration uses raw cut widths. A ratio of widths normalized within a homogeneous chart loses its overall scale. [Inherited spectral-price instrument](../../curved-geometry/docs/curved_rods.md)

| Strain | Absolute retained gain | Relative retained price | Sampled relative cut price | Inclusive relative price |
|---:|---:|---:|---:|---:|
| 0 | 0.923830 | 1 | 1 | 1 |
| \(\pi/4\) | 0.865988 | 1.066793 | 1.067778 | 1 |
| 1.2 | 0.792515 | 1.165694 | 1.167404 | 1 |
| \(\pi/2\) | 0.707107 | 1.306492 | 1.307904 | 1 |

The numerical cut check drew 300,000 common Gaussian drives, retained 281,569 under the inherited radial gate and used a common independent threshold for all strains. The chance to transmit and retain a selected polarization is a meaningful operational observable. An analyzer that sums the two output probabilities measures a different task with the same hardware.

## Propagation through the same state

The density of a definite \(\tau_z\) flavor commutes with the on-site \(U\). Its real-time density correlation functions in the physical state are exactly those of the occupied Wilson sea, independent of \(s\). The dressed one-particle operators \(U f_x U^\dagger\) obey the free band evolution on this joint observable algebra. Its limiting characteristic speed is one in material units. A positive-band four-component packet at momentum 0.02 gave speed **0.9998373** from the displacement of its site-density centroid. The Wilson band has lattice corrections at finite momenta.

There is also a coherent particle pole for the **bare physical fermion**. For example, in the \(\tau_z=\tau\) addition spectrum the overlap with the zero-extra-phonon state of the selected band carries the factor

\[
 Z=\big|\langle e^{i\gamma(q_x-\langle q_x\rangle)}\rangle\big|^2
   =e^{-\gamma^2\operatorname{Var}q_x}=0.90836812.
\]

The pole is at \(E_W(k-\tau\gamma s\,\hat x_1)\) with the Fourier convention \(f_k^\dagger=\sum_x e^{ikx}f_x^\dagger/\sqrt{N}\). This follows by transforming the physical creation operator back with \(U^\dagger\) and projecting the acoustic displacement onto its ground state. Finite-angle matrix exponentiation independently checks the weight. Phonon sidebands carry the remaining spectral weight for the corresponding branch-overlap decomposition. A generic bare preparation need not make a pure ballistic packet. A constant vector shift of the poles for the two charges changes their locations in momentum space and leaves their slopes unchanged.

At equal time the product of the link matrices around every closed loop is the identity because their phases are site differences. This remains true for an inhomogeneous mean profile. More generally the exact unitary equivalence fixes the complete time evolution even when the coordinate is dynamical. Winding and changing analyzer visibility do not change the neutral matter cone. A non-affine equilibrium mean would additionally have to solve the appropriate boundary-value problem for the acoustic Hamiltonian.

## Two moving clocks

The first clock uses only excitations of the occupied fermions. Prepare a positive-energy particle and a valence hole with opposite transverse momenta \(+k_\perp,-k_\perp\) and equal longitudinal momenta \(P/2\), as measured relative to the shifted nodes. The pair is neutral, has total longitudinal momentum \(P\) and has energy \(2E_W(P/2,k_\perp,0)\). Interfere two nearby transverse-momentum branches. In the infrared its invariant rest gap is \(m_c=2|k_\perp|\) and \(E_{\rm pair}=\sqrt{P^2+m_c^2}\). The differential beat, normalized to its measured rest beat, is \(m_c/E_{\rm pair}=\sqrt{1-v^2}\). This is a finite-duration composite Ramsey protocol on the pair center. The constituents are unbound. The calculation uses band-resolved preparations and coherent recombination. Arbitrary site-local pulses need not isolate these branches.

We also test two close positive rest masses in otherwise empty diagnostic Dirac rails, with the same spatial hopping and fixed on-site masses in rest-clock units. They are explicitly additional instruments. For both clocks we Fourier-evolved the positive energy packets, measured their relative phase and obtained their longitudinal speeds from their centroids. The massless pulse uses the four-component wavefunction directly. The Ramsey calculation uses band coordinates for the packet center.

| Clock parameter | Neutral pair beat / rest beat | Massive diagnostic beat / rest beat |
|---:|---:|---:|
| 0.16 | 0.784892 | 0.807027 |
| 0.08 | 0.796223 | 0.803391 |
| 0.04 | 0.799058 | 0.801669 |
| 0.02 | 0.799767 | 0.800834 |

The limiting speed selected for these comparisons is \(v=0.6\), giving a flat-metric prediction of 0.8. In the final neutral-pair run the measured speed was 0.599582. A metric inferred from the retained-flavor rods with unit rest lapse would predict \(\sqrt{1-(v/J)^2}=0.620893\) at \(s=\pi/2,\ v=0.6\). Its inferred massless material speed would be 0.765408. These differences persist as the momenta decrease. The spatially inclusive rod gives the same limiting velocity and time dilation as the packet and clock. This agreement uses the pre-existing common rest-time standard.

## Regional modular transformations

For any fixed finite material ball \(B\), \(U=U_B U_{\bar B}\). On its support the **joint** modular Hamiltonian is \(K_B=U_B(K_{q,B}+K_{f,B})U_B^\dagger\), with the scalar term displaced to the selected mean. Neutral flavor charges commute with this dressing and with the mean displacement. Consequently all their joint modular correlation functions at fixed material \(B\) are independent of \(s\), exactly at finite cutoff. This is a physical prediction for a specified observable in the joint algebra. It does not say that every bare fermionic observable is a free conformal primary.

In the continuum vacuum of each massless relativistic field the sphere flow has \(dt/d\sigma=\pi R/c\) at the center of its time-zero ball of material radius \(R\). The scalar result uses the conformal stress tensor and local interior flow. For the scalar fluctuations \(c_q=2\sqrt{\kappa/M}\). For the Dirac field \(c_f=1\). At the specified \(\kappa/M=1/4\), both flows define a common flat motion on the transported joint algebra. A displaced scalar transforms about its selected mean. Changing \(\kappa/M\) generally splits the two time calibrations while preserving the microscopic shift symmetry. Equality of these limiting speeds was supplied through the Hamiltonian parameters. [Vacuum modular motion in a ball](https://arxiv.org/abs/1102.0440)

At fixed material \(R\) the strain-dependent rod would instead assign proper radius \(R/J\), hence center modular clock slope \(\pi R/J\). We checked the strain comparison independently on a 65-site *material* ball. We computed its actual Wilson sea projector, restricted and diagonalized it, and applied the exact joint reduction above to a flavor charge \(O\) smeared about the center. At modular parameter 0.18 the normalized, connected half-strip correlation \(\operatorname{Tr}(\rho^{1/2}O(\sigma)\rho^{1/2}O)_c\) was **0.926047 at every strain**. Rescaling the flat-calibrated modular clock \(\sigma\mapsto\sigma/J\) gives 0.909063 at \(s=1.2\) and 0.896126 at \(s=\pi/2\). This is a finite-ball comparison of the same regional observable. The local center-lapse formula is the separate continuum prediction.

**Bare matter is a different algebra.** After tracing \(q\), the physical fermion state is a mixture over correlated site phases. The on-site densities keep their exact correlations, whereas the one-body coherence between nearest neighbors is multiplied in magnitude by \(e^{-\gamma^2 V_e/2}\). For one measured pair of spinor components the true connected density correlation is \(-0.0108395\). Wick reconstruction from the actual physical two-point matrix would give \(-0.0091137\). Thus a covariance logarithm alone cannot determine the bare matter modular generator.

We computed the complete 256-dimensional density matrix of one physical flavor (all four spinor components on each of two adjacent stations). If a matrix element of the reduced Slater state transfers \(d\) particles to the right station, tracing the acoustic field multiplies it by \(e^{i\gamma s d-\gamma^2 V_e d^2/2}\). Exact diagonalization gives a normalized half-strip correlation of the number difference of **0.978838** at every strain, versus **0.973023** for the same two-station charge under joint modular flow. The Wilson covariance uses a period-48 torus and the acoustic variance its bulk value. This discrepancy demonstrates the algebra dependence at the lattice scale. No bare-fermion large-ball continuum modular convergence is inferred.

In the earlier critical Wilson control the designated matter bits were independently maximally mixed and the separate test ports were empty. Its matter-only modular action is exactly trivial on the support. Its nontrivial conformal vacuum modular motion belongs to its transported geometry-carrying sector. This is another reason to specify the regional algebra before attributing a lapse to a successful entropy-scaling experiment. [Previous control and its matter marginal](../../stationary-scaling/control/README.md)

Run `python -B investigations/emergent-geometry/collective-geometry/common/compare.py` from the workspace root with NumPy, SciPy and threadpoolctl. [Implementation](compare.py) · [Numerical outputs](results.json)
