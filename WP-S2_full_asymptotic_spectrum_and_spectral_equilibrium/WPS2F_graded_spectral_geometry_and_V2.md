# WP-S2F — Graded spectral geometry and V₂

28 November 2026. **Result:** a general bounded-currency obstruction to a nontrivial positive coefficientwise-monotone grading, plus an audit of the surviving pointwise/geometry-enriched alternatives. No independent spectral construction of four-dimensional area is obtained.

## F1. A stronger, precisely scoped obstruction

**P F.1 — bounded-currency graded rigidity.** Let S be a unital preordered semiring such that for every a∈S there is n∈N with a≤n. Let

\[
 \mathcal F:S\longrightarrow\mathbb R_{\ge0}[[t]]
\]

be a unital semiring homomorphism, monotone for the **coefficientwise order** on formal power series. Then every positive-degree coefficient of every F(a) vanishes. The same conclusion holds for nonnegative polynomials and any nonnegative multigrading with constants in degree zero.

*Proof.* Unital additivity forces F(n)=n. From a≤n, monotonicity gives [t^j]F(a)≤[t^j]n=0 for j>0. Nonnegativity gives the reverse inequality. ∎

The ordinary tensor semiring has a≤R(a), so this applies immediately. It is independent of length homogeneity. The proof also shows that any scalar higher coefficient which is itself monotone and zero on the integer currency must vanish, if it is nonnegative. This is an elementary general proposition derived here, without a historical novelty claim.

This excludes a broad natural interpretation of “graded Strassen point”, but **not** all graded resource theory. At least one premise must change: coefficientwise order, ordinary integer boundedness, the target positivity, or the unital/additive normalization. A degree-bearing currency in a different preorder is a substantive new theory. Pointwise order on functions of t does not imply coefficientwise order and evades the proposition.

## F2. Derivatives of genuine points

For a differentiable family F_t with fixed domain and spectral normalization, define D_j(T)=(∂_t^jF_t(T))|_(t=0)/j!. Differentiation gives

\[
 D_j(T\oplus U)=D_j(T)+D_j(U),\quad
 D_j(T\otimes U)=\sum_{a+b=j}D_a(T)D_b(U).
\]

For j>0, D_j(n)=0. These identities provide a formal Taylor homomorphism when an analytic family exists, but they do not supply positivity, coefficientwise monotonicity, or length-degree j. F.1 explains why the strong combination cannot work with ordinary restriction.

There is an explicit sign control within the singleton family. Set θ(t)=(1/3+t,1/3,1/3−t) for sufficiently small |t|. On D_12(2), F_t=2^(2/3+t), whose first derivative is positive. On D_23(2), it is negative. On Δ_123(n), every positive derivative is zero. A positive derivative on D_12 contradicts monotonicity of that derivative under D_12(2)≤Δ_123(2). Thus even a smooth path of genuine points does not differentiate into a positive resource monotone.

## F3. Retained geometric V₂ and the composition dictionary

For a Euclidean four-dimensional triangulated manifold, with the WP4C boundary conventions,

\[
 2\pi\left[\sum_{\sigma^4}V_2(\sigma^4)-\sum_{\sigma^3}V_2(\sigma^3)+\sum_{\sigma^2}V_2(\sigma^2)\right]
 =\sum_{h\in\mathrm{int}}A_h\epsilon_h+\sum_{h\in\partial}A_h\psi_h.
\]

Nonmanifold links require the Euler-link modification already established in WP4C. This is a geometric identity, not a physical action selection.

The Wills generating polynomial W_t(K)=Σ_jV_j(K)t^j is multiplicative under orthogonal Cartesian products. Two segments provide the decisive check:

\[
 (1+at)(1+bt)=1+(a+b)t+ab t^2.
\]

Their individual V₂ vanish while the rectangle has area ab. An additive logarithmic degree-two price cannot obey this product dictionary. Squaring V₁ has the right degree but gives (a+b)^2, not ab, and fails the valuation structure. F.1 shows why moving to a positive coefficientwise Strassen target does not automatically fix the issue either. The symbolic output records this calculation.

Products of scalar prices also carry cross terms under tensor composition:
(P+Q)^2=P²+2PQ+Q². Mixed valuations require a bilinear pairing and the appropriate Minkowski or Cartesian operation. Neither is selected by the unplaced tensor semiring. A reconstruction from all simplex edge lengths can certainly compute V₂, but it is the supplied geometric baseline explicitly excluded from the stronger gate.

## F4. Modular generating functions survive in their changed domain

WP5F uses positive contractions a, block sum and tensor product:

\[
 M_a(t)=\operatorname{Tr}a^{1-t}=\sum_{j\ge0}\frac{t^j}{j!}\operatorname{Tr}[a(-\log a)^j].
\]

Its positive coefficients obey convolution. Pointwise monotonicity for 0<t<1 under a declared unital trace-preserving mixing order does not yield coefficientwise monotonicity. The inherited control p=(.9,.1)→(.5,.5) decreases c₂ from about .27009 to .24023. A normalized state class is not closed under unweighted block sum. This is not a counterexample to F.1 because its order does not have the required coefficientwise rank bounds.

For a faithful finite dichotomy, Δ_(σ|ρ)=L_σR_(ρ^−1) and

\[
 Q_\alpha^P=\langle\rho^{1/2},\Delta_{\sigma|\rho}^{1-\alpha}\rho^{1/2}\rangle.
\]

Relative logarithmic moments can have either sign; they are not automatically a positive graded object. The complete scalar measure still loses operator directions and the observable net. Sandwiched powers have their own spectrum under the PVW preorder. Neither absolute nor relative modular coefficients have a derived length dimension or an area interpretation.

## F5. Can multipartite spectra supply affine incidence?

The WP9 triangles (1,1),(−3,1),(1,−3) and (1,1),(−1,2),(2,−1) have identical vertex signs for the coordinate cuts; only the first contains their intersection. If an encoding retains only these signs and shared-label tensors attached to them, the abstract tensor resources are identical. **Every** spectral evaluation, including genuinely multipartite ones, is then identical. A richer function cannot recover information discarded before its input is formed.

This is a conditional data-processing obstruction, not a theorem that no physically enriched tensor can encode affine information. Full state/process tomography, response to calibrated probes, or actual affine wall values might encode it. No example here shows that the standard quantum functionals alone recover offsets, oriented intersections or higher-codimension incidences. Their moment polytopes live in marginal-eigenvalue space, not automatically in the physical affine chart.

Normalized geometric fibers also obey Δ_(λx)=Δ_x while V₂ scales by λ². Therefore a rule using only that normalized fiber cannot output an absolute V₂ without an external scale. Adding W fixes this scale issue but does not establish the required area valuation or its composition.

**Gate 7:** a rigorous obstruction identifying missing algebraic structure is obtained. The positive construction of a physically motivated degree-two spectral valuation is not obtained. Higher-degree physical success Level V is not claimed.
