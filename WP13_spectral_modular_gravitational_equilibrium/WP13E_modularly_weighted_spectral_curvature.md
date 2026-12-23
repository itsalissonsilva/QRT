# WP13E — Modularly weighted spectral curvature

28 November 2026. **A modular lapse can be estimated independently of a physical energy density, and then tested against curvature geometry. Identifiability, local representability, boundary normalization and the adjoint equation are separate tests.** The chain passes a restricted low-energy lapse calibration. The tested coarse three-dimensional network does not pass the geometric certification.

## E1. Independent area–volume derivation and uniqueness

Let \(g_0\) be the Euclidean metric on a smooth three-ball of radius \(\ell\), and write the metric variation as \(\gamma_{ij}\) to avoid confusing it with the background metric. At fixed coordinate boundary,

\[
DR[\gamma]=\partial_i\partial_j\gamma_{ij}-\Delta\operatorname{tr}\gamma,
\quad \delta V=\tfrac12\int_B\operatorname{tr}\gamma,
\quad \delta A=\tfrac12\int_{\partial B}(\operatorname{tr}\gamma-\gamma_{nn}).
\]

Twice integrating by parts gives the exact Green identity

\[
\begin{split}
\int_BwDR[\gamma]={}&\int_B\gamma_{ij}(\partial_i\partial_jw-g_{ij}\Delta w)\\
&+\int_{\partial B}\{w(n_i\partial_j\gamma_{ij}-\partial_n\operatorname{tr}\gamma)
-n_j(\partial_iw)\gamma_{ij}+(\partial_nw)\operatorname{tr}\gamma\}.
\end{split}\tag{E1}
\]

For \(w_\ell=(\ell^2-r^2)/(2\ell)\), the boundary value is zero, the normal derivative is −1, and \(DR^*w_\ell=2g_0/\ell\). Therefore

\[
\boxed{\delta A-\frac2\ell\delta V=-\tfrac12\int_Bw_\ell DR[\gamma].}\tag{E2}
\]

A normal displacement \(f\) of the reference sphere changes the left side by \(\int(2f/\ell-2f/\ell)=0\). Thus the formula also applies when the boundary is adjusted to hold volume fixed. No Einstein equation or statistical principle enters.

**Uniqueness proposition.** On a connected Euclidean ball in dimension \(n\ge2\), if a \(C^2\) function obeys \(DR^*w=\lambda g\) for a constant \(\lambda\), \(w|_{\partial B}=0\), and \(\partial_nw=-1\), then \(w=w_\ell\) and \(\lambda=(n-1)/\ell\). Trace the equation: \(\Delta w=-n\lambda/(n-1)\), hence \(\operatorname{Hess}w=-\lambda g/(n-1)\). Integrate to a quadratic plus affine function. The spherical Dirichlet condition removes the linear term and fixes the constant; the normal derivative fixes \(\lambda\). This is not a claim of uniqueness on arbitrary domains or backgrounds. In one dimension the scalar-curvature adjoint vanishes identically and cannot supply this test.

The boundary conditions have distinct roles. Dirichlet data eliminate derivatives of the metric perturbation from the boundary term. The normal derivative fixes the area coefficient and physical modular-clock normalization. The adjoint equation makes the remaining bulk term proportional to volume rather than an arbitrary metric response.

## E2. An exact compatibility-defect theorem

Let an independently reconstructed \(w\) vanish on the reference sphere, but do not assume its normal derivative or adjoint equation. Define

\[
\mathcal D_w[\gamma]=\delta A-\frac2\ell\delta V+\tfrac12\int_BwDR[\gamma].
\]

Equation (E1) proves

\[
\boxed{\mathcal D_w[\gamma]=\tfrac12\int_B\gamma:(DR^*w-2g_0/\ell)
+\tfrac12\int_{\partial B}(\partial_nw+1)(\operatorname{tr}\gamma-\gamma_{nn}).}\tag{E3}
\]

If \(w\) has a nonzero boundary value, the full boundary terms in (E1) must also be retained. In particular, a small interior fitting error cannot compensate for arbitrary boundary data. From (E3),

\[
|\mathcal D_w[\gamma]|\le\tfrac12\|DR^*w-2g_0/\ell\|_{L^2(B)}\|\gamma\|_{L^2(B)}
+\tfrac12\|\partial_nw+1\|_{L^2(\partial B)}\|\operatorname{tr}\gamma-\gamma_{nn}\|_{L^2(\partial B)}.
\]

This supplies an independently falsifiable compatibility criterion and a bound on its area-response error. Necessity for all smooth perturbations follows by first using compactly supported test tensors, then arbitrary boundary tangential traces. Merely testing a few curvature moments does not establish the pointwise adjoint condition.

