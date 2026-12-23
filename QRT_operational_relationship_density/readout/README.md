# Recovering the bond entropy through an additional readout

An ideal coherent readout can recover pre-existing bond entanglement, with the number of recovered pairs set by the independently open communication modes. Its output and the conditional entropy of the full specimen are different observables. A side record gives a way to distinguish them even when the one-end density matrices, gain and aperture remain fixed. [Controller specification](../../QRT_common_state_sector/docs/controller.md) · [Full regional entropy analysis](../../QRT_relational_entropy_balance/docs/statistical_principle.md)

## Which bits already exist?

Take a planar material cut and one equivalent crossing bond per transverse material cell. Use the sharp phase offset \(n=0\) in the existing even-\(d\) clock. The amplitude offset in the separate \(\mathbb Z_L\) register may vary from bond to bond and carries the gain profile. Write the absolute phase label as \(x=2q+p\). Its parity \(p\) is a genuine tensor factor. In the prepared offset state the two parity factors form \((|00\rangle+|11\rangle)/\sqrt2\), independently of \(q\) and the amplitude registers. Each inside parity bit therefore already has an outside purification. Holding the common phase offset fixed at any other known value permits a common endpoint relabelling.

## An explicit interface

Consider a detector with separate inside and outside receivers. No message crosses the material bipartition in this decoder. At each port a local logical SWAP transfers the phase-parity factor into a blank memory rail. A fixed transverse sorter implements the unitary \(\Gamma(W)\) on the inside rail occupancies, with \(W\) the discrete Fourier matrix of the material sheet. The outside sorter implements its complex conjugate, so that a transverse momentum is paired with the opposite transverse momentum. The occupation representation is an ordinary qubit encoding and its number-conserving sorter is defined on the whole array. Logical packets can be carried by two degenerate internal rails with one carrier per encoded qubit. Rail multiplicity and the number of temporal packets per readout must be specified when comparing with a one-particle mode count.

For this calculation the port-to-packet coupling is ideal. One temporal packet in each open transverse channel on each side transmits one logical state with unit fidelity, and a closed channel transmits none. This step assumes separate matched leads, controls and receipts on the two sides. The native propagating band can determine which transverse momenta open independently of entropy. Perfect impedance matching, a coherent endpoint-to-carrier swap, surface-wide mode sorting, its time cost and the availability of clean carrier states require additional hardware or a separate dynamical derivation. The comparison uses a dedicated specimen because the SWAP can disturb its subsequent gain history.

For \(N\) bonds the parity state on the two arrays is \(|\Phi\rangle=2^{-N/2}\sum_x |x,x\rangle\). The identity \((U\otimes U^*)|\Phi\rangle=|\Phi\rangle\) for \(U=\Gamma(W)\) implies a tensor product of matched Bell pairs in the sorted outputs. Tracing the channels that cannot reach a receiver leaves exactly \(r\) pure Bell pairs on the two received sides, for an aperture of rank \(r\). Thus \(S(D)=r\ln2\) for the inside output \(D\), \(I(D:\bar D)=2r\ln2\), and an independent regional matter system \(M\) gives \(S(D|M)=r\ln2\). This transfers entanglement that was present before the apparatus acted. The unmeasured material cut itself has \(N\ln2\) parity entropy. Each additional available Schmidt factor or temporal packet is a separate interface choice.

## What a matter record changes

Let an initially blank two-state memory \(M\) record one inside material occupancy \(j\). Its two normalized pure pointer states \(|m_0\rangle,|m_1\rangle\) have real overlap \(\gamma\in[0,1]\). The state before sorting is \(2^{-N/2}\sum_x|x,x\rangle|m_{x_j}\rangle\). This is a controlled preparation of side information, with sharp offsets intact. No native law generating this memory is assumed. \(M\) is a physical specimen subsystem held out from the decoder. \(D\) is a separate detector output. Each carrier is counted once.

Write \(P\) for the projector onto the received inside modes, \(f=\|PW e_j\|^2\), \(s(t)=-t\ln t-(1-t)\ln(1-t)\), and \(u=\sqrt{\gamma^2+(1-\gamma^2)f^2}\). Direct reduction gives

\[
S(D|M)=r\ln2-s((1+\gamma)/2)+s((1+u)/2).
\]

