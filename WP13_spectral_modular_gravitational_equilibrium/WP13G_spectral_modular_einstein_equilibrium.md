# WP13G — Spectral–modular Einstein equilibrium

28 November 2026. **The weighted Einstein projection follows conditionally with the stated coefficient. WP13 does not derive its stationarity hypothesis from the microscopic model.** The distinction between a conditional field-equation implication and an established physical equation is maintained throughout.

## G1. Precisely stated conditional theorem

At a smooth flat reference ball in a three-dimensional spatial slice, assume:

1. Compatible, operationally realized shared-label spectral prices determine the piecewise-flat metric, its scale and interior curvature measure, with the uniform first-variation continuum control needed by WP12.
2. The physical regional reference state has a modular generator whose independently calibrated energy density and lapse are those of the appropriate conformal vacuum. The modular clock and spectral distances use the same physical units.
3. The lapse passes the adjoint and boundary certification of WP13E, and the operational volume and area are independently measured.
4. The geometric entropy has a universal coefficient \(S_{\rm geom}=\eta A+\cdots\), with any additional first-order terms explicitly accounted for.
5. An independently justified physical tangent domain at fixed volume obeys \(dS_{\rm gen}=0\).

Then the geometric identity and the quantum entropy first law give

\[
\boxed{\delta S_{\rm gen}|_V=-2\pi\eta\,\delta\mathcal S_{\rm spec}[w]
+\delta\langle K_B\rangle=0.}\tag{G1}
\]

The first law uses the reference operator \(K_B\), not the derivative of the expectation of a simultaneously varied \(-\log\rho\) without its additional term. Algebra/geometry changes require a specified comparison prescription. Equation (G1) has the status of an implication, not a microscopic definition of the state space or a new modular constraint.

The physical model establishes finite regional modular data and nontrivial admissible tangents. It also exhibits nonzero residuals on those tangents. It does not establish assumptions 1–5 jointly in three dimensions. WP13B's selected line fiber and WP13D's supplied chiral net cannot fill these gaps by identification.

## G2. Coefficient and spacetime projection

At flat reference,

\[
\delta\mathcal S_{\rm spec}[w]=\frac1{4\pi}\int_Bw\,\delta R^{(3)}dV,
\qquad
\delta\langle K_B\rangle=\frac{2\pi}{\hbar}\int_Bw\,\delta T_{uu}dV.
\]

Thus (G1) becomes \((\eta/2)\int w\delta R^{(3)}=(2\pi/\hbar)\int w\delta T_{uu}\). The Gauss relation, with consistent unit normal and signature \((-+++)\), is

\[
2G_{uu}=R^{(3)}+K^2-K_{ab}K^{ab}.
\]

At a reference slice with \(K_{ab}=0\), its extrinsic part has zero first variation. With \(\eta=1/(4\hbar G)\),

\[
\boxed{\int_Bw\,[\delta G_{\mu\nu}-8\pi G\,\delta T_{\mu\nu}]u^\mu u^\nu\,dV=0.}\tag{G2}
\]

No Einstein equation was used in these substitutions. The geometric theorem, the CFT modular input and stationarity were used. For \(K_{ab}\ne0\), the variation of \(K^2-K_{ab}K^{ab}\), including the inverse metrics in contractions, must be retained. A single intrinsic spatial measurement does not determine those terms.

## G3. Weighted integrals to pointwise equations

For a continuous scalar \(f\), centered Euclidean balls satisfy

\[
\int_{B_\ell}w_\ell dV=\frac{4\pi\ell^4}{15},\qquad
\frac{\int_{B_\ell}w_\ell f\,dV}{4\pi\ell^4/15}\longrightarrow f(0).
\]

For \(C^4\) functions, angular averaging gives \(f(0)+\ell^2\Delta f(0)/14+O(\ell^4)\). This is an approximate-identity argument; it needs a regime with microscopic cutoff \(a\ll\ell\ll L_{\rm curvature},L_{\rm state}\), and errors that vanish after dividing by \(\ell^4\). A fixed absolute residual that looks small before this division is not sufficient. Lebesgue differentiation gives an almost-everywhere version under the appropriate local integrability assumptions.

