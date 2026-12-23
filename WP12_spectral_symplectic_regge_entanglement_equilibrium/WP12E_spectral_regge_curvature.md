# WP12E — Spectral Regge curvature

28 November 2026. Status: exact geometric identities, conditional spectral realization, and supplied-geometry refinement experiments. No independently measured spin-network Strassen price has been substituted for a length.

## E1. The inherited identity and its hypotheses

Let K be a finite pure simplicial three-manifold with boundary. Every tetrahedron has a positive-definite Euclidean edge Gram matrix; shared faces carry the same three edge lengths. Count every simplex once. Use Steiner normalization, V1(segment)=length. For a tetrahedron T and its interior dihedral angles theta,

\[
V_1(T)=\frac1{2\pi}\sum_{e\subset T}l_e(\pi-\theta_{eT}),\quad
V_1(F)=\tfrac12\sum_{e\subset F}l_e,\quad V_1(e)=l_e.
\]

The first formula follows by collecting the wedges at edges in the quadratic parallel-body volume coefficient, pi V1. At an edge incident on t tetrahedra and f triangles the alternating sum therefore has coefficient

\[
2\pi+\pi(t-f)-\sum_{T\ni e}\theta_{eT}
=2\pi-\pi\chi(\operatorname{lk}e)-\sum_{T\ni e}\theta_{eT}.
\]

The link is a circle for an interior edge and an interval for a boundary edge. Consequently

\[
2\pi\left(\sum_TV_1(T)-\sum_FV_1(F)+\sum_e l_e\right)
=Q_{\rm int}+Q_{\partial},\qquad
Q_{\rm int}=\sum_{e\not\subset\partial K}l_e\epsilon_e,\quad
Q_{\partial}=\sum_{e\subset\partial K}l_e\psi_e,
\]

where epsilon=2pi−sum theta and psi=pi−sum theta. Concave boundary contributions can be negative. On nonmanifolds the Euler-link formula still holds, but the ordinary interior/boundary formula need not. The full alternating sum is **not** the interior curvature. Define S_spec^int=(2pi)^{-1}Q_int by subtracting the boundary term.

This recovers WP3B/WP4C/WP9 with their precise scope. The scalar-curvature convention is

\[
Q_{\rm int}\longrightarrow\tfrac12\int_B R^{(3)}dV,
\qquad S_{\rm spec}^{\rm int}\longrightarrow\frac1{4\pi}\int_B R^{(3)}dV.
\]

The factor one half is essential for WP12F. A spatial three-curvature does not by itself specify a four-dimensional action or its time evolution.

## E2. When the adjective spectral is justified

The recent Euclidean-price theorem supplies genuine compatible tensor spectral points for Euclidean placements. Its normalization implies P(Delta_S(2))=V1(conv S). This is an existence theorem about a price system, not an algorithm evaluating the complete tensor spectrum on quantum intertwiners. See the [primary Euclidean geometry preprint](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), and WP12A/D for the polynomial extension criterion and laminar results.

There are three different statements:

1. Given a shape-matched piecewise-flat geometry, its local simplex valuations satisfy the identity. This is proved above.
2. Each Euclidean simplex admits the stated shared-label prices, and shared subsimplices inherit identical numerical geometric prices. This follows conditionally from the placement theorem. Choosing compatible values on **all overlap tensors** is a stronger extension problem.
3. A physical experiment on the constrained network determines those prices without first supplying the geometry. This has not been achieved.

The code in this package establishes the first statement, uses the second only as a mathematical interpretation, and does not claim the third. Cut-averaged flattening ranks are not genuine Strassen points: their geometric mean generally fails direct-sum additivity. This WP10/WP-S2 correction is retained.

## E3. Cut sections and the topology control

For a vertex bipartition C, extend the signs +1 and −1 linearly on each simplex. A split k-simplex contributes a (k−1)-cell to the zero section K_C. Thus

\[
\chi(K_C)=\sum_{\sigma\text{ split}}(-1)^{\dim\sigma-1}
=\chi(K[C])+\chi(K[C^c])-\chi(K).
\]

If a single nonnegative finite cut measure mu exists with P_mu(sigma)=mu{C splits sigma}, linearity gives

\[
\sum_\sigma(-1)^{\dim\sigma-1}P_\mu(\sigma)
=\int\chi(K_C)d\mu(C).
\]

To identify this with Regge curvature, P_mu(sigma)=V1(sigma) must hold for **every** simplex, using the same cut measure. Separate local realizations prove the alternating valuation identity but do not create a single global section integral. WP9's finite LP realizations are existence certificates, not dynamically selected walls.

WP10's compact S3 arrival walls approach 4pi R while Regge/2pi approaches 3pi R. That failure is retained. Local metric reconstruction does not repair the same global measure by a fitted normalization.

Topology gives an independent obstruction. Put four equally spaced points on one closed geodesic of a flat three-torus of side L. Opposite distances are L/2 and adjacent distances L/4. The spectral CAT(0) four-point condition would require L²/2 <= L²/4. Thus the global intrinsic metric cannot be a spectral wire metric even though local curvature is zero. Local chart prices are not ruled out. See `data/regge_controls.json`.

## E4. Refinement experiment and error accounting

