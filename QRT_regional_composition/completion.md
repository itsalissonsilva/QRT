# Exterior completion depends on the observed algebra

The two completion problems relevant to the proposed gravitational equation retain different information. In the earlier BCC experiment the receiver retained both the matter \(M\) and the geometry-bearing endpoints \(R\). The Lorentzian matter first law refers to \(M\). Moving \(R\) to the unobserved side has an exact variational cost that can be computed before identifying any statistical quantity with area.

## 1. Changing the retained algebra

Work at a finite regulator in a joint laboratory \(MRE\). A common admissible set \(\mathcal L\) incorporates the actual preparation, support restrictions and independently specified physical charge or energy budget. Use one reference trace, common spatial cut and common transport of the measurement algebra. The same reasoning applies to a joint readout channel followed by discarding its \(R\) output, provided the entropy being optimized is the entropy of the same global completion in both problems. Write \(r=\rho_{MR}\), \(m=\mathrm{Tr}_R r\), and
\[
 F_X(x)=\sup_{\omega\in\mathcal L,\ \omega_X=x}S(\omega),\qquad
 C_X(x)=F_X(x)-S(x).
\]
The earlier \(S_{\max}\) with the complete regional readout is \(C_{MR}\). With only the matter marginal observed, \(C_M\) includes \(R\) in the exterior. For any feasible \(r\), subtracting the two definitions gives
\[
 \boxed{C_M(m)=C_{MR}(r)+S(R|M)_r+G(r)},\qquad
 G(r)=F_M(m)-F_{MR}(r)\ge0.
\]
The inequality follows by inclusion of feasible sets. \(G\) counts the increase in maximum *global* entropy obtained by dropping the measured frame marginal and its matter correlations. The conditional term equals \(S(R)-I(R:M)\) for the measured joint marginal, so it can have either sign. Applying the formula twice to three nested readouts gives an exact chain rule. The successive \(G\)'s telescope to the total increase.

