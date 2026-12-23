# Regional equilibrium, joining and time-dependent response

## When equilibrium commutes with restricting a receiver

Fix the regional algebras, budget-preserving preparations, and reference. On their tangent spaces let \(R_i\) be the differential of physical restriction to region \(i\), \(R=(R_1,\ldots,R_m)\), and \(G\) the joint state generator after release. Let \(\Pi_J,\Pi_i\) be state-space equilibrium projections obtained from the joint and local redistribution protocols. For a native semigroup with faithful stationary state, one can use Cesàro averages in finite dimension. Pointwise convergence requires decay of the remaining modes. A projection from a reduced description of the experiment must be specified separately from its stationary projection.

The map \(R_i\Pi_J-\Pi_iR_i\) compares two experiments with different orders of operations. If \(R_i e^{tG}=e^{tG_i}R_i\) for all \(t\), time averaging gives \(R_i\Pi_J=\Pi_iR_i\). This is a sufficient, measurable condition. More generally, with \(G_{\mathrm{loc}}=\bigoplus_i G_i\), the exact discrepancy at time \(t\) is

\[
Re^{tG}-e^{tG_{\rm loc}}R
 =\int_0^t e^{(t-s)G_{\rm loc}}(RG-G_{\rm loc}R)e^{sG}\,ds .
\]

It follows by differentiating the product inside the integral. This identifies boundary transfers and joint operations that a proposed isolated local generator misses. Currents into a cell can be included as separately measured boundary inputs. Even if the projections commute with restriction, the joint invariant space can contain statistical records in \(\ker R\).

There is a finite-dimensional test for visibility of such records during an entire unforced passive observation. On an invariant joint tangent space of dimension \(d\), a perturbation \(x\) remains invisible to every one of these local marginal readings at all future times exactly when

\[
x\in H_\infty=\bigcap_{j=0}^{d-1}\ker(RG^j).
\]

Analyticity gives necessity. Cayley–Hamilton applied to \(G\) gives sufficiency. If the first nonzero \(RG^j x\) occurs at \(j=p\), the local signal begins at order \(t^p/p!\). The larger instantaneous kernel \(\ker R\) suffices for all times precisely when it is \(G\)-invariant. This last condition is equivalent to existence of a linear closed evolution on \({\rm im}\,R\), while realizing that evolution with autonomous physical local generators is an additional test. For intervention protocols, the intersection must also include words in the allowed intervention maps and propagators, and for multi-time output records the corresponding instruments. Equality of one-time marginals alone does not establish process equivalence.

## What joining changes

Use compatible local and joint optimizer problems and their physical disjoint receivers. Write \(J=J_m+\sum_i\Gamma_i\) for the loss on joining, including the correlation redistribution bill and local optimizer slacks. Define the *measured* geometric difference \(H=\sum_i A_i-A_J\) using each region's own boundary. For glued pieces with an unchanged smooth common face it contains the two internal faces. Seam walls, overlaps, deformations and moving boundaries require their measured terms. The older joining identity supplies \(C_J=\sum_i C_i-J\), with \(J_m=2\ln2\sum_i q_i\) only under the stated asymptotic redistribution tasks. [Regional optimization and resource accounting](../QRT_native_quantum_composition/regions/README.md) · [Quantum state redistribution](https://arxiv.org/abs/quant-ph/0612050)

On differentiable two-sided preparations set \(D_i=\delta C_i-\eta\,\delta A_i\), and likewise for the joint observer. Differentiation at the compatible reference, followed by physical equilibration, gives

\[
\begin{split}
D_J\Pi_J={}&\sum_i D_i\Pi_i R_i
 +\sum_iD_i(R_i\Pi_J-\Pi_iR_i)\\
 &-(\delta J-\eta\,\delta H)\Pi_J .
\end{split}
\]

