# The ordinary partition function does not determine a regional response

There is an ambiguity even when the external source enters linearly through the same local operator, the ordinary spectra agree for all values of that source, and the initial preparation is the unique vacuum. A two-qubit contact exhibits it exactly. Keep the physical cut \(A|B\) and the source \(xZ_A\) fixed. In the same energy units take
\[
 H_1(x)=-X_A-xZ_A-Z_B,\qquad
 H_2(x)=-X_AX_B-xZ_A-Z_AZ_B .
\]
These are distinct local contact laws related by the fixed controlled-NOT from \(A\) to \(B\), which commutes with \(Z_A\). At every \(\beta,x\) the ordinary partition in both experiments is
\[
 Z(x)=4\cosh(\beta\sqrt{1+x^2})\cosh\beta .
\]
The full time-ordered generating functions for the specified source agree as well, because the conjugating unitary is independent of \(x\). This includes marked insertions of \(Z_A\), unmarked subdivisions, and every source susceptibility. Each individual law composes exactly under an unmarked time split. A tensor product with any system possessing additional invisible refinements inherits those identities if the refinement acts trivially on these two ports.

In the first vacuum the ports are independent. The second vacuum is \(\sqrt{p}|00\rangle+\sqrt{1-p}|11\rangle\), where \(p=(1+x/\sqrt{1+x^2})/2\). Suppose the completion retains the marginal on \(A\) and the exact ground energy at the source. Both theories have a nondegenerate vacuum. In each, this constraint selects that vacuum uniquely, so the optimized and realized conditional entropies coincide. The sewn measurement gives
\[
 S_1(B|A)=0,\qquad S_2(B|A)=-h_2(p),\qquad
 \partial_x S_2(B|A)=\frac{\log[p/(1-p)]}{2(1+x^2)^{3/2}},
\]
where \(h_2\) denotes the binary entropy in nats. At \(x=1\) the common vacuum force is \(-1/\sqrt2\). The conditional slopes are zero and \(+0.31161262\) nats per unit source. Their physical second-replica quotients are 1 and \(4/3\). Changing the physical question to a cut conjugated by the gate would also conjugate the permutation and hide this distinction. An observer with an independent receiver on the original \(A\) detects it.

This counterexample concerns inference from the ordinary sourced partition and a shared unmarked-refinement identity. The two preparations are distinguishable by the regional experiment. No pair of these qubits is a proposed metric, nor is a universal gravitational normalization contradicted in a sector that independently satisfies stronger geometric assumptions. A derivation that singles out such a sector must specify how the physical regional algebra transforms with the geometric sources. [Diagonalization and finite differences](seam.py) · [Numerical checks](seam.json)
