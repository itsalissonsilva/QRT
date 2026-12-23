# WP14A — Operational causal intervals from a controlled shift process

28 November 2026. **Result:** a two-chirality number-conserving shift, with declared local routing controls, gives exact operational order intervals on a checkerboard event component. The same intervals admit an exact central-section characteristic-algebra description. This derives the interval from tested transport rules, not from a supplied Lorentzian metric. Acyclic ticks, path incidence, ports and intervention capabilities remain inputs. Direct influence, uncontrolled propagation, controlled reachability and continuum causality remain different notions.

P denotes a proof supplied here, without a priority claim; L an imported result; A a physical input; N an ideal numerical experiment; O an open extension. [Code](code/operational_intervals.py), [operational data](data/operational_intervals.json), [validation](data/operational_validation.json), [source ledger](ledgers/spectral_sources.md), [baseline ledger](ledgers/spectral_baseline.md). The saved A/B run passes 395 checks.

## A1. Supplied structure and model assessment

The enriched object is a diagram of typed processes and allowed compositions C, operational regions R, accessible algebras A_R with specified embeddings ι, reference state ω, and interventions I with outcome records, together with a declared resource semiring S and price convention ν. It supplies more than an abstract state and unitary: WP7's interface-selection obstruction and WP13's labelled-bimodule requirement still apply.

The principal model has an ordered path of ports. Each tick shifts right-moving fermionic modes R one vertex right and left-moving modes L one vertex left. Local unitaries may exchange the chiralities before a shift; the identity and a complete swap suffice. They preserve number. Two identical internal flavors encode a logical qubit in a one-excitation sector, so all logical preparations, routing and readout can be neutral. Full field CAR access, the even algebra and the charge-invariant observable algebra are distinguished in C. The numerical single-particle calculation represents the restriction of the specified fermionic second-quantized permutation; it is not a claim that a quantum walk alone specifies arbitrary many-particle interactions.

The selected shift has no continuous-time propagation tail, no intrinsic stationary storage, and no state-dependent transmission speed. It is preferable to the hopping chain for exact interval reconstruction. The hopping chain remains an explicit tail control below. Its state and modular problem are separate: the chosen reference in C is a product over checkerboard wire components with the specified chiral covariance. The original translation-invariant half-band state restricts to C=I/2 on an even sublattice, giving trivial regional modular flow; that failed choice is retained as C's negative control. C's replacement reference is a supplied state, not derived from reachability.

