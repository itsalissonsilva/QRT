# Reconstructing BCC rods from matter-conditioned vacuum preparations

A pure matter-conditioned preparation predicts the four transfer gains of the previous BCC station model. Its selection rule comes from a ground-state variational principle. In a physically specified sector there is also a converse: on local one-body equilibrium sources the complete four-gain record determines the matter-completion slope. Averaging the gains into the local spatial metric discards one response that the completion still detects.

## Preparation and observed algebra

We retain one Wilson spin copy, half filling, and the zero total cyclic-frame charge of the four-station \((4,2,2)\) quotient. Every station carries one shared frame. We keep the previous coupling \(g=1/4\), Wilson coefficient \(1/2\), antiperiodic axial twist and kinetic coefficient \(0.075\). The region \(M\) measures **all matter observables** at the adjacent stations 0 and 1, and no frame. This is a 16-dimensional matter Hilbert space. Fixed total particle number makes its reduced state block diagonal, with block dimensions \(1,4,6,4,1\). The 70 Hermitian block coordinates include the identity. The four independent instruments measure \(J_e=\sqrt{\langle(1+gC_e)^2\rangle}\) on the bundles of physical edges \(e=(x,x+1)\). Their strain dependence is computed from the original meter. [Station Hamiltonian and reconstructed star](../../../gravitation/boundary-charges/frames/README.md)

Let \(B=B^\dagger\) act only on those matter modes and prepare the unique selected-sector ground state \(\psi_s\) of \(H-s B\), for sufficiently small \(s\) within the finite gap. This can be approached by a slow source ramp from the native vacuum. Switch the source off before reading the original rods and energy on freshly prepared copies, using the instantaneous state at release. The branch is in equilibrium under the biased Hamiltonian before release. Its subsequent evolution under \(H\) is a different protocol.

Write \(m_s=(|\psi_s\rangle\langle\psi_s|)_M\) and \(e_s=\langle H\rangle_{\psi_s}\). Among *all mixed or pure states* in the chosen sector with the same matter record, \(\psi_s\) uniquely minimizes the original energy. Indeed \(B\) has the same expectation on that whole feasible set, and equality in the ground variational bound for \(H-sB\) implies support on its unique ground vector. At the measured budget \(\langle H\rangle\le e_s\) the exterior optimizer is consequently unique and \(C_M=-S(m_s)\) exactly. This specifies a physical selection protocol. A larger independently allowed energy budget or instantaneous matter pulse can have additional feasible extensions. An arbitrary matter source specified only by its first-order energy has no automatic claim to this optimum.

## Predicting the released rods from matter tomography

At zero source set \(D=H-E_0\), \(Q=1-|\Omega\rangle\langle\Omega|\), \(G=(D|_{Q})^{-1}\) on \(Q\). In a Hermitian orthonormal basis of all number-preserving two-station matter matrices \(b_a\), form columns \(W_a=Qb_a|\Omega\rangle\) and \(X_a=G W_a\). The matter response matrix and the least-energy global lift for a supplied matter reading \(y_a=\mathrm{Tr}(b_a\,dm)\) are
\[
 \chi=2\,\mathrm{Re}(W^\dagger X),\qquad
 v_{\rm opt}=X\chi^+y .
\]
This follows either by differentiating the ground equation, or by minimizing \(\langle v,Dv\rangle\) on normalized pure tangents subject to \(2\,\mathrm{Re}(W^\dagger v)=y\). The covariance of the matter record, the inverse excitation energies, and the physical embedding suffice. No rod or assigned \(\eta\) enters the lift. The predicted response is
\[
 d J_e=2\,\mathrm{Re}\langle\Omega|(1+gC_e)^2/(2J_e)|v_{\rm opt}\rangle .
\]
The calculation solves 70 projected linear systems and recovers 69 independent normalized matter coordinates at each tested angle grid. At seven angles there are 24,010 joint states. The largest absolute linear-solve residual is \(7.4\times10^{-12}\).

As an independent check, we diagonalized \(H\pm s B\), traced out everything except matter at 0 and 1, and supplied only the centered difference of those two measured matter density matrices to the predictor. We then evaluated the RMS transfer gains directly in both complete states. At \(s=0.001\) and seven angles a local Wilson mass gives adjacent gain slope \(+0.0007308742\). The largest discrepancy across the four gains is \(1.7\times10^{-9}\). For a complete Wilson bond load it is \(2.8\times10^{-10}\). These are finite-step held-out *state preparation* checks; the two sources lie within the declared input algebra.

The same formula distinguishes a native pulse that has excess energy above the optimal branch. For the original local clock commutator at 0, the leading original-energy costs \((e_s-E_0)/s^2\) at seven angles are \(0.0853471\) for the actual pulse and \(0.0487667\) for its matter-optimal lift at the same matter tangent. The difference \(0.0365804\) independently equals \(\langle v-v_{\rm opt},D(v-v_{\rm opt})\rangle\). The directly pulsed adjacent gain changes by \(+0.000527739\), while the matter-optimal branch predicts \(-0.000604218\). Thus the preparation decides whether matter tomography can predict the actual rods.

