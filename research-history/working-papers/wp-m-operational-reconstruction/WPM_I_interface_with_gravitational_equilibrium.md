# WPM-I — Interface with gravitational equilibrium (WP15)

28 November 2026. **Result.** WP-M supplies kinematic antecedents for WP15's conditional gravitational theorem: the region family, the modular generator, the lapse, the first law at fixed geometry, and the flat-phase identification of spectral and modular geometry. It does **not** supply the equilibrium principle, the area density, the identification of spectral curvature with an entropy, or any metric dynamics. No fixed-geometry equilibrium calculation of WP13/WP14 is repeated. A one-page summary is in [ledgers/WP15_interface_summary.md](ledgers/WP15_interface_summary.md).

## I1. What WP-M supplies (with the theorem that supplies it)

| Item | Statement | Conditions |
|---|---|---|
| S1. Region family | Operational diamonds \(D(p,q)\) of all centres and scales, with central slices \(\Sigma_D\) | G.1 (order = causal order); central slice needs \(\tau\) or conformal symmetry |
| S2. Physical modular generator | \(\Delta_D^{it}=U(\Lambda_D(-2\pi t))\), vector field \(\zeta_D\), lapse \(w_D=(\ell^2-r^2)/(2\ell)\) | G.2: conformal phase (E.2 in both null directions in 1+1; conformal covariance in \(n{+}1\)) |
| S3. Stress-tensor form | \(K_D=2\pi\int_Bw_D\,T_{00}\,dV+\text{const}\) | **Additional input**: a stress tensor (Diff/conformal covariance with Virasoro/stress-energy). CHM Eq. (2.20) |
| S4. First law at fixed geometry | \(\delta S(\rho_D)=\delta\langle K_D\rangle\) to first order | General modular theory (first-order relative-entropy identity), with a regulator in type III (finite relative-entropy variations) |
| S5. Spectral–modular identification | \(h_{\rm spec}=\lambda^2g_{\rm mod}|_\Sigma\) | F.2: flat phase, covariant price selection, route additivity |
| S6. Lapse–curvature compatibility | \(DR^*_{h_{\rm spec}}w_D=\frac{n-1}{\ell_s}h_{\rm spec}\), \(w|_\partial=0\), \(\partial_nw=-1\) | G.3, \(n\ge2\), flat reference |
| S7. Geometric identity | \(\delta A_{\rm spec}-\frac{n-1}{\ell}\delta V_{\rm spec}=-\frac12\int_Bw_D\,\delta R^{(n)}dV=-2\pi\,\delta\mathcal S_{\rm spec}[w_D]\), with \(\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ\), \(dQ\to\frac12R^{(n)}dV\) | WP15G G.2/G.6 (WP14D): needs realized spectral curvature measure, flat reference, convergence of first variations |

**Model-independent interpretation of \(\frac1{2\pi}\int_Bw_D\,dQ\).** Given S2 and S5–S6, \(w_D\) is the lapse of the *physical modular flow* of the operational diamond, measured in spectral units. \(\mathcal S_{\rm spec}[w_D]\) is therefore the scalar-curvature functional of the intrinsic spectral geometry, **weighted by the diamond's modular lapse**. In words: the modular-time-weighted spectral curvature of the diamond's central slice. That is the content WP-M can certify. Calling it an "entropy" is a separate identification that WP-M does not make.

## I2. What WP15 must establish independently

1. **An equilibrium principle.** Stationarity of a generalized entropy \(S_{\rm gen}=\eta A_{\rm spec}+S_{\rm matter}+S_{\rm other}\) on an independently specified coupled geometry–matter variation domain, at fixed spectral volume (WP15G Postulate EE). **Modular covariance and geometric localization do not imply it.** S2 and S4 hold for *every* state variation at fixed geometry, including those that change \(S\) (WP14G's kernel certificate).
2. **The area density \(\eta\)** in one metric and regulator convention.
3. **Metric variations.** WP-M's reconstruction is kinematic for a *fixed* reference. A variation \(\delta h_{\rm spec}\) requires a physical change of the resource structure or prices, and a common comparison map between geometries (WP15G G3).
4. **The total first variation (G.8),** including comparison, centre and boundary terms, with the same radius, clock and stress tensor as S2–S3.
5. **Reference subtraction** and a **rich family** of diamonds (all centres, scales, timelike normals) with errors \(o(\ell^4)\).
6. **A common realization.** S2/S3 in a conformal phase and S5–S7 with genuine \(n\ge2\) spectral geometry *in the same model*. No such model exists yet (H2).

## I3. The target, restated

With S2–S7 and WP15's inputs 1–6,
\[
\delta\langle K_D\rangle=2\pi\eta\,\delta\mathcal S_{\rm spec}[w_D]
\]
is equivalent to stationarity of \(S_{\rm gen}\) at fixed volume, by S4 and S7. **It remains a postulate (Jacobson-type) until WP15 derives it from an independent dynamics or measure.** WP-M narrows the gap only on the kinematic side. It identifies \(w_D\) as a physical modular lapse of an operational region and \(h_{\rm spec}\) with the modular spatial metric under a stated symmetry hypothesis.
