# Complete proofs of canonical Theorems IX–XI

Status: [D] geometric and variational implications; [C] physical application; [P] identification of the physical tangent, entropy, metric, and coupling. The results concern first variations. They do not construct a microscopic gravitational phase.

## 1. Conventions and the full Green identity

Let \(U\) be a connected smooth bounded domain in a smooth Riemannian \(n\)-manifold, \(n\ge2\), with outward unit normal \(\nu\), \(H=\operatorname{div}_{\partial U}\nu\), and \(\Delta=\nabla^i\nabla_i\). A metric variation is \(\gamma=\delta h\). A boundary displacement has independent normal velocity \(f\). All fields are smooth enough for integration by parts; the weak version requires the corresponding traces and distributional identities.

\[
DR_h[\gamma]=\nabla^i\nabla^j\gamma_{ij}-\Delta\operatorname{tr}_h\gamma-\operatorname{Ric}^{ij}\gamma_{ij},
\quad
DR_h^*[w]=\operatorname{Hess}w-h\Delta w-w\operatorname{Ric}.
\]

Two integrations by parts give
\[
\begin{split}
\int_U w\,DR_h[\gamma]\,dV
={}&\int_U\langle DR_h^*w,\gamma\rangle\,dV\\
&+\int_{\partial U}\big\{
 w[(\operatorname{div}\gamma)(\nu)-\partial_\nu\operatorname{tr}\gamma]
-\gamma(\nu,\nabla w)+(\partial_\nu w)\operatorname{tr}\gamma
\big\}\,dA .
\end{split}
\tag{G}
\]
This fixes the normal orientation and every boundary sign. Independently,
\[
\delta A=\tfrac12\int_{\partial U}\operatorname{tr}_{T\partial U}\gamma\,dA
+\int_{\partial U}Hf\,dA,\qquad
\delta V=\tfrac12\int_U\operatorname{tr}\gamma\,dV+\int_{\partial U}f\,dA.
\tag{AV}
\]

## 2. Theorem IX: universal weighted geometric response

For fixed \(w\) and a spatially constant multiplier \(\chi\), the identity
\[
\delta A-\chi\delta V=-\tfrac12\int_U w\,DR_h[\gamma]\,dV
\tag{IX}
\]
holds for every independent \((\gamma,f)\) if and only if
\[
DR_h^*w=\chi h,\qquad
w|_{\partial U}=0,\qquad
\partial_\nu w=-1,\qquad H=\chi.
\tag{BVP}
\]

**Proof of sufficiency.** Because \(w=0\) on the boundary, \(\nabla w=(\partial_\nu w)\nu\). The boundary integrand in (G) is then \((\partial_\nu w)\operatorname{tr}_T\gamma=-\operatorname{tr}_T\gamma\). Substitute the interior equation into (G), multiply by \(-1/2\), and compare with (AV). The remaining displacement term is \(\int(H-\chi)f=0\).

**Proof of necessity.** Compactly supported \(\gamma\) force the interior equation by the fundamental lemma. At the boundary, choose a zero boundary value for \(\gamma\) with independently prescribed normal derivative of its tangential trace in a collar. The derivative term in (G) forces \(w=0\). Now arbitrary tangential trace values force \(\partial_\nu w=-1\). Arbitrary \(f\) force \(H=\chi\). These arguments require the stated full variation class; restricting it can weaken the necessary conditions. This proves the equivalence.

At the boundary the trace of \(DR^*w=\chi h\) yields \(\Delta w=-n\chi/(n-1)\), and hence \(\operatorname{Hess}w=-\chi h/(n-1)\). Since \(\operatorname{Hess}w|_{T\partial U}=(\partial_\nu w)\mathrm{II}=-\mathrm{II}\), it also gives \(\mathrm{II}=\chi h_T/(n-1)\) and \(H=\chi\). Thus the last condition is redundant when the other smooth boundary conditions already hold; retaining it makes the independent displacement test explicit.

