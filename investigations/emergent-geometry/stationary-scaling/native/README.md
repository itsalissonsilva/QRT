# Stationary information in the native quantum-rotor model

The connected BCC rotor–Wilson model has stationary correlations between controllers on separated stations. In the dilute canonical ground sector their total contribution per macroscopic area vanishes rigorously. At positive temperature a relative-entropy bound gives the same conclusion. Both statements hold at fixed microscopic regulator. The proof identifies why one-particle experiments cannot establish an extensive information density, even with arbitrarily accurate local measurements.

## A finite three-dimensional specimen

Take the eight stations \(i_1e_1+i_2e_2+i_3e_3\), \(i_\mu\in\{0,1\}\), with the first three native BCC directions. Retain every native link between those stations. The resulting 13 links consist of the 12 edges of a rhombohedron and its short body diagonal in the fourth native direction. They close loops in three independent planes. External ports are open. Each edge term \(h_e\) includes the native \(r_W=1/2\) Wilson onsite shares at both ends. With fixed amplitude record \(v\), the one-fermion Hamiltonian is

\[
H=\sum_e\frac{p_{eL}^2+p_{eR}^2}{4I}+m\beta_D+
   \sum_e[1+g v\cos(\theta_{eR}-\theta_{eL})]h_e .
\]

We use \(I=4,\ g=1/4,\ m=0.95\) and \(P_e=p_{eL}+p_{eR}=0\) on every link. The three uniform amplitude records \(v=0,1/2,1\) are possible in the five-level signed amplitude register, with the same coupling law. For a fixed record any separate amplitude halves can be kept as independent spectators. No selected pair of regions shares a bond. Such spectator pairs therefore add zero to the information shared by the two regions. [Inherited edge matrix](../../common-state-sector/code/controller.py) · [Original rotor–matter experiment](../../relationship-density/rotor_path.py)

We diagonalized the Hamiltonian using even relative-momentum states \(|0\rangle\) and \((|{-}k,k\rangle+|k,{-}k\rangle)/\sqrt2\), \(k>0\), with \(\sum_e |k_e|\le K\). Each edge reflection commutes with the Hamiltonian. In the relative-angle representation its even sector is the Neumann domain on \([0,\pi]\), whereas the odd sector has Dirichlet ends. The Neumann quadratic form domain contains the Dirichlet domain with the same matrix-valued potential on that interval. Repeating for all rotors shows that the full ground energy in the specified \(P_e=0\) sectors can be attained in the all-even sector. The cutoff is a variational approximation within that sector. We use the equal mixture of the lowest eigenvector and its time reverse to remove orientation of the spin doublet. Four low Ritz values at \(K=1,3\) check the isolated doublet. One fermion occupies the lowest available level; this is a particle-number-constrained ground state.

On each side we retain all station matter modes, including the local vacuum, and all controller endpoints at the observed stations. After tracing their remote partners, each observed nonzero momentum magnitude has two equiprobable signs. We restore that classical entropy explicitly. A separate construction of the physical Schmidt matrix with signed momenta and a purification of the spin mixture checks the partial traces at \(K=1\). The observable in nats is

\[
E(A,B)=\tfrac12[I(C_A M_A:C_B M_B)-I(M_A:M_B)] .
\]

| Amplitude record | Microscopic RMS gain range | \(E\), \(x=-1,1\) planes | \(E\), \(x=-1,2\) planes | Direct \(I(C_A:C_B)\), \(x=-1,2\) |
|---:|---:|---:|---:|---:|
| 0 | 1 | \(<2\times10^{-15}\) | \(<2\times10^{-15}\) | \(<10^{-15}\) |
| 0.5 | 1.00659–1.01660 | 0.00215089 | 0.00146237 | 0.000003661 |
| 1 | 1.02581–1.06360 | 0.00652085 | 0.00398227 | 0.000051464 |

The two plane comparisons have respectively one versus three sites and one versus one site. Each direct controller state is diagonal in physical endpoint momenta, so its shared information is classical. \(E\) also includes correlations involving matter. Varying the uniform preparation amplitude produces spatially unequal measured gains in this open specimen. The gain listed is \(\langle(1+gv\cos\theta_e)^2\rangle^{1/2}\) measured on the stationary rotor state. It includes the second-moment contribution outside the truncated subspace of the solver. It is an instantaneous probe onset, without an independent proof of a universal matter speed in this state.

