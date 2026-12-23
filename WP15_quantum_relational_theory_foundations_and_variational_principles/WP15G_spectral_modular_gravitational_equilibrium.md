# WP15G — Spectral–modular gravitational equilibrium

28 November 2026. This report gives a substrate-independent **conditional** gravitational theorem. It does not derive its entropy-equilibrium premise. Reports D and F obtain a new statistical mechanism for coupled entropy stationarity, but do not identify that mechanism with spectral area or a relativistic vacuum.

## G1. Geometry, before equilibrium

Let \((U,g)\) be a smooth bounded spatial domain of dimension \(n\ge2\), with outward normal \(n^a\), mean curvature \(H=\operatorname{div}n\), and scalar-curvature linearization
\[
DR_g[\gamma]=\nabla^a\nabla^b\gamma_{ab}
-\Delta\operatorname{tr}_g\gamma-\operatorname{Ric}^{ab}\gamma_{ab},
\qquad
DR_g^*w=\operatorname{Hess}w-g\Delta w-w\operatorname{Ric}.
\tag{G.1}
\]
The WP14 arbitrary-domain theorem is retained:
\[
\delta A-\lambda\delta V=-\frac12\int_Uw\,DR_g[\gamma]\,dV
\tag{G.2}
\]
for every smooth independent metric variation and boundary normal displacement if and only if
\[
DR_g^*w=\lambda g,\qquad w|_{\partial U}=0,\qquad
\partial_nw=-1,\qquad H=\lambda.
\tag{G.3}
\]
The last condition also follows from the preceding ones at a sufficiently regular boundary. Restricted physical tangent spaces give only a projected identity; they do not imply the full differential equation.

**Proof of the implication used here.** Twice integrate the two divergence terms of \(DR\) by parts. With \(w=0\) on the boundary the result is
\[
\int_UwDR[\gamma]
=\int_U\gamma:DR^*w
+\int_{\partial U}\partial_nw\,
(\operatorname{tr}\gamma-\gamma_{nn}).
\]
Insert (G.3) and use
\(\delta V=\frac12\int_U\operatorname{tr}\gamma+\int_{\partial U}f\) and
\(\delta A=\frac12\int_{\partial U}(\operatorname{tr}\gamma-\gamma_{nn})
+\int_{\partial U}Hf\).
The displacement terms cancel. Conversely arbitrary interior \(\gamma\) forces the adjoint equation; arbitrary boundary normal derivatives of \(\gamma\) force \(w=0\); arbitrary boundary traces force \(\partial_nw=-1\); and arbitrary \(f\) forces \(H=\lambda\). These independent boundary jets can be prescribed in a collar. \(\square\)

For connected bounded Euclidean \(U\), (G.3) forces a ball:
tracing gives \(\Delta w=-n\lambda/(n-1)\); integrating and using the flux gives
\(\lambda=(n-1)A/(nV)>0\).
Then \(\operatorname{Hess}w=-\lambda g/(n-1)\). Completing the square yields
\(w=\lambda(\ell^2-|x-x_*|^2)/(2(n-1))\).
Every boundary component is a full sphere of that same center and radius: it is an open and closed embedded hypersurface in that sphere. There can be only one, and boundedness selects its interior. The normal derivative fixes \(\ell=(n-1)/\lambda\).

This is a geometric characterization, not a microscopic selection principle. Curved domains need additional hypotheses: the product cylinder
\((0,\pi/k)\times S^{n-1}(r_0)\), \(k^2=(n-2)/r_0^2\), with \(w=\sin(kt)/k\) and \(\lambda=0\), obeys (G.3) for \(n\ge3\) and is not a ball. In \(n=1\), \(DR^*=0\), so the curvature rigidity argument is unavailable. WP14D contains the complete boundary derivation and a quantitative estimate under explicit convexity and uniform residual assumptions.

## G2. Spectral curvature and nested regions

