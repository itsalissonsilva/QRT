# A common response of a matter bank and an independently priced transverse simplex

A spin selection rule gives an exact elementary correspondence. Ordinary hopping to an occupied neighboring site measures the singlet component of a pair. In an equilateral three-site reference, the sum of the three singlet projectors is also the only nonconstant part of the regional modular Hamiltonian. Independently measuring the three transfer costs and reconstructing the triangular Gram consequently predicts the **first variation of the complete matter-bank entropy** for arbitrary state tangents. The spin correlations determining the transfer amplitudes participate fully in the preparation.

## The transfer experiment and its statistical generator

Three singly occupied spin-\(1/2\) orbitals form a transverse face \(M\). Each site admits empty and doubly occupied auxiliary charge states during a physical readout. On fresh preparations apply the same directed spin-independent tunnelling pulse of amplitude \(t_0\), with the output resolving one hole and one on-site double occupation. The single on-site spatial orbital admits only the spin singlet. Fermion anticommutation, including interference between the two transfer paths, gives the *operator* equality on the singly occupied input
\[
 T_{ij}^\dagger T_{ij}=2|t_0|^2 P^{(0)}_{ij},
 \qquad P^{(0)}_{ij}=\tfrac14-\mathbf S_i\cdot\mathbf S_j .
\]
Consequently the leading success probability is \(J_{ij}^2\,dt^2\) in units \(\hbar=1\), where \(J_{ij}^2=2|t_0|^2p_{ij}\) and \(p_{ij}=\langle P^{(0)}_{ij}\rangle\). A triplet is blocked by antisymmetry. The amplitudes for the two spin components have to be added coherently. A spin-resolving, incoherent pair of measurements would define a different service. Charge resolution and tunable site merging to distinguish singlet and triplet sectors have experimental precedents. [Greif et al.](https://arxiv.org/abs/1212.2634)

We use the existing inverse transfer-rate rod convention at a common physical clock. A unit calibration at \(|t_0|=1\) gives \(r_{ij}=J_{ij}^{-1}\); equivalently fix the time to reach a specified small success amplitude and take its linear-onset limit. The three rods determine a Euclidean simplex whenever the triangle inequalities are strict. With vertices \(0,1,2\) its oriented basis Gram has \(G_{11}=r_{01}^2,\ G_{22}=r_{02}^2,\ G_{12}=(r_{01}^2+r_{02}^2-r_{12}^2)/2\) and \(A=\sqrt{\det G}/2\). The pulse, clock and price rule precede the entropy analysis. This is an operational direct-transfer price. Long-range transmission capacity or a global tensor-spectral price would require a different measurement.

Consider an \(SU(2)\)-invariant state also invariant under the permutations of the three vertices at the reference. The spin Hilbert space decomposes into a spin-\(3/2\) quartet and two spin-\(1/2\) doublets. Vertex permutations act irreducibly on the doublet multiplicity. Write \(L\) for the total spin-\(1/2\) projector. From the total spin Casimir and the reduced-state symmetry,
\[
 L=\frac23\sum_{ij\in\triangle}P_{ij}^{(0)},\qquad
 \rho_M=\frac{w}{4}L+\frac{1-w}{4}(1-L),\qquad
 w=\langle L\rangle=2p_{ij}.
\]
Thus \(K_M=-\log\rho_M=\mathrm{const}+\log[(1-w)/w]L\). Assume \(0<w<1\). Under a matter-selected pure preparation at its original measured energy budget the completion is \(C_M=-S_M\) when the physical source is contained in \(M\). At a finite gapped vacuum, for any smooth feasible preparation with \(O(s^2)\) original excess energy, \(\dot C_M=-\dot S_M\) holds even for a smaller record. The global entropy maximum is \(O(s^2|\log s|)\). Dots below denote first state variation, not a change in the allowed records. The resulting formula holds for perturbations breaking both reference symmetries.

At an equilateral triangle, permutation invariance and length homogeneity of degree two give \(\dot A/A_0=(2/3)\sum_{ij}\dot r_{ij}/r_0=-\dot w/w\). Hence
\[
 \boxed{\ \dot C_M=\eta\,\dot A,\qquad
 \eta=\frac{w\log[(1-w)/w]}{A_0}.\ }
\]
Equivalently, the pullback of the independently priced area differential to the quantum tangent space is the expectation differential of \(-A_0 L/w\). The negative of the matter modular generator and this pullback differ by a scalar after multiplication by the displayed coefficient. Neither \(K_M\) nor its eigenvalues enter the operational determination of \(G\). The calibration uses only the unperturbed regional spectrum (or the independent equilibrium spin-sector probability \(w\)) and the physical reference area. The coefficient is positive for \(w<1/2\), vanishes at an equiprobable reference, and changes sign on the opposite side. Thus exchange symmetry alone does not guarantee positive normalization. Anisotropic and off-diagonal perturbations are included; an area-preserving shear has zero completion slope by the operator identity. Away from the isotropic reference the same two operators need not determine entropy.

## A complete, responsive preparation

Each cell is a triangular prism of six occupied spins. The two three-site faces communicate through dynamical spin exchange. Set
\[
 H_{\rm cell}=J_F\sum_{\rm both\ faces}\sum_{i<j}\mathbf S_i\cdot\mathbf S_j
                  +J_R\sum_{i=0}^{2}\mathbf S_i\cdot\mathbf S_{i+3},\qquad
 J_F=-0.6,\quad J_R=1 .
\]
The intraface exchange favors aligned spins; the interface exchange favors an overall singlet. The finite model gives a unique singlet, gap 0.610427, full-rank face state, \(w=0.1655176\), \(A_0=2.6161122\) and \(\eta=0.1023517\) nats per service-area unit. All spins on both faces vary under a matter bias. The ideal spin Hamiltonian describes the resolved single-occupation manifold. It also has an exact finite energy implementation by letting exchanges conserve each site's occupation, imposing a sufficiently large finite penalty for charge defects, and enabling the spin-independent hopping as a calibrated measurement operation. Assigning identical finite penalties to defects preserves the symmetries. A separate check below instead leaves tunnelling always enabled.

Connect complete cells on a three-dimensional graph by
\[
 H=\sum_x H_{{\rm cell},x}+\tau\sum_{\langle x y\rangle}(1-\mathrm{SWAP}_{xy}),
 \qquad \tau=0.35 .
\]
Here SWAP physically exchanges the complete state of two identical composite units. This positive permutation interaction specifies transport independent of any particular reference vector or entropy. It is a finite, local interaction on the graph of cells. Microscopically a complete-cell exchange is a collective operation; a single pairwise spin hopping does not implement it. Keeping this assumption explicit is important to the exact composition theorem. The state \(|\omega\rangle^{\otimes N}\), where \(\omega\) is the cell ground state, attains every lower bound termwise and is the unique ground state. The gap is at least the isolated-cell gap. The full preparation is the ground state of \(H-sB\) with \(B\) a spin exchange or product of exchanges on the retained matter faces. Its native energy determines its admissible budget. The ground state can change the measured local singlet and transfer rates, and a two-cell source can entangle neighboring cells.

For a bank whose material split retains one triangular face from each cut prism, includes all spins of its interior prisms and excludes all spins of its exterior prisms, the reference marginal is a product of mixed face states and pure interior states. For any smooth pure state tangent the zero eigenvalues associated with the pure interiors acquire total weight \(O(s^2)\). Their entropies have zero first derivative at fixed regulator. On the initial support the modular logarithm is the sum of the separate face logarithms. Consequently
\[
 \dot C_{\rm bank}=\sum_{x\in\partial{\rm bank}}\dot C_{M_x}
                  =\eta\sum_{x\in\partial{\rm bank}}\dot A_x .
\]
This covers finite banks with many neighboring cuts and a single macroscopic half-bank when every split cuts a prism in its middle. Boundary area means the sum of the nonoverlapping, independently priced service faces at that resolution. A staircase interpreted as a spacelike solid may also have side faces; they require their own resolved apertures. Join seams have zero *first variation*, even for a source involving both sides of a seam. At finite bias the seam generally carries information. The result uses the same retained matter algebra when varying states. It permits different banks to be compared separately using the same physical protocol. First differentiate at each finite graph size. A uniform error bound for an infinite number of independently changing banks is a separate limit.

## Profiles and sewing check

The \(3\times3\times3\) periodic graph has 162 dynamical spins. A one-cell source produces a one-excitation tangent, whose exact resolvent and real-time evolution reduce to the one-cell internal gaps and the graph Laplacian. For a cell with local nonvacuum eigenstate \(\alpha\) the band is
\[
 E_\alpha(\mathbf k)-E_0=\Delta_\alpha+2\tau\sum_{j=1}^3(1-\cos k_j).
\]
We applied a single exchange on one face and a signed, anisotropic pair of exchange biases at distinct transverse and axial positions. We evaluated actual regional entropy, microscopic doublon amplitudes and the Gram determinant in the chosen states. At the central cell the completion slope for the first source was \(-0.0484141\) at release and \(+0.0275441\) at time \(0.83\). The different source gave \(-0.00239392\) and \(+0.00870077\) at those events. Across 120 source, time, position and time-derivative readouts the largest absolute discrepancy from the fixed \(\eta\) was \(5.94\times10^{-9}\) nats in the stated units; the area used direct Heron finite differences. Time derivatives of orders one and two were obtained by applying the original Hamiltonian to the tangent. The finite differences of the area use normalized local vectors reproducing that tangent. These are profiles in the native clock time.

An independent two-cell calculation diagonalized the full relevant singlet blocks at nonzero bias and traced out both rear faces. For the genuinely joint source \(P^{(0)}_{01,x}P^{(0)}_{12,y}+0.41P^{(0)}_{20,x}\), centered ground-state entropies gave \(\dot C_{\rm union}=-0.0477922950\), against \(-0.0477922937\) from the native prices. The mutual information grew to \(1.97\times10^{-6}\) nats at positive bias \(0.08\), and the centered derivative at step \(0.002\) was \(5.47\times10^{-10}\). The symmetry and gap ensure that for these scalar weak sources the sector calculation agrees with the global ground branch. Individual finite-bias entropy readouts on smaller receivers are entropies of the prepared state; a source crossing the seam uniquely certifies the *union's* finite-bias completion.

A robustness calculation keeps spin-independent hopping on throughout the preparation at half filling and finite charging \(U\). The charge-resolved pulse still obeys \(T^\dagger T=2P^{(0)}_{ij;\,11}\), now with both input sites singly occupied. The full Fock marginal contains extra charge eigenvalues. We record their effect on the calibration and two source responses at \(U/|t_0|=12,\ldots,192\). The spin theorem is exact on its stated manifold. [Strong-coupling test](charge_check.py) · [Charge and spin data](charge_check.json)

At the largest charging energy the complete prism contains 0.0003523 doublons on average. For the spin-exchange source the full Fock calculation gives a completion slope of 0.0835929 versus 0.0835038 using the spin calibration. A direct on-site charge bias has a smaller signal and a larger fractional discrepancy. At charging energy 12 its measured slope is −0.007078 versus −0.001019. Suppressing charge defects controls an absolute error in this example. It does not establish uniform relative accuracy on source directions whose leading spin response vanishes.

## Optical interpretation and remaining condition

For a physical Lorentzian sector with two commuting transverse Killing translations \(K_A\) which label the launch, \([k,K_A]=0\), \(g(k,K_A)=0\), and affinely geodesic \(k\), the \(K_A\) themselves are connecting Jacobi fields. Their proper optical area is precisely the square root of the determinant of their local priced Gram if the resource metric independently agrees with the ray metric. A stratified transverse face whose three side vectors connect those generators would realize the area measurement above directly. Under that further physical identification, the area and its successive-cut changes would inherit the same algebraic correspondence. It has not been shown for this magnet. The trajectories of propagating, dispersive composite excitations need not share the charge-transfer metric defined by the singlet readout.

There is a second independent limitation. The permutation magnet has gapped nonrelativistic excitations. Each complete local cell energy, shifted by its ground value, and each permutation term annihilate the vacuum. Their current commutators also annihilate it. The response of these complete-cell energy and current observables is therefore zero at first order, even where individual face entropies respond. Neither that clock time nor a transfer of spin charge is a Lorentzian boost, and these observations do not determine every possible strain stress. Deriving a vacuum null generator for the **same** physical bank, with nonzero local physical stress where the priced focusing is nonzero, remains essential. The positive result is a constructive symmetry and composition law for responsive transverse resource geometry. Equating it with null gravity would require both the optical and modular identifications.

There is a precise restriction on promoting this particular Schur identity directly to a faithful relativistic matter bank. At a regulated isolated vacuum set \(Q=1-|\Omega\rangle\langle\Omega|\), \(D=Q(H-E_0)Q\), and \(\chi(X,B)=2\,\mathrm{Re}\langle QX\Omega,D^{-1}QB\Omega\rangle\). Suppose all Hermitian operations on the retained algebra are available as weak sources; suppose also that the differential of the optical readout is the expectation differential of a Hermitian surface operator \(A\) in that same algebra. The desired equality implies \(\chi(K_M+\eta A,B)=0\) for each source. Taking \(B=K_M+\eta A\) forces \(Q(K_M+\eta A)\Omega=0\). A faithful matter marginal then implies \(K_M+\eta A\) is scalar on the complete matter space. If \(A\) commutes with strictly interior operators, its modular action there would be trivial. A genuine vacuum boost has nontrivial interior action. The prism has pure interior factors on the reference support and therefore avoids this contradiction. A jointly measured area operator on the complete relationships need not belong to the retained matter algebra. In that case only its projection in the susceptibility onto allowed matter sources is fixed; such a projection can have interior support. This is one reason to distinguish a boundary-service theorem from a Lorentzian modular Ward identity.

Run the following from the workspace with NumPy, SciPy and threadpoolctl.

~~~powershell
python investigations/quantum-transport/common-transport/micro/triangle.py
python investigations/quantum-transport/common-transport/micro/charge_check.py
~~~

[Symmetry, native transfers and transport solver](triangle.py) · [All source profiles and finite-bias records](triangle.json)
