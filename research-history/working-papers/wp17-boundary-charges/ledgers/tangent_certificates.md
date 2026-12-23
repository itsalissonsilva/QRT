# WP17 tangent-space and residual certificates

28 November 2026. The complete certificates are operator identities on the actual physical support. Numerical projection evaluates their residuals without explicitly enumerating a million tangent basis matrices.

| Domain | Independent constraints | Rank | V2 real tangent dimension |
|---|---|---:|---:|
| Global | \(I,Q,H\) | 3 | 1,048,573 |
| Global and both regional charges | Above plus \(Q_{R_1},Q_{R_2}\) | 5 | 1,048,571 |
| Frozen common overlap | Above plus physical endpoint state projectors at 1,2,4,5 | 13 | 1,048,563 |

Ranks are verified by exact integer elimination of the diagonal constraint vectors; the nonzero off-diagonal Hamiltonian component supplies one further independent direction. The Hilbert–Schmidt Gram rank agrees. Faithfulness ensures every supported Hermitian affine tangent has a sufficiently small positive-state interval.

Global identities are \(K_G=(1/a)A+cI\) and \(K_G+K_M=Q+cI\). Regionally, the only extra geometric terms are actual completion potentials at endpoint states. The predeclared endpoint budgets remove their first variations. V2 local matter contributes \(N_{M,R}+cI\). Thus full local area and compensation certificates hold on the common domain, including coherent directions.

Numerical residuals on that domain are below \(5.44\times10^{-11}\). Charges without endpoint budgets leave area residuals approximately 5.84953 and 11.95414. Exact flavor-transfer witnesses preserve area, all global/regional charge budgets and mean \(H\), but have regional entropy slopes \(\log[(1+2e^{-1})/(1+e^{-1})]\) or \(\log2\). Thus the failure is not only a floating-point inference.

Two linearly independent common-parent paths have derivatives \((dS_G,dS_M,dA)=(1,-1,\sqrt3)\), globally and in both overlaps. Their individual positivity radius is about 0.0277331659; a common two-parameter neighborhood is given in G. Both are reconstructed by both physically specified endpoint-conditioned reservoir maps.

The actual local algebra is derived from equality of compatible exterior sets. It is not assumed to be a compressed full factor. A coherent state has slot-extension entropy zero but local algebra entropy \(\log2\); their reference first gradients coincide because pinching fixes the diagonal reference.

Unrestricted physical flux is nonzero: both v2 regional flux operators have Hilbert–Schmidt norm 3.84666089. Their expectation vanishes at the stationary reference, as directly evaluated. Neither endpoint nor regional-charge budgets are asserted conserved by unrestricted hopping.

V1 has the exact common-path local failure \(-\log(1+e^{-1})\). The true Gibbs reference of the same v2 Hamiltonian has a nonzero marginal-sum residual, an explicit positive admissible residual tangent and independently checked entropy finite differences. It is a reference control in the same physical model.

[connected_equilibrium.py](../code/connected_equilibrium.py) and [common_model.py](../code/common_model.py) write [equilibrium_connected.json](../data/equilibrium_connected.json) and [equilibrium_validation.json](../data/equilibrium_validation.json). The final execution has 232 distinct named successful checks. Repeated region/path checks are counted transparently; they are not claimed to be independent experiments or formal proofs. The analytic proofs are E/F/G.

