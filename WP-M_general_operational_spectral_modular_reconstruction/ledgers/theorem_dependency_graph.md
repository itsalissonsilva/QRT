# WP-M theorem-dependency graph

Arrows point from premises to conclusions.

Node shapes:
- rectangles: WP-M results;
- rounded boxes: imported theorems (with inspection status);
- hexagons: hypotheses from the [assumption ledger](minimal_assumption_ledger.md).

```mermaid
flowchart TD
  %% hypotheses
  O1{{O1 grading}}:::hyp
  O3{{O3 intervention class}}:::hyp
  O4{{O4 relays}}:::hyp
  O5{{O5 continuum phase}}:::hyp
  O6{{O6 homogeneity T}}:::hyp
  O7{{O7 spectrum condition}}:::hyp
  O8{{O8 Reeh–Schlieder}}:::hyp
  O9{{O9 interval completeness}}:::hyp
  O10{{O10 gauge data}}:::hyp
  O11{{O11 twisted duality}}:::hyp
  O12{{O12 N-gen / transporters}}:::hyp
  O14{{O14 modular covariance — OPEN}}:::open
  S3{{S3 covariant pricing}}:::hyp
  S4{{S4 length metric}}:::hyp

  %% imported
  TT([Tomita–Takesaki]):::imp
  BOR([Borchers 1992/1995]):::imp
  AZ([Wiesbrock / Araki–Zsidó Thm 2.1]):::imp
  GLW([GLW Thm 1.2, Lemma 1.3, Cor 1.7–1.9]):::imp
  BGL([BGL93 Lemma 2.1, Thm 2.3, §3]):::imp
  MAL([Malament / Levichev / HKM / Kronheimer–Penrose]):::imp
  BJL([Baumgärtel–Jurke–Lledó twisted duality]):::imp
  MUG([Müger 1998 §6]):::imp
  CHM([Casini–Huerta–Myers Eq. 2.20]):::imp
  EG([EG Thm 1.1, 5.3 via WP-S2C]):::imp
  B1W([WP15B B.1 modular-phase theorem]):::imp
  W14D([WP14D/WP15G adjoint rigidity]):::imp

  %% WP-M results
  B1[B.1 Heisenberg influence]
  B2[B.2 restricted classes]
  B3[B.3 relayed order]
  B6[B.6 locally finite no-go]
  C1[C.1 windows: locality ⇔ no influence]
  C4[C.4 faithfulness]
  T1[Theorem 1 assembled E0]
  D2[D.2 T = U_mod]
  D3[D.3 modular group structure]
  D457[D.4–D.7 no-go / spectator]
  D8[D.8 vacuum restriction]
  D10[D.10 twisted ⇒ ordinary]
  D11[D.11 / D.11' exact criterion]
  D12[D.12 massive strict]
  D13[D.13 conformal equality]
  D14[D.14 WP14 ordinary-commutant]
  D16[D.15–D.16 scaling]
  E2[E.2 chiral equivalence]
  E3[E.3 1+1 wedges/diamonds]
  E4[E.4 conditional 3+1]
  H1[H.1 relay order = Minkowski]
  H2[H.2 bosonic realization]
  F1[F.1 invariant length metrics]
  F2[F.2 spectral–modular compatibility]
  G1[G.1 diamonds + central slice]
  G2[G.2 diamond generator]
  G3[G.3 adjoint compatibility]
  I[WP15 interface]

  O3 --> B1 --> B2
  B1 --> C1
  O1 --> B3
  O4 --> B3
  B3 --> T1
  C1 --> T1
  C4 --> T1
  B6 --> O5
  TT --> D8
  O10 --> D8
  D8 --> D10
  O11 --> D10
  D10 --> D11
  O12 --> D11
  D11 --> D12
  MUG -. agrees .-> D12
  D11 --> D13
  BJL --> D14
  D13 --> D14
  BOR --> D2
  AZ --> D2
  O6 --> D2
  O7 --> D2
  D2 --> E2
  O8 --> E2
  O9 --> E2
  GLW --> E2
  BGL --> E2
  E2 --> E3
  BOR --> E3
  O5 --> E3
  E3 --> H1
  E2 --> H2
  E3 --> E4
  O14 --> E4
  D457 --> E4
  F1 --> F2
  S3 --> F2
  S4 --> F2
  EG --> F2
  E4 --> F2
  MAL --> G1
  H1 --> G1
  E2 --> G2
  BGL --> G2
  CHM --> G2
  F2 --> G3
  G2 --> G3
  W14D --> G3
  B1W --> D16
  G2 --> I
  G3 --> I
  F2 --> I

  classDef hyp fill:#fff4d6,stroke:#b8860b;
  classDef open fill:#ffd6d6,stroke:#b22222;
  classDef imp fill:#e6f0ff,stroke:#2f5597;
```

## Mapping to the brief's seven targets

| Brief theorem | WP-M results | Imported dependencies |
|---|---|---|
| 1. General operational causal localization | B.1–B.3, B.6, C.1–C.4 (E0) | — (B.7 uses Malament et al. only for interpretation) |
| 2. General modular localization | D.1–D.7 hierarchy H0–H6, D.8–D.11 | TT, Borchers, AZ, GLW, BGL93, BDFS, SW, KW (statement level) |
| 3. Operational–modular equivalence | E.1–E.3, D.11–D.14 | Borchers, GLW, BGL93, BJL, Müger |
| 4. Common relativistic interpretation | E.3 + H.1 + G.1 (1+1); E.4 conditional (3+1) | Malament/Levichev; Borchers |
| 5. Spectral–modular compatibility | F.1–F.3 | EG/WP-S2C |
| 6. Diamond generator | G.1–G.3 | BGL93, CHM, WP14D |
| 7. Substrate-independent hierarchy | H.1, H.2 + the hierarchy tables in D/E | as above |
