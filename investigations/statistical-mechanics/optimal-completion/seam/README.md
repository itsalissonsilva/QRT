# Optimizing the existing BCC seam

The previous recovery test evaluated one ground-state marginal. We optimized over alternatives to that marginal with the same measured data. At the original vacuum energy the admissible set in the chosen sector has a single member. When energy is available, there is a nearly additive alternative with the **same complete one-station records and joint matter state**. Its transmission gain is independently fixed by the optimizer's rotation symmetry and differs substantially from the vacuum value.

## Physical system and measurement choices

We retain the preceding three-angle, one-spin-copy, four-station BCC quotient, its Wilson twist, half filling (four fermions among eight modes) and zero total cyclic-frame charge. The joint sector has 1,890 states. The numerical ground energy is \(-4.383929981\), and the sector excitation gap is \(0.581589887\). These statements concern this regulated sector. The two adjacent observed stations are 0 and 1, with \(P_i=R_iM_i\) for one three-level frame and four matter occupation states. Let \(\omega\) be the actual two-station vacuum state, \(\omega_i\) its complete one-station records, and \(r=\omega_{M_0M_1}\). The two remaining stations form \(F\). Entropies below use natural logarithms.

For a seam state \(x\) with \(x_M=r\), define \(C_{\rm pair}(x)=S(x)-S(r)\). For fixed \(x_i=\omega_i\) the joining deficit is
\[
 L(x)=\sum_i[S(\omega_i)-S(r_i)]-C_{\rm pair}(x)
     =I_x(P_0:P_1)-I_r(M_0:M_1).
\]
The two-site *seam contribution* \(C_{\rm pair}\) and the *complete* exterior objective \(S(\rho_{P_0P_1 F})-S(r)\) involve different degrees of freedom. The full objective is evaluated below where it is determined. Optimizing the seam subject to \(x_i=\omega_i\) retains these as additional laboratory constraints, even when the entropy being subtracted is the matter marginal's.

## The actual seam maximum

First remove the upper energy bound while keeping the physical total charge sectors and the measurements. Every one-station marginal is diagonal in its frame momentum: the total cyclic charge of the prepared global state is fixed. Independently dephasing the momenta at 0 and 1 therefore preserves both \(\omega_i\) and \(r\). This dephasing is an average of local group rotations and cannot decrease seam entropy. Strict concavity makes the maximum unique, hence it is already diagonal in the two individual momenta. Total fermion number also makes each of its blocks invariant under the common particle phase. The optimizer can thus be found over nine positive \(16\times16\) matrices \(x_{ab}\), one for each frame-momentum pair.

Set \(A_a=(\omega_0)_{aa}\), \(B_b=(\omega_1)_{bb}\) in these momentum bases. The constraints are
\[
 \sum_{ab}x_{ab}=r,\qquad
 \sum_b{\rm Tr}_1 x_{ab}=A_a,\qquad \sum_a{\rm Tr}_0 x_{ab}=B_b.
\]
The finite-dimensional entropy maximum is bounded from above by every dual trial
\[
 \sum_{ab}{\rm Tr}\exp K_{ab}-1
 -{\rm Tr}(U r)-\sum_a{\rm Tr}(V_a A_a)-\sum_b{\rm Tr}(W_b B_b),
 \quad K_{ab}=U+V_a\otimes1+1\otimes W_b .
\]
This follows from nonnegative relative entropy and \(\log z\le z-1\). We use a number-preserving Hermitian basis, remove dependent multipliers, minimize the dual, and enforce the marginal affine equations on its exponential to construct a positive primal state. Positivity and all constraint residuals are checked after the correction. Concavity and the global dual bound enclose the optimum independently of convergence diagnostics. Reported gaps are floating-point certificates.

| Two-station preparation | Optimized or measured \(C_{\rm pair}\) | Joining deficit, nats | RMS gain on 0–1 |
|---|---:|---:|---:|
| Actual vacuum with its original energy | 1.098528021 | 1.086598309 | 1.248114751 |
| Maximum at the same \(\omega_0,\omega_1,r\), energy relaxed | 2.185123617 | 0.000002713 | 1.015504801 |
| Maximum at \(r\) alone, energy relaxed | 2.197224577 | 0 | 1.015504801 |

