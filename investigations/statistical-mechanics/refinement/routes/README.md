# When vacuum fluctuations favor equivalent implementations

Consider three routes connecting the same two receivers. Each junction carries a real \(d\)-component quantum oscillator. A port joining \(v,w\) has a positive measured stiffness \(k_e\) and transports the local frame by an orthogonal matrix \(U_{wv}\). In units \(\hbar=1\) its potential energy is \(k_e\|q_w-U_{wv}q_v\|^2/2\). The mass and pinning at each vertex are scalar in its internal frame. Pinning on at least one vertex of the finite connected graph removes the translation zero mode. Frame assignments are conserved sectors here. An ensemble that samples these assignments needs a preparation or a bath that exchanges them. We assign equal prior multiplicity to the unfixed link labels.

## What the vacuum selects

Every assignment has the same classical minimum \(q=0\). There is no plaquette energy in the Hamiltonian. Nevertheless the quantum vacuum energy is strictly lower when all routes implement the same parallel transport than when any closed path has nonidentity holonomy in the oscillator representation.

To see this, let \(D_U=M^{-1/2}K_U M^{-1/2}\) and choose \(c\) large enough that \(cI-D_U\) has nonnegative scalar diagonal entries. Every off-diagonal block is a positive weight times its transport (or a sum of such terms). Expanding the heat trace in powers of \(cI-D_U\) gives a sum over closed walks. Each trace of a transport is at most \(d\), the value for trivial transport, with strict inequality for a nonidentity orthogonal matrix. A walk representing a nontrivial holonomy has positive weight. For all \(s>0\) this gives
\[
 \operatorname{Tr} e^{-sD_U}\leq \operatorname{Tr} e^{-sD_0},\qquad
 E_0(U)-E_0(0)=\frac{1}{4\sqrt\pi}\int_0^\infty
 \frac{\operatorname{Tr} e^{-sD_0}-\operatorname{Tr} e^{-sD_U}}{s^{3/2}}\,ds .
\]
Equality is equivalent to trivial holonomy on every cycle in this representation. The subordination formula expressing \(e^{-a\sqrt D}\) as a positive integral of \(e^{-sD}\) extends the ordering to the oscillator partition function. Indeed
\(\log Z=-\beta E_0+\sum_{n\ge1}\operatorname{Tr}e^{-n\beta\sqrt D}/n\).
This is a finite-graph application of heat-kernel domination. The cycles here compare alternative implementations between the same ports. A curvature tensor on a physical spatial manifold is a different observable. [Magnetic graph semigroups](https://arxiv.org/abs/1301.1304)

We evaluated every sector of a graph having a direct port and two paths through other junctions. The frames are the six symmetries of a triangle in their faithful plane representation. Fixing the three tree transports leaves 36 pairs of loop labels. The consistent sector has vacuum energy \(6.55277178\) and the first inconsistent sector costs \(0.04274479\). At \(\beta=1\) its equilibrium probability is 0.0374883 for one vector species and 0.9999243 for 64 independent species coupled to the same labels. All 36 pairs start with equal prior weight. Vacuum energy therefore supplies a preference even at a fixed finite graph size. The computation gives neither a thermodynamic-limit phase nor a kinetic rate of equilibration between sectors.

## Splitting a working port

In the preferred sector set the end masses to one and measure the direct stiffness as one. Replace that spring by two in series, with \(k_a=1/s\), \(k_c=1/(1-s)\), and an unpinned intermediate oscillator. Static compliance is exactly preserved for every \(0<s<1\). There are two physically distinct ways to construct the junction.

* Each elementary attachment supplies a spring \(\kappa\) and contributes \(\kappa/\Omega^2\) to the common junction inertia. Parallel attachments add, giving \(m_s=(k_a+k_c)/\Omega^2\). All tested subdivisions can be made with a single elementary stiffness \(1/12\). The bare junction frequency is \(\Omega_s=\Omega\).
* Give each junction a fixed mass \(4/\Omega^2\) regardless of its attachments. The same static spring experiment now gives \(\Omega_s=\Omega/\sqrt{4s(1-s)}\).

These are independent mechanical assumptions about a new test system. The first can be checked on a single clamped junction; equality of static end-to-end transport alone implies neither assumption. For a Euclidean-frequency source on any of the old ports, eliminating the new coordinate gives the inverse propagator
\[
 L_s(\omega)=K_0+\omega^2I+B_s\,\frac{\omega^2}{\omega^2+\Omega_s^2},
 \qquad B_s=\frac{ww^T}{k_a+k_c}\otimes I_d ,
\]
where \(w\) has endpoint entries \(k_a,k_c\) and zeros elsewhere. The corresponding mass-normalized determinant has an additional factor \((\omega^2+\Omega_s^2)^d\). The finite microscopic partition function includes the new oscillator. The identity for zero-point energy differences as integrals of \(\log\det\) on the imaginary frequency axis, together with \(\log\det(I+A)\leq\operatorname{tr} A\) for \(A\geq0\), gives
\[
 0\leq E_s-E_{\rm coarse}-d\Omega_s/2\leq\operatorname{tr}B_s/(4\Omega_s).
\]
In particular the **unsubtracted** energy difference between two refinements with the same bare frequency and number of internal components tends to zero. Changing the number of internal oscillators has an absolute preparation cost.

The actual vacuum also converges on the old observables. Its restricted position and momentum covariances are \(X=\pi^{-1}\int_0^\infty L_s^{-1}d\omega\) and \(P=\pi^{-1}\int_0^\infty(I-\omega^2L_s^{-1})d\omega\). If \(\mu^2>0\) is the smallest eigenvalue of \(K_0\), the resolvent identity bounds the two differences from the coarse vacuum by \(\|B_s\|/(4\mu\Omega_s^2)\) and \(\|B_s\|/(2\Omega_s)\), respectively. For an old spring varied near its reference the gap stays positive. Differentiating the resolvents gives convergence of their source derivatives as well. In the test below the terminal symplectic eigenvalues are strictly above \(1/2\), so the vacuum entropy and its derivative converge. The exact entropy and purity follow from the two covariance submatrices restricted to terminal \(A\). The whole state is pure, hence \(S(\mathrm{rest}|A)=-S(A)\).

| \(\Omega\) | Unsubtracted \(\left|E_{1/4}-E_{1/2}\right|\), attachment inertia | Same gap, fixed inertia | \(S(A)\), \(s=1/4\), attachment inertia | \(\partial_{k_{01}}S(\mathrm{rest}\vert A)\), same preparation |
|---:|---:|---:|---:|---:|
| 4 | 0.108963 | 0.698963 | 0.694939 | −0.026598 |
| 16 | 0.037010 | 2.50059 | 0.573767 | −0.055460 |
| 64 | 0.010105 | 9.90761 | 0.489996 | −0.070889 |
| 256 | 0.002584 | 39.6051 | 0.462223 | −0.075773 |
| Coarse network | — | — | 0.452194 | −0.077522 |

The same old spring has vacuum work \(\partial_{k_{01}}E_0=0.500008\) and susceptibility \(\partial_{k_{01}}^2 E_0=-0.126588\). Invariance under moving the subdivision coexists with a nonzero response to a physical source in both the ordinary and regional experiments. It does not set a ratio between those responses.

## Can a coherent observer distinguish the realizations?

Yes, if the observer keeps the raw internal coordinate. For Gaussian vacua with real precision matrices \(Y_s=M_s^{1/2}\sqrt{D_s}M_s^{1/2}\) in the same coordinates, the amplitude is \((\det Y_s\det Y_{s'})^{1/4}/\sqrt{\det[(Y_s+Y_{s'})/2]}\). The bare junction mode asymptotically factorizes after use of mass-normalized coordinates. This follows from the off-diagonal old–junction block of \(D_s\) being \(O(\Omega)\) while the fast eigenvalue is \(\Omega^2+O(1)\). Its eigenvector has old-coordinate admixture \(O(\Omega^{-1})\); after scaling fast fluctuations to unit vacuum width the associated ground-state mixing vanishes. In the original coordinate the two fast Gaussian widths still differ. Their limiting amplitude is
\[
 \left(\frac{2\sqrt{m_s m_{s'}}}{m_s+m_{s'}}\right)^{d/2}.
\]
For \(d=2\), \(s=1/4\), \(s'=1/2\), this gives \(4\sqrt3/7=0.9897433\). At \(\Omega=4096\) the full numerical overlap is 0.989727. If the coherent readout identifies the canonical quadratures \((\sqrt{m_s}q,p/\sqrt{m_s})\) using the independently measured masses, the amplitude is 0.999978 and tends to one. That comparison requires a reversible squeeze in the apparatus. An observer who simply traces the high-frequency mode needs no such operation. Which observer performs the interference experiment is therefore material to a claim of refinement symmetry.

The [solver](selection.py) enumerates the sectors and diagonalizes the complete vacuum for each subdivision. The [data](selection.json) contain the individual energies, thermal weights, covariances' entropy and purity readings, ordinary and conditional derivatives, the analytic energy bound, and both coherent overlaps.
