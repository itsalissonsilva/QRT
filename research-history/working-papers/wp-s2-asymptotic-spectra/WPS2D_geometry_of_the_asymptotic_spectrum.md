# WP-S2D — Geometry of the asymptotic spectrum

28 November 2026. The evaluation representation gives a genuine metric on asymptotic resource classes. Its physical spacetime interpretation and an independently selected spectral ensemble remain unresolved.

## D1. Functional representation

For nonzero T, define f_T(F)=ln F(T) on X=Δ(S_V). Since 1≤F(T)≤R(T), f_T is continuous and bounded. The complete evaluation map has

\[
 f_{T\otimes U}=f_T+f_U,\qquad
 f_{T\oplus U}=\log(e^{f_T}+e^{f_U}).
\]

The ordinary evaluation T↦F(T) is a semiring map into continuous functions with pointwise operations. The logarithmic version has a positive cone order and a log-sum-exp operation. Its image is not automatically a vector space or a convex set. Taking a linear span or convex hull supplies a different object.

The spectrum itself is generally not closed under arithmetic or geometric averaging. If F≠G and H=(F+G)/2, choose T with F(T)≠G(T). Then

\[
 H(T^2)-H(T)^2=(F(T)-G(T))^2/4>0.
\]

Thus H is not multiplicative. Geometric mixtures preserve products but fail direct-sum additivity, as C proves. This distinguishes the original spectrum, convex sets of measures on it, and convex hulls of its finite evaluation profiles.

**Current literature update.** [Vrana–Zuiddam, Theorem 1.1 and §3.5](https://arxiv.org/html/2611.34664v1) prove contractibility and path-connectedness for the spectrum of complex fixed-order tensors k≥3. A single tensor's evaluation image is the closed interval between asymptotic subrank and rank. This is stronger than the inherited “topology unknown” description. It does not imply convexity of joint evaluation images, connectedness of a prescribed geometric fiber, differentiable structure, or a canonical Riemannian metric. It is a recent imported preprint result, not established by this package's numerics.

## D2. A finite resource metric and its operational meaning

**P D.1.** On nonzero tensors define

\[
 d(T,U)=\sup_{F\in X}|\ln F(T)-\ln F(U)|.
\]

This is a finite pseudometric, bounded by max{ln R(T),ln R(U)}. It vanishes exactly when T and U are mutually asymptotically restrictable. It therefore descends to a metric on that quotient. Moreover, for V≠0,

\[
 d(T\otimes V,U\otimes V)=d(T,U),\quad
 d(T\otimes V,U\otimes W)\le d(T,U)+d(V,W),
\]

\[
 d(T\oplus V,U\oplus V)\le d(T,U).
\]

*Proof.* The first assertions are the sup norm and spectral duality. Common tensor factors cancel pointwise after logarithms. For direct sums, a↦ln(e^a+e^c) has derivative in [0,1], so it is 1-Lipschitz. ∎

This is a logarithmic variant of the existing asymptotic-spectrum-distance framework, not a new general metric idea; see [de Boer–Buys–Zuiddam, §1.5 and Appendix A](https://arxiv.org/html/2404.16763). The tensor-cancellation formula follows specifically from taking logarithms.

For the directed expression D(T,U)=sup_F ln(F(U)/F(T)), the triangle inequality holds but D can be negative: T=2,U=1 gives −ln2. Its positive part has a precise **currency assistance** interpretation in bits:

\[
 c(T\to U)=\max\{0,\sup_F[\log_2F(U)-\log_2F(T)]\}.
\]

It is the infimum GHZ currency rate needed alongside n copies of T to obtain n copies of U under the asymptotic restriction convention. The interpretation follows by applying duality to rational block rates and taking limits. It is not the ordinary copy conversion rate. That rate uses inequalities m ln F(U)≤n ln F(T); when the denominators are positive its candidate dual formula involves inf_F ln F(T)/ln F(U), with endpoints handled by inequalities and the conversion convention stated explicitly.

These are metrics on **resources**, not on spacetime events. To obtain physical geometry one needs an independently defined map from events/regions to resource classes and a theorem relating this distance to their operational separation. No such identification is presumed.

## D3. Finite probes, ensembles, and identifiability

For probe tensors T_1,…,T_m, the map F↦(ln F(T_j)) embeds only the quotient visible to those probes. Its compact image is generally curved/nonconvex. Adding probes refines the quotient. All probes together separate spectral points by definition; a finite set need not do so. The generator probes identify the restriction to A_V but can leave an entire fiber.

For a probability measure ν on X,

\[
 \Phi_\nu(T)=\int\ln F(T)d\nu(F)
\]

is tensor additive and monotone. Its exponential is generally superadditive on direct sums, with exactly the KL defect of C.4 applied to a(F)=F(T), b(F)=F(U). Equality requires a constant relative evaluation across the ensemble. This is an ensemble valuation, not a new point. A probability measure does not become physical merely by living on X.

A task can specify a continuous objective L(F) and select argmax_(Δ_p)L, a nonempty compact set when the fiber is nonempty. Identification of one point additionally needs uniqueness; stability needs more than compactness. When p varies, C gives closed-graph/subnet stability but not a canonical continuous selector.

## D4. Variational corners and large-copy limits

On four parties, the wire E_12 has log_2F(E_12) in [0,1], attaining both endpoints at flattening points (a spectator singleton cut and a separating cut). Therefore

\[
 \max_F\lambda\log_2F(E_{12})=\max(0,\lambda).
\]

The maximizing set changes at λ=0. This is an exact variational nondifferentiability, with a declared external objective parameter. It is not evidence of a thermodynamic phase transition or a differentiable tensor trajectory. Likewise,

\[
 \lim_{n\to\infty}n^{-1}\log F(T^{\otimes n}\oplus U^{\otimes n})
 =\max\{\log F(T),\log F(U)\}
\]

is a tropical limit of coherent alternatives. It introduces neither spatial coarse-graining nor hydrodynamic conservation laws.

Gate 5 is achieved only as resource geometry with a precise conversion interpretation. The requested physical relation to operational spacetime is conditional, so the physical gate is not marked passed in the synthesis.
