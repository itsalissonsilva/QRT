# WP-M minimal-assumption ledger

Every hypothesis used by a WP-M theorem, with its status and why it cannot be omitted. A *violating example* shows what fails without it.

Status codes:
- **S**: supplied structure;
- **H**: physical hypothesis;
- **P**: property checkable in a model;
- **D**: derived in WP-M from other entries;
- **O**: open implication.

## Operational layer

| Label | Hypothesis | Used in | Status | Why it cannot be omitted (violating example) |
|---|---|---|---|---|
| O1 | Grading of events (arrow of time, acyclicity) | B.3, E0 | S | Without it, relayed reachability need not be antisymmetric; correlations alone give no order (control 1) |
| O2 | Interfaces / tensor structure / regions | A, C.1 | S | \((\mathcal A,\omega,H)\) does not determine subsystems (A.1) |
| O3 | Declared intervention class \(\mathfrak G\) | B.1–B.2 | S | The influence relation changes with \(\mathfrak G\): local number \(n_i\) under neutral versus charged interventions (B.2) |
| O4 | Relay condition (R) | B.3(ii) | P | CNOT–CNOT cancellation: witnessed links without realizable end-to-end influence (B.3(iii)) |
| O5 | Continuum operational phase (order ≅ continuum, manifoldlike) | E.2–E.4, G.1 | H | Locally finite orders are never manifolds (B.6) |
| O6 | Operational homogeneity: unitary \(T\) implementing order translations, \(T\Omega=\Omega\) | E.2, E.3 | H | No translation group means no Borchers relations; modular data alone give only \(\Delta^{it}\) |
| O7 | Spectrum condition (positive generator) | E.2(E3), E.3 | H | \(T'=TV\) with internal \(V\): non-positive, breaks Borchers' relation, hsm can fail (D.2) |
| O8 | Reeh–Schlieder for bounded regions | E.2(E4), D.11 | P (follows from O7 + additivity in AQFT) | The spectator inclusion D.7 keeps hsm and loses cyclic relative commutants |
| O9 | Interval completeness: anchor duality + strong additivity | E.2(E5), E.3 | P | Non-strongly-additive Möbius nets: \(\mathcal A_{\rm op}\subsetneq\mathcal A_{\rm mod}=\widehat{\mathcal A}\) (GLW §1, KLM) |
| O10 | Gauge data \((G,\Gamma,\) access\()\), \(\gamma\in G\) central | D5 | S | Without \(\gamma\in G\), fixed points contain odd elements and are not local |
| O11 | Twisted (or ordinary) duality of the field net for anchors and diamonds | D.10–D.14 | P (CAR: Baumgärtel–Jurke–Lledó) | Without duality, anchor commutants are not anchor-complement algebras |
| O12 | (N-gen) / transporter condition (T) | D.11, D.11′, D.13 | P | Massive split 1+1: strict failure (D.12, Müger) |
| O13 | Operational 3+1 wedge incidence | E.4 | H | Not derivable from locally finite orders (B.6); BDFS assumes it outright |
| O14 | Modular covariance (BW-type) in 3+1 | E.4 | **O** | BGL93 projection net; Morinelli massive counterexamples |
| O15 | Nontrivial bounded intersections | E.4, D4 | P | D.7 (non-cyclic); Lechner–Scotford (trivial) |

## Modular layer

| Label | Hypothesis | Used in | Status | Violating example |
|---|---|---|---|---|
| M1 | Common cyclic separating vector for anchors | D.1 | P | Finite dimensions: impossible for proper inclusions (D.4) |
| M2 | Half-sided modular inclusion | D.1, E.2 | **D** from O6+O7 (Borchers), else P | Thermal states: modular groups are not dilations (control 9) |
| M3 | Standardness (cyclic \(N'\cap M\)) | GLW, E.2 | **D** from O8, else P | D.7 |
| M4 | Strong-resolvent convergence of actual \(\log\Delta_a\) (scaling limits) | D6 | P | Endpoint atoms (D.15) |
| M5 | Localization proved in the limit (no limit/intersection interchange) | D6, WP14 | Methodological requirement | WP15B §B6 intersection jump |

## Spectral layer

| Label | Hypothesis | Used in | Status | Violating example |
|---|---|---|---|---|
| S1 | Resource semiring and parties (e.g. split type I factors) | F | S | Type III local algebras have no finite tensor factors |
| S2 | Price selection \(\nu\) from physical costs | F | S | Different tariffs, same process (control 20) |
| S3 | Covariance of \(\nu\) under reconstructed symmetries (F-b, F-c) | F.2 | H | Nonlinear tariff \(\varphi\) (code check C6) |
| S4 | Route additivity: spectral distance is a length metric (F-d) | F.2 | H/P | Snowflake \(\sqrt{|x-y|}\): invariant and embeddable, but not length (C6) |
| S5 | Euclidean flat embeds in the compatible spectral space | F.2 (multipartite prices) | H | Without it, multipartite prices are not forced (WP-S2C) |

## Geometric layer

| Label | Hypothesis | Used in | Status | Violating example |
|---|---|---|---|---|
| G1 | Time separation \(\tau\) up to scale, or conformal time reflection | G.1 (central slice) | S/H | Non-constant conformal factors move the equal-\(\tau\) surface |
| G2 | Conformal covariance | G.2 (bounded flows) | **D** in chiral case (E.2), H in \(n{+}1\) | Massive double cones (Saffary) |
| G3 | Flat reference, \(n\ge2\) | G.3 | H | Curved cylinder; \(n=1\) gives \(DR^*\equiv0\) |

## Gravitational interface (owned by WP15)

| Label | Hypothesis | Status |
|---|---|---|
| W1 | Generalized-entropy stationarity at fixed volume on a coupled domain | H (WP15 Postulate EE) |
| W2 | Universal \(\eta\) | H |
| W3 | Stress tensor and total first variation (G.8) | H |
| W4 | Common \(n\ge2\) realization of S2–S7 | Open |

## Minimality remarks

Three items are **derived** rather than assumed when O6–O8 hold:
- **M2 and M3:** hsm (via Borchers) and standardness (via Reeh–Schlieder).
- **G2 in the chiral case:** Möbius covariance (via GLW).

This is the main economy of the operational formulation.

**O9 and O12 are the irreducible "completeness" hypotheses.** They are exactly the places where known counterexamples live.

**O14 is the only hypothesis that is a genuinely open implication** rather than a property or a physical input.