## A source class selected without geometric matching

Start with the full local number-preserving **one-body** source algebra on the four matter orbitals of \(M\). It has 16 real Hermitian directions and includes the Wilson mass, number, vector transfer and Wilson transfer. No slope or equality is used to choose this algebra.

Two symmetries of the shared-frame vacuum restrict its first-order scalar response. A station phase \(e^{-i\pi x/4}\) puts the axial twist on a single negative bond. An internal rephasing \(\mathrm{diag}(1,i)\) makes every Wilson matrix real. The spin chiral involution becomes \(\Gamma=\mathrm{diag}(\sigma_x,\sigma_x)\) on the two-station matter space. It anticommutes with each real one-particle bond, including its Wilson onsite shifts. Complex conjugation preserves the real many-body vacuum. In this same basis the particle–hole unitary \(c_i\mapsto\sum_j\Gamma_{ij}c_j^\dagger\) also preserves the half-filled Hamiltonian and the gain instruments. It acts locally on the station algebras. Therefore the gain and the matter-entropy response to a Hermitian one-body source \(h\) depend only on
\[
 \Pi h=\tfrac12\left(\mathrm{Re}\,h-\Gamma(\mathrm{Re}\,h)\Gamma\right).
\]
Here \(\mathrm{Re}\) is entrywise in the displayed real gauge. In the basis diagonalizing \(\Gamma\), the surviving real symmetric matrices have off-diagonal block \(2\times2\) and its transpose. There are exactly **four** real source components. Two site masses and the separate Wilson and vector hopping on their shared bundle span them.

These generators admit a direct composition interpretation if the signed elementary clock and local frame and matter phase operations are accessible. For \(P_x=(-1)^{n_x}\) the generator \((1-\mathrm{Ad}_{P_x})(1-\mathrm{Ad}_{P_y})H/4\) isolates the hopping across the bundle \(xy\), with its native multiplier \(1+gC_{xy}\). Arithmetic averaging over cyclic angle translations at \(x\) eliminates that cosine, yielding the bare hopping. A simultaneous orbital \(Z\) rephasing at the two ends, generated by the local number and mass phases, changes the sign of the vector hopping and preserves the Wilson hopping. Taking their half-sum and half-difference separates the two. This is a statement about the real generator span under signed pulse composition. Establishing adiabatic control with only an unaddressable autonomous Hamiltonian would require additional input.

On these four components the \(4\times4\) response to the four independently measured gains is nonsingular. In the fixed operator normalization used in the archive its condition numbers are \(79.9,35.6,58.4\) for \(3,5,7\) angles. Hence the differential of \(C_M\) factors through the **full material rod record** for the entire one-body family in these calculations. The symmetry reduction is exact. Invertibility is checked numerically at the stated regulators. For all 16 one-body coordinates the norm of the entropy response in the nullspace of the rod matrix was \(1.5\times10^{-13}\) at seven angles (source Hilbert–Schmidt normalization on the 16-state Fock space). This is a restricted noncircular realization of \(\ker D J\subset\ker DC_M\).

The resulting linear functional is a covector on the individual rods. For example at seven angles \(dC_M \simeq -122.32\,dJ_0-107.96\,dJ_1+150.68\,dJ_2-107.96\,dJ_3\). Its entries come from the independent matter and transfer responses. Their signs and resolution dependence preclude interpreting this inversion by itself as an area density.

## Fixed proper metric and fixed volume

The original finite station readout assigns \(j_x=(J_{x-1}+J_x)/2\), local metric \(h_{ab}=j_x^{-2}\delta_{ab}\), and transverse proper area per unit material area \(j_x^{-2}\). The intrinsic volume of two station cells in this convention is proportional to \(j_0^{-3}+j_1^{-3}\). Their common flat reference has equal \(J_e\). The alternating material profile \(dJ_e=t(-1)^e\) holds **all four** \(j_x\), their area readings and their volumes fixed. This profile is determined entirely by the nullspace of the existing averaging rule.

To prepare it, invert the four physical gain channels above and normalize the local Hermitian source to unit Hilbert–Schmidt norm on the two-station Fock space. This choice uses no entropy or focusing coefficient. The ground preparation selects an optimal extension exactly as for the simple mass test. The independent finite-state derivative gives the last column.

| Angular points | \(t\) | Predicted \(dC_M\) at fixed star metric | Direct \(d[-S(m_s)]\) at \(s=0.001\) |
|---:|---:|---:|---:|
| 3 | \(9.3894\times 10^{-7}\) | \(+0.0615570\) | \(+0.0615570\) |
| 5 | \(4.1711\times 10^{-4}\) | \(+0.1235461\) | \(+0.1235461\) |
| 7 | \(5.0482\times 10^{-4}\) | \(+0.1233238\) | \(+0.1233238\) |

