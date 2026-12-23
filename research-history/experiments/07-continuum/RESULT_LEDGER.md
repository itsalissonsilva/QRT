# WP7 internal result ledger

28 November 2026. This ledger consolidates WP1–WP7 results into the eight requested classes. It also records where each result is placed: **M** = main text, **S** = supplement or appendix, **O** = omitted (with the reason). The manuscript is organised thematically, not chronologically. Internal WP documents are never used there as arguments; every manuscript claim is proved, cited, reproduced in `research-history/experiments/07-continuum/`, or labelled as a conjecture.

Provenance key: E7 = reproduced by independent WP7 code ([results](results/)); E6/E5/E4 = earlier package with script and saved JSON; "proof" = proof written in the manuscript.

## 1. Established literature (cited, not claimed)

| Result | Source checked | Placement |
|---|---|---|
| Takesaki criterion: a ω-preserving normal expectation onto N exists iff σ^ω_t(N) = N | Accardi–Cecchini §5 (full text audited in WP5); Takesaki 1972 not accessed | M §5 |
| No-signalling ⇔ commutation of the Heisenberg image with the input algebra (unitary case) | Beckman–Gottesman–Nielsen–Preskill 2001; Schumacher–Westmoreland 2005; Lorenz–Barrett 2021 (bibliographic and abstract check, WP7) | M §3 (short proof given) |
| Observable-induced tensor product structures | Zanardi 2001; Zanardi–Lidar–Lloyd 2004 (abstract check) | M §4 |
| Generic uniqueness of a local description given the spectrum | Cotler–Penington–Ranard 2019 (abstract check) | M §4 |
| Half-sided modular inclusion theorem; Borchers; BDFS; Connes–Rovelli as a postulate | WP4–WP6 ledgers | M §6.5 (conditional only) |
| Reeh–Schlieder; split property via nuclearity; universal recovery | Witten 2018 exposition; Fewster 2016; Junge et al. 2018; Faulkner et al. 2022 | M §5.4 |
| Dirac equation from quantum walks/QCA | Bialynicki-Birula 1994; Arrighi–Forets–Nesme 2014; D'Ariano–Perinotti 2014 | M §6 |
| Repeated interactions and collision models | Attal–Pautrat 2006; Ciccarello et al. 2022 | M §3 |
| Bhat/Arveson dilation and index | Arveson Cor. 4.21 inspected; Bhat PDF inaccessible | S |
| Emergent universal limiting speed (logarithmic) | Chadha–Nielsen 1983; Anber–Donoghue 2011; Roy–Juričić–Herbut 2016; Collins et al. 2004 (bibliographic and abstract checks, WP7) | M §6.4 |
| Measurement schemes in AQFT: probe-induced observables | Fewster–Verch 2020 (bibliographic check, WP7) | M §8 (closest antecedent of output windows) |
| Induced gravity and conical entropy | Sakharov; Jacobson 1994; Susskind–Uglum 1994; Larsen–Wilczek 1996; Solodukhin 2011 | M §7 (brief) |

## 2. Independently derived mathematics (proof written; no priority claimed)

| Result | Hypotheses | Placement |
|---|---|---|
| Exact obstruction N = M (cyclic for N, separating for M, ω E = ω) | Normality of E not needed | M Thm 5.1 |
| Cross-term identity and bound with constant one; norm bound; postselection bound (strict and conservative versions) | ε is the full dual norm | M Thm 5.2 |
| Approximate-bimodule bound (ε + b); projection route [2(ε+b)+q]; F_q counterexample | UCP F | M Prop 5.3 |
| Compactness gap inf_E ‖ω − ωE‖ > 0; automatic normality | Fixed inclusion; faithful normal ω | M Thm 5.4 |
| Output-window structure theorem (10 properties) | Unitary dilation plus declared coherent access | M Thm 3.2 |
| Channel-level windows are operator systems, independent of the Stinespring dilation | Probe inputs fixed | M Prop 3.3 |
| E_τ classification of expectations onto a full tensor factor | Full factor B(H_A) ⊗ I | M Lemma 3.4 |
| Quantitative influence equivalence κ ≤ S ≤ (9/2)κ (qubit ports); χ faithful, with dimension-dependent comparison | Arbitrary ancillas and backgrounds | M Prop 3.6 |
| Commutant-gauge insufficiency theorem | Data (A, ω, U) with ω invariant | M Thm 4.1 |
| Dirac band estimate ‖(U_aⁿ − e^{−ith})1_K‖ ≤ ta\|m\|K; exact dispersion; vacuum covariance convergence | Supplied lattice and calibration | M Thm 6.2 |
| Exact 1+1 two-species Gaussian velocities u±² = eig N | Forward-scattering Gaussian model | M Prop 6.4 |
| One-loop anisotropic Yukawa coefficients a(r), b(r) in closed form; exponent 7/15 | One loop; massless regime; linearised in δ | M Thm 6.5 |
| Bipartite filtering obstruction; Theorem H (degree-one homogeneity); 3D spectral Regge identity; 4D V₂ identity | Stated in WP4C/E | S App. D |