This identity separates a mismatch of the equilibration protocols from a response of the joining resources or boundary. If every local law holds, commutation with restriction plus \((\delta J-\eta\,\delta H)\Pi_J=0\) suffices for the joint law. When the restrictions commute, the seam condition is necessary on those equilibrated tangents as well. A joint preparation with \(R_i x=0\) and \(\delta J(x)\ne0\) is a sensitive test. It requires a measurement of the geometric seam on the same preparation. If local coefficients are \(\eta_i\), applying the formula to \(D_i^{(i)}+(\eta_i-\eta)\delta A_i\) keeps the normalization differences explicit. The local-law step also requires the restricted preparation to respect its stated local budgets. A fixed *total* volume or energy budget alone need not fix the local ones.

For a time-dependent state the same balance holds with time derivatives along its path wherever the optima are differentiable. Equilibrium can carry a nonzero constant joining cost. A change in that cost can occur through reversible evolution. Measuring a flux requires transport records, and measuring irreversibility requires a specified release, reservoir or loss of physical access. The earlier regional routing experiments provide both kinds of control. [Local equilibrium and reversible joining](../QRT_statistical_phase/sewing/README.md)

## Causal response from the native generator

Work on a finite-dimensional state tangent space with its physically chosen distinguishability inner product, for example the relative-entropy Hessian at a faithful reference. Let \(P\) be the orthogonal projection onto accessible deviations for the selected records and \(Q=I-P\). Set \(X=Px\), \(Y=Qx\) and write \(G_{PQ}=PGQ\) with the corresponding block domains. Eliminating \(Y\) from \(\dot x=Gx\) gives the exact reduced equation

\[
\begin{split}
\dot X(t)&=G_{PP}X(t)+G_{PQ}e^{tG_{QQ}}Y(0)
   +\int_0^t K(t-s)X(s)\,ds,\\
K(t)&=G_{PQ}e^{tG_{QQ}}G_{QP}.
\end{split}
\]

