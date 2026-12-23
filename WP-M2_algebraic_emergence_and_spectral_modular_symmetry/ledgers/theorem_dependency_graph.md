# Theorem-dependency graph

Solid arrows indicate proved implications under the displayed assumptions. Dashed arrows are unresolved physical bridges, never premises certified by another branch's conclusion.

```mermaid
flowchart TD
  O[Independent controls, states and operations] --> A[Type I control factorization A.1-A.2]
  O -. physical infinite phase .-> S[Common standard configurations]
  PC[Strongly continuous positive invariant strict compression: independent input] --> G[G.1 via Borchers: proper HSM]
  S --> G
  G --> AFF[B.1: positive affine representation]
  AFF -. independent cross-relations .-> T[Commuting vector translations]
  T --> POS[D.2: spectral positivity cone]
  TP[Independent tensor product of nontrivial HSM pairs] --> ORTH[D.3: orthant counterexample]
  MI[Two HSM inclusions and exact additional cross-relation] --> COMM[B.6: commuting HSM translation groups]
  COMM -. D.1 parameter and topology tests .-> T
  O --> RES[Declared genuine resource semiring]
  RES --> C[C.1: actual compatible resource action]
  S -. resource realization intertwining .-> C
  C --> RIG[C.3: fixed-party product-reference rigidity]
  C --> UND[C.6-C.7: covariance and kernel obstructions]
  C -. independent isotropy and reachability .-> LC[D.4-D.5: conditional Lorentz cone]
  POS -. rank/isotropy not derived .-> LC
  LC -. full physical group and event stabilizer .-> X[E.1-E.3: conditional manifold]
  RES -. simultaneous regional existence .-> AT[F.2-F.3: compatible spectral atlas]
  AT --> LEN[F.4-F.5: conditional length and calibration]
  X -. independent operational localization .-> DIA[H: physical diamonds]
  LEN -. same-system compatibility .-> DIA
  DIA -. vacuum conformal and stress premises .-> K[Conditional physical modular generator]
  K -. independent charge/area/equilibrium .-> WP17[WP17 integration]
```

## Proof index

| IDs | Proof artifact | Imported dependencies |
|---|---|---|
| M2A.1–A.4; M2B.2–B.6; M2G.1–G.2 | [Modular proofs](../proofs/modular_proofs.md) | G.1 explicitly imports Borchers/Araki–Zsidó; B.6 imports the HSM theorem; type I/standard-form framework Q |
| C.1–C.8 | [Resource proofs](../proofs/resource_proofs.md) | Strassen duality only for C.1's asymptotic-kernel interpretation; C.2–C.8 elementary |
| D.1–D.6; E.1–E.5 | [Cone/space proofs](../proofs/cone_and_space_proofs.md) | Joint spectral theorem; D.3 HSM; D.4 assumes Jordan spectral structure rather than hiding its classification |
| F.1–F.6 | [Atlas proofs](../proofs/atlas_proofs.md) | Finite spectral points are input; normalization/gluing/rigidity proofs supplied |
| AU1–AU11 | [Audit proofs](../proofs/audit_proofs.md) | Specific imports labeled individually |
| H.1 and conformal-vector/curvature calculations | [H report](../WPM2H_general_physical_causal_diamonds.md) | Physical modular identification is an imported conditional vacuum-conformal result |

Counterexamples have no dependency arrow to physical spacetime existence. An original known theorem being re-proved or applied is not marked a new historical discovery.
