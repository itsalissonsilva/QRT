# WP7B — Information flow and operational locality

28 November 2026. Manuscript §3–§4 ([sections](../../../manuscripts/foundations/sections/)). Code: [research-history/experiments/07-continuum](../07-continuum/README.md).

## B1. Construction and generalisations

The output window is 𝒲_I = W_T\*(B(H_{Q_I}) ⊗ 1)W_T (Definition 3.1). It generalises to the following process types (Remark 3.2; Appendix A):

| Process | Window | Status |
|---|---|---|
| Unitary network or collision model | von Neumann algebra ≅ B(H_{Q_I}) | Theorem 3.4 [P] |
| Channel with fixed probe inputs | Operator system Φ\*(B(H_R)); generally not an algebra | Proposition 3.5 [P,N]: dimension 4, generates M₄ (dimension 16) |
| Stinespring environment | Same operator system for every dilation | Proposition 3.5(b) [P] |
| Instrument (classical record) | Abelian window W\*(D ⊗ 1)W | Remark 3.2(b) |
| Comb or process tensor | Tooth-by-tooth windows; realisation-independent for emitted registers | Appendix A [P] |
| *-endomorphism | Nested ranges αⁿ(M); tail not cyclic | Appendix A [P] |
| Restricted readout | Operator system; an algebra iff the readout family is | Theorem 3.4(ix) [P] |

## B2. Structural theorem: mapping to the ten requested properties

| Brief item | Manuscript result | Hypotheses |
|---|---|---|
| 1. Consistent family | Theorem 3.4(i), (vi) | Unitary dilation; full retention |
| 2. Inclusion | (ii) | Same |
| 3. Intersection and composition | (iii), (iv); Proposition 3.5 for operator systems | Exact intersections hold for full tensor-factor windows; restricted effects give operator systems (intersections are then of subspaces only) |
| 4. Commutativity | (v), with relative commutant 𝒲_I′ ∩ 𝒲_{I∪J} = 𝒲_{J∖I} | Disjoint windows |
| 5. Nontrivial transmission | Amplitudes a_j = −i sin θ cos^{j−1} θ; memory channel is not entanglement breaking (partial-transpose eigenvalue −η/2) | Vacuum probes |
| 6. Operational causal relations | Theorem 3.7, Proposition 3.9 | Complete intervention class |
| 7. Representation invariance | (vii) | Global unitary relabelling |
| 8. Correlated states | (x): a preserving expectation exists iff the output is a product; finite windows are never commonly standard | Faithful state |
| 9. Consistency under extension | (vi) | Causal ordering (Q6) |
| 10. Controlled coarse-graining | Amplitude-damping limit with θ = √(γh) (errors 2.04e-3 → 2.54e-4) and restricted access | Supplied clock and probe stream |

All numerical checks were reproduced by independent code ([output_windows.json](../07-continuum/results/output_windows.json)):

- product-state defects 0.351308, 0.452789, 0.505799;
- intersection dimension 4 and join dimension 64;
- history consistency to 2.8e-16.

## B3. Operational influence relation

The relation is specified as follows:

- **Intervention class.** All channels on port i ⊗ any finite ancilla.
- **Preparations.** All background states, including entangled ones.
- **Resources.** None by default; restricted classes are allowed but must be declared.
- **Norm.** S_{j←i} = sup |Δ⟨O⟩| over ‖O‖ ≤ 1 (expectation-value form); a trace-distance form is equivalent up to a factor.
- **Ancillas.** Explicitly included.
- **Direct versus mediated.** Direct influence is the gate-level relation. Mediated influence is the composite; it is contained in the transitive closure of direct influence and can be strictly smaller (circuit followed by its inverse).

Results:

- **Theorem 3.7 [P; cf. Beckman et al., Schumacher–Westmoreland, Lorenz–Barrett].** No influence ⇔ the window of j commutes with input algebra i. Product pure backgrounds and unitary interventions suffice to detect influence.
- **Proposition 3.8 [P,N].** The maximally mixed background misses CNOT influence in both directions (χ = 2/3, while the mixed-background signal is about 1e-16). Random product backgrounds reveal it (≈ 0.85).
- **Proposition 3.9 [P].** For qubit ports, κ ≤ S ≤ (9/2)κ, and κ²/(24d) ≤ χ ≤ (3/8)κ². So χ is faithful, but its comparison with S depends on the dimension.
- **Order properties [P].** Influence is not reflexive, symmetric or transitive in general (cyclic-shift example). A causal order needs step indexing and closure.