To see this, condition on the recorded input occupation, then trace the rejected modes of the infinite-temperature occupation state. The conditional density on \(D\) is \(2^{-r}(1\pm f Z)\), where \(Z=1-2n\) for the normalized projection of the recorded one-particle mode. Indeed the normalized trace of its original occupation over the rejected modes is \(f n+(1-f)/2\). The two eigenspaces of \(Z\) are equally probable before the record is read. Their conditional pointer states are two-state mixtures with weights \((1\pm f)/2\) and \((1\mp f)/2\). Both mixtures have eigenvalues \((1\pm u)/2\). In contrast the entropy of the original entire inside parity array conditional on this same record is \(N\ln2-s((1+\gamma)/2)\). Those different corrections can be measured on separate identically prepared specimens.

The code explicitly builds a \(2\times3\) periodic sheet, its complex Fourier sorter in the full 64-dimensional occupation space, and the purified state of both arrays and the memory. The first three momenta form the zero mode and a pair of opposite momenta. Here \(f=1/2\) for one specified material site. The aperture ranks check the decoder algebra independently of their physical implementation. They provide no lattice dispersion measurement.

| Side record, three open packets | \(S(D)\) in nats | \(S(D|M)\) in nats | Fidelity with three Bell pairs |
|---|---:|---:|---:|
| Independent memory | 2.079442 | 2.079442 | 1.000 |
| One material bit, pointer overlap 0.6 | 2.079442 | 1.982994 | 0.850 |
| One material bit, orthogonal pointer states | 2.079442 | 1.948630 | 0.625 |

An orthogonal memory of *every* input site label gives \(S(D|M)=1.039721\) nats in the same aperture, although the two received arrays are separable after tracing \(M\). Conditional on a full site label, the inside sorter produces a pure occupation Slater state whose restriction to the received modes can be mixed. Averaging those conditional entropies gives the displayed value. The code obtains it both by direct many-body partial trace and from the restricted one-particle occupation matrices. The exact separability follows because the traced state is a mixture of products across the two receivers. The computed negativity is zero. Before the decoder, conditioning on this complete record gives zero entropy for the entire inside parity array. The example distinguishes output uncertainty from recoverable entanglement.

## The same leading area coefficient can survive complete site recording

This false positive persists for every Fourier aperture in the continuum scaling regime \(r/N\to0\). The original parity contribution \(S(C|M)\) vanishes when the complete material record is held. The two detector outputs after tracing the record are separable for every \(N,r\). Nevertheless their inside conditional entropy obeys

\[
 r\ln2\,(1-r/N)\ \leq\ S(D|M)\ \leq\ r\ln2-r^2/(2N).
\]

For the uniformly random known site pattern \(x\in\{0,1\}^N\), the restricted Slater covariance is \(C_x=\sum_j x_j v_jv_j^\dagger\), where \(v_j=PW e_j\), \(\sum_jv_jv_j^\dagger=I_r\), and \(\|v_j\|^2=r/N\) for any selection of Fourier modes. Independence gives \(\mathbb E\,\operatorname{tr}(C_x-I_r/2)^2=\sum_j\|v_j\|^4/4=r^2/(4N)\). The conditional entropy is \(\mathbb E\,\operatorname{tr}s(C_x)\). For \(|t|\leq1\), the convergent series \(\ln2-s((1+t)/2)=\sum_{k\geq1}t^{2k}/[2k(2k-1)]\) lies between \(t^2/2\) and \(t^2\ln2\). Substitution for each covariance eigenvalue proves the bounds. In the low accepted fraction limit the entropy per received mode approaches \(\ln2\) even though the received pairs carry no entanglement after the record is traced. If channel rank tracks proper area, the leading coefficient alone fails to distinguish this preparation from the independent-matter Bell preparation. The code also checks the one-mode result by exact binomial averaging on sheets of up to 256 sites.

With independent matter and matched ideal conversion, an independently established low-energy rank proportional to proper area would transfer that scaling to the recovered entanglement. The premises concern a readout channel and a specified family of states. An area law for the full conditional entropy or for the interacting rotor vacuum would require an independent physical reason why those degrees of freedom and records have precisely the required statistics.

Run the [verification script](verify.py) with Python and NumPy. It checks aperture ranks 1, 3, 4 and 6 and writes [results.json](results.json).
