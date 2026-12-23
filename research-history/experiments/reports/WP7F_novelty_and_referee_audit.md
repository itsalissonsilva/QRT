# WP7F — Novelty assessment and adversarial referee audit

28 November 2026.

## F1. Proof audit

Every theorem in the manuscript was re-derived during WP7. The three corrections found during the audit are already reflected in the manuscript:

1. **Postselection bounds.** The non-conservative bound (0.0123, …) is now stated alongside the conservative (1 + η)² version (0.0149, …), with the convention made explicit.
2. **CNOT influence strength.** It is χ = 2/3, not 1/2 as in an early draft note, and the influence runs in both directions (phase kickback).
3. **Torus lemma.** The single-dynamics insufficiency statement needed the torus-invariant-subspace lemma (Appendix A) to exclude *every* nontrivial invariant tensor-product structure, not just generic ones.

| Result | Audit outcome |
|---|---|
| Theorem 3.4 (i)–(x) | Correct under the stated hypotheses (unitary dilation, full retention; finite dimension for the last clause of (x)) |
| Proposition 3.5 | Correct. Part (b) uses uniqueness of the Stinespring dilation up to a partial isometry |
| Theorem 3.7 | Correct. Detection by product states relies on product states spanning the state space |
| Proposition 3.9 | Constants checked (the 9/2 uses 3 Paulis × 3 commutators × 1/4 × 2) |
| Theorem 4.1 | Correct. Needs a nondegenerate spectrum, ω commuting with U, and d ≥ 4 |
| Theorems 5.1, 5.2, 5.4 | Correct. Takesaki is cited for the criterion only |
| Theorem 6.2 | Correct. The Trotter commutator norm is 2\|mk\| |
| Proposition 6.4 | Exact |
| Theorem 6.5 | One-loop, leading log. The closed forms were derived by hand and checked by quadrature. Limits: β_g taken at the Lorentz-invariant point, linear in δ |

## F2. Numerics audit

| Item | Provenance | Seeds | Norms | Controls | Verdict |
|---|---|---|---|---|---|
| Windows (Table 2) | research-history/experiments/07-continuum/output_windows.py (independent of WP6) | 726, 727 | Trace, operator and Frobenius norms | History, join and intersection checks | Reproduced |
| Influence / CNOT | influence.py | 707 | Frobenius (χ), trace distance | Mixed versus product backgrounds | Reproduced; corrects WP4 |
| Interface selection | interface_selection.py | 7101 | χ score | Spectrum-matched, Haar, Haar family; held-out data | New |
| Obstruction diagnostic | obstruction.py | 717 | Full dual norm | Random complex tests | Reproduced |
| Dirac table | dirac.py (matrix log, independent of the WP6 arctan formula) | 737 | Operator norm | Unequal-speed control, Haar ports | Reproduced exactly |
| Universality | universality.py | n/a | Quadrature 1e-13 | Lorentz-invariant anomalous dimensions | New |
| Preparation, recovery, hybrid | research-history/experiments/06-information-flow (archived) | 606, 620 | — | — | Cited as reproducible; not needed for any theorem |
| **Modular Lie-algebra fit (WP4)** | **Script missing; residual ≈ 0.09, not converging** | — | — | — | **Excluded from all evidence** |
| WP4 signalling table | Maximally mixed background | — | — | — | **Superseded** |

The regression suite has **17 tests; all pass.**

## F3. Literature comparison across the 16 requested fields

Manuscript Table 7. The key findings, by field:

- **AQFT and measurement.** Fewster–Verch (CMP 378, 2020) define probe-induced system observables by pulling back through a coupling. This is the closest antecedent of output windows, so windows are **not** claimed as a new construction.
- **Information-theoretic locality.** "No signalling ⇔ commutation" is due to Beckman–Gottesman–Nielsen–Preskill (2001), Schumacher–Westmoreland (2005) and Lorenz–Barrett (2021). Theorem 3.7 is presented as a restatement. The additions are the two-sided bounds and the fixed-background counterexample.
- **Algebraic subsystem emergence.** Zanardi–Lidar–Lloyd (2004): tensor-product structures are observable-induced, so the interface axiom has a clear precedent. Cotler–Penington–Ranard (2019): generic uniqueness of local descriptions from the spectrum, which is consistent with the commutant gauge (uniqueness of the matrix, not of the embedding).
- **Emergent Lorentz invariance.** Chadha–Nielsen (1983), Anber–Donoghue (2011), Roy–Juričić–Herbut (2016) and Collins et al. (2004) establish the mechanism. The 7/15 exponent is a model instance, and no priority is claimed.
- **Remaining fields.** Generalised probabilistic theories, quantum causal models, combs, quantum causal histories, dilations, relational quantum mechanics, quantum reference frames, quantum Darwinism, operator-algebra QEC, modular theory, quantum walks and induced gravity are all cited and positioned.