An exact control makes this distinction concrete: a radial polynomial perturbation of the lapse proportional to

\[
v(s)=\frac5{21}-\frac{10}{9}s^2+s^4,\qquad s=r/\ell,
\]

has zero integrals against the radial volume moments \(1\) and \(r^2\), but is nonzero. Thus responses to just two scalar-curvature profiles can agree while boundary and adjoint conditions fail. `code/curvature_compatibility.py` verifies this null direction and the Green-identity ingredients symbolically. This elementary certification theorem is an original derivation in this package; historical novelty is not asserted.

## E3. Relation to the known causal-diamond generator

The flat diamond-preserving conformal Killing vector is

\[
\zeta=\frac1{2\ell}\big[(\ell^2-t^2-r^2)\partial_t-2t x^i\partial_i\big].
\]

Its lapse on the central slice is \(w_\ell\). For a conformal vacuum and its conformal stress tensor, the ball modular Hamiltonian is \(K_B=(2\pi/\hbar)\int_Bw_\ell T_{00}+c\). This identification is established in [Casini–Huerta–Myers, Eq. (2.20)](https://arxiv.org/pdf/1102.0440). [Jacobson–Visser, Eqs. (3.45), (5.8)](https://arxiv.org/html/1812.01596v3) relates the same generator to causal-diamond mechanics. Its gravitational first law uses gravitational dynamics; the spatial proof above does not. Neither the parabolic weight nor its conformal interpretation is new.

Recovering \(\zeta\) as a geometric action from an unlabelled operational algebra needs substantially more than eigenvalues of \(K\). One needs regional embeddings, an identified stress/energy observable, common clock calibration and a theorem identifying the modular action on the local net. The finite tests below only estimate the lapse part of that problem.

## E4. Operational identifiability of the lapse

Fix independently measured local energy observables \(E_x\), their improvement/boundary convention and physical units. Suppose the accessible modular response has an ansatz

\[
K=\frac{2\pi}{\hbar}\sum_{j=1}^m\theta_j E[f_j]+R+c,
\quad E[f_j]=\sum_x f_j(x)E_x.
\]

For independently preparable tangents \(X_a\), measure \(y_a=\operatorname{Tr}(KX_a)\) and \(M_{aj}=(2\pi/\hbar)\operatorname{Tr}(E[f_j]X_a)\). The coefficient vector is uniquely identifiable on this model space exactly when \(M\) has full column rank, after removing specified constant/central blind directions. With model error \(r_a=\operatorname{Tr}(RX_a)\), least squares has error bounded by \((\|\delta y\|+\|r\|)/s_{\min}(M)\) for exact design; a design error adds \(\|\delta M\|\|\theta\|\) in the numerator with the usual perturbed singular-value bound.

This is a finite linear inverse problem, not a reconstruction of an arbitrary continuum function from finitely many data. Uniqueness refers to the stipulated finite ansatz with fixed/zero remainder, or to its least-squares projection. With an unrestricted unknown \(R\), any coefficient change can be absorbed in \(R\), so the physical lapse is not uniquely determined. A full-rank fit does not prove \(R=0\), and data within one low-energy subspace do not constrain its orthogonal complement. We reserve forty of one hundred independently seeded response directions for validation. The energy density is fixed by the physical hopping Hamiltonian before reconstructing \(K\) or fitting \(w\). No energy observable is defined from the desired lapse.

If only modular automorphisms are measured, central terms are invisible. If the allowed tangents preserve all energies entering a basis function, that coefficient is invisible too. Stress-tensor improvements can move terms between \(E[w]\), boundary charges and additional operators; their convention must be independently fixed. These are actual nonidentifiabilities, not numerical precision issues.

## E5. Reconstruction results in the common free-fermion family

For the one-dimensional chain, \(H=-\sum(c_i^\dagger c_{i+1}+\mathrm{h.c.})\), independent dispersion gives \(v_F=2\). Vacuum two-point data give \(C_{ij}=\sin[\pi(i-j)/2]/[\pi(i-j)]\) and diagonal \(1/2\). We reconstruct \(k=\log[(1-C)/C]\) at 80-digit precision. A general quartic radial fit uses \(w=\ell(a_0+a_2s^2+a_4s^4)\), with no boundary or coefficient constraints.

| Interval sites | Estimated \((a_0,a_2,a_4)\) | Held-out response error |
|---:|---|---:|
| 8 | (0.53386, −0.57565, 0.04866) | 1.366% |
| 16 | (0.50790, −0.50438, −0.00050) | 0.453% |
| 24 | (0.50472, −0.51056, 0.00819) | 0.205% |
| 32 | (0.50237, −0.50310, 0.00157) | 0.138% |

The continuum comparison is \((1/2,-1/2,0)\). Coefficient error is not strictly monotone. The full-matrix relative error at 32 sites is 5.21%, so the success is restricted to the tested low-energy responses. The known continuum role of longer-range modular hopping is discussed by [Eisler–Tonni–Peschel](https://arxiv.org/html/1902.04474v3). This is an independently fitted calibration of a supplied critical model, not a new derivation of relativistic geometry from the Strassen spectrum. One-dimensional intrinsic scalar curvature is zero; no three-dimensional adjoint test is inferred from this table.

For the same free-fermion network class in three dimensions, we use the explicitly supplied Wilson–Dirac Hamiltonian and ball-shaped regional algebra in WP13H. At 27, 57 and 123 sites, the vacuum held-out response errors are 14.70%, 7.11% and 6.77%. The corresponding three-dimensional adjoint RMS defects are 7.32, 10.54 and 1.13 relative to \(2g/\ell\), and boundary conditions also fail. Increasing the external box from 24 to 32 sites per axis at the fixed 57-site region hardly changes the failure. These coarse data do not certify a continuum limit or falsify the continuum CFT theorem. They show that this lattice cutoff, local-energy ansatz and available regional resolution do not yet realize the required certification.

Changing the reference to the \(\beta=2\) thermal state keeps the Hamiltonian and propagation speeds identical but changes the fitted lapse. Small held-out errors persist in some thermal cases while the geometric conditions fail. This is the requested same-propagation/different-modular-response control. Raw response designs, singular values, noise sensitivity, all fit residuals and failed variations are in `data/weight_reconstruction.json`; no outcomes are dropped.

## E6. Weighted spectral curvature and physical scope

For independently realized compatible geometric prices,

\[
dQ=\tfrac12R^{(3)}dV,\qquad
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ,
\qquad
\mathcal S_{{\rm spec},a}[w]=\frac1{2\pi}\sum_{e\,\mathrm{int}}\epsilon_e\int_e w\,ds.
\]

This is a weighted curvature-measure observable, not a Strassen homomorphism. Shared-label fiber uniqueness is unnecessary if all valuations entering the geometric reconstruction are fixed. Edge lengths, simplex compatibility and scale must nevertheless be independently identified. Weak convergence of curvature measures alone is insufficient for exchanging variation and continuum limit; require uniform first-variation control as in WP12.

At flat reference, varying a state-dependent measured lapse gives no extra \(\delta w\,R_0\) term because \(R_0=0\). For a reference-subtracted measure the same statement holds at its reference. If a nonzero background curvature is left unsubtracted, the variation of the weight and of the volume density must both be included.

The exact residual for the supplied geometric perturbation \(\delta R=6+(50/3)br^2\) is evaluated with the independently extracted three-dimensional lapse in `data/curvature_compatibility.json`. Boundary area response is independently \(-4\pi\ell^4/5-20\pi b\ell^6/21\). These cross-checks fail for the fitted coarse weights. They are explicitly **exported-lapse tests on supplied geometric variations**, not measured network backreaction. No three-dimensional physical spectral fiber or dynamic boundary area has been obtained.

## E7. Space-form reference and limitations

For geodesic radius \(r\) in sectional curvature \(\kappa\), let \(s_\kappa'=c_\kappa\), \(c_\kappa'=-\kappa s_\kappa\), and

\[
w_\kappa=\frac{c_\kappa(r)-c_\kappa(\ell)}{\kappa s_\kappa(\ell)}.
\]

The flat limit is continuous. Using the radial Hessian eigenvalues \(w''\) and \((c/s)w'\), and \(\mathrm{Ric}=2\kappa g\), directly verifies

\[
DR^*w_\kappa=\nabla^2w_\kappa-g\Delta w_\kappa-w_\kappa\mathrm{Ric}
=\frac{2c_\kappa(\ell)}{s_\kappa(\ell)}g,
\quad w|_\partial=0,\quad\partial_nw=-1.
\]

The symbolic code checks both curvature signs. A regular normal ball and nonzero \(s_\kappa(\ell)\) are required. The measure is \((R-R_0)dV/2\); holding total volume fixed does not cancel a weighted variation of volume density.

For an appropriate maximally symmetric conformal vacuum, the central-slice norm of the diamond conformal Killing field agrees with this weight after converting the static area radius to geodesic radius. For example in de Sitter, \(r_{\rm area}=L\sin(r/L)\) changes the norm \(L^2[\sqrt{1-r_{\rm area}^2/L^2}-\sqrt{1-R_{\rm area}^2/L^2}]/R_{\rm area}\) into the expression above. This is a verification using a supplied spacetime and vacuum, not an operationally reconstructed curved vacuum in our model. Generic curved regions, nonconformal matter, improvement terms and nonlocal modular operators require additional terms and have not passed the test.
