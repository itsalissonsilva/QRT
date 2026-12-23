# WP7C — Consistency and obstructions

28 November 2026. Manuscript §5 and Appendix A. Full proofs are in the manuscript; this report records their audit status, hypotheses and the numerical checks.

## C1. Exact obstruction (Theorem 5.1)

**Statement.** Let N ⊆ M, with E a conditional expectation (unital positive projection onto N, N-bimodular). If ωE = ω, Ω is cyclic for N and Ω is separating for M, then N = M. [P; standard]

**Proof.** ⟨yΩ, (x − E(x))Ω⟩ = 0 for all y ∈ N. Cyclicity gives (x − E(x))Ω = 0; separation gives x = E(x).

**Hypotheses not needed.** Normality of E, finite dimension, modular theory.

**Citation.** Takesaki 1972 (criterion: σ_t^ω(N) = N for all t); proof checked via Accardi–Cecchini 1982, §5. The original Takesaki article was not accessed. **No historical novelty is claimed.**

**Scope classification** (stated in the manuscript to prevent misuse):

| Map | Theorem applies? |
|---|---|
| Exact expectation | yes |
| UCP projection with C\*-algebra range | yes (multiplicative domain) |
| CP projection onto an operator system | only after a product check |
| Petz or Accardi–Cecchini recovery map | no |
| Recovery of a single state | no |

## C2. Quantitative bounds (Theorem 5.2 and Proposition 5.3) [P]

Here ε = ‖ω − ωE‖ is the **full dual norm**. In finite dimension it equals the trace norm of the density difference, not half of it.

1. **Exact identity and cross-term bound.** ⟨yΩ, zΩ⟩ = (ω − ωE)(y\*x), hence |⟨yΩ, zΩ⟩| ≤ ε‖y‖‖x‖, with constant one.
2. **Norm bound.** If ‖yΩ − zΩ/a‖ ≤ η < 1, then ‖y‖ ≥ a(1 − η)/(ε‖x‖), where a = ‖zΩ‖.
3. **Postselection bound.** p ≤ min{1, ε²‖x‖²/(a²(1 − η)²)}. The conservative variant for an unnormalised approximant is p ≤ min{1, (1 + η)²ε²‖x‖²/(a²(1 − η)²)}.
4. **Worked numbers** (a = ‖x‖ = 1, η = 0.1). For ε = 0.1, 0.03, 0.01: ‖y‖ ≥ 9, 30, 90 and p ≤ 0.0123, 0.00111, 1.23e-4. The conservative bounds are 0.0149, 0.00134, 1.49e-4, which match WP6A.
5. **Approximate maps.** Coefficient (ε + b) with bimodule defect b; the projection route gives 2(ε + b) + q.
6. **F_q counterexample.** Cross term = bimodule defect = 1 − q, projection defect = q(1 − q). Reproduced exactly.

These are conditional: they bite only when a/‖x‖ is bounded below. Operator norm is not energy.

## C3. Compactness gap and automatic normality (Theorem 5.4) [P]

1. **Gap.** For a fixed proper inclusion with common cyclic and separating Ω and a nonempty set of expectations, inf_E ‖ω − ωE‖ > 0 and the infimum is attained.
   - The set of expectations is point-ultraweakly compact by Tychonoff.
   - The defect is a supremum of continuous functions, hence lower semicontinuous.
   - A zero minimum would contradict Theorem 5.1.
2. **Automatic normality.** A positive unital map preserving a faithful normal state is normal.
3. **Consequence.** Losing normality alone is not an escape route.
4. **Limit setting.** A sufficient setting in which the obstruction survives a limit is: a fixed inclusion, asymptotic fixing of N, vanishing bimodule defects and norm convergence of the states. This is not an existence theorem.

## C4. Finite diagnostic (Table 4) [N]

Script: [obstruction.py](../07-continuum/obstruction.py).

| Quantity | Result |
|---|---|
| ρ_λ = λΦ⁺ + (1 − λ)/4, x = Z ⊗ Z | ε = 3λ/2 exactly |
| min over all τ of ‖ω − ωE_τ‖ | 3λ/2 (the gap is attained at τ = 1/2) |
| dist(xΩ, NΩ) | √(1 − λ²) |
| Cyclic rank | 4 of 16 |
| 400 random complex tests | Cross-term ratio ≤ 0.42 of the bound; the exact identity holds to 1e-10 |

## C5. Reeh–Schlieder, preparation cost, split property, recovery (§5.4)

- **Reeh–Schlieder** [L]. Cyclicity carries no uniform cost guarantee. A completed instrument does not signal [P].
- **Schmidt example** [P]. The success probability for preparing |j,k⟩ is at most λ_k, attained.
- **Modular bound.** The Blanco-Romero–Almenares Mendoza bound [L] (from the WP6 audit), plus a domain-safe spectral variant ‖A‖ ≥ e^{κ/2}(1 − η) [P].
- **Split inclusions** [P, using L]. The intermediate type-I factor inherits cyclicity and separation, so it cannot be the range of an ω-preserving expectation. Split independence supplies other states, not this projection.
- **Recovery** [L, N in WP6]. Rotated Petz recovery preserves the reference but is not idempotent (defect 0.248).

**Distinctions retained.**

| Notion | Meaning |
|---|---|
| Cyclicity | Approximation, not cheap preparation |
| Split property | Independent preparations, not vacuum-preserving projections |
| Recovery | State-family recovery, not projection |

## C6. Generalised einselection: records versus transmission (§5.5)

- Records are abelian windows; quantum transmission requires noncommutative windows.
- They coexist in one controlled process. The amplitude-damping branch channels are not entanglement breaking: the partial-transpose eigenvalue of the Choi state is −η/2 [P].
- Conditional decoding recovers reference-entangled inputs.
- Einselection explains effective classical interfaces. It does not supply the quantum interfaces (Q3).
- Theorem 5.1 forbids identifying pointer algebras obtained by exact equilibrium projection with common-standard local algebras.

## C7. Proof audit summary

Every proof in §5 was re-derived for WP7. The checks below were made and found consistent:

| Check | Where |
|---|---|
| Constant one, and the dual-norm convention | Theorem 5.2 |
| Phase/real-part handling in the a² inequality | Theorem 5.2(ii) |
| Fixed-element continuity of multiplication | Compactness proof |
| Faithfulness used for normality | Theorem 5.4(ii) |
| Tomita identity domain | Modular bound |
| Partial-transpose eigenvalue −η/2 | Recomputed: eigenvalues of [[0, √η/2], [√η/2, (1 − η)/2]] are (1 − η ± (1 + η))/4 |
