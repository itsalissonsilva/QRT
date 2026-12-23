# The three deformation brackets and the energy resolution of native clock pulses

The occupied cubic Dirac band reproduces the spatial displacement in the normal–normal bracket and the Lie bracket of two orbital displacements on smooth packets. A spatially varying displacement also strains the hopping frame. The mixed displacement–energy bracket measures that strain, even in the continuum limit. In the full docking vacuum the equal-time bracket excites gapped latch modes. A physical time filter can suppress that signal while retaining the low-energy bracket. Static vacuum sewing still measures virtual transitions to the same modes.

## Which operations are composed?

The microscopic local energy pulse multiplies the onsite energy and each endpoint's half of its shared hopping term by \(f_i\). The full source convention subtracts the previously determined uniform charge threshold and includes latch and carrier energies. A uniform pulse rescales the actual evolution. A sequence applying \(f,g\) in the two possible orders measures the corresponding commutator at leading product order in the two durations. Time-smearing these drives is a different experimental operation examined below. [Native energy allocation](../../../statistical-mechanics/refinement/finitegap/README.md)

Magnetic translations shift carriers and attached latches together. A rigid cell translation maps the native energy pulse at \(f\) into the pulse at the translated \(f\), exactly, including occupation-dependent hopping, source terms and latch precession. For a periodic box a translation eigenphase changes by the Fourier momentum of the pulse. Taking its logarithm implements this rigid mixed algebra on states and transitions which avoid its branch cut. The full Hamiltonian and all its eigenstates need not be low energy for the discrete conjugation to be exact. A rigid translation can be detected on a localized state. Relabeling the input, probes and readout together would be a different experiment.

In the projected Dirac band, record the phase of translation by two material sites. Remove the node phase and divide its principal phase by twice the lattice spacing to measure an envelope momentum \(p_j/\hbar\). A coherently programmed spatial displacement on the band has the symmetric generator \(P[\xi]=\sum_j\{\xi^j,p_j\}/2\). The phases can be addressed by translation-sector resolution, multiplication by position weights and coherent synthesis on a finite mode space. This is an operational calibrator, with spatially extended matrix elements at finite cutoff. The native Hamiltonian supplies the local energy directly. No mechanism for translating every latch by an arbitrary fraction of a site has been derived.

