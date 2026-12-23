# Frozen physical model v1 — A controlled fermion incidence complex

Frozen before equilibrium residual evaluation. No substantive revision is authorized by this specification. Root owns this file; preserve its original hash. All tests concern this one architecture. Status vocabulary is inherited from WP-Final (D/L/P/C/R/N/O/H).

## 1. Why this architecture

Choose a quantum incidence complex with literal shared matter ports and quantum-controlled hopping. It directly makes the same physical links responsible for communication services and matter propagation, while admitting independently variable local service prices, actual regional algebras and an interacting reference. The supplied object is an incidence complex, not a metric or a gravitational action. A continuum QFT benchmark would provide modular localization but leave its geometry externally assigned; a spin/intertwiner starting point would supply geometric operators without an independently established resource correspondence. No candidate presently has an established complete chain. This architecture makes its first unresolved compatibility requirement directly testable.

## 2. Incidence and Hilbert space

There are five vertex ports v=0,...,4 and three hub ports h=5,6,7. Tetrahedron incidence is
T0=(0,1,2,3), T1=(0,1,3,4), T2=(0,1,4,2).
Hub5 couples exactly to T0, hub6 to T1, hub7 to T2. Shared vertex ports are the SAME physical modes, not copies. The central edge (0,1) has three incident tetrahedra. The complex is a combinatorial3-ball with six boundary triangles and three internal triangular faces. No embedding coordinates are assigned.

Five geometric controller qubits have Pauli Z_v,X_v. Each of the eight ports has two complex fermion modes c_(x,a), a=0,1 (dual rails). The full hardware algebra is the five-qubit algebra and the16-mode CAR algebra, with physical gauge-invariant/number-preserving matter access. Local dual-rail code states have one particle.

The equilibrium preparation uses the independently fixed total matter-charge sector N_M=1. Its Hilbert space is H= (C²)^⊗5 ⊗ C^16, dimension512. This is a physical sharp charge sector of the full Fock system, not the full resource-preparation state space. Resource preparation can use multiple temporal copies and arbitrary locally encoded qudit registers assembled from the same dual-rail modes. A full-party label q is not restricted to one physical one-shot particle sector.

## 3. Units and dynamics

Set ℏ=1, fixed pulse duration τ=1, physical resource length calibration ξ=1. These units are fixed before comparing geometry and propagation.

Let
g_v(Z_v)=π/4+(1/20)Z_v,
H_G=Σ_v ε_v Z_v+(7/100)Σ_v X_v,
ε=(11,13,17,19,23)/100.
Define
H_total=H_G⊗I + Σ_(hub h incident v) Σ_(rail a) g_v(Z_v)⊗(c†_(h,a)c_(v,a)+c†_(v,a)c_(h,a)).

All couplings are positive. Each vertex uses one actual controller, so its coupling is the same on every incident hub arm. H_total conserves total matter number. H_G does not conserve individual controller Z populations, so geometry is not a rigid assembly counter. The number of ports and cells remains fixed. No term is chosen proportional to reconstructed area or curvature.

The same H_total defines unmeasured interacting propagation. Hamiltonian switching and local controls used by the service protocol below are actual additional interventions and are not confused with autonomous dynamics.

## 4. Actual resource service and admissible operations

For a calibrated arm attempt:
1. Measure the local controller Z nondestructively and retain its classical outcome.
2. During the attempt, clamp that controller, cancel its transverse drive, and switch off competing arms. The work/preparation overhead is explicit and outside the declared attempted-transfer budget.
3. Prepare the receiver dual-rail port empty and encode an unknown logical qubit in one particle at the sender.
4. Evolve the SAME two-rail hopping link for τ=1, then measure success at the receiver. On failure discard/reset the attempted carrier; no free coherent accumulation across attempts is allowed.
5. Local memories, local operations, classical communication and success records are free within this declared service. Every physical arm attempt is charged. Initially separated probe ancillas are unentangled. No other matter path is a free transmission channel.

For controller outcome z_v=±1, exact hopping gives success p_v=sin²(g_v(z_v)τ), independent of the encoded qubit. The induced flagged channel is an erasure channel. Repeated independent attempts give a reliable assisted Bell-bit service with cost r_v=1/p_v. The resource budget counts attempted logical-qubit transfers; fixed physical clock time per attempt is retained when propagation is compared. This scoped service is NOT claimed to equal every unrestricted communication capacity of H_total.

For a regional cell, only its four hub arms are admitted; exterior arms are switched off. A shared q-label among a nonempty set S of terminal vertex parties has candidate reliable cost
P_T(S;q)= (Σ_(v∈S)r_v) log₂q for |S|≥2, and zero for singleton S.
Prove the upper protocol and matching individual-terminal cut lower bounds; do not assume the formula for arbitrary quantum states.

The tensor semiring is complex finite fixed-party preparation tensors under actual nonzero-success local linear filters (ordinary stochastic restriction), with standard direct-sum and tensor-product constructors. Reliable assisted attempt cost is a separately measured service; equality with a genuine spectral evaluation is to be proved on these shared-label generators, not asserted on arbitrary tensors. The singleton noncrossing upper functional has weights μ_v=r_v/Σ_(u∈T)r_u and calibration c_T=ξΣ_(u∈T)r_u. Its genuine spectral status is an explicit literature dependency. Direct-sum state constructors are not declared free probabilistic mixing.

Resource calibration is conditional on the measured geometric record. An equilibrium mixture does not acquire the geometry of a pooled channel by definition. Recorded geometric observables below are branch observables. This distinction is part of the test and may limit the interpretation.

## 5. Geometry reconstructed from measured prices

