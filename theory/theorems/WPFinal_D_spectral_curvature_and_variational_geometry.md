# D — Spectral curvature and variational geometry

**[D,L,C]** Canonical III identifies a precise intrinsic-volume valuation with the Regge interior-plus-boundary functional. Its three-dimensional specialization is a linear valuation of calibrated genuine shared-label prices. Canonical IX gives the weighted fixed-volume area response once that curvature measure and its variations have been independently realized. [Audit 2](../audits/Audit_2_spectral_curvature.md) and [proofs](../proofs/spectral_geometry_and_curvature.md) §§6–8 state the complete assumptions and constants.

## D1. The exact finite identity

**[D: hypotheses]** Let K be a finite pure d-dimensional simplicial complex, d≥2, with a nondegenerate Euclidean metric on every simplex and agreement on shared faces. For each codimension-two hinge h write v_h=Vol_(d−2)(h), θ_hσ for its interior dihedral in a top simplex and χ_h=χ(lk h). Use Steiner intrinsic volumes with κ_2=π.

**[D,L] Theorem III.** Define

\[
\mathcal V_{d-2}=\sum_{k=d-2}^{d}(-1)^{d-k}\sum_{\sigma^k}V_{d-2}(\sigma^k).
\]

Then

\[
2\pi\mathcal V_{d-2}=\sum_hv_h\left[2\pi-\pi\chi_h-\sum_{\sigma\supset h}\theta_{h\sigma}\right].
\]

**[D]** The proof uses the normal-cone wedge opening π−θ at a hinge. Its sector area gives V_(d−2)(σ^d)=Σv_h(π−θ)/(2π). The next dimensional intrinsic volume is half the facet boundary measure, and V_(d−2)(h)=v_h. If f_h facets and t_h top simplices contain h, χ_h=f_h−t_h. Collecting these three contributions proves the formula in every d≥2. No orientation or common global Euclidean embedding is required.

**[D]** For circle-link interior hinges, χ_h=0; for interval-link boundary hinges, χ_h=1. Thus

\[
2\pi\mathcal V_{d-2}=\sum_{h\,\mathrm{int}}v_h\epsilon_h+\sum_{h\subset\partial K}v_h\psi_h,
\quad\epsilon_h=2\pi-\sum\theta,\quad\psi_h=\pi-\sum\theta.
\]

Nonmanifold links retain the Euler-link formula, but generally invalidate this interior/boundary substitution. Two four-simplices meeting only on a triangle have χ_h=2 and expose an erroneous π√3/4 if the shared triangle is treated as an ordinary boundary hinge. A numerical link Euler characteristic by itself does not certify manifold topology.

## D2. What makes the formula spectral

**[C,D]** In d=3, independently supplied genuine points and physical scales must give every simplex and face its reconstructed V1 value, with compatible overlap geometry. Under that premise,

\[
\mathcal V_1=\sum_{\mathrm{tetrahedra}}H_\sigma-
\sum_{\mathrm{triangles}}H_\tau+\sum_{\mathrm{edges}}l_e.
\]

The alternating operation is a geometric valuation; its negative signs are not tensor direct-sum operations. It is not itself a genuine spectral point. A Euclidean existence construction validates local generator consistency, while independently operationally selected spectral data would establish the stronger physical antecedent. The inherited curved-bulk experiments use supplied geometry and do not pass that stronger gate.

**[D,O]** For d≥4, the same identity survives with V_(d−2) computed from Gram data. That is nonlinear higher-volume reconstruction. Fixed linear combinations of degree-one prices cannot equal a nonzero degree-(d−2) functional on all dilations when d≠3. The general-dimensional geometric theorem is therefore retained without claiming a general-dimensional linear spectral action. Lorentzian dihedrals and proper-time calibration require another theorem.

**[D,L]** On a smooth convex three-dimensional body, V1=(2π)^−1∫H dA with outward trace mean curvature H, so a radius-R ball has V1=4R. The boundary term is unsubtracted. A nonconvex polyconvex union uses the additive extension of the valuation rather than the convex-hull shared-label price. These are classical Steiner/Regge facts; the resource contribution is their conditional representation in genuine shared-label data.

## D3. Boundary subtraction and discrete variation

**[D]** Define the interior curvature measure independently by

\[
Q_{\rm curv}=\sum_{h\,\mathrm{int}}\epsilon_h\mathcal H^{d-2}|_h,
\qquad\mathcal S_{\rm spec}^{\rm int}=\frac{Q_{\rm curv}(K)}{2\pi}.
\]

The boundary bending contribution in III is subtracted; it is not an interior atom. The standard scalar curvature measure is 2Q_curv. The piecewise-flat counterpart of ∫R+2∫H is twice the Regge expression including boundary bending.

**[D,L]** For differentiable nondegenerate Euclidean simplex families, Schläfli's identity Σ_h v_h dθ_hσ=0 removes angle variations. The full Regge variation is Σ_int ε_h dv_h+Σ_boundary ψ_h dv_h. With fixed boundary metric, three-dimensional stationarity in independent interior edge lengths gives zero deficits. Four-dimensional variation instead gives the area-derivative weighted equations Σ_h ε_h∂A_h/∂l_e=0. Declaring this functional to be a physical action remains an extra premise.