Suppose genuine compatible resource prices independently realize the shared-label simplex valuations of an actual shape-matched three-dimensional Regge geometry. With the specified interior convention,
\[
dQ_a=\sum_{e\ {\rm interior}}\epsilon_e\,d\ell_e
\ \longrightarrow\ \frac12R^{(3)}\,dV,
\qquad
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ.
\tag{G.4}
\]
Boundary hinge terms belong to the full Regge identity; they are not silently inserted into the restricted interior measure. The weighted quantity is a curvature functional of realized spectral geometry, **not a new semiring homomorphism**.

For a finite signed curvature measure and independently calibrated radius \(r\),
\[
w_\ell(r)=\frac{(\ell^2-r^2)_+}{2\ell},\qquad
\int w_\ell\,dQ=\frac1\ell\int_0^\ell s\,Q(\{r<s\})\,ds.
\tag{G.5}
\]
Indeed \(w_\ell(r)=\ell^{-1}\int_0^\ell s\,1_{\{r<s\}}ds\); finite total variation permits Fubini. Edge segments crossing a subregion are restricted as measures, rather than being replaced by a newly completed boundary action. A monotone relabelling of a nested family preserves order while changing (G.5); nesting alone cannot determine \(r\) or \(\ell\).

At a flat reference, under convergence of the **first variations** as well as the measures, (G.2) becomes
\[
\delta A_{\rm spec}-\frac2\ell\delta V_{\rm spec}
=-\frac12\int_{B_\ell}w_\ell\,\delta R^{(3)}dV
=-2\pi\,\delta\mathcal S_{\rm spec}[w_\ell].
\tag{G.6}
\]
The derivative of \(w\) or \(dV\) times the reference curvature vanishes here. At a curved reference those terms require reference subtraction and the appropriate space-form lapse; they cannot be dropped. Weak convergence of \(Q_a\) alone does not imply convergence of derivatives. Uniformly small functions \(a\sin(t/a^2)\) already show the failure.

If \(\delta R^{(3)}\) is approximately constant, (G.6) reduces to
\(\delta A|_V\simeq-(2\pi\ell/5)\delta S_{\rm spec}^{\rm int}\).
The weighted form is the correct statement for spatially varying perturbations.

## G3. Minimal gravitational postulate and the comparison problem

**Postulate EE.** On an independently specified physical family of coupled geometry–matter variations about a local vacuum reference,
\[
\left.dS_{\rm gen}(B)\right|_{dV_{\rm spec}=0,\ dC_a=0}=0,\qquad
S_{\rm gen}=\eta A_{\rm spec}+S_{\rm matter}+S_{\rm other},
\tag{G.7}
\]
for the required regions and timelike normals. The density \(\eta>0\) is universal in one physical metric and regulator convention. “Other” includes independently derived contact, center, higher-curvature or boundary contributions; its first variation must be included or shown negligible at the order used.

The domain may not be defined by deleting directions that fail (G.7). It must contain actual integrable nonzero geometry and matter responses. A unique exact ground-energy shell, a pure change of frame, or a fitted \(A\)-dependent multiplicity does not meet this requirement.

Changing the geometry may change the algebra, trace, accessible center and comparison maps. The fixed-algebra first law \(dS=\operatorname{Tr}(d\rho\,K_0)\) is then insufficient by itself. One needs a specified pullback to common observables or a common microscopic model and must account for measure/embedding variations. For the theorem below assume the resulting **total retained infrared first variation**, including any such comparison terms, has the independently verified form
\[
dS_{\rm matter}+dS_{\rm other}
=\frac{2\pi}{\hbar}\int_{B_\ell}w_\ell\,\delta\langle T_{uu}\rangle\,dV
+r_{\rm m}(\ell).
\tag{G.8}
\]
If an additional scalar, boundary work or nonlocal term survives at order \(\ell^4\), it changes the conclusion. Equation (G.8) is a physical hypothesis, not a consequence of naming an operator “modular Hamiltonian.”