For affine equality constraints \(Q_a=q_a\), suppose the maximizing states \(\omega_m,\omega_r\) exist, \(\omega_m\) is faithful on the admissible support, and its entropy multiplier equation holds on that support. Then
\[
 G(r)=D(\omega_r\Vert\omega_m).
\]
Indeed \(-\log\omega_m=cI+\sum_a\lambda_a Q_a+\mathcal N_M^*(L_m)\) there. Both maximizers give the same expectation of each term on the right. Substitution in relative entropy gives the result. For an inequality budget, equality also requires equality of the corresponding active constraint pairings; the original difference of suprema remains exact without that assumption. These statements extend to a relative-entropy objective with a specified faithful prior by replacing maximum entropy with the corresponding maximum free entropy throughout. The latter is a different functional when the mean preparation energy changes. [Previous QRT completion construction](../QRT_completion_foundation/operator/README.md) · [Maximum-entropy variational principle](https://doi.org/10.1103/PhysRev.106.620)

If the optimizers coincide at the reference and vary smoothly through faithful states, \(G\) has no linear term. Its Hessian along a curve is the positive form
\[
 G''(0)=\operatorname{Tr}\bigl[X\,D\log_{\omega_0}[X]\bigr],\qquad
 X=\dot\omega_r-\dot\omega_m,\quad
 D\log_\omega[X]=\int_0^\infty(\omega+t)^{-1}X(\omega+t)^{-1}\,dt .
\]
This follows by the second-order expansion of the relative entropy between the two optimizers, with normalized states. A pure vacuum need not have a nonsingular entropy Hessian. For the earlier finite-dimensional BCC preparation the replacement is the original energy bound. A unique ground state at gap \(\Delta>0\) and original excess energy \(O(s^2)\) bound every admissible completion's excited weight by \(O(s^2)/\Delta\). Its entropy is at most \(h_2(p)+p\log(D-1)=o(|s|)\) at fixed dimension. Both optimization problems then have \(F_X=o(|s|)\) and \(G=o(|s|)\), provided the same pure completion is feasible. The derivative is taken before removing the regulator. [Original vacuum and preparation assumptions](../QRT_statistical_foundation/README.md)

Thus in either setting with \(G'(0)=0\),
\[
 \dot C_M=\dot C_{MR}+\dot S(R)-\dot I(R:M).
\]
In the pure gapped protocol specifically, \(\dot C_{MR}=-\dot S(MR)\) and \(\dot C_M=-\dot S(M)\). On a successful orbit with \(\dot C_{MR}=\eta\dot A|_V\), extending the same area law with the same coefficient to the matter readout requires \(\partial_s S(R|M)=0\) on that orbit. More generally, without an assumption on the two optimizers, the required extra term is \(\partial_s[S(R|M)+G]\). Regional stationarity of \(K_M+K_R+K_{\rm corr}\) does not supply this condition.

## 2. What the original numbers say with the observed algebra changed

The following signed slopes are reconstructed from the existing eight-link cyclic archive at \(\gamma=0.008\), retaining the same energy budget and positive pulse convention. Each row applies the nested identity to the measured modular split. \(\dot S(R|M)=\dot K_R+\dot K_{\rm corr}\), with all modular operators held at their reference values. The middle column is a statistical first-law derivative. No boundary orientation convention is needed to set its sign.

| Physical pulse | \(\dot C_{MR}\) | \(\dot S(R|M)\) | \(\dot C_M=-\dot K_M\) |
|---|---:|---:|---:|
| One frame squeeze | \(-0.527194972\) | \(+0.527194972\) | \(0\) within numerical precision |
| Assisted edge | \(+0.294786518\) | \(-0.294714073\) | \(+0.000072445\) |
| Local matter mass commutator | \(-3.469452187\) | \(+0.000003593\) | \(-3.469448594\) |

The independently calibrated flat-area prediction for the assisted edge is \(+0.294378032\). It was compared in the original work with the first column. Applying that calibration to the last column changes the observable. In particular, the solved squeeze orbit has a large conditional-entropy contribution from the retained frame. This explains directly why its apparent compensation disappears upon retaining only the Lorentzian matter observables. The two-station experiment is a seam measurement. The geometric fixed-volume claim on the specified extended orbits has its separately stated continuum and preparation assumptions. [Archived modular split](../QRT_shared_frame_charges/modular/charges.json) · [Independent flat calibration](../QRT_statistical_foundation/cyclic/joint.json)

## 3. Which physical multiplier sets the orientation?

At a regular maximum on a fixed finite-dimensional admissible support, vary the measured constraints and channel smoothly. Use the Lagrangian
\[
 S(\omega)+\sum_a\lambda_a\left(q_a-\langle Q_a\rangle_\omega\right)
 +\operatorname{Tr}\bigl[L_m(m-\mathcal N_M(\omega))\bigr].
\]
Differentiating its optimal value and subtracting \(S(m)\) gives
\[
 \dot C_M=-\operatorname{Tr}(K_M\dot m)
 +\operatorname{Tr}\{L_m[\dot m-\dot{\mathcal N}_M(\omega_m)]\}
 +\sum_a\lambda_a[\dot q_a-\langle\dot Q_a\rangle_{\omega_m}] .
\]
Here \(K_M=-\log m\) at the reference. The constraint operators, their measured expectation values and any movement of the cut refer to a common comparison space. If the global reference is already the entropy optimum for the independently given \(q_a\) and \(m\) is its own marginal, one may take \(L_m=0\). At fixed charges and fixed readout, only \(-\operatorname{Tr}(K_M\dot m)\) remains. If a charge or its measuring operator changes, the work term has the sign fixed by the Lagrangian. This equation explains why switching signs on an endpoint entropy cannot substitute for specifying what the exterior holds fixed. It is a statement about a regular entropy optimum. The finite-gap argument in §1 covers the singular pure reference separately.

## 4. Exterior capacity from a physical boundary charge

There is a simple sufficient construction for the matter completion that makes the orientation explicit. Let an independently established additive conserved charge \(Q\) be shared between the measured matter and its exterior. Suppose the physical shell at \(Q_0\) admits the decomposition
\[
 \mathcal H_{\rm adm}=
 \bigoplus_q \mathcal H_M(q)\otimes\mathcal H_E(Q_0-q),\qquad
 d_E(b)=\dim\mathcal H_E(b).
\]
The hypotheses here specify a shell, a finite regulator, full sector multiplicities and uniform sampling on that shell. A kinematic conservation law alone does not select uniform sampling. For any feasible \(m=\bigoplus_q p_q m_q\) with arbitrary quantum states \(m_q\) in their blocks, dephasing between shell sectors preserves \(m\) and can only increase global entropy. Within each sector, subadditivity and the dimension bound give a maximum at \(m_q\otimes I_E/d_E(Q_0-q)\). The same sector record occurs in both global and marginal entropy. Hence
\[
 C_M(m)=\sum_qp_q\log d_E(Q_0-q),\qquad
 K_M|_q=\log\!\left(\dim\mathcal H_{\rm adm}\right)-\log d_E(Q_0-q)
\]
where \(K_M\) refers to the regional marginal \(m_0\) of the unperturbed uniform shell. The first equality is an exact optimum. The second follows independently by tracing the normalized shell projector. At finite perturbation, substituting these expressions in relative entropy gives
\[
 [S(m)+C_M(m)]-[S(m_0)+C_M(m_0)]=-D(m\Vert m_0).
\]
This derives regional matter–completion equilibrium, its sign, and its second-order loss from a single statistically sampled shell. Consequently \(\delta C_M=-\delta\langle K_M\rangle\) on every feasible marginal perturbation about that reference. The exterior construction uses the physical charge and its multiplicity, with no assigned local material spring or energy per boundary element.

If that same exterior has an independently reconstructed fixed-volume area \(a_b\) on each accessible charge sector and its area expectation is \(\sum_q p_q a_{Q_0-q}\), the identification for arbitrary small sector reweightings has a precise content:
\[
 \log d_E(b)-\eta a_b=\text{constant}
\]
on the connected set of exchangeable sectors. Necessity follows by transferring a small probability between each pair of accessible sectors; sufficiency follows by averaging. More generally the difference need only annihilate the physically accessible tangent span, which may be smaller. With additional fixed linear charges it can include their conserved gradients. For a nonlinear price-to-area readout use its independently determined differential at the reference in this test. A smooth large-reservoir sector gives \(\delta C_M=-\nabla_b\log d_E\cdot\delta q_M\) for a narrow charge transfer at fixed \(Q_0\). The sign is fixed by \(b=Q_0-q_M\). Only a physical identification of this outward transfer with the measured rod-area response fixes its signed gravitational meaning. For one scalar exchange at a single point the ratio of two nonzero slopes defines a coefficient automatically. Independent shapes, distinct charge transfers and different observers test whether it is the same coefficient.

This recovers a capacity mechanism already visible in the QRT counting and fusion constructions and locates its limitation in the present modular problem. The tracial shell's \(K_M\) is a scalar within each charge block. On the algebra of strictly charge-preserving block observables its modular automorphism is the identity. If physical matter observables can change the subsystem charge using a reference or an exchange operation, \(K_M\) gives relative phases between charge blocks. Establishing the actual Lorentzian ball transformation then requires deriving the physical charge spectrum and that action on the declared algebra. A nontracial preparation can yield a nontrivial within-block modular action, but its ensemble weights or physical work constraints must enter the optimization. [Prior constrained counting](../QRT_statistical_origin/counting/README.md) · [Prior material assembly](../QRT_composition_origin/fusion/README.md) · [Prior physical boundary charge](../QRT_transformation_charge/sewing/README.md)

The constructive test is to identify the physical charge exchanged across a seam and compute the exterior completion indexed by the *matter* readout, then compare its changes with independently priced areas. The new nested identity specifies exactly what is lost if the complete endpoints are treated as observations during that calculation. Neither the algebraic sign nor a multiplicity inferred from the desired area law can establish the missing Lorentzian identification.