**Flat-domain rigidity.** In Euclidean space the trace equation and interior equation give
\[
\Delta w=-\frac{n\chi}{n-1},\qquad
\operatorname{Hess}w=-\frac{\chi}{n-1}I.
\]
The divergence theorem and \(\partial_\nu w=-1\) imply
\(\chi=(n-1)A/(nV)>0\). Integration of the Hessian gives a concave quadratic. Its zero set is one sphere; the boundary derivative fixes the radius and normalization. Each compact boundary component is both open and closed in this sphere, so the smooth embedded boundary is that full sphere. Connectedness and boundedness identify \(U\) as its interior:
\[
U=B_\ell(x_0),\qquad
w_B(x)=\frac{\ell^2-|x-x_0|^2}{2\ell},\qquad
\chi=\frac{n-1}{\ell}.
\]
No positivity assumption on \(w\) was needed; positivity follows. For \(n=1\), \(DR^*\) is identically zero and this rigidity argument is unavailable.

**Curved counterexample.** For \(n\ge3\), take
\[
U=[0,\pi/k]\times S^{n-1}(r_0),\quad
h=dt^2+r_0^2d\Omega_{n-1}^2,\quad
k^2=(n-2)/r_0^2,\quad w=\sin(kt)/k,\quad\chi=0.
\]
The two boundary components are totally geodesic. Direct substitution gives \(DR^*w=0\), \(w=0\), and outward derivative \(-1\) at each end. Thus universal weighted response does not imply ball topology in a general curved ambient manifold. This is [O], not evidence against the flat theorem.

## 3. The weighted spectral curvature variable

Assume one calibrated geometry supplies a signed bulk curvature measure satisfying
\(dQ_{\rm curv}=\tfrac12R^{(3)}\,dV\). Define
\[
\mathcal S_{\rm spec}[w_B]
=\frac1{2\pi}\int_{B_\ell}w_B\,dQ_{\rm curv}
=\frac1{4\pi}\int_{B_\ell}w_BR^{(3)}\,dV.
\tag{S}
\]
This variable has dimensions of area in three spatial dimensions; it is not von Neumann entropy. Boundary bending can occur in the unweighted polyhedral valuation, but is not silently included in this bulk formula. If included in a weighted family, its vanishing or cancellation must be verified separately.

At a flat reference, the terms involving \(R\,\delta(dV)\) and \(R\,\delta w_B\) vanish. Therefore Theorem IX gives
\[
\delta A-\frac2\ell\delta V
=-\frac12\int_{B_\ell}w_B\,\delta R^{(3)}\,dV
=-2\pi\,\delta\mathcal S_{\rm spec}[w_B].
\tag{W}
\]
For a curved reference, the integral of \(w\,DR[\gamma]\) is not automatically the derivative of the full weighted scalar-curvature functional: the omitted volume, weight, reference and boundary terms must be restored.

For a finite signed Radon measure of finite total variation, Fubini applied separately to its positive and negative parts proves the layer-cake identity
\[
\int_{B_\ell}w_B\,dQ_{\rm curv}
=\frac1\ell\int_0^\ell s\,Q_{\rm curv}(B_s)\,ds .
\tag{LC}
\]
Indeed \(w_B(r)=\ell^{-1}\int_r^\ell s\,ds\). This requires a physically calibrated radius, not merely the order of nested regions. Weak convergence of curvature measures controls such pairings under appropriate boundary/tightness assumptions; it alone does not justify exchanging a continuum limit with a first variation. That interchange is an explicit additional hypothesis.

## 4. Theorem X: central spectral–modular equilibrium

Let \(X\) be one physical tangent space at one common reference state and region. Assume on \(X\):

1. The same geometry, regional maps, units, \(w_B\), and comparison prescription enter (W).
2. \(\delta V=0\).
3. The geometric entropy response is \(\delta S_G=\eta\,\delta A\), with fixed \(\eta\).
4. The matter entropy first law is \(\delta S_M=\delta\langle K_B\rangle\), with \(K_B\) the dimensionless modular Hamiltonian at the reference.
5. Generalized entropy is stationary: \(\delta S_G+\delta S_M=0\).

Then, and conversely assuming conditions 1–4,
\[
\boxed{\delta\langle K_B\rangle
=2\pi\eta\,\delta\mathcal S_{\rm spec}[w_B].}
\tag{X}
\]

