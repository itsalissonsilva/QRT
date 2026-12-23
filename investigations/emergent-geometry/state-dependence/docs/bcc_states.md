# Matter-state changes under one BCC Hamiltonian

The homogeneous half-filled Wilson–Dirac lattice supplies a reference ground state, a regional ball selected by resource rods, and a fixed propagation law. The experiment changes only its gauge-invariant quasifree matter state. Stationary heating and a localized particle–hole preparation change the regional entropy and modular generator. A third preparation unitarily rotates modes confined to the ball and preserves its entropy exactly. [Implementation](../code/bcc_states.py) · [Numerical record](../results/bcc_states.json)

## Region, Hamiltonian and observables

Use the archived BCC model at uniform midpoint amplitude \(J_0=1.3\), Wilson parameter \(1/2\), zero bare mass, antiperiodic longitudinal boundary condition and periodic transverse boundary conditions. The native station region is the original flat rod ball \(|x|/J_0<R=P/8\). Periods \(P=24,32\) give 59 and 169 stations, each with four Dirac components. Scaling the lattice unit inversely with \(P\) holds the physical box, ball and stated inverse temperature fixed. This is a finite-resolution comparison. [Measured ball construction](../../../modular-theory/curved-modular-ball/docs/rod_ball.md)

Fill the negative spectrum of the full fixed \(H\) before restricting to \(B\). The vacuum covariance from direct longitudinal-band diagonalization was cross-checked against a Cartesian Fourier transform of the full Wilson symbol restricted to the same connected BCC component. All particle–hole and heat calculations use this same Hamiltonian. Initial preparations are specified independently; the nonstationary examples are compared on one synchronized slice.

For each regional covariance \(C\), the one-body modular kernel is \(k=\log[(1-C)/C]\). The normalized many-body operator is \(K=c^\dagger k c +\log Z\), with \(\log Z=-\log\det(1-C)\). The entropy is \(-\operatorname{tr}[C\log C+(1-C)\log(1-C)]\) in nats. Regional vacuum occupations on both lattices are strictly inside the numerical cutoff. The flat continuum lapse fixed by the rods is \(w=(R^2-|x|^2/J_0^2)/(2R)\), giving the pre-existing discretization \(k_g=\pi\{w,H_B\}\) in counting-measure units. Finite-lattice \(k_0-k_g\) has a nonzero residual already in the vacuum. [Original vacuum comparison](../../../modular-theory/curved-modular-ball/README.md)

## Physical initial states

* **Stationary occupations.** With \(P_-=\mathbf1_{H<0}\) and \(f_\beta(E)=(1+e^{\beta E})^{-1}\), take the quasifree state with global covariance \((1-a)P_-+a f_\beta(H)\), \(0\le a\le1\), \(\beta=P/(4J_0)\). Every such state commutes with the same Hamiltonian. Interpolating mode occupations defines a quasifree state; an ensemble mixing two complete many-body density matrices would in general define a different state.
* **Localized particle and hole.** Launch one compact spinor seed \(f\) off centre, with directed spatial phase. Its normalized global band projections are \(u=P_+f/\|P_+f\|\) and \(v=P_-f/\|P_-f\|\). Give \(u\) occupation \(a\) and \(v\) occupation \(1-a\). The global covariance is \(P_-+a(uu^\dagger-vv^\dagger)\), is positive and bounded by one, and conserves mean particle number. The projected modes extend beyond the ball. A single seed supported in the ball makes their restrictions accessible directly from \(C_0\). The preparation has spatially varying energy density and generally evolves under the fixed Hamiltonian.
* **Supported unitary.** Take \(U=\exp(iaD)\), with \(D=i[H_B,k_g]/(2\pi)\), acting only on modes in the ball. This is the current of the prescribed weighted native energy under the regional Hamiltonian. It defines a different pure global initial state. Its restriction has \(C_B(a)=UC_0U^\dagger\), \(k_B(a)=Uk_0U^\dagger\), exactly constant entropy and exactly constant \(\log Z\). The regional observables stay in the original station basis.

## What the two terms in the first law measure

At fixed region and a fixed reference density matrix,

