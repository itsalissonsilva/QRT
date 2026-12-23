# Buying a shared label while preserving a regional quantum record

For a specified regional receiver, an optimized quantum completion has an exact operational interpretation as a **worst-case signed acquisition price**. It is the entanglement cost of transferring an unknown compatible exterior to the receiver while preserving its purification. This price and the yield of additional shared labels occupy one attainable resource frontier. A second experiment on an ordered bank of quantum pairs implements a frozen extraction and acquisition protocol whose first variations can be controlled directly.

## A common operational frontier for mixed completions

Fix the finite-resolution receiver \(M\), the exterior \(E\), its accessible set of states, the original preparation budgets, and a recorded **full** marginal \(\sigma_M\). Let \(\Gamma\) be the nonempty compact set of jointly feasible \(EM\) states. Registers in \(E\) and \(M\) are coherently accessible to the sender and receiver of the transfer. Local processing and one-way classical communication from sender to receiver are free. Processing energy, gate counts and the time taken by those messages are omitted from this particular account. A physical memory may constrain the preparation without supplying its purification to the transfer parties.

The sender and receiver receive \(N\) independent repetitions of **one unknown member** of \(\Gamma\). Each repetition can itself be the fully correlated collection of all microscopic degrees of freedom of a region. Transfer the \(E\) registers to the \(M\) laboratory. The joint output must approach the original state with any purifying reference, with vanishing error uniformly on \(\Gamma\). An initial and a final supply of independent maximally entangled pairs across the two laboratories are both recorded. Their difference per repetition is the signed ebit cost. Under this accounting, the compound-source state merging theorem gives

\[
 r_{\mathrm{merge}}(\Gamma)
 = \sup_{\rho\in\Gamma}\frac{S(E|M)_\rho}{\ln 2}
 = \frac{\max_{\rho\in\Gamma} S(EM)_\rho-S(\sigma_M)}{\ln 2}
 = \frac{C_M}{\ln 2}.
\]