For a comparison with both observed apertures held to one station, all 15 nonadjacent pairs give three symmetry classes. At \(v=1\) their excesses are 0.00529680, 0.00358654 and 0.00398227 nats at material distances \(2,\sqrt8,\sqrt{11}\), respectively. The nonmonotonic sequence compares stations with different environments. These measurements establish separated equilibrium correlations in a connected three-dimensional specimen. Its finite, irregular boundaries and three distances do not define the homogeneous planar function \(F_J(u)\).

Increasing \(K=4\) to 5 at \(v=1\) changes the two plane excesses by \(1.5\times10^{-9}\) nats or less and the energy by \(1.1\times10^{-9}\). At \(K=5\) the outermost occupation has probability \(1.1\times10^{-9}\). The JSON includes both the residual of the truncated eigenproblem and a triangle-inequality upper bound on the residual outside the retained rotor basis. [Code](ground.py) · [All regions and cutoff tests](results.json)

## Half filling with the same quantum interaction

A second specimen retains the three native links from the origin to \(e_1,e_2,e_3\), which are linearly independent. This open four-station star has eight indistinguishable fermions in 16 spinor orbitals, a massless Wilson Hamiltonian, \(I=4\), \(g=1/4\), and the same two-ended \(P_e=0\) rotors. Every fermionic occupation compatible with the particle number is included, giving \(\binom{16}8=12{,}870\) Slater determinants before multiplication by the rotor Hilbert-space dimension. The static amplitude register has 41 levels so \(v=0,0.05,0.10\) belong to the same gain law. The cutoffs refer only to rotor momenta. On each observed leaf we retain its physical rotor endpoint and all 16 local Fock states. Partial traces reorder the fermion modes with the Slater permutation sign, and then trace both unobserved leaves and the center as appropriate for each one- or two-leaf entropy. At \(v=0\) independent negative-energy covariance calculations give 0.762573021691 nats for leaf-to-leaf matter mutual information, within \(5\times10^{-15}\) of the many-body trace.

| \(v\) | Measured RMS gain | Full leaf MI | Matter leaf MI | Excess \(E\), nats |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0.762573022 | 0.762573022 | 0 |
| 0.05 | 1.00081407 | 0.762543790 | 0.762499780 | 0.0000220050 |
| 0.10 | 1.00322041 | 0.762458797 | 0.762287148 | 0.0000858247 |

The table uses \(K=3\) for the two interacting rows. For \(v=0.05,0.10\), increasing \(K=2\) to 3 changes the excess by \(6.3\times10^{-10}\) and \(4.1\times10^{-8}\) nats or less, respectively. The direct rotor–rotor mutual information at \(v=0.10\) is only \(3.4\times10^{-8}\) nats. The three leaf pairs are symmetry-related, all at material distance \(2\sqrt2\); they cannot determine a separation exponent. The interaction produces a stationary signal beyond matter in this genuinely many-fermion problem. The open star has a central station of degree three and three leaves of degree one. It cannot stand in for a translation-invariant phase or determine a proper-area coefficient. [Half-filled algorithm](half_filled.py) · [Fock-space spectra, information and residuals](half_filled.json)

The ground branch is isolated without a parity assumption on its competitors. Write \(H_0\) for the free matter plus rotor kinetic terms. The free half-filled Slater ground is unique, with gap \(\Delta_0=\min\{1/(2I),E_9-E_8\}=0.10911659\). Each traceless one-body edge operator has second-quantized norm bounded by the sum of its positive eigenvalues. Thus \(\|H-H_0\|\le b=|gv|\sum_e \mathrm{tr}|h_e|/2\), also on the untruncated rotor space. By the min-max principle the first excited energy is at least \(E_{0,\mathrm{free}}+\Delta_0-b\). For the stated small amplitudes, this is strictly above the Ritz energy \(E_{\rm Ritz}\). If \(\widetilde\psi\) is the normalized Ritz vector, its trace distance to the pure ground state is at most \(\|(H-E_{\rm Ritz})\widetilde\psi\|/(E_{0,\mathrm{free}}+\Delta_0-b-E_{\rm Ritz})\). The upper bound on the numerator includes the action of every link that raises total relative momentum past the regulator. This bounds the error in the *untruncated* native ground vector within the physical fixed-number and fixed-charge sectors.