In a type-III continuum algebra a sharp-region density matrix and finite von Neumann entropy need not exist. Use a common regulator, finite relative-entropy first variations or another justified subtraction. The regional stress integral in (G.8) is a pairing for the variation under those assumptions. It is not automatically a sharply localized self-adjoint operator equal to the full standard modular generator, which includes complementary action.

The explicit equilibrium premise follows the conditional strategy of [Jacobson](https://arxiv.org/abs/1505.04753). The present derivation below is given in full to expose the additional spectral realization and error assumptions.

## G4. Conditional gravitational theorem

**Theorem G1.** Assume, in one physical model and one scaling/comparison scheme:

1. the operational regions admit a common \(3+1\) Lorentzian continuum and independently calibrated spatial geometry, with (G.4)–(G.6);
2. actual modular data give (G.8), with the same radius, clock and stress tensor;
3. the physical area density is \(\eta=1/(4\hbar G)\), fixed independently of the variations;
4. EE holds on the declared coupled fixed-volume domain;
5. the reference slice has vanishing extrinsic curvature, the reference is flat, and the stress tensor is reference-subtracted with \(T^{(0)}_{ab}=0\) in a fixed subtraction/comparison convention for the stated linearized formula;
6. all geometric, modular, equilibrium and regulator residuals in the resulting weighted equation are \(o(\ell^4)\), uniformly for each fixed tested perturbation, point and normal.

Then the corresponding weighted linearized Einstein equation holds up to those errors:
\[
\int_{B_\ell}w_\ell
\left(\delta G_{uu}-8\pi G\,\delta\langle T_{uu}\rangle\right)dV
=o(\ell^4).
\tag{G.9}
\]
If the family contains shrinking balls at every point and an open set of timelike unit normals, the same physical tensor perturbation \((\delta g,\delta T)\) is admissible in the comparisons for those normals, and the response tensor is continuous, it determines the local linearized tensor equation on those physical variations. Different perturbations selected separately for different normals would not suffice.

**Proof.** At fixed volume, combine EE, (G.6) and (G.8):
\[
\frac{2\pi}{\hbar}\int w_\ell\,\delta T_{uu}
=\frac{\eta}{2}\int w_\ell\,\delta R^{(3)}
+o(\ell^4).
\]
The Gauss identity is
\(R^{(3)}+K^2-K_{ab}K^{ab}=2G_{uu}\).
At \(K_{ab}=0\), its first variation gives
\(\delta R^{(3)}=2\delta G_{uu}\), with the normal varied consistently in the geometric contraction. The flat reference has \(G^{(0)}_{ab}=0\), and the stated stress subtraction has \(T^{(0)}_{ab}=0\); therefore the normal-variation terms vanish and both contractions are of the same fixed linearized tensor with the reference normal. Without that subtraction one must retain \(2T^{(0)}_{ab}u^a\delta u^b\), or linearize a consistently matched nonzero background equation instead. Substituting \(\eta\) gives (G.9).

The positive kernel has mass
\[
\int_{B_\ell}w_\ell\,dV=\frac{4\pi\ell^4}{15}.
\]
Dividing by that mass gives a normalized approximate identity. For continuous \(F\), its average tends to \(F(x)\), since the average error is bounded by \(\sup_{|y-x|\le\ell}|F(y)-F(x)|\). The normalized residual tends to zero. Thus the symmetric tensor \(E_{ab}=\delta G_{ab}-8\pi G\delta T_{ab}\) has \(E_{ab}u^au^b=0\) for an open set of timelike unit vectors. Homogeneity extends this to an open timelike cone, and a quadratic polynomial vanishing on an open set has all coefficients zero. \(\square\)

For \(C^4\) test responses in the flat reference, the normalized average is
\[
F(x)+\frac{\ell^2}{14}\Delta F(x)+O(\ell^4).
\tag{G.10}
\]
This follows from isotropy, odd-moment cancellation and
\(\langle x_ix_j\rangle_w=\delta_{ij}\ell^2/7\).
It explains the needed small-ball control. A fixed radius is insufficient: the Fourier multiplier is \(15j_2(|k|\ell)/(|k|\ell)^2\), which vanishes at nonzero roots of \(j_2\). A plane-wave response at such a frequency is invisible to all translated averages at that radius. The new code verifies the moments and an explicit blind mode, without presenting it as a microscopic gravity simulation.

The continuum small-ball statement means a controlled regime with regulator length divided by \(\ell\) tending to zero while \(\ell\) is small compared with curvature and excitation scales. Sending \(\ell\) below a fixed microscopic cutoff is not justified.

The fixed-flat-reference theorem has no arbitrary cosmological term added after the fact. In the locally maximally symmetric comparison formulation, or a trace-free constraint formulation, the reference scalar remains an additional freedom. If the resulting equation is \(G_{ab}-8\pi G T_{ab}=\Phi g_{ab}\), stress conservation and the Bianchi identity imply \(\nabla_b\Phi=0\), hence a cosmological constant. A single linearized result does not prove a nonlinear field theory; that needs compatible hypotheses about every relevant local background and the corresponding nonlinear physical domain.

## G5. Can the equilibrium postulate now be derived?

| Route | New or retained theorem | What is still needed for gravitational EE |
|---|---|---|
| Relative-entropy equilibrium | Fixed-reference constrained Gibbs projection; varying-reference zero valley and force-normalization obstruction (C) | Independent dynamics, geometry measure/force, physical comparison and an area-entropy identification |
| Relational statistical mechanics | Actual quantum shape and matter variables; exact shell counting; local-transfer conditions; nonzero compensating entropy directions (D/F) | Same-model spectral area, relativistic vacuum, rich regions/normals and a controlled common limit |
| Common action–entropy origin | Exact trace replica identity; mixed-derivative theorem and authentic stationary-action counterexample (E) | A physical geometric action and a condition on its replica mixed derivative or independently derived constraint/Ward identity |

The strongest new positive result is the second route at finite statistical level. It establishes that nontrivial compensation can be derived from independent state counts and a physical domain. It does **not** establish the specific \(\eta A_{\rm spec}\) term. Equality of two branch counts is not a universal gravitational law.

The third route needs more than an \(n=1\) saddle. On a fixed constraint manifold, \(d\Gamma_1=0\) yields entropy stationarity precisely when \(d\,\partial_n\Gamma|_1=0\). A moving replica saddle can have nonzero response, and E computes one from an actual two-level trace. Thus a common action/entropy origin gives a controlled explanation of coefficient consistency, but is not a general stationarity implication.

Known gravitational first laws can give entropy stationarity using gravitational equations and boundary charges. That is a valid equivalence inside a gravitational theory, but does not derive gravity from nongravitational relational data. [Jacobson–Visser, §4.3](https://arxiv.org/abs/1812.01596) explicitly distinguishes these variation settings.

## G6. Normalization and UV accounting

The corrected WP11 common-scalar-measure benchmark is preserved:
\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi)}{12\pi}J,\qquad
\eta_{\rm ind}=\frac{1-6\xi}{48\pi}J
=\frac{G_{\rm ind}^{-1}}{4\hbar}.
\tag{G.11}
\]
Here \(J\) is the same regulated proper-time integral in both calculations and the nonminimal contact contribution is included. This is a consistency result for that determinant, not a measurement of the physical \(\eta\) of the shape model or of the QCA vacuum. Depending on matter, bare terms and subtraction, positivity of the full coupling needs its own check.

A Wilsonian split must count integrated UV modes once: their entropy contribution is represented in renormalized geometric/contact terms, while \(S_{\rm matter}\) contains the retained modes. Adding the full UV entanglement again to an already induced geometric coefficient double counts. A 1PI action, Wilsonian action and Lorentzian Hamiltonian have different definitions and domains; Report E keeps them distinct.

Therefore WP15 establishes G1 as a model-independent implication and advances its statistical premise in a separate finite realization. It does not report derived Jacobson equilibrium, a measured Newton constant, or a common microscopic gravitational model.
