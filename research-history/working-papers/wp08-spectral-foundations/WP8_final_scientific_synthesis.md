# WP8 — Final scientific synthesis

28 November 2026.

**New manuscript:** [Spectral_Foundations_of_Quantum_Relational_Theory.pdf](paper/Spectral_Foundations_of_Quantum_Relational_Theory.pdf) (16 pages, 13 of main text). Its title is *Operational Locality and the Asymptotic Spectrum of Quantum Processes*; we chose it over the working title because no emergent-spacetime claim is substantiated.

**Archive:** the WP7 manuscript is now an internal research document ([note](../../../manuscripts/foundations/ARCHIVED_WP7.md)).

**Status:** nothing has been submitted, and no journal has been contacted.

## What has been established

Operational influence between interfaces of a quantum process has an intrinsic spectral characterisation:

1. **The erasure dichotomy.** The pair (J(Φ_j), J(Φ_j ∘ D_i)) is the relational object.
2. **Its sandwiched Rényi spectral points.** These form a faithful, bounded, additive and data-processing-monotone influence family with Stein and strong-converse meanings.
3. **The quadratic response.** At the maximally noisy point it **equals** the WP7 averaged-commutator measure (3χ for qubits), for every channel and dimension. A physically realisable noisy experiment gives exact finite-noise bounds.
4. **The extremal point.** It **certifies quantum transmission** where the quadratic measure cannot.
5. **The preparation link.** For unitaries, the same response is the second Schmidt moment of the pure Choi tensor across a directed cut. The process's own Jensen–Vrana spectrum, including Strassen's flattening-rank face, therefore **bounds its influence**.
6. **Interfaces.** Independent control algebras select interfaces uniquely as the finest zero-leakage decomposition.
7. **Propagation geometry.** Spectral-influence arrival times recover dimension and characteristic cones in calibrated circuits, and assign no dimension to all-to-all controls.
8. **The Euclidean mean-width price.** It is the Crofton lower bound of any physical wiring cost.

## Answers to Q1–Q12

**Q1. Mathematical object representing a quantum relation.** The erasure dichotomy of an interface pair of a process with declared (or control-derived) interfaces. Channels, state–process pairs, process pairs, accessible operator systems and conversion tasks are representations of it.

**Q2. Can influence be characterised by spectral evaluations?** Yes. Every member of the sandwiched family, α ≥ ½, vanishes iff there is no influence (Prop. 2.2, Prop. 3.1). The members are spectral points of the PVW dichotomy semiring evaluated on erasure dichotomies, not universal spectral points of the category of channels.

**Q3. Is g_{σ0}(ΔJ, ΔJ) = 3χ correct?** Yes. It was verified independently in all conventions, and it holds for general channels and dimensions in the form of eq. (3.4).

**Q4. Beyond the maximally mixed perturbative regime?** Yes:

- exactly at every ε, as Q̃_2 = 1 + ε² g_{σε}, with two-sided bounds;
- at second order for all α (coefficient α/2);
- non-perturbatively, through the certificate and the JV bounds.

**Q5. Information beyond ordinary distinguishability?**

- The comparator is universal within factor 2 for diamond-norm signalling.
- I_∞ certifies entanglement transmission.
- I_1 is the CMI / Stein exponent.
- The influence family is tied to preparation spectra (Cor. 4.2).

**Q6. Relation between process-influence spectra and pure-preparation spectra.**

- Exact at second order: χ_gen = e_j² − (d e_j/d_i) Σ λ_k(C_ij)².
- An inequality for every JV point α ∈ [0,1).

**Q7. Is Strassen's spectrum recovered as a restricted representation?** Partly. Choi tensors of unitary processes, grouped along the cuts C_ij, carry Strassen points (flattening ranks), and these bound influence; minimal rank forces no influence. The tensor spectrum is the probability-forgetting face of the preparation representation of the same process. It is not a representation of the intervention sector.

**Q8. Can interfaces be selected?** Yes, from independently specified control algebras (Thm 5.1). Selection is unique and covariant, and has a spectral zero-leakage characterisation. It is impossible from a single nondegenerate dynamics (Lemma A.1). Generic or interaction-closed controls give coarser or trivial interfaces.

**Q9. Can spectral relations reconstruct causal or spatial geometry?**

- In calibration models: adjacency, growth dimension, cone speeds per species and approximate isotropy.
- There is a rigorous light-cone lower bound on arrival times.
- Correct negative result for all-to-all controls.
- Not proper time, and no common cone across species.
- No background-independent geometry.

**Q10. Does the mean-width law arise naturally?**

- It arises as the asymptotic spectral price, which is the Crofton lower bound of wiring cost.
- Physically wired distribution obeys the **Steiner law**: 1.732 against 1.5 for the triangle, 2.439 against 1.8245 for the tetrahedron.
- The richer framework thus predicts a different, network-dependent geometric law for physical distribution. Mean width characterises the asymptotic spectral sector.

**Q11. Which gravitational aspects connect?** None at present. No map from processes to (K, l_e, P_σ) was obtained, so the Regge and V₂ identities and any spectral action remain disconnected. The induced-gravity benchmark is a consistency benchmark only.

**Q12. What new result justifies publication?** The spectral characterisation of operational influence via erasure dichotomies. It consists of the exact bridge to commutator propagation (all channels), the noisy realisation, the quantum-transmission certificate, and the directed-cut preparation identity with JV/Strassen bounds. It is complemented by the control-algebra interface theorem and the Crofton analysis of Euclidean prices. Each component is modest; the connection is the contribution (WP8 novelty audit §2).

## Decision gates

| Gate | Outcome |
|---|---|
| 1. Mathematical bridge | **Passed.** Exact identity plus generalisations |
| 2. Structural unification | **Passed in the weaker form.** One process, two rigorously related spectral representations; no single semiring |
| 3. Physical content | **Passed narrowly.** Quantum certificate, preparation cost of influence, unique interfaces from controls, Steiner-versus-mean-width law |
| 4. Publication | An identifiable, coherent result exists. The manuscript is built around it and is ready for the researcher's review. The novelty risks are listed in the audit |

## Remaining problems (precise)

1. A resource category with coherent and classical alternatives containing both spectral representations.
2. Interface selection with approximately independent controls, and in quasifree field theory.
3. Compatible multipartite prices for wired distribution, and whether a spectral point realises the Steiner law.