For each of the32 controller records z, use pair prices
l_vw(z)=ξ[r_v(z_v)+r_w(z_w)]
on each incident tetrahedron. Compute the Gram matrix, all face areas, tetrahedral volumes and interior dihedral angles; verify positive definiteness for every record.

Face comparisons literally identify the shared vertex controllers and matter modes. Their pair/triple prices and normalized spectral restrictions must be checked. Distinguish agreement on the full Euclidean all-subset V1 fiber from genuine points with Euclidean pair-Gram data.

Define diagnostic branch observables:
V_wire(z)=sum of the three reconstructed tetrahedral volumes;
A_wire(z)=sum of the six boundary triangle areas;
Q_wire(z)=l_01(z)[2π−Σ_T θ_(01,T)(z)].
Their physical operators are diagonal on controller records and identity on matter. These are measured-record Gram observables; they may be called full spectral geometry only if the stronger identification passes. There is no supplied modular lapse and no physical weighted curvature operator inferred from an arbitrary radius.

The independent actual full-label service valuation and geometric Regge valuation are to be compared, with boundary bending subtracted correctly. The positivity/solid-angle discrepancy is a proposed theorem to prove, not a definition modifying either side.

## 6. Reference and statistical trace

The sole equilibrium reference is
σ=exp(−βH_total)/Tr(exp(−βH_total)), β=4/5,
on the N_M=1 physical sector. The trace is ordinary physical sector trace, with all32 controller states and16 one-particle modes counted once. This is the true interacting canonical reference and is faithful. The geometry and matter marginals are literal partial traces of THIS σ.

No product ensemble, independently supplied vacuum, adjusted chemical potential or area-selected exponential state is substituted. The geometry–matter correlation operator is retained. Existence of a Gibbs density is not assumed to prove marginal entropy compensation.

## 7. Regions, access and modular data

The parent Ω contains all five controllers and all eight matter ports.
R0 contains controllers{0,1,2,3} and matter ports{0,1,2,3,5};
R1 contains controllers{0,1,3,4} and matter ports{0,1,3,4,6}.
They overlap in actual factors/modes. A local matter state on R is the restriction of the full Fock state: one local vacuum block from an exterior particle plus the one-local-particle block (two rails per local port). Its gauge-invariant accessible algebra is C⊕M_(2|ports R|), with the actual physical block trace. Do not identify the local state with a normalized compression that removes exterior probability.

Geometric regional algebra is the matrix algebra of the included controller qubits, physically accessible at boundary vertex ports. Its entropy is the entropy of this declared geometric control factor. It is not automatically the full gravitational boundary entropy. Joint local comparisons include both controller partial trace and the physical exterior-particle vacuum block.

Compute K_R=−logσ_R on the actual accessible support, Δ_R=L_(σ_R)R_(σ_R^−1) and modular conjugation in that region's standard representation. Independently standard regional representations are not assumed to form one common-standard inclusion. Test whether any geometric/modular identification is justified; finite modular existence alone is not relativistic localization. No covariance-logit shortcut is allowed for the generally non-Gaussian controller-coupled Gibbs state.

## 8. Independently declared physical variation domain

The primary admissible preparation domain contains all nearby physical states on the N_M=1 sector with the same normalization and expectation of H_total. Its full affine tangent is the Hermitian annihilator of span{I,H_total}. The means of individual controller Z projectors are NOT fixed.

If the measured Gram-volume interpretation passes its preliminary geometric test, the diagnostic fixed-volume domain further fixes expectation of V_wire. This condition precedes the entropy tests; it is not fitted from a residual. Its tangent is C^perp for C=span{I,H_total,V_wire}. The same domain is used globally and for BOTH regional pullbacks. No region-specific seam constraints are introduced.

All Hermitian tangent directions integrate as σ+tX while positivity holds; use an explicit eigenvalue/norm bound and numerical positive-state checks. Test macroscopic rank of A_wire and Q_wire on this domain, and construct two independent physical variations when nonzero. These are recorded branch-observable responses, not evidence of a sharp smooth metric in a coherent quantum state.

The independently conserved charge is total matter number (fixed in the sector), and the equilibrium energy is H_total. The controller-number/assembly identity is fixed and provides no nonzero area charge. No extra charge is defined by area and no potential is fitted to make an entropy law true.

## 9. Gluing principle

The one physical gluing operation identifies a shared terminal as a single actual laboratory and shares its controller and two matter modes. It does not copy a quantum state. The resource description restricts actual arm protocols to that shared laboratory; the algebra description is literal shared-factor/CAR inclusion; the statistical description is the physical trace and marginal of the same joint reference.

These are three consequences of the same hardware identification. Their coexistence is a candidate composition principle, not a theorem that their geometric or modular valuations coincide. No reference-preserving conditional expectation is assumed to create a proper common-standard modular inclusion.

## 10. Controls and stopping boundary

The only closely related negative comparison changes the allowed arm timing/coherent-reset convention while keeping the hardware Hamiltonian fixed. This is a resource-convention control, not a new model or a repair. Other required controls are parameter/state/constraint probes of this same architecture.

Before residual evaluation, retain this specification and hash it. The first decisive all-subset spectral/curvature or operational/modular mismatch limits the cumulative realization level. Subsequent finite calculations are bounded diagnostics of the SAME failed architecture and cannot elevate it to X1–X6. No unrelated continuum field theory or statistical model will be substituted.

The requested smooth flat-ball conformal calculation is an explicitly separate analytic normalization control; it is not a second physical model. No nonlinear or nonequilibrium gravity, no automatic successor package and no external submission is included.

