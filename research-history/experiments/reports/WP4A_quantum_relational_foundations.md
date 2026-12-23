# WP4A — Quantum relational foundations

Research continuation, 27 November 2026. **Finding:** the strongest surviving starting point is an operational algebra–state–transformation structure with a distinguished relational family of accessible algebras. It is a candidate research framework, not a uniquely derived ontology. Quantum positivity, operational consistency and equilibrium do not, by themselves, select half-sided modular ordering, physical time or gravitational dynamics.

Labels used in all reports: **[L]** verified literature; **[P]** proof supplied here, without asserting historical novelty; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture; **[I]** physical interpretation; **[A]** assumption. The source ledger distinguishes primary statements actually read from limited or inaccessible sources.

## 1. Recovery and provenance

The proposal, WP1 report, WP2 comparative report, WP3A–D and WP4 interim report were read before continuation. Their experiments were inspected rather than restarted. A partial original WP4 instruction message was recovered from the earlier chat and saved as `research-history/experiments/04-locality/ORIGINAL_WP4_BRIEF_RECOVERED_PARTIAL.md`; its retrieval limit is stated in that file. The user's complete continuation request governs this work.

| Investigation on arrival | Recovered status | Continuation |
|---|---|---|
| Spectrum/TPS and signalling probes | Code and JSON present | Scope audit, exact counterexamples |
| Modular finite-chain study | Code and several JSON files present | Standardness/provenance audit, multiple-modular literature, massive control |
| Coarse-order study | Completed output present | Paired interval controls, late-window diagnosis, in-degree counterexample |
| Four-dimensional curvature valuation | Mentioned analytical idea; no implementation found | Full proof, boundary/non-manifold/scaling/variation checks |
| Clocks | Code and results present | Readout normalization, energy truncation, exact reduced channel |
| Replica action–entropy bridge | No implementation found | Explicit simplicial covers, signs/boundaries/continuation and microscopic comparison |

Original files remain preserved. Newly generated results live beside them with distinct names. In particular, `modular_inclusion.py` does not generate the saved `modular_lie_algebra*.json` fits. Their exact generating implementation was not recovered. No claim of exact reproduction of those fits is made.

## 2. Candidate mathematical objects: inputs and outputs

**[I]** Write a provisional structure as

$$
\mathfrak Q=(\mathcal A,\omega,\mathcal T,\circ;\mathscr R,\mathscr I),
$$

where $\mathcal A$ is an observable algebra, $\omega$ a positive normalized state, $\mathcal T$ admissible transformations/instruments, $\circ$ their permitted composition, $\mathscr R$ a distinguished family of accessible subalgebras, and $\mathscr I$ their experimentally meaningful relations. The extra entries make assumptions visible; they are not claimed to be fundamental forever. A dynamics might eventually select $\mathscr R,\mathscr I$, or a more primitive process structure might generate the whole representation.

| Formulation | Primitive structure | Available consequences | Not derived automatically |
|---|---|---|---|
| Algebra and state | Algebraic product, adjoint, positivity, state | GNS representation; modular data under standardness | Accessible subsystems, geometry, physical time |
| Operational quantum theory | Preparations, tests, outcomes, composition | Probabilities, channel consistency, signalling relations | Meaning of composition, spatial locality, metric |
| Process category | Objects, arrows, tensor product, domains/codomains | Compositional reasoning and higher-order processes | Subsystem existence or absence of primitive orientation |
| Modular relational family | Standard state and selected algebra incidences | Conditional translation/conformal/Poincaré reconstruction | Why those incidences are selected, metric scale, matter dynamics |
| Tensor resource theory | Tensor factors, allowed local restrictions, sum/product | Resource monotones and asymptotic comparisons | Born probabilities, operational locality, action selection |
| Spectral triple | Represented algebra, Hilbert space, Dirac operator and regularity | Metric/spectral-action invariants in suitable regimes | Selection of the Dirac operator from a bare algebra–state pair |

