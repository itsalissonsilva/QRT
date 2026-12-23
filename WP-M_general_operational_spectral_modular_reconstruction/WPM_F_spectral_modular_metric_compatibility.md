# WPM-F — Spectral–modular metric compatibility

28 November 2026. **Result.** A compatibility theorem (F.2) in the flat modular phase: if the price selection is covariant under the modularly reconstructed Euclidean symmetries of a section, and spectral distances are route-additive (a length metric), then genuine spectral geometry equals the modular spatial metric up to **one** global constant. No position- or direction-dependent fitting is involved. The theorem comes with:
- a precise statement of what section data determine (F.3);
- a proof that Euclidean embeddability is insufficient (snowflake control);
- an account of why it explains WP14's homogeneous-line agreement and the failure of inhomogeneous tariffs.

No realization with genuine Strassen geometry in spatial dimension \(n\ge2\) is constructed. F.2 is a conditional theorem (M5-type) without an \(n\ge2\) instance. Proofs are in [WPM_proofs.md](WPM_proofs.md), Part F.

## F1. The spectral structure and what localization can supply

The resource structure is the Strassen preordered semiring \((\mathcal S,\oplus,\otimes,\preceq)\). Its asymptotic spectrum \(\Delta(\mathcal S)\) consists of monotone normalized semiring homomorphisms. Shared-label generators satisfy \(F(D_S(q))=q^{p(S)}\), with compatible fibers
\[
\Delta_p=\{F\in\Delta(\mathcal S):F(D_S(q))=q^{p(S)}\ \forall S,q\}.
\]
WP-S2C showed it suffices to impose \(q=2\), that every compatible extension has the same restriction to the generated subsemiring, and that the extension problem is exactly a polynomial-preorder test (Strassen's extension theorem as stated in Wigderson–Zuiddam Thm 4.16). For a Euclidean configuration, \(p(S)=V_1(\operatorname{conv}S)/V_1(\operatorname{conv}V)\) has a compatible family over every field (EG Thm 1.1). If a whole Euclidean flat embeds in a compatible spectral space, these prices are *forced* (EG 5.3, recorded in WP-S2C; not re-inspected here).

**What operational localization can and cannot supply.**
- *It can supply party labels.* Operational regions (or their split type I factors) serve as the parties. A family of von Neumann algebras does **not** automatically define a Strassen semiring: type III local algebras have no finite tensor factors.
- **Proposition F.4 (structural; relies on standard split theory, \(L^*\)).** Under the split property, intermediate type I factors \(\mathcal A(O)\subset N_O\subset\mathcal A(\hat O)\) exist. For mutually separated regions, \(\bigvee N_{O_i}\cong\bigotimes B(\mathcal K_i)\). Finite shared-label resources can therefore be defined on these factors.
- **What must be specified independently:**
  - the allowed transformations (e.g. LOCC relative to the \(N_{O_i}\));
  - the tensor product (spatial, provided by split);
  - coherent direct sums (block alternatives);
  - the preorder (asymptotic restriction under the allowed maps).
- None of these follows from the net alone. Choosing the \(N_O\) covariantly (the canonical Doplicher–Longo choice depends only on \(\Omega\) and the algebras) is what later makes symmetry transfer possible.

## F2. Selecting spectral geometry

The established result that **full fiber uniqueness is unnecessary** is retained. Geometric observables depend only on the generator values \(p(S)\), and those are common to every point of \(\Delta_p\).

| Selection mechanism | Physical? | Geometric status |
|---|---|---|
| Physical resource costs: same-process Bell sources, channel-use budgets (WP14B) | Yes | Genuine fiber point; selected geometry depends on the tariff |
| Multipartite preparation relationships | Yes | Constrains \(p(S)\) for \(|S|\ge3\) |
| Information-flow cuts / laminar walls | Yes (positive weights on noncrossing cuts) | Genuine completions (WP-S2C C.3, upper quantum functional) |
| Arrival walls | Yes | Global walls on \(S^3\) give \(4\pi R\), not Regge \(3\pi R\) (WP10; preserved) |
| Compatible regional restrictions | Consistency condition | Necessary, not selecting |
| Scale cocycles | Calibration | Fix units only |
| Operational distances (arbitrary communication metrics) | — | **Not** spectral in general: graph distances fail the four-point condition (crossing square, WP-S2C); arbitrary averages of flattening ranks fail \(\oplus\)-additivity (WP10.0); both preserved |

The *physical* issue is that different tariffs on one process select different geometries (control 20). F.2 identifies the condition under which the selection is forced to agree with modular geometry: **covariance under a symmetry that both reconstructions see.**

## F3. Spectral geometry versus modular conformal geometry

What each side determines:
- **Causal order** gives at most a conformal class (B.7).
- **Modular data** give the same conformal data as diffeomorphisms. The diamond modular flow is a conformal flow and does not change under \(g\to\Omega^2g\). In the flat phase, though, modular data reconstruct the Poincaré group, which fixes the flat metric up to one constant.
- **A spatial metric on one section** fixes the conformal factor on that section only.

**Proposition F.3.** A family of section metrics \(h_\alpha\) is realized by a single \(g\in[g]\) iff each \(h_\alpha\) is in the induced conformal class and the factors agree on overlaps. Then \(g\) is unique on the union and free elsewhere. With one section, \(\Omega\) and \(\partial_n\Omega\) off \(\Sigma\) (hence the extrinsic curvature) are free. **Clock, normal direction and evolution data** (lapse/shift) are additional.

**What the spectral sector adds.**
- (a) Ratios of spatial lengths and their intrinsic curvature on the sections where resources are defined (WP-S2, WP12). These are absent from causal and modular data whenever no symmetry fixes the conformal factor, i.e. in any curved or non-symmetric phase.
- (b) It does **not** supply an absolute scale. Prices are dimensionless ratios with \(p(V)=1\).
- (c) It does not supply lapse, shift or spacetime volume unless resources are defined on spacetime regions with a clock.

If compatible spectral metrics are given on a covering family of sections and are cocycle-consistent, the conformal factor and hence \(g\) are fixed (F.3). Whether a physical relational system supplies such a family is open.

## F4. The compatibility theorem

**Lemma F.1.** A Euclidean-invariant metric on \(\mathbb R^n\) is \(f(|x-y|)\) with \(f\) subadditive. If it is a length metric, \(f(t)=\kappa t\).

**Theorem F.2 (flat phase).** Assume:
- (F-a) modular reconstruction gives a flat Lorentzian structure with a section \(\Sigma\cong\mathbb R^n\) carrying the reconstructed Euclidean group, so \(g_{\rm mod}\) is fixed up to one constant;
- (F-b) the modular symmetries act on the resource structure by preorder-preserving semiring automorphisms that relabel parties;
- (F-c) the physical price selection is covariant;
- (F-d) the spectral pairwise distance is a length metric inducing the manifold topology.

Then
\[
h_{\rm spec}=\lambda^2\,g_{\rm mod}\big|_\Sigma\qquad\text{(one constant }\lambda>0).
\]
With the EG flat-embedding hypothesis, \(p(S)=V_1(\operatorname{conv}S)/V_1(\operatorname{conv}V)\).

**Independence of the two reconstructions.**
- \(g_{\rm mod}\) comes from modular groups of anchor algebras (E.2–E.4).
- \(h_{\rm spec}\) comes from resource costs selected by \(\nu\).
- The only link is (F-b)–(F-c): the modular unitaries \(U(g)\) fix \(\Omega\) and map regional algebras covariantly, so they map resource preparations to resource preparations.

That link is physical: a common symmetry, not a common fitted geometry. The single constant converts units. **No position-dependent or direction-dependent fit appears anywhere.**

**Necessity of each hypothesis.**
- **(F-c):** a tariff \(d(x,y)=|\varphi(x)-\varphi(y)|\) with nonlinear \(\varphi\) is a length metric on the line but not translation-invariant. The code check C6 gives unequal unit steps (1.252 versus 1.020). This is exactly WP14's failing inhomogeneous tariff.
- **(F-d):** the snowflake \(f(t)=\sqrt t\) is Euclidean-invariant and isometrically Hilbert-embeddable (C6: centered Gram matrix PSD to \(10^{-16}\)). It is not a length metric (refined segment lengths \(\sqrt N\)). Spectral four-point or Euclidean-embedding tests alone therefore cannot force agreement.
- **(F-a):** without a symmetry group (curved phases), F.2 has no content, and F.3 is all that remains.
- **(F-b):** a resource structure whose free operations are not covariant (e.g. a preferred lattice of resource ports) can break invariance even for an invariant state.

**Application to WP14.** \(n=1\): translation covariance of homogeneous Bell-source/channel-use services is (F-c). Route additivity of line services is (F-d). F.2 then forces \(d_{\rm spec}=\lambda|x-y|\), which is WP14B's "one calibration" result. The general theorem also explains why inhomogeneous tariffs and delay controls fail.

## F5. Status

**M5 is reached as a conditional theorem.** F.2 is an independently justified compatibility theorem in the flat phase. It is not realized for \(n\ge2\) by any model with genuine Strassen geometry built from the same operational processes. In \(n=1\) it is realized (WP14) but is geometrically weak: every 1D metric is conformally flat, and curvature compatibility is empty. Controls 19–22 are certified in the [negative-control ledger](ledgers/negative_control_ledger.md).
