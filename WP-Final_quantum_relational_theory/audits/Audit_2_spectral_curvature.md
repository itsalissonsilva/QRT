# Audit 2 — Spectral curvature and variational geometry

28 November 2026. **[D,L,C] Disposition:** canonical III is retained with a fully proved general-dimensional geometric identity; only its d=3 specialization is a linear valuation of degree-one genuine prices. Canonical IX is retained as a geometric first-variation theorem conditional on an independently established common spectral/Regge curvature measure. No entropy or gravity equation enters its proof.

## 1. Exact normalization and topology

**[L]** Use Steiner normalization Vol_d(P+tB)=Σ_j κ_(d−j)V_j(P)t^(d−j), κ_2=π. The freshly inspected normal-cone formula gives, for a Euclidean d-simplex and a codimension-two hinge h,

\[
V_{d-2}(\sigma^d)=\frac1{2\pi}\sum_{h\subset\sigma}v_h(\pi-\theta_{h\sigma}),\quad
V_{d-2}(\sigma^{d-1})=\tfrac12\sum_{h\subset\sigma}v_h,\quad
V_{d-2}(h)=v_h.
\]

**[D]** For a finite pure simplicial d-complex, d≥2, with nondegenerate Euclidean metrics agreeing on common faces, each hinge link is a graph. Write f_h and t_h for its vertex and edge counts, so χ(lk h)=f_h−t_h. Collecting coefficients proves

\[
2\pi\sum_{k=d-2}^{d}(-1)^{d-k}\sum_{\sigma^k}V_{d-2}(\sigma)
=\sum_hv_h\left[2\pi-\pi\chi(\operatorname{lk}h)-\sum_{\sigma^d\supset h}\theta_{h\sigma}\right].
\]

**[D]** Circle links yield ε_h=2π−Σθ and interval links yield ψ_h=π−Σθ. A PL manifold with boundary supplies these link conditions. No global Euclidean embedding or orientation is needed. The conditions concern actual links: χ alone is not a manifold test. For nonmanifold links the Euler-link identity still holds, but replacing every boundary-like hinge by π−Σθ is generally false.

**[D,L]** The general-dimensional formula is classical integral/Regge geometry expressed in reconstructed intrinsic data. It is not a new d≥4 tensor spectral homomorphism. V_(d−2) has degree d−2. For d=3, V1(face) is a calibrated shared-label price under the genuine geometric fiber hypothesis. For d≥4 the Gram metric determines the higher valuation nonlinearly; that reconstruction loses the claimed linear tensor-price interpretation.

## 2. Precise corrections to inherited wording

| Original location | Replacement and reason | Impact |
|---|---|---|
| WP3B §2.3 Theorem R says “3D simplicial complex” without link hypotheses | **[D]** Use the Euler-link formula for an arbitrary pure complex; use the interior/boundary Regge formula only with circle/interval links. Two tetrahedra sharing only one edge have a disconnected two-interval link. | Prevents a false boundary coefficient. WP4C and WP9D already contain the correction. |
| WP3B §2.3 “Flat complexes … S_spec=V1(region)” | **[D]** For a convex embedded region this is its ordinary V1. A nonconvex polyconvex union uses the additive valuation extension, not the mean width of its convex hull. | The L-prism example in WP3B §1.2 itself distinguishes 5 from 4.707…. |
| WP3B §2.3 “4D excluded” | **[O,D]** Excluded for a fixed linear combination of degree-one prices on all dilations. Nonlinear Gram reconstruction and the V2 alternating identity remain possible; WP4C proves them. | Keep the homogeneity no-go in its exact scope. |
| WP3B §2.1 calls positive log spectral value a free energy | **[D]** Log-sum-exp is an algebraic analogy. Ordinary free energy is −β^−1 log Z, with an independently defined measure and β. Neither action, partition function nor entropy is selected by the semiring axioms. | Do not import a variational principle from terminology. |
| WP9D F3 section formula stated beside local curvature data | **[C]** The integral representation needs one common cut measure realizing all simplex valuations. A collection of local points does not produce that measure. | The cut-section identity and the Regge identity are distinct implications. |
| WP12E refinement checks and CMS citation | **[C,N]** CMS supplies weak curvature-measure convergence for its controlled approximations. Finite mesh agreement is evidence only; midpoint reprojection is not an exact metric subdivision, and finite fatness checks do not prove uniform fatness. | No numerical extrapolation becomes a continuum theorem. |
| WP12F / WP14F weighted response | **[D,C]** Freeze the reference weight, use the interior signed measure, and require convergence of variations separately. Around constant nonzero R0 use the subtracted functional ∫w(R−R0)dV. | Avoids spurious R0 δdV and δw terms. |
| WP14D flat rigidity | **[D,L]** Retain n≥2, bounded connected smooth domain, full tensor equation, Dirichlet and outward Neumann data. Curved cylinder and n=1 remain countercontrols. | It selects a ball only under those geometric conditions; it is not microscopic selection. |

## 3. Continuum and variation gates

**[D,L,C]** Define Q_curv=Σ_h ε_h H^(d−2)|_h on interior hinges. The conventional scalar curvature measure is 2Q_curv. A controlled CMS-type approximation therefore gives Q_curv→R dV/2, and S_int=Q_curv(M)/(2π)→(4π)^−1∫R dV. Boundary bending is subtracted independently. Standard boundary scalar-action normalization is ∫R+2∫H; its piecewise-flat value is twice the Regge sum including bending. Orientation conventions are outward, with positive H on convex spheres.

**[D]** For a continuous bounded w, S_spec[w]=(2π)^−1∫w dQ_curv. In three dimensions this integrates w along edges, including partial edges. Cutting a region restricts the original interior measure; it does not turn its artificial cutting boundary into new interior curvature. Signed layer cake holds with finite total variation.

**[D,O]** Weak convergence of measures is not convergence of first variations. The scalar family a sin(t/a²) tends uniformly to zero but has derivative 1/a at zero. A C1 parameter-control assumption, compatible moving domains/weights and shrinking-ball error bounds are explicit additional gates.

**[D,L]** At a flat n-ball, n≥2, with w=(ℓ²−r²)/(2ℓ), direct integration by parts yields δA−(n−1)δV/ℓ=−½∫w δR. For n=3, the continuum normalization gives canonical IX: δA|_V=−2πδS_spec[w]. The full proof and arbitrary-domain defect are in [the proof document](../proofs/spectral_geometry_and_curvature.md). The weight and geometric first law are classical causal-diamond/critical-metric geometry; the consolidation's contribution is their explicitly conditional resource-curvature representation.

## 4. Stop boundary

**[C,H]** The proof chain does not supply physical simplices, a selected curved spectral atlas, a common measure with matter, a differentiable continuum limit, Lorentzian Regge angles or an Einstein dynamics. These missing premises remain named conditions in III and IX. The general-d identity is included because its finite proof and normalization are complete, not because a general-dimensional quantum resource realization has been obtained.