The compression \(G_{QQ}\) acts on the unresolved tangent subspace. Its evolution need not be a channel on physical states. Laplace transformation for sufficiently large \({\rm Re}\,z\) gives \([z-G_{PP}-G_{PQ}(z-G_{QQ})^{-1}G_{QP}]^{-1}\) for the projected resolvent. Its poles, overlap with the injected source, and overlap with the receiving covector determine the observed relaxation. The initial hidden term is measurable by preparing states with the same \(X(0)\) and different unresolved records. This is the finite-dimensional projection-operator construction. [Mori’s original derivation](https://doi.org/10.1143/PTP.33.423)

For a stationary state \(\Omega\) and an independently controlled weak drive \(u(t)V\) added to the preparation generator, the retarded susceptibility of a fixed differentiable discrepancy is

\[
\chi_D(t)={\bf1}_{t>0}\,D(e^{tG}V\Omega).
\]

An explicitly driven detector adds its own instantaneous derivative. The same formula applies componentwise to compatibility differences between price, clock and propagation records. At a faithful reference, the susceptibility can also be measured with a physically accessible exponential tilt. For \(\Omega_h\propto\exp(\log\Omega+hB)\) the initial tangent is \(\int_0^1\Omega^s(B-\langle B\rangle)\Omega^{1-s}\,ds\). If a centered operator \(O\) represents \(D\), its regression equals the corresponding Kubo–Mori correlation between \(e^{tG^*}O\) and \(B\). This fluctuation relation describes the specified preparation field. Other drives can have a different response.

If a reduced redistribution semigroup is reversible in this inner product, has stationary projection \(\Pi\), and has gap \(g>0\) on its orthogonal complement, then for initial \(b\) and \(D\Pi=0\),

\[
|D(e^{tG}b)|\le \|D\|_*\,\|(I-\Pi)b\|\,e^{-gt}.
\]

If \(D\Pi\) survives, its response persists. A nonnormal generator can have transient amplification in a chosen observable norm, so a spectral-gap estimate requires an appropriate semigroup bound. For skew-adjoint closed evolution \(G_{PQ}=-G_{QP}^{\dagger}\), and the memory equals minus the unresolved force correlation kernel in the chosen invariant inner product. Finite unitary systems can recur. For an open Markov semigroup with faithful invariant \(\Omega\), data processing implies \(-dS(\rho_t\|\Omega)/dt\ge0\). Turning this quantity into heat entropy production requires a physical accounting of reservoirs and work. [Spohn, entropy production for quantum dynamical semigroups](https://doi.org/10.1063/1.523789)

## A two-record test after the general derivation

Consider two neighboring exterior qubits \(E_A,E_B\). Each has its own independent, unchanged receiver matter register. The full matter marginal is fixed throughout. The two source certificates are the expectations \(x=\langle X_AX_B\rangle,\ y=\langle Y_AX_B\rangle\), with \(r^2=x^2+y^2<1\). These Pauli products anticommute and square to the identity. The projected local problems admit maximally mixed exterior qubits. The unique maximum-entropy joint exterior state at fixed \(x,y\) is

\[
\rho(x,y)=[I+xX_AX_B+yY_AX_B]/4 .
\]

Indeed it is the Gibbs exponential of a linear combination of the certificate operators, with multipliers \((x,y)\operatorname{atanh}(r)/r\). The entropy maximum extends to the complete matter marginal by taking its product with this state, by subadditivity. Thus \(C_i=\ln2,\ C_J=S(\rho)\), the local optimizer slacks vanish, and

\[
J(r)=\sum_i C_i-C_J=\tfrac12[(1+r)\ln(1+r)+(1-r)\ln(1-r)] .
\]

The states in this controlled family can be separable. What is transported here is their bipartite correlation. The reference \(I/4\) and both local states are invariant. The \(x,y\) inputs describe the family of actually certified preparations after release. If the certificates are discarded and the union is optimized using only the one-site marginals, the operational joining task changes.

After release apply a coherent rotation generated by \(\omega Z_A/2\) and random \(X_A\) flips at Poisson rate \(\gamma/2\), with the flip record discarded. Both act trivially on \(E_B\). In units \(\hbar=1\), the adjoint equations give

\[
\dot x=-\omega y,\qquad \dot y=\omega x-\gamma y .
\]

Both complete local marginals remain exactly at their references. For an instrument that reads only \(x\), the hidden initial signal is \(-\omega y(0)e^{-\gamma t}\) and the memory is \(K(t)=-\omega^2e^{-\gamma t}\). A matched pair with the same measured \(x(0)\) and opposite hidden \(y(0)\) first separates at slope \(-2\omega y(0)\). The two observable relaxation poles are \(-\gamma/2\pm\sqrt{\gamma^2/4-\omega^2}\). Direct differentiation gives a separate quantitative prediction for the independently optimized resource bill,

\[
\dot J=-\gamma\,y(t)^2\,\operatorname{atanh}(r)/r.
\]

Here \(S(\rho_t\|I/4)=J(r)\), so the negative of the joining rate measures entropy production relative to the stationary reference. With the flip channel disabled, the joint resource stays constant while a one-record observer still sees oscillations and memory. At a product reference the leading cost is \(r^2/2\) and its first derivative vanishes. A finite initial correlation with \(r>0\) gives a nonzero first variation in its radial direction.

At \(\omega=1.1,\gamma=1.4,(x_0,y_0)=(0.55,0.25)\), the global joining cost falls from \(0.1956364\) to \(0.00020618\) nats at \(t=5\). In the closed rotation control it stays at \(0.1956364\) nats. The verification evolves the full \(4\times4\) density matrix and computes the two partial traces, joint spectrum, entropy derivative from the matrix logarithm, and the entire retarded integral. The largest discrepancy across the sampled times was \(5.1\times10^{-16}\). This tests composition and reduced dynamics. It supplies no geometry or gravitational normalization. [Calculation](verify_dynamics.py) · [Numerical record](dynamics.json)
