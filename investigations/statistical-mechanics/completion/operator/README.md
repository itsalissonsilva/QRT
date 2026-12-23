# Quantum completions, measured information and virtual equilibrium

A regional completion weight can be a positive operator with off-diagonal matrix elements. Two physical inputs determine it: the rule identifying compatible preparations and the ensemble on those preparations. A count alone supplies the first input only in a special class. Three finite systems below distinguish a genuine quantum weight, its variational meaning and its possible identification with an independently measured area coefficient.

## 1. Composition and selection of the complete reference

At a finite regulator let \(V:\mathcal H_{\rm adm}\to\mathcal H_B\otimes\mathcal H_E\) be the embedding determined by the microscopic compatibility rule. Examples include conservation of an ordinary excitation during a port swap, local spin fusion, or the legal interlock of an assembled interface. Let \(d=\dim\mathcal H_{\rm adm}\). Choose a weight \(T\geq0\) on the domain by a physical preparation, for instance \(I_{\rm adm}\) for uniform mixing in an accessible shell, \(e^{-\beta H_{\rm adm}}\) for a bath at measured inverse temperature, or the low-energy filter of a known Hamiltonian for vacuum preparation. For the readout \(\mathcal N(\rho)={\rm Tr}_E V\rho V^\dagger\), define
\[
 W_B=\mathcal N(T),\qquad
 \langle u|W_B|v\rangle=\sum_e\langle u,e|VT V^\dagger|v,e\rangle .
\]
Diagonal entries measure the weight passing both the global physical filter and a local rank-one preparation test, summed over exterior outcomes. Superposition probes determine the off-diagonal entries by polarization. The unconditioned regional state has distribution \(W_B/{\rm Tr}\,T\), giving \(K_B=-\log W_B+(\log{\rm Tr}\,T)I\) on its support. This follows from the Born probabilities of the two filters. Inferring \(T\) from the desired regional density matrix would void the construction. Neither the physical compatibility space nor its dynamics, by itself, selects a uniform complete ensemble. The exchange and fusion examples below specify the filters first and calculate the resulting regional state independently.

Consistent \(W\)'s obtained from one \(T\) obey the unnormalized partial-trace law on inclusions. Their logarithms need not obey an additive gluing rule, since partial trace and operator logarithm do not commute. A local compatible-rank projector can lose exterior overlap amplitudes even when it has exactly the correct support.

One physical ensemble-selection criterion is exact. Suppose native reversible moves on the shell occur at positive state-independent rates, giving \(\dot\rho=\sum_j c_j(U_j\rho U_j^\dagger-\rho)\). A stationary density obeys \(0={\rm Tr}(\rho\dot\rho)=-\tfrac12\sum_jc_j\|[U_j,\rho]\|_{\rm HS}^2\). If the moves act irreducibly on the shell, their commutant is scalar and the unique stationary ensemble is \(I_{\rm adm}/d\). This derives the tracial filter for that mixing experiment even when \(\mathcal N(I_{\rm adm})\) has unequal eigenvalues. Reducible dynamics can retain sector probabilities and multiplicity states, while a closed ground-state preparation uses a different filter altogether.

## 2. The entropy selected by constrained completion

