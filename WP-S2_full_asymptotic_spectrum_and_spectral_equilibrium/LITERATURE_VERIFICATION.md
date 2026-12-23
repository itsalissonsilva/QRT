# Literature-verification ledger

Audit date: **28 November 2026, America/Sao_Paulo**. Primary sources are cited for claims actually used. “Checked” means the stated definitions/theorem passages were inspected, not that all long proofs were independently certified. No exhaustive priority claim is made. Earlier source recovery is separately documented in [WP-S's ledger](../spectral_reconnection/LITERATURE_VERIFICATION.md).

## Core sources

| Key | Primary source | Verification in this run | Use / restriction |
|---|---|---|---|
| EG | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 Nov 2026, [author repository](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) | Recovered cached 86-page PDF/text and earlier full-reading record; rechecked introduction, §2 normalization, 3.1, 4.3/(4.5), 5.3, 6.1 and dependencies. Current author page located. | Euclidean existence, arbitrary fields, normalization, CAT(0), field transfer. Long contradiction/compression proof remains an external dependency. |
| Str88 | V. Strassen, *The asymptotic spectrum of tensors*, Crelle 384 (1988), 102–152, [DOI](https://doi.org/10.1515/crll.1988.384.102) | Original EuDML access returned 403; DOI target inaccessible. Bibliography and theorem attribution cross-checked in primary mathematical authors' works below. | Do not claim the original scan was freshly read. Technical statements are verified through WZ and the new applications. |
| WZ | A. Wigderson, J. Zuiddam, *Asymptotic spectra: Theory, applications, and extensions*, Bull. AMS 63 (2026), 199–331, [author PDF](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf), [publication](https://doi.org/10.1090/bull/1880) | Definitions 2.1–2.4; duality 3.22; rank/subrank qualifications 3.25–3.29; extension 4.16 inspected. | Precise inherited-order extension and abstract hypotheses. This paper contains author proofs; not an informal secondary summary. |
| CVZ | M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum of tensors*, JAMS 36 (2023), [arXiv HTML v3](https://arxiv.org/html/1709.07851) | §3 upper/lower definitions, commuting projectors, singleton equality and spectral properties checked. | Orbit supremum is lower in general. No arbitrary weighted-entropy universality. |
| SDW26 | K. Sakabe, M. L. Doğan, M. Walter, *Strassen's support functionals coincide with the quantum functionals*, [v1](https://arxiv.org/html/2601.21553v1) | Theorems 1.1, 1.3 and complex-field scope checked. | Updates the old “upper support universality open” statement. Does not assert arbitrary-field equality. |
| BCF26 | A. Botero, M. Christandl, T. C. Fraser, I. Leigh, H. Nieuwboer, *On quantum functionals for higher-order tensors*, [v1](https://arxiv.org/html/2604.18283v1) | Definitions of laminar/singleton support; Theorems 3.1, 3.14; §4 extension mechanism; crossing caveat inspected. | Upper/lower separation is retained; its then-unknown full upper-laminar status is updated by VZ26. |
| VZ26 | P. Vrana, J. Zuiddam, *The asymptotic spectrum of tensors is connected*, [v1, submitted 25 Nov 2026](https://arxiv.org/html/2611.34664v1) | Main topology statement, Theorems 1.8/1.9, §6 projector/interpolation construction checked. | Contractibility and upper-laminar spectral points. Recent preprint, not independently re-proved; central positive dependency for C.3. |
| CHNVZ | M. Christandl et al., *Asymptotic tensor rank is characterized by polynomials*, [v2](https://arxiv.org/html/2411.15789) | §1.3 and admissible-functional/closed-sublevel framework inspected. | Supports the fixed-format closure premise; not a pointwise-constancy assertion. |
| WDGC | M. Walter, B. Doran, D. Gross, M. Christandl, *Entanglement polytopes*, [primary text](https://arxiv.org/html/1208.0365) | Three-qubit GHZ/W polytope discussion and figures' stated constraints checked. | W marginal constraint used in B.2; no claim of complete entanglement classification by entropy alone. |
| Scaling | P. Bürgisser et al., *Efficient algorithms for tensor scaling, quantum marginals and moment polytopes*, [primary paper](https://arxiv.org/abs/1804.04739) | Abstract and author-hosted algorithm statement checked. | Algorithmic context only; no scaling algorithm theorem used as an unverified numerical oracle. |
| Polytope experiment | *Experimental detection of entanglement polytopes via local filters*, [primary article](https://www.nature.com/articles/s41534-017-0007-5) | Introduction/result on same local spectra and different polytopes inspected. | Prior art against a broad novelty claim for local-spectral degeneracy. |
| DBBZ | D. de Boer, P. Buys, J. Zuiddam, *The asymptotic spectrum distance, graph limits, and the Shannon capacity*, [v2](https://arxiv.org/html/2404.16763) | §1.5 and Appendix A framework inspected. | Prior art for resource metrics from spectral evaluations; D gives an elementary logarithmic variant. |

## Probability, generalized orders, approximation

| Key | Source | Verification / precise use |
|---|---|---|
| JV | Jensen–Vrana, [*The asymptotic spectrum of LOCC transformations*](https://arxiv.org/html/1807.05130) | Primary classification Theorem 4.1 checked; cached earlier full source recovered. Unnormalized Schmidt weights and exact-target success rates; not arbitrary smoothing. |
| PVW | Perry–Vrana–Werner, [*The semiring of dichotomies and asymptotic relative submajorization*](https://arxiv.org/html/2004.10587) | Definitions/order and Theorem 4.4 checked. Includes trace σ and sandwiched powers; not general Petz powers. |
| Fritz | [*A generalization of Strassen's Positivstellensatz*](https://arxiv.org/html/1810.08667) | Primary generalized-order framework consulted. Used as precedent for changed growth assumptions, not to assert an all-process semiring. |
| Vrana-G | [*A generalization of Strassen's spectral theorem*](https://arxiv.org/html/2003.14176) | Primary scope on polynomial growth/compactness consulted; no additional technical theorem imported. |
| Vrana-M | [*A family of multipartite entanglement measures*](https://arxiv.org/abs/2008.11108) | Abstract/publication metadata checked. Probability-sensitive multipartite extension direction; no full classification claimed. |
| VC | Vrana–Christandl, [*Distillation of GHZ states by combinatorial methods*](https://arxiv.org/abs/1805.09096) | Primary abstract distinguishes vanishing error from prior vanishing success probability. No quantitative rate from this paper imported. |

Exact-catalyst cancellation is proved directly in A, rather than attributed to an unchecked catalytic theorem. Approximate transformations require an explicit error topology and regularization. No new complete approximate spectrum is claimed.

## Physical comparison sources

| Key | Source | Verification / use |
|---|---|---|
| J16 | Jacobson, [*Entanglement Equilibrium and the Einstein Equation*](https://arxiv.org/html/1505.04753) | Small-ball fixed-volume formula (7), UV/IR variation (13), conformal modular assumptions inspected. G independently integrates the four-dimensional coefficient. Equilibrium remains an assumption. |
| J95 | Jacobson, [*Thermodynamics of Spacetime*](https://arxiv.org/html/gr-qc/9504004) | Primary argument reviewed for local-horizon/Clausius assumptions; distinguished from the small-ball construction. |
| VR | Van Raamsdonk, [*Building up spacetime with quantum entanglement*](https://arxiv.org/abs/1005.3035) | Primary abstract/physical scope checked; used as motivation, not a theorem on arbitrary tensors. |
| PYHP | Pastawski et al., [*Holographic quantum error-correcting codes*](https://arxiv.org/abs/1503.06237) | Primary model/RT calibration scope checked; supplied network geometry distinguished from emergence. |

## Novelty search and limitations

Targeted searches covered spectral extension, laminar quantum functionals, support equality, connectedness, same-spectra GHZ/W distinctions, spectrum distances, and coefficientwise/graded semirings. They found substantial directly relevant prior art, especially the November 2026 upper-laminar theorem. They did not establish priority for the process lift, KL formulation or elementary graded-rigidity observation. No publication claim is based on a failed search. Historical novelty remains unverified.

Local input/source fingerprints and the exact attachment copy are listed in `sources/BASELINE_MANIFEST.json`. The prior full EG audit is cited as a recovered record, not as a new complete re-reading of every proof in this run.