`code/regge_ball.py` starts from the 20 tetrahedra joining the centre of an icosahedron to its faces. Midpoint refinement splits each tetrahedron into eight; boundary edge midpoints are projected to the sphere and central octahedra use their shortest diagonal. Faces remain conforming. “Nested” means combinatorial refinement with retained old vertices: projecting boundary midpoints changes the piecewise-flat domain, so these are not exact metric subdivisions of one fixed polyhedron. Levels 0–4 have 20, 160, 1280, 10240 and 81920 tetrahedra. The maximal edge and minimum 6sqrt(2)V/l_max³ are recorded at every curvature and level. Finite checks of fatness do not prove an infinite-family bound.

For constant sectional curvature k, edge distances are computed from exact spherical or hyperbolic cosine laws in radial normal coordinates. A one-dimensional root solve sets the **sum of tetrahedral volumes** to 4pi ell³/3. The boundary area is a sum of Heron areas of boundary triangles. Interior deficits, boundary bending and the alternating V1 sum are evaluated separately. Gram positivity is checked; invalid tetrahedra are rejected, not clipped into validity.

The continuum reference uses A=4pi s_k(r)² and V=4pi integral_0^r s_k(t)² dt, with s_k=sin(sqrt(k)r)/sqrt(k), r, or sinh(sqrt(-k)r)/sqrt(-k). Its radius is solved independently at the same physical volume. All normalization factors are fixed before the curvature runs. Positive, negative and zero curvature are tested.

Weak anisotropic and nonconstant examples use an explicit normal-coordinate metric; their results are **first-variation** tests with symmetric amplitudes ±0.0002. Chord integration has the exact first variation of geodesic distance because the straight segment is stationary in the flat reference. It is not an exact finite-amplitude geodesic solver. WP12F gives the metric, analytic curvature and expected corrections.

The actual numerical tables are in `data/regge_balls.csv` and `data/regge_linear_response.csv`, and summarized in `data/regge_summary.json`. At level 3 and k=0.01 the unweighted integrated curvature still underestimates 4pi k by about 14%, although the exact alternating identity holds to roundoff. The fixed-volume area response is already much closer to its smooth limit. This separation is why the integrated observable, rather than only edge errors or the algebraic identity, is monitored.

An interior-edge sum loses contributions in the boundary layer at finite mesh size. Its error decreases approximately linearly in mesh size in these data. The lapse-weighted curvature used in WP12F suppresses that boundary layer and converges faster. Neither trend alone proves a universal rate. The source also records the absolute response of a trace-free Ricci perturbation; a relative error is inappropriate when the continuum response is zero.

For a quasiuniform fat mesh of spacing a, an arbitrary relative edge error eta can perturb an angle by O(eta). A conservative absolute-sum estimate in three dimensions is O(eta/a²) for the total curvature error. Thus eta=o(a²) is a sufficient worst-case requirement, not a necessary one: Schläfli identities and correlated errors can cancel. The same conservative relative-error power occurs in other dimensions after including hinge measure and cell count; WP10's informal dimension-specific wording should not be read as a sharp theorem. Directly measured price errors obey |delta S| <= sum_sigma |delta P_sigma|, with corresponding weights when weighted.

Quantum uncertainties require their **covariances**, not only separate edge variances. Linear propagation gives Var(Q) approximately grad(Q)^T Cov(l) grad(Q); systematic reconstruction bias must be added separately. The present ball datasets contain no quantum fluctuations and are not advertised as such.

## E5. Continuum theorem and what remains conditional

[Cheeger–Müller–Schrader](https://www.cs.jhu.edu/~misha/Fall09/Cheeger84.pdf), especially Theorem 5.1 and its boundary discussion, supplies convergence of piecewise-flat Lipschitz–Killing curvature measures for controlled approximation to a smooth Riemannian geometry with mesh tending to zero and uniformly nondegenerate simplices. It does not apply merely because a graph becomes large. Boundary treatment and the approximation map matter.

For any sequence meeting these hypotheses, weak convergence of the interior curvature measures implies convergence against a fixed smooth bounded lapse. Differentiating that convergence is an additional requirement: uniform first-variation control in the perturbation parameter is needed to exchange mesh and perturbation limits. Our derivative experiments give evidence, not a proof of that interchange for all models.

A quantum implementation would additionally need: a semiclassical concentration estimate uniform in mesh, shape matching, operational length or price errors controlled at curvature scale, and a physical choice of region and volume. Stages 1–3 supply selected ingredients, not this complete chain.

## E6. Four dimensions retained

For a four-dimensional piecewise-flat manifold,

\[
2\pi\left(\sum_{\sigma^4}V_2-\sum_{\sigma^3}V_2+\sum_{\sigma^2}V_2\right)
=\sum_{h\rm\ int}A_h\epsilon_h+\sum_{h\rm\ boundary}A_h\psi_h.
\]

The proof is the same normal-cone and link count, now at triangular hinges. This is classical geometry. The degree-one price obstruction and WP-S2 bounded-currency graded rigidity remain; an arbitrary coefficient of a generating function is not automatically a quantum spectral point. No genuine V2 realization is produced here. The thermodynamic route nevertheless uses spatial three-balls in four-dimensional spacetime, so this unresolved four-dimensional spectral construction does not block WP12F.

**Gate 5:** exact identity recovered; controlled supplied-geometry refinement evidence obtained. Independent microscopic spectral curvature and a quantum continuum convergence theorem remain open.
