# Literature and context verification ledger

28 November 2026. Primary sources were checked for the claims actually used. “Full text read” is not a declaration that every proof was independently re-proved. No new research priority is asserted. Bibliographic/abstract checks support comparisons only, not hidden technical premises.

## Core mathematical sources

| Key | Source | Access and verification | Use and limit |
|---|---|---|---|
| EG | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 November 2026, [author-hosted PDF](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) | Downloaded public PDF, all 86 pages read using standard extraction in page batches; selected pages visually checked. Layout extraction warned about rotated text, so it was not the sole reading. Local PDF and SHA-256 in SOURCE_MANIFEST.json. | Definitions §2.1–2.3; extension/geodesics §3; Thm 4.3 and four-point bound; shared labels §5, especially Thm 5.3; Hilbert prices §6; full Parts II–III read for scope. No independent certification of all long compression/diagonalization arguments or cited companion preprints. |
| JV | A. K. Jensen and P. Vrana, *The asymptotic spectrum of LOCC transformations*, [arXiv:1807.05130](https://arxiv.org/pdf/1807.05130) | Full 17-page v3 PDF read; locally cached and hashed. Definitions 2.6–2.10; Props 2.14–2.15; Thms 2.16, 3.1, 4.1, 5.4 checked. | Existing unnormalized pure-state semiring, success exponent, bipartite classification and alpha-zero tensor face. Exact targets distinguished from vanishing-error approximation. Some displayed extraction/proof typos are not used as premises; rates use the stated theorem and inequality formulation. |
| PVW | C. Perry, P. Vrana and A. H. Werner, *The semiring of dichotomies and asymptotic relative submajorization*, [arXiv:2004.10587](https://arxiv.org/pdf/2004.10587) | Primary PDF text: introduction; §2 generalized theorem; Definitions 3.1–3.3, Props 3.4–3.5; Thm 4.4 and relevant §5 discussion inspected. Not full-paper independent proof verification. | Support conditions, block/product structure, exact reference image, scalar power universality, sandwiched classification. Includes the exceptional trace-sigma point; original Strassen boundedness does not apply. |
| Fritz-S | T. Fritz, *A generalization of Strassen's Positivstellensatz*, [arXiv:1810.08667](https://arxiv.org/abs/1810.08667) | Author abstract/version metadata checked; exact generalized hypotheses used here are quoted and verified in PVW Thm 2.2. | Comparison and polynomial-growth precedent only. Not a claim that every resource monoid/category satisfies a semiring theorem. |
| Fritz-M | T. Fritz, *Resource convertibility and ordered commutative monoids*, [arXiv:1504.03661](https://arxiv.org/abs/1504.03661) | Primary abstract/bibliographic check. | Ordered-monoid/rate framework precedent. No detailed rate theorem imported without its hypotheses. |
| CFS | B. Coecke, T. Fritz and R. W. Spekkens, *A mathematical theory of resources*, [arXiv:1409.5531](https://arxiv.org/abs/1409.5531) | Primary abstract/bibliographic check. | Process theories plus free subtheory; categorical resource precedent. Elementary category/preorder arguments are proved in WP-S1. |
| LZ | Y. Li and J. Zuiddam, *Quantum asymptotic spectra of graphs and non-commutative graphs, and quantum Shannon capacities*, [arXiv:1810.00744](https://arxiv.org/pdf/1810.00744) | Primary introduction and §§2.3–2.7 portions inspected, including graph spectral theorem, nc-graph construction and product semantics. | Existing zero-error spectra; assistance and cohomomorphism order matter. No identification with the tensor spectrum or full noise-sensitive process invariant. |

## Process and information geometry sources

| Key | Source | Verification | Scope |
|---|---|---|---|
| CDP-S | G. Chiribella, G. M. D'Ariano and P. Perinotti, *Transforming quantum operations: quantum supermaps*, [arXiv:0804.0180](https://arxiv.org/pdf/0804.0180) | Primary PDF, CP-operation definitions and realization Theorems 1–2 with pre/postprocessing memory circuit inspected. | Supplies the valid circuit form. The collapse counterexample explicitly assumes all such maps are free; the paper does not make that assumption. |
| CDP-N | Same authors, *Theoretical framework for quantum networks*, [arXiv:0904.4483](https://arxiv.org/abs/0904.4483) | Primary abstract and publication metadata. | Combs/link product/memory-channel framework comparison. No new realization theorem asserted. |
| Pollock | F. Pollock et al., *Non-Markovian quantum processes: complete framework and efficient characterisation*, [arXiv:1512.00589](https://arxiv.org/abs/1512.00589) | Primary abstract and version metadata. | Accessible multi-time process data and memory; no operational phase/additivity claim imported. |
| LY | Y. Liu and X. Yuan, *Operational Resource Theory of Quantum Channels*, [arXiv:1904.02680](https://arxiv.org/abs/1904.02680) | Primary abstract/publication metadata. | Channel resources, monotone rate bounds, task-dependent irreversibility; not an automatic Strassen spectrum. |
| Yuan | X. Yuan, *Relative entropies of quantum channels with applications in resource theory*, [arXiv:1807.05958](https://arxiv.org/abs/1807.05958) | Primary abstract/publication metadata. | Hypothesis-testing channel comparisons; optimization and regularization kept distinct from fixed-output pair evaluations. |
| TKRWV | K. Temme et al., *The chi-square divergence and mixing times of quantum Markov processes*, [arXiv:1005.2358](https://arxiv.org/pdf/1005.2358) | Primary PDF Definition 1, mean-alpha family, Theorem 4 and alpha=1/2 formula inspected; current arXiv v3 has a 2024 revision. | Confirms S4.2 is known chi-square geometry. The source's alpha=1/2 labels a metric family; WP-S's beta=2 labels sandwiched Renyi order. These are different parameters. |
| PG | D. Petz and C. Ghinea, *Introduction to quantum Fisher information*, [arXiv:1008.2417](https://arxiv.org/pdf/1008.2417) | Primary PDF §§1.2 and related monotonicity formulas/Theorem 1.2 inspected. | Nonuniqueness of quantum monotone metrics; f(x)=sqrt(x) corresponds to the quadratic form used here. |
| Petz96 | D. Petz, *Monotone metrics on matrix spaces*, [publisher record](https://doi.org/10.1016/0024-3795(94)00211-8) | Bibliographic/publisher metadata; technical premise checked through PG/TKRWV instead. | Historical antecedent, not claimed freshly audited in full. |

## EG full-reading audit

The full text was read before constructing the numerical tests. The following distinctions govern its use:

- Pages 1–6: theorem statements, normalization, examples, and the already known failure of averaged log cut ranks to define an additive point.
- Pages 7–14: restriction semiring, placements, compatible prices, Zariski-closed sublevels, asymptotic comparison and field-extension statements. These are algebraic, not operational continuity theorems.
- Pages 15–22: geometric extension, geodesic convexity, crossing construction and norm rigidity; complete geodesic spectral spaces are CAT(0). A finite distance matrix is not itself a geodesic space.
- Pages 23–28: label-copy bounds, shared-label mean width on entire flats, and invariant Hilbert-space pricing. No algorithm evaluating every point on arbitrary tensor input is extracted.
- Pages 29–60: contradiction strategy under bounded flat dimension, routing, tagged permutations, compression, error management and amplification. “Error” here concerns the algebraic construction and spectral price, not generally a quantum channel norm or success probability.
- Pages 61–83: port-graph estimates, simulation/compression, amortized reuse and the self-referential controller/diagonal argument. Read for mathematical dependencies; no numerical reproduction or independent audit of all constants claimed.
- Pages 84–86: final material and bibliography. Related recent manuscripts were not automatically treated as verified because they appear in these references.

Selected rendered pages 7, 21 and 24 were checked for formula and normalization consistency with extracted text. The cached source and the report's independent derivations remain separate artifacts.

## Internal context and overlap

| Material | Inspection | Consequence for novelty/scope |
|---|---|---|
| Original proposal; WP1; WP2; WP3B | Read, including prior tensor/LOCC, network, quotient and curvature results | Minimal probability length, analytic-trajectory blindness, recipe-price failures and shadow-price reading are inherited |
| WP4A, C, E | Read, including corrections and complete geometry/replica qualifications | Preserve scalar/time/cost distinctions, degree-one obstruction and action/entropy gap |
| WP5F, G; graded_invariants.py | Read | State-sensitive graded composition and coefficientwise-order failure already known internally |
| WP6A, B, C, D, G and saved experiments | Previously completed and reviewed in this research continuation; collision mechanism and tests inspected | Output-window assumptions, equilibrium obstruction and supplied continuum remain unchanged |
| WP7 provisional common7/influence/interface_selection/universality code; result ledger | Read-only inspection | Declared interfaces, nonlocal controls and universality questions are independent of this spectrum task |
| WP7 main.tex, introduction, foundations | Became available during work; read-only inspection | Align resource context with the actual definition, seven axioms and covariance convention; no claim that a separate WP7 brief was recovered |

The targeted novelty search therefore supports a conservative decision: a useful conditional dictionary and audit, but no demonstrated new all-process spectrum or new tensor-to-spacetime theorem. An exhaustive priority search across all resource-theory literature was not performed. No inaccessible or abstract-only source is used as an unqualified technical proof.
