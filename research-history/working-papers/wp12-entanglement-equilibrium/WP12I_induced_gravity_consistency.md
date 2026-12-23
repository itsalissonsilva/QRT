# WP12I — Induced gravity, common measures, and coupling consistency

## 1. Result and dependencies

The corrected WP11 common-measure calculation is compatible with a positive induced Newton coupling from a positive-norm minimally coupled scalar. WP12 does not revive the superseded claim that positivity of the matter Hilbert-space norm forbids this sign. The surviving issue is constructive: the WP12 spin/intertwiner model has not produced the covariant scalar operator, its four-dimensional measure, its local continuum limit, or the gravitational symplectic form used in that calculation.

Status labels are **P** proved within explicitly stated mathematical hypotheses, **N** numerically tested, **L** established literature result imported with its hypotheses, **A** additional assumption, and **O** unresolved construction. Results below refer to the final corrected [WP11 sign audit](../wp11-constrained-gravity/WP11_SIGN_AUDIT.md), its full [implementation](../wp11-constrained-gravity/code/common_measure_audit.py), and the new [read-only calibration](code/modular_matter.py). Numerical output is [modular_induced_calibration.json](data/modular_induced_calibration.json). The original WP11 files were imported without modification; their top-level output-writing routine was not called.

## 2. One scalar measure and an explicit restoration of ℏ

Take a supplied smooth Euclidean four-geometry, a positive-norm real scalar, and the Gaussian measure associated with

\[
D_g=-\nabla_g^2+m^2+\xi R,
\qquad I_E[\phi,g]=\tfrac12\int\sqrt g\,\phi D_g\phi.
\]

The operator domain, boundary conditions, covariant inner product and regulator are part of this input. After a field rescaling that absorbs ℏ into the Gaussian integration variable, define the dimensionless effective action

\[
W[g]=-\log Z[g]=\tfrac12\operatorname{Tr}\log D_g
=-\tfrac12\int_\epsilon^\infty\frac{ds}{s}\operatorname{Tr}e^{-sD_g}
+\text{normalization/counterterms}.
\]

Here \(\epsilon\) has dimension length squared. This differs from the length cutoff named `eps` in `research-history/experiments/05-algebra-selection/induced_gravity.py`, whose lower proper-time limit is its square. A choice of measure normalization can contribute local terms; holding it fixed is essential when comparing action and replica derivatives. With

\[
\operatorname{Tr}e^{-sD_g}
\sim(4\pi s)^{-2}\int\sqrt g\,e^{-sm^2}
\left[1+s(\tfrac16-\xi)R+O(s^2)\right],
\]

the curvature coefficient of dimensionless \(W\) is

\[
B_W=-\frac{\tfrac16-\xi}{32\pi^2}J(\epsilon,m^2),
\qquad
J=\int_\epsilon^\infty\frac{e^{-m^2s}}{s^2}\,ds
=\frac{e^{-m^2\epsilon}}\epsilon-m^2 E_1(m^2\epsilon).
\tag{I.1}
\]

The physical Euclidean Einstein action is \(I_{E,\mathrm{EH}}=-\int\sqrt g R/(16\pi G)\), and its contribution to \(W\) is \(I_{E,\mathrm{EH}}/\hbar\). Consequently

\[
\boxed{G_{\mathrm{ind}}^{-1}=-16\pi\hbar B_W
=\frac{\hbar(1-6\xi)}{12\pi}J},
\qquad
\boxed{\eta_{\mathrm{ind}}=\frac{G_{\mathrm{ind}}^{-1}}{4\hbar}
=\frac{1-6\xi}{48\pi}J}.
\tag{I.2}
\]

These are loop contributions in a specified scheme, not predictions of a finite renormalized Newton constant. Entropy is dimensionless, with \(k_B=1\); \([\hbar G]=L^2\), \([J]=L^{-2}\). The physical induced action is \(\hbar W\). Forgetting this factor would spuriously make the entropy density depend on ℏ when the microscopic operator and length regulator are fixed. In the formal \(\hbar\to0\) limit with a fixed bare coupling, the induced shift in \(G^{-1}\) vanishes. A purely induced model with no bare term is a different scaling problem and does not by itself define a classical limit.

