# Local equilibrium, a changing joining cost, and a steady information current

Two adjoining quantum regions can each agree exactly with an equilibrium reference under every future experiment confined to that region, while their joint conditional completion is changing. In an exactly soluble routing circuit the difference is the cost of redistributing correlations across the common seam. The sign of its change can be reversed by continuing the same closed dynamics. A second boundary condition on the same transport lanes gives a stationary information current and strictly positive entropy production at two thermal reservoirs. The experimental distinction is whether the preparation is recovered reversibly or the reservoirs must erase incoming records.

There is also a relativistic calculation. A physical phase pulse on a Dirac vacuum changes the modular energy of two separated intervals along a null ray while both full local states and stresses retain their vacuum values. The two-interval coefficient is exactly \([1-2\alpha\cot(2\alpha)]/8\), where \(\sin\alpha\) is the interval width divided by their center separation. Randomizing the phase introduces a further, operationally detectable entropy change. [Full modular kernel and entropy measurement](null_seam.md)

## Native banks and the accessible maximum

An emitter provides two qubits \(M,E\). Its physical splitting Hamiltonian is \(-\Delta P\), where \(P\) projects onto a maximally entangled Bell state. Measure its mean original energy, equivalently its fidelity \(f=\langle P\rangle\). The maximum entropy state allowed by this one constraint is
\[
 \rho_f=fP+\frac{1-f}{3}(1-P),\qquad
 \beta\Delta=\ln\frac{3f}{1-f}.
\]
This follows by the Gibbs variational identity, including the triplet degeneracy. Both one-qubit marginals are \(I/2\). Values \(f>1/2\) are entangled since a separable two-qubit state has Bell fidelity at most \(1/2\). For independently prepared emitters \(j\), allow global states with their individually measured mean energies and the specified joint matter marginal. Subadditivity bounds the global entropy by the sum of the single-emitter maxima, which their product attains. The receiver collects the actual \(M\) qubits on its sites. Its global matter marginal is the product of maximally mixed qubits. The exterior registers are the actual \(E\) qubits, with the uncompensated original preparation constraints retained. Entropies and signed conditional merging costs below are in nats. [Operational state merging](https://arxiv.org/abs/quant-ph/0512247)

For an interval, an emitter can contribute two qubits, one qubit, or zero. An intact emitter has maximal entropy \(S(\rho_f)\); a singleton endpoint has maximal entropy \(\ln 2\). All these bounds, including the complete given matter record, are attained by the marginal of the global product of sources. This proves regional optimization directly, even if correlations between emitters were permitted subject to the same energy budgets. Propagating the energy constraints after release means keeping the fidelity certificate of each emitted pair at its actual endpoints. Dropping that certificate would let the global optimizer replace correlated pairs by unpolarized noise. It would compute a different completion. Transparent mixing of multiple source histories without their preparation certificates also changes the problem.

Each intact pair reduces the joint maximum below the unpolarized product by its mutual information
\[
 I_f=2\ln2+f\ln f+(1-f)\ln[(1-f)/3].
\]
Its signed state-merging cost for transferring \(E\) to \(M\) is \(\ln2-I_f\). This expression is an attainable asymptotic resource cost even when the emitted pairs are mixed. No formula for the general two-way distillable entanglement of a mixed pair is needed.

## Reversible release and two actual neighboring receivers

Put the emitters on a line. One native period consists of parallel onsite swaps \(M_j\leftrightarrow E_j\), followed by parallel neighboring swaps \(E_j\leftrightarrow M_{j+1}\). After \(t\) periods the original \(M_j\) is at \(j+t\) and \(E_j\) at \(j-t\). This is closed stroboscopic evolution after the source is released. It assumes a stable clock for a periodic circuit. It gives an exact unitary permutation on any Bell superposition, without observing either endpoint. This circuit model is a transparent case of finite-velocity propagation of entangled pairs after a quench. [Calabrese and Cardy](https://arxiv.org/abs/cond-mat/0503393)

For a set of receiver sites \(A\), its exact optimized net completion is
\[
 C_A(t)=|A|\ln2-\sum_j I_{f_j}\,{\bf1}_{A}(j+t){\bf1}_{A}(j-t).
 \tag{1}
\]
The first term is the number of local exterior qubits times their maximal marginal entropy. The second counts the source-certified pairs with both endpoints in the aperture. Regional optimizer slacks vanish by the previous entropy bound. For disjoint \(A,B\), their joining cost \(C_A+C_B-C_{A\cup B}\) counts just the mutual information in pairs with one endpoint in each of \(A,B\). The matter registers have no mutual information between distinct sites. The regional joining theorem therefore identifies the entire deficit as \(J_m=2\ln2\sum_i q_i\) with the actual quantum state redistribution challenges of the two regions. Entanglement assistance and independently identically prepared copies have their usual roles. The claims do not require a one-pass many-party streaming code. [Joining theorem and the original resource account](../../QRT_native_quantum_composition/regions/README.md) · [Devetak and Yard](https://arxiv.org/abs/quant-ph/0612050)

For constant \(f\) on an infinite line, a contiguous interval of \(\ell\) sites has
\[
 C_\ell(t)=\ell\ln2-(\ell-2t)_+ I_f .
\]
For \(t\ge1\) each individual cell has \(C_1=\ln2\), and the deficit relative to all the one-cell accounts is \(J_{\rm cells}=(\ell-2t)_+ I_f\). Joining two adjoining *blocks*, each of length \(L\), gives a different evolution,
\[
 J_{A:B}(t)=2I_f\,\max[0,\min(t,L-t)].
 \tag{2}
\]
For example, take \(A=[-L,-1]\) and \(B=[0,L-1]\). A split pair requires \(j-t\in A,\ j+t\in B\), which gives exactly the count in (2). It initially costs progressively more to join these two blocks. After the front reaches their ends, the deficit drops by \(2 I_f\) nats per period until it vanishes, for even \(L\). For \(L/2\le t<L\), both complete local interval marginals equal \(I/4^L\); their entropies and local optimal completions are constant, yet the joint completion grows. At \(f=0.91\) the predicted increase is \(1.9697628641\) nats per period. Thus a nonzero joining cost or a positive time derivative alone diagnoses neither irreversible production nor departure from a gravitational reference.

There is a stronger operational distinction on an infinite clean line. Starting at observation time \(t_0\), the complete *future* sequence of local instruments in one interval \([a,b]\) has access to \(M\) halves from emitter indices \(j\le b-t_0\) and \(E\) halves from \(j\ge a+t_0\). These sets are disjoint if \(2t_0>b-a\). Every distinct input wire it can encounter is then independently maximally mixed. A wire already under experimental control is propagated by the same unitary as in the equilibrium reference. With no initially shared external memory, no distant mirrors and no return around a ring, every future experiment confined to this interval has the statistics of a stationary infinite-temperature input. Joint interventions on two neighboring intervals can still compare a pair separated across them. This distinguishes a genuine local statement about experiments in time from a check of an equal-time density matrix.

For \(1\le t\) the operations of taking a thermodynamic limit and waiting for the fronts to leave give
\[
 \lim_{\ell\to\infty}\lim_{t\to\infty}J_{\rm cells}/\ell=0,\qquad
 \lim_{t\to\infty}\lim_{\ell\to\infty}J_{\rm cells}/\ell=I_f .
\]
All fixed windows reach equilibrium, while correlations remain at ever increasing distances. On a finite ring equation (1) uses modular coordinates and gives recurrences. For an inhomogeneous five-emitter ring the density-matrix evolution returns to its initial state after five periods, with conserved total entropy throughout. This light-transport crossover has no singular equilibrium free energy and does not establish a phase transition.

There is also a causal kernel without a relaxation-time fit. A source change \(\delta f_y\) at release gives
\[
 \frac{\partial C_A(t)}{\partial f_y}
 =-\ln\frac{3f_y}{1-f_y}\,{\bf1}_A(y+t){\bf1}_A(y-t).
\]
Subtract the two local kernels from the joint one with the signs in the joining identity to predict the change of a seam cost. An observer can recover the omitted signal by intercepting both ballistic partners. If further sources are injected at specified times, replace \(t\) by their elapsed time and sum over their independent packets. The computed kernel concerns a measurable resource quantity. A gravitational null defect requires an independently defined null matter receiver and optical area.

## Open steady flow with genuine entropy production

Use two tracks in each direction, moving at one site per period. A source continuously emits one correlated pair per direction per tick. Delay one endpoint by \(d\) ticks before it enters the bulk so that the partners travel in the same direction separated by \(d\) sites. A second delay at the receiving end brings the two tagged endpoints together for readout. These are ordinary quantum delay lines and the same nearest-neighbor swaps. There are two independently maintained reservoirs of dimers with the same splitting \(\Delta\), at \(f_+\) and \(f_-\). After their transit each dimer is handed to the opposite reservoir. In a stationary stream the mean inventory in the delays is constant. On the open wire the transported modes can be degenerate. If their splitting is switched off on departure and back on at absorption, the mean work of those switches cancels over the two endpoints for a complete pair-transfer cycle. Clocking, maintaining the routing apparatus and preparing the temperatures are separate physical resources.

At a bulk snapshot every complete interval containing at most \(d\) sites has the *exact* unpolarized product state on its four tracks. For an interval of length \(\ell\), its full entropy deficit from \(4\ell\ln2\) is
\[
  (\ell-d)_+[I_{f_+}+I_{f_-}].
\]
A sufficiently large aperture, or a station with quantum memory that waits \(d\) ticks and compares both halves, can distinguish the streams. The closed opposite-velocity release and this driven equal-velocity-pair setting differ in this respect. At finite \(d\) a stationary point receiver with unbounded memory is not in thermal equilibrium in the open setup. Small equal-time marginal tests alone would miss the distinction.

Recover the tagged pairs in each direction at the receiving leads. The net mutual information transported to the right per period and the net signed merging cost transported with it are
\[
 j_I=I_{f_+}-I_{f_-},\qquad j_{\rm merge}=-j_I .
\]
Both quantities refer to labeled separate arrival streams. Mutual information is not an additive conserved density for arbitrary overlapping regions. Its transport count here follows from the product over the physically independent emitters. An energy-matched reversible exchange of the two pair streams preserves the global von Neumann entropy. Resetting each arriving pair to the incoming bath's Gibbs state produces, for complete thermalization without work extraction at the fixed lead Hamiltonian,
\[
 \Sigma_{\rm leads}
 =D(\rho_{f_+}\Vert\rho_{f_-})+D(\rho_{f_-}\Vert\rho_{f_+})
 =(f_+-f_-)\ln\frac{f_+(1-f_-)}{f_-(1-f_+)}
 =(\beta_+-\beta_-)\Delta(f_+-f_-).
\]
This follows by the Gibbs log identity for each lead, equivalently by adding the reservoirs' entropy changes for stationary throughput. Both reservoir heats and both pair fidelities can be checked independently. At \(f_+=0.91,\ f_-=0.65,\ \Delta=1\), the net information current is \(0.6305480110\) nats per period and the entropy produced in the leads is \(0.4405948874\) nats per period. Equal temperatures make both vanish despite the persistent pair correlations. Heat flows toward the colder lead; \(j_I\) can flow the other way. The cold stream carries more Bell correlations.

## A quadratic statistical cost and a coherent control

For a small imbalance \(\delta f=f_+-f_-\) about \(f\), the reset produces
\[
 \Sigma_{\rm leads}=\frac{(\delta f)^2}{f(1-f)}+o((\delta f)^2).
\]
The coefficient is the Bogoliubov–Kubo–Mori metric on the commuting Bell-energy family. It also equals \(I_f''\). The independently imposed thermalization is what makes this quadratic cost an entropy production. Closed unitary routing preserves the total entropy even when the joining cost has this same statistical Hessian.

For a genuinely coherent test rotate only \(M\) by \(\exp(i\epsilon Z)\), leaving \(E\) untouched. The two-body state \(\rho'\) keeps its spectrum and still has maximally mixed marginals. Its mutual information and entropy are unchanged. Its fringe against the source's original Bell projector changes. If \(b=(1-f)/3\), direct evaluation gives
\[
  D(\rho'\Vert\rho_f)=(f-b)\ln(f/b)\sin^2\epsilon.
\]
This is a positive quadratic distinguishability cost near \(\epsilon=0\) for \(f\ne1/4\). An inverse coherent rotation recovers the source exactly. If the lead instead erases the rotation by thermalization at the fixed original splitting, the positive number becomes entropy production. The twist changes the expectation of that splitting at quadratic order. A new maximum-entropy calculation which forgets the known preparation pulse would require the new energy constraint. There is no transverse optical shear or Raychaudhuri \(\sigma_{AB}\sigma^{AB}\) in this one-dimensional example; equating the quadratic information cost to such an optical invariant would be unwarranted.

## Operational geometry and the reach of the result

The actual swap moves a protected logical qubit losslessly by one edge in one period. Locally prepared Bell halves give an attainable communication or acquisition rate. With the usual additive active-edge tariff, the entanglement increase across a cut is at most one ebit **per directed qubit crossing**. A bidirectional swap can create two ebits from two locally prepared pairs. Summing over the nested cuts of a line gives a priced distance proportional to the number of edges. The proportionality, whether measured per directed slot or bidirectional activation, is fixed by one flat link throughout any given experiment. Stocks consumed on a first pass must be charged or returned. Transmission capacity is measured with available slots on a calibrated copy of the router; a link already carrying the thermal stream cannot simultaneously send that same slot to an unrelated customer. Partial interfaces and the internal seam of a joined interval have no general additive-area identity.

The same shifts give exact counterpropagating light signals. One can interrogate a dilute clock tag with a fixed onsite rotation \(\exp(-i\mu\sigma_x)\) before the shifts of its left- and right-moving components. In a one-particle protocol its Floquet unitary is \(U(k)={\rm diag}(e^{-ik},e^{ik})\exp(-i\mu\sigma_x)\); the clock's rest phase is measured at \(k=0\). The two eigenphases obey \(\cos\omega=\cos k\cos\mu\). For small \(k,\mu\) at fixed ratio, \(\omega^2=k^2+\mu^2+O((k,\mu)^4)\). The moving wave packet measures \([\omega-k\partial_k\omega]/\omega(0)\to\sqrt{1-(\partial_k\omega)^2}\). Independent diagonalization and velocity differentiation checked this at two velocity ratios and four gaps. This uses a clock tag with its own mixing gate on the same spatial transport lanes; the original four bank qubits are not themselves massive clocks. The construction is a low-energy flat \(1+1\) causal geometry in a prescribed cellular routing architecture. It does not derive spacetime dimension, dynamical curvature, an interacting Lorentzian vacuum, or a nontrivial local gravitational \(\eta\). Comparable free propagation in quantum cellular automata is established independently. [Dirac propagation in one dimension](https://arxiv.org/abs/1212.2839)

Consequently a common flat causal geometry and measurable global statistical nonequilibrium are compatible in a concrete process. No inference about cosmological curvature follows from its seam costs. Even if a local region were independently certified to obey a gravitational first law on its physical preparations, joining it to another such region would still require control of the excess seam response, optimizer slacks, receiver motion and actual external geometry. These tests distinguish local operational equilibrium, local equality on a restricted variation, and a universal gravitational response of the complete receiver.

## Reproduction

The calculation applies the two layers of swaps to a full ten-qubit density matrix, directly traces disjoint and adjacent receivers and computes both conditional mutual informations of the two redistribution challenges. It compares this evolution against (1), including nonuniform pair temperatures and a complete recurrence. The largest regional entropy discrepancy in that run was \(3.7\times10^{-15}\) nats. Separate calculations check the ballistic fronts for four sizes, the localized preparation kernel, the open lead reset budget, the coherent control and clock phases. Run \(\mathtt{python\ QRT\_statistical\_phase/sewing/stream.py}\) from the workspace root. [Calculation](stream.py) · [Numerical records](stream.json)