Set \(D[\xi]=-P[\xi]\) for the chosen orientation of displacements and use positive \(H[f]\) for forward energy pulses. In flat continuum coordinates \(p=-i\hbar\nabla\), and \(P[\xi]=-i\hbar(\xi\cdot\nabla+\nabla\cdot\xi/2)\) on half-densities. The product rule gives
\[
 [D[\xi],D[\zeta]]=i\hbar D[[\xi,\zeta]],\qquad
 [D[\xi],H_e[f]]=i\hbar\big(H_e[\xi\cdot\nabla f]+H_{\mathcal L_\xi e}[f]\big).
\]
The second equation is for the first-order operator \(H_e[f]=\sum_a\alpha^a P[f e_a]\) in fixed spinor component axes; the velocity is included in the frame vectors \(e_a\). It follows by taking the vector-field Lie bracket of \(\xi\) with \(f e_a\). Spin connections and a rotating internal frame have their own transformation terms when present. For \(\xi=\xi(x)\hat x,\ f=f(x)\) in an initially constant frame of speed \(v\), the second contribution is \(-v\alpha^x P[f\xi'\hat x]\). It is an independently specified variation of the frame. A common dynamical relabeling would have to transport the operators carrying that frame and cancel this term with the corresponding sign.

For \(H=v\alpha^jp_j\) the normal–normal bracket in the same orientation is
\[
 [H[f],H[g]]=i\hbar D[v^2(f\nabla g-g\nabla f)]
 -\frac{\hbar^2v^2}{4}\sum_{ij}[\alpha^i,\alpha^j]\,\partial_i f\,\partial_jg .
\]
This follows directly from the Clifford product and symmetric ordering. Crossed gradients rotate the spinor. The orbital generators alone do not incorporate this lift to the internal frame. At unequal homogeneous hopping amplitudes the orbital coefficient generalizes to \(e_a^i e_a^j\), by the same Clifford anticommutator. It gives the cone relative to the clock used for the pulses; interpreting it as an inverse *spatial* metric requires an independently calibrated proper-time lapse. At finite cutoff the second-quantized operators satisfy \([d\Gamma(A),d\Gamma(B)]=d\Gamma([A,B])\). The tests act on fields and packets; normal-ordering constants or continuum central extensions cannot be inferred from them. [Crossed-gradient and inhomogeneous controls](../../../statistical-mechanics/refinement/deformation/README.md)

For this investigation we exchanged the two smooth profiles \(1.1+0.33\cos(2\pi x/L)\), \(0.84+0.46\sin(2\pi x/L)\) in each kind of commutator. There is no fitted velocity. The occupied-band dispersion fixes \(v=2\) in projected hopping units. We extracted \(\alpha^x\) from the derivative of the link Hamiltonian under a uniform phase (the current divided by \(v\)). All errors divide the norm of the residual on the packet by the norm of the native or programmed commutator on that packet.

| Cubic period | \(D,D\) | \(H,H\) | \(D,H\), lapse change only | \(D,H\), lapse and frame strain |
|---:|---:|---:|---:|---:|
| 32 | \(7.26\,10^{-5}\) | 0.15595 | 0.65407 | 0.002713 |
| 64 | \(4.68\,10^{-14}\) | 0.03752 | 0.68267 | 0.000690 |
| 128 | \(3.43\,10^{-13}\) | 0.009289 | 0.68972 | 0.000173 |
| 256 | \(6.84\,10^{-13}\) | 0.002317 | 0.69148 | 0.0000434 |

The near-spectral accuracy of \(D,D\) reflects the definition from the logarithm of a cell translation. The other native commutators use nearest-neighbor energy currents. Their signals multiplied by \(L^2\) approach nonzero values. General anisotropic operations on arbitrary microscopic latches have not been represented by this packet calculation.

## Vacuum excitation outside the matter band

Take the neutral half-filled vacuum in the bright/docked flux sector and two total-energy profiles \(f_i=\cos(qz_i),\,g_i=\sin(qz_i)\). Hold the box fixed while taking the first nonzero hopping coefficient. Write \(P_0\) for the subspace in which each site's two latches occupy their ground cloud at its given fermion occupation. The dressed low subspace \(P=P_0+O(t)\) is well defined at sufficiently small hopping in that box. The zero-hopping commutator vanishes as an operator; consequently its order-\(t\) leakage is independent of the order-\(t\) change of \(P\). Denote the commutator of the two complete smeared energies by \(B\).

The onsite energy is diagonal in its cloud eigenbasis and a hop excites its two endpoints with amplitude \(v_{rs}\), where \(r,s\) label excitations of the final empty and occupied sites. Their energy gaps are \(d_{0r},d_{1s}\), with zero for the local ground. Commuting an onsite energy past a hop gives \((f_i d_{0r}+f_j d_{1s})(g_i+g_j)/2\), times the original hopping matrix element. Antisymmetrizing gives
\[
 t\,v_{rs}\,(d_{0r}-d_{1s})(f_i g_j-f_jg_i)/2 ,
\]
up to the native orientation and fermionic hopping signs. The last factor is \(\pm\sin q\) on axial bonds and zero on transverse bonds. Thus the complete first-order commutator has no within-cloud matrix element and generally has nonzero exterior matrix elements.

Let \(N=L^3\), and let \(b\) be the flux-signed nearest-neighbor covariance in the filled band. For doubly excited endpoints only their common bond contributes; its probability of opposite occupation is \(1/2+2b^2\) by Wick's rule. For a single excited endpoint its two neighboring hop amplitudes subtract. The gauge-adjusted neighbor difference has mean occupation one and vanishing covariance with the central fermion. Its particle and hole contractions conditioned on the center each have weight \(1/2\). With no adjustable coefficient this gives
\[
 \lim_{t\to0^+}\frac{\|(1-P)B|0_t\rangle\|^2}{N\,t^2\sin^2q}
 =\underbrace{\frac{\sum_{r>0}v_{r0}^2d_{0r}^2+
                    \sum_{s>0}v_{0s}^2d_{1s}^2}{8}}_{0.0192002632}
 +\left(\tfrac12+2b^2\right)
 \underbrace{\frac14\sum_{r,s>0}v_{rs}^2(d_{0r}-d_{1s})^2}_{0.00007014717}.
\]
All amplitudes are obtained from the two four-dimensional onsite eigenproblems. Even the doubly excited contribution alone gives a strictly positive lower bound. The full root-mean-square coefficient equals 0.138712 at the first nonzero wave numbers of each of \(8^3,16^3,32^3,64^3,128^3\) to the precision shown. At \(128^3\) the *unscaled* RMS per square root of the number of sites, divided by \(t\), is 0.0068063. Smooth spatial profiles suppress absolute leakage, but its coefficient per unit displacement persists. The independent four-site antiperiodic ring sum gives \(0.00027751\) at \(t=.001\); full 1,536-state diagonalization gives \(0.00027719\). These statements use ordered limits. The theorem supplies no uniform-in-volume interacting band gap. [Previous latch matrix elements](../../../statistical-mechanics/refinement/finitegap/README.md) · [Perturbative block diagonalization](https://arxiv.org/abs/1105.0675)

Within the dressed low space,
\[
 P[F,G]P=[PFP,PGP]+PF(1-P)GP-PG(1-P)FP,\quad F=E[f],\quad G=E[g].
\]
At first order in \(t\), each individual *dressed* energy matrix element to a high cloud with only site \(j\) excited carries the difference \(t(f_i-f_j)v/2\), as the local energy denominator is also varied by the source. Double excitations on the same bond give a common difference of endpoint values for both \(f,g\); their antisymmetrized return contribution is zero. A nonzero single-site return uses distinct bonds meeting that site. For these two axial profiles the product of differences after antisymmetrization then has magnitude \(4\sin^2(q/2)|\sin q|\). Matrix elements of the resulting local operators are bounded, so the order-\(t^2\) *within-band intermediate-state correction* is bounded per site by a constant times \(t^2|q|^3\). This is an operator-density bound in this profile family. The unprojected final-state leakage computed above appears already at order \(t|q|\). The two comparisons concern different physical outcomes.

## Filtering the pulses before composing them

Use a weak external drive with a Gaussian time envelope of standard deviation \(\tau\), area one, in the interaction picture of the **full** native Hamiltonian. At first order in the pulse area the measured generator is \(F_\tau=\int dt\,G_\tau(t)e^{iHt/\hbar}Fe^{-iHt/\hbar}\). In the energy basis its elements acquire the factor \(\exp[-\tau^2(E_m-E_n)^2/(2\hbar^2)]\). Two weak drives compared in opposite orders give \([F_\tau,G_\tau]\) when their centers are phase-referenced with respect to free evolution (or equivalent controlled evolutions are synthesized). A free delay without phase compensation gives a different ordering experiment. The filters are applied to both physical pulses; all states remain in the calculation.

In a finite box with upper-to-lower spectral separation \(\Delta\), the high–low blocks are bounded in Hilbert–Schmidt norm by their raw norms times \(e^{-\Delta^2\tau^2/(2\hbar^2)}\). For a narrow lower bandwidth \(\omega_{\rm low}\), each low matrix element changes at most by its magnitude times \(\tau^2\omega_{\rm low}^2/2\) (where \(\omega_{\rm low}\) is in inverse time). This gives an actual window for hiding high real excitations without freezing the wanted transitions. It is a finite-box statement about pulses. A uniform three-dimensional interacting time window would require a separate low-energy spectral bound.

At \(t=0.0125\), the four-site ring has upper separation 0.753660 and lower width 0.076888 in units \(\hbar=1\). The six low states include the vacuum. The two-site detector measures the tangent of its actual reduced density matrix under the commutator; “trace speed” means \(\|\partial_\alpha\rho_R\|_1/2\) for the flow \(e^{\alpha B}\). Both banks contain latch registers.

| Pulse width | Vacuum leakage norm | Leakage norm for six inputs (Frobenius) | Two-site trace speed | Retained commutator norm |
|---:|---:|---:|---:|---:|
| 0 | 0.003421 | 0.009812 | 0.0019575 | 0.00049512 |
| 2 | 0.000305 | 0.001054 | 0.0001833 | 0.00052215 |
| 4 | \(1.48\,10^{-6}\) | \(8.88\,10^{-6}\) | \(8.28\,10^{-7}\) | 0.00052258 |
| 8 | \(2.53\,10^{-14}\) | \(1.95\,10^{-12}\) | \(1.35\,10^{-14}\) | 0.00052258 |

At width 8 the commutator computed entirely from the six physical low-to-low pulse blocks differs by \(6.18\,10^{-8}\) relative to its value with unfiltered low blocks. The lattice ring has special selection rules; the table does not give a generic cutoff distortion exponent. At three hoppings the raw and filtered results are in the archive. The very small trace speeds close to machine precision are upper-scale numerical diagnostics. The nonzero low commutator on excited inputs and its projected norm identify the operation that survives the filter.

### Equilibrium sewing is a different experiment

For the actual ground state of \(H+sF\), its source tangent contains amplitudes \(-F_{n0}/(E_n-E_0)\). Slow preparation can dress the vacuum via these virtual amplitudes. For the same adjacent cut we measured the logarithmic slope of \(\operatorname{Tr}\rho_R^2/\operatorname{Tr}\rho_{M_R}^2\) using the fixed native onsite matter decoder. Both numerator and denominator were differentiated by direct reduction of the full state. The low and high pieces of the tangent add linearly, and the archive records each separately. This is the physical full-register versus decoded-matter replica quotient on the original regional vacuum. A constrained maximum over global completions is another experiment. Consequently the suppression of real latch excitations in a time-resolved comparison gives no license to remove virtual contributions from an equilibrium replica derivative.

There is an exact source Ward identity behind this measurement. For a smooth finite-volume ground preparation choose a Hermitian adiabatic generator \(A_F\) such that \(-iA_F|0\rangle/\hbar=|\partial_s 0\rangle\) in the parallel-transport phase. Its ground-to-excitation matrix elements follow from the physical source and its energy denominators. For the cyclic swap \(S_R\) the derivative of its expectation in \(n\) actual copies equals \(i\langle[\sum_{\ell}A_F^{(\ell)},S_R]\rangle/\hbar+\langle\partial_s S_R\rangle\). The second term accounts for a transported receiver. Identical contributions supported entirely inside one bank commute through the swap when summed over copies; contributions entirely outside commute term by term. Hence the source slope can be expressed by terms crossing the specified cut for any physical decomposition of \(A_F\). Gauge freedom in \(A_F\) that leaves the state tangent unchanged leaves the measured sum unchanged. The state-dependent adiabatic response of a source is not a unique boost charge. For a conditional replica apply the identity to both swaps and subtract their logarithmic slopes.

The measured split is substantial. At hopping \(0.0125\) the low-state contribution to the static log replica ratio slope is \(-6.349\,10^{-9}\), the upper-state contribution is \(-1.73232\,10^{-6}\), and the total is \(-1.73867\,10^{-6}\). At hopping \(0.05\), the respective slopes are \(-4.9813\,10^{-7}\), \(-3.44639\,10^{-5}\), and \(-3.49620\,10^{-5}\). The upper states supply more than 98 percent of the latter slope. The full slope agrees with the previously reported symmetric-source calculation for this receiver. [Original independent source check](../../../statistical-mechanics/refinement/nativeward/README.md)

## Scope of the transformation claim

**A central phase with independent coherent and statistical readouts.** A one-dimensional free hopping control isolates a contribution that the one-body packet test cannot determine. On an antiperiodic chain of length \(L=0\bmod 4\), fill all single-particle states with \(h(p)<0\) for \(h(p)=-2(\cos p+a\cos3p)\). We use \(a=0,\ 0.075,\ -0.06\). The variation of the energy polarization \(\{X,h\}/2\) under free evolution fixes the total energy current \(h(p)h'(p)\) in the translation-invariant bulk. Its finite-range Fourier polynomial specifies implementable oriented hopping currents on the ring. Divide by the measured \(v^2=[2(1-3a)]^2\) to obtain a momentum calibrator \(p_c(p)\), equal to the offset from either Fermi point to first order. Use the positive momentum orientation \(P=-D\) in this paragraph. The two Fourier pulses transfer \(q=2\pi m/L\) and weight the source by half its endpoint sum. Their matrix elements are \(p_q=[p_c(p)+p_c(p+q)]/2\), \(h_q=[h(p)+h(p+q)]/2\).

For \(m>0\), write \(\delta=2\pi/L\). The vacuum expectation \(C_m=\langle[P(-q),H(q)]\rangle\) is exactly \(\sum_p(n_p-n_{p+q})p_q h_q\). Only the \(m\) particle–hole transitions at each Fermi edge enter. The right edge gives \(v\delta^2\sum_{\ell=1}^m[\ell-(m+1)/2]^2\); the signs of the energy slope and the occupation difference both reverse at the left edge, giving the same result. Thus
\[
 \lim_{L\to\infty}\frac{C_m}{v\delta^2}=\frac{m^3-m}{6}.
\]
The analogous energy–energy and momentum–momentum expectations vanish by reflection. The displayed limit is the two-chirality mixed central term of a single complex Dirac field on the circle. It comes from the filled quantum state in the physical microscopic trace. Normal ordering separates it from the generator of an ordinary displacement. An offset of the zero mode can change the term linear in \(m\); it cannot cancel the cubic term. This example measures the phase on the vacuum and does not establish the full Virasoro algebra on arbitrary states. [Lattice stress-tensor representations](https://arxiv.org/abs/hep-th/9312156)

For \(a=0,m=5\), the scaled coefficient is 16.648, 19.778, 19.986, and 19.9991 at \(L=64,256,1024,4096\), with limit 20. For the real operations \(P_{\cos}, H_{\sin}\) the vacuum phase of the commutator has half that magnitude and an orientation factor \(1/i\). The **excited** component \(\|(1-|0\rangle\langle0|)[P_{\cos},H_{\sin}]|0\rangle\|/(v\delta^2)\) falls from 1.215 to 0.000393 at those endpoint sizes. The two other band dispersions also reach the predicted coefficient within 0.0025. Directly exponentiating the real cosine and sine pulses in their four-step loop on \(L=32,\ m=3\) gives an interferometric phase divided by step squared of \(0.118845\) at step \(0.05\); the commutator predicts \(0.118806\). A coherent control can compare this path with a reference. A common scalar phase cancels from every normalized regional state and conditional replica. This demonstrates why coherence of alternative compositions and invariance of their sewn statistics are distinct tests. No one-dimensional area coefficient follows from this central term.

The rigid translation covariance includes the clocks and the rods exactly. The packet algebra yields an optical metric for the propagating sector, and resolves the extra strain required when displacing a fixed chart. Physical time resolution can remove material latch excitations from the measured low-frequency bracket. The angular and statistical tests must still determine whether the geometry-bearing relationships themselves implement the inverse strain under an arbitrary change of slicing and whether a single boundary operation generates the remaining vacuum response. Changing a uniform elapsed laboratory time remains observable. These results establish no complete hypersurface-deformation algebra or gravitational constraint on this lattice.

Run \(\texttt{python -B investigations/gravitation/transformation-charge/algebra/generators.py --write}\) from the workspace root. Python, NumPy, SciPy and threadpoolctl are required. [Solver](generators.py) · [Raw results](generators.json)
