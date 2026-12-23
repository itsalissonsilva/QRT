# What survives a subdivision of a quantum transformation?

In a number-conserving exchange experiment the time of an unobserved intermediate collision can be redundant in the exterior statistical description. The statement holds for the realized joint quantum state up to a measurable change of environment modes. It holds for conditional replica derivatives at some physical cuts and fails at others. The outputs below depend on the physical populations and coherences. No transmission capacity is used as an entropy.

## Which equivalence does a regional replica require?

Represent a finite, pure-reset implementation by an isometry \(V:A\to B E\). Allow a reference entangled with \(A\). The input, reset preparation, available output algebra, interventions and reported success flags specify the experiment. Equality of unnormalized completely positive maps from input to output is necessary and sufficient for equality of endpoint probabilities for arbitrary inputs, including ancillary inputs, and effects. Equality of a postselected normalized state alone leaves its success probability undetermined. If the laboratory can intervene at an intermediate port, equivalence is required on all such interventions as well. This is the process-tensor or quantum-comb criterion at a declared set of ports. [Quantum networks and composition of instruments](https://arxiv.org/abs/0904.4483)

For two pure-reset implementations of the same channel, a minimal dilation embeds isometrically into each full environment. One finite-dimensional proof writes \(V=\sum_\alpha K_\alpha\otimes|\alpha\rangle\). Equality of channels gives the same positive Choi matrix \(\sum_\alpha|K_\alpha\rangle\!\rangle\langle\!\langle K_\alpha|\). Its nonzero-eigenvalue factorization gives a common minimal Kraus set. Each list of Kraus operators is obtained from it by an isometry on the label. Thus the same input and the same purifying reference give joint states related by environment isometries. The complete joint and output spectra agree, including their Rényi moments. Equality extends to sources for which the specified instruments remain equivalent. A cut through the individual environment ports must be tested separately. [Dilation equivalence and continuity](https://arxiv.org/abs/quant-ph/0605009)

There is a direct criterion for that test. On \(n\) copies implement the cyclic permutation \(T_{D,n}\) on the actually retained ports \(D\), acting identically on everything else. Pull it back to the input using
\[
 M_{D,n}(V)=(V^{\otimes n})^\dagger T_{D,n} V^{\otimes n}.
\]
The measurement with inputs \(\rho_1,\ldots,\rho_n\) is \({\rm Tr}[(\bigotimes_i\rho_i)M_{D,n}]\). The real and imaginary parts of an oriented cycle can be measured separately. Two implementations agree in this replica experiment on **all independently prepared replicas if and only if their pulled-back operators agree**. Products of density matrices span the entire operator space by complex linearity, proving the converse. For a mixed-reset or an open instrument use its adjoint channel in the same formula. Identical preparations alone can leave some nonsymmetric operator components invisible. A source-dependent operator identity in a neighborhood can be differentiated. At fixed input it gives equality of the ordinary-source derivatives of the replica measurements, and along a genuine refinement orbit it gives zero refinement derivative. For a conditional replica, test numerator and denominator separately. Agreement of these two operational measurements is sufficient for the quotient; a constant quotient alone can hide changes to both. For an optimized entropy comparison the allowed preparation sets and their source constraints must also correspond.

This criterion complements the earlier finding that a channel's Heisenberg operator system is independent of equivalent Stinespring representations. Here the objects being compared include a permutation of physical environment records. An arbitrary factorization of an apparatus into spatially separate records can survive in that operator even when every endpoint operation agrees.

## A coherent exchange with a native composition rule

A qubit carries a conserved excitation. A fresh port qubit starts in its vacuum. A coherent exchange of angle \(\theta\) gives \(|1,0\rangle\mapsto\cos\theta\,|1,0\rangle+\sin\theta\,|0,1\rangle\) and leaves the vacuum fixed. A number-conserving exchange Hamiltonian generates this rotation. Repeated independent ports model quantum collisions with accessible output bins. The surviving-excitation probability of one stage fixes its optical depth \(d=-2\log\cos\theta\), in the nondegenerate range \(0<\theta<\pi/2\). A total depth is measurable from end-to-end survival.

For a partition into positive depths \(d_1,\ldots,d_k\) of \(\tau\), set \(t_{i-1}=\sum_{j<i}d_j\). Direct multiplication of the gates gives
\[
 \begin{aligned}
 V_{\boldsymbol d}|0\rangle&=|0\rangle|{\rm vac}\rangle,\\
 V_{\boldsymbol d}|1\rangle&=e^{-\tau/2}|1\rangle|{\rm vac}\rangle+
 \sqrt{1-e^{-\tau}}\,|0\rangle |w_{\boldsymbol d}\rangle,\\
 |w_{\boldsymbol d}\rangle&=\sum_j
 \frac{e^{-t_{j-1}/2}\sqrt{1-e^{-d_j}}}{\sqrt{1-e^{-\tau}}}|1_j\rangle .
 \end{aligned}
\]
The squared coefficients telescope to one. A single emitted mode contains the entire excitation amplitude even for a nonuniform partition. On the physical input space
\[
 V_{\boldsymbol d}=(I\otimes W_{\boldsymbol d}) V_\tau,\qquad
 W_{\boldsymbol d}|0\rangle=|{\rm vac}\rangle,\quad
 W_{\boldsymbol d}|1\rangle=|w_{\boldsymbol d}\rangle .
\]
This follows from the actual exchange amplitudes. A receiver can undo \(W_{\boldsymbol d}\) on its image with a sequence of passive mode rotations using the measured single-stage survival probabilities. There is no dependence of the rotations on the unknown input. Orthogonal output modes are physically in the vacuum. No deletion of a record is needed in this pure-reset specimen.

The outgoing qubit channel maps its input population \(p\) to \(e^{-\tau}p\) and coherence \(z\) to \(e^{-\tau/2}z\). At finite depth it is one-to-one on density matrices. Therefore, among completions generated by these physical gates from **any** input with the observed outgoing marginal, there is exactly one attained joint state per implementation. Its conditional entropy is the maximum on this accessible set and is realized in the experiment. The conclusion would change if arbitrary initial mixed environments were also accessible.

For an ordinary preparation source \(s\), rotate the direction of a fixed-gap thermal spin,
\[
 \rho_s=[I+0.68(\cos(0.72+s)\sigma_z+\sin(0.72+s)\sigma_x)]/2 .
\]
Both the input entropy and its spectrum are fixed by this physical preparation. Send the spin through the unchanged exchange network. Then the complete conditional entropy is \(S(\rho_s)-S(\Phi_\tau\rho_s)\). Its slope equals minus the response of the outgoing reference modular generator. This is a thermal input followed by a quantum process. It does not posit a gravitational vacuum or stationarity of the outgoing state.

The following values use \(\tau=1.4\). The early cut retains the outgoing qubit and the first environment bin for its numerator, while its denominator retains just the outgoing qubit. The complete cut retains every bin. All entropies use natural logarithms.

| Realized statistical observable | Split at \(0.21\) | Split at \(0.98\) |
|---|---:|---:|
| Complete conditional entropy | 0.25192215 | 0.25192215 |
| Complete \(Q_2\) | 0.80217424 | 0.80217424 |
| Complete conditional slope in \(s\) | −0.06784027 | −0.06784027 |
| Early-bin conditional entropy | 0.09011019 | 0.22574880 |
| Early-bin \(Q_2\) | 0.93626480 | 0.82543480 |
| Early-bin conditional slope in \(s\) | +0.01059964 | −0.03711591 |

The independently calculated outgoing modular slope is \(+0.06784027\). A four-stage irregular partition gave the same complete result. Applying the two-copy permutation directly, the operator-norm differences for the complete and outgoing-only swap pullbacks were zero to arithmetic precision; the two early-bin pullbacks differed by **0.87054629**. A number counter also detects the split. At diagonal input population \(p\) the two click probabilities are \(p(1-e^{-d_1})\) and \(p(e^{-d_1}-e^{-\tau})\). Holding \(\tau\) fixed, their classical Fisher information for the split is \(p^2e^{-2d_1}(1/p_{\rm early}+1/p_{\rm late})\), equal to 1.71451 and 0.48834, respectively, for \(p=0.37\). The coarse transformation has an exactly null split direction. A laboratory with the early record has a clock for it. [Implementation](exchange.py) · [Full records](exchange.json)

## Physically recombining histories and counting a mixed record

Prepare a balanced coherent path qubit controlling these two resolutions. The gates implement \(\sum_{\alpha=0,1}|\alpha\rangle\langle\alpha|\otimes V_\alpha\) and keep all bins in the laboratory. Recombining the path without aligning the environment gives a dark-port probability \([1-\operatorname{Re}{\rm Tr}(V_0\rho V_1^\dagger)]/2\). For an excited input the measured prediction is 0.06999328. Use the path to control a passive rotation taking each actual emitted mode to the same physical receiver mode before recombination. The complete isometries then agree to \(1.7\times10^{-16}\) in Frobenius norm and the dark-port probability vanishes. Excitation exchange and coherent routing erase the subdivision witness for all inputs without measuring the clock. The split path can still be deliberately recorded or acted on before the recombiner.

For a *mixed* path choice with independently sampled probability \(r=0.32\), the same matching rotations leave the global path state tensored with the common encoded output. Keeping the record increases the realized conditional entropy by \(H_2(r)=0.62686946\) nats and multiplies the complete \(Q_2\) by \((1-r)^2+r^2=0.5648\). If the routing odds are produced by a dimensionless detuning \(\Delta\), with \(r=(1+e^\Delta)^{-1}\), its entropy derivative is \(-0.16402074\) nats per detuning. The outgoing channel is unchanged. For a classical ensemble of alternative schedules with unnormalized weights \(w_\alpha\), the endpoint instrument sums to \((\sum_\alpha w_\alpha)\Phi_\tau\). Operational interchangeability by itself never fixes this scalar. A probability distribution over mutually exclusive preparations normalizes it by the law of the source, while a trace over distinct equilibrium apparatus configurations retains their partition factor. This distinction concerns actual preparations and statistical weights.

## An emergent subdivision limit with noncommuting transformations

A second implementation in the same qubit and vacuum-port architecture adds a coherent drive \(H=0.83\sigma_x/2+0.27\sigma_z/2\). Let \(A(\rho)=-i[H,\rho]\) and \(D(\rho)=\sigma_-\rho\sigma_+-\{\sigma_+\sigma_-,\rho\}/2\). The actual exchange of depth \(h\) generates \(e^{hD}\) by the preceding calculation. For each elementary stage the physical pulse sequence implements \(S_h=e^{hA/2}e^{hD}e^{hA/2}\). The Frobenius norm of the generator commutator is 1.01654. At finite spacing the split orbit therefore has observable corrections.

Expanding all three bounded superoperators through second order gives \(S_h=I+h(A+D)+h^2(A+D)^2/2+O(h^3)\). On any finite \(\tau\), the remainder is bounded in diamond norm by a constant times \(h^3\). Telescoping products of the contracting channels bounds the error for **arbitrary nonuniform positive partitions** by \(C\tau(\max h_i)^2\). This derives the limiting endpoint instrument \(e^{\tau(A+D)}\) from repeated native operations. It need not be assigned to the individual finite stages. All channel superoperators at finite \(\tau\) are invertible as linear maps; each realized conditional entropy on the chosen completion set remains \(S(\rho_s)-S(\Phi\rho_s)\). For these faithful source states the output eigenvalues stay away from zero, yielding the same convergence in entropy and its first source derivative. The environment dimension can grow with the refinement because the complete joint spectrum is always the input spectrum.

For the continuous generator the complete conditional entropy is 0.22553693 nats, its source slope is \(-0.05543274\), and \(Q_2=0.81668296\). The trace distances of the normalized Choi matrices for 2, 8, 32 and 64 uneven stages are \(7.81\,10^{-3},4.81\,10^{-4},3.00\,10^{-5},7.48\,10^{-6}\). At 64 stages the conditional-slope error is \(2.74\,10^{-7}\). These are Choi-state distances, not measured diamond norms. The analytical telescoping bound is for the diamond norm.

Even an unresolved receiver has a specified aperture. Within an optical-depth window \(\delta\) divided equally into \(m\) bins, a physical receiver coupling to the *uniform* superposition of bins captures the fraction
\[
 F_m=\frac{\tanh(\delta/4)}{m\tanh(\delta/(4m))}
 \quad\longrightarrow\quad
 \frac{4}{\delta}\tanh(\delta/4)
 =1-\delta^2/48+O(\delta^4)
\]
of the emitted probability in that window. This follows by summing the measured exponential mode amplitudes before squaring. Aligning to the native emitted mode instead captures all of it. At fixed \(\delta\), subdividing more finely does not eliminate the finite-bandwidth mismatch. The receiver, its access to time bins and the path preparation are consequently part of any claim of statistical invariance.

## Implication for a common Ward identity

For \(d_1+d_2=\tau\) the complete replica and its ordinary-source derivative satisfy \((\partial_{d_1}-\partial_{d_2})\log Q_n=0\) at every allowed \(n\) and for every input. The analogous endpoint probability identity holds before normalization. Both statements follow from contracting the same native operations. The early-cut replica violates the first identity and can even change the sign of its source slope. Thus a physical family of seams for which the swap pullbacks descend through refinement gives a testable mixed Ward identity. This example supplies such a family and also specifies exactly which interventions or detectors destroy it.

The null direction changes only the allocation of a measured total optical depth. Varying that total changes the survival probability. Time ordering, the emitter and the reference for the drive remain physical. No spatial refoliation, relative boost, energy-to-curvature susceptibility or vacuum area coefficient has been extracted. A gravity experiment would have to establish the pullback identity at the *spatial cut used for its actual vacuum completion* under normal deformations of the same physical process. Neither the complete joint replica identity in this network nor its successful two-port interference experiment establishes that additional statement.

Run the following from the extracted workspace root with Python, NumPy and SciPy. Adding the optional flag \(\texttt{--write}\) replaces the archived JSON.

~~~powershell
python -B investigations/statistical-mechanics/refinement/equivalence/exchange.py
~~~
