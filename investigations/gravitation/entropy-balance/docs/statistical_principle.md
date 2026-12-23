# Complete regional entropy, invisible correlations and rotor recoil

The von Neumann first law applies to the complete regional algebra. It identifies the statistical generator of an entropy variation. A second, independent requirement is that this generator couple to the rod curvature with the proposed weight. In the sharp controller model there are local preparations that vary the complete entropy while preserving every geometric record, the matter state, global purity and the volume of the same ball. In the finite-inertia completion, matter transfers angular momentum to the registers and creates regional mutual information. Both statements can be checked on the physical registers themselves.

## Which entropy enters the comparison?

Let \(C\) collect all controller endpoints in the region and \(M\) its matter modes. At a fixed microscopic cut the exact identity is

\[
 S(CM) = S(C)+S(M)-I(C:M).
\]

For a differentiable variation on fixed support, \(dS(CM)=\operatorname{Tr}(d\rho_{CM}K_{CM,0})\), \(K_{CM,0}=-\log\rho_{CM,0}\) on that support. The expectation uses the *reference* operator. At finite displacement its excess over the actual entropy change is \(D(\rho_{CM,1}\Vert\rho_{CM,0})\). If one reserves the independently measured \(dS(M)\) for the matter term, the remaining contribution is \(dS(C)-dI(C:M)\), or equivalently the change in the conditional entropy \(S(C|M)\). Adding a matter first law to the change in \(S(CM)\) counts the matter contribution twice. If the proposed curvature law uses \(S(CM)\) itself, its right side must account for every change of the complete entropy.

For the original product of sharp Bell pairs and an independent conformal sea, \(I(C:M)=0\). Complete interior pairs are pure, and a cut bond has one maximally mixed half inside. Thus \(S(C)=N_{\partial}\log D\) with \(D\) the Hilbert space dimension of one endpoint. On the support of its regional state the controller modular operator is \(N_{\partial}\log D\) times the identity. Here all entropies use natural logarithms. A first-law comparison for finite regulators with moving support or a changing set of sites needs a specified identification, or a direct spectral calculation of the entropy on each region. Logarithms of two distinct pure interior records can have infinite relative entropy despite equal entropy. [Sharp-sector algebra](../../../emergent-geometry/common-state-sector/docs/controller.md)

## A local invisible direction inside one sharp geometric history

The fixed matter coupling reads the differences of the two endpoint labels. There are many states at the same difference. Use the even phase-register size \(d\) of the clock, any fixed amplitude offset, and the character \(\chi(x)=(-1)^{x_{\rm phase}}\) of the endpoint group \(G\) of size \(D\). On a bond of sharp offset \(n\), two orthogonal states are

\[
|B_0\rangle=D^{-1/2}\sum_{x\in G}|x,x+n\rangle,\qquad
|B_1\rangle=D^{-1/2}\sum_{x\in G}\chi(x)|x,x+n\rangle .
\]

Each end individually has density \(I_D/D\), and both states have identical gain and phase histories. Pick a complete bond inside the ball and a complete bond outside. They can terminate at neighboring stations on opposite sides of the boundary. The two chosen endpoint registers carry the diagonal phase involutions \(Z|x\rangle=\chi(x)|x\rangle\). Apply the local preparation gate \(e^{i\alpha Z_{\rm in}Z_{\rm out}}\) across these stations. With \(p=\sin^2\alpha\), the resulting two-bond state, up to a known sign from the offsets, is

\[
 \sqrt{1-p}\,|B_0\rangle_{\rm in}|B_0\rangle_{\rm out}
  +i\sqrt p\,|B_1\rangle_{\rm in}|B_1\rangle_{\rm out}.
\]

The rest of the reference specimen factors exactly as before. This gate is a physical local preparation on accessible registers. The frozen native evolution by itself need not generate it. The gate is diagonal in endpoint records. Their whole measurement distribution, every sharp difference, the subsequent conditional matter evolution, the rod metric, area, volume and the expectation of the native controlled Hamiltonian are unchanged. Every endpoint remains maximally mixed. These are pure global preparations at all \(p\).

Tracing the exterior gives two regional eigenvalues \(p\) and \(1-p\) in the selected internal bond. The complete regional entropy acquires \(h_2(p)=-p\log p-(1-p)\log(1-p)\). At \(p=1/4\), the complete entropy slope is **\(\log 3=1.09861229\) nats per unit \(p\)**, while \(dR^{(3)}=dV=dS(M)=0\). The variation is differentiable in this neighborhood and its local support is fixed. The same verification on four physical 8-level endpoints gives zero wrong-offset probability and one-end marginal error below \(10^{-15}\). The construction works on any of the curved sharp histories with these interior and exterior bonds. It excludes both a total-entropy curvature law and a conditional-entropy curvature law over all preparations of such a history.

This example leaves the submanifold of independent pure Bell pairs while staying in a single sharp gain history. Its *field* modular flow and earlier kinematics are preserved. The modular operator on the additional internal register modes changes. If a proposed state sector fixes these populations or removes these observables, that is a further physical restriction on the full entropy comparison. At the original product reference \(p=0\), the added eigenvalue enters a previously empty support. Parameterizing the gate by its smooth angle, \(S-S_0=h_2(\sin^2\alpha)\) starts at order \(-\alpha^2\log\alpha^2\). The \(\log 3\) tangent is taken at the explicitly stated nearby correlated reference; such a tangent exists arbitrarily close to the product reference for \(0<p<1/2\).

## Recoil with both rotor endpoints retained