Equation (I.1) follows from the Laplace-type heat coefficient with \(E=-\xi R\); the coefficient was checked against Eq. (4.27) of [Vassilevich's heat-kernel account](https://arxiv.org/pdf/hep-th/0306138). The joint action/entropy renormalization, including ℏ, is explicitly visible in §3.1 of [Larsen and Wilczek](https://arxiv.org/pdf/hep-th/9506066). This is a continuum calibration (**L**, with the supplied operator **A**), not an eigenvalue computation on the WP12 finite spin space.

### Operator and measure provenance

| Model | Principal symbol / propagation | Volume density and lower-derivative data | Species and integration measure | What is actually derived |
|---|---|---|---|---|
| WP12 four-spin singlet + two matter qubits | An \(8\times8\) Hamiltonian matrix; no spatial continuum PDE or cotangent variable, hence no continuum principal symbol | Positive tetrahedral volume operator exists, but is scalar in this sector. It is not a continuum integration density. All qubit energies/couplings are supplied | Two internally SU(2)-neutral qubits; finite Hilbert-space trace and declared regional algebra/extension | Exact finite constrained dynamics and state reductions; no relativistic field operator or scalar functional measure |
| Separate critical hopping chain in G | Exact supplied band \(\varepsilon(k)=-2t_0\cos k\); linearization at two Fermi points gives left/right velocities \(\pm2t_0\) in one spatial dimension | Uniform site measure and lattice spacing supplied; chemical potential fixed to half filling, mass gap zero | One complex spinless fermion with two low-energy chiral branches; its Gaussian ground state is computed from the occupied band | Covariance-derived interval modular matrix and an infrared conformal-weight calibration. Neither three-dimensional locality nor a universal multi-species cone follows |
| Corrected WP11 scalar calibration | \(\sigma_2(D_g)(x,p)=g^{\mu\nu}(x)p_\mu p_\nu\) supplied from a smooth Euclidean metric | \(\sqrt g\,d^4x\), connection-dependent first-order terms, \(m^2+\xi R\), domains and boundary/cone prescription supplied | Positive-norm scalar; covariant Gaussian measure and one common proper-time regulator supplied. Species count/improvement couplings are external inputs | Heat/action/replica coefficients and order-\(q^2\) response tested conditional on that operator/measure |
| Required spin-derived 3+1 limit | A common Lorentzian characteristic cone for all retained species remains absent | A continuum density, connection, curvature improvement terms and regulator-compatible boundary data remain absent | Identification of retained fields, their statistics, measure and UV/IR separation remains absent | This row is an open construction, not a limit already implemented by the preceding rows |

Matching only eigenvalues, only a propagation speed, or only a principal quadratic form would leave the volume density, lower-derivative terms and functional measure undetermined. Those choices affect the heat coefficients and induced couplings. The two successful calibration rows therefore cannot be identified with the finite spin model by equality of a single observable.

## 3. Replica entropy and the nonminimal contact term

Use the same scalar measure and proper-time cutoff on a cone of opening angle \(2\pi n\), initially for a flat entangling plane. The linear-deficit part of the surface heat coefficient is

\[
\operatorname{Tr}K_n-n\operatorname{Tr}K_1
=\frac{A}{4\pi s}e^{-m^2s}
\left[\frac{1/n-n}{12}-\xi(1-n)\right]+O((n-1)^2\text{ contact data}).
\]

The minimal first term has an exact flat-cone expression; the displayed nonminimal term specifies the derivative at \(n=1\), not an asserted exact finite-\(n\) formula. For \(S=(n\partial_n-1)W_n|_{n=1}\),

\[
S_{\rm vN}/A=\frac{J}{48\pi},\qquad
S_{\rm contact}/A=-\frac{\xi J}{8\pi},\qquad
(S_{\rm vN}+S_{\rm contact})/A=\eta_{\rm ind}.
\tag{I.3}
\]

For \(\xi\ne0\), the quantity equal to the Einstein-action coefficient is generalized/conical entropy including the nonminimal Wald contact term. Ordinary flat-space von Neumann entropy is positive and independent of \(\xi\); it is not equal to the action coefficient by itself. At \(\xi=1/6\), the leading curvature contribution and generalized area term cancel while ordinary entropy remains positive. At \(\xi>1/6\), a negative induced contribution does not imply negative-norm scalar states. The total gravitational coupling also contains a renormalized bare contribution.

Adding a dimensionless counterterm \(b_{\rm ct}\int\sqrt gR\) shifts \(G^{-1}\) by \(-16\pi\hbar b_{\rm ct}\) and the conical entropy density by \(-4\pi b_{\rm ct}\). Thus the equality survives if the same counterterm is used on both sides. Summing independently regulated species preserves the equality; changing measure, cutoff, improvement coupling or treatment of boundary modes on one side destroys the premise of the comparison.

Gauge fields require their gauge constraints and boundary degrees of freedom to be specified. They cannot be accounted for by multiplying the scalar answer by a polarization count. [Donnelly and Wall](https://arxiv.org/pdf/1412.1895) identify the Maxwell contact contribution with electric edge modes in a specified regulator construction; its bare sign and normalization depend on the regulator. The WP12 finite centre calculation in G illustrates a related algebraic distinction, but is not a Maxwell or gravitational replica calculation.

## 4. Numerical reproduction of the corrected calibration

The new code calls WP11's `replica_audit()` and `four_dimensional_audit()` and independently restores ℏ in (I.2). Across the common-measure replica/contact/counterterm cases, the largest action–replica difference is \(1.602\times10^{-13}\). Across the full-component four-dimensional response cases, the maximum mixed Ward residual is \(1.1001\times10^{-19}\). These are successful calibrations of the supplied covariant model (**N**); they do not upgrade the supplied geometry to a derived one.

For \(\epsilon=6.25\), \(m^2=0.01\), the newly recorded values include:

| ℏ | ξ | coefficient \(B_W\) | physical \(G_{\rm ind}^{-1}\) | dimensionless \(\eta_{\rm ind}\) |
|---:|---:|---:|---:|---:|
| 0.5 | 0 | −0.00006740866212 | 0.001694164462 | 0.0008470822308 |
| 1 | 0 | −0.00006740866212 | 0.003388328923 | 0.0008470822308 |
| 2 | 0 | −0.00006740866212 | 0.006776657847 | 0.0008470822308 |
| 1 | 1/6 | 0 | 0 | 0 |
| 1 | 1/3 | +0.00006740866212 | −0.003388328923 | −0.0008470822308 |

The output records all nine ℏ/ξ combinations. Equality is not estimated by fitting an entropy slope: both sides follow from the fixed measure, with replica derivatives checked numerically. The code also records all original audit rows so that these maxima can be recomputed.

The different operational routes to a putative Newton coupling must be audited separately:

| Coupling label | Operational definition | Independent measurement in WP12? | Established relation and its premise |
|---|---|---|---|
| \(G_{\rm action}\) | Coefficient of \(-\int\sqrt g R/(16\pi\hbar G)\) in \(W\) | Computed for the supplied WP11 scalar operator; not extracted from a spin-derived continuum action | Minimal scalar gives positive induced inverse coupling. Bare/finite counterterms and renormalization condition remain independent |
| \(G_{\rm entropy}\) | \(\eta=1/(4\hbar G_{\rm entropy})\) from a conical generalized area density | Replica derivative computed separately within the **same supplied** scalar measure; finite spin centre entropy does not measure this coefficient | \(G_{\rm entropy}=G_{\rm action}\) for matched regulator, contact and counterterm terms. Ordinary entropy alone does not satisfy this for nonminimal ξ |
| \(G_{\rm equilibrium}\) | Coupling in the equation obtained from physical fixed-volume stationarity and local matter modular energy | **No.** Finite model has nonzero entropy slope; no microscopic gravitational stationarity domain has been selected | Equality to the action/entropy coupling is conditional on Jacobson's small-ball hypotheses and an independently justified microscopic equilibrium mechanism |
| \(G_{\rm response}\) | Source-normalized static/Newton or propagating gravitational response | No independent spin-model force measurement. The supplied scalar audit checks the metric effective-action Hessian through \(q^2\) | Equality to \(G_{\rm action}\) requires using that action as gravitational dynamics with the appropriate constraints, boundary conditions and matter source normalization. Ward/Hessian agreement alone is not an observed Newton force |

Thus there are two matched calculations inside one continuum calibration and no four-way independently measured coupling equality. Defining \(G\) by whichever entropy coefficient is available would remove, rather than pass, the required consistency test.

The WP11 four-dimensional calculation checks a derivative expansion through order \(q^2\), all ten symmetric metric components and four gauge directions. Its Hessian rank six is an off-shell count after four null gauge directions; it is **not** six propagating graviton polarizations. Nor does this order establish nonperturbative diffeomorphism invariance or a microscopic hypersurface-deformation algebra. The Lorentzian continuation uses \({}^{(3)}R+K_{ab}K^{ab}-K^2\), with a declared signature and boundary convention.

## 5. Why the old spectral-energy sign objection does not survive

Two functionals of the same spatial operator \(A\) must still be distinguished:

\[
E_F=\tfrac12\operatorname{Tr}\big[\sqrt A\,F(\epsilon A)\big],
\quad
\frac{W_{\rm PT}}{\beta}
=-\frac1{4\sqrt\pi}\int_\epsilon^\infty ds\,s^{-3/2}\operatorname{Tr}e^{-sA}
\]

for an ultrastatic geometry. A mode of eigenvalue \(a\) contributes

\[
w_{\rm PT}(a)=\tfrac12\sqrt a\,\operatorname{erfc}\sqrt{\epsilon a}
-\frac{e^{-\epsilon a}}{2\sqrt{\pi\epsilon}}.
\]

This is not merely \(\tfrac12\sqrt a\) times a positive damping factor. Its negative additive term comes from the regulated determinant, not from a negative-norm mode. The correct derivative of \(E_F\) includes both \(F\) and \(F'\), even when \(A\) and \(\delta A\) do not commute: cyclicity applies the divided-difference trace identity, rather than licensing deletion of regulator response. The WP11 audit checks this against finite differences and exact integration-by-parts identities.

Consequently the old WP10 numerical model may retain its own medium-dependent failures, but its proposed universal positive-norm sign obstruction is withdrawn. A successful spin model must reproduce the **same functional and measure**, not select whichever spectral weight gives the desired sign. WP12 has supplied no such microscopic measure map (**O**).

## 6. Independent normalizations and the missing symplectic match

The finite spin construction and the induced scalar calibration currently have the following distinct inputs.

| Quantity | Meaning | What fixes it here | Status of relation to gravity |
|---|---|---|---|
| ℏ | quantum action unit in \([J_a,J_b]=i\hbar\epsilon_{abc}J_c\) | quantization convention | common dimensional bookkeeping; not a measured coupling |
| κ | area per angular-momentum unit in \(E_i=\kappa J_i\) | external conversion choice | no derived relation to \(G\) |
| \(j_i\), representation multiplicities | discrete spin/shape sectors | chosen constrained Hilbert space | give area spectra only after κ is supplied |
| KKS/FS normalization | physical symplectic form on spin orbit/state space | representation and ℏ | does not equal the EH form by dimension alone |
| Hamiltonian coefficients, β | finite geometry–matter dynamics/reference state | chosen independently in G | no Einstein dynamics or vacuum selection |
| \(m,\xi,\epsilon\), species | scalar response and regulator | supplied continuum calibration | determine loop contribution within its scheme |
| \(G_{\rm bare}\), finite counterterms | local gravitational couplings | renormalization conditions | not fixed by the finite model |
| \(\eta\) | coefficient of area in generalized entropy | (I.2) only after common-measure assumptions | cannot be inferred from finite centre entropy |
| Immirzi parameter γ | optional LQG/simplicity parameter | absent from the minimal SU(2) model | importing \(\kappa=8\pi\gamma G\) would add a gravitational identification |

With dimensional angular momenta, a spin orbit has \(\Omega_{\rm KKS}\sim\hbar j\), and the projective Hilbert space carries \(\Omega_{\rm FS}\sim\hbar\) in the declared convention. The corresponding Poisson bracket and commutator correspondence can be established within the spin model. An Einstein theory instead has covariant symplectic structure

\[
\Omega_{\rm EH}[\delta_1g,\delta_2g]
=\int_\Sigma\omega_{\rm EH}(g;\delta_1g,\delta_2g),
\quad
\omega_{\rm EH}\propto\frac1{16\pi G}
\]

with gauge degeneracies, constraints and boundary terms. [Iyer and Wald](https://arxiv.org/pdf/gr-qc/9403028) define the symplectic current from the antisymmetrized field variation of the action's symplectic potential; its sign convention follows the order of the two variations. Neither the Fisher/BKM metric of density matrices nor a modular Berry curvature is automatically this current.

A genuine match requires an explicitly constructed coarse map \(\Phi:\mathcal P_{\rm micro}\to\mathcal P_{\rm grav}\), a compatible solution/constraint sector and boundary prescription, and a controlled assertion such as

\[
\Omega_{\rm micro}^{\rm eff}=\Phi^*\Omega_{\rm EH}+o(1)
\]

on physical tangents. It must simultaneously identify the κ normalization, fix the action coefficient and make the induced dynamics Hamiltonian for that same form. The present spin geometry provides neither this map nor this equality (**O**). Imposing the LQG area normalization would not constitute its derivation.

## 7. Scale separation and entropy stationarity

If modes above a scale μ have been integrated out, their contribution belongs in \(G(\mu)\), higher-curvature couplings and generalized Wald terms. The entropy of retained modes contributes \(S_{\rm IR}(\mu)\). A consistent expression is

\[
S_{\rm gen}=\frac{A}{4\hbar G(\mu)}+S_{\rm higher\ curvature}(\mu)
+S_{\rm IR}(\mu)+S_{\rm boundary}(\mu).
\]

One must not add the full UV replica entropy again after using that same UV determinant to define \(G(\mu)\). Regulator/shell matching is a consistency relation under this split; it does not select the split or determine a renormalized coupling experimentally. The finite G model currently has no such UV/IR map to the continuum determinant.

Even a successful match of \(\eta=1/(4\hbar G)\) would not establish \(\delta S_{\rm gen}|_V=0\). G proves a tangent-domain obstruction when independent matter variations are allowed at fixed geometry, and gives an explicit nonstationary gauge-preserving quench at fixed quantum volume. A reference vacuum, a restricted coupled variation space, a physical constraint/equilibrium mechanism and the local stress-tensor modular relation are additional ingredients. Entropy maximization with a prescribed area penalty would manufacture the desired variational equation; it would not explain why the microscopic dynamics enforces it.

Jacobson's first-order small-ball result assumes a locally maximally symmetric reference, the geometric small-ball expansion and the appropriate matter modular input; the conformal case has a sharp formulation, while the nonconformal extension needs extra assumptions. See [Jacobson's paper](https://arxiv.org/abs/1505.04753). The WP12 Regge calculations test an explicitly conditional geometric bridge. G's 1+1 free-fermion interval calibration is evidence about a supplied matter universality class, not a derivation of the required 3+1 ball algebra or of its vacuum.

## 8. Verdict and reproduction

**Established here:** corrected signs and ℏ dimensions; an explicit common-measure replica/action calibration with numerical Ward checks; distinct centre/edge entropies; finite first-law and relative-entropy response; and a nonstationarity counterexample. **Still required:** a single microscopic spin–matter theory whose continuum operator, measure, gravitational constraints, symplectic normalization and physical equilibrium tangent domain reproduce all of those calibrations together.

Run from the repository directory:

```powershell
python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/modular_matter.py
```

This writes four `data/modular_*.json` files and performs thirteen checks spanning the finite matter model, the independent chain and Berry controls, and the induced-action calibration. The successful checks certify only their stated scopes. Source inspection depth is recorded in [modular_sources.md](ledgers/modular_sources.md), and inherited research-history/audits/code actually read are recorded in [modular_baseline.md](ledgers/modular_baseline.md).