**Proof.** Conditions 3–5 give \(\delta\langle K_B\rangle=-\eta\delta A\). Conditions 1–2 give \(\delta A=-2\pi\delta\mathcal S_{\rm spec}\). Combining proves (X). Reversing the two substitutions proves the converse. The proof is algebraic and exact on the common domain; none of its physical premises follows merely from the equality of the final coefficients.

In finite dimensions, the entropy first law follows from
\(DS_\sigma[X]=-\operatorname{Tr}(X\log\sigma)\) for faithful \(\sigma\) and \(\operatorname{Tr}X=0\). In a type III algebra, a density matrix and absolute entropy need not exist. One must instead specify a regulator or an algebraic relative-entropy differentiability statement that gives the relevant first variation. The finite-dimensional proof is not silently transferred to that setting.

A charge mechanism can establish premise 3: if a physical charge independently satisfies \(Q_G=\kappa A\) and the actual equilibrium entropy differential is \(\delta S_G=\lambda\,\delta Q_G\) on \(X\), then \(\eta=\lambda\kappa\). It does not select this charge, the constant, or the admissible tangent. With varying observables or comparison maps, the full derivatives \(\delta Q_G\) and \(\delta A\), including operator and transport terms, are required.

## 5. An exact five-residual identity

Use scalar covectors on the same \(X\), abbreviating \(\delta\langle K_B\rangle=K'\) and \(\delta\mathcal S_{\rm spec}=S'\). Put
\[
\begin{array}{ll}
e_{\rm stat}=\delta S_G+\delta S_M,&
e_{\rm pot}=\delta S_G-\lambda\delta Q_G,\\
e_Q=\delta Q_G-\kappa\delta A,&
e_{\rm mod}=\delta S_M-K',\\
e_{\rm curv}=\delta A-2\delta V/\ell+2\pi S',&
\eta=\lambda\kappa .
\end{array}
\]
A direct expansion gives
\[
e_{\rm stat}-e_{\rm pot}-\lambda e_Q-e_{\rm mod}-\eta e_{\rm curv}
=K'-2\pi\eta S'+\frac{2\eta}{\ell}\delta V.
\tag{R}
\]
On the fixed-volume tangent the last term vanishes. Consequently, for a specified dual norm,
\[
\|K'-2\pi\eta S'\|_{X^*}
\le\|e_{\rm stat}\|+\|e_{\rm pot}\|
+|\lambda|\|e_Q\|+\|e_{\rm mod}\|+|\eta|\|e_{\rm curv}\|.
\]
If the microscopic domains, states or regional maps differ, this estimate is not available until the comparison errors have been defined and bounded. Adding discrepancies computed in different models is not a common-model proof.

## 6. Theorem XI: the conditional Einstein implication

Assume, in addition to Theorem X, a smooth four-dimensional Lorentzian geometry with signature \((-+++)\), a locally flat reference, and the following conditions on one differentiable family:

- For every center and all unit timelike normals in an open set, sufficiently small spacelike balls use the same perturbation \(\delta g\) and stress perturbation \(\delta\langle T_{ab}\rangle\).
- The ball modular response is local to the required order:
\[
\delta\langle K_B\rangle
=\frac{2\pi}{\hbar}\int_{B_\ell}w_B\,\delta\langle T_{ab}\rangle u^au^b\,dV+o(\ell^4).
\]
- \(\eta=1/(4\hbar G)\) with one physically identified \(G>0\).
- Extrinsic-curvature and reference terms are controlled so that the linearized Gauss relation is \(\delta R^{(3)}=2\delta G_{ab}u^au^b\).
- The combined errors in the preceding response identities are \(o(\ell^4)\), uniformly as needed in the normals. The continuum and shrinking-ball limit exist with microscopic cutoff divided by \(\ell\) tending to zero.
- The relevant tensor perturbations are continuous at the center.

Then
\[
\delta G_{ab}=8\pi G\,\delta\langle T_{ab}\rangle
\tag{XI}
\]
at the center, on the stated class of variations.