## 3. Reproducible numerics (seeded scripts, saved JSON, tests)

| Result | Script | Placement |
|---|---|---|
| Output-window lattice, history consistency, product-state test (0.351308, 0.452789, 0.505799) | E7 output_windows | M Table 1 |
| Amplitude-damping limit errors 0.00204264 → 0.000253697 | E7 output_windows | M §3 |
| Operator system of dimension 4 that generates M₄ (dimension 16); dilation independence to 1e-15 | E7 output_windows | M Prop 3.3 |
| CNOT χ = 2/3 while the maximally mixed background test gives 0 | E7 influence | M §3.5 |
| Interface selection: m = 1, 2 fail; m = 3, 4 physical interfaces have the best minimum found; held-out pass; controls | E7 interface_selection | M §4, Fig. 1b, Table 2 |
| Obstruction diagnostic ε = 3λ/2, dist = √(1−λ²); random cross-term tests | E7 obstruction | M Table 3 |
| Dirac table (four spacings), causal support, port reconstruction, unequal-velocity residual 3.4559 | E7 dirac (independent of E6) | M Table 4 |
| RG flow trajectories; coefficient checks against standard anomalous dimensions | E7 universality | M Fig. 1d |
| Schmidt preparation costs; rotated-Petz recovery that is not a projection | E6 preparation_recovery | S (cited as reproducible) |
| Hybrid record/transmission model | E6 hybrid_process | S |
| Gaussian replica gluing to 1.4e−15; induced-gravity coefficients | E5 | S App. D |

## 4. Constructive mechanisms

- Output windows realise nested, intersecting and commuting quantum algebras from a specified transmission process (M).
- Classical records coexist with quantum transmission in one controlled process (S).
- A local Dirac walk gives a controlled 1+1 causal continuum on supplied cells (M).
- A specified relativistic scalar field calibrates common-standard wedge inclusions (S; inputs supplied).

## 5. Counterexamples and no-go results

- Equilibrium projection cannot produce proper common-standard inclusions (M).
- A maximally mixed background test misses signalling: CNOT (M).
- Single global dynamics cannot select interfaces: the commutant gauge (M), plus the numerical failure of approximate selectors with nonlocal controls (M).
- Unrestricted history closure becomes global for generic dynamics (S; E6).
- Infinite shifts and the CCR flow lack common standardness (S).
- Energy-window Weyl algebras in the free scalar field are neither cyclic nor separating (S).
- Unequal-velocity walk: finite speed does not force a common metric (M).
- In 1+1D, exactly marginal couplings split velocities (M).
- Finite proper inclusions with a common cyclic and separating vector do not exist (M).
- Complete passivity does not imply a positive GNS Liouvillian; universal clock rates are not forced by a single constraint (S).
- Spectrum alone fails to fix the tensor product structure (binary encoding) (M §4, as an instance).

## 6. Conditional reconstructions

- HSMI ⇒ positive generators and affine and Poincaré groups (literature; conditional) (M §6.5).
- Interfaces are identifiable from families of m ≥ 3 dynamics in the tested class, subject to the global-minimum conjecture (M §4).
- Universality of velocities as a logarithmic RG attractor when all species share marginal couplings (M §6.4).
- Induced-gravity benchmark: G_action = G_entropy for a common regulated scalar measure on a supplied background (M §7, brief).

## 7. Hypotheses and conjectures

- C1: for generic families of m ≥ 3 brickwork dynamics, the physical interfaces are the global minimiser of the declared sparsity score, up to local unitaries and permutations (M §4).
- C2: decoherence-selected interfaces inside split collars (S).
- C3: a combination of interface selection, universal marginal couplings and controlled continuum limits yields level-4 spacetime (M §9, open problem).

## 8. Unresolved problems

The following are listed in M §9:

- an efficient global search for interfaces, or a certificate of global optimality;
- interfaces in continuum quantum field theory;
- universal cones without fine tuning;
- a selected common-standard modular inclusion;
- dynamical geometry and G_response;
- the Kähler–Wiesbrock and Bhat source gaps.

## Omitted from the manuscript (with reasons)

| Item | Reason |
|---|---|
| Modular Lie-algebra closure fit (chiral coefficient −0.9957, residual ≈ 0.09) | Generating script missing (inline runs), residual not converging; **excluded as evidence** |
| WP1–WP3 network-price, CAT(0), Myrheim–Meyer, Ollivier–Ricci, graphity and rewriting-system results | Outside the operational-locality thesis; several were corrected in WP4 |
| WP4 signalling-vs-decomposition table | Used a maximally mixed background; superseded by the faithful χ relation |
| WP3 "lapse" and "time dilation" from computational competition | Withdrawn (WP4 corrigenda) |
| Heat-kernel, Connes–Chamseddine and graded spectral-invariant material | Auxiliary; no operational-to-geometric dictionary |
| Hypergraph and Hamiltonian sweeps | Stopping rules |