**Verification depth.**

- New WP7 citations were checked bibliographically (journal, volume, pages, arXiv) and at abstract level by web search.
- Theorem-level checks are inherited from the WP4–WP6 ledgers.
- Inaccessible sources: the Bhat original, the Buchholz–Wichmann scan, the Takesaki original and the detailed Kähler–Wiesbrock hypotheses.

**Novelty conclusion.** The contribution is a *precise integration plus several elementary but useful theorems and one bounded selection study*. The supportable items are:

1. A primitive/derived separation, with three locality notions proved distinct.
2. Restricted-access operator systems and dilation independence for windows.
3. The commutant-gauge theorem and the absence of a covariant selector.
4. Quantitative corollaries of the expectation obstruction.
5. A falsifiable account of velocity universality.

Historical novelty of items 2–4 is plausible but not certified by an exhaustive search.

## F4. Adversarial review: ten objections from five perspectives

The five referee perspectives are:

- **OA**: operator algebras;
- **QI**: quantum information;
- **QF**: quantum foundations;
- **QG**: quantum gravity;
- **GT**: general theory.

Each objection is classified as one of:

- **RE**: resolved by an existing result;
- **RN**: resolved by new WP7 work;
- **NC**: addressed by narrowing the claim;
- **GL**: a genuine limitation.

| # | Objection | Main perspectives | Classification and response |
|---|---|---|---|
| 1 | Assumes the interfaces it claims to derive | QF, QG | **RN + NC.** The paper no longer claims to derive them. It assumes them (Q3) and *proves* they cannot be derived from (ω, U) (Theorem 4.1). Families give conditional identifiability (Conjecture 4.2) |
| 2 | Fundamental transformations already encode temporal order | QF, GT | **NC.** Process order is primitive (Q2) and explicitly distinct from physical time. No claim of emergent time order is made |
| 3 | The central construction is standard Heisenberg evolution | OA, QI | **RE + NC.** Agreed. Cited as Heisenberg pullback, with Fewster–Verch as antecedent. The claims rest on the structure theorem, the restricted-access and dilation statements, and their use in the selection and obstruction results |
| 4 | Locality is a reformulation of quantum causal models | QI, QF | **NC + RN.** It shares the intervention logic (cited). New relative to that literature: the windows lattice, the operator-system access distinction, quantitative influence bounds and the interface-selection theorem |
| 5 | Quantitative bounds are elementary consequences of known inequalities | OA | **NC.** Agreed that they are elementary. They are presented as corollaries with exact constants and a stated scope, without novelty inflation |
| 6 | Does not explain universal relativistic propagation | QG, GT | **GL + RN.** Confirmed as a limitation. New work shows exactly when universality can hold (shared marginal couplings, logarithmic) and when it fails (1+1 Gaussian) |
| 7 | Gravitational discussion relies on supplied geometry | QG | **NC.** Gravity is reduced to a benchmark with an explicit list of six missing derivations |
| 8 | Lacks novel physical predictions | GT, QG | **GL.** The falsifiable content is structural: held-out influence predictions under interface selection, a logarithmic velocity-mismatch law per model, and conditional cost bounds. No new experimental prediction is claimed |
| 9 | Formalism unnecessarily general | OA, GT | **NC.** Generality is used only where results need it (normality and compactness in §5). The examples are finite-dimensional. Q7 is optional |
| 10 | Different successful examples ≠ one unified microscopic theory | QG, GT | **GL.** Acknowledged in §1 ("What is not claimed") and §9. The collision model, Dirac walk and Yukawa model are separate models |

**Additional referee-specific concerns.**

- **OA.** Common standardness in infinite dimension is not established for windows; the paper states this. Type III is not addressed beyond the calibrations.
- **QI.** χ depends on the dimension; the paper gives the two-sided bounds and uses S as the operational measure.
- **QF.** Q1 (assuming quantum theory) is a choice, and GPT alternatives are noted.
- **QG.** Only a 1+1 continuum; L4 and L5 are not achieved.
- **GT.** The n = 4 selection study is small. Conjecture 4.2 is labelled as such.

## F5. Corrections made in WP7 relative to WP1–WP6

| Earlier statement | Corrected form |
|---|---|
| Maximally mixed-background signalling (WP4) | Replaced by the complete intervention class (Theorem 3.7) |
| Modular Lie-algebra fit (WP4) | Excluded |
| "Interfaces selected dynamically" (implicit in some WP5/WP6 phrasing) | Interfaces are axiomatic; the insufficiency theorem is proved |
| Velocity matching as Lorentz invariance (WP3) | Already corrected in WP4; now replaced by an RG analysis with the prescription fixed in advance |
