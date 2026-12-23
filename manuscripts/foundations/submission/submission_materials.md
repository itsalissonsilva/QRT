# Submission materials — DRAFT

**Nothing has been submitted, and no journal has been contacted. Every step below requires the researcher's explicit approval.**

## 1. Candidate venues, with justification

| Venue | Fit | Risks |
|---|---|---|
| **Quantum** (open access) | Strong for operational and quantum-information foundations; values rigour and reproducibility; accepts long papers with appendices | Novelty bar on the influence/commutation material; emphasise Theorem 4.1 and the selection study |
| **Foundations of Physics** | Framework, axioms and locality distinctions are central themes | Physics-oriented referees may want more physical predictions |
| **Journal of Mathematical Physics** | Theorems with full hypotheses (§§3, 5); operator-algebra content | The numerical and RG parts are secondary for this audience |
| **Physical Review A** (quantum information section) | Influence bounds, interface selection, collision models | Length; requires condensing §§6–7 |
| **Annales Henri Poincaré** or **Letters in Mathematical Physics** (a shortened mathematical version) | Obstruction and structure theorems | Would need to drop the numerics and physical sections |

**Recommendation.** Submit to *Quantum* first (scope, length and reproducibility culture), with *Foundations of Physics* as the alternative.

## 2. Novelty statement (short form)

The manuscript separates primitive from derived data in an operational relational framework and proves that operational, causal and geometric locality are distinct. Its central new results are:

- a structure theorem for output-window algebras, including restricted-access operator systems and dilation independence;
- quantitative two-sided bounds relating operational influence to commutators;
- a commutant-gauge theorem showing that no isomorphism-covariant rule can select a tensor-product interface from a single nondegenerate dynamics, supported by a reproducible selection study with held-out validation;
- constant-one quantitative corollaries of the conditional-expectation obstruction.

Established ingredients are cited as such, with no priority claimed:

- Heisenberg pullback and probe-induced observables (Fewster–Verch);
- causality ⇔ commutation (Beckman–Gottesman–Nielsen–Preskill; Schumacher–Westmoreland; Lorenz–Barrett);
- Takesaki's criterion;
- Dirac quantum walks;
- logarithmic RG attraction of velocities (Chadha–Nielsen; Anber–Donoghue).

## 3. Reproducibility and code-availability statement

All numerical results are produced by the self-contained Python package `research-history/experiments/07-continuum/`. Requirements: NumPy 2.4.2, SciPy 1.17.1, Matplotlib 3.10.8, pytest 9.1.1. The package has:

- fixed seeds;
- JSON outputs;
- a figure and table generator that reads only the JSON outputs;
- 17 regression tests.

The manuscript builds with tectonic (`manuscripts/foundations/build.ps1`) or latexmk. On acceptance, the code and data will be deposited in a public archive with a DOI.

> The repository URL and DOI are to be supplied by the authors. Nothing has been uploaded.

## 4. Remaining checks before submission

1. **Authors.** Author list, affiliations, funding and acknowledgements (placeholders currently).
2. **Novelty search.**
   - Exhaustive search for prior statements of Theorem 4.1 (commutant gauge; absence of a covariant selector) and of Proposition 3.5 (dilation-independent operator systems). Suggested places: tensor-product-structure and quantum-mereology literature; operator-system QEC.
   - Search for the closed-form anisotropic Yukawa coefficients and the 7/15 exponent in the emergent-Lorentz-invariance literature (Anber–Donoghue full text). Cite them if present.
3. **Source access.** Obtain and read the Takesaki (1972) original, Bhat (1996), and Buchholz–Wichmann (1986).
4. **Bibliography.**
   - Confirm the details of the Blanco-Romero–Almenares Mendoza preprint (arXiv:2605.18640), including first names.
   - Check that Kissinger–Uijlen is cited in its journal version (LMCS 2019).
5. **Proof re-check by a co-author:**
   - Proposition 3.9 constants;
   - Theorem 4.1(iii) together with Lemma A.1;
   - Theorem 5.4 compactness (point-ultraweak closure of the bimodule conditions);
   - the one-loop signs in Appendix B. Consider an independent computation, e.g. dimensional regularisation, to confirm (b − a)′(1) = 1/24π².
6. **Interface-selection robustness.** Rerun with additional seeds and n = 3 and 5. Report the fraction of seeds for which the physical interface is the best minimum found. The current evidence is a single seed.
7. **Journal formatting.** Adapt to the venue template (for *Quantum*, quantumarticle.cls). Check the figure in greyscale; it has marker and line-style redundancy.
8. **Abstract length.** It currently exceeds typical limits (for example, Quantum's), so prepare a shortened version.
9. **Language and notation.** Final consistency pass (ε for the dual norm, η for vector error, Ω, Win). Note that η is also the survival parameter in §5.5; consider renaming it.

## 5. Research summary for potential collaborators (about 200 words)

Where does locality come from? Many approaches to emergent spacetime quietly assume a split of the quantum world into local parts. We make that split explicit, as "interfaces": independently preparable and readable registers. We then ask what follows from quantum information flow, and what does not.

Given interfaces and a process, retained outputs pulled back through the dynamics form a lattice of observable algebras ("output windows"). Influence between ports is exactly non-commutation, with quantitative bounds. These data yield a causal order.

The interfaces themselves cannot be selected from a single global dynamics: a symmetry (gauge) argument forbids it. In tested cases, however, several dynamics sharing the same interfaces do pin them down.

Exact equilibrium coarse-graining is incompatible with the algebraic structure that relativistic (modular) locality needs, and we quantify the cost. A local quantum walk yields a controlled Dirac continuum. A universal light cone across species, however, needs shared interactions and is approached only logarithmically.

We are looking for collaborators on:

- interface selection in quantum field theory with detector models;
- mechanisms for universal propagation;
- operator-algebraic continuum limits.