## D4. Cut sections and continuum correspondence

**[D]** The ±1 piecewise affine section of a vertex bipartition C obeys χ(K_C)=Σ_split σ(−1)^(dimσ−1)=χ(K[C])+χ(K[C^c])−χ(K). A common cut measure integrates this identity. Its Regge interpretation additionally requires that one measure reproduce every simplex V1. Independently feasible local charts do not create such a global measure, and a cut LP does not establish a full genuine spectral point.

**[L,C]** Cheeger–Müller–Schrader convergence applies to its controlled smooth/geodesic triangulations, shrinking mesh, uniform fatness and the stated region/boundary regularity. In our scalar convention it gives Q_curv→R dV/2, hence S_int→(4π)^−1∫R dV. It does not cover every refinement rule or arbitrary independently changed edge lengths. Archived finite tests are evidence for their explicit meshes, not a proof of all refinement hypotheses.

**[D,C]** For a continuous bounded weight,

\[
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ_{\rm curv}
\longrightarrow\frac1{4\pi}\int wR\,dV.
\]

In three dimensions use ε_e∫_e w ds and partial edge intersections. Restriction to a subregion keeps the original interior measure; artificial new boundary bending must not be inserted. The functional has not thereby become entropy, action, a physical charge or a tensor spectral point.

**[D,O]** Signed layer cake gives S_spec[w_ℓ]=ℓ^−1∫_0^ℓ sS_spec^int(B_s)ds for w_ℓ=(ℓ²−r²)_+/(2ℓ). It neither selects that weight nor calibrates r from a mere algebraic nest. Weak measure convergence controls fixed weights, not differentiated state families. The explicit uniform-value/derivative failure a sin(t/a²) requires a separate first-variation convergence gate, including moving domains and shrinking-ball error bounds.

## D5. Theorem IX and its exact domain

**[D,L]** With metric variation γ and outward boundary normal ν,

\[
DR_h^*w=\nabla^2w-h\Delta w-w\operatorname{Ric}.
\]

For w=0 on the boundary, the defect in δA−κδV+½∫wDR_h(γ) is

\[
\tfrac12\int\gamma:(DR_h^*w-\kappa h)
+\tfrac12\int_{\partial U}(\partial_\nu w+1)
(\operatorname{tr}\gamma-\gamma_{\nu\nu})
+\int_{\partial U}(H-\kappa)f,
\]

where f is independent normal boundary displacement. On the full variation space the adjoint and boundary conditions are necessary and sufficient. Restricted physical tests only show that the defect annihilates those tests.

**[D,L]** In a bounded connected smooth flat domain of dimension n≥2, the equations DR^*w=κh, w=0 and ∂_νw=−1 force a ball. Tracing fixes Δw, integration makes κ positive, and the full tensor equation gives Hess w=−κI/(n−1). Completing the square and checking every boundary component yields w=(ℓ²−r²)/(2ℓ), κ=(n−1)/ℓ. This is classical overdetermined/critical-metric geometry with an elementary proof here. The one-dimensional adjoint vanishes identically; a curved static cylinder satisfies the same normalized boundary data without being a ball. Neither countercontrol is omitted.

**[D,C] Canonical IX.** At a flat three-ball, for smooth metric and boundary variations,

\[
\boxed{\delta A-\frac2\ell\delta V=-\frac12\int_{B_\ell}w_B\delta R\,dV
=-2\pi\delta\mathcal S_{\rm spec}[w_B].}
\]

The geometric equality is unconditional under its geometric hypotheses. The spectral equality assumes the common curvature representation and differentiable limit. At fixed physical volume it is the requested δA|_V identity. The reference weight is fixed; variations of weight and volume element multiply zero reference curvature. Around constant R0 use the subtracted functional ∫w(R−R0)dV and an appropriate curved lapse. An unsubtracted integral adds terms and is not the same theorem.

## D6. Evidence and attribution

**[N,D]** The Final-only [script](../code/reproduce_spectral_geometry.py) records 48 passing named checks in [JSON](../data/spectral_geometry_reproduction.json). It independently computes dimensions 2,3,4, single and closed complexes, flat Kuhn cubes and disconnected-link controls; verifies scale and four-point certificates; and checks radial conformal weighted variations exactly with rational arithmetic. The nonconstant-curvature polynomial control disproves replacing the weight by a constant chosen from the constant-curvature case. No archived program was executed.

**[L,D,C]** Regge and intrinsic-volume geometry, the continuum curvature theorem and causal-diamond/critical-metric identities are established antecedents. The consolidated statement is a conditional bridge from genuine calibrated resource geometry to those objects, with exact interior/boundary and weight normalizations. The parabola is not claimed as newly discovered. No common microscopic curved spectral measure, area–entropy principle, Newton constant or gravitational dynamics is derived by this report.
