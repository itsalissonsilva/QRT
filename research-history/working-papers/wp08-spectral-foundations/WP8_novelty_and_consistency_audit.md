# WP8 — Novelty and consistency audit

28 November 2026.

## 1. Proof verification

| Result | Independent check |
|---|---|
| Prop. 2.2 (erasure criterion) | Re-derived. (a)⇒(d) uses spanning by unitaries and by product states |
| Prop. 3.1 (support, range) | D_i = d_i^{−2} Σ_b Ad V_b with V_1 = 1 gives the CP order. Identity attains 2 log d_i (numerically 2.000 bits for α = ½, 1, 2, ∞) |
| Prop. 3.2 (structure) | Transpose trick: K^T is CPTP iff K is unital. D_i K = K D_i (different port) and K D_i = D_i = D_i K (same port, K unital) re-derived. Numerical data processing and additivity agree to 1e-7 |
| **Thm 3.3 (bridge)** | All factors re-derived: Choi expansion; transpose convention (checked against the pure Choi vector to 3e-17); g_{σ0} = D‖X‖²; Σ_b ‖[M,V_b]‖² = 2d_i²‖M − E_iM‖². Error 9e-16 on random unitaries and channels, mixed dimensions included |
| Thm 3.4 (noisy realisation) | Q̃_2 formula exact; monotonicity of A ↦ Tr(XAXA) proved via Tr((B−A)X(A+B)X) ≥ 0; second-order coefficient α/2 confirmed numerically for α = 0.5, 1, 2, 5 (within 1% at ε = 0.01) |
| Prop. 3.5 (certificate) | Separable ⇒ J ≤ d_i J′ re-derived. χ = ‖T‖_F²/3 for qubit channels. The de Vicente bound applies to the Choi correlation matrix (signs only). 300 random EB channels: max I_∞ = 0.92 bit ≤ 1, max χ = 0.178 ≤ 1/3 |
| Prop. 3.6 (universal comparator) | Re-derived. Restricted to interventions on port i, because ancilla-extended interventions do not satisfy D_i ∘ C = D_i |
| Thm 4.1 (preparation identity) | Re-derived. Reduced Choi on R_ī K_j = (1/d) Σ (Tr_i M_a)^T ⊗ G_a. Error 1.8e-15 |
| Cor. 4.2 | Rényi monotonicity S_2 ≤ S_α (α < 2). Holds in all cases |
| Thm 5.1 and Lemmas A.1–A.4 | Weyl dimension inequality (x+y+c)c ≤ (x+c)(y+c) re-derived. Isotypic argument checked for reducible ρ_k. Numerics recover hidden factors to 1e-15 |
| Prop. 5.2 (Crofton) | Standard integral geometry. Equality argument: a.e. hyperplane meets T once ⇒ T is a segment. Numerical Steiner values verified analytically for the tetrahedron (2.4392) |

**Corrections made during the audit.**

- The regular-tetrahedron Steiner length was briefly expected to be ≈ 1.93. It was recomputed analytically as 2.4392.
- The amplitude-damping χ threshold was stated precisely: η < √2 − 1.
- The universality proposition was restricted to non-ancilla interventions.

## 2. Primary-literature comparison and novelty

| Ingredient | Closest antecedent | Status here |
|---|---|---|
| No-signalling ⇔ factorisation through Tr_i | Beckman–Gottesman–Nielsen–Preskill 2001; Eggeling–Schlingemann–Werner 2002 | Known; cited |
| Choi CMI = 0 ⇔ no causal influence | Allen–Barrett–Horsman–Lee–Spekkens 2017 | Known; I_1 = CMI is identified, not claimed |
| Averaged commutator / quantum Boolean influence | Montanaro–Osborne 2010 (influence via the depolarising derivative) | Known; χ is an averaged instance |
| OTOC ↔ Rényi-2 of Choi state | Hosur–Qi–Roberts–Yoshida 2016 | Known; Thm 4.1 specialises it to the directed cut C_ij |
| Bipartite OTOC = operator entanglement | Zanardi 2001; Styliaris–Anand–Zanardi 2021 | Known; bipartite corollary |
| Sandwiched Rényi as dichotomy spectral points | Perry–Vrana–Werner 2020; Mosonyi–Ogawa 2015 (strong converse) | Known; applied to erasure dichotomies |
| LOCC spectrum and tensor face | Jensen–Vrana 2020; Strassen; Christandl–Vrana–Zuiddam | Known; used for Cor. 4.2 |
| χ² metric | Temme et al. 2010; Petz 1996 | Known |
| Observable-induced TPS; Lie-algebraic subsystems | Zanardi 2001; Zanardi–Lidar–Lloyd 2004; Barnum–Knill–Ortiz–Somma–Viola 2004 | Known framework; Thm 5.1's uniqueness/zero-leakage characterisation appears not to be stated in this form |
| Crofton / mean width | Santaló; Schneider | Classical; its reading as the lower bound of wiring cost for EG prices is an observation |

