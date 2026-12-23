# Statistical sources: WPX2 boundary and conditional-entropy audit

Verification date: 28 November 2026. Only primary papers or their publisher/arXiv records are used below. The inspection scope is stated explicitly; this is not a claim to have reread every cited paper in full.

## 1. Quantum state merging

M. Horodecki, J. Oppenheim and A. Winter, *Quantum state merging and negative information*, Communications in Mathematical Physics **269**, 107 (2007), DOI [10.1007/s00220-006-0118-x](https://doi.org/10.1007/s00220-006-0118-x), [arXiv:quant-ph/0512247v1](https://arxiv.org/abs/quant-ph/0512247).

**L — Used:** iid finite-dimensional merging, free classical communication, preservation of a purifying reference, and net entanglement cost \(S(AB)-S(B)\). **Inspected:** abstract/metadata; PDF introduction including Eq. (3), Definition 1, Theorem 2 and relevant achievable-gain/converse passages. The extracted Theorem 2 line has an inconsistent sign; the convention used here follows introduction Eq. (3), net cost \(\log K-\log L\), and the resource balance. No visual claim about a typeset typo is made. No geometric area identification is imported.

## 2. Regional algebras and centers

H. Casini, M. Huerta and J. A. Rosabal, *Remarks on entanglement entropy for gauge fields*, Physical Review D **89**, 085012 (2014), DOI [10.1103/PhysRevD.89.085012](https://doi.org/10.1103/PhysRevD.89.085012), [arXiv:1312.1183v1](https://arxiv.org/html/1312.1183v1).

**L — Used:** dependence on the chosen regional algebra and the center/block entropy decomposition. **Inspected:** abstract and complete §3.2, including Eq. (27). The center Shannon term is not silently deleted or equated with distillable entanglement. The finite weighted-trace differentiation in the new certificate is proved directly, not attributed to this paper.

## 3. Physical edge extensions

W. Donnelly, *Decomposition of entanglement entropy in lattice gauge theory*, Physical Review D **85**, 085004 (2012), DOI [10.1103/PhysRevD.85.085004](https://doi.org/10.1103/PhysRevD.85.085004), [arXiv:1109.0036v2](https://arxiv.org/html/1109.0036v2).

**L — Used:** an explicit extended-Hilbert-space prescription and its sector, representation and state-dependent contributions. **Inspected:** abstract and opening derivation describing the boundary-link split, gauge-compatible embedding and extended states. The full paper was not reread in this pass. No arbitrary register multiplicity, universal boundary prescription or spectral area operator is inferred.

## 4. Operator-algebra quantum error correction

D. Harlow, *The Ryu-Takayanagi Formula from Quantum Error Correction*, [arXiv:1607.03901v2](https://arxiv.org/html/1607.03901v2), DOI [10.1007/s00220-017-2904-z](https://doi.org/10.1007/s00220-017-2904-z).

**L — Used:** complementary-recovery code hypotheses under which physical entropy equals algebraic entropy plus a central edge-state entropy operator, and the associated modular/relative-entropy identities. **Inspected:** metadata, relevant Theorem 5.1 hypotheses and complete §5.2, Eqs. (70)–(82). An independently measured geometric area, equilibrium constraint and gravitational dynamics are not consequences asserted here.

## 5. Relative entropy beyond matrix factors

H. Araki, *Relative Entropy of States of von Neumann Algebras*, Publications of the Research Institute for Mathematical Sciences **11**(3), 809–833 (1976), [publisher record and abstract](https://www.jstage.jst.go.jp/article/kyotoms1969/11/3/11_3_809/_article/-char/en), DOI [10.2977/prims/1195191148](https://doi.org/10.2977/prims/1195191148).

**L — Used:** the existence of an algebraic relative-entropy framework based on relative modular structure. **Inspected:** publisher metadata and abstract only. No theorem about differentiation of a divergent regional von Neumann entropy is claimed from that inspection.

## 6. Algebraic smooth entropies

M. Berta, F. Furrer and V. B. Scholz, *The Smooth Entropy Formalism for von Neumann Algebras*, Journal of Mathematical Physics **57**, 015213 (2016), DOI [10.1063/1.4936405](https://doi.org/10.1063/1.4936405), [arXiv:1107.5460v3](https://arxiv.org/abs/1107.5460).

**L — Used:** scope of smooth min/max entropies with algebraic quantum side information and their operational applications. **Inspected:** abstract and publication metadata. No general type-III state-merging or gravitational entropy-area theorem is imported.

## 7. Proven in this package

**D/O.** The canonical-interaction iff theorem, its Hilbert–Schmidt residual formula/lower bound, the affine positive-state witness, and the exact noninteraction qualification are proved in [conditional_entropy_obstruction.md](../proofs/conditional_entropy_obstruction.md). They require no numerical extrapolation or imported classification theorem.

**D.** Fixed/moving-map first laws, physical-trace differentiation, Gibbs work/trace terms and the correlation-aware residual are proved directly in [physical_variation_domain_certificate.md](../physical_variation_domain_certificate.md). They are conditional on their stated support and differentiability hypotheses.

**C/H.** State merging, edge entropy, algebraic relative entropy and gauge structure motivate physical questions; none selects a common successful boundary mechanism in WPX2. The theorem is a new characterization within this package, with no historical-priority claim.

## 8. Independent mathematical review

The modular-consistency reviewer read the complete obstruction proof and found no material defect in the iff criterion, quantitative bound, positive witness, degenerate cases or six-dimensional exception. The same reviewer read the complete variation certificate and independently checked the normalization term in V5, the surviving \(+\dot\tau(\sigma)\) in V8, and the \(-dS_{\rm corr}-(2\eta/\ell)dV\) signs in V9. This is proof review, not an additional physical realization or numerical test count.