The last row uses independently optimized one-station capacities \(\log 3\); the first two use the measured one-station conditional entropies. With matter alone retained, the maximum is exactly \(r\otimes I_{R_0 R_1}/9\) by the conditional entropy dimension bound. With the complete one-station records retained, the primal and dual pair entropies were 3.480505316477479 and 3.480505316477794. The smallest primal eigenvalue was \(2.86\times10^{-6}\), with all marginals satisfied to \(5.6\times10^{-17}\) entrywise. Even allowing \(2\times10^{-12}\) for roundoff, the small positive residual deficit is resolved.

The pricing test was held out. Each optimal state is invariant under independent frame translations at the two stations; their angle difference is uniform. In the native three-angle instrument the gain is \(J_{\rm rms}=\langle(1+g\cos\Delta\theta)^2\rangle^{1/2}\) with \(g=1/4\). The optimizer therefore gives \(J_{\rm rms}=\sqrt{1+g^2/2}\) exactly. This stationarity of the optimal rod holds throughout the energy-relaxed feasible matter family when the one-site records remain invariant under their respective cyclic translations. The absence of the rod from the dual constraints is essential. [Solver](join.py) · [Numerical archive](join.json)

The matter algebra selects a nontrivial class of reversible operations independently of that rod. An on-site number phase \(e^{i\phi n_0}\) leaves both measured station records invariant and changes the phase of inter-station matter coherences. With the energy bound relaxed it maps the entire feasible set for \(r\) bijectively onto the one for the transformed \(r\). Hence it transports the optimizer, preserves its capacity and leaves its rod fixed.

Classical mixing of such operations can change the answer. Apply the parity phase \(U=(-1)^{n_0}\) with small probability \(s\), giving \(\dot r=UrU^\dagger-r\). Its full one-station records remain fixed. The positive branch is a native matter phase randomization. Strict positivity at the relaxed optimizer permits a signed neighborhood of the perturbed record. The independently computed matter entropy slope is \(+5.274109\) nats, and reoptimization gives \(\dot C_{\rm pair}^*\simeq+6.10\times10^{-5}\) with \(\dot J_{\rm rms}^*=0\) exactly. Concavity of conditional entropy, primal feasible bounds at both signed records, and the central dual upper bound enclose the slope between \(6.006\times10^{-5}\) and \(6.185\times10^{-5}\), allowing numerical roundoff. There is a small but resolved statistical response invisible to this particular seam rod. This optimum retains a nontrivial matter multiplier. In this comparison the vacuum identity \(\dot C_M=-\dot{\langle K_M\rangle}\) cannot be imported from a different energy preparation.

## The global energy budget and a physical interpolation

A global state in the selected charge sector with \(\langle H\rangle\le E_0+\epsilon\) has excited weight at most \(\epsilon/\Delta\). Contractivity of trace distance under the seam reduction gives \(T(x,\omega)\le\sqrt{\epsilon/\Delta}\). The relaxed optimal seam is 0.661345 in trace distance from \(\omega\); the primal-dual entropy gap gives a further Pinsker bound on numerical optimizer error. Thus \(\epsilon<0.25437\) excludes the relaxed optimum. At exactly \(E_0\) the unique eligible state is the vacuum and the first row of the table is the actual optimum. A pure perturbed vacuum with budget \(O(s^2)\) cannot replace this order-one seam change in the limit \(s\to0\).

There is a constructive finite-energy alternative in the same neutral and half-filled sector. Rotate the frame at station 0 by one cyclic step in either direction. This operation leaves the entire matter state and both one-station records invariant. Translating frames at more sites can be included. For fixed relative shift on 0–1 each pair marginal depends only on that shift because of the common frame symmetry. A nonzero relative shift costs at least two mismatched bonds around the ring. Each costs \(-3g\langle C_e h_e\rangle/2=0.340191162\); reflection of all frame angles makes the sine contribution vanish. Rotating station 0 achieves this cost. Let \(t\) be the probability of a nonzero relative shift. Averaging the two signs is optimal by symmetry and concavity. Seam entropy increases up to the uniform relative translation distribution, \(t=2/3\). These statements give the exact maximum on the convex hull of physically specified frame translations at fixed excess energy. Whether the laboratory controls supply arbitrary randomized individual frame shifts is an operational assumption. The resulting states are admissible positive global states under the energy and charge constraints in any case.