One radius is insufficient even when all centers are tested. The Fourier transform of the parabolic ball kernel is proportional to

\[
\frac{(3-z^2)\sin z-3z\cos z}{z^5},\qquad z=|k|\ell.
\]

It has nonzero roots. A plane wave at such a root has zero weighted integral for every translated ball of that fixed radius, while being nonzero pointwise. A finite list of low moments or a small family of balls does not establish local field equations.

After shrinking balls, (G2) gives the one-normal projection. If the same symmetric tensor \(E_{\mu\nu}\) obeys \(E_{\mu\nu}u^\mu u^\nu=0\) for every unit timelike normal, homogeneity extends the quadratic form to the open timelike cone; a quadratic polynomial vanishing on an open set vanishes identically. Thus \(E=0\). This step needs one common Lorentzian metric, stress tensor and identification of normals; unrelated fits of modular operators do not provide them.

## G4. Cosmological term and nonlinear scope

Exact zero projections for all timelike normals imply an exactly zero tensor; they do not by themselves leave an arbitrary multiple of the metric. Cosmological freedom enters through the choice of reference vacuum/curvature, or when the derived projection is specified only up to a scalar reference term. If \(G_{\mu\nu}-8\pi GT_{\mu\nu}=f g_{\mu\nu}\), the contracted Bianchi identity and stress-energy conservation imply \(\partial_\nu f=0\), hence \(f=-\Lambda\). The gravitational coupling must be universal for this argument.

About a nonflat reference, the linearized equation includes \(\delta(\Lambda g_{\mu\nu})\) and any varied reference cosmological term. The reference-subtracted curvature measure of WP13E must be used. These terms cannot be recovered by applying the flat formula unchanged.

The actual result here is a linearized conditional equation about a specified reference. The full nonlinear equation requires the hypotheses at every appropriate local reference, consistency between those references and a controlled continuation beyond first order. No complete nonlinear theory follows from one linearized area–volume identity, one energy projection or a finite network.

## G5. Nonconformal and algebraic limitations

Relevant deformations can add trace/operator contributions and alter the small-ball scaling. [Speranza](https://arxiv.org/html/1602.01380v1) identifies contributions proportional to \(\ell^{2\Delta}\); at and below half the spacetime dimension their behavior can compete with or dominate the assumed energy term, with special logarithmic cases. See also [Casini–Galante–Myers](https://arxiv.org/abs/1601.00528). They cannot be renamed \(T_{00}\) without an independent argument. The present target is the controlled conformal regime.

Relative-entropy positivity and its quadratic Fisher/BKM form are exact quantum statements, but identifying that quadratic form with a gravitational canonical energy needs the additional gravitational/holographic structure used in [Lashkari–Van Raamsdonk](https://arxiv.org/abs/1508.00897). Likewise, the [JLMS modular relation](https://arxiv.org/abs/1512.06431) is not a statement that a sum of geometric and matter modular charges annihilates all physical states. WP13F gives finite counterexamples to that inference.

## G6. Outcome of the required residual test

For the independently allowed finite Gaussian preparation family, choose a tangent \(X=\delta C\) orthogonal to \(I\) and the independently specified regional hopping matrix \(h_B\). Geometry and link-count volume are held fixed. The projection of \(k_B\) onto this tangent space gives \(\delta\langle K_B\rangle\ne0\), while \(\delta S_{\rm geom}=\delta\mathcal S_{\rm spec}=\delta V=0\). Consequently \(\mathcal E_B\ne0\) for every fixed \(\eta\); fitting a different coefficient cannot rescue this case.

These are allowed state preparations with fixed regional expectation budgets, not a claim of ground-state-preserving or globally energy-conserving Hamiltonian motion. Imposing the exact total ground energy of a unique pure finite vacuum would instead remove all nontrivial two-sided state variations and give a vacuous test. The missing physics is a nontrivial, independently derived *coupled* geometry–matter domain, not the algebraic possibility of writing a condition that selects the kernel of the desired entropy derivative.

**Decision:** Gate 7 is a conditional mathematical implication. A derived gravitational equation is not achieved.
