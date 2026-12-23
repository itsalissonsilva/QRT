# WP-S2A — Strassen obstructions and surviving directions

28 November 2026. This package uses **L** for an imported literature theorem, **P** for a proof supplied here without a historical novelty claim, **N** for a reproducible finite calculation, **A** for an additional physical assumption, and **O** for an unresolved question. The sources and their verification scope are recorded in [the literature ledger](LITERATURE_VERIFICATION.md). Earlier work packages are preserved.

## A1. Objects, operations, and the exact duality

Fix a field K and a finite labelled party set V, |V|≥2. Let S_V be the commutative semiring of finite tensors over K modulo mutual local linear restriction. We write U≤T when local linear maps take T to U. Addition is the simultaneous block direct sum at **every party in V**. Multiplication is the tensor product, grouping corresponding parties. The unit is the nonzero product tensor, and the integer n is the full-party diagonal Δ_V(n). A nonzero scalar is equivalent to the unit. Zero remains separate.

Use the following sufficient Strassen hypotheses: the preorder respects both operations; the natural numbers have their ordinary order; 0≤a; and, for nonzero a,b, some natural r satisfies a≤rb. These hold here because 1≤T≤R(T) and flattening rank separates integers. The asymptotic order is

\[
 U\lesssim T\iff U^{\otimes n}\leq \langle 2\rangle^{\otimes o(n)}\otimes T^{\otimes n}.
\]

**L.** It is equivalent to F(U)≤F(T) for every normalized monotone homomorphism F:S_V→R≥0. Asymptotic rank is max_F F(T). Identifying min_F F(T) with ordinary asymptotic subrank needs the gap hypothesis in an abstract semiring; the tensor instance has the required property. The currency overhead is not a trace-distance tolerance. See [Wigderson–Zuiddam, §§2–4](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf).

Six different objects must remain separate:

| Object | What it determines | What it does not determine |
|---|---|---|
| A point F | One consistent resource price | All conversion rates or a physical distance |
| Evaluation profile T↦(F↦F(T)) | The complete asymptotic preorder | Microscopic operational equivalence |
| The compact space Δ(S_V) | Possible simultaneous prices | A selected state, length scale, or dynamics |
| Restriction to a fixed-party subsemiring | Prices of a declared resource sector | Automatic extension of arbitrary generator assignments |
| Compatible families across party sets | Consistent placed-tensor prices with normalization | A sheaf without a gluing proof |
| Extremal evaluations | Task-dependent optimal bounds | A unique physical spectral point |

The evaluation profile together with an operationally defined feasible fiber is the least arbitrary candidate relational object. A single selected point requires additional information.

## A2. Obstruction ledger

| Earlier result | Exact hypotheses and conclusion | Interpretation excluded | Surviving alternative / diagnosis |
|---|---|---|---|
| Amplitude blindness | Arbitrary invertible local linear maps reversible; F is a restriction monotone. F is constant on their orbits | Extracting Schmidt weights, success probabilities, energy or duration from that orbit alone | Probability-sensitive LOCC, budgets, selected interventions. Intrinsic to this preorder, not to all resource spectra |
| Analytic short-arc supremum | Connected real-analytic parameter interval, fixed finite tensor format, and Zariski-closed spectral sublevels. Every open subinterval has the same supremum as the whole trajectory | Continuous vanishing short-time costs identified with a nontrivial log F | Discrete histories, growing formats, changed order. Does **not** say pointwise constancy |
| CAT(0) | Wire distances of an ordinary compatible spectral system; its complete geodesic extension is CAT(0) | A global intrinsic positively curved/geodesically periodic physical space identified directly with these wires | Local simplex systems, quotients, algebras, auxiliary resource spaces. The physical identification is extra |
| Degree mismatch | P(λx)=λP(x), coefficients fixed independently of x and λ | A nonzero four-dimensional Regge functional as a fixed linear combination of these P | Graded targets, nonlinear reconstruction, mixed valuations; their composition and interpretation require proof |
| Network recipe mismatch | Cost is an infimum over recipes of priced local resources | Equating the recipe cost with one spectral dual point or forced mean width | A genuine compatible extension can differ from every cheapest-recipe interpretation |
| Geometric rank mean | At least two nonproportional positive cut-rank profiles | Exponentiating an averaged logarithmic rank and calling it additive | Extend only on generators, then use semiring addition; exact defect in C |
| Probability-sensitive minimal length | Unnormalized LOCC spectrum with exponent α, deterministic discarding, and EG-compatible scales | Arbitrarily small distinct wire distances with a fixed positive probability price κ | Discrete systems or κ→0 scaling; not a universal quantum minimum length |
| Normalized alternatives | Every nonzero object has normalization one, but addition is ordinary unweighted block sum | A normalized additive trace: 1=1+1 | Unnormalized resources or explicitly weighted flags |
| Unrestricted process order | Every deterministic superchannel, including target-specific bypass memory, is free | Nontrivial monotones of arbitrary channels in that order | Restricted free supermaps, enriched categories, declared preparation/test sectors |
| Modular scalar data | Only one scalar spectral measure of a relative modular operator is known | Recovering the operator, regional net, or modular automorphisms from those moments alone | Informationally complete probes and algebra inclusion data |
| Double-wall incidence | Only vertex sign patterns for two cuts retained | Determining whether their affine intersection meets the simplex | Values/offsets/normals or an independently reconstructed affine chart |
| Positive-norm gravity objection | The original unmatched energy-cutoff versus entropy comparison | **Withdrawn as a general no-go** by WP11's sign audit | Matched covariant action/replica calculation survives; dynamical constraints remain missing |