**Proof.** Insert (S) and the local modular formula into (X):
\[
\int_{B_\ell}w_B\,[\delta R^{(3)}-16\pi G\,\delta\langle T_{uu}\rangle]\,dV
=o(\ell^4).
\]
The Gauss relation reduces this to
\[
\int_{B_\ell}w_B\,[\delta G_{uu}-8\pi G\,\delta\langle T_{uu}\rangle]\,dV
=o(\ell^4).
\]
The weight is positive and
\[
M_\ell=\int_{B_\ell}w_B\,d^3x=\frac{4\pi\ell^4}{15},\qquad
M_\ell^{-1}\int w_Bx_ix_j\,d^3x=\frac{\ell^2}{7}\delta_{ij}.
\]
Divide by \(M_\ell\). Continuity and positivity make this a normalized approximate identity, giving
\(E_{ab}u^au^b=0\), where \(E_{ab}=\delta G_{ab}-8\pi G\delta T_{ab}\). Homogeneity extends this from an open set of unit timelike vectors to an open timelike cone. The quadratic polynomial \(E_{ab}v^av^b\) vanishes on an open set; every coefficient is therefore zero. This proves (XI).

For \(C^4\) scalars, the same moments give
\(M_\ell^{-1}\int w_BF=F(0)+\ell^2\Delta F(0)/14+O(\ell^4)\).
A single fixed radius does not give an approximate identity and can have Fourier blind spots. A single timelike normal determines only one contraction, not the tensor. An identity verified for different perturbations at different normals cannot be polarized into one tensor equation.

The exact Gauss identity used here is
\(R^{(3)}+K^2-K_{ij}K^{ij}=2G_{ab}u^au^b\).
At a flat time-symmetric reference \(K_{ij}=0\), its quadratic extrinsic terms have zero first derivative. A nonzero background stress also contributes normal-variation terms \(2T^{(0)}_{ab}u^a\delta u^b\) to \(\delta(T_{ab}u^au^b)\); these cannot be dropped without subtraction or control.

A cosmological integration constant can arise in a trace-free/reference-subtracted formulation followed by conservation and the Bianchi identity. It is not an additional free term in the already established full flat-reference equation (XI). No nonlinear equation follows from this first-order argument.

## 7. Newton normalization and the induced-action limitation

For a supplied covariant scalar operator, one common regulator, and curvature coupling \(\xi_R\), the audited four-dimensional proper-time convention is
\[
J_\epsilon=\int_\epsilon^\infty s^{-2}e^{-m^2s}\,ds,\qquad
c_R=-\frac{\hbar(1-6\xi_R)}{192\pi^2}J_\epsilon,
\]
\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi_R)}{12\pi}J_\epsilon,\qquad
\eta_{\rm ind}=\frac{1-6\xi_R}{48\pi}J_\epsilon
=\frac{G_{\rm ind}^{-1}}{4\hbar}.
\]
The Euclidean action convention is \(c_R=-1/(16\pi G_{\rm ind})\). The ordinary minimal scalar entanglement contribution is \(J_\epsilon/(48\pi)\); the nonminimal contact contribution is \(-\xi_RJ_\epsilon/(8\pi)\). At \(\xi_R=1/6\) their generalized sum vanishes while the ordinary entanglement term does not. This prevents identifying every entropy area coefficient with one induced \(G\).

These formulas are a consistency check for an already supplied covariant operator and regulator. They do not derive that operator from resource data. \(G_{\rm action}\), \(G_{\rm entropy}\), \(G_{\rm equilibrium}\), and \(G_{\rm response}\) are distinct definitions until a common physical model proves their equality.

## 8. Proof status and independent checks

The integrations, boundary necessity, flat rigidity, cylinder substitution, central substitution, residual expansion and approximate-identity/polarization arguments are complete mathematical proofs under the stated regularity and comparison assumptions. The physical existence of a model satisfying all hypotheses of X and XI remains open.

The Final-only script code/reproduce_gravity_normalization.py verifies 24 distinct exact symbolic identities, including kernel moments, adjoint components, residual signs, Einstein normalization and induced-action/contact coefficients. These are independent algebraic checks of formulas, not numerical evidence for the existence of a gravitational phase.

Primary literature: Jacobson (2016), arXiv:1505.04753v4, especially the modular first law and small-ball argument; Casini–Huerta–Myers (2011), arXiv:1102.0440v2, §2.1 and Eq. (22); Jacobson–Visser, arXiv:1812.01596v3, §4.3. Imported local modular-flow and causal-diamond results retain their QFT/geometric hypotheses.

