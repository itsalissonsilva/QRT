# What native transport carries across neighboring BCC apertures

A lossless propagator carries the inner products of incoming beam modes exactly. It can also change the transverse separation of their centroids. Neither fact specifies the exterior completion of an observer at the output aperture. The observer must say which *field modes* can now be read. For the BCC vacuum these modes have identifiable entangled partners. Their overlaps can be computed from the native Hamiltonian before evaluating either the entropy or the optical area.

## Optical and statistical transport have different invariants

Before a caustic, write the linearization of a Hamiltonian ray transfer in transverse canonical coordinates as \(S=\bigl(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\bigr)\). Hamilton's equations imply \(S^{T}JS=J\). For initially parallel rays with common initial transverse momentum, the displacement of the centroid varies as \(q_f=A q_i\); in physical orthonormal screens the area ratio is \(|\det A|\). Parallel transport of screen axes, physical endpoint normalization and a common affine clock are understood. Point-source launches use the corresponding \(B\) block instead. Phase-space volume is preserved even when this two-dimensional projected area changes. For example a linear isotropic optical tidal tensor \(R_{a k b k}=\kappa\delta_{ab}\) gives \(A=\cos(\sqrt{\kappa}\,v)I_2\) with \(A(0)=I,A'(0)=0\). Composing these transfers imposes no requirement on a matter entropy. The preceding native BCC work measured the Jacobi map from ray positions and price-orthonormal screens in a specified sharp-register sector. [Native optical experiment](../../gravitation/null-focusing/optical/null_geometry.md) · [Symplectic ray-bundle transfer](https://arxiv.org/abs/1811.10917)

At a quantum regulator let a complete unitary \(U\) carry a state, receiver algebra, constraints and energy observable all together. Conjugation bijects the feasible extensions and preserves the spectra of the complete and restricted states. Their optimized conditional entropy is therefore invariant. A physical aperture which remeasures local fields at a fixed proper resolution is a different operation; its mode subspace can gain or lose components as a pencil focuses. On a flat screen a wave-number band \(\mathcal B\) and spatial aperture \(P\) have the exact overlap trace \(\operatorname{Tr}\,1_P\Pi_{\mathcal B}1_P=r\,|P|\,|\mathcal B|/(2\pi)^2\) for \(r\) flat polarizations. This follows by evaluating the Fourier projector on its diagonal. It is an effective number of modes, and distinct occupation spectra can have that same trace. Transporting \(\mathcal B\) with the beam also differs from resetting it in the local outgoing frame. The null-plane modular translations carry fields along individual generators and give a valuation across pencils under the vacuum hypotheses. They alone select neither an outgoing aperture in transverse phase space nor its matter occupancy. [Null modular translations and vacuum Markov property](https://arxiv.org/abs/1703.10656)

## Which added modes can increase exterior statistical availability?

Work at a finite regulator with a common uniquely selected pure complete state, including a unique native ground state at its original budget. For two nested matter readouts \(M\subset MD\) of this state,
\[
 C_{MD}-C_M=-S(D|M).
\]
Thus newly accessed independent mixed modes give a negative change. A positive change for the same orientation indicates that the added subsystem has negative conditional entropy. This follows from the chain rule and the selection of the complete state. With nonunique optimizers one must also subtract \(H_M^*-H_{MD}^*\), the difference of maximal global entropies. For a state change plus newly admitted modes, subtract the change of entropy on the carried old receiver as well. If both entering modes and departing modes exist, their conditional entropies enter with opposite signs relative to the common retained modes. This finite identity avoids assuming that increasing optical area always means adding matter modes. [Pure-state selection](../../statistical-mechanics/optimal-completion/vacuum.md) · [Nested optimization](../../statistical-mechanics/regional-composition/markov.md)

**Exact extremal criterion in a Slater vacuum.** Let \(P=1_{H<0}\) be the occupied one-particle projector, \(E\) the observed one-particle subspace projector, \(C=EPE|_E\), and \(X=(1-E)PE\). Drop eigenvalues \(0,1\) of \(C\) when counting its mixed modes. Purity gives \(X^\dagger X=C(1-C)\). For \(Cu_i=\nu_i u_i\) with \(0<\nu_i<1\), the vectors
\[
 w_i=Xu_i/\sqrt{\nu_i(1-\nu_i)}
\]
are orthonormal in the exterior. The covariance on \((u_i,w_i)\) is
\[
 \begin{pmatrix}\nu_i&\sqrt{\nu_i(1-\nu_i)}\\ \sqrt{\nu_i(1-\nu_i)}&1-\nu_i\end{pmatrix}.
\]
To obtain its lower row use \(P^2=P\), which gives \((1-E)P(1-E)X=X(1-C)\). Each such two-mode state is pure and independent of the remaining modes. Admitting the partners for a subset of eigenmodes raises the optimized completion by \(\sum_i h_2(\nu_i)\) on that subset. Here \(h_2\) uses natural logarithms.

In particular, when all \(m\) observed modes are mixed, the upper bound for the gain on adding any \(m\) orthogonal receiver modes is \(S(M)\). Equality requires \(S(MD)=0\), hence \(M\oplus D\) must be invariant under \(P\). Thus \(D\) contains \(\operatorname{ran}X\), and equality of dimensions forces \(D=\operatorname{ran}X\). The converse follows from the two-mode decomposition. Perfect capture of partners is sufficient and necessary for this extremal gain. Partial capture can also give positive gain; its value then requires the covariance of the added modes and their remaining correlations.

The partner transfer can be measured without fitting an area response. For a gapped quadratic Hamiltonian at zero chemical potential \(X=-(1-E)\operatorname{sgn}H\,E/2\). Energy-resolved native field propagation supplies \(\operatorname{sgn}H\). Define the fraction captured by a receiver with projector \(D\perp E\) by
\[
 f_D=\|DX\|_{\rm HS}^2/\operatorname{tr} C(1-C).
\]
This fraction uses covariance across the two receivers; it is insufficient by itself to determine their conditional entropy. Our second choice of transfer is \((1-E)HE\) itself. This is the outgoing field combination created at first order in native hopping time by each incident local mode. It uses neither the occupied projector nor an entropy measurement to choose the receiving subspace.

A quantitative test uses the unweighted missed partner fraction \(\epsilon=1-m^{-1}\operatorname{tr}(W^\dagger D W)\), with \(W u_i=w_i\) and exactly \(m\) output modes. The entropy error satisfies
\[
 0\le S(M)-(C_{MD}-C_M)=S(MD)
 \le 2m\,h_2\big(\min\{\epsilon,\tfrac12\}\big).
\]
Indeed \(A_*=E+WW^\dagger\) reduces \(P\). Put \(A=E+D\) and \(C_A=APA|_A\). Then \(2\operatorname{tr}C_A(1-C_A)=\|[A,P]\|_{\rm HS}^2\le\|A-A_*\|_{\rm HS}^2=2m\epsilon\), since commuting with a projector retains only off-diagonal blocks of \(A-A_*\) with signs. The smaller of \(\lambda\) and \(1-\lambda\) is bounded by \(2\lambda(1-\lambda)\) at each covariance eigenvalue. Concavity of \(h_2\) on the \(2m\) modes gives the result. This error estimate applies to the tested Gaussian vacuum and finite receiver, with the dimension held explicit.

This gives a sufficient mechanism with operational criteria. Suppose an expanding receiver admits the partners of additional localized mixed modes with a known flat occupation spectrum. Count the additional modes independently at fixed proper angular and length resolution. The band propagation and the energy-sign measurement then bound the gain by the sum of their flat \(h_2(\nu)\)'s and the capture error above, provided the retained core and other seam correlations are accounted for. A continuum first variation needs the change of all errors to be of smaller order than the area perturbation after the chosen vacuum subtraction. Testing partner overlaps and occupation spectra uses field readouts independent of both the area and the candidate gravitational coefficient. This mechanism is sufficient and the general relational equation could also hold by a different mechanism.

## Three-dimensional BCC aperture experiment

We used the existing four-component Wilson–Dirac hopping matrices on the connected BCC component \(x=y=z\bmod 2\), with flat positive gain one, Wilson coefficient \(1/2\), periodic transverse lengths and one antiperiodic coordinate to remove the zero mode. The complete half-filled sea is pure and unique in this fixed geometry sector. The incident aperture comprises four equal-time stations, a \(2\times2\) square in the \(z=0\) plane, and all sixteen local fermion modes. Independent transverse fibers give the negative-energy projector restricted to this aperture and all candidate receiving sites. At period 24 the connected torus has 3,456 stations. The spin occupations of the aperture range from 0.1165 to 0.8835. [Native covariance solver](../../modular-theory/curved-modular-ball/code/vacuum.py)

In the table each *coherent* output consists of 16 orthogonal receiving modes. They are determined by the column space of the indicated matrix. Phases and spin information are retained. “All touching stations” collects 72 modes. The positive and negative \(z\) receivers are at equal times here; these are separate directional components of the native hopping and do not implement a full null cut.

| Added receiver | Partner weight captured | \(C_{MD}-C_M\) (nats) |
|---|---:|---:|
| Two laterally adjacent stations on the eastern edge | 0.00377 | −3.66775 |
| All 18 stations touched by native off-plane bonds | 0.93957 | −19.74988 |
| Coherent native hopping into both neighboring planes, \(\operatorname{ran}(1-E)HE\) | 0.93193 | **+4.05900** |
| Coherent native hopping into \(z=+1\) only | 0.46688 | −2.16941 |
| Coherent native hopping into \(z=-1\) only | 0.46688 | −2.16941 |
| Coherent energy-sign transfer captured on the same 18 stations | 0.93957 | +4.50077 |
| All ideal partners, from the projector identity | 1 | +7.39950 |

The bilateral native result was \(+4.02991,+4.05646,+4.05872,+4.05900\) nats at periods 8, 12, 16 and 24. The receiver and lattice spacing were kept fixed as the periodic box grew. At the largest size each singular direction of the bilateral receiver captured between 0.909 and 0.944 of its partner weight after whitening \(C(1-C)\). These are configuration-space properties of the actual three-dimensional sea. The native hopping strongly transmits the relevant statistical modes locally. Collecting every orbital at the receiving stations includes other modes whose entropy outweighs this gain. Coherent readout of the transported linear combinations is an interferometric receiver assumption, and no autonomous physical mechanism selecting that readout has been established. [Solver](partner_capture.py) · [All aperture measurements](partner_capture.json)

We also joined adjacent input apertures. Each input is on one \(z=0\) layer and the native outgoing columns lie on its two neighboring layers. The outgoing column space for a joined aperture is exactly the span of the outgoing columns of both pieces. For incident rectangles of \(1\times2,2\times2,4\times2,4\times4\) stations the bilateral gains were \(1.91115,4.05900,8.42792,17.67617\) nats. The forward-only changes were \(-1.30569,-2.16941,-3.81974,-6.44710\) nats. The \(2\times2\) bilateral receiver thus gained \(0.23670\) nats more than the sum for the two separate \(1\times2\) pieces, even though their flat geometric areas add. One reason that independent-patch entropy bookkeeping fails here can be tested before evaluating the entropy. After orthonormalizing the two receiving mode families separately, their largest mutual CAR anticommutator singular value is 0.30952 for the bilateral geometry and 0.69309 for forward-only selection. Thus the two families do not define independent fermionic tensor factors. The joint aperture must use its own joint Gram matrix. These equal-time baseline defects do not determine the derivatives of those defects under curved null transport. [Joined rectangles and CAR spectra](partner_capture.json)

There is an independent sign test for the single-direction result. The forward and backward receivers \(D_+,D_-\) have disjoint supports. Weak monotonicity gives \(S(M|D_+)+S(M|D_-)\ge0\). Consequently the mean of their two completion gains is at most \(S(M)-[S(D_+)+S(D_-)]/2\). The two directions are related by reflection of the flat model and give equal entropies and equal gains in this experiment. At period 24 their individual entropy is 7.94753 nats against \(S(M)=7.39950\), so the bound alone forces each gain below \(-0.54802\) nats. The actual value was \(-2.16941\). Both disjoint outgoing ports cannot separately purify the same incident receiver. The coherent bilateral output is a different subspace spread across both planes.

## The optical carrier is a different receiver

The original finite-flight BCC beam experiment launches positive-energy carrier wavepackets. In a half-filled reference vacuum of that same launch Hamiltonian an orthonormal finite set of such modes \(D\) has zero occupancy. If both the modes and the prepared sea evolve with a common number-preserving propagator, these carriers remain empty in the sea exactly. The probes are detected by adding particles in independent trials. For a smooth pure variation of the reference state and smooth normalized beam modes, the occupation of each empty mode is \(\|a_d(s)|\psi_s\rangle\|^2=O(s^2)\). A union of \(m\) such modes therefore satisfies
\[
 S(D)\le m h_2(\langle N_D\rangle/m)=O(s^2|\log |s||).
\]
Use subadditivity and concavity, or maximize the entropy at fixed mean number. For any disjoint receiver \(M\), \(|S(D|M)|\le S(D)\). Admitting or releasing a finite number of those beams thus carries zero *linear* conditional entropy. This proof also holds when a normalized pure state is entangled with further registers, provided the launch-mode annihilation condition holds. If the reference sea is filled using a different Hamiltonian from the launch projector, that condition must be measured.

We checked the carrier statement on a full BCC torus of 128 stations (512 spin orbitals). Four packets with distinct transverse centers and longitudinal carrier momentum were projected onto the actual flat empty band. The occupied sea and packets were propagated by the complete Hermitian native hopping for time 0.6 at contrasts \(0,+0.12,-0.12\), with sinusoidally varying midpoint gain for the two lens settings. In all three cases the summed occupancy of all propagated carrier modes in the propagated sea was below \(6\times10^{-30}\). This is a numerical check of the simultaneous unitary, not an entropy optimization at the lens energy. A physical filled-bank aperture or a local field on a null sheet samples other combinations of occupied and empty modes. [Carrier test and data](partner_capture.json)

## Test on an actual null receiver

For finite, unequal-time local fermion samples, form the one-particle columns \(W\) by pulling the physical readouts back with the native propagator. Their CAR Gram matrix is \(W^\dagger W\). Remove linear dependencies and use the orthonormal columns \(V=W(W^\dagger W)^{-1/2}\) on the remaining support. The physical aperture projector is \(VV^\dagger\), and its restricted vacuum covariance is \(V^\dagger P V\). For a fixed-rank receiver and a pure, selected Gaussian state the actual completion slope is
\[
 \dot C_M=-\operatorname{tr}\big[k\,\partial_s(V^\dagger P V)\big],
 \qquad k=\log[(1-C)/C]
\]
on the regular supports, including both state change and receiver motion. If a prepared response also adds or releases modes at a proper angular or spatial cutoff, use their oriented conditional entropies. The independent geometric comparison uses physical neighboring wavepackets to form \(\partial_s\log|\det D_{\rm Jacobi}|\) with the same generator labels. Partner overlaps and field readouts can reveal *how* the statistical signal was transported before defining a coefficient from its ratio to area.

In the ideal free relativistic vacuum on a stationary null plane the good fermionic components have transverse delta-function covariance. In Fourier variables the on-shell spinor flux numerator cancels the longitudinal denominator in the invariant mass-shell measure, leaving a transverse Fourier integral of a constant. Disjoint transverse smearing supports then give orthogonal, uncorrelated pencils in the vacuum. Their nontrivial half-ray entanglement is longitudinal on each generator. This is a consistency check on attempts to transfer the equal-time bilateral result unchanged to null-separated apertures. A finite BCC lattice or a changing optical expansion requires its own null receiver and regulator. [Free fermions on null pencils](https://arxiv.org/abs/1910.07594)

No entropy coefficient follows from the canonical optical propagator alone. The model now supplies two separate tests for a candidate common transformation. It must specify the physical receiving modes, including their occupancy and partners, and it must predict their conditional entropy transfer at the measured change of Jacobi area across different inputs. The bilateral finite-aperture result demonstrates the first mechanism in the native lattice. Recovering the fixed-volume gravitational equation still requires the second and the appropriate modular and geometric hypotheses.