### A positive lower bound after removing the rotor cutoff

For \(v=0.05\) we also ran \(K=4\), with 450,450 amplitudes. The two-leaf excess is \(2.200498659\times10^{-5}\) nats, changing by less than \(1.5\times10^{-13}\) from \(K=3\). A high-dimensional entropy cannot be certified from the vector residual alone. Apply a physical local channel on each leaf that reads a single binary flag, zero versus nonzero endpoint momentum, and retains its complete matter state. Dropping controller information in this way can only decrease the full-minus-matter excess. Each observed side now has dimension 32 with its flag or 16 for matter alone. Its entropy and that of the two-leaf union obey finite-dimensional continuity estimates.

The Ritz flag excess is \(2.200056277\times10^{-5}\) nats. The eigenproblem residual within the retained basis is \(1.43\times10^{-10}\); the upper bound outside it is \(1.410\times10^{-8}\). Combining the two orthogonal parts and using the spectral separation \(0.07606095\) gives global pure-state trace distance \(t\le1.854\times10^{-7}\) with unrounded values in the data. Partial traces and the local flag channels contract this distance. For the six entropies entering \(E\), with dimensions \(d_i=32,32,1024,16,16,256\), the total error is bounded by

\[
\tfrac12 t\sum_i\log(d_i-1)+3 h_2(t)\le 1.1470\times 10^{-5}\ {\rm nats}.
\]