| Energy slack | Lower bound on the deficit over all global extensions | Deficit attained by native frame translations |
|---:|---:|---:|
| 0 | 1.0865983, exact | 1.0865983 |
| 0.01360765 | 0.51691 | 0.97610 |
| 0.06803823 | 0.20392 | 0.69668 |
| 0.20411470 | 0.00950 | 0.27685 |
| 0.45358822 | 0.000002713 (rounded) | 0.000156760 |

The lower bound uses the Gibbs form of the relaxed maximum. At fixed records \(S(x^*)-S(x)=D(x\Vert x^*)\). Thus \(L(x)\ge L(x^*)+2[\max(0,T(\omega,x^*)-\sqrt{\epsilon/\Delta})]^2\). The numerical implementation weakens this slightly using the reported dual gap. Intermediate entries are bounds for unrestricted global preparations; the orbit column is an attained value. Bisection or a mechanical susceptibility is unnecessary for either conclusion.

One more positive construction brackets the minimum budget needed to achieve the optimal seam. Twirl station 0 uniformly as above; let its seam state be \(x_{\rm tw}\). It is faithful on the seam and has the two separate momentum blocks required for \(x^*\). On a heralded outcome apply the charge-preserving two-station filter \(A=(x^*)^{1/2}(x_{\rm tw})^{-1/2}\) to this global mixture. Dividing the Kraus operator by \(\|A\|\) makes it contractive. The explicit global state has normalized optimal seam, success probability 0.98196 for the specified abstract filter, and energy slack **0.45363260** (trace-distance residual \(2.02\times10^{-15}\) for the numerical primal). Hence this budget already attains the unrestricted seam optimum to within the certified entropy gap. This is a *state feasibility* witness, not an assertion that the microscopic Hamiltonian implements the optimized filter autonomously. The minimum such slack lies between 0.25437 and approximately 0.453633, within numerical accuracy. The pair maximum is demonstrably accessible with finite slack although it is incompatible with the original vacuum.

## What maximizing the whole system selects

All symmetry-allowed seam states above extend to the original charge sector: the two remaining stations can supply each required opposite frame momentum and complementary occupation. At fixed local total matter number \(n\) and local total cyclic momentum \(s\), that complementary sector has dimension \(d_F=3\binom4{4-n}\), independent of \(s\). For a fixed feasible seam state, the maximum full entropy is
\[
 S_{\rm global}^{\max}(x)=S(x)+\sum_n p_n(r)\log[3\binom4{4-n}] .
\]
Dephasing the orthogonal sectors and using the maximally mixed complementary block at fixed \(n,s\) attains the dimension bound. The additive term is 2.728304429 nats and is fixed by the measured joint matter state. At sufficiently high budget the pair optimizer therefore also determines the full conditional optimum. With complete station records held, it is 4.913428046 nats once \(\epsilon\ge3.417572673\) to the precision of the relaxed solve. With only the matter record held, it is 4.925529006 nats at an upper energy bound at least \(-0.958488363\). At exact ground energy the full conditional value is \(-S(r)=-1.295381700\). Under a tighter nonzero energy bound the maximizing complementary block may have a different spectrum, so the fixed additive offset need not persist.

The thresholds for the entropy-maximizing complete extensions use their actual Hamiltonian expectation. These states are diagonal in individual frame momenta, so all \(C_e h_e\) terms vanish. In the maximally mixed exterior charge block, the two exterior on-site mass terms have zero mean, and each exterior frame contributes \(2(0.075)/3\). Cross-boundary hopping has zero expectation. The remaining terms are the measured interior bare Wilson energy, including all endpoint on-sites, and the two interior frame kinetic energies. This establishes the energy cost using the native Hamiltonian.

The nearly additive alternative resolves the ambiguity in testing only the Petz reconstruction of the actual vacuum. It also exhibits a substantive distinction between the state selected by entropy with specified data and the state selected at vacuum energy. A seam-local energy-independent statistical rule cannot predict the original rod here. The comparison concerns two adjacent stations and supplies neither a null affine coordinate nor a three-dimensional optical expansion.

Execute **python investigations/statistical-mechanics/optimal-completion/seam/join.py** from the workspace or extracted research package. The dependencies on original model and regional matrix routines are documented by the imports at the top of the script.

