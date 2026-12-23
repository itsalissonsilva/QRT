# WPM-B — General operational causality

28 November 2026. **Result:** WP-M generalizes the WP8/WP14A influence theorem to arbitrary von Neumann algebras and restricted (gauge-constrained) intervention classes (B.1–B.2). It derives a partial order from relayed reachability with explicit compatibility conditions (B.3). It proves a robustness statement that gives "effective definite order" a precise meaning (B.4), characterizes when coarse-graining invents paths (B.5), and proves that **no locally finite operational order is a manifold in its own interval topology** (B.6). Causal-order reconstruction theorems (Hawking–King–McCarthy, Malament, Levichev, Kronheimer–Penrose) were checked in primary review text. Every one of them assumes that both sides are already spacetimes. Proofs are in [WPM_proofs.md](WPM_proofs.md), Part B.

## B1. Operational influence beyond tensor factors

**Theorem B.1.** For a normal UCP Heisenberg map \(T:\mathfrak B_j\to\mathfrak A\) and an input site with algebra \(\mathfrak A_i\subset\mathfrak A\), the following are equivalent:
- absence of influence under all unitary interventions in \(\mathfrak A_i\);
- \(T(\mathfrak B_j)\subset\mathfrak A_i'\cap\mathfrak A\);
- vanishing of every faithful divergence between intervened and unintervened outputs, over a separating family of input states.

When a normal conditional expectation \(\mathcal E_i\) onto \(\mathfrak A_i'\cap\mathfrak A\) exists, these are also equivalent to \(T=\mathcal E_iT\). That is the erasure form, and it reproduces WP8/WP14A's
\[
\widetilde D_\alpha\big(J(\Phi_j)\,\big\|\,J(\Phi_j\circ\mathcal D_i)\big)=0\iff\Phi_j=\Phi_j\circ\mathcal D_i
\]
for tensor factors.

What generalizes and what does not:
- **Heisenberg commutant criterion: universal.** It needs no tensor factorization, no Choi matrix and no density matrices. It applies verbatim to type III regional algebras of QFT.
- **Erasure/Choi form: type I only.** Normal conditional expectations onto commutants of type III local algebras generally do not exist (standard result, flagged \(L^*\)). The divergence formulation survives only as "for all states in a separating family".
- **Algebraic relative entropy.** Araki relative entropy and the von Neumann-algebraic sandwiched Rényi divergences are faithful, so they can serve as the quantitative witness. The equality theorem needs only faithfulness.

**Proposition B.2 (gauge-constrained interventions).** If tensor-factor erasure is forbidden by a gauge constraint, the admissible interventions are \(\operatorname{Ad}\mathcal U(\mathfrak A_i^G)\). Absence of influence is then \(T(\mathfrak B_j)\subset(\mathfrak A_i^G)'\cap\mathfrak A\), which is strictly weaker in general. Example: for one fermionic mode, the local number \(n_i\) cannot be influenced by charge-preserving operations at \(i\) alone, but it can be influenced by charge-changing ones, or by charge-preserving operations that include another site. The intervention class is therefore part of the operational data, never a convention to be fixed after the fact. For Lindbladian intervention classes \(\mathcal L(x)=-\sum_k[J_k,[J_k,x]]\), the fixed-point algebra is \(\{J_k\}'\) (WP11), so B.2 computes their influence relation exactly.

## B2. From influence to order

The five notions in the brief stay distinct:

| Notion | Definition | Transitive? | Antisymmetric? |
|---|---|---|---|
| Circuit dependency | Wiring path in \(\mathcal C\) | Yes | If acyclic |
| Direct controllable influence | Witnessed link (B.1/B.2) | **No** (WP14A CNOT–CNOT; subsystem example below) | — |
| Uncontrolled propagation | Nonzero net effect without interventions at intermediate events | No | — |
| Relayed reachability \(\preceq\) | Chains of witnessed links with admissible relays (B.3) | Yes | Yes, given a grading |
| Effective coarse-grained order | Induced on cells (B.5) | Yes | Only under B.5(b) |

*Subsystem non-transitivity.* Let \(i\) influence only the first register of a two-register output \(j=(j_1,j_2)\), and let \(j_2\) alone feed \(k\). Then \(i\to j\) and \(j\to k\) are witnessed, but there is no influence \(i\to k\). Direct influence between coarse systems is not transitive.

**Theorem B.3.** Events carry a supplied grading \(t\), and witnessed links increase \(t\). Relayed reachability is a partial order. Under the relay condition (R) — any two consecutive witnessed links can be concatenated by an admissible intermediate intervention — it coincides with realizable end-to-end influence through relays. Without (R) it does not. **Acyclicity comes from the supplied grading, not from correlations.** No theorem here derives an arrow of time.

**Proposition B.4 (effective definite order).** Influence strengths are 2-Lipschitz in the cb-norm distance between processes. A process \(\varepsilon\)-close to a graded circuit therefore inherits every link of strength \(>2\varepsilon\). This is the only sense in which WP-M claims emergence of definite order "in suitable regimes". Processes far from every definite-order circuit, such as quantum-switch-type indefinite-order processes, are outside B.3, and no universality is claimed.

## B3. Operational causal intervals

For \(p\prec q\) put \(I(p,q)=\{x:p\preceq x\preceq q\}\). From the order axioms alone:
- **Inclusion.** \(p'\preceq p\prec q\preceq q'\Rightarrow I(p,q)\subset I(p',q')\).
- **Order convexity.** Intervals are order-convex. Intersections of intervals are order-convex, but in general they are not intervals. In Minkowski space they are diamonds; in a general poset they need not be.
- **Causal complements.** Take \(\perp\) to be incomparability. \(R\mapsto R^{\perp\perp}\) is a closure operator, and the closed sets form a complete ortholattice (\(R\cap R^\perp=\emptyset\) because \(\perp\) is irreflexive). Orthomodularity is **not** automatic. Casini proved it for spacetimes (abstract inspected); for general posets it is an extra property.
- **Local finiteness, boundaries, antichains, refinement.** Local finiteness (finite intervals) is the causal-set case. Boundary events of \(I(p,q)\) are those with a covering relation leaving the interval. Maximal antichains of \(I(p,q)\) exist (Zorn), but they are many and none is distinguished by order alone. Directed refinement is a sequence of orders with order embeddings. Compatibility with coarse-graining is B.5(b).

**Theorem B.6 (impossibility).** A locally finite order whose interval topology contains a point inside an open interval is not a manifold of positive dimension: \(T_1\) plus finite open intervals makes such points isolated. **An abstract order interval is not a Lorentzian diamond, and no locally finite operational order is manifoldlike by itself.** Manifoldlikeness is a property of a limit, a sequence or an embedding.

**Proposition B.5 (coarse-graining).** Coarse cells containing an entry event and an exit event with no internal relay invent spurious paths (control 3). If every cell is internally relayed and cells are grade-separated along links, the induced relation is a faithful partial order.

## B4. Continuum causal reconstruction: four distinct steps

| Step | What is needed | Status in WP-M |
|---|---|---|
| 1. Order from processes | Grading, intervention class, relays | **Derived** (B.3) |
| 2. Manifoldlike continuum | A sequence/limit hypothesis; never a locally finite order (B.6) | **Hypothesis** (O4 in the ledger). No intrinsic sufficient condition is proved for general posets; the causal-set Hauptvermutung is a conjecture |
| 3. Conformal Lorentzian metric | The order is that of a distinguishing spacetime | **Imported uniqueness**: Malament (chronological bijection of distinguishing spacetimes ⇒ homeomorphism ⇒ smooth conformal isometry by HKM/Hawking), Levichev (causal bijections), Kronheimer–Penrose/Minguzzi (Alexandrov topology = manifold topology ⇔ strong causality) — Minguzzi, *Living Rev. Relativ.* 22 (2019) 3, Thms 4.60–4.65, 4.75 (inspected) |
| 4. Metric scale and volume | A counting measure, clock (time separation \(\tau\)), or modular/spectral calibration | **Not determined by order**: \(\Omega^2g\) has the same causal relations (B.7) |

**These reconstruction theorems are uniqueness theorems between spacetimes.** Every hypothesis in step 3 presupposes that the order *is* a spacetime order (smooth manifold, \(C^r\) Lorentz metric, distinction). They cannot be used to infer manifold emergence from an arbitrary discrete order. Malament's own example shows that distinction cannot be weakened to future or past distinction. Lorentzian length spaces (Kunzinger–Sämann, Def. 2.8, inspected) give a synthetic setting, but it already carries a metric \(d\) and a time separation \(\tau\), i.e. step 4 data.

**Intrinsic conditions and their status.** The following are *sufficient mathematical assumptions* or *diagnostics*. None is derived here from quantum relational dynamics:
- Hausdorff Alexandrov topology (⇔ strong causality, once a spacetime is given);
- causal distinguishability;
- order density;
- local interval structure;
- dimension estimators (which need a counting/volume identification);
- continuity of causal automorphisms;
- local causal completeness;
- a compatible counting measure.

What WP-M *does* derive physically (H.1) is the following. In any 1+1 net that is a tensor product of nontrivial chiral nets, the relayed operational order is exactly the Minkowski causal order: direct influence runs only along light rays (Huygens), and timelike reachability needs relays. That derivation is conditional on the continuum net being given.

## B5. Answers delivered to the synthesis

Q1–Q4 are answered from B.1–B.7 in [the final synthesis](WPM_final_synthesis.md). Negative controls 1–5 are certified in the [negative-control ledger](ledgers/negative_control_ledger.md).
