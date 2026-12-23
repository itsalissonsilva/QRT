# WP16 equilibrium source audit

28 November 2026. Sources below were used with the stated scope. “Read” describes what was actually inspected, not a claim to have checked every proof in an entire paper. The self-contained finite-dimensional E/F/G proofs do not rely on uninspected statements.

| Primary source | Inspection depth and use | Not imported |
|---|---|---|
| [Campisi, Talkner and Hänggi, *Fluctuation Theorem for Arbitrary Open Quantum Systems*, PRL 102, 210401 (2009)](https://arxiv.org/pdf/0902.3879) | Opened the paper; read its abstract/introduction and Hamiltonian-of-mean-force definitions around equations 11–13. E3 uses the exact reduced Gibbs operator and its dependence on interaction and temperature. | The fluctuation theorem and experimental applicability are not needed for the finite entropy proof. No full-paper verification claimed. |
| [Ellis, Haven and Turkington, *Large Deviation Principles and Complete Equivalence and Nonequivalence Results for Pure and Mixed Ensembles*](https://arxiv.org/pdf/math/0012081) | Read the abstract/introduction and returned portions of the hypotheses, Laplace-principle discussion and Theorems 2.4–2.5. Used to locate the proper ensemble-equivalence qualification. | E7 supplies its own elementary finite-bin concentration proof; it does not invoke the paper without its full hypotheses or claim all ensembles are equivalent. The 57-page paper was not read in full. |
| [Micadei et al., *Reversing the direction of heat flow using quantum correlations*](https://arxiv.org/abs/1711.03323) | Opened the paper; inspected abstract/introduction, mutual-information and exchange discussion, and relevant experimental explanation. G cites the physical role of correlations in energy exchange. | No experimental number, gravitational conclusion or general local-equilibrium theorem is inferred. Full supplement not read. |
| [Vrana and Zuiddam, *The asymptotic spectrum of tensors is connected*, v1](https://arxiv.org/html/2611.34664v1) | Independently opened the primary manuscript during B/C assumptions audit. Read its abstract and the noncrossing upper-functional theorem statement relevant to B's imported completion. | E/F do not prove this spectral theorem or claim numerical access to the full spectrum. B and its spectral ledger provide the detailed spectral source audit. |
| [Jensen and Vrana, *The asymptotic spectrum of LOCC transformations*, v3](https://arxiv.org/html/1807.05130) | Independently read the abstract/introduction, equations 2–4 and their stated task conventions. They agree with C4's distinction between exact heralded targets, success exponents and success tending to one. | No full multipartite spectrum classification is imported. Approximate faithful conversion is a distinct task. |

The E/F/G finite-dimensional entropy differential is \(dS_\sigma(X)=\operatorname{Tr}(-\log\sigma)X\) on fixed faithful support with \(\operatorname{Tr}X=0\). Constraint annihilator duality, product Gibbs stationarity, the entropy chain rule, and elementary matrix logarithms are proved or expanded directly where used. The code is evidence for the particular examples, not a substitute for those proofs.

## Retained prior-source scope

The earlier work packages already audited Jaynes' maximum-entropy framework, canonical typicality, noncommuting-charge ensembles, operator-algebra QEC, and the WP11 sign conventions. E/F/G retain their limitations rather than rerunning them. The exact-QEC discussion in F refers to WP13's audited entropy decomposition: recovery does not itself yield a physical equilibrium constraint.

[Donnelly–Freidel](https://arxiv.org/pdf/1601.04744) and [Kabel–Brukner–Wieland](https://arxiv.org/abs/2302.11629) are retained from the preceding boundary-charge audit. They illustrate how supplied gauge or gravitational structures enter a boundary-charge construction. They are not a new derivation from the hub or from tensor spectral data. No claim of a fresh complete read is made here.

Blackwell renewal theory is imported and audited by D's author in [counting_sources.md](counting_sources.md). The present independent audit read D1–D3a in full and verified the displayed translated-measure, integration-by-parts and quotient differentiations. It did not re-prove the imported renewal theorem. The distinction between smooth coarse counts and actual shell-state entropy is preserved.

## Attribution and novelty boundary

No source is used to select a gravitational coupling from internal controller entropy. The finite-temperature hub, its explicit area-gradient failure certificate, the organization of necessary/sufficient constraints and their common-model audit are the package's constructions. General variational principles and theorems imported from the literature remain attributed to their primary sources.