## A3. Two short proofs that fix the scope

**P A.1 — no class-only spectral selector recovers amplitudes.** Let q(T) be the mutual-restriction class. Any selection s(q(T)), even into probability measures over the entire spectrum, is the same for two representatives of that class. Every F has equal values on them. Thus any statistic formed solely from that selected measure and their spectral evaluations is equal. For 0<p<1, sqrt(p)|00〉+sqrt(1−p)|11〉 is locally invertibly equivalent to Bell. Its physical entropy varies. The missing input must include a norm/inner product and a probability-sensitive order, or actual preparation/intervention data; choosing a different F without those inputs cannot help. ∎

**P A.2 — supremum, not pointwise constancy.** A polynomial in the tensor coordinates that vanishes on an open real-analytic arc vanishes on the whole connected analytic trajectory. Their Zariski closures agree. The spectral sublevel closure property then equates their suprema. The analytic family |00〉+t|11〉 is an explicit negative control: flattening rank is one at t=0 and two at t≠0. Every open interval still has supremum two. No assertion about trajectories with changing format, disconnected parameter domains or nonanalytic controls follows. ∎

Keeping tensors unnormalized **without changing restriction** does not help: multiplication by any nonzero scalar is reversible. For exact catalysts C≠0, T⊗C≥U⊗C gives F(T)≥F(U) by cancellation. Catalysts therefore introduce no new pointwise inequalities in this spectrum. They can change finite conversion feasibility. Degenerations are already monotone for the tensor spectrum through interpolation/closure; vanishing physical approximation error requires a different continuity argument.

The LOCC alternative is substantive. [Jensen–Vrana, Theorem 4.1](https://arxiv.org/html/1807.05130) classify bipartite points as sums of powers of **unnormalized** Schmidt weights, α∈[0,1]. [Perry–Vrana–Werner, Theorem 4.4](https://arxiv.org/html/2004.10587) instead concern positive pairs under relative submajorization and sandwiched powers. Petz powers are not that classification. Neither theorem applies to unrestricted process wiring by renaming the objects.

## A4. CAT(0), quotients, and corrections to WP2

EG §2 and Theorem 4.3 concern the **site wire metric**, not the topology or curvature of Δ(S_V). Every four-site wire configuration obeys

\[
 d_{13}^2+d_{24}^2\le d_{12}^2+d_{23}^2+d_{34}^2+d_{41}^2.
\]

This is a useful necessary test even when the finite site set is not itself geodesic. It is not a sufficient extension criterion.

WP2's quotient route survives with qualifications. A lattice quotient of a Euclidean flat gives a flat torus with global geodesic/topological obstructions. A hyperbolic manifold is a quotient of hyperbolic space, **not of a Euclidean flat**; spectral realizability of the covering geometry needs its own premise. The Fubini–Study construction uses the unit sphere and its Riemannian quotient by phase. Minimizing ambient chord lengths over phase gives a related chordal metric, not literally the Fubini–Study geodesic distance. These metrics must not be substituted for each other.

Cheapest-lift shared-label valuations can retain Bargmann phase information, as WP2 computed, but are not proved spectral homomorphisms. The group action, sphere constraint, horizontal metric and phase transport are additional structures. Local curvature can therefore coexist with an auxiliary spectral flat without violating EG, but it has not been derived from compatibility alone.

## A5. What was genuinely left unresolved

The overly restrictive search was for equality with a cut average on **all tensors**. C replaces it by an extension problem on a genuine generated subsemiring. B separates entire bipartite spectral data from multipartite orbit data. E corrects the assumption that padding is a semiring inclusion and identifies exactly what must be glued. F examines derivations of spectral points rather than treating degree-one homogeneity as a universal prohibition. G tests the physical variation domain instead of equating two optimization formulas.

Gate 1 is passed as an audit. It does not validate all proofs in the 86-page EG preprint independently; results depending on that preprint retain that explicit external dependency.
