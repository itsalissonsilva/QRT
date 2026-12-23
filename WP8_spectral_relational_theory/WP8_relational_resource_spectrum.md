# WP8 — Preparation and process resource spectra

28 November 2026. Manuscript §4.

## 1. One process, two established spectra

| Representation | Objects | Free operations | Spectrum |
|---|---|---|---|
| Preparation | Pure Choi tensor \|W⟩ = (1 ⊗ W)\|Ω⟩, grouped along cuts | LOCC across the cut; coherent block sums; probabilities kept | Jensen–Vrana f_α = Σ λ_k^α, α ∈ [0,1]. The α = 0 face is Strassen's tensor spectrum (flattening ranks) |
| Intervention | Erasure dichotomies (J(Φ_j), J(Φ_j∘D_i)) | Common output processing; unital single-interface preprocessing; tensor products; classically flagged block sums | Perry–Vrana–Werner points, including Q̃_α for α ≥ 1 |

## 2. The dictionary (new)

**Theorem 4.1.** Let W be unitary, and let C_ij be the directed cut (R_ī ∪ K_j | R_i ∪ K_j̄). Then

  χ_gen(i → j) = e_j² − (d e_j/d_i) Σ_k λ_k(W; C_ij)² = e_j² − 2^{I_2(R_ī : K_j)}.

- **Verified:** error 1.8e-15 on 3- and 4-qubit Haar unitaries.
- **Antecedent:** the Rényi-2 form is the Hosur–Qi–Roberts–Yoshida OTOC identity, specialised here to the direction-resolving cut.
- **Bipartite case:** it reduces to operator entanglement (Zanardi; Styliaris–Anand–Zanardi): χ = (4/3)(1 − Σλ²) for qubits. Hence CNOT gives 2/3 and SWAP gives 1, and bipartite influence is direction-blind.

**Corollary 4.2.** For all α ∈ [0,1):

  χ_gen ≤ e_j² − (d e_j/d_i) f_α(W; C_ij)^{−1/(1−α)}.

- At α = 0 the bound is controlled by the flattening rank r_ij, a Strassen spectral point. Minimal rank d/(d_i e_j) forces no influence.
- **Verified:** holds for α ∈ {0, 0.5, 0.9} in all test cases.

Combining Theorem 3.4 and Theorem 4.1:

  lim_{ε→0} (Q̃_2^{PVW}(noisy erasure dichotomy) − 1)/ε² = e_j² − (d e_j/d_i) · (second Schmidt moment of the JV preparation across C_ij).

## 3. Process-level resource structure (C4): what is and is not obtained

1. **Objects.** Processes with interfaces. Equivalently, their erasure dichotomies (intervention view) or Choi tensors (preparation view).
2. **Operational equivalence.** Equal statistics for every admissible tester. Local unitaries on interfaces are free in both views.
3. **Free transformations.**
   - Intervention view: common output channels and unital preprocessing on single interfaces.
   - Preparation view: LOCC across declared cuts.
   - **Not** all superchannels: those trivialise conversion by bypass (WP-S obstruction preserved).
4. **Sequential composition.** Typed; the bottleneck inequality only.
5. **Parallel composition.** Tensor product; additive log-spectral values in both views.
6. **Alternatives.** This is the decisive difference between the two views:
   - preparation block sums are *coherently controlled* alternatives;
   - dichotomy block sums are *classically flagged* alternatives.
   Coherence is precisely what separates the two additive structures.
7. **Normalisation.**
   - Preparation view: probabilities are retained (f_α(√p ψ) = p^α f_α(ψ)).
   - Intervention view: dichotomies are normalised states, unnormalised in the PVW semiring with Tr σ.
8. **Preorders.** LOCC convertibility of Choi tensors; relative submajorisation of dichotomies.
9. **Spectral evaluations.** f_α (JV) and Q̃_α (PVW). They are related at second order exactly, and for all α ∈ [0,1) by inequality.
10. **Asymptotic interpretation.**
    - f_α: exact-conversion rates with success exponents.
    - Q̃_α: Stein (α → 1) and strong-converse (α > 1) exponents for detecting influence.

**Conclusion (Decision Gate 2).** No single ordered semiring contains both structures. The meaningful unification is a **common resource category with two rigorously related spectral representations**, as the brief allowed. A semiring of memory-bearing processes with coherent alternatives that contains both remains open (open problem 1 of the manuscript).

## 4. Roles of the spectral parameters (C5)

| Parameter | Task |
|---|---|
| JV α ∈ (0,1) | Exact conversion with success-probability exponents |
| JV α = 0 | Probability-forgetting restriction (tensor rank) |
| PVW α = 1 | Stein exponent of influence detection (equal to Choi CMI) |
| PVW α > 1 | Strong-converse exponents |
| PVW α = ∞ | One-shot max-divergence; certifies quantum transmission |
| PVW α = 2 at the noisy point | Linear response, equal to averaged commutators |

No exponent was selected by fitting distances.

## 5. Limitations

- Theorem 4.1 requires unitarity (pure Choi tensor). For general channels the preparation view needs a purification, and the bound must then include the environment.
- Directed multipartite influence requires the whole family of cuts {C_ij}. A single global operator-Schmidt rank does not resolve direction.
- Corollary 4.2 is one-sided. There is no general lower bound on influence from JV points with α < 1.
