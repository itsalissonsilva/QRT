# What a classical geometric reading can preserve

Two distinctions affect the use of reference discrimination in a quantum theory of overlapping regions. A single classical instrument can reproduce the first moments of incompatible observables. Preserving their finite discrimination experiments is a stronger demand. In addition, a small loss **per copy** for an arbitrary collective readout can coexist with complete loss of the relevant first state variation.

## A finite lower bound for two overlapping matter receivers

Work on three qubits \(A,B,C\). The regional algebras \(AB\) and \(BC\) are restrictions of the same physical system. Set \(P=Z_A Z_B,\ Q=X_B X_C\) and use the faithful marginal \(\rho=(I+0.43P+0.57Q)/8\). It is positive because \(PQ=-QP\) and \(0.43^2+0.57^2<1\). It can also be the reduction of a pure reference with an inaccessible purifying register. The completion first-law scores on \(ABC\), up to constants, are \(\operatorname{atanh}(0.43)P\) and \(\operatorname{atanh}(0.57)Q\). This is a finite test of what one classical instrument can read from actual overlapping reductions.

For either observable \(P_i\in\{P,Q\}\), use the finite calibrated challenge \(\xi_i=(I+\epsilon P_i)/8\) against \(I/8\); a known choice of tilt fixes the same polarization for both. For arbitrary classical instrument effects \(E_z\), write \(w_z=\operatorname{tr}(E_z)/8,\ x_{iz}=\operatorname{tr}(E_zP_i)/\operatorname{tr}E_z\), omitting zero effects. The lost relative entropy \(\Delta_i\) is the sum over \(z\) of Jensen gaps of \(f(t)=t\log t\). Conditional on \(z\), the two values \(1\pm\epsilon\) have mean \(1+\epsilon x_{iz}\) and variance \(\epsilon^2(1-x_{iz}^2)\). Since \(f''(t)\ge 1/(1+|\epsilon|)\) on this interval,
\[
 \Delta_i\ \ge\ \frac{\epsilon^2}{2(1+|\epsilon|)}\sum_z w_z(1-x_{iz}^2).
\]
Anticommutation gives \(x_{1z}^2+x_{2z}^2\le1\) in every normalized effect. The sum of losses therefore exceeds or equals \(\epsilon^2/[2(1+|\epsilon|)]\), whatever processing is applied to the single outcome. At \(\epsilon=0.4\) this lower bound is \(0.05714\) nats.

Now use the four positive effects \(E_{st}=[I+(sP+tQ)/\sqrt2]/4,\ s,t=\pm1\). Scaling the recorded means of \(s\) and \(t\) by \(\sqrt2\) recovers the two expectation values on **every** state. In eight independently drawn matrix tangents the two completion derivatives matched the calibrated means within \(2.27\times10^{-10}\), although this instrument's total discrimination loss was \(0.08346\) nats. This construction is a measurement-theoretic control; the pointers in it have no claimed geometric meaning. In a geometric experiment each cut can have its own physical setting and separate identically prepared copies. A commutator obstruction applies only on a code that retains the relevant commutator. [Implementation](overlap.py) · [Recorded results](overlap.json)

## Why two vanishing loss rates do not prove a continuum Ward identity

Encode a logical qubit in two physical banks by \(0\mapsto 00,\ 1\mapsto11\). At \(|\Omega_a\rangle=\sqrt a|00\rangle+\sqrt{1-a}|11\rangle\) the retained bank has diagonal probabilities \(a,1-a\). In the pure, fixed-regulator completion protocol its derivative along this family is \(dC_M/da=\log[a/(1-a)]\). The reference challenge on the logical code at unit tilt is \(\xi_a=\operatorname{diag}(a,1-a)\) against \(I/2\).

Suppose an apparatus jointly reads total spin \(j\) on \(N\) logical copies. This is an ordinary basis-independent physical spectrum measurement. For the two diagonal calibration states, the conditional irrep block factors into a spin-\(j\) state and a maximally mixed multiplicity space. The relative entropy lost after recording \(j\) satisfies
\[
 0\le N D(\xi_a\Vert I/2)-D(p_a(j)\Vert p_{1/2}(j))
 =\sum_j p_a(j)[\log(2j+1)-S(\xi_{a,j})]\le\log(N+1).
\]
The loss per copy tends to zero. Even the per-copy loss from pooling **two** block readings into \(j_1+j_2\) tends to zero. Indeed with \(a>1/2,\ h=(1-a)/a\), the output log likelihood is an affine function of \(j\) plus
\[
 r_N(j)=\log\!\left[\frac{1+h+\cdots+h^{2j}}{2j+1}\right]\ \in[-\log(N+1),0].
\]
At any fixed total the log likelihoods of the allocations differ by at most \(2\log(N+1)\). The conditional relative-entropy chain rule bounds the pooling loss by the same quantity. However, **every** pure tensor power \(|\Omega_a\rangle^{\otimes N}\) of the logical code belongs entirely to the \(j=N/2\) subspace. Every function of this readout has exactly zero derivative there, for every \(N\). The modular score at \(a=3/4\) has derivative \(\log3\). The collective device has lost the state's orientation relative to the physical banks. [Keyl and Werner, spectrum estimation](https://arxiv.org/abs/quant-ph/0102027) · [Numerical experiment](collective_readout.py) · [Rates and first variations](collective_readout.json)

A local geometric certificate must control the derivative on the physical tangent space in the order in which the meter, copies and continuum limit are taken. The finite test in the main report uses a fixed independently defined area instrument applied to each prepared copy. A collective protocol that approaches the same discrimination *rate* while changing the instrument with \(N\) cannot replace it without such control.