**Theorem.** Take the physical tracial shell reference \(\sigma=I_{\rm adm}/d\) and let \(r_0=\mathcal N(\sigma)\). For any reachable marginal \(r\), the maximum conditional entropy of its physical completions is
\[
 \begin{aligned}
 S_{\max}(E|B;r)
 &=\max_{\mathcal N\rho=r}\{S(V\rho V^\dagger)-S(r)\}\\
 &={\rm Tr}\,r\log W_B-\Delta_{\rm rec}(r),\\
 \Delta_{\rm rec}(r)
 &=\min_{\mathcal N\rho=r} D(\rho\Vert\sigma)-D(r\Vert r_0)\ \geq 0,\qquad W_B=\mathcal N(I_{\rm adm}).
 \end{aligned}
\]
Indeed isometry preserves entropy and \(D(\rho\Vert I/d)=\log d-S(\rho)\). Substitution into the constrained optimum gives the formula. Data processing gives its sign. The minimum is attained by compactness. Equality holds precisely if \(\mathcal N\mathcal R_\sigma(r)=r\), where \(\mathcal R_\sigma(r)=\sigma^{1/2}\mathcal N^\dagger(r_0^{-1/2}rr_0^{-1/2})\sigma^{1/2}\) is the Petz recovery map; use inverses on the physical supports. Necessity follows by applying the relative-entropy equality theorem to a minimizing extension, and sufficiency by applying data processing to the recovery channel. At \(r_0\) the correction is zero. Along a smooth normalized lift about the faithful complete reference, \(0\leq\Delta_{\rm rec}(r_t)\leq D(\rho_t\Vert\sigma)=O(t^2)\). Thus \(\delta S_{\max}(E|B)=\delta\langle\log W_B\rangle=-\delta\langle K_B\rangle\) on these tangents regardless of second-order recovery loss. [Petz's relative-entropy equality theorem](https://arxiv.org/abs/quant-ph/0209053)

The maximization has the operational meaning of the greatest joint uncertainty compatible with a marginal and the specified apparatus. It can differ from the conditional entropy of the *prepared* joint state. For a faithful, nontracial complete \(\sigma=T/{\rm Tr}T\), the corresponding variational problem minimizes \(D(\rho\Vert\sigma)\); the optimized thermodynamic quantity contains \({\rm Tr}(\rho\log T)\) in addition to the entropy. Assigning the tracial count formula to an energy-biased preparation loses this term. Relative entropy to a pure vacuum is infinite on other pure rays; a projector can still be used as a physical preparation filter.

**A strict quantum example.** A partial excitation swap into a blank port gives \(V|0\rangle=|00\rangle,\quad V|1\rangle=\sqrt{1-\gamma}|10\rangle+\sqrt{\gamma}|01\rangle\). The accessible ensemble is uniform over the two input levels. Then \(W_B={\rm diag}(1+\gamma,1-\gamma)\). The channel is injective for \(0<\gamma<1\), so every reachable marginal has one physical completion in this encoding. For \(\gamma=0.4\) take a coherent input \((I+0.6X)/2\). The output and reference fail to commute. The optimized complete and regional relative entropies are \(0.19274476\) and \(0.11974040\) nats, and \(\Delta_{\rm rec}=0.07300436\). Direct substitution in the recovery channel gives a Hilbert–Schmidt marginal error \(0.11349238\). A coherent compatible subspace can determine its modular spectrum while its operational completion entropy differs from the linear log-weight statistic at finite displacement. [Calculation and controls](completion.py) · [Numerical data](results.json)

## 3. When independently recorded information supplies the same derivative

For orthogonal matter alternatives \(i\) with positive completion operators \(T_i\), write \(z_i={\rm Tr}\,T_i,\ p_i=z_i/\sum_j z_j,\ \tau_i=T_i/z_i\). Suppose a calibrated bipartite detector reads the entropy \(s_i=S(\tau_i)\) of *coherently shared* completion states in branch \(i\). This is an independently testable statement about the banks and their coherences. For branch exchanges at fixed \(T_i\),
\[
 \delta S_D+\delta\!\sum_i p_i s_i
 =\sum_i\delta p_i(s_i-\log z_i)
 =\sum_i\delta p_i\,{\rm Tr}[\tau_i(-\log T_i)] .
\]
The equality of the two slopes on every available exchange holds if and only if the final vector annihilates every physically accessible \(\delta p\). If they span the normalized population simplex, the conditional mean dimensionless preparation energy must be constant across all alternatives. Isospectral nonuniform ancillary factors tensored with variable exact multiplicity obey the condition. Statistical weights or the detector itself changing with the source supply an additional \(\sum_i p_i\delta s_i\) in the actual measured response. Normalizing the \(T_i\) separately after the fact changes the preparation. An ordinary thermal state has \(S_i-\log z_i=\beta\langle H_i\rangle\), as in the biased-strip control. Biased microscopic states do not satisfy or fail the test solely by virtue of having bias.

For a quantum tangent \(X\) on a physical code, the first variation of an independent detector \(G\) can be pulled back to a linear form \({\rm Tr}(F_G X)\), including explicit shape/instrument changes when present. For a fixed instrument the necessary and sufficient first-order criterion is
\[
 \mathcal N^\dagger(K_B)+F_G\ \perp\ \mathcal T
\]
in trace pairing with the independently specified source tangents \(\mathcal T\). If all traceless supported Hermitian tangents are physically reachable, this sum must be scalar on the entire code. Compression to the code suffices for this expectation criterion. No identification with an exactly conserved operator in time follows. This test diagnoses a putative geometric identification; it neither constructs the area meter nor selects the source space.

The gradient is directly measurable for the prescribed detector. Write \(K_U^\uparrow=\mathcal N_U^\dagger(-\log\sigma_U)\) for each reduced output, with a common support or a justified fixed-algebra regulator. On fixed instruments \(2F_E=K_X^\uparrow+K_Y^\uparrow-K_{XY}^\uparrow-K_{M_X}^\uparrow-K_{M_Y}^\uparrow+K_{M_XM_Y}^\uparrow\). For \(S(C|M)\) the gradient is \(K_{CM}^\uparrow-K_M^\uparrow\). Each can thus be compared with the predicted log-weight gradient on the same source tangent before assigning geometric meaning.

## 4. A nonuniform microscopic exchange that passes on scalar sources

**Physical system.** A spinful excitation can occupy an inside matter port \(M\) or an outside assembly port \(Y\). Assembly at \(Y\) enables one calibrated equilateral tile of the earlier interface. Its three resource edge lengths are 2, hence its area is \(a_0=\sqrt3\) in those units. The empty port enables zero tiles. The realized area is the expected branch reading. The geometry operation here is a conditional docking rule; the present experiment inherits the static tile service, and has neither an enclosed three-volume nor a causal diamond. An inside anchor spin \(a\) interacts identically with the carrier at either port. The Hamiltonian on the physical one-carrier sector is
\[
 H_0=-t_h X_{\rm loc}
 +J\,{\bf s}_{c}\cdot{\bf s}_{a}
 +h(s_c^z-s_a^z).
\]
Here \({\bf s}_c={\bf s}_M+{\bf s}_Y\) is the carrier spin. The term \(X_{\rm loc}\) is ordinary spin-preserving hopping between the two ports. Total carrier number is conserved. The system can be loaded with one carrier before cooling. If needed a physical charging energy for other number sectors selects the same sector. No energy, weight or coupling is set from an entropy slope. [Tile calibration used in the comparison](../../../../research-history/working-papers/wp17-boundary-charges/WP17D_connected_spectral_geometry.md)

Choose \(J=1,\ t_h=0.8\). For finite \(h\), the unique sector ground state combines the even orbital with the ground state \(\chi\) of the spin dimer. In the antiparallel basis the dimer matrix is \(-J I/4+hZ+(J/2)X\), so the carrier reduction \(\tau={\rm Tr}_a|\chi\rangle\langle\chi|\) has eigenvalues \([1\pm h/\sqrt{h^2+J^2/4}]/2\). These unequal probabilities are selected by ordinary antiferromagnetic exchange and the measured field. Both directly affect the response coefficient. The two independently known preparation filters are \(P_+=(I+X_{\rm loc})/2\) and the clamped dimer ground filter. Contracting their product through the physical one-carrier embedding gives \(W_M=\frac12|0\rangle\langle0|\oplus\frac12\tau\). We checked this against the full diagonalization. On the occupied spin algebra the modular flow is conjugation by \(\tau^{is}\), which rotates a transverse physical spin observable at nonzero frequency for \(h\ne0\). A transverse location field also generates a regional tangent which fails to commute with the reference. No relation between spin modular rotation and spacetime boosts is implied.

**Independent calibration.** Clamp the tile to the occupied branch with both spin couplings unchanged. The anchor and the outside spin share the pure state \(\chi\), so their half mutual information is \(s=S(\tau)\). The area reading is \(a_0\). Tiling independent copies in the flat calibration adds both quantities, giving \(\eta_{\rm tile}=s/a_0\). The spin resides outside and is entangled with the anchor during assembly. The same physical spin becomes matter when it hops inside. It is the transferred degree of freedom carrying the unequal Schmidt spectrum. The scalar sources are any spin-independent orbital potentials with a nonzero gap. They change the occupation \(t=P(M)\) in the new ground state, preserving \(\chi\) because the orbital and spin Hamiltonians commute. The virtual derivative is taken with respect to such a potential.

**Finite equilibrium theorem.** Include \(M,a\) in the complete inside measurement \(X\), and measure the outside port \(Y\); exterior matter is empty. By purity, \(E=[I(X:Y)-I(M_X:M_Y)]/2=S(Y)\). Direct reduction gives
\[
 S_M=H_2(t)+t s,\quad E=S(X)=S(Y)=H_2(t)+(1-t)s,\quad
 S(a|M)=(1-2t)s,\quad A=a_0(1-t).
\]
The entropy \((1-t)s\) is \(S(Y\mid Q_Y)\), conditioned on the actually readable location flag \(Q_Y\). It omits the flag entropy; \(E\) includes that entropy. The complete region and the conditional readings are experimentally different. Comparing any scalar-source equilibrium to the reflection-symmetric ground state \(t=1/2\) gives
\[
 \Delta(S_M+\eta_{\rm tile}A)=-D_{\rm Bern}(t\Vert\tfrac12),\qquad
 \Delta(S_M+E)=-2D_{\rm Bern}(t\Vert\tfrac12).
\]
Both slopes vanish, with individual changes \(\delta S_M=s\,\delta t,\ \delta E=\eta_{\rm tile}\delta A=-s\,\delta t\) at the reference. Mirror symmetry, the transport of the same internal spin, and spin independence of the perturbation select this correspondence. Repeating the source on a set of independent dimers gives the sum of the finite losses, for local and extended scalar sources alike. This extension is a product calculation; it has no collective gravitational mode.

**Held-out sources.** At \(h=0.6\) the occupied spin probabilities are \(0.11588936,0.88411064\), and \(\eta_{\rm tile}=0.20706899\). The following numbers are nats per unit of the source in \(H_0-s_{\rm ext}O\). \(P_\uparrow\) projects the carrier spin and \(Z_{\rm loc}\) is \(+1\) at \(M\).

| Physical source \(O\) | \(\delta S_M\) | \(\delta E\) | \(\eta_{\rm tile}\delta A\) | \(\delta S_M+\eta_{\rm tile}\delta A\) |
|---|---:|---:|---:|---:|
| \(Z_{\rm loc}\) | +0.224159 | −0.224159 | −0.224159 | 0 |
| \(Z_{\rm loc}P_\uparrow\) | +0.091818 | −0.091818 | −0.025978 | +0.065841 |
| \(s_c^z-s_a^z\) | +0.266562 | +0.266562 | 0 | +0.266562 |
| \(Z_{\rm loc}\sigma_c^x\) | 0 | 0 | 0 | 0 |

In the last row \(\|[W_M,\delta\rho_M]\|_{\rm HS}=0.094275\), so zero entropy slope can accompany a genuine change in quantum coherence. For arbitrary tangents in this number sector set \(D=\delta(\rho_M|_{\rm occupied})\), an unnormalized operator. Exactly at the symmetric reference,
\[
 \delta S_M+\eta_{\rm tile}\delta A
 ={\rm Tr}\{[-\log\tau-sI]D\}.
\]
It vanishes for \(D=\tau\,\delta t\). Mirror-odd sources always give \(\delta S_M+\delta E=0\) by reflection, and spin-selective ones can violate the geometric comparison. If the stored Schmidt and location records are dephased in their physical configuration basis before readout, \(Y\) is determined by the complete inside records. The clamped half mutual information becomes \(s/2\). At fixed rods, repeating the independent calibration leaves a scalar-source matter-plus-area defect \(+0.11207938\). This is a channel control applied after preparation. [Independent static susceptibilities and both-sign diagonalizations](completion.py) · [Four polarizations and four source directions](results.json)

For comparison, the earlier connected-strip detector gives \(\delta(S_D+E)=\delta H(q)\) at its reference. The positive tile result keeps the same type of record: \(H(Q_Y)=H_2(t)\) is fully present. Its slope vanishes here because reflection fixes equal location probabilities. The strip has a fluctuating many-port total with a generally nonstationary Shannon entropy. Declaring a charge-conditioned entropy and observing the unconditioned joint algebra are different protocols. No single unconditioned \(S(C|M)\), full region entropy, or separated-bank excess information equals the maximum compatible entropy for every physical completion rule. [Strip count, charge record and aperture](../../statistical-origin/counting/README.md)

## 5. Genuinely quantum spatial gluing from local spin fusion

The unmodified spin-1 AKLT ring gives a many-body check of operator completion. Its Hamiltonian is the sum of projectors on total spin 2 of adjacent physical sites. Neighboring terms do not commute. Fuse the two virtual spins of each site to a physical triplet and contract singlets on bonds. In the Cartesian vector basis one can use \(A^a=\sigma^a/\sqrt3,\ a=x,y,z\). The symmetric traceless part of \(A^aA^b\) vanishes by the Pauli anticommutator, hence the contracted ring state satisfies every physical projector. The known periodic parent has this unique zero-energy vacuum for the size tested. The spin fusion maps determine the completion recurrence independently of any regional measurement or prescribed lapse. [AKLT reduced density matrices and block spectrum](https://arxiv.org/abs/0802.3221)

For a word \(u\) of physical spin indices let \(A_u\) be its matrix product. For an interval of \(\ell\) sites in a ring of \(L\) its completion Gram is
\[
 (W_\ell)_{uv}=\sum_{e:\,|e|=L-\ell}{\rm Tr}(A_uA_e)\overline{{\rm Tr}(A_v A_e)} .
\]
The transfer map \(\Phi(X)=\sum_a\sigma^a X\sigma^a/3\) fixes \(I\) and maps each Pauli to \(-\sigma^a/3\). Put \(b_k=(-1/3)^k\). On the four-dimensional boundary representation, the Gram of a segment has eigenvalues proportional to \(1+3b_k\) in the scalar channel and \(1-b_k\) per vector channel; this follows by expanding the Choi matrix of \(\Phi^k\) in the Bell basis. Joining the two segments multiplies their channel eigenvalues and normalizes the trace. The actual regional eigenvalues are
\[
 p_s=\frac{(1+3b_\ell)(1+3b_{L-\ell})}{4(1+3b_L)},\qquad
 p_t=\frac{(1-b_\ell)(1-b_{L-\ell})}{4(1+3b_L)}
\]
with triplet degeneracy three. At \(L=6\) an independent diagonalization in the full \(3^6\)-dimensional physical space reproduced the interval density matrices at lengths 1 through 4 within \(3\times10^{-15}\) in Frobenius norm. The neighboring bond-projector commutator has norm \(0.433013\). On lengths 2 and 3 the modular splittings \(K_t-K_s=\log(p_s/p_t)\) are \(+0.454255\) and \(-0.308301\). The same local compatible-support dimension four would predict zero splitting if used alone. In the infinite chain the splitting alternates and decays exponentially with interval length. It generates spinful boundary transitions on the supported full algebra, with no claim of a local relativistic energy generator. This exact interacting example distinguishes completion by amplitude contraction from classical counting and shows why a particular long-distance modular profile needs additional physics. [Independent fusion and Hamiltonian solver](fusion.py) · [Full spectra and consistency checks](fusion.json)

## Reproduction

From the extracted workspace root run the following with NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/statistical-mechanics/completion/operator/completion.py
python -B investigations/statistical-mechanics/completion/operator/fusion.py
~~~
