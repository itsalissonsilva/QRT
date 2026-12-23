# Primary-source verification — cones, groups and homogeneous spaces

28 November 2026. **P** below means a primary text/proof passage was actually inspected, **S** a statement in a primary publication was inspected but its entire proof dependency was not reverified, **B** bibliographic record only. These access grades are separate from the Q/P/D/G/U assumption classification. Mathematical proofs written in this package are not attributed to a web abstract.

## Inspected primary sources

| Source | Inspected passage and exact usable statement | Required inputs and supplied geometry | Output and QRT role | Verification limit |
|---|---|---|---|---|
| [E. B. Vinberg, The theory of homogeneous convex cones (1963)](https://www.mathnet.ru/php/getFT.phtml?jrnid=mmo&option_lang=eng&paperid=143&what=fullt) | Introduction; Chapter I §§3–4, especially Propositions 6–10; table of contents and T-algebra setup in Chapter III §1 | Open proper finite-dimensional convex cone; homogeneity for the dual-homogeneity conclusion | Dual-cone geometry, characteristic-function metric and covariance; mathematical classification framework, no operational origin | **P** for the displayed I.§4 arguments; **S** for the full universal T-algebra classification. Russian scan/OCR; entire 56-page proof chain not reverified |
| [Bellissard–Iochum, Homogeneous self dual cones versus Jordan algebras (1978)](https://www.numdam.org/item/AIF_1978__28_1_27_0.pdf) | Introduction, pp. 27–30; §1 Lemma 1.0; Definitions 2.1/3.1; §5 Theorem 5.4 and displayed proof, pp. 52–54 | Separable Hilbert space, self-dual facially homogeneous cone and a trace vector, with their preceding definitions/theorems | Canonical JB structure on self-adjoint cone derivations; mathematical cone/algebra bridge, not a translation interpretation | **P** for inspected proof passages; preceding §4 spectral construction not fully audited. Finite-dimensional classification list is **S**, cited there to Jordan–von Neumann–Wigner/Vinberg |
| [Alekseevsky–Cortés, Special Vinberg cones (2021)](https://link.springer.com/content/pdf/10.1007/s00031-021-09649-w.pdf) | §§3.1–3.2, Proposition 5 and Lemma 3, printed pp. 386–388, including proofs | Rank-two T-matrix construction with supplied Euclidean scalar product for the convex case | Spin-factor multiplication and Lorentz cone; triangular group acts simply transitively. Comparison precedent for D.4 | **P**. The pseudo-Euclidean generalization in the same paper need not be convex and is not silently imported as a causal cone |

The first source's canonical Hessian geometry is positive Riemannian geometry on the **interior of a cone**, not a proof that the ambient vector space carries a physically selected Lorentz metric. The latter requires a separate rank-two/quadratic argument.

## Located but not proof-verified in this package

| Source | Access | Consequence for the report |
|---|---|---|
| [Jordan–von Neumann–Wigner, On an algebraic generalization of the quantum mechanical formalism (1934)](https://doi.org/10.2307/1968117) | **B** original bibliographic record; classification checked at statement level in the primary Bellissard–Iochum and Alekseevsky–Cortés papers | Full EJA classification is not labelled independently re-proved. D.4 directly assumes a rank-two Jordan spectral structure and proves the needed conclusion |
| [Gleason, Groups without small subgroups (1952)](https://doi.org/10.2307/1969795) | **B**, original issue record located; full proof not inspected | No claim that a given modular group satisfies Lie-group criteria. E.1 explicitly assumes finite-dimensional Lie structure |
| [Montgomery–Zippin, Small subgroups of finite-dimensional groups (1952)](https://doi.org/10.2307/1969796) | **B** long article; [three-page PNAS announcement](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063582/) located | Announcement not used as a substitute for the complete proof; no gate depends on applying it |
| [Bargmann, On unitary ray representations of continuous groups (1954)](https://doi.org/10.2307/1969831) | **B** bibliographic discovery | No broad cohomological vanishing theorem imported. E.5 proves the elementary defect identity and gives the spin control directly |
| Closed-subgroup / quotient-manifold theorem | A full proof exposition was discoverable in university course notes, but these are secondary and not used as the evidentiary basis | E.1 assumes an embedded closed Lie subgroup and supplies its own quotient-chart proof. The general closed-subgroup upgrade is identified as classical, without claiming a primary proof audit |

## Source-independent proofs in this package

D.1–D.2 use ordinary strongly continuous representation/spectral calculus as explicit Q inputs. D.3 uses the HSM theorem audited in B, tensor-product standardness and exact group relations. D.4 proves the spin-factor conclusion from the stated rank-two spectral package. D.5–D.6 are finite-dimensional cone/quadratic arguments. E.1–E.5 supply quotient charts, torsor/order arguments and group-extension identities under stated hypotheses. None uses formal unbounded commutators to derive a Lorentz Lie algebra.

No priority claim is made for these elementary or conditional deductions. Historical novelty of the integrated resource restriction is a separate question handled in the main source ledger; this cone investigation does not certify it.

## Access log

The German National Library mirror of Alekseevsky–Cortés initially returned HTTP 429; a university repository copy timed out. The publisher's PDF then opened successfully and the indicated sections were inspected. Vinberg's original MathNet scan opened; its Cyrillic OCR is imperfect, so no uninspected formula is silently promoted to a verified theorem. These are source-access limits, not failures of the mathematical results themselves.