Thus no finite coefficient \(\eta\), calibrated independently or otherwise, can make the completion proportional to a response calculated solely from these stationary star areas on this family. The alternating wavelength is two station spacings. This experiment does not resolve a smooth Lorentzian null screen, a moving receiver, or a geodesic three-ball; an observable sensitive to the ordering of the individual links can detect the preparation. The distinction between the statistically complete raw rods and the coarser local metric is essential.

A separately declared larger source class allows every number-preserving local Hermitian matter matrix, including interactions beyond one-body controls. Its rod-null directions have a nonzero completion slope even when all raw gain slopes vanish. A direction obtained by projecting the entropy covector onto this nullspace gives \(|dC_M|=0.005014\) at seven angles. This is an algebraic diagnostic using entropy to choose a maximal witness. It is separate from the alternating preparation above, which was chosen only from the rod instrument. Neither finite result establishes a continuum focusing law. The prepared low-energy sector, admissible source bandwidth, regional matter stress, and observer transports would have to be derived to make that claim.

## Joining translated proper patches without the alternating mode

Translate the two-station patch \(01\) by one physical station to \(12\). Translation is an exact symmetry of the original twisted Hamiltonian in its uniform-flux gauge. The reduced-resolvent energy norm and the matter constraint transform together, so translated preparations select translated optimizers. A source on a smaller region and every larger matter record containing it select the same prepared ground state when they use its actual minimum energy.

There is a further exact compatibility property. Take \(B=B_{01}+B_{12}\) supported on the union. Among global states reproducing the **two actual overlapping marginals** of the ground state of \(H-sB\), the biased term has the same expectation. At the released state's original energy budget the unique feasible state is again that ground state. This constructs an optimizer selected by the jointly applied local sources. Separate one-patch optimizations with one of the two marginals forgotten can have different minima. Compatibility of these jointly prepared records does not prove independent recovery of both patches from unconstrained matter.

We tested whether the two-site factorization survives this union for a class chosen in advance that removes the alternating mode. On the three-site receiver \(M_{012}\) allow exactly the four one-body profiles
\[
 M_0+M_1,\quad M_1+M_2,\quad T^V_0+T^V_1,\quad T^W_0+T^W_1,
\]
where \(M\) is the Wilson mass and \(T^{V,W}\) are the vector and Wilson hoppings. Every source has the filter \(1+\text{translation by one station}\). It has no momentum \(\pi\), irrespective of the response. Linear translation covariance also excludes \(\pi\) in the gain signal. Thus the four gain slopes resolve at most three components, the uniform and the two real first-harmonic components. The computed rank is three. We take the unique normalized source combination in the kernel of this gain matrix and fix its sign by making its largest-magnitude coefficient positive. This construction sees no entropy information. All four raw gains, all star metrics and their fixed-cut volumes are stationary at first order.

| Angular points | Nonzero raw-gain singular values | \(dC_{M_{012}}\) | Independent finite entropy difference |
|---:|---|---:|---:|
| 3 | 0.000246, 0.000194, 0.0000243 | \(-0.0154612\) | \(-0.0154612\) |
| 5 | 0.002579, 0.002165, 0.000209 | \(-0.117840\) | \(-0.117840\) |
| 7 | 0.002236, 0.001880, 0.000155 | \(-0.115180\) | \(-0.115180\) |

At seven angles the direct centered gain differences at step \(0.0005\) are below \(5.3\times10^{-11}\) in magnitude, and \(d[-S(m_s)] =-0.115180191\). The finite-system statistical selection and translation of patches are sufficient for a constructive equilibrium preparation. The raw-price factorization on one patch does not propagate to their union. This control rules out loss of the alternating lattice mode as the sole explanation of the union result. Its nonzero first harmonic still has wavelength four material spacings; it supplies no continuum, tilted-screen or long-wavelength boost test. [Control solver](bandlimited.py) · [Three-angle data](bandlimited_d3.json) · [Five-angle data](bandlimited_d5.json) · [Seven-angle data](bandlimited_d7.json)

## Reproduction

Run each command from the workspace root with Python, NumPy, SciPy and threadpoolctl. They use the earlier station module for its Hamiltonian and cyclic-frame construction.

~~~powershell
python investigations/statistical-mechanics/optimal-completion/rods/optimal_rods.py --angles 3
python investigations/statistical-mechanics/optimal-completion/rods/optimal_rods.py --angles 5
python investigations/statistical-mechanics/optimal-completion/rods/optimal_rods.py --angles 7
python investigations/statistical-mechanics/optimal-completion/rods/bandlimited.py --angles 3
python investigations/statistical-mechanics/optimal-completion/rods/bandlimited.py --angles 5
python investigations/statistical-mechanics/optimal-completion/rods/bandlimited.py --angles 7
~~~

[Solver](optimal_rods.py) · [Three-angle data](rods_d3.json) · [Five-angle data](rods_d5.json) · [Seven-angle data](rods_d7.json)