**[P, standard construction]** A state produces a GNS Hilbert space by quotienting the algebra by the null space of $\omega(A^*A)$, completing, and representing by left multiplication. The cyclic vector implements $\omega$. This gives a representation, not a preferred tensor factorization. For modular reconstruction we further require the relevant von Neumann algebras and common cyclic separating vector. GNS alone does not guarantee standardness for an arbitrarily selected family.

The same algebra can support different states, dynamics and accessible families. Conversely, different microscopic presentations can yield equivalent operational representations. Thus a representation is useful evidence only together with what it preserves.

## 3. What categorical causality assumes

**[L]** [Kissinger–Uijlen](https://arxiv.org/pdf/1701.04732), Definition 3.1, assume a compact closed category with compatible discarding, invertible nonzero system dimensions, enough causal states to separate processes and a second-order factorization axiom. Theorem 4.10 constructs a *-autonomous higher-order causal category. Their signalling definitions quantify over appropriate process interfaces. Objects, monoidal composition and input/output typing precede the construction.

**[I]** This is valuable control over composition and higher-order causality. It is not a derivation of subsystems from no structure, nor does indefinite global order remove local interface orientation. A circuit arrow is not automatically a spacetime timelike curve. An operational no-signalling theorem also requires a specified set of possible interventions; banning every intervention could make any system vacuously no-signalling.

For finite systems, completely positive trace-preserving maps are consistent deterministic channels. They allow identity dynamics, lattice models, finite oscillators and many theories with no nontrivial half-sided modular inclusion. Therefore probability consistency does not select the continuum modular structure. **[P: counterexample class]** The CNOT audit in WP4B further shows why checking only one background state is weaker than full operational causality.

## 4. Positivity, passivity and stability are different conditions

The following notions must be separated:

- Positivity of probabilities: $\omega(A^*A)\ge0$.
- Positivity of a modular operator: $\Delta\ge0$, not positivity of $\log\Delta$.
- Ground-state stability: a specified invariant state's implementing physical generator has nonnegative spectrum and annihilates the state vector.
- Passivity: no work can be extracted by the specified cyclic perturbations of a given dynamics.
- Complete passivity: the same for every finite number of independently composed copies.
- Half-sided modular ordering: a selected subalgebra is preserved into itself by one half of another algebra's modular flow.
- Modular stability of a net: modular unitaries lie in a designated group generated by modular conjugations.

These predicates concern different inputs. “Stability” without an admissible-operation class or a chosen dynamics is not yet a mathematical axiom.

### The complete-passivity theorem

**[L]** [Pusz–Woronowicz, *Passive states and KMS states for general quantum systems*](https://doi.org/10.1007/BF01614224), Theorems 1.2 and 1.4, classify completely passive states for a fixed C*-dynamical system as ground states or KMS states at nonnegative inverse temperature, with the appropriate cyclic-operation definition. The original statement/proof text was read through an [accessible reproduction](https://www.academia.edu/93633738/Passive_states_and_KMS_states_for_general_quantum_systems). The theorem presupposes dynamics and independent copies; it does not choose time or subsystem composition.

**[P,N: passive is weaker]** Take energies $E=(0,1,3)$ and probabilities $p=(0.5,0.3,0.2)$. Populations decrease with energy, so the diagonal state is passive: the rearrangement inequality makes every unitary rearrangement's mean energy at least its initial value. For two copies, $|11\rangle$ has energy 2 and probability 0.09; $|02\rangle$ has energy 3 and probability 0.10. Swapping them lowers mean energy by $(3-2)(0.10-0.09)=0.01$. The state is not completely passive. `A/foundational_checks.py` checks the one-copy permutations and explicit two-copy swap.

**[P: complete passivity does not imply a positive GNS Liouvillian]** For a faithful Gibbs state of a nonconstant finite $H$, the standard purification is invariant under

$$
L=H\otimes I-I\otimes H^{\mathsf T}.
$$

Its spectrum consists of $E_i-E_j$, with both signs; in the example it contains $\pm1,\pm2,\pm3$. The state is completely passive for its physical dynamics nonetheless. Shifting $L$ to positive values would destroy $L\Omega=0$ and the canonical implementation. A reduced $K=-\log\rho\ge0$ must not be confused with the full modular generator $K\otimes I-I\otimes K^{\mathsf T}$, which is two-sided.

Finite quantum systems supply a further independence witness: they can have ground states, Gibbs equilibrium, consistent channels and relative-entropy positivity, but cannot realize a nonzero bounded dilation generator. Equilibrium therefore does not force a proper half-sided modular reconstruction.

### KMS and relative entropy

**[P,I]** Every faithful finite density matrix has a modular flow $A\mapsto\rho^{it}A\rho^{-it}$, with its own KMS analyticity after the matching sign convention. Requiring equilibrium with respect to the flow defined from that same state is not a physical state-selection principle. A physical KMS condition becomes restrictive when the dynamics is independently specified and calibrated.

For faithful $\sigma$,

$$
D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)
=\Delta\langle-\log\sigma\rangle-\Delta S.
$$

Its positivity and monotonicity under channels constrain distinguishability. They hold in finite examples with no spacetime reconstruction. Therefore neither property alone implies a half-sided inclusion, a positive translation generator or a stress tensor. Special modular order relations can exploit this structure, but the inclusion assumptions cannot be dropped from those arguments. **[P,I]** New noncommuting perturbation tests verify the identity to $5\times10^{-16}$ and its BKM Hessian; WP4E explains the scope.

## 5. What does derive abstract positivity?

**[L, consequence of the theorem detailed in WP4B]** A common standard state and a half-sided modular inclusion yield a positive self-adjoint generator from the difference of modular logarithms. Its interpretation as a lightlike translation can come later. This is a conditional derivation of positivity from relational order, avoiding a prior light ray. It does not derive the order from probability consistency.

The BDFS route is another partial unification: modular stability plus geometric-modular action, transitivity and continuity on a wedge-indexed Minkowski net yields a translation spectrum in one cone, up to time orientation. The operational content of the net's incidence is already supplied. These are sufficient packages, not a proof that complete passivity and modular ordering are universally equivalent.

**[C]** A potentially stronger foundation would select accessible subalgebra relations by a stability variational principle, then prove that its minimizers obey half-sided compatibility. No such functional, minimizer theorem or independence proof has been constructed here. Simply naming the desired condition “stability” would hide rather than derive it.

## 6. Proposed axioms and independence audit

This is a staged research package, not a claim of logical minimality. Some entries may become derived once a microscopic dynamics is specified.

| Candidate principle | Physical motivation and consequence | Independence or unresolved derivation |
|---|---|---|
| P1. Positive normalized states and admissible instruments | Consistent probabilities; representation and operational distinguishability | Allows finite systems with no geometry; does not imply P3/P4 |
| P2. Explicit composition and accessible relations | Defines independent preparation, subsystem tests and process composition | A spectrum or abstract algebra does not pick these; constrained/gauge systems may lack naive factorization |
| P3. Selected common standard state on a relational algebra family | Makes modular objects comparable | Not generic; pure finite bipartitions illustrate standardness obstructions |
| P4. Nontrivial half-sided order plus multi-algebra compatibility | Derives positive affine generators and, conditionally, larger groups | Not implied by passivity or relative entropy; strongest current geometric assumption |
| P5. Controlled continuum/phase-space regime | Allows unbounded generators, meaningful local intersections and finite observables | Finite fits do not establish it; symmetry alone need not ensure a rich local theory |
| P6. Physical calibration and universal matter/clock coupling | Identifies modular parameters with measured time and geometric response | Common constraints and energy conservation permit unequal couplings |
| G1. Microscopic measure/action or entropy–geometry law | Connects the kinematics to gravitational dynamics and $G$ | No derivation from P1–P6; replica only differentiates an already selected action |

An operational family of tensor factors is one possible realization of P2, not mandatory. Algebraic independence may replace literal factorization. A continuum limit may generate P3–P5 from microscopic data, but the limit, topology of convergence and relevant sector must be demonstrated. A physical theory could also bypass modular reconstruction entirely; these requirements are not universal impossibility claims.

**[P: universality counterexample]** A single reparametrization constraint can take the form

$$
C=P_R+\sum_iH_{C_i}+H_M+H_M\sum_i\kappa_iH_{C_i}=0.
$$

It is autonomous and first class; deparametrization by $R$ gives conserved energy and, for a sharp matter energy $E$, rates $1+\kappa_iE$. Distinct $\kappa_i$ remain consistent. Thus reparametrization invariance, one constraint and energy conservation do not force universal clock rates. WP4D explains which stronger dynamical assumptions could.

## 7. Corrigenda applying across the programme

| Earlier overreach | Correct statement and location |
|---|---|
| Bounded causal in-degree universally obstructs a Lorentzian continuum | False as stated; binary-merge encodings preserve any finite marked order. WP4B |
| No joining path within search depth proves non-confluence | Only failure within that bound; a proof needs a separating invariant, exhaustive termination argument or equivalent certificate |
| Bell-braid revivals prove covariance incompatible with chaos/generic entanglement | A property of that special finite example, not a general no-go |
| Homogeneity excludes all 4D spectral gravity | It excludes fixed linear combinations of existing degree-one prices. WP4C |
| Matching modular and collective velocities proves Lorentz symmetry | Full generator/group relations and covariance are required. WP4B |
| Matter-token slowdown is gravitational time dilation | Computational resource competition has no calibrated metric-clock interpretation. WP4D |
| Random spectra admit exact one-local representations | The experiment fits them approximately; exact additive-spectrum constraints obstruct the general claim. WP4B |
| A failed Dirac-chain fit implies chiral-only modular reconstruction | Wrong configuration/regulator can fail; massive wedge examples exist. WP4B |
| Universal clock-Hamiltonian coupling is necessary and sufficient in general | It is a sufficient realization in the tested sharp-energy regime; necessity is not established. WP4D |
| Replica area proves microscopic entanglement equality | It proves a geometric response; a state/action dictionary is additional. WP4E |

Further audit corrections:

- **[P]** Operator Schmidt rank satisfies $r(AB)\le r(A)r(B)$ for a fixed bipartition, not general multiplicativity. A nonlocal $U$ followed by $U^{-1}$ gives identity of rank one. A sum of log ranks over a chosen computational decomposition is a syntactic cost, not a decomposition-independent additive physical action.
- **[I]** A Zariski-closure/short-trajectory supremum result must not be restated as constancy of every spectral evaluation at every point of every trajectory. The explicit bipartite filtering argument in WP4E is the precise entropy obstruction used here.
- **[N]** The old clock “visibility” is multiplied by dimension 24; it requires division by 24. Two tested clock spectra differ only by an additive constant, and the truncated oscillator's actual energy differs from its requested value.
- **[P,N]** A maximally mixed-background marginal test can miss signalling, as CNOT shows. The modular Lie-fit source is missing and its chiral residual does not converge to zero in the saved sequence.
- **[I]** Continuum type-III entropies require algebraic relative entropy or controlled regulation. Finite density-matrix formulas cannot be transferred without this qualification.

## 8. Foundational conclusion

The programme has a coherent conditional architecture: operational quantum data, selected modular relations, reconstructed symmetry, calibrated matter dynamics, and a common action–entropy dictionary. The strongest established bridge is between abstract modular ordering and positive generators; the strongest new geometric bridge is the replica calculation in WP4E. No common primitive principle currently derives every stage. The productive outcome of WP4 is a precise list of sufficient assumptions, counterexamples to unjustified implications, and reproducible tests of the remaining links.