**Novelty assessment (precise).** The elementary components are known. The supportable new contributions are:

1. The **erasure dichotomy** as the object placing operational influence inside the dichotomy spectrum. With it, the exact identification of its α = 2 tangent metric with the averaged commutator, for all channels and dimensions (Thm 3.3).
2. The **exact noisy realisation**, with two-sided finite-ε bounds and the α/2 universality of the second order (Thm 3.4).
3. The **max-divergence certificate** of quantum transmission (Prop. 3.5), demonstrated to exceed the quadratic measure.
4. The **directed-cut preparation identity** and the resulting Jensen–Vrana/Strassen **bounds on influence** (Thm 4.1, Cor. 4.2). These relate two established spectra of one process.
5. The **control-algebra interface theorem**, with zero-leakage uniqueness (Thm 5.1).
6. The **Crofton reading** of the Euclidean mean-width price (Prop. 5.2).

Each is modest individually. Together they are a coherent connection between previously separate constructions, which is the contribution claimed. No exhaustive priority search was possible. Specific risks of prior statements:

- items 1–2 in the quantum information-geometry or OTOC literature;
- item 5 in Lie-algebraic quantum-control literature.

## 3. Counterexamples and controls recorded

| Claim tested | Counterexample or control |
|---|---|
| Maximally mixed background test | Fails for CNOT (WP7, retained) |
| A quadratic measure can certify quantum transmission | Fails: amplitude damping at η < √2 − 1 |
| Generic controls select interfaces | Fail (su(d)); interactions merge factors |
| Statistical-metric geometry | Assigns geometry to all-to-all controls; influence balls do not (exponential growth) |
| Mean width is the physical cost | Fails: price < Steiner for every non-collinear configuration tested |
| Single-cut operator Schmidt rank resolves direction | Fails: bipartite influence is symmetric |

## 4. Unresolved objections

1. *"These are known pieces."* Partly valid. The response is the novelty table above; the claim is the connection, not the pieces.
2. *"Interfaces are moved into control data."* Valid. Theorem 5.1 derives tensor factorisation from independent controls, which are operational primitives, but it does not explain why controls are local.
3. *"No single semiring."* Valid. The result is two related representations.
4. *"Geometry only on calibration models."* Valid. No background-independent geometry is claimed.
5. *"Small systems in the Dirac test."* Valid. The cone support is exact, but many-body continuum scaling was not performed.

## 5. Manuscript acceptance tests (H6)

1. **Two sentences?** Yes: *Influence between interfaces of a quantum process is characterised by the asymptotic spectrum of its erasure dichotomy, whose quadratic response is exactly the averaged commutator of operator spreading and whose extremal point certifies quantum transmission. For unitaries the same response is a Schmidt moment of the Choi tensor across a directed cut, so the process's preparation spectra (Jensen–Vrana, Strassen) bound its influence.*
2. **Connects WP7 and WP-S?** Yes: Thm 3.3, Thm 3.4 and Thm 4.1.
3. **Beyond standard constructions?** Modestly yes: items 1–6 above.
4. **Operational interpretation?** Yes: Stein and strong-converse exponents, the noisy experiment, the certificate.
5. **Examples test the same framework?** Yes: every example evaluates the same influence family.
6. **Original spectral motivation connected?** Yes: JV/Strassen bounds (§4) and the EG mean-width analysis (§5.3).
7. **Every section necessary?** §6 is short and interpretive. The rest carry results.
8. **A skeptical physicist sees a solved problem?** Partially. The quantitative unification of influence measures with asymptotic spectra is solved; emergence of physical geometry is not claimed.
9. **Open problems stated without undermining?** Yes: three.
10. **Abstract accurate?** Yes. It was rechecked against the theorems.
