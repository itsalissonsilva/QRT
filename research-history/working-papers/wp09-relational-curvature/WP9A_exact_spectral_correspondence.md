# WP9A — Exact spectral correspondence

28 November 2026. Manuscript §3 ([paper](paper/Quantum_Information_Flow_Asymptotic_Spectra_and_Cut_Geometry.pdf)). Code: `code/petz_jv.py`.

## A1. The Petz–Jensen–Vrana identity: verified

For a unitary W, input set I and output set J, let

- J = J(Φ_J);
- τ = Tr_{R_I} J;
- σ = 1_{R_I}/d_I ⊗ τ.

**Steps.**

1. Unitarity makes the K_J̄ marginal of the pure Choi vector maximally mixed. Since J is the complementary marginal, it is flat: J = (e_J/d)Π, so J² = (e_J/d)J. *(verified: error ≤ 2e-17)*
2. Hence J^α = (e_J/d)^{α−1} J.
3. σ^{1−α} = d_I^{α−1} 1 ⊗ τ^{1−α}.

**Result.** For every real α (powers taken on supports):

  Tr J^α σ^{1−α} = (d_I e_J/d)^{α−1} Tr τ^{2−α}

  D̄_α = log(d_I e_J/d) + S_{2−α}(τ).

**Support conventions.**

- supp J ⊆ supp σ, because σ ≥ J/d_I².
- The identity holds for α < 1 and for α > 1, including α > 2 with negative powers taken on supports.
- α = 1 follows by continuity and equals the CMI I(R_I : K_J | R_Ī).

**Verification.** Checked for:

- single and grouped interfaces;
- mixed dimensions [3,2] and [2,3];
- 4-qubit grouped sets;
- α ∈ {0, 0.3, 0.5, 0.99, 1.25, 1.5, 1.75, 2, 2.5}.

Maximum relative error: 1.6e-13.

**Range and meaning.**

- Since τ's spectrum is the Schmidt spectrum across C_IJ, α ∈ [1, 2] gives the Jensen–Vrana points f_{2−α}.
- α ∈ [0, 1] gives Schmidt moments of order 1–2, which are not JV points.

**Novelty.** The identity is the Petz conditional-Rényi duality H̄↓_α(A|B) = −H̄↓_{2−α}(A|C) (Tomamichel–Berta–Hayashi 2014), applied to the flat Choi state and the directed cut. The *reading* is new to us: the operational influence family is exactly the preparation Rényi spectrum, and the JV points are a sub-family.

## A2. Strassen endpoint

1. **Exact for every finite-dimensional unitary.** D̄_2 = log(d_I e_J r_IJ / d). Error 3e-15.
2. **Characterises absence of influence.** r_IJ = d/(d_I e_J) holds iff there is no influence (Petz D̄_2 is faithful).
3. **Permitted ranks.** d/(d_I e_J) ≤ r ≤ min(d e_J/d_I, d_I d/e_J), so D̄_2 ≤ 2 log min(d_I, e_J). Observed ranks ranged from the minimum to the maximum.
4. **Stability.** None: the endpoint is discontinuous. For W = e^{−iεZZ}(u⊗v), the rank jumps 1 → 2 at ε ≠ 0, so D̄_2 jumps 0 → log 2. At ε = 1e-3, D̄_1 = 1.5e-5 and χ_gen = 8e-6. At ε = 1e-6 the numerical rank depends on the tolerance, which illustrates the problem in practice.
5. **Smoothed and asymptotic version.** lim_n (1/n) log rank_ε(τ^{⊗n}) = S(τ) gives the α → 1 member. Under smoothing and regularisation, the endpoint becomes the CMI/Stein exponent.
6. **What the endpoint discards.** All Schmidt weights except the support size. It records *which* operator directions carry influence, not *how much*. It must not be read as a continuous distance.

## A3. Petz versus the dichotomy spectrum

| Property | Petz Q̄_α | Sandwiched Q̃_α |
|---|---|---|
| Multiplicative under ⊗ | yes (error 3e-13) | yes |
| Additive under block sums | yes (error 9e-16) | yes |
| Data processing | yes, α ∈ [1,2] | yes, α ≥ 1 |
| Monotone under ρ′ ≤ ρ (first argument) | **no.** Counterexample: α = 1.40, qubit states with 0 ≤ ρ′ ≤ ρ give Q̄(ρ′) = 5.2089 > Q̄(ρ) = 5.2006, while Q̃ decreases (4.4076 < 4.4951) | yes |

So the Petz quantities are monotone under the **exact (equality) conversion preorder** of dichotomies, but they are not points of the Perry–Vrana–Werner asymptotic spectrum (relative submajorisation). The correspondence therefore relates one genuine asymptotic spectrum (JV, on the preparation side) to an operational divergence family (Petz, on the intervention side).

- **Ordering:** D̄_α ≥ D̃_α (Araki–Lieb–Thirring), verified.
- **Equality conditions:** equality holds at α = 1, and for commuting pairs.
- **Sandwiched form:** the sandwiched influence has no closed form in the Schmidt spectrum alone. By duality it involves H̄↑_{1/α} of the complementary reduced state.

## A4. Joint description of a unitary process

One object, the Schmidt spectrum across C_IJ, fixes:

- the whole Petz family;
- the JV points (α ∈ [1,2]);
- the flattening rank (α = 2);
- the CMI (α = 1);
- the quadratic response χ_gen = e_J²(1 − e^{−D̄_0}) (α = 0; error 7e-15).

Chain of inequalities (monotone in α):

  D̄_0 ≤ D̄_1 = CMI ≤ D̄_2 = log(d_I e_J r/d)

hence

  χ_gen ≤ e_J²(1 − d/(d_I e_J r)).

Sandwiched influence ≤ Petz influence. Worst-case signalling S is related to χ through the WP7 bounds, κ ≤ S ≤ (9/2)κ and κ²/(24d) ≤ χ ≤ (3/8)κ²; these bounds are dimension-dependent.

## A5. Multipartite generalisation

The identity holds verbatim for arbitrary sets I and J, with d_I and e_J the products of the dimensions and the cut C_IJ = (R_Ī ∪ K_J | R_I ∪ K_J̄).

- **Hypothesis:** unitarity, or more generally flatness of J(Φ_J), which holds iff the complementary output marginal is flat.
- **Failure mode:** for general channels with environments, J is not flat and the identity fails.

**Monotonicity in sets.**

| Change | Effect | Why |
|---|---|---|
| Enlarge J | influence does not increase, α ∈ [0,2] | Petz data processing |
| Enlarge I | influence does not decrease, all α ≤ 2 | Proof: purification plus Uhlmann majorisation of unitary mixtures |

Numerical minimum gaps for enlarging I are ≥ 0 at α ∈ {0, 0.5, 1, 1.5, 2}; equality is possible at α = 2.
