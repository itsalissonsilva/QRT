# WP4C — Spectral invariants and geometric gravity

Research continuation, 27 November 2026. This report completes the geometric investigation begun in WP3B and the WP4 interim report. Original scripts and outputs are preserved. New calculations are in `research-history/experiments/04-locality/C/` and `research-history/experiments/04-locality/geometry.py`.

**Result.** The proposed four-dimensional alternating intrinsic-volume functional equals Euclidean Regge curvature, including its boundary term, on a piecewise-flat simplicial manifold. A hinge-link Euler characteristic gives the precise correction on general pure complexes. The identity is classical geometry. No quantum spectral point producing its degree-two coefficient has been constructed. A graded intrinsic-volume generating function has a natural independent-composition law, but identifying it with quantum resource composition requires new mathematics.

Claim labels throughout WP4: **[L]** verified literature statement; **[P]** proof supplied here, without a claim of historical novelty; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture or unproved construction; **[I]** physical interpretation; **[A]** explicit assumption. Literature access limitations are recorded in `research-history/experiments/04-locality/LITERATURE_VERIFICATION.md`.

## 1. What survives from the tensor spectrum

**[L, recent preprint]** The Euclidean-price theorem assigns prices to *placed* tensors, realizes binary-wire distances, and gives the normalized mean width of a shared-label tensor. Prices are degree one under a common scaling of placements. The construction uses spectral points monotone under local linear restriction, additive under direct sum and multiplicative under tensor product. See the actual theorem in the [authors' introduction source](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), theorem “Euclidean prices.” This is a newly released preprint, not an established quantum-gravity theorem.

With the normalization used below, normalized mean width is $V_1$. For a shared binary label on the vertices of a Euclidean simplex,

$$
P(\Delta_S(2))=V_1(\operatorname{conv}S).
$$

**[A]** Using these prices as lengths requires compatible placement data, a metric interpretation of binary wires and a gluing prescription for simplices. The price theorem permits externally specified placements; it does not select physical sites or derive their geometry from an arbitrary quantum state. Recovering a distance from a price constructed using that distance is an encoding, not an independent emergence result.

**[P: restricted homogeneity obstruction]** Let $Q(x)=\sum_j c_jP_j(x)$, with finitely many fixed coefficients and each $P_j(\lambda x)=\lambda P_j(x)$. Then $Q(\lambda x)=\lambda Q(x)$. If $Q=R_4$ for every scale and $R_4(\lambda x)=\lambda^2R_4(x)$, comparison at any $\lambda\ne0,1$ forces $R_4(x)=0$. Thus no such fixed linear combination represents a nonzero four-dimensional curvature action on all scales. This does **not** exclude scale-dependent coefficients, nonlinear constructions, renormalization, higher valuations or a different resource theory. Letting a coefficient carry a length scale changes the hypothesis and introduces a scale that needs physical justification.

## 2. Normalization and manifold hypotheses

Use the Steiner convention

$$
\operatorname{Vol}_d(K+rB^d)=\sum_{k=0}^d\kappa_{d-k}V_k(K)r^{d-k},
\qquad \kappa_j=\operatorname{Vol}_j(B^j).
$$

Intrinsic volumes are independent of the ambient Euclidean embedding. A segment has $V_1=l$, a planar convex body has $V_1=\operatorname{Perimeter}/2$, and $V_2$ of a triangle is its area. A three-dimensional polytope has $V_2=\operatorname{Area}(\partial K)/2$.

**[A]** Let $X$ be a finite pure $d$-dimensional simplicial complex, $d\ge3$, with positive edge lengths inducing a nondegenerate Euclidean metric on every top simplex. Shared faces have the same metric. Each simplex is included once; there are no multiplicity-weighted cells or degenerate simplices. To identify the following expression with ordinary Regge curvature, assume $X$ is a PL manifold with boundary. At a codimension-two hinge the link is then a circle in the interior and an interval on the boundary. No global Euclidean embedding is assumed. Orientation is unnecessary for this scalar identity.

Write $v_h=\operatorname{Vol}_{d-2}(h)$, and let $\theta_{h\sigma}\in(0,\pi)$ be the *interior* dihedral angle in the top simplex. Define

$$
\epsilon_h=2\pi-\sum_{\sigma\supset h}\theta_{h\sigma},\quad h\text{ interior};
\qquad
\psi_h=\pi-\sum_{\sigma\supset h}\theta_{h\sigma},\quad h\subset\partial X.
$$

The boundary angle can be negative on a concave boundary. It is not an interior deficit with $2\pi$ substituted. The boundary functional corresponds to the Euclidean extrinsic-curvature term for fixed induced boundary geometry.

## 3. Proof of the alternating valuation identity

**[P, classical identity independently derived]** For a Euclidean $d$-simplex,

$$
V_{d-2}(\sigma)=\frac1{2\pi}\sum_{h\subset\sigma}v_h(\pi-\theta_{h\sigma}). \tag{1}
$$

To see the coefficient directly, the two-dimensional normal cone at $h$ has opening $\pi-\theta_{h\sigma}$. Its contribution to the coefficient of $r^2$ in the parallel-body volume is $v_h(\pi-\theta_{h\sigma})/2$. In Steiner's formula that coefficient is $\kappa_2V_{d-2}=\pi V_{d-2}$. Lower-dimensional faces contribute higher powers of $r$; facets contribute the linear term. This proves (1).

For a facet $f^{d-1}$, $V_{d-2}(f)=\tfrac12\sum_{h\subset f}v_h$, while $V_{d-2}(h)=v_h$. Consider

$$
\mathcal S_d=\sum_{\sigma^d}V_{d-2}(\sigma)
-\sum_{f^{d-1}}V_{d-2}(f)+\sum_{h^{d-2}}v_h. \tag{2}
$$

At a fixed hinge let $q_h$ count incident top simplices and $r_h$ incident facets. Collecting its coefficient gives

$$
2\pi\mathcal S_d
=\sum_hv_h\left[2\pi+\pi(q_h-r_h)-\sum_{\sigma\supset h}\theta_{h\sigma}\right]. \tag{3}
$$

The link of $h$ is a graph: its vertices correspond to incident facets and its edges to top simplices. Therefore $\chi(\operatorname{lk}h)=r_h-q_h$. Equation (3) is the more general exact formula

$$
\boxed{2\pi\mathcal S_d=\sum_hv_h\left[2\pi-\pi\chi(\operatorname{lk}h)-\sum_{\sigma\supset h}\theta_{h\sigma}\right].} \tag{4}
$$

For an interior circle $\chi=0$; for a boundary interval $\chi=1$. Consequently

$$
\boxed{2\pi\mathcal S_d=\sum_{h\in\mathrm{int}}v_h\epsilon_h+
\sum_{h\in\partial}v_h\psi_h=:\mathcal R_d.} \tag{5}
$$

In three dimensions this is the inherited $V_1$, length-deficit formula. In four dimensions it is exactly

$$
\mathcal S_4=\sum_{\sigma^4}V_2(\sigma^4)-\sum_{\sigma^3}V_2(\sigma^3)
+\sum_{\sigma^2}V_2(\sigma^2)=\mathcal R_4/(2\pi).
$$

The derivation establishes the identity for every admissible assignment of edge lengths, rather than inferring it from numerical agreement. It also explains why a topological hypothesis matters: ordinary interior/boundary labels cannot replace the link Euler characteristic on an arbitrary complex. Even the correct value of $\chi$ alone is not a manifold criterion; different links can have the same Euler characteristic.

**[L]** This belongs to the classical Lipschitz–Killing curvature theory of polyhedra. [Cheeger–Müller–Schrader](https://www.cs.jhu.edu/~misha/Fall09/Cheeger84.pdf), §§0, 3 and Theorem 5.1, construct piecewise-flat curvature measures and prove convergence under controlled geodesic triangulation, mesh and nondegeneracy/fatness hypotheses. Their theorem does not say every refining simplicial complex converges to a smooth spacetime. The present short counting proof is a convenient normalization and boundary audit, not a claim to have discovered Regge curvature.

## 4. Numerical verification and failure control

`C/curvature_valuation.py` reconstructs each simplex from its edge Gram matrix. Dihedral angles are computed from barycentric gradients. It assembles both the alternating volumes and hinge deficits. These share local geometry, so independent regular-simplex and flat-cube formulas are also tested.

**[N]** Results from `C/results/curvature_valuation.json`:

| Complex | Top simplices | Alternating $V_2$ | $\lvert2\pi\mathcal S_4-\mathcal R_4\rvert$ |
|---|---:|---:|---:|
| Unit regular four-simplex | 1 | 1.2566691622 | below $10^{-13}$ |
| Flat unit four-cube, Kuhn triangulation | 24 | 6.0000000000 | $9.24\times10^{-14}$ |
| Perturbed-length four-ball | 24 | 5.9956877120 | $2.13\times10^{-14}$ |
| Boundary of a unit regular five-simplex, a closed PL $S^4$ | 6 | 3.2098879542 | $7.11\times10^{-15}$ |
| Two four-simplices sharing only a triangle | 2 | see JSON | **1.3603495232** for the naive Regge assignment |

The single-simplex independent check is

$$
V_2=\frac{10(\sqrt3/4)[\pi-\arccos(1/4)]}{2\pi}.
$$

The cube value $V_2=\binom42=6$ follows from its Steiner polynomial. Its interior deficits vanish within $5.4\times10^{-15}$. The perturbed ball uses consistent shared lengths with independent fractional perturbations in ([-0.015,0.015]), seed 20261127; its largest interior deficit is about 0.17976. The closed sphere has three four-simplices at each triangular hinge and deficit $2\pi-3\arccos(1/4)$.

In the non-manifold control, the shared triangle has two disconnected interval links, hence $\chi=2$. The naive boundary rule misses $\pi A_h=\pi\sqrt3/4$. The Euler-link expression (4) agrees within $5.4\times10^{-15}$. This is a targeted counterexample to extending (5) without hypotheses, not a numerical instability.

**[P,N]** Uniform edge scaling gives $\mathcal S_d(\lambda l)=\lambda^{d-2}\mathcal S_d(l)$. For $d=4$, scales 0.3, 2 and 7 give maximum absolute discrepancy below $7\times10^{-13}$. The checks include boundaries and the non-manifold valuation.

## 5. Variation and the action

For a flat Euclidean simplex, the Schläfli identity is

$$
\sum_{h\subset\sigma}v_h\,d\theta_{h\sigma}=0.
$$

**[P, consequence]** Summing over simplices cancels the angle-variation contribution to $d\mathcal R_d$:

$$
d\mathcal R_d=\sum_{h\in\mathrm{int}}\epsilon_h\,dv_h+
\sum_{h\in\partial}\psi_h\,dv_h. \tag{6}
$$

With fixed boundary edge lengths, boundary hinge measures are fixed. Four-dimensional vacuum equations obtained by varying an interior edge $l_e$ are $\sum_{h\supset e}\epsilon_h\partial A_h/\partial l_e=0$, rather than the requirement that each deficit vanish. Matter and a cosmological term add their own variations. This differs from the special three-dimensional length-hinge case.

**[N]** Central-difference steps $10^{-3},10^{-4},10^{-5}$ yield maximum simplex Schläfli residuals $1.448\times10^{-4},1.448\times10^{-6},1.446\times10^{-8}$. The action-variation errors are $4.507\times10^{-5},4.507\times10^{-7},4.428\times10^{-9}$, showing the expected second-order convergence before floating-point cancellation.

**[A]** In units $\hbar=c=1$, adopt

$$
I_E=-\frac1{16\pi G}\int R\sqrt g\,d^dx
-\frac1{8\pi G}\int_{\partial X}K\sqrt\gamma\,d^{d-1}x
+\frac{\Lambda}{8\pi G}\operatorname{Vol}(X).
$$

For the simplicial curvature and boundary convention above,

$$
I_E^{\rm curvature}=-\frac{\mathcal R_d}{8\pi G}
=-\frac{\mathcal S_d}{4G}. \tag{7}
$$

The factor two relating scalar curvature to hinge deficit is essential. This report supplies neither $G$, the action's selection as physical dynamics, a functional measure, nor a stable Euclidean gravitational path integral. The Euclidean conformal-factor problem is not removed by rewriting the action as a valuation. Lorentzian signatures require different angle conventions and a separate continuation; the numerical experiments here are Euclidean.

## 6. A natural hierarchy, and its composition obstruction

**[P: geometric construction]** Measure all lengths in a fixed reference unit and set

$$
W_t(K)=\int_{\mathbb R^d}e^{-\pi\operatorname{dist}(x,tK)^2}\,d^dx
=\sum_{k=0}^dV_k(K)t^k. \tag{8}
$$

The equality follows by integrating the derivative of the Steiner polynomial. Every Gaussian radial integral contributes unit coefficient with this normalization. This is the Wills functional at scale $t$; see [Lotz–McCoy–Nourdin–Peccati–Tropp](https://www.tropp.caltech.edu/books/LMNPT19-Concentration-Intrinsic-preprint.pdf), Definition 1.6 and Proposition 2.4, for the underlying distance-integral formula.

Orthogonal Cartesian composition gives a reason to retain the entire hierarchy:

$$
\operatorname{dist}((x,y),K\times L)^2=\operatorname{dist}(x,K)^2+
\operatorname{dist}(y,L)^2,
\quad W_t(K\times L)=W_t(K)W_t(L).
$$

Hence

$$
V_k(K\times L)=\sum_{i+j=k}V_i(K)V_j(L). \tag{9}
$$

This is graded convolution, motivated by independent Gaussian integration; it is not an arbitrarily squared spectral price. In particular $V_2(K\times L)=V_2(K)+V_1(K)V_1(L)+V_2(L)$ for nonempty convex bodies.

**[P: conditional obstruction]** Suppose independent quantum tensor composition were mapped to orthogonal Cartesian products and a proposed degree-two *logarithmic price* remained additive under tensor composition. Two segments of lengths (a,b>0) would each have zero degree-two price, so their composite would have zero. But their Cartesian product is a rectangle with $V_2=ab>0$. These requirements are incompatible. One must change the composition dictionary, abandon additive scalar degree-two prices, or retain a graded generating object. This counterexample is conditional on the product dictionary, not a universal obstruction to all quantum $V_2$ constructions.

**[N]** `valuation_hierarchy.py` checks a $1.3\times2.1$ rectangle: coefficients $(V_0,V_1,V_2)=(1,3.4,2.73)$, and Gaussian-product and polynomial evaluations both give 4.7177 at $t=0.7$.

**[C]** A quantum version would need an object $\mathcal W_T(t)$ with a specified positive graded target, an admissible transformation preorder, and a functor or reconstruction map that realizes (9). Tensor-product multiplicativity could survive at generating-function level. Normalization, direct-sum addition and restriction monotonicity have not been established: disjoint union, convex hull and quantum direct sum are different operations. $V_0(K)=1$ for a nonempty body is especially unlike an unqualified direct-sum counting rule. There is no constructed semiring homomorphism satisfying the original Strassen axioms and this geometric interpretation.

Other candidates were assessed as follows:

| Candidate | Independent mathematical motivation | Missing quantum input |
|---|---|---|
| Mixed volumes and polarization | Minkowski-addition coefficients of volume; multilinearity | A physical addition operation on relational resources; reference metric/body |
| Exterior powers | Squared norms of bivectors are Gram determinants and areas | An inner product and map to vectors; invariance under admissible local transformations |
| Multilinear spectral pairings | Pairing two degree-one data can produce degree two | A canonical pairing that respects restriction and independent composition |
| Multipartite invariants | Rich orbit structure beyond bipartite rank | An actual invariant with the required gluing, scaling and state sensitivity |
| Quantum processes/operator algebras | State-dependent channels, modular correlations and Dirichlet forms | A selected operator, regularity and a geometry reconstruction theorem |
| Renormalized collective coefficients | Effective actions can have several engineering dimensions | A microscopic measure, scale map and controlled continuum limit |

Exterior-power norms are not automatically invariant under invertible local linear filtering. The fact that a formula has units of area is not sufficient. Mixed volume is classical once the bodies are known. No candidate in this table currently derives $V_2$ from the tensor spectral axioms alone.

## 7. Connes–Chamseddine comparison

**[L]** The [Connes–Chamseddine spectral action](https://arxiv.org/pdf/hep-th/9606001), §§1–2, uses an algebra represented on a Hilbert space and a Dirac-type operator. For an even cutoff one may write $\operatorname{Tr}F(D^2/\Lambda^2)$. Its large-cutoff expansion contains volume, curvature and higher local invariants. This is the eigenvalue spectrum of a selected operator, unlike a spectrum of monotone semiring evaluations on tensor resources. The operator, its domain, scale and geometric regularity are additional data.

For a positive Laplace-type operator $L=-(g^{ab}\nabla_a\nabla_b+E)$, the closed-manifold heat expansion is

$$
\operatorname{Tr}e^{-tL}\sim\sum_{j\ge0}a_j(L)t^{(j-d)/2},\quad
a_0=(4\pi)^{-d/2}\int\operatorname{tr}1,
\quad a_2=(4\pi)^{-d/2}\int\operatorname{tr}(E+R/6).
$$

For the ordinary spin Dirac operator, $D^2=\nabla^*\nabla+R/4$, thus $E=-R/4$ in this convention and $a_2=-(4\pi)^{-d/2}\operatorname{rank}(S)\int R/12$. The cutoff moments multiply $\Lambda^da_0,\Lambda^{d-2}a_2,\ldots$; they are not fixed by Strassen monotonicity. Boundary conditions change the half-integer terms and curvature coefficients. These formulas and assumptions are given in [Vassilevich](https://arxiv.org/pdf/hep-th/0306138), equations (4.26)–(4.28), (5.17)–(5.19), and §6.2 for corners. **[L]**

**[P: elementary comparison]** For a rectangle with Dirichlet conditions, separation of variables and the one-dimensional theta-function asymptotic give

$$
\operatorname{Tr}e^{t\Delta_D}
=\left(\frac a{2\sqrt{\pi t}}-\frac12+o(1)\right)
\left(\frac b{2\sqrt{\pi t}}-\frac12+o(1)\right)
=\frac{ab}{4\pi t}-\frac{2(a+b)}{8\sqrt{\pi t}}+\frac14+o(1).
$$

The boundary coefficient is proportional to $V_1=a+b$, precisely the invariant appearing as the planar shared-label price. But it changes sign under Neumann boundary conditions; tensor pricing supplied no such choice. The constant for a rectangle is $1/4$, whereas for a smooth simply connected flat planar domain it is $1/6$. Both have $V_0=1$. Corner-angle corrections therefore already prevent a universal coefficient-by-coefficient identification with intrinsic volumes. **[N]** Direct sums over rectangle eigenvalues at $t=0.02,0.01,0.005$ recover $1/4$ after volume and perimeter subtraction to $9\times10^{-16}$.

There is a meaningful shared classical geometry: curvature measures, parallel-body coefficients and some heat coefficients involve the same metric invariants. There is no established functor from Strassen spectral points to spectral triples. **[C]** Both could be invariants of a richer relational theory if it separately supplies a resource preorder and a state-selected Dirac/Dirichlet structure. Neither invariant presently selects the other.

## 8. Status

The four-dimensional proof, boundary audit, non-manifold control, scaling and variation checks are complete. The replica consequence is derived in WP4E. The strongest surviving spectral extension is a *geometric graded composition proposal*, not a quantum theorem. At present, the four-dimensional construction is ordinary Regge calculus evaluated on lengths encoded in or supplied to spectral geometry. Its physical action, quantum measure, Newton constant and microscopic entropy remain to be derived.