\[
\dot S_B=\operatorname{tr}(k_0\dot C_B)
=\operatorname{tr}(k_g\dot C_B)+\operatorname{tr}[(k_0-k_g)\dot C_B].
\]

The first term measures the change of the **expectation of weighted local energy**. The rod metric and \(k_g\) are fixed along all three paths. Their changes are zero. The changing modular kernel itself obeys \(\dot k= D\log(1-C)[-\dot C]-D\log(C)[\dot C]\), evaluated by divided differences in the regional occupation basis. Normalization gives \(\operatorname{tr}(C_0\dot k)+\partial_a\log Z=0\). These are different derivatives from \(\operatorname{tr}(k_0\dot C)\). At finite dose the identity \(D(\rho_a\Vert\rho_0)=\operatorname{tr}[k_0(C_a-C_0)]-(S_a-S_0)\) separately controls the nonlinear correction. For pure global vacuum references these traces are taken on the faithful mixed regional state.

| Period | State direction | Weighted local energy | Residual modular energy | Total entropy derivative |
|---:|---|---:|---:|---:|
| 24 | Stationary occupations | 10.54943 | 2.19758 | 12.74701 |
| 24 | Localized particle–hole occupation | 12.88211 | 1.40194 | 14.28405 |
| 24 | Supported energy-current rotation | −0.16032 | +0.16032 | 0 exactly |
| 32 | Stationary occupations | 9.86770 | 5.18749 | 15.05519 |
| 32 | Localized particle–hole occupation | 16.06398 | 2.42781 | 18.49178 |
| 32 | Supported energy-current rotation | −2.26426 | +2.26426 | 0 exactly |

The entries are nats per unit preparation parameter at \(a=0\). The two pieces add for both occupation preparations. Their relative contributions depend on the state direction and on the regulator. At \(a=0.10\), \(P=32\), the actual regional entropy increments are 1.30690 and 0.62199 nats respectively. The corresponding relative entropies to the reference are 0.19862 and 1.22719 nats, so extrapolating the tangent to a finite excitation considerably overestimates the entropy change of the localized state.

For the supported rotation the weighted-energy and residual responses cancel in the tangent. This follows because a commutator variation preserves the entropy spectrum. They individually have nonzero values. At the same finite dose of 0.10, the 16-probe RMS changes in modular evolution at modular parameter 0.05 are **0.15729**, **0.12469**, and **0.00560** for the stationary, localized and supported preparations at \(P=32\). The entropy of the last preparation is invariant at every dose. The pairs of energy responses span two independent directions already at finite regulator. These measurements supply neither a stationarity principle for generalized entropy nor a universal cancellation of its geometric and statistical terms.

The local-energy derivative per site on complete native stars is uniform (0.013742 in lattice energy units) for the stationary thermal path. It ranges from \(6.6\times10^{-8}\) to 0.15163 on those same sites for the localized particle–hole path. Particle and hole each retain over 97% of their norm inside the larger ball. Thus the second preparation actually produces an inhomogeneous local response. The independent Fourier covariance agrees to better than \(2.3\times10^{-16}\) at both resolutions. At \(P=32\) the smallest occupation is \(8.22\times10^{-9}\); all occupations and their complements exceed the \(10^{-13}\) numerical clipping threshold. The raw derivative of a modular logarithm is large near zero occupation. For this reason the record includes a bounded modular-phase observable as well as absolute kernel norms. An occupation-relative step and its double gave extrapolated entropy slopes 15.055187 and 18.491721, within \(6.3\times10^{-5}\) absolutely of the analytic derivatives. Direct compressed modular-kernel differences at the smaller dose agree within 0.5% for these two paths.

The free retarded anticommutator is an independent dynamical check. For every preparation, \(\{c_i(t),c_j^\dagger\}=[e^{-iHt}]_{ij}\) exactly. Thus the state-dependent modular flow in this experiment coexists with precisely the same propagator and the same low-energy cone. The operator amplitudes of the independent rod service also remain fixed. These data do not give a nonzero matter-induced change in their common metric.

Run `python -B code/bcc_states.py` from the package root to regenerate the numerical record. Each preparation includes finite changes in the normalized kernel, the entropy, the modular-time evolution of 16 fixed smooth spinor probes, two very small physical one-sided doses, and both standard finite doses.
