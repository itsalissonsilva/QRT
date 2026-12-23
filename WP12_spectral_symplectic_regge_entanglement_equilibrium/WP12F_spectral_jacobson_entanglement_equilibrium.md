# WP12F — Spectral Regge curvature and entanglement equilibrium

28 November 2026. The proposed coefficient −2pi ell/5 is correct under the stated first-order, slowly varying intrinsic-curvature hypotheses. A weighted version removes the constant-curvature approximation at linear order about a flat ball. Neither relation derives microscopic entanglement equilibrium.

## F1. Two thermodynamic arguments, with different inputs

In [Jacobson 1995](https://arxiv.org/pdf/gr-qc/9504004), a local null horizon has vanishing expansion and shear at its reference point. Raychaudhuri gives theta=−lambda R_ab k^a k^b at leading order. With boost heat flux −kappa integral lambda T_kk and Unruh temperature hbar kappa/(2pi), imposing delta Q=T eta delta A for all null directions gives R_ab+f g_ab=(2pi/(hbar eta))T_ab. Stress conservation and the contracted Bianchi identity fix f=−R/2+Lambda. This assumes local thermodynamic equilibrium and a universal area density; it is not an entropy extremization on a spatial lattice.

[Jacobson 2016](https://arxiv.org/html/1505.04753v3) instead assumes stationarity of total vacuum entanglement in small fixed-volume diamonds. For conformal matter the state first law and the conformal-ball modular generator supply the matter variation. For nonconformal matter an additional small-ball entropy hypothesis is required. The two derivations should not be identified. The following geometric proofs are independent calculations of their relevant spatial ingredient.

## F2. Independent small-ball derivation

Work in three spatial dimensions, c=k_B=1, dimensionless entropy, and retain hbar. On a geodesic ball of radius r, angular averaging of the normal-coordinate determinant gives

\[
V(r)=\frac{4\pi r^3}{3}\left(1-\frac{R(0)r^2}{30}\right)
+O(r^7[|\mathrm{Rm}|^2+|\nabla^2\mathrm{Rm}|]),
\]

\[
A(r)=4\pi r^2\left(1-\frac{R(0)r^2}{18}\right)
+O(r^6[|\mathrm{Rm}|^2+|\nabla^2\mathrm{Rm}|]).
\]

Indeed sqrt(g)=1−Ric_ij x^i x^j/6+..., integral n_i n_j dOmega=(4pi/3)delta_ij, and A=dV/dr. At flat reference radius ell,

\[
\delta V|_r=-\frac{2\pi\ell^5}{45}\delta R,\qquad
\delta r|_V=\frac{\ell^3}{90}\delta R,
\]

so

\[
\boxed{\delta A|_V=-\frac{2\pi\ell^4}{15}\delta R.}
\]

Meanwhile delta S_spec^int=(4pi)^{-1}V0 delta R=ell³ delta R/3. Eliminating delta R yields

\[
\boxed{\delta A|_V=-\frac{2\pi\ell}{5}\delta S_{\rm spec}^{\rm int}}
\]

to first order with negligible curvature variation across the ball. With curvature gradients, the omitted first-order terms are of order ell^6 times second curvature derivatives; quadratic perturbations contribute order ell^6 |Rm|². Odd gradients average away for a centred smooth ball. Relative error statements require a nonzero leading scalar response; trace-free perturbations need absolute bounds.

The relation uses the **interior** curvature. Keeping the Regge boundary bending term would fail already for a flat ball. ell is the flat reference radius defined by V0=4pi ell³/3, not the curved radius adjusted by the root solve.

## F3. Weighted linearized bridge: a precise extension

**Proposition F.1 (geometric, no Einstein equation).** Let h_ij be a smooth metric variation of the Euclidean ball B_ell. Define

\[
w_\ell(x)=\frac{\ell^2-|x|^2}{2\ell},\quad
DR[h]=\partial_i\partial_jh_{ij}-\Delta h_{ii}.
\]

Allow any first-order boundary displacement. Then

\[
\boxed{\delta A-\frac2\ell\delta V
=-\frac12\int_{B_\ell}w_\ell DR[h]d^3x.}\tag{F.1}
\]

**Proof.** Twice integrate by parts. Since w vanishes at the boundary and its outward derivative is −1, the boundary contribution to integral w DR is integral(h_nn−tr h)=−2 delta A for a fixed coordinate sphere. In the bulk Hess(w)−delta Delta(w)=2delta/ell, so its contribution is (2/ell)integral tr h=(4/ell)delta V. A normal displacement f changes A by integral (2/ell)f and V by integral f, and therefore cancels in the left side. This proves (F.1). No field equation, action, entropy density or Hamiltonian constraint was used.

Let the curvature measure be dQ=(1/2)R dV and define the weighted spectral curvature measure, when local spectral realization is independently available, by

\[
S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ,
\quad S_{\rm spec,a}[w]=\frac1{2\pi}\sum_{e\rm\ int}\epsilon_e\int_e w\,ds.
\]

Under weak convergence and uniform first-variation control,

\[
\boxed{\delta A|_V=-2\pi\,\delta S_{\rm spec}[w_\ell].}\tag{F.2}
\]

The weighted edge expression is a curvature-measure observable. It is **not** a new Strassen spectral point, nor is it the ordinary alternating scalar V1 sum with a single arbitrary weight per tetrahedron. Its weight requires a calibrated centre, radius and radial distance; this is additional operational information. The constant-curvature case uses integral w/V0=ell/5 and recovers the original bridge.

The underlying area–volume identity belongs to causal-diamond mechanics; the related gravitational first laws are developed by [Jacobson–Visser](https://arxiv.org/abs/1812.01596), particularly section 3.2 of the [published paper](https://pure.uva.nl/ws/files/58720193/SciPostPhys_7_6_079.pdf). Our contribution is its explicitly conditional spectral-Regge formulation, proof without an assumed gravitational equation, computational error audit, and application to the common-model obstructions. No historical priority is claimed for the geometric identity.

## F4. A nonconstant-curvature correction that cannot be normalized away

Consider the positive metric, for sufficiently small epsilon,

\[
g_{ij}=\delta_{ij}-\frac\epsilon3(r^2\delta_{ij}-x_ix_j)(1+br^2).
\]

It obeys g_ij x^j=x_i, so the radial coordinate is geodesic distance. Its linearized scalar curvature and fixed-volume responses are

\[
\partial_\epsilon R|_0=6+\frac{50}{3}br^2,
\]
\[
\partial_\epsilon A|_V=-\frac{4\pi\ell^4}{5}-\frac{20\pi b\ell^6}{21},\quad
\partial_\epsilon Q_{\rm int}=4\pi\ell^3+\frac{20\pi b\ell^5}{3}.
\]

Consequently

\[
\boxed{\partial_\epsilon(A|_V+\ell Q_{\rm int}/5)=\frac{8\pi b\ell^6}{21}.}\tag{F.3}
\]

Thus the unweighted relation has a nonzero, known correction even at first order when b ell² is not negligible. By contrast partial_epsilon(A|V+Q[w])=0 exactly. `code/bridge_identities.py` proves these polynomial identities symbolically. This is a negative control against treating the proposed approximate bridge as an exact finite-ball identity. Shrinking ell removes the relative derivative correction, as expected.

For anisotropic tests use

\[
h_{ij}=-\tfrac13[\delta_{ij}x^TRx+r^2R_{ij}-x_i(Rx)_j-(Rx)_ix_j
-\tfrac{\operatorname{tr}R}{2}(r^2\delta_{ij}-x_ix_j)]
\]

with Ricci coefficient R=diag(1,2,3), compared to 2I. Their scalar trace is the same and their leading area responses agree in the continuum. A trace-free diag(−1,0,1) control has zero first-order scalar and area response. Finite triangulations break rotational averaging; those anisotropic artifacts are recorded rather than interpreted as new physics.

## F5. Nonflat references and extrinsic curvature

For a three-dimensional space-form reference of sectional curvature kappa, set s=s_kappa, c=s', and

\[
w_\kappa(r)=\frac{c(r)-c(\ell)}{\kappa s(\ell)}
\]

with its continuous flat limit. At the reference sphere w=0 and partial_n w=−1. The adjoint of the scalar-curvature linearization is

\[
DR^*w=\nabla^2w-g\Delta w-w\operatorname{Ric}
=\frac{2c(\ell)}{s(\ell)}g.
\]

The same integration by parts gives delta A−[2c(ell)/s(ell)]delta V=−(1/2)integral w_kappa delta R dV. This formula assumes a regular ball inside the normal neighbourhood and a smooth reference; conjugate-point and degenerate-boundary limits are excluded. For a constant scalar variation the unweighted coefficient becomes the volume average of w_kappa, not universally ell/5.

At nonzero reference curvature, delta(R dV)=delta R dV+R0 delta(dV). The appropriate weighted measure is the **reference-subtracted** (R−R0)dV; fixed total volume does not cancel a weighted delta(dV) term. Varying the reference cosmological constant also requires its explicit subtraction term.

To turn intrinsic curvature into spacetime energy curvature use

\[
2G_{uu}=R^{(3)}+K^2-K_{ab}K^{ab}.
\]

At K_ab=0 the extrinsic contribution is quadratic, so delta R^(3)=2delta G_uu at first order (with a consistent transported unit normal). At K_ab≠0, vary the entire quadratic expression, including inverse metrics used in contractions. Ignoring this linear extrinsic response is incorrect. A fixed-area shape manifold does not provide these independent extrinsic variables.

## F6. Independent numerical validation and limits

The experiment uses the nested tetrahedral balls described in WP12E. Volume, boundary area and interior curvature are separate computations; no curvature normalization is fitted. Datasets contain fixed-volume errors, minimum Gram eigenvalues, shape quality, full boundary terms, exact valuation residuals, and both weighted and unweighted area-response residuals.

Constant-curvature tests use k=−0.03,−0.01,0,0.01,0.03 with ell=1; independent smooth-ball controls also vary ell=1,0.5,0.25. The nonconstant model uses b=1 and these three radii. First variations use ±0.0002; the supplementary control repeats at half and double this amplitude. The weights integrate the quadratic radial lapse exactly along each reference edge. A finite polyhedral reference has radius slightly above ell after its volume calibration; its own reference radius is used in the weight and this difference vanishes with refinement.

The unweighted constant-curvature residual decreases with refinement. These errors use k=0.01, ell=1; the unweighted residual is divided by |ell delta Q/5| and the weighted residual by |delta A|.

| Tetrahedra | Interior-curvature relative error | Unweighted bridge relative residual | Weighted bridge relative residual |
|---:|---:|---:|---:|
| 20 | 47.14% | 79.42% | 9.80% |
| 160 | 38.96% | 48.81% | 3.70% |
| 1280 | 24.83% | 29.44% | 1.32% |
| 10240 | 13.99% | 15.52% | 0.402% |
| 81920 | 7.42% | 7.91% | 0.0943% |

The first-variation isotropic weighted residual at the finest mesh is 0.123% of |dA|; the nonconstant ell=1 residual is 0.157%. The finite-k weighted number also contains second-order curvature effects and must not be substituted for the linearized error. The smallest element quality stays above 0.2506, maximum valuation-identity error is 1.21e−11, and maximum volume error is 2.05e−14. These are measured finite-size results, not universal error bounds. The unweighted nonconstant residual changes sign with refinement because mesh bias can cancel the physical gradient correction; a small isolated residual would therefore be misleading. Final values and all controls are in `data/regge_summary.json` and the figures.

These are supplied-geometry calibrations. Stage 2's coherent quantum tetrahedra are not yet assembled into a controlled curved ball, and Stage 3 has no operational spectral pricing experiment that supplies its metric independently. The numerical results therefore support Gate 6's geometric branch, not Gates 4 or 7.

## F7. Conditional spectral equilibrium and Einstein coupling

Assume separately: a local relativistic matter vacuum with the conformal-ball modular Hamiltonian, a universal UV entropy coefficient eta, a common physical metric/volume/time calibration, and a restricted physical variation domain on which generalized entropy is stationary. The dimensionless modular generator is

\[
K_B=\frac{2\pi}{\hbar}\int_B w_\ell T_{00}\,d^3x+\text{constant}.
\]

For a slowly varying perturbation, integrating w gives

\[
\delta\langle K_B\rangle=\frac{8\pi^2\ell^4}{15\hbar}\delta\langle T_{00}\rangle.
\]

The proposed equation is then a valid **conditional reformulation**:

\[
-\frac{2\pi\eta\ell}{5}\delta S_{\rm spec}^{\rm int}
+\delta\langle K_B\rangle=0.
\]

With eta=1/(4hbar G), K_ab=0 at reference, and the above coefficients, division by 4pi eta ell^4/15 yields delta G_uu=8pi G delta T_uu. More generally the weighted version reads

\[
-2\pi\eta\,\delta S_{\rm spec}[w_\ell]+\delta\langle K_B\rangle=0.
\]

For the tensor equation one needs the condition at every point and every unit timelike normal, a common conserved stress tensor, Lorentzian calibration, and consistency of the reference vacuum/cosmological term. A single ball or slice determines only one projection. Linear variations about a fixed reference establish a linearized equation there; extending to arbitrary local backgrounds requires the same hypotheses at every local reference. An unproved statement about arbitrary finite nonlinear states is not obtained.

Nonconformal theories can have additional relevant-operator and trace contributions to small-ball entropy. These cannot simply be renamed T00; [Casini–Galante–Myers](https://arxiv.org/abs/1601.00528) and [Speranza](https://arxiv.org/abs/1602.01380) give precise limitations and perturbative analyses. The finite lattice tests in WP12G establish neither a three-dimensional conformal vacuum nor this ball generator.

## F8. The physical variation domain is a substantive obstruction

The common finite model is the four-spin invariant space tensored with two matter qubits. Gauge-invariant exchange and geometry–matter interactions are permitted microscopic dynamics. A natural independently defined positive quantum volume is V=sqrt((2/9)|J1 dot(J2 cross J3)|) in area-conversion units. At spin one half it is proportional to the identity. Fixing V therefore removes **no** state tangent directions in that sector. Face areas are likewise fixed by the representations.

WP12G computes a gauge-preserving quench in this same sector with regional entropy derivative approximately −0.02697893522, while V and all face areas remain fixed. It is an explicit counterexample to the implication “protected sector + symplectic dynamics + fixed volume => entanglement equilibrium.” It does not satisfy Jacobson's small-ball vacuum assumptions, so it does not refute that conditional argument.

More generally, at a faithful regional density matrix rho, dS=Tr(K delta rho), K=−log rho. If the allowed tangent domain contains every traceless matter variation at fixed geometry and volume, stationarity forces K to be scalar on that accessible matrix block. If centre probabilities may also vary, their modular derivatives impose further equalities. A nontrivial vacuum modular Hamiltonian therefore needs a **restricted or correlated** state–geometry variation domain. Protection and group averaging alone do not supply it.

The TDVP determines actual vector fields and admissible tangents on its state family, but it does not impose dS_gen=0 on that family. Unitary evolution preserves total fine-grained entropy; it need not extremize regional entropy. Microcanonical typicality at fixed energy can motivate a different entropy extremum, only after specifying the ensemble, coarse graining and dynamics. Adding an engineered dissipator with a chosen stationary state would supply new physics and would not by itself derive the area coefficient or Einstein response.

At higher spin, the reconstructed volume has a nontrivial differential on regular semiclassical shape patches; dV=0 gives a local codimension-one tangent condition when dV≠0. At critical-volume points it is singular. Taking a level set of V is not automatically a gauge reduction: one must not quotient by its Hamiltonian flow unless the microscopic model identifies that flow as redundancy. Shared-face matching further restricts tangents, and matter backreaction has not selected the required equilibrium domain.

**Gate 6:** established as a conditional geometric theorem, with explicit corrections and numerical convergence evidence. **Gate 7:** not derived; the finite common model supplies a concrete failure certificate and identifies the additional microscopic selection that is needed. The canonical branch remains independent of this outcome.