Thus the actual half-filled ground state on the untruncated rotors has \(E>1.0\times10^{-5}\) nats between the separated leaves. The bound applies to the joint matter–controller excess. It does not quantify distillable entanglement of the two controller endpoints. The inequalities are analytic; the Ritz state, residual and six spectra were evaluated in double precision, without directed-rounding interval arithmetic. The conservative displayed bound is rounded down from \(1.0531\times10^{-5}\). [Audenaert's entropy continuity bound](https://arxiv.org/abs/quant-ph/0610146) · [Certificate values](half_filled.json)

## Why a dilute ground state has zero excess per macroscopic area

Consider any BCC specimen of maximum degree \(z=8\) and \(N_f\ge1\) fermions. The free phases, charge sectors and amplitude records are fixed as above, with \(|v_e|\le1\). Let \(h_*=\sup_e\|h_e\|\) (\(0.287847\) for the matrix used here) and \(C=|m|+z(1+|g|)h_*\). The matter term satisfies

\[
-C N_f\le H_{\rm m}\le C N_f
\]

in the fixed-number sector, independently of the rotor state and lattice size. Indeed \(h_e=P_e^{\rm site}h_eP_e^{\rm site}\), where the projection is to its two endpoint *matter* stations. The absolute quadratic form is bounded by \(h_*\) times the endpoint particle occupations, with multiplicity at most \(z\) on summing over links. The gain commutes with matter and is norm-bounded. This also proves the second-quantized inequality for \(N_f>1\).

Use a zero-momentum rotor trial state to bound \(E_0\le C N_f\). Any ground state or mixture at that energy therefore satisfies \(\sum_{a}\langle p_a^2\rangle\le8 I C N_f\), where \(a\) runs over the \(M=2|\mathcal E|\) endpoints. Gibbs' entropy bound relative to the integer-momentum distribution proportional to \(\exp(-\alpha p^2)\) gives

\[
\sum_a S(C_a)\ \le\ \alpha\,8 I C N_f+
   M\log\!\bigg(1+2\sum_{k\ge1}e^{-\alpha k^2}\bigg).
\]

Choose \(\alpha=\log(1+M/N_f)\). Since \(k^2\ge k\), the last term is at most \(2N_f\). The information chain rule and \(I(X:Y|Z)\le2 S(X)\) give

\[
0\le E(A,B)\le S(C_A)+S(C_B)
\le 8 I C N_f\log(1+M/N_f)+2N_f .
\]

For example, the upper bound on \(2E\) follows by adding \(C_A\) to the first party and then \(C_B\) to the second. Each addition contributes a conditional mutual information bounded by twice the entropy of the added system. The displayed bound is uniform in the regions, including their separation. At fixed \(N_f\), its growth is logarithmic, whereas a planar aperture in cubic boxes grows as \(M^{2/3}\). Thus the thermodynamic \(F_J\) of these geometry-bearing rotors is exactly zero at fixed particle number. In particular the finite positive signals above cannot yield a nonzero area coefficient on increasing system size. The estimate is uniform over bounded amplitude sectors. It assumes no independent register correlations spanning the gap.

## Finite-temperature extension

Use any fixed inverse temperature \(\beta>0\), the same fixed \(N_f\), zero total momentum on each bond, and the canonical Gibbs reference \(\tau\) with \(g=0\). It factorizes into independent free *bonds* and the free matter Gibbs state in the same particle-number sector. The interaction norm satisfies \(\|H-H_0\|\le B N_f\), \(B=z|g|h_*\). The Gibbs relative-entropy identity and the partition-function bounds under a perturbation of norm \(B N_f\) give \(D(\rho_\beta\Vert\tau)\le2\beta B N_f\).

With no bond spanning the two observed regions, \(\tau_{AB}=\tau_{C_A}\otimes\tau_{C_B}\otimes\tau_{M_AM_B}\). Relative entropy on these regions splits into \(2E\) plus three nonnegative terms,

\[
\begin{split}
D(\rho_{AB}\Vert\tau_{AB})-2E
={}&D(\rho_{C_A M_A}\Vert\tau_{C_A}\otimes\rho_{M_A})
+D(\rho_{C_B M_B}\Vert\tau_{C_B}\otimes\rho_{M_B})\\
&+D(\rho_{M_AM_B}\Vert\tau_{M_AM_B}).
\end{split}
\]

By monotonicity under partial trace, \(E(A,B)\le\beta B N_f\). Its density vanishes for fixed \(N_f\) at all finite fixed temperatures. This argument allows extensive thermal entropy in the individual rotors. Uniform small entropy *per rotor* is unnecessary for this bound. The zero-temperature argument above deals separately with the limit where the bound proportional to \(\beta\) is uninformative. [Monotonicity of relative entropy](https://doi.org/10.1007/BF01609396)

For translation-invariant preparations and slabs of fixed thickness and separation, both conclusions extend to any \(\rho_f=N_f/V\to0\), with \(V\) the number of stations. At zero temperature the kinetic-energy bound and translation symmetry give \(O(\rho_f)\) per endpoint in each of finitely many orientation classes. Applying the same one-end entropy estimate with \(\alpha=\log(1+1/\rho_f)\) to the \(O(\mathcal A)\) observed endpoints gives \(E/\mathcal A=O(\rho_f\log(1+1/\rho_f))\). At positive temperature tile the longitudinal direction with \(n\) separated translations of the slab pair, keeping an additional buffer so no reference bond connects distinct retained slabs. Their common area is \(\mathcal A\), with \(n\mathcal A\) proportional to \(V\). For pair \(i\) let \(C_i,M_i\) collect its two sets of endpoints and matter. Then \(2E_i\le D(\rho_{C_iM_i}\Vert\tau_{C_i}\otimes\rho_{M_i})\). The sum of these relative entropies is at most \(D(\rho_\beta\Vert\tau)\). To see this, discard the unobserved regions, use the product reference for the retained controllers, and use monotonicity of multi-information under discarding all \(C_i\). The matter-only relative entropy that is dropped is nonnegative. Translation symmetry then gives \(E_i/\mathcal A=O(\beta\rho_f)\). A three-dimensional half-filled sea is outside these dilute bounds. So are models with their own collective controller Hamiltonian if its low-energy excitations invalidate the independent \(p^2\) cost.

Run the calculations from the workspace root with NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/emergent-geometry/stationary-scaling/native/ground.py
python -B investigations/emergent-geometry/stationary-scaling/native/half_filled.py
~~~
