# WPM-H — Universality, limitations and physical realizations

28 November 2026. **Result (≈5%).**
- **Three universality claims are separated.** The first two are achieved in the conditional sense. The third, *universality of physical emergence*, is **not** claimed.
- **A second rigorous realization is identified.** The U(1)-current / chiral-boson net and its 1+1 product (H.2) satisfy the chiral equivalence theorem's hypotheses. They are bosonic, ordinary-local and gauge-free, so they are fundamentally different from WP14's fermionic shift.
- **H.1 gives the model-independent origin of WP14's checkerboard rule.**
- **WP14's model-specific artifacts are separated from general conclusions.**

## H1. Three levels of universality

| Claim | Meaning | Status |
|---|---|---|
| Universality of mathematical formulation | Theory defined without a microscopic ontology | **Achieved**: \(\mathfrak Q,\mathfrak O\) (A); all theorems are stated for nets and processes, not lattices |
| Universality of conditional reconstruction | Every system satisfying a hypothesis list admits the reconstruction | **Achieved for the stated lists**: Theorem 1 (E0); E.2 (chiral); E.3 (1+1 wedges/diamonds); D.11 (gauge); F.2 (flat spectral compatibility); G.2–G.3. The 3+1 list (E.4) contains a hypothesis (modular covariance) that is not known to follow from the others |
| Universality of physical emergence | A broad physical class *dynamically develops* the hypotheses | **Not achieved and not claimed.** No theorem shows that generic relational dynamics produce a continuum phase, positive-energy homogeneity, interval completeness or covariant price selection |

## H2. Realizations

Legend: ✓ verified (cited or proved), ◐ partial or conditional, ✗ fails, ? unverified.

| Testbed | Op. order (B.3) | Regional algebras (C) | Standard hsm (D.1) | Bounded loc. (D4) | Gauge/(N-gen) | Interval completeness (E5) | Geometric diamond flow | Spectral resources (F) |
|---|---|---|---|---|---|---|---|---|
| WP14 fermionic shift (scaling limit) | ✓ | ✓ | ✓ (limit) | ✓ | ✓ (D.14, flagged \(L^*\)) | ✓ | ✓ (1+1) | ◐ line only |
| U(1)-current / chiral boson, \(\mathcal A_j\otimes\mathcal A_j\) (H.2) | ✓ (H.1) | ✓ | ✓ | ✓ | n/a | ✓ (D.13a + GLW L1.3) | ✓ | ? |
| Interacting chiral conformal nets (loop groups, Virasoro; strongly additive ones) | ✓ (H.1, given operational reading) | ✓ | ✓ (BGL93) | ✓ | depends on \(G\) | ✓ iff strongly additive | ✓ | ? |
| Bosonic Gaussian, massive free fields | ✓ | ✓ | ✓ wedges | ✓ | (D.12 if charged) | ✓ | ✗ bounded (Saffary) | ? |
| General AQFT (3+1) | ◐ | ✓ | ✓ wedges | ◐ | DHR (✓ in ≥2+1) | ◐ | conformal only | ? |
| Quantum spin systems (finite range) | ◐ (Lieb–Robinson approximate cones) | ✓ | ✗ finite (D.4); scaling limits unverified except free-fermion chains | ? | ? | ? | ? | ◐ |
| Spin networks / GFT | ◐ (combinatorial) | ◐ | ✗ finite | ? | ◐ (SU(2) constraints ≠ spacetime) | ? | ? | ◐ (WP12C/D) |
| Quantum causal histories / causal sets | ✓ order | ◐ (finite algebras on vertices) | ✗ (D.4) | ✗ | ? | ? | ? | ? |
| Dynamically generated tensor networks (MERA-like) | ◐ | ◐ | ✗ finite | ? | ? | ? | ? | ✓ resource-native (ranks) |
| Quantum graphity | ◐ (emergent graph) | ◐ | ✗ finite | ? | ? | ? | ? | ? |

**Proposition H.1 (model-independent origin of the checkerboard rule).** In every 1+1 tensor product of nontrivial chiral nets:
- direct operational influence occurs exactly along light-ray bands, so diamonds around timelike-separated points commute (Huygens, C.5);
- relayed reachability gives exactly the causal order \(\{\Delta u\ge0,\Delta v\ge0\}\) (code check C7).

WP14's rule "\(\Delta t\ge|\Delta j|\)" is the lattice form of this. Its parity condition is a lattice artifact.

**Theorem H.2 (second realization).** The U(1)-current net satisfies E.2's hypotheses:
- positive energy, Reeh–Schlieder and Möbius covariance are standard (\(L^*\));
- strong additivity follows from Lemma D.13a;
- half-line duality follows from GLW Lemma 1.3.

Its 1+1 product satisfies E.3 and G.2. It differs from WP14 in every model-specific respect:
- bosonic;
- no grading;
- no gauge reduction;
- no lattice and no checkerboard;
- no supplied half-band polarization (its vacuum is the unique positive-energy invariant state of the standard pair);
- no Bell-source tariff.

The operational layer is the general one (local unitaries from \(\mathcal A(O)\), a time-translation grading, B.3). What it does **not** have is a constructed spectral resource structure, so F.2's hypotheses are unverified for it.

**Not required:** no testbed is required to realize everything. The table records what is verified.

## H3. Model-specific artifacts of WP14

| WP14 feature | General replacement in WP-M | Status in the axioms |
|---|---|---|
| Checkerboard parity | Relayed light-ray influence (H.1) | Not an axiom; lattice artifact |
| Free-fermion Gaussianity | Strong-resolvent convergence of actual \(\log\Delta\) (D6) | Not an axiom; Gaussianity only simplifies the convergence proof |
| Independent chiral factorization | E.3 (no factorization at wedge level); conformal covariance for bounded flows | Not an axiom; needed only for geometric bounded flows in 1+1 |
| Supplied half-band polarization | Spectrum condition (E3) + Reeh–Schlieder (E4); vacuum selection remains a physical input | The general content is positivity of energy |
| Fixed lattice incidence | Operational order from interventions (B.3) | Not an axiom |
| Special Bell-source tariffs | Covariant price selection (F-c) | General content: covariance under the reconstructed symmetry |
| Uniform propagation speeds | Operational homogeneity (E2) | General content: unitary implementation of order translations |
| Collective regional access | Declared access + gauge reduction (D5) | General content: the access convention and \(G\) are data; (N-gen) decides the observable formulation |

## H4. Answer

WP14 is a special case of E.2/E.3/D.11 with its specific inputs. The general theorems apply verbatim to the U(1)-current net (H.2), to every strongly additive chiral conformal net (with an operational reading), and at wedge level to massive free fields. **The evidence for substrate independence is mathematical, not dynamical:** it shows the same hypothesis list is met by inequivalent nets, not that generic relational dynamics produce it.
