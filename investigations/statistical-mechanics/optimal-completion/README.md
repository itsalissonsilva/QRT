# Matter-conditioned vacuum completion and statistical focusing

We asked whether a physical rule can select the exterior of a matter preparation before its rods or entropy are read. A local matter source and the original energy budget give such a rule. In the axial conformal vacuum it selects a family on which an independent correlation measurement predicts the completion entropy and the independently measured stress predicts its null focusing. The transverse service area of the same system gives a different response. In the BCC model one can reconstruct the rods from the selected state, yet composition of adjacent preparations can change the entropy while all those rods stay fixed.

## 1. Physical selection at a pure vacuum

Let \(C_M\) be the maximum of \(S(\rho)-S(\rho_M)\) over global extensions in a specified physical sector, at the measured matter record and a specified upper bound on \(\langle H\rangle\). Apply a source \(B\) supported in the measured matter algebra. Prepare the unique ground state \(\psi_B\) of \(H-B\), release the source, and use the state's expectation of the **original** \(H\) as the energy budget. Any competitor has the same \(\langle B\rangle\) and cannot exceed this energy. Its expectation of \(H-B\) is therefore at most the ground energy. Equality forces the same state. In particular \(C_M=-S((\psi_B)_M)\). This applies at finite source strength. It specifies an experimentally interpretable preparation when that biased ground state is accessible. The numerical tests solve for the ground states directly.

There is also a result when energy slack leaves **many** feasible extensions. At a nondegenerate, finite-dimensional gapped vacuum \(|0\rangle\), let \(D=H-E_0\) on the excited subspace, \(q_i=(1-|0\rangle\langle0|)A_i|0\rangle\), and \(\chi_{ij}=2\operatorname{Re}\langle q_i,D^{-1}q_j\rangle\). For regular matter records with slope \(b\), the entropy maximum under an excess-energy allowance \(e s^2+O(s^3)\) selects the coherent tangent
\[
 \xi_*=D^{-1}\sum_i q_i(\chi^{-1}b)_i,\qquad
 e_*=\tfrac12 b^\mathsf T\chi^{-1}b .
\]
For \(e>e_*\), the remaining budget increases the maximum entropy at leading order by \((e-e_*)s^2|\log s^2|/\Delta\), where \(\Delta\) is the sector gap. A weak ground-state matter bias prepares precisely this coherent tangent. A noncommuting two-qubit maximum-entropy calculation and a cooling sequence check the prediction for an exterior observable. The asymptotic expansion assumes a fixed gap and regular records. A general gapless Lorentzian vacuum with finite energy tolerance remains an open case. [Theorem, proof and regulator limits](vacuum.md) · [Numerical check](vacuum_check.json)

## 2. What composes across patches

If \(B=B_1+B_2\), the joint list of matter records on the two supports suffices for the same variational certificate. This includes overlaps; agreement follows because one physical preparation supplies the data and the budget. At first order the cross-response matters. With a scalar record on each patch the residual record and residual susceptibility after the first measurement are
\[
 b_{2|1}=b_2-\chi_{21}\chi_{11}^{-1}b_1,\qquad
 \chi_{2|1}=\chi_{22}-\chi_{21}\chi_{11}^{-1}\chi_{12}.
\]
The additional minimum energy is \(b_{2|1}^2/(2\chi_{2|1})\). These are the block elimination formulas for the joint optimum. They give the same complete tangent in either measurement order.

For two neighboring BCC station mass records the first record alone predicted a change \(+0.041373\) in the second at three angular grid points. The two-source preparation actually gave \(-0.020502\). Including the residual selected the correct joint tangent. Four independently read transfer gains and one cross-seam correlation agreed within \(8.8\times10^{-12}\) in the three runs. Translating both source and receivers cyclically permuted the gains. These results test compatible composition with a shared Hamiltonian. Additivity of independently optimized patch entropies is a further property. [Joint calculation](sequential.py) · [Both orders and translated records](sequential.json)

We also optimized the earlier recovery experiment over alternative seam states. We fixed the **joint matter marginal and both complete one-station marginals**. At the original vacuum energy the joining deficit \(I(P_0:P_1)-I(M_0:M_1)\) is 1.086598 nats. With sufficient extra energy, its minimum is \(2.713\times10^{-6}\) nats, with a numerical primal–dual gap of \(3.2\times10^{-13}\) nats. A charge-preserving global extension realizes the alternative within that precision with excess energy 0.453633 in native units. It gives a transfer gain of 1.015505, compared with 1.248115 in the vacuum. The minimum energy needed to attain the alternative is bounded; the optimization over every intermediate global budget remains open. [Seam constraints, optimization and energy bounds](seam/README.md)

## 3. Which geometric records determine the entropy?

On the four-station BCC quotient the matter-optimal extension predicted the changes of all four native RMS gains from two-station matter tomography. At seven angular points the direct finite-source checks differed by less than \(2\times10^{-9}\). Conversely, for number-conserving one-body sources on that receiver, microscopic symmetries leave four first-order components visible to the gains and entropy. The gain response on these four components is numerically invertible. Thus the four raw measurements determine the completion slope on this particular source class. Reconstructing the symmetrized station metric already loses one of the components.

This converse also fails for a larger receiver even when all four raw gains are retained. On three stations we used sums of translated one-body controls that remove the alternating lattice mode before reading entropy. A linear combination found from the gain matrix alone leaves **every raw gain stationary to first order**. Its measured completion slope was \(-0.117840\) nats per unit source at five angular points and \(-0.115180\) at seven. On the latter grid all four independently differenced gain slopes had magnitude below \(5.3\times10^{-11}\). Four material spacings are the longest nonuniform wavelength here. This tests the proposed composition principle in this finite receiver and leaves its long-wavelength limit open. [Source algebra, rod reconstruction and union test](rods/README.md)