We also evolved the bounded-below autonomous Hamiltonian on one native BCC Wilson edge, including its two four-component matter ports,

\[
 H=(p_L^2+p_R^2)/(4I)+0.95\,\beta+
   \left[1+\tfrac14\cos(\theta_R-\theta_L)\right]h_e .
\]

Here the mass matrix acts at both ports, the edge block is the previously specified \(e=(1,1,1)\) Wilson matrix, and the extra amplitude register has sharp \(u=1\). An independent sharp amplitude pair would add the same cut entropy to each comparison. The initial rotor state is \(\sum_k f_k e^{-i(k-I)\pi/2}|-k,k\rangle\), with Gaussian momentum width \(\sqrt I\). The two physical spinor ports share one fermion. We vary its input while leaving the rotor preparation, coupling, and \(H\) fixed at each \(I\). [Native Wilson edge](../../../emergent-geometry/common-state-sector/code/controller.py) · [Bounded rotor completion](../../../emergent-geometry/common-state-sector/docs/autonomous_rotor.md)

We selected two carrier inputs \((|u\rangle\pm|v\rangle)/\sqrt2\). The positive state is the normalized projection of a fixed left-port spin basis vector onto the largest eigenspace of the initial mean Hamiltonian \(H_{\rm eff}=0.95\,\beta+[1+\langle\cos(\theta_R-\theta_L)\rangle/4]h_e\). The second is the normalized negative-energy projection of \(h_e|u\rangle\). The construction changes the initial edge force, with identical mean total energy for the two signs because \(\langle v|H_{\rm eff}|u\rangle=0\). These are preparations in the charge-one regulator, with no filled Dirac sea on this small specimen. At \(I=4\) their initial rotor state, complete regional entropy of 2.80523289 nats and total mean energy of 2.5625 agree.

At any later time the exact pure global state has coefficients \(c_{k,L\alpha},c_{k,R\alpha}\) in the basis \(|-k,k\rangle\) times a fermion at \(L\) or \(R\) with spin \(\alpha\). The region consists of the left rotor and the left port, including its vacuum sector. After tracing the right port and right rotor the only nonzero eigenvalues are \(\|c_{k,L}\|^2\) and \(\|c_{k,R}\|^2\) for each \(k\). We used the full \(5\times5\) blocks on the left vacuum and four occupied states when mixing the two input branches. Their probability-weighted sum gives the left-port matter density. The entropy calculation thus retains matter–controller correlations. An independent Schmidt decomposition in the physical left-right space agreed within \(2\times10^{-12}\) nats at \(I=4\).

Direct unitary evolution to \(T=\pi/2\) gives a matter-dependent recoil. The exact equation for the mean angular momentum is

\[
\frac{d}{dt}\langle p_R\rangle=\tfrac14
\langle \sin(\theta_R-\theta_L)\,h_e\rangle .
\]

At \(I=4\) the initial momentum slopes are \(-0.0329905\) and \(+0.0632790\). The final complete entropies of the two pure branches are 2.79650733 and 2.80799600 nats. Across the signs the final momentum changes by \(+0.0309632\), and the final **mean hopping coefficient** changes by \(+0.000158295\). The slope of a coherent hopping expectation and the square-root transition onset are distinct for fluctuating gains. Inferring a three-dimensional metric from this single coefficient would require additional measurements.

For a smooth independent tangent, prepare the plus input with probability \(q\), the minus input with probability \(1-q\), and vary \(q\) around 0.35. The mixture preserves the same total energy throughout. It can also be purified with an external reference orthogonal for the two branches. The table gives final-time entropy slopes per unit \(q\) and the finite difference in mean gain between the two pure inputs. The sign in the mutual-information *column* is the derivative of \(I\) itself.

| Inertia | \(dS(CM)\) | \(dS(C)\) | \(dS(M)\) | \(dI(C:M)\) | Gain difference |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.320943 | 0.011567 | 0.309131 | −0.000245 | \(1.583\times10^{-4}\) |
| 16 | 0.313019 | 0.003530 | 0.309418 | −0.0000713 | \(1.524\times10^{-5}\) |
| 64 | 0.310440 | 0.000928 | 0.309494 | −0.0000185 | \(1.074\times10^{-6}\) |
| 256 | 0.309753 | 0.000235 | 0.309513 | −0.00000467 | \(6.924\times10^{-8}\) |

The complete reference modular pairing equals the measured slope. At \(I=4\), a finite change \(q=0.35\to0.45\) gives \(0.02149068\) nats of actual entropy increase and \(0.01060359\) nats of relative entropy. Their sum is the finite increase in the expectation of the fixed regional generator. Widening the momentum window from eight to ten Gaussian widths at \(I=16\) changed the final mixed regional entropy by \(5.4\times10^{-15}\) nats and the gain difference by \(1.2\times10^{-16}\). [Calculation](../code/rotor_entropy.py) · [Complete results](../results/rotor_entropy.json)

The rotor experiment measures a genuine matter response of the registers, within a system too small to carry the three-dimensional curvature observable. The exact first law of \(S(CM)\) and the force law for \(p_R\) both hold. Neither fixes a proportionality between the conditional entropy response and a weighted metric-curvature response. At fixed support and after identifying regions, a necessary operator test for such a principle is that \(K_{CM,0}-1_C\otimes K_{M,0}\) give zero pairing on every admitted tangent invisible to the measured geometry and the imposed constraints. The explicit sharp-sector tangent above violates this test on the complete algebra. Stationarity on a smaller variation space would need a microscopic reason for that restriction.