## B4. Interface selection

### Bounded comparison of the eight listed principles

**General result (Theorem 4.1 [P]).** *Any* principle defined only from (ω, U) and covariant under isomorphisms returns either a G-invariant interface or a union of G-orbits, where G ⊇ {f(U)}. For nondegenerate U, no nontrivial tensor-product structure is G-invariant (proof via Lemma A.1, torus-invariant subspaces). This applies uniformly to the principles below whenever they are built only from global data.

| Principle | Built from global data alone? | Outcome |
|---|---|---|
| Information-flow structure (influence sparsity) | Yes, for one dynamics | Tested numerically: fails for m = 1, 2; physical interfaces are the best minimum found for m ≥ 3 |
| Dynamical autonomy / einselection | Yes, if built from (ω, U) | Covered by Theorem 4.1; WP5 pointer algebras needed supplied noise structure |
| Minimal description (spectrum, binary encoding) | Yes | Fails: approximate one-local encodings exist (m = 1 numerics; WP4) |
| Quantum recoverability | Needs a code or channel, i.e. interface data | Not a selector without ℐ |
| Approximate preparation independence | Needs preparations, i.e. interface data | Breaks the gauge only by supplying interfaces |
| Resource-bounded controllability | Needs a control set, i.e. interface data | Same |
| Detector and intervention selection | Supplies interfaces | Consistent with Q3 |
| RG stability | Not tested (stopping rules) | Open |

### Numerical study

Code: [interface_selection.py](../07-continuum/interface_selection.py); data: [interface_selection.json](../07-continuum/results/interface_selection.json).

**Setup.**

- n = 4 qubits; brickwork dynamics.
- Hidden by a global Haar unitary.
- Score Σ √(χ + s²) with s = 0.02, declared in advance.
- Riemannian gradient descent with an analytic gradient (checked to 1e-9).
- Validation: held-out dynamics U5, held-out time U1², robustness, covariance.
- Controls: spectrum-matched, Haar, and a Haar family.

**Results.**

| m | Physical score | Near-physical minimum (distance) | Best random | Held-out χ: near / random | Physical wins? |
|---|---|---|---|---|---|
| 1 | 6.12 | 1.12 (0.998) | 0.90 | 8.80 / 8.87–9.03 | no |
| 2 | 12.79 | 12.36 (0.804) | 11.67 | 6.41 / 8.89–9.11 | no |
| 3 | 19.74 | 19.71 (0.021) | 21.80 | 4.62 / 8.82–9.17 | yes |
| 4 | 26.44 | 26.42 (0.018) | 31.83 | 4.62 / 8.98–9.17 | yes |

- Controls: spectrum-matched 1.66; Haar 1.59; Haar family (m = 3) 21.46.
- Gauge demonstration: W = f(U1) leaves the U1 influence matrix unchanged (4e-16), but the held-out total χ rises from 4.62 to 9.02.
- Robustness: under ε = 1e-3 the interface moves by 3.2e-3 and the held-out prediction is unchanged.
- Covariance: hidden and unhidden data agree to 2e-16.

### Closure

We take the acceptable partial closure:

- the **explicit interface axiom Q3**;
- **an insufficiency theorem** for the weaker data (Theorem 4.1, plus the numerical failure of approximate selectors for m ≤ 2);
- **conditional identifiability** for families (Conjecture 4.2: global minimum for m ≥ 3).

Finding the global minimum remains a separate search problem: no random start found it. Exact-zero criteria are not robust to perturbations, so robust selection needs families.

No step optimises for geometry. The score has an independent operational meaning: total averaged influence, i.e. the cost of information leakage across ports.

## B5. Physical models

- Collision model (windows, transmission, scaling limit).
- Hybrid record/transmission model (classical label copied redundantly; quantum channel not entanglement breaking; conditional decoding) — analytic statements in §5.5 of the manuscript, with numerics in the archived WP6 package.
- Dirac walk ports (adjacency recovered from transition weights, which are sums of squares).
