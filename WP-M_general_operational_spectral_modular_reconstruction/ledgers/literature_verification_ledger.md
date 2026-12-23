# WP-M literature-verification ledger

Verification date: 28 November 2026. Primary texts were fetched read-only (arXiv PDFs and one InspireHEP copy). They were converted to text locally with `pdftotext` in the session scratchpad, and the passages listed were read directly. "Inherited" means inspected in an earlier package (WP13/WP14/WP15/WP-S2) and not freshly re-read; that ledger is cited. **[L\*]** marks standard facts used without fresh primary inspection. No source was contacted. Search snippets are never used as theorem evidence.

Columns:
- **Geom?** — whether geometric data (spacetime, wedges, Poincaré representation) are already supplied;
- **Object** — physical observables / field algebras / standard subspaces;
- **QRT?** — whether QRT/WP-M establishes the hypotheses.

## Modular reconstruction

| Source | Passages actually checked | Exact statement used | Hypotheses | Geom? | Object | QRT? |
|---|---|---|---|---|---|---|
| Guido–Longo–Wiesbrock, *Extensions of conformal nets and superselection structures*, CMP 192 (1998), [arXiv:hep-th/9703129](https://arxiv.org/abs/hep-th/9703129) | §1: definitions of standard inclusion and ±hsm (p.5–6), Lemma 1.1, **Thm 1.2**, Lemma 1.3 (Haag duality on ℝ ⇔ strong additivity ⇔ relative-commutant identity), Cor 1.5, Remark, **Cor 1.7, 1.8, 1.9** | Standard +hsm inclusions ↔ Borchers triples with cyclic relative commutant ↔ translation–dilation covariant Haag-dual nets on ℝ with BW ↔ strongly additive local conformal nets on \(S^1\) (Cor 1.9); unique strongly additive net with \(M=\mathcal A(0,\infty),N=\mathcal A(1,\infty)\) (Cor 1.7); standard hsm ⇒ direct integral of III\(_1\) or trivial (Cor 1.8) | Common cyclic separating \(\Omega\); hsm; standardness | No | vN algebras; also standard subspaces (§2) | Standardness is derived from Reeh–Schlieder (E.2); hsm from Borchers (D.2) |
| Araki–Zsidó, RMP 17 (2005), [arXiv:math/0412061](https://arxiv.org/abs/math/0412061) | Inherited (WP13): Thm 2.1 complete statement, domains, closure, \(t\le0\) sign, \(J_NJ_M=U(2)\) | D.1 | Common cyclic separating vector, hsm | No | vN algebras | Exact hsm only in infinite dimensions (D.4) |
| Wiesbrock, CMP 157 (1993) and CMP 158 (1993) | Inherited (WP13): author excerpts; CMP 158 §§1–3 | Historical HSMI and conformal reconstruction | — | No | vN algebras | Credited; AZ/GLW used for statements |
| Borchers, Ann. IHP 63 (1995) 331–382 | Inherited (WP13): Thm 4.1, §6 two-translation compatibility | Positive half-sided translations ⇒ modular commutation relations; extra compatibility for two null translations | Positive generator, \(U\Omega=\Omega\), half-sided endomorphism | A translation group (abstract) | vN algebras | Requires O6+O7 |
| Borchers, CMP 143 (1992) | Not freshly read (Project Euclid access failed in WP13); its use is checked through BGL93 Lemma 2.1's proof, which applies "Borchers theorem [3]" to translations along \(x^0,x^1\) | 2D Borchers triple ⇒ boosts on translations | Same | Translations | vN algebras | Used in E.3 |
| Brunetti–Guido–Longo, *Modular structure and duality in conformal QFT*, CMP 156 (1993), [arXiv:funct-an/9302008](https://arxiv.org/abs/funct-an/9302008) | §2 intro and parity assumption; **Lemma 2.1** (with the Borchers step); **Cor 2.2**; **Thm 2.3**; §3 assumptions (a) geometric wedge modular action, (b) distal split; Thm 3.1; Lemma 3.2; **Thm 3.3**; the projection-net counterexample at the end of §3 | Conformal pre-cosheaf: essential duality, and \(\Delta_O^{it}=U_O(t)\) geometric for every region in \(\tilde K\) (Thm 2.3); Poincaré net with (a)+(b): BW (Thm 3.3); without split, the projection net carries a covariant representation violating BW | Conformal covariance; or (a)+(b) | **Yes** | Observable/field nets | Conformal covariance reconstructed in the chiral case (E.2) |
| Schroer–Wiesbrock, *Modular theory and geometry*, RMP 12 (2000), [arXiv:math-ph/9809003](https://arxiv.org/abs/math-ph/9809003) | Intro (higher-dimensional cases "with somewhat stronger assumptions" [Ka/Wi][Wi4]); Thm 1 (Guido/Wiesbrock BW criterion); §4 modular intersection consequences (43)–(47); **§5 Thm 3** (statement of Kähler–Wiesbrock: ten algebras \(M_{ij}\), \(M_{ij}'=M_{ji}\), modular intersections (56), symmetry relations (57)–(58), Lie-closure (59), conclusion (60) \(SL(2,\mathbb C)\); proof deferred to [Ka/Wi], then in preparation) | KW statement as reported; condition (a) "reflects the underlying wedge geometry" | Ten-algebra modular position + Lie closure | Formally no; geometry-encoding | vN algebras | Not established; no checklist applied |
| Kähler–Wiesbrock, JMP 42 (2001) 74–86 | Published text **not obtained** (no arXiv version; Springer/AIP access unavailable) | Statement only via Schroer–Wiesbrock §5 | — | — | — | — |
| Wiesbrock, *Modular intersections…*, CMP 193 (1998) 269–285 | **Not obtained** (Springer redirected to login); search-index abstract only: four algebras in modular position ⇒ 2+1 net | Abstract-level | — | — | — | — |
| Guido, *Modular theory for the von Neumann algebras of LQP*, [arXiv:0812.1511](https://arxiv.org/abs/0812.1511) | Thm 2.3 (Araki), Prop 2.4, Remark 2.5, Thm 2.6, **Thm 2.7** (\(K\mapsto R(K)\) is an isomorphism of complemented nets, Araki's lattice theorem); §4.1 not read verbatim | Second-quantization lattice isomorphism (used in D.13a) | Standard subspaces, Fock vacuum | No | Standard subspaces → vN algebras | Used for the current net |
| Buchholz–Dreyer–Florig–Summers, RMP 12 (2000), [arXiv:math-ph/9805026](https://arxiv.org/abs/math-ph/9805026) | Abstract CGMA definition (1.1) and the statement that it does not assume point transformations; Ch. III opening: "the starting point is a smooth manifold M and … some target space-time (M,g) has already been fixed"; Thm 5.1.2 inherited (WP13) | CGMA for a net indexed by wedges of a fixed spacetime ⇒ Poincaré from \(J\)'s; modular stability ⇒ future or past spectrum | Fixed spacetime and wedge index set | **Yes** | Observable nets | Not a derivation of geometry |
| Summers–White, *On deriving space-time from quantum observables and states*, CMP 237 (2003), [arXiv:hep-th/0304179](https://arxiv.org/abs/hep-th/0304179) | Intro (laboratory-indexed algebras; "conceptual point of principle"); §3 Standing Assumptions (i)–(iii); construction; **Thm 3.1, Thm 3.2, Cor 3.1**; §4 Conclusion (axioms imposed on the "auxiliary (and non-operational) object J"; order preservation open; need for a modular theory of nets) | Under standing assumptions + absolute-geometry axioms A.1–A.6 on \(J\): 3D Minkowski, \(\mathcal P_+\) representation, Haag-dual covariant wedge collection (Thm 3.1); locality if the bijection is order-preserving (Thm 3.2); modular stability ⇒ BW (Cor 3.1) | Group axioms on \(J\); order preservation | Index set: laboratories (no geometry); group axioms geometric in content | Observable algebras | Not established; closest precedent to WP-M |
| Brunetti–Guido–Longo, *Modular localization and Wigner particles*, RMP 14 (2002) | Inherited (WP14): intro, eq. (1.1), §2 setup | BW assignment from a Poincaré representation; double cones via intersections | Positive-energy Poincaré representation | **Yes** | Standard subspaces | Benchmark only |
| Mund, *The BW theorem for massive theories*, AHP 2 (2001), [arXiv:hep-th/0101227](https://arxiv.org/abs/hep-th/0101227) | Abstract; Introduction (counterexamples [10,11,32]: modular covariance does not follow without further input); §1 assumptions (twisted locality, Reeh–Schlieder, irreducibility, massive spectrum with isolated masses and no accidental degeneracy, asymptotic completeness, cone-localizable charges, \(d=4\)); modular covariance of observables ⇔ of fields (citing [22,27]) | BW/modular covariance under these hypotheses | As listed | **Yes** | Field nets with compact gauge group | Not available in QRT |
| Morinelli, AHP (2018), [arXiv:1703.06831](https://arxiv.org/abs/1703.06831) | Abstract; §1 definitions of BW (1) and modular covariance (2); remark that known counterexamples break Poincaré covariance; §5 heading "Massive counter-examples" | Modularity condition is sufficient; class of massive modular-covariant nets violating BW | Poincaré-covariant nets of standard subspaces | **Yes** | Standard subspaces | Control for E.4 |
| Saffary, LMP 77 (2006), [arXiv:math-ph/0601036](https://arxiv.org/abs/math-ph/0601036) (and thesis math-ph/0512046 abstract) | §3 "Modular groups with non local action": by Trebels' result, the massive modular group must act non-locally on \(\mathcal M_m(O)\) | Massive double-cone modular flow is not geometric | Free massive scalar | **Yes** | Field algebras | Control 16 |
| Müger, *Superselection structure of massive QFT in 1+1 dimensions*, RMP 10 (1998), [arXiv:hep-th/9705019](https://arxiv.org/abs/hep-th/9705019) | Intro (fixpoint nets of Haag-dual field nets fail duality in 1+1, true in \(\ge2+1\), analyzed under SPW); §6.1 dual net \(\mathcal A^d(O)=R(W_{LO})\cap R(W_{RO})\); fixpoint example (6.2)–(6.11) with disorder operators | 1+1 split ⇒ fixpoint net has only wedge duality; dual net obtained by adjoining wedge disorder operators | Haag duality, SPW, global gauge group | **Yes** | Field/observable nets | Agreement with D.12 |
| Doplicher–Roberts, CMP 131 (1990) | **Not obtained** (Project Euclid returned empty content) | Twisted field duality ↔ observable duality in \(\ge2+1\) **[L\*]**; Müger's intro states the \(\ge2+1\) fact | — | — | — | Credited; D.10 proved independently |
| Baumgärtel–Jurke–Lledó, *Twisted duality of the CAR-algebra*, JMP 43 (2002), [arXiv:math-ph/0204029](https://arxiv.org/abs/math-ph/0204029) | Abstract (complete proof of twisted duality \(\mathcal M(q)'=Z\mathcal M(q^\perp)Z^*\) in any Fock representation); §2.2 definitions of \(\mathcal M(q)\), twist \(Z\), Prop 2.6, Remarks 2.7–2.8 | Twisted duality for every closed \(\Gamma\)-invariant one-particle subspace | Fock representation (basis projection) | No | Field algebras | Verified for WP14's Hardy/Fock limit (D.14) |
| Carpi–Kawahigashi–Longo, AHP 9 (2008) | Inherited (WP14): §2.2 Thms 1, 2, 5 (Fermi nets: cyclicity, BW, twisted duality) | Möbius Fermi-net consequences | Möbius Fermi net axioms | No (circle) | Field nets | WP14 verified the hypotheses |
| Longo–Martinetti–Rehren, RMP 22 (2010) | Inherited (WP14): §3, §3.3 | Disjoint-interval modular flow with mixing; current vs neutral vs dual algebras | Free chiral fermion | — | Field/observable | Control 16 |
| Lechner–Scotford, CMP (2022), arXiv:2111.03172 | Inherited (WP13): definitions; standard/intermediate/singular inclusions; deformations with trivial relative commutant | Common-standard hsm inclusions can have trivial relative commutant | — | No | vN/standard subspaces | Control 13 |
| Casini–Huerta–Myers, JHEP (2011), arXiv:1102.0440 | Inherited (WP13): Eq. (2.20) | Ball modular Hamiltonian \(2\pi\int w\,T_{00}\) in CFT | CFT vacuum | **Yes** | Field theory | Interface S3 |
| Bisognano–Wichmann 1975/76; Hislop–Longo 1982 | Inherited (WP13/WP14 scans; Hislop–Longo abstract only) | Wedge BW; conformal double cones | Wightman fields; free massless field | **Yes** | Fields | Benchmarks |
| Kawahigashi–Longo–Müger, CMP 219 (2001), [arXiv:math/9903104](https://arxiv.org/abs/math/9903104) | §1 n-interval definitions, Haag duality on \(S^1\) automatic for conformal nets [4]; the statement "\(\mathcal A=\mathcal A^d\) iff strongly additive iff Haag duality on ℝ" (after Prop. 2) | Dual net; strong additivity criterion | Conformal nets | No | vN nets | Used in E.2 (without E5) |

## Causal reconstruction

| Source | Passages checked | Statement | Hypotheses | Geom? |
|---|---|---|---|---|
| Minguzzi, *Lorentzian causality theory*, Living Rev. Relativ. 22 (2019) 3 (InspireHEP-hosted PDF) | Def. 4.59; **Thm 4.60** (Hawking: strongly causal, \(C^r\), \(n\ge2\) spatial, \(I,J\)-preserving bijection ⇒ diffeomorphism); **Thm 4.61** (HKM 1976 Thm 5: homeomorphism preserving future null geodesics ⇒ conformal isometry); **Thms 4.62–4.63** (Malament 1977: isochronal-curve-preserving bijection ⇒ homeomorphism; distinguishing + chronological bijection ⇒ homeomorphism ⇒ smooth conformal isometry; distinction cannot be weakened, Fig. 15); **Thm 4.64** (Levichev: distinguishing + causal bijection ⇒ conformal isometry); Def. 4.72; **Thm 4.75** (strongly causal ⇔ Alexandrov topology = manifold topology ⇔ Alexandrov Hausdorff) | As stated | Both sides are spacetimes | **Yes** |
| Kunzinger–Sämann, *Lorentzian length spaces*, AGAG (2018), [arXiv:1711.08990](https://arxiv.org/abs/1711.08990) | HTML v4 §§1–2.5: Def. 2.1 causal space, Def. 2.4 Alexandrov/chronological topologies, **Def. 2.8** Lorentzian pre-length space (metric \(d\), lower-semicontinuous \(\tau\), reverse triangle inequality), Lemmas 2.10–2.12, Props 2.13–2.14; §2.3 remark on HKM; Def. 3.22 only via summary | Synthetic setting requires \(d\) and \(\tau\) | — | Metric data supplied |
| Casini, *The logic of causally closed spacetime subsets*, CQG 19 (2002), [arXiv:gr-qc/0205013](https://arxiv.org/abs/gr-qc/0205013) | Abstract only | Causally closed sets of a spacetime form a complete orthomodular atomic lattice | Spacetime | Yes |
| Surya, *The causal set approach*, Living Rev. (2019) | **Not read** (PDF exceeds fetch size limit) | Hauptvermutung status cited only as "conjecture", from general knowledge **[L\*]** | — | — |

## Operational and algebraic localization

| Source | Passages checked | Use |
|---|---|---|
| Fewster–Verch, *Quantum fields and local measurements*, CMP 378 (2020), [arXiv:1810.06512](https://arxiv.org/abs/1810.06512) | HTML v3, §§1–3.3 to Thm 3.4 (verbatim): coupling region \(K\), causal hull, in/out regions, scattering morphism, Thm 3.3 (induced observable localizable in any connected causally convex set containing \(K\)), non-selective measurements cannot influence causally disjoint regions, Thm 3.4. Causal factorization (3.34) via summary only | Admissible local operations in QFT have built-in no-signalling; motivates declared intervention classes (B.2) |
| Sorkin, *Impossible measurements on quantum fields* (1993), [arXiv:gr-qc/9302018](https://arxiv.org/abs/gr-qc/9302018) | Abstract only | Not every CP update on a local algebra is admissible; intervention classes must be declared |
| Takesaki, *Conditional expectations in von Neumann algebras*, JFA 9 (1972) | **Not obtained** (HTTP 403) | Takesaki's theorem **[L\*]**. WP-M's D.5 is proved without it |
| Zanardi–Lidar–Lloyd; Barrett–Lorenz–Oreshkov; Schumacher–Werner | Inherited (WP15/WP14) | Control-induced factorization; causal models; QCA precedent |

## Spectral sources (all inherited)

| Source | Inherited from | Use |
|---|---|---|
| Wigderson–Zuiddam, Bull. AMS (2026), Thm 4.16 (Strassen extension) | WP-S2 ledger | F1 |
| EG, *Euclidean geometry in the asymptotic spectrum of tensors* (2026), Thm 1.1, 5.3, four-point theorem | WP-S2 ledger (not re-inspected here) | F.2 multipartite prices; control 19 |
| Vrana–Zuiddam (2026) Thm 1.9; Christandl–Vrana–Zuiddam | WP-S2 ledger | Laminar completions |

## Boundary between established theory and WP-M

**Established (credited):**
- Tomita–Takesaki; Borchers; Wiesbrock/AZ; GLW; BGL93; Summers–White; BDFS; KW (statement level); Mund; Morinelli; Müger; BJL; CHM; HKM/Malament/Levichev/Kronheimer–Penrose;
- the chiral reconstruction of Möbius nets from standard hsm inclusions;
- the failure of observable duality in 1+1 split theories;
- twisted duality of free CAR nets.

**WP-M's own contributions** (proofs in [WPM_proofs.md](../WPM_proofs.md); no priority certified):
- the operational formulation and the identification \(T=U_{\rm mod}\) (D.2);
- the Heisenberg influence theorem for general algebras and restricted classes (B.1–B.2);
- the locally finite no-go (B.6);
- the spectator inclusion (D.7);
- the vacuum-restriction lemma and its consequences (D.8–D.9), with a modular proof of the duality transfer (D.10);
- the **exact (N-gen)/transporter criterion** (D.11–D.11′);
- its conformal 1+1 sufficient condition (D.13) and the **WP14 ordinary-commutant corollary** (D.14);
- the symmetry-covariant spectral compatibility theorem (F.1–F.2);
- the relayed-order theorem for chiral products (H.1).

D.10 and D.12 reproduce known results (DHR/DR; Müger) by new proofs.