## 4. Statistical focusing under a physically selected deformation

In a separate model, localized changes to the native matter hopping on a connected \(3\times3\) tube select inhomogeneous half-filled ground states. Three overlapping intervals contain the full source and certify the same complete state. For cuts passing through the source, the gap at each finite lattice size still fixes the *first derivative* \(\delta C_M=-\delta S_M\). In the axial conformal limit the stress algebra selects an orbit of reparametrized vacua. The vacuum-calibrated longitudinal two-point chord determines the interval entropy on that orbit, with the projective stabilizer acting trivially. Two different finite sources chosen to have the same integrated axial travel time consequently give the same completion change for containing intervals in the conformal limit. Their interior matter covariances differ. The largest difference across four such intervals decreased from \(7.95\times10^{-6}\) to \(4.92\times10^{-7}\) nats over two lattice refinements. [Preparation, derivation and finite-bias test](focusing/README.md)

For a vacuum null cut on a line the first-order modular integral with vanishing far-end value and slope gives
\[
 c''(v)=-\frac{2\pi}{\hbar}\,\delta T_{vv}(v).
\]
On the tube, the entropy measurement comes from restricted matter covariances. The stress measurement comes from energy and its continuity current propagated with the original hopping Hamiltonian. Both are integrated over the same pencil. In a sequence of increasingly broad pulses occupying a decreasing fraction of the ring, the relative RMS discrepancy for the line equation fell from **7.24% to 4.91% to 3.40%** at axial lengths 256, 512 and 1024. The finite-circle equation also passed for a second, signed pulse. The finite lattice uses a time-reflection-symmetric chiral split of the equal-time interval entropy. These measurements support statistical focusing in the axial scaling limit. [Circumference correction, directional stress and source data](focusing/README.md)

The transverse transfer frequency supplies two pre-existing service rods in these same states. We fixed the area coefficient by comparing equal-volume intervals at two flat gains on the same tube. Both reference vacua are stable in the full system. The two flat reference entropies also enter the chord calibration. Near the peak of the positive pulse at length 768, the statistical response on the full pencil was **\(-0.083294\) nats**. The transverse prediction \(\eta_{\rm flat}\delta A\) was **\(+3.78\times 10^{-7}\) nats**. In a separate fixed-volume slab whose receiver contains the whole drive, the measured change was \(+0.02841570\) nats, the longitudinal chord predicted \(+0.02841610\), and the transverse price predicted \(+6.99\times10^{-9}\). The area meter responds to local hopping energy, whereas the completion follows the conformal change of separation. Their different derivative orders explain why a single local area coefficient fails. The tube has a gapless axial channel and gapped transverse excitations. It supplies neither a three-dimensional optical screen verified by null transport in all directions nor a round fixed-volume ball. [Meter, normalization and measured profiles](focusing/README.md)

![Measured statistical focusing and transverse-area response on the same axial null receiver at three resolutions.](focusing/focusing.png)

The continuous curve in panel A comes from matter entropies. The points come from the independently propagated energy and current. The dashed curve uses the flat area calibration. Panel B compares both predictions with the traveling stress over the full sampled cut window. [Plot source](focusing/plot_focusing.py)

## 5. Consequence for the relational equation

For a true Lorentzian null congruence with initially vanishing expansion and shear about the flat reference, linearized optical focusing gives \((\delta a/a_0)''=-\delta R_{kk}\). If the independently normalized completion **per unit reference area** equals \(\eta\,\delta a/a_0\) on the same pencil, statistical focusing would give \(\delta R_{kk}=2\pi\,\delta T_{kk}/(\hbar\eta)\). Agreement of second derivatives implies agreement of the responses only after fixing both affine integration constants. The coefficient must be common to the null directions and preparations being compared.

In a common \(3+1\)-dimensional flat-background sector, validity for all null directions would imply \(\delta R_{\mu\nu}-\kappa\delta T_{\mu\nu}=\phi g_{\mu\nu}\), with \(\kappa=2\pi/(\hbar\eta)\). Conservation of physical stress and the contracted Bianchi identity fix \(\phi-\delta R/2\) to an integration constant. This yields the linearized Einstein equation up to the cosmological term. Separately, on a fixed-proper-volume spatial ball with the shared modular and curvature lapse, \(\delta C_M=\eta\delta A|_V\) and \(\delta A|_V=-2\pi\delta\mathcal C_{\rm spec}[w_B]\) give the original relational equation with its stated sign. A characteristic derivation for a ball must also retain its bulk trace term where applicable. Neither the axial chord identity nor successful preparation of an optimal exterior establishes the optical-area or ball premise. [Regional patch theorem and its curved-limit hypotheses](../regional-composition/patches.md) · [Fixed-volume and null arguments](../regional-composition/README.md)

The unresolved physical question is whether the matter-conditioned optimum in a system with two propagating transverse directions transports the area of a genuine null pencil with this same normalization. In such a system the transverse Jacobi map could be inferred from neighboring rays, independently of both entropy and microscopic transfer amplitudes. The tube and station results identify which of those observables the present tests actually constrain.

## Reproduction

From the workspace or the extracted archive, run the following with Python, NumPy, SciPy and threadpoolctl. The verifier copies the solvers and their two shared model modules to a temporary directory, regenerates all eleven numerical records and compares them with the supplied data. [Verifier](verify.py) · [Run record](verification.json)

~~~powershell
python investigations/statistical-mechanics/optimal-completion/verify.py
~~~