The model is metric-free at input in the limited sense that no Lorentzian metric, ball or diamond is supplied. Path incidence, two port orientations, a tick ordering, an independent clock calibration, local controls and independent experimental copies are supplied. No theorem here derives an arrow of time or the port tensor structure from the Strassen spectrum. The construction is related to [Schumacher–Werner, Definition 1 and §§V.5–V.6](https://arxiv.org/html/quant-ph/0405174), which already treats local shifts, internal chirality and spacetime-indexed algebras.

## A2. A faithful influence test and its operational quantifiers

Let Φ_j be the output-j channel from all declared input factors, and let D_i replace input factor i by its maximally mixed state. Use normalized Choi matrices of the same channel domain. The erasure pair is

\[
\mathfrak R_{i\to j}=(J(\Phi_j),J(\Phi_j\circ D_i)).
\]

For a faithful distinguishing divergence, for example Umegaki relative entropy or sandwiched Rényi order α∈[1/2,∞],

\[
I_\alpha(i\to j)=0\iff J(\Phi_j)=J(\Phi_j\circ D_i)
\iff\Phi_j=\Phi_j\circ D_i.
\tag{A.1}
\]

The divergence may be infinite when support conditions fail; equality at zero remains the relevant property. Rényi order zero is not a faithful distinguishing test: full-support distinct states can both give zero D_0. It is not used to infer absence of influence.

The equality condition follows, for the sandwiched family in its data-processing range, by applying a distinguishing measurement and strict positivity of classical Rényi divergence; see [Müller-Lennert et al., Theorem 3 and its following discussion](https://arxiv.org/html/1306.3142). The α=1 and α=∞ endpoints have their usual continuous/max-relative interpretations.

**P A.1.** Under arbitrary factor-i interventions with finite ancillas and unrestricted compatible background preparations, (A.1) is equivalent to no controllable signal from i to j, and to

\[
\Phi_j^*(B)\in I_i\otimes B(H_{\bar i})
\quad\text{for every output observable }B.
\tag{A.2}
\]

*Proof.* Choi injectivity gives the second equivalence. Taking adjoints, Φ_j=Φ_jD_i is equivalent to Φ_j^*=D_i^*Φ_j^*. The fixed space of the depolarizing conditional expectation is precisely I_i⊗B(H_bar i). Such effects commute with every local intervention and cannot detect it, even with an ancilla. Conversely, absence of signaling under all factor-i unitary conjugations forces every pulled-back effect to commute with B(H_i); its finite-factor commutant is (A.2). If an effect has a nonzero component outside that commutant, duality and a suitable input state detect a changed expectation. Product preparations already span the operator space; restricting the background to one maximally mixed state is insufficient. ∎

For a fully retained unitary U, (A.2) reads [U†B_jU,A_i]=0. For a channel it concerns the actual UCP pullback, not an invented algebra generated by all effects. If only a gauge-constrained or smaller intervention family is available, replace the full factor commutant by that family's commutant and recheck faithfulness. Here a fixed-charge encoded logical factor realizes the stated complete factor controls. The operational causal-model literature already distinguishes quantum processes, typed interventions and causal graphs; see [Barrett–Lorenz–Oreshkov, §§3–4](https://arxiv.org/pdf/1906.10726).

**N.** The identity logical channel has Choi trace distance 3/4 from its erased channel and relative entropy log4. A replacer equals its own erasure. One-tick process matrices reveal precisely the two neighboring transport ports; coherent logical basis columns propagate as the identity along every tested controlled route of up to eight ticks. These are ideal synthetic process data, not finite-shot laboratory tomography. Exact zero cannot be certified experimentally from finite noisy samples without a model or an error threshold.

## A3. From measured edges to a partial order

Let events be typed intervention/readout occurrences, with a supplied integer grade t. An elementary detected edge always increases the grade. Define p≼_op q by the empty path or a finite directed path of such admissible links.

**P A.2 — order and operational realization.** Reachability is reflexive and transitive by empty paths and concatenation. It is antisymmetric because a nonempty path strictly increases t. Thus an acyclic graded history gives a partial order. For the closure to mean realizable end-to-end signaling, additionally require compatible concatenation: a received logical signal can be preserved and routed into the next link, necessary background registers can be independently prepared, and the control schedules do not conflict. The QCA's identity logical links and local chirality swaps meet these hypotheses. For general weak signal links, compatible measure-and-reprepare binary adaptors can suffice; nonzero edge witnesses with incompatible backgrounds alone do not. ∎

This distinguishes circuit dependency, measured direct influence, uncontrolled composite influence, controlled reachability, and a possible effective Lorentzian order. Dependency gives an upper constraint on influence. It need not give a nonzero net signal.

**N/P cancellation control.** Apply CNOT U and then U†=U. The intermediate A0→B1 commutator influence is 2/3, and B1→B2 influence is 1, while the net A0→B2 influence is zero because the whole channel is the identity. Resetting A at the intermediate event to a fixed logical state removes the cancellation; the initial A bit then changes final B with trace distance one. This is an encoded, charge-preserving example. It shows both why direct influence is not transitive and why an explicitly enlarged intervention class can realize its path closure.

**Correlation control.** A Bell pair has mutual information 2log2 but a local trace-preserving operation changes the remote marginal by zero. More generally, for a commuting remote effect B and a complete local instrument ΣK_r†K_r=I, ΣK_r†BK_r=B. A selected branch can change conditional remote statistics; its record must be communicated before it can carry a usable signal. Long-range reference-state correlations therefore do not add edges to the operational graph.

## A4. Exact checkerboard interval theorem

Index the measured path ports by integers only after identifying the neighbor chain. A route of n ticks consists of n steps ±1. A chirality swap permits any prescribed sequence. Therefore

\[
(x,t)\preceq_{op}(y,s)
\iff n=s-t\ge |y-x|,\qquad n-(y-x)\in2\mathbb Z.
\tag{A.3}
\]

*Proof.* If r,l are the nonnegative numbers of right and left steps, r+l=n and r−l=y−x. Solving gives the inequality and parity condition. Conversely their satisfaction gives integer r,l; execute r right steps and l left steps, swapping chirality at the transition if necessary. The same route transports an arbitrary encoded superposition, not only a classical occupation. ∎

Without interventions the right and left signals remain on the two null rays y−x=±n. The interval interior is a consequence of available routing, not of the unperturbed two-ray propagator. Adding a stationary one-tick memory would alter (A.3), so it is not silently included.

For endpoint events p=(0,0),q=(0,2L), chosen by site and tick records,

\[
D_L=\{(x,t):0\le t\le2L,\ |x|\le\min(t,2L-t),\ x\equiv t\pmod2\}.
\tag{A.4}
\]

The derived null coordinates u=(t+x)/2,v=(t−x)/2 identify D_L with the product order {0,…,L}². Its boundary consists of u=0,L or v=0,L; its size is (L+1)². The central tick section is V_L={(−L+2j,L):0≤j≤L}. Its neighbors are two microscopic links apart. The second checkerboard component is independent. Merging them is a change of operational coarse-graining, not an identity of exact event sets.

In this product-order example, intersections of principal intervals are empty or another rectangle/principal interval, and nested endpoint rectangles give nested operational intervals. In a general poset, intersections are order-convex but need not be principal: take p1,p2 below incomparable a,b, both below q1,q2. Then [p1,q1]∩[p2,q2]={a,b}, which is not an interval with comparable endpoints.

There is no unique foliation theorem. Every tick-level set is a maximal antichain, with cardinalities 1,2,…,L+1,…,2,1. The endpoint-exchanging reflection (x,t)↦(x,2L−t) singles out the middle level only after the symmetric endpoint choice and clock structure are supplied. Other antichains and tilted sections exist. Order alone neither assigns their observable content nor makes them equivalent spatial geometries.

## A5. Actual interval algebras and the limited time-slice statement

For the unperturbed shift, use a common time-zero CAR representation. A mode at event (x,t) pulls back to R_(x−t) or L_(x+t), including each flavor. Within D_L their characteristic labels are

\[
\{R_{-2v}:0\le v\le L\}\cup\{L_{2u}:0\le u\le L\}.
\]

The full central section contains exactly this same set, once each. Consequently the CAR algebra generated by the free event windows throughout D_L equals the full CAR algebra of the central window, in the same representation. This is equality of actual generators and embeddings, stronger than equality of dimensions. It concerns background Heisenberg evolution; the interventions used to discover reachability are not all inserted simultaneously into that reference evolution.

Physical access to a full retained regional window must be supplied. The collective U(1)-invariant algebra of that window differs from the join of independent onsite U(1)-invariant algebras. Taking a fixed-point algebra after forming a region is not generally the same as first taking each site's fixed points and then joining. C treats field, even, observable and vacuum representations separately. No fermionic graded commutant is replaced by an ordinary commutant without its twist/fixed-point hypotheses.

Other maximal antichains need not be time slices for this interval algebra. For t<L, the tick section has only 2(t+1) characteristic modes per flavor, whereas D_L has 2(L+1). The same issue occurs symmetrically near the future tip. The numerical audit verifies these strict containments and the central equality for L=2,4,6,8,16. A maximal antichain in a finite order is insufficient evidence for a physical time-slice property.

For a fully retained unitary process, the familiar output windows W†(B(H_I)⊗I)W are genuine algebras and obey the tensor-window inclusion/intersection relations. Compression by restricted inputs or readout need not. An explicit channel measures a qutrit basis and prepares a qubit with probabilities p=0,1/2,1. Its Heisenberg image is span{I,D}, D=diag(0,1/2,1). D² is outside that span: the Frobenius residual is 0.204124. The image has dimension two but generates a three-dimensional algebra. Substituting the generated algebra would grant unproved operations. This extends the WP6/WP7 warning with a minimal analytic control.

The central characteristic equality is a finite algebraic bridge. Cyclicity, separation, modular intersections and convergence are additional state/representation questions in C/E; they are not inferred from it.

## A6. Controlled continuum and coarse-graining statements

Give a measured link length unit a and tick duration τ, with a/τ=c fixed by one independent calibration in B. On one checkerboard component put T=a t/c and X=a x. At L=ell/a integer, the convex hull of the measured D_L is the usual flat 1+1 causal interval between (0,0) and (0,2ell/c). Every point of that hull is within sqrt2 a in the coordinates (cT,X) of a sampled event. Null boundaries and finite operational routes therefore converge geometrically under a→0 with ell fixed. This is a theorem for this supplied homogeneous path/tick process, not general manifold emergence from a finite poset.

Counting events with elementary spacetime cell weight 2a² gives 2a²(L+1)²→2ell², while section counts with weight 2a give a one-dimensional length limit. The powers two and one are consistent dimension diagnostics of the reconstructed grid. They do not derive a physical volume measure uniquely: the cell weighting and length/clock calibration remain explicit.

Arbitrary coarse-graining can destroy operational meaning. If the fine edges are a→b and c→d, with no path b→c, the coarse cell {b,c} produces apparent edges {a}→{b,c}→{d}. Their witnesses do not concatenate. Taking the coarse transitive closure invents a signal. A valid quotient therefore needs compatible representatives, a lumpability/simulation property or explicit intra-cell control. Merely aggregating parity cells and applying graph reachability is not a proof. Our scaling statement retains fine witnesses and uses geometric approximation, avoiding that quotient assumption.

Continuum causal-order reconstruction theorems start from suitable Lorentzian manifolds and causality/regularity assumptions. They do not imply that an arbitrary finite DAG is manifoldlike. Indeed arbitrary finite DAGs can be implemented by typed classical bit-processing circuits with independent wires, while branching orders, dimensions and antichain sizes can be unrestricted. [Hawkins–Markopoulou–Sahlmann, §§2 and 5](https://arxiv.org/html/hep-th/0302111) likewise starts with a locally finite causal order. Historical conformal/topological reconstruction results are identified in the source ledger with their access limits; none is used to bypass the explicit grid proof.

## A7. Hamiltonian tails and resolution limits

A continuous-time hopping chain supplies a different causal approximation. In its one-excitation sector H=−JΣ(|j+1><j|+h.c.), the transition probability over r links is

\[
P_r(t)=J_r(2Jt)^2.
\]

For every fixed r, its short-time series is nonzero for all sufficiently small positive t. Thus the infimum time of a nonzero signal is zero. An exact-nonzero criterion does not recover a finite front. This is compatible with [Nachtergaele–Sims, Theorem 1, equations (4–6)](https://arxiv.org/html/math-ph/0506030): the bound controls exponentially small commutators outside a cone; it neither makes them identically zero nor fixes a lower signal strength inside the cone. Its locality metric and interaction norm are hypotheses.

At r=16 and J=1, thresholds 10^−2,10^−4,10^−6 give first arrivals 7.35425,5.82398,4.82888. Threshold dependence is real at fixed lattice scale. Taking ε→0 first is the wrong order for a finite-speed front.

**P A.3 — a restricted joint-limit example.** Set r=d/a, J=c/(2a), with fixed d>0 and a sequence of integer r. Let ε_a=κr^−p, κ>0,p>2/3. Then the first threshold crossing tends to d/c.

*Proof.* Put z=ct/a. For z<r, the Bessel generating-function contour on radius expξ gives |J_r(z)|≤exp(−rξ+z sinhξ). Minimizing at coshξ=r/z gives an exponentially small bound for every fixed t≤(1−δ)d/c. It is eventually below any polynomial threshold. For the needed lower estimate, J_r(r)=π^−1∫_0^π cos[r(θ−sinθ)]dθ. Rescale θ=r^−1/3s. On a fixed rescaled compact interval the phase converges to s³/6. Integration by parts outside θ=Rr^−1/3 bounds the rescaled oscillatory tail by a constant times R^−2, uniformly for large r; the endpoint at π contributes O(r^−2/3) after rescaling. Let r→∞ and then R→∞. The limiting integral is π^−1∫_0^∞cos(s³/6)ds=2^(1/3)Ai(0)>0. Hence J_r(r)=2^(1/3)Ai(0)r^−1/3+o(r^−1/3), and P_r(d/c)∼0.20008384r^−2/3 exceeds ε_a eventually. The earliest crossing is squeezed between (1−δ)d/c and d/c for every δ>0. ∎

The code checks the exterior bound and, for ε=.1/r, gives normalized arrivals 0.89321,0.92473,0.94767,0.96402,0.97549,0.98343 for r=16,…,512. Other powers 1.5 and 2 are retained. The limit is conditional on the stated threshold scaling, not universal threshold independence. A finite sampling implementation needs error o(ε_a); bounded Bernoulli concentration requires order ε_a^−2 log(M/ζ) trials for M tests and confidence 1−ζ, and time-grid resolution must vanish. Finite boxes must avoid reflections over the propagation duration. Point preparations access increasingly high momentum; a bounded-energy continuum claim would additionally require a controlled smearing scale a≪b≪d and an energy/access specification. No such general energy-constrained influence theorem is claimed here.

**Gate 1:** passed for the explicit controlled QCA under supplied acyclic incidence/ticks and access. Its interval geometry has a controlled 1+1 grid limit. General emergence of causal order, a unique section, an arbitrary-dimensional manifold, or a modular vacuum is not established by A.