The first equality is an operational converse and a uniform achievability result. The second uses the physical marginal constraint. Thus the **largest guaranteed signed yield** after the transfer is \(-C_M/\ln2\). A negative value is a deficit of ebits. Distilling unspecified entanglement from \(\rho_{EM}\) with no transfer requirement is a different task. If the recorded data fix only some expectations of \(M\), the operational formula is \(\sup_\Gamma S(E|M)/\ln2\), and subtracting the entropy of any single arbitrarily chosen marginal can give a different value. Unknown states varying independently or adversarially from one repetition to the next, restrictions on the merging operations, or unavailability of the stipulated exterior require a separate coding theorem. [Universal state merging](https://arxiv.org/abs/1106.2850) · [Known-source merging](https://arxiv.org/abs/quant-ph/0512247) · [Classical communication and source uncertainty](https://arxiv.org/abs/1401.6063)

An independent physical supply device makes this a joint acquisition problem. Each charged qubit attempt passes perfectly with probability \(p>0\), otherwise it erases with a public flag. Clients commit before seeing that flag. Classical feedback is free. Attempts are independent of the input state and of earlier flags. This service can distribute \(p\) reliable ebits per attempt by sending halves of Bell pairs. Conversely, an ebit account simulates the service by drawing its native Bernoulli outcome after commitment and teleporting the input on success, or discarding it on failure. The failure environment is outside the parties' access as in the physical erasure channel. With at most \(Nu+o(N)\) attempts, \(Npu+o(N)\) ebits suffice with probability tending to one by concentration (choose, for example, a positive \(N^{2/3}\) overhead). This simulation also works for interleaved adaptive protocols with entangled inputs. Thus under this ledger the two resources are asymptotically interconvertible. It would be invalid to use the simulation as a time-of-flight protocol or to leave its classical messages unpriced in an account that charges them. [Erasure channel capacities](https://arxiv.org/abs/quant-ph/9701015)

Let the parties start with \(Nb\) independent expendable ebits and require \(Nd\) final independent ebits in addition to the merged state. A returned catalyst enters both sides, with its original state and decoupling specified. In the following formula ordinary banks of ebits are counted, with no free, unbounded entanglement-spread catalyst. The attainable closed boundary is

\[
 b+pu-d\ \ge\ C_M/\ln2,\qquad
 u_{\min}(b,d;\Gamma,p)=\frac{[d+C_M/\ln2-b]_+}{p}.
\]

For the converse simulate every attempted use as above, including those used directly on the exterior. The protocol would then be a uniform merging code with net ebit cost at most \(b+pu-d\). Achievability generates ebits from the attempts, applies a uniform merging code, and retains the stipulated output bank. The closed rate statement permits a sublinear setup stock paid through the channel. It applies to deterministic or uniformly concentrated use budgets, not an arbitrary unbounded stopping rule justified only by its mean. There is no independent conservation postulate. Both the expenditure and the guaranteed yield are boundary values of the same achievable task. On the active branch the marginal demand price is \(1/p\); changes of the compatible family, stock and physical capability give

\[
 p\,\delta u_\min+u_\min\,\delta p
 =\delta d-\delta b+\delta C_M/\ln2 .
\]

At the transition to zero expenditure use one-sided derivatives. The formula accounts separately for the compatibility contribution and for the response of the supply channel itself. An extensive stock consumed once subsidizes demand on that batch. Sustainable costs need a declared replacement rate; a fixed finite stock has \(b\to0\) in an indefinitely repeated task.

The mixing and coding statements concern optimized rate values. Equality of functions on a neighborhood implies equality of their derivatives where the values are differentiable. It does not imply convergence of the derivatives of a sequence of physical finite codes. A resolved operational secant can approach a derivative by achieving cost accuracy \(o(h)\) separately for the two challenges separated by \(2h\) before letting \(h\downarrow0\). That observation supplies neither a fixed code nor a uniform coding length. A directly controlled frozen protocol is given below.

## How physical acquisition prices weight statistical dependence

Give senders \(A_i\) independent erasure spokes to the same receiver \(B\), with prices \(w_i=1/p_i\) attempts per ebit. Specify a **known** correlated state of an entire region and preserve its purifying reference. In the iid limit let \(r_i\) be the net ebit rate consumed on spoke \(i\) for multiparty merging. For every nonempty subset \(I\) of senders,
\[
 \ln2\sum_{i\in I} r_i\ \ge\ S(A_I|B A_{I^c}).
\]
Grouping senders in \(I\) as one laboratory and giving the complement directly to \(B\) proves each converse. A sequence of actual merges in order \(\pi\) attains \(r_{\pi(j)}=S(A_{\pi(j)}|B A_{\pi(<j)})/\ln2\). Already transmitted side information remains at \(B\); the fidelity conditions allow composition of these protocols at fixed number of senders. [Multiparty state merging](https://arxiv.org/abs/1011.1974) · [Asymptotic merging](https://arxiv.org/abs/quant-ph/0512247)

In the active branch minimize \(\sum_i w_i r_i\). Fixed external Bell demands and returned/initial stocks add known constants to the bill. Demands can be chosen sufficiently large that \(d_i-b_i+r_i>0\) at every optimal vertex; otherwise the real bill is \(\sum_i w_i[d_i-b_i+r_i]_+\). Relabel the senders so \(w_1\le\ldots\le w_m\). The weighted sum decomposes into \(w_1\sum_i r_i+\sum_{j=2}^m(w_j-w_{j-1})\sum_{i\ge j}r_i\). Each suffix obeys the lower bound above and **one and the same** cheap-first sequence saturates all suffix bounds. This yields a physically priced conditional-entropy functional without a basis choice or a density-of-links assumption. For fixed ordered prices, its first variation is the same weighted sum of conditional modular variations. Changes in the prices themselves add \(\sum_i r_i\,\delta w_i\), with the original stock/demand terms separately restored. At price ties the order can change.

In particular for two senders the difference of the two acquisition bills is
\[
 U_{1\to2}-U_{2\to1}
 =(w_1-w_2)\,I(A_1:A_2|B)/\ln2 .
\]
Thus knowledge supplied through the cheap transmission reduces expenditure through the expensive one by a calculable amount. For a numerical example use two adjacent Markov symbols of the ordered bank below, with \(B\) prepared in \(|0\rangle\) or \(\cos(0.46)|0\rangle+\sin(0.46)|1\rangle\) according to the second symbol. These two quantum records do not commute. At \(p_1=0.73,p_2=0.43\), direct marginal spectra give \(I(A_1:A_2|B)=0.0552145\) nats. Both senders have positive rates in both orders. The optimal price is \(2.38048\) attempts per regional source, compared with \(2.45661\) in the reverse order. This is an explicit operational price of side information on an actual correlated source. A common proper-area functional or a universal compound-source multiparty rate region has not been assumed. [Numerical records](conditional.json)

## A dual variable fixed by the preparation budget

When the only restrictions on \(\Gamma\) are its full marginal and \(\operatorname{tr}H\rho\le e\), strict feasibility on the given support gives a concrete dual,

\[
 C_M=\inf_{\beta\ge0,\,K=K^\dagger}
 \left\{\log\operatorname{tr}\exp(I_E\otimes K-\beta H)
       +\beta e-\operatorname{tr}K\sigma_M-S(\sigma_M)\right\}.
\]

Quantum Gibbs variational duality follows by applying positivity of relative entropy to each trial Gibbs operator. Slater duality or the finite-dimensional constrained entropy maximum gives attainment/equality on a faithful optimum with regular constraints. The freedom to add a constant to \(K\) cancels. At a differentiable optimum \(\delta C_M=\beta\,\delta e+\operatorname{tr}[(\log\sigma_M-K)\delta\sigma_M]\). Nonuniqueness of the relevant multipliers can require directional slopes. Further restricted preparation families can change this variational price.

For a qubit pair take \(\sigma_M=I/2\) and \(H=I-\Phi_2\), where \(\Phi_2\) is the Bell projector. A physical bilateral twirl preserves the marginal and the error budget. For \(0<x<3/4\), the entropy maximum at error \(\le x\) has spectrum \((1-x,x/3,x/3,x/3)\). Equivalently this is the Gibbs optimizer that obeys both constraints. Hence \(C_M=H_2(x)+x\ln3-\ln2\) with \(H_2\) the binary entropy in nats, and \(\beta=\ln[3(1-x)/x]\). At \(x=0.08\), the guaranteed yield is \(0.471024\) ebits per source and \(\beta=3.54096\) nats per unit dimensionless error energy. At \(x=0.4\), merging instead requires \(0.604936\) ebits per source. This is a mixed compatible preparation, rather than the zero-temperature original-energy derivative of a particular QRT vacuum. The energy multiplier and the Bell-acquisition marginal \(1/p\) have different physical units. [Spectra and values](conditional.json)

## Frozen extraction on adjacent, non-exchangeable ports

Each port has a logical basis \(|0,0\rangle,|1,1\rangle\) shared between two banks. On an open finite chain prepare

\[
 |\Psi\rangle=\sum_{x\in\{0,1\}^n}\sqrt{\pi_{x_1}\prod_{j=1}^{n-1}P_{x_jx_{j+1}}}\,
 |x\rangle_M|x\rangle_E,\qquad
 P=\begin{pmatrix}1-a&a\\ b&1-b\end{pmatrix},\quad
 \pi=(b,a)/(a+b).
\]

Use \(0<a,b<1\). This source has actual neighboring correlations. Permuting positions changes the path probabilities in general. A coherent sequential preparation appends the next logical pair by a rotation controlled by the preceding logical value, retaining the earlier path. An alternative finite-array ground preparation uses the local reversible single-site heat-bath generator \(Q\) of this classical path distribution. Its conditional updates depend only on the two neighbors in the interior. With \(D\) the diagonal path probability, \(-D^{1/2}QD^{-1/2}\) is positive in the logical subspace, has ground vector \(D^{1/2}{\bf1}\), and is a sum of finite-range detailed-balance terms. Positive transition probabilities imply irreducibility and a unique finite-size ground vector. Penalize the orthogonal complement of the logical subspace using local positive penalties and extend each local heat-bath term positively on its logical support. The physical law has no target metric. For these finite preparations a smooth pure change has \(O(s^2)\) excess original energy. Under the given finite gap and feasible global original-energy budget, the maximum total-entropy derivative vanishes. Thus \(\delta C_M=-\delta S(M)\) uses the physical completion first law. No uniform spectral gap or free replacement of the bank is needed for the finite-size derivative.

Both banks compute, reversibly, the initial and final logical symbols and the four transition counts \(N_{ij}\) on a marked interval. This is a fixed circuit, independent even of \(a,b\). They measure this shared type \(t\). All paths of that type have the same amplitude. If the interval is inside a larger chain its coupling to the outside path depends only on the two endpoints. Conditional on \(t\), the interval therefore contains an exact pure shared label \(\Phi_{g_t}\), decoupled from the outside, where \(g_t\) is the number of paths with those flags and counts. This holds even though the interval's joint state generally is mixed. Port order is retained by the native operations.

Let \(w_t\) be the reference type probability and \(Y(t)=\ln g_t\). In the sampled interval the actual matter eigenvalue corresponding to each of those \(g_t\) strings is \(w_t/g_t\). Consequently the identity \(\log\sigma_M=\sum_t(\log w_t-\log g_t)\Pi_t\) holds as an operator. For any supported tangent, including coherences and spatially nonuniform histories, define the type probabilities under that same fixed measurement. Under the stated completion hypotheses,

\[
 \delta C_M+\delta\langle Y\rangle=\sum_t\delta w_t\log w_t,\qquad
 \big|\delta C_M+\delta\langle Y\rangle\big|
 \le \sqrt{{\cal I}_n}\sqrt{(\ln D_n)^2+2\ln D_n+2}.
\]

Here \(D_n\le4(n+1)^4\) is the number of possible types and \({\cal I}_n\) is the quantum Fisher information of the physical preparation at the reference. The classical type score has mean zero and variance at most \({\cal I}_n\). At the vacuum \(\Pr[-\ln w_t>\ln D_n+y]\le e^{-y}\); integration and Cauchy–Schwarz give the bound. This proves \(O(\log n/\sqrt n)\) convergence per port when Fisher information is extensive. No interchange of a capacity limit and a derivative is used. Simultaneous quantum operations on all ports on each side are being charged as local processing. Restricting either bank's coherent access could lower its usable yield.

All Markov-chain preparations in this family give exact shared labels on every accepted type at finite \(n\), including both signs of either source test below. For a general two-sided smooth pure variation the type operator formula still holds. The reference-exact Bell-output fidelity of each occupied branch falls by \(O(s^2)\) if the variation is twice differentiable. Repeated processing of the flagged branch, bilateral twirling, and hashing then cost at most \(O(s^2\log(1/|s|))\) nats per fixed-size preparation relative to that reference yield. This is a vanishing-error operational first derivative with \(n\) fixed before differentiation. An exact single-shot nonsymmetric output and uniform finite-amplitude performance at arbitrary \(n\) have not been inferred. [Hashing bound](https://arxiv.org/abs/quant-ph/0306078)

## A physically optimal marginal bill on the recorded bank

The preceding type record is now a native input to a concrete further task. Keep its ordinary classical outcome. Use that specimen's \(\Phi_{g_t}\) and fresh independent erasure attempts of success \(p\) to deliver a shared label of rank \(2^n\). The measured type may be retained. This task consumes the incoming shared label and can reset its redundant registers. For each record, the minimum number of **successful** qubit transmissions on every exact output branch is

\[
 m_t=\left\lceil\log_2(2^n/g_t)\right\rceil
 = n-\lfloor\log_2 g_t\rfloor .
\]

A successful transmitted qubit increases Schmidt rank by at most a factor of two. Local operations, classical feedback and failed uses do not increase rank on a resolved branch. Creating \(m_t\) Bell pairs and reducing the resulting uniform rank \(2^{m_t}g_t\) deterministically to \(2^n\) attains the lower bound. For the memoryless heralded supply this gives the exact minimum expected charge \(U_n=\langle m_t\rangle/p\) by stopping after \(m_t\) passes. The converse follows from the per-branch number of passes and optional summation of independent Bernoulli increments for finite expected stopping times. The assumption is a dephased, retained type record, with no other consumable entanglement available to this task. A fully coherent bank is a different one-shot input. For the entire pure bank it can improve this cost by at most a subextensive amount on average: the entropy converse for the complete pure input gives \(pU^{\rm opt}_n\ge n-S(M)/\ln2\), whereas the type instrument discards only the type entropy \(H(w)\le\ln D_n\) and has at most one ebit of rounding. That rate squeeze alone gives no derivative bound on the unrestricted optimizer.

Since \(m_t\ln2=n\ln2-Y(t)+e_t\), \(0\le e_t<\ln2\), the frozen protocol at fixed \(p\) obeys

\[
 \left|p\ln2\,\delta U_n+\delta\langle Y\rangle\right|
 \le (\ln2/2)\sqrt{{\cal I}_n}.
\]

The bound uses the variance of the rounding residual, at most \((\ln2)^2/4\). Combining the two estimates gives \(p\ln2\,\delta U_n/n-\delta C_M/n\longrightarrow0\) on the regular source family. This is an extensive signed change in an **actual minimum acquisition bill on the recorded resource**, calibrated by the native erasure probability. A change of the hardware as well requires the product derivative \(\delta(pU_n)\). For large additional demand the acquisition slope with respect to that demand is still \(1/p\) attempts per ebit, irrespective of the stock. Assigning \(U_n\) itself to intrinsic distance would count the original stock, demand and classification as if they were the physical channel.

In the data \(a=0.17,\ b=0.42,\ p=0.73\). Changing both transition rates proportionally preserves every single-site matter marginal exactly; it changes actual correlations between neighbors. The following per-port quantities are in nats per unit source amplitude. The full-family formula \(S(M)=H(\pi)+(n-1)\sum_i\pi_i H(P_{i\cdot})\) independently checks the first derivative.

| Physical ports | Completion slope | Yield slope | Acquisition slope multiplied by \(p\ln2\) |
|---:|---:|---:|---:|
| 8 | −0.20208 | 0.14531 | −0.12905 |
| 24 | −0.22133 | 0.22864 | −0.22414 |
| 64 | −0.22734 | 0.23356 | −0.23337 |
| 128 | −0.22914 | 0.23254 | −0.23228 |
| 256 | −0.23005 | 0.23181 | −0.23158 |

For an independently driven asymmetric variation \((\dot a,\dot b)=(0.31,-0.08)\) the three readings at 256 ports are \(-0.43493,\ +0.42904,\ -0.42877\). The finite-size deviations include the unresolved type entropy and integer Bell billing. A separate eight-port ket calculation traces both exterior segments; the interior four-port joint state has rank four and each occupied transition-type block gives the predicted pure shared label. The code evaluates spectra and derivatives of the actual frozen type probabilities and checks them against finite differences. [Code](conditional.py) · [Results](conditional.json)

## Sewing and interpretation

Two adjacent intervals in the stationary chain have \(I(M_I:M_J)=H(\pi)-\sum_i\pi_i H(P_{i\cdot})\), exactly the boundary transition information. Thus their statistical sewing derivative per port vanishes for fixed homogeneous source strength as the intervals grow. For three contiguous intervals with a nonempty middle one, \(I(M_A:M_C|M_B)=0\) exactly within the physical Markov family. These statements use genuine overlapping or neighboring receiver algebras on one source. The actual joint \(ME\) state of a subinterval has rank at most four by its two binary boundary indices, and new support in a smooth pure perturbation needs separate control. Alternative local or incompatible global optimizer budgets may give additional first-order slacks.

More generally the previous identity \(\sum_i C_i-C=\sum_i\Gamma_i+J_m\) for compatible optimizers translates into a difference of signed robust merging costs, with \(J_m\) the correlation loss and \(\Gamma_i\) the local optimizer slacks. Redistribution expresses \(J_m\) as \(2\ln2\) times a sum of qubit rates when entanglement assistance is free but the communication is charged. That account cannot be added numerically to a free-classical-communication, net-ebit merging bill without specifying a physical conversion service. The single-cut robust theorem permits genuinely noncommuting \(EM\) states. Distinct overlapping cut challenges can be run on separate preparations; no simultaneous measurement of their modular observables is used.

The conditional identification applies to a specified transfer task. Neither the aggregate merging bill nor the Markov-bank label rank fixes a timelike clock, an infrared transmission cone or a proper aperture. They do establish an independently calibrated resource balance and show exactly where physical dynamics and a density per proper area would have to enter a gravitational identification.
