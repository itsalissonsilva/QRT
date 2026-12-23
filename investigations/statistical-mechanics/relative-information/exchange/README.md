# A fluctuating shared record in a fixed-charge ground state

The boundary statistic and the matter entropy can count part of the same conserved label. In the following finite model the candidate entropy predicts the wrong equilibrium fluctuations. A three-site reversible operation exposes the difference at first order about the ground state.

## Microscopic state and partition

Two rails carry qubits on the rungs of a connected ladder. A positive penalty on each rung selects equal bits on both rails. Nearest-neighbor terms \(1-T_{i,i+1}\) exchange adjacent rungs, where \(T\) swaps both rails together. These terms are positive and preserve the excitation count \(K\) on each rail. Connectivity implies that the common zero-energy state in the paired, fixed-\(K\) sector is unique,
\[
 |\Omega\rangle=\binom{N}{K}^{-1/2}\sum_{|z|=K}|z\rangle_A|z\rangle_B .
\]
Its distribution on either rail is exactly microcanonical for the number constraint. Designate \(N_g\) rungs as the relationship records \(C\) and the remaining \(N_m=N-N_g\) as matter \(M\). The observed sides are the two rails. The central matter region contains the matter of the first rail. All partitions and couplings stay fixed. This control tests statistical equilibrium with physical exchanges at fixed support. It supplies no reconstructed metric or nonzero curvature.

Let \(k\) be the charge on the \(C\) rungs of either rail. Set \(g_k=\binom{N_g}{k}\), \(m_k=\binom{N_m}{K-k}\), \(w_k=g_km_k\) on the allowed sectors. The reference probability is \(p_k^*=w_k/\binom{N}{K}\), fixed by the Hamiltonian. For comparison vary the sector weights, maintaining uniform real amplitudes inside each sector. The resulting pure state has Schmidt probabilities \(p_k/w_k\) on the complete first rail. Tracing both sets of relationship records leaves a mixture of pure paired matter states, one orthogonal state per \(k\). Its entropy is the Shannon entropy \(H(p)\), in nats. The two matter marginals have equal entropy. Consequently the following relations are exact:
\[
 \begin{aligned}
 S(M_A)&=\sum_k p_k\log m_k+H(p),\\
 E&=\sum_k p_k\log g_k+\tfrac12 H(p),\\
 \mathcal S&=\sum_k p_k\log w_k+\tfrac32H(p)
            = S(C_AM_A)+\tfrac12 H(p).
 \end{aligned}
\]

The physical equilibrium maximizes the full first-rail entropy. Maximizing \(\mathcal S\) over the same sector distributions instead gives \(p_k^{\rm rel}\propto w_k^{2/3}\). In fact \(\mathcal S(p^{\rm rel})-\mathcal S(p)=\tfrac32D(p\Vert p^{\rm rel})\). Relative entropy therefore supplies a genuine variational identity even when its maximizer differs from the microscopic equilibrium. Conditioning on a known \(k\) eliminates the extra term in this model. Removing it from a gravitational entropy would require a physical reason to hold that record fixed.

For \(K=N/2\) and a fixed fraction of record sites, the two distributions have the same mean. Stirling expansion about their common peak gives a variance ratio approaching \(3/2\). At \(N_g=256,N_m=512\), direct summation gives 1.49853. The entropy difference \(\mathcal S(p^*)-S(C_AM_A)=H(p^*)/2\) is subextensive while the error in the predicted relative variance persists.

## A reversible pulse

For \(N_g=2,N_m=4,K=3\) the ordered sectors \(k=0,1,2\) have probabilities \((1,3,1)/5\). Pulse the two neighboring logical bits straddling the \(C,M\) interface. Rotate \(|01\rangle\) toward \(|10\rangle\) with a sign \(2n_\ell-1\) set by the other \(C\) bit. The encoded rotation acts on three adjacent rungs. It preserves both total charges, the copy subspace and the masks. Its first derivative is \(\dot p=(0.3,-0.6,0.3)\), with \(\partial_\theta\langle k\rangle=0\). The initial state is a ground eigenstate, so its energy has zero first derivative. A finite pulse costs energy of order \(\theta^2\).

The pulse can break uniformity within a sector. The first-rail entropy nevertheless has zero derivative since its nonzero probabilities begin equal. The two-rail matter entropy has derivative \(-\sum_k\dot p_k\log p_k^*\). The other eigenvalues in each initially pure sector start at order \(\theta^2\), giving zero first-order entropy. Thus
\[
 \left.\frac{d\mathcal S}{d\theta}\right|_0
 =-\frac12\sum_k\dot p_k\log p_k^*
 =\frac{3}{10}\log 3=0.3295836866 .
\]
Direct finite differences give 0.32958459 at step 0.001. The matter and boundary contributions are \(+0.41588833\) and \(-0.08630374\) nats per radian. A separate singular-value decomposition of the twelve physical qubits checks the entropy calculation. This pulse preserves energy to first order. A unitary required to commute exactly with the parent Hamiltonian could only multiply its sector's unique ground state by a phase.

Run the following in this directory using NumPy, SciPy and threadpoolctl.

~~~powershell
python -B records.py
~~~

[Hamiltonian, pulse and direct trace](records.py) · [Numerical data](results.json)
