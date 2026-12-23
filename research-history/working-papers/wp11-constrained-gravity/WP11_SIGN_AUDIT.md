# WP11 supplementary audit of induced gravity

28 November 2026. This report supersedes the physical interpretation of F.1, F.2, H.1 and H.2 and the incomplete Hamiltonian in WP11C/G. The original versions are retained in [the audit archive](archive/pre_sign_audit/). The [supplementary request](SUPPLEMENTARY_REQUEST.md) is implemented by [the new calculation](code/common_measure_audit.py), [tests](code/tests/test_common_measure_audit.py), [continuum results](code/results/common_measure_audit.json) and [same-operator results](code/results/same_operator_comparison.json).

**Result:** the negative induced Newton shift is a property of the specified positive spectral-energy functional, not an obstruction from positive physical norm. A covariant proper-time determinant of the same positive-norm scalar produces a positive Einstein–Hilbert coefficient for minimal coupling, a matching generalized entropy, and the correct temporal and spatial quadratic response. This is a supplied-covariance calibration. No dynamical gravitational metric or microscopic gravitational constraints have been obtained.

## 1. Conventions and the same-operator comparison

Use one real scalar, Euclidean action \(I=\frac12\int\sqrt g\,\phi D_g\phi\), \(D_g=-\nabla_g^2+m^2+\xi R_g\), and the covariant scalar integration measure. Curvature is positive on a round sphere. On an ultrastatic background,

\[
D_g=-\partial_\tau^2+A,\qquad A=-\Delta_h+m^2+\xi R_h.
\]

The finite spatial representation is exactly WP11F's \(M^{-1/2}VM^{-1/2}\); no alternative principal symbol or different matter content is used. Positivity of the fluctuation operator is required on the tested backgrounds. The original code clipped negative eigenvalues when evaluating energies; the new comparison rejects an unstable spectrum instead. Every spectrum used here is positive.

Define \(\epsilon\) as a **proper-time** lower limit, with units length squared. WP5 wrote its length cutoff squared as the lower limit. Thus our \(\epsilon=\ell_{\rm WP5}^2\); identifying both symbols without this conversion would give a dimensional error. Set \(\epsilon=\Lambda^{-2}\) only when comparing numerical scales.

The two prescriptions are

\[
E_F=\tfrac12\operatorname{Tr}_3\sqrt A F(A/\Lambda^2),\quad
\Gamma_{\rm PT}=-\tfrac12\int_\epsilon^\infty\frac{ds}{s}\operatorname{Tr}_4e^{-sD_g}.
\]

For noncompact Euclidean time, per unit time length,

\[
\frac{\operatorname{Tr}_4e^{-sD_g}}{\beta}
=(4\pi s)^{-1/2}\operatorname{Tr}_3e^{-sA},\qquad
\boxed{\frac{\Gamma_{\rm PT}}\beta=-\frac1{4\sqrt\pi}
\int_\epsilon^\infty ds\,s^{-3/2}\operatorname{Tr}_3e^{-sA}.}
\]

For a finite thermal circle this formula is the **zero-winding/vacuum term**, not the complete answer: multiply the integrand by \(\sum_{w\in\mathbb Z}\exp[-w^2\beta^2/(4s)]\). The omitted windings produce finite thermal corrections and do not change the local UV coefficients. Our comparison is at zero temperature.

The exact proper-time weight for one spatial eigenvalue \(a>0\) is

\[
w_{\rm PT}(a)=\tfrac12\sqrt a\,\operatorname{erfc}\sqrt{\epsilon a}
-\frac{e^{-\epsilon a}}{2\sqrt{\pi\epsilon}}.
\]

Numerical integration of the defining proper-time integral independently verifies this expression. It differs from a positive weighted zero-point energy, even before taking a continuum limit. Its negative values do not represent negative-norm particles: the determinant has an arbitrary local vacuum normalization, while the underlying scalar Fock space has positive norm. No Pauli–Villars field is introduced. A proper-time cutoff is a regulated functional prescription, not a proof that the cutoff kernel itself defines an exact reflection-positive finite-cutoff microscopic theory or density matrix.

The spatial heat trace has curvature coefficient \((1/6-\xi)R\). Consequently,

\[
\boxed{B_{\rm PT}=-\frac{1/6-\xi}{32\pi^2}J_\epsilon(m)},\quad
J_\epsilon(m)=\int_\epsilon^\infty ds\,s^{-2}e^{-m^2s}
=\frac{e^{-m^2\epsilon}}\epsilon-m^2E_1(m^2\epsilon).
\]

With \(\Gamma_E\supset-\int\sqrt gR/(16\pi G_{\rm ind})\),

\[
\boxed{G_{\rm ind}^{-1}=\frac{1-6\xi}{12\pi}J_\epsilon(m).}
\]

All signs and factors follow from the real-scalar determinant factor \(-1/2\), the temporal factor \((4\pi s)^{-1/2}\), and the spatial heat coefficient. This agrees with the standard scalar coefficient in [Vassilevich, Eq. (4.27)](https://arxiv.org/pdf/hep-th/0306138), with his endomorphism \(E=-\xi R\) after separating the mass.

The precise massive spectral-energy coefficient is

\[
B_F=\frac{1/6-\xi}{16\pi^2}M_F,\qquad
M_F=\int_0^\infty dt\sqrt{\frac{t+m^2}{t}}F((t+m^2)/\Lambda^2).
\]

It follows by weighting the curvature part of the spatial spectral density. For a nonzero nonnegative decaying \(F\), \(M_F>0\). At zero mass \(M_F=\Lambda^2\int_0^\infty F(u)du\). Thus the original F.1 formula is the massless/leading-UV expression, not an exact formula for the massive lattice calculation. For \(F(u)=e^{-u}\), \(m=0\), and \(\epsilon=\Lambda^{-2}\), \(B_{\rm PT}=-B_F/2\).

## 2. Conformal and TT checks and subtraction conventions

For the original configurations \(h_{ij}=e^{2f}\delta_{ij}\) and \(h_{ij}=\mathrm{diag}(1+f,1-f,1)\), with \(f=\eta\cos kz\), the coefficient convention is

\[
\Delta E/(V\eta^2\langle\cos^2kz\rangle)=a_0+a_2k^2+a_4k^4+\cdots.
\]

The integrated curvature gives \(a_2^{\rm conf}=2B\), \(a_2^{\rm TT}=-B/2\) for either functional. The new calculation evaluates **both weights on every identical eigenvalue list**, including both signs of the deformation, all three \(\xi=0,1/6,1/3\), and \(\Lambda=0.4,0.6\). Cosine momentum degeneracies are grouped only to save computation; a separate test matches the full original eigenvalue multiset.

For \(40^2\times160\), \(m^2=0.01\), \(\eta=0.01\), \(\Lambda=0.4\), and minimal coupling:

| Prescription | Conformal measured / continuum | TT measured / continuum | TT/conformal |
|---|---:|---:|---:|
| Spectral energy | \(3.90875\times10^{-4}/3.63344\times10^{-4}\) | \(-9.62771\times10^{-5}/-9.08360\times10^{-5}\) | −0.2463 |
| Proper time | \(-1.34137\times10^{-4}/-1.34817\times10^{-4}\) | \(3.48471\times10^{-5}/3.37043\times10^{-5}\) | −0.2598 |

This directly confirms opposite signs on the same conformal and TT backgrounds. The continuum ratio is −1/4. At \(\xi=1/3\) the signs reverse for each prescription. At \(\xi=1/6\) the continuum two-derivative term vanishes; finite-lattice residuals remain. In particular, the spectral-energy conformal coefficient at \(\xi=1/3\) differs from its continuum value by about 57% at \(\Lambda=0.4\), and higher-cutoff discrepancies are larger. These nonminimal conformal lattice artifacts are reported in the JSON, not hidden behind the better minimal/TT agreement. The independent continuum loop in section 5 tests the limiting coefficient without those lattice artifacts.

The flat energy is subtracted, and an independent volume intercept and \(k^4\) coefficient are fitted. Subtracting only flat energy does **not** subtract the curved-background volume response. No fitted curvature counterterm is used to force either sign.

At two derivatives, the difference is entirely the different regulated functionals and their local \(R\) coefficient. If \(b_R^F,b_R^{\rm PT}\) denote bare/counterterm coefficients multiplying \(\int\sqrt gR\), matching requires

\[
b_R^F-b_R^{\rm PT}=B_{\rm PT}-B_F.
\]

The cosmological term needs its own matching. Higher-derivative coefficients and finite-cutoff effects also differ; we do not claim exact equality of the complete finite-cutoff functionals after adjusting just two local terms. If a cutoff prescription is fixed as physical microscopic input, changing it changes that model until a matching prescription is supplied. Neither bare induced coefficient alone determines a regulator-independent measured Newton constant.

## 3. Regulator variation and the withdrawn slope argument

On a fixed Hilbert-space representation, cyclicity of the trace gives, even for noncommuting \(A,\delta A\),

\[
\delta E_F=\operatorname{Tr}\left[\frac14A^{-1/2}F(A/\Lambda^2)
+\frac1{2\Lambda^2}\sqrt A F'(A/\Lambda^2)\right]\delta A.
\]

Setting \(\delta A=\delta m^2 I\) verifies the requested formula. For \(\delta\xi\), use \(\delta A=R_h\delta\xi\). For geometry, vary the entire half-density operator \(M^{-1/2}VM^{-1/2}\), including both mass matrices and all metric-dependent links and curvature terms. Replacing it by a principal-symbol variation omits contributions. These formulas keep \(\Lambda\) fixed; a metric-dependent cutoff would have additional variations.

The first term is the ordinary oscillator response with an inserted spectral weight. The second is the response of that weight. They are not interchangeable. In flat space at zero mass,

\[
\left.\partial_{m^2}(E_F/V)\right|_{\rm ordinary}
=\frac{\Lambda^2\bar F}{16\pi^2},\quad
\left.\partial_{m^2}(E_F/V)\right|_{\rm regulator}
=-\frac{\Lambda^2\bar F}{8\pi^2},
\]

so the full derivative is \(-\Lambda^2\bar F/(16\pi^2)\). More generally integration by parts gives \(\partial_{m^2}(E_F/V)=-M_F/(16\pi^2)\), with decaying \(F\) and the stated boundary conditions. The positive weighted oscillator variance is therefore **not** twice the derivative of this functional.

For proper time at fixed \(\epsilon\), the complete variation instead is

\[
\delta\Gamma_{\rm PT}=\tfrac12\operatorname{Tr}
\left(D_g^{-1}e^{-\epsilon D_g}\delta D_g\right),\qquad
\langle\phi^2\rangle_{\rm PT}=J_\epsilon/(16\pi^2)
\]

on the flat background. Varying the determinant already includes its regulator response. Add \(\delta I_{\rm ct}\) to obtain the total regulated stress or response. Ordinary matter stress, a regulated composite operator, regulator response and counterterm response must be separately specified before they are combined.

A random noncommuting matrix test gives spectral-energy derivative −0.330228892891 against finite difference −0.330228893247; omitting the regulator term gives −0.383787618440. The proper-time derivative also agrees to below \(3\times10^{-10}\).

**H.1/H.2 are withdrawn as common-measure theorems.** Their opposite slopes compare the derivative of one regulated functional to a variance/contact expression not derived from that functional's replica construction. Their asserted exact variance identity additionally used the massless limit for massive lattice data. Omitting regulator variation is a concrete source of the apparent discrepancy. Adding that variation does not, by itself, construct a replica completion of \(E_F\). We have not shown that this spatial energy prescription has a covariant replica extension; its absence is a limitation of that prescription, not a thermodynamic no-go.

## 4. Common-measure replica and matter-response test

Use the same \(D_g\), proper-time cutoff and local counterterms on smooth backgrounds and on a smoothed cone; differentiate at \(n=1\). For the minimal scalar on a flat entangling plane, regular tip boundary conditions give

\[
K_n(s)-nK_1(s)=\frac{A_\Sigma e^{-m^2s}}{4\pi s}\frac{n^{-1}-n}{12}.
\]

This geometric cone coefficient is independently established in [Larsen–Wilczek, section 3](https://arxiv.org/pdf/hep-th/9506066). Inserting it in the same determinant gives

\[
\Gamma_n-n\Gamma_1=-\frac{A_\Sigma J_\epsilon}{8\pi}
\left[\frac{n^{-1}-n}{12}-\xi(1-n)\right]+O((n-1)^2),
\]

where the \(\xi\) term is the first-order insertion of the conical curvature \(4\pi(1-n)\delta_\Sigma\). Hence

\[
S_{\rm matter,reg}=\frac{A_\Sigma J_\epsilon}{48\pi},\quad
S_{\rm contact}=-2\pi\xi A_\Sigma\langle\phi^2\rangle_{\rm PT}
=-\frac{\xi A_\Sigma J_\epsilon}{8\pi},
\]

\[
\boxed{S_{\rm cone}=S_{\rm matter,reg}+S_{\rm contact}
=\frac{A_\Sigma(1-6\xi)J_\epsilon}{48\pi}
=\frac{A_\Sigma}{4G_{\rm ind}}.}
\]

The contact contribution is a Wald/generalized-entropy term, not ordinary positive von Neumann entropy. At \(\xi=1/6\) the leading induced area coefficient vanishes while ordinary scalar entropy stays positive. At \(\xi>1/6\) the generalized induced coefficient can be negative without implying negative physical norm or a negative finite density-matrix entropy. The distinction is also explicit in [Solodukhin, Eqs. (322)–(323)](https://arxiv.org/pdf/1104.3712).

The same counterterm \(b_R\int\sqrt gR\) contributes \(-4\pi b_R A_\Sigma\) to the replica entropy. Thus action and entropy contain the same total inverse coupling. The regulated matter response uses \(D^{-1}e^{-\epsilon D}\); its coincident variance equals the one in the contact term. No unregulated ground-state entropy is substituted.

The code differentiates the cone expression separately from the smooth action coefficient for two cutoffs, three masses and three \(\xi\)'s, including a nonzero fixed curvature counterterm. The largest discrepancy is \(1.61\times10^{-13}\). An independently integrated proper-time shell equals the difference of its endpoint couplings. This recovers the WP5 continuum common-measure procedure within the WP11 covariant scalar calibration. It does not turn a proper-time cutoff into a finite density matrix, supply an exact nonminimal finite-\(n\) singular-cone theory, or test every curved entangling surface.

## 5. Four-dimensional temporal, spatial, lapse and shift response

We calculate the \(q^2\) Hessian of the **four-dimensional scalar determinant**, rather than inferring temporal dynamics from a spatial fit. The cutoff is four-dimensionally covariant; the volume counterterm is chosen to cancel the flat tadpole. Boundary terms are absent on periodic backgrounds; an ADM variational problem otherwise requires the corresponding boundary term.

Here is the reproducible loop derivation. Write \(g_{\mu\nu}=\delta_{\mu\nu}+\eta e_{\mu\nu}\cos(qn\cdot x)\), \(n^2=1\), \(t=\operatorname{tr}e\), and represent the scalar operator on half-densities. With \(p'=p+qn\), its first vertex, before the cosine factor \(1/2\), is

\[
V_1(p,p')=-p\cdot e\cdot p'-tq^2/4
+\xi(tq^2-q^2 n\cdot e\cdot n).
\]

The average second vertex is

\[
\langle V_2\rangle=\tfrac12p\cdot e^2\cdot p
+q^2t^2/32+\frac{\xi q^2}{8}
\left[2|en|^2-\operatorname{tr}(e^2)-t^2\right].
\]

An independent Christoffel evaluation checks the nonminimal second vertex for TT, conformal and general symmetric perturbations. For \(f(a)=-\frac12\int_\epsilon^\infty ds\,e^{-sa}/s\), expand

\[
\Gamma^{(2)}/V=\int\frac{d^4p}{(2\pi)^4}
\left[f'(p^2+m^2)\langle V_2\rangle
+\tfrac14 f'^{[1]}(p^2+m^2,p'^2+m^2)V_1(p,p')^2\right].
\]

The superscript \([1]\) is a divided difference. Both terms are required; discarding the second vertex violates the Ward identity. Angular quadrature and independent radial integration, without an Einstein–Hilbert coefficient as input, give the \(\eta^2q^2\) coefficient

\[
B_{\rm PT}\left[-\frac{\operatorname{tr}(e^2)}8+
\frac{t^2}8+\frac{|en|^2}4-\frac{t(n\cdot en)}4\right].
\]

For \(e=\mathrm{diag}(0,1,-1,0)\), taking \(n\) along time and then along the remaining spatial axis gives independently \(C_{\rm time}=C_{\rm space}=-B_{\rm PT}/4\). At \(\epsilon=6.25,m^2=0.01,\xi=0\), both equal \(1.68521655302931\times10^{-5}\). These coefficients differ by a factor of two from the spatial table's \(a_2\), because that table divides by \(\langle\cos^2\rangle=1/2\).

The full ten-component quadratic form, including \(h_{00}\) and \(h_{0i}\), annihilates all four gauge vectors \(e_{\mu\nu}=n_\mu v_\nu+n_\nu v_\mu\), including mixed contractions with arbitrary perturbations. Across two masses and four couplings, the maximum mixed Ward residual is \(1.11\times10^{-19}\), versus a typical coefficient of order \(10^{-5}\). Its off-shell rank is six, with four gauge null directions; this rank is not a count of propagating gravitons. The calculation tests the complete two-derivative Hessian, not all finite-momentum nonlocal form factors or nonlinear quantum constraints.

Writing \(c=1/(16\pi G_{\rm ind})=-B_{\rm PT}\), the Euclidean bulk action through this order is

\[
\Gamma_E=c\int N\sqrt h\,[K^E_{ab}K_E^{ab}-(K_E)^2-{}^{(3)}R]+\text{volume}+O(\partial^4).
\]

With Lorentzian signature \((-+++)\), \(K_{ab}=(\dot h_{ab}-D_aN_b-D_bN_a)/(2N)\), Wick continuation gives

\[
\boxed{\Gamma_L=c\int dt\,d^3x\,N\sqrt h\,
\left[{}^{(3)}R+K_{ab}K^{ab}-K^2-2\Lambda_{\rm cos}\right]
+O(\partial^4).}
\]

This has the correct relative kinetic and curvature coefficients. If the metric is independently made dynamical and \(c_{\rm total}>0\), its low-energy TT sector is healthy and has the matter light cone. Neither a finite Newton coupling nor the legitimacy of promoting the background to an independent field follows from the determinant. Curvature-squared and nonlocal effects remain outside this two-derivative test.

## 6. Fixed-metric matter, parametrization and gravitational constraints

These are three different statements:

1. On a fixed spatial metric, minimally coupled scalar energy densities obey \(\{H_m[N],H_m[M]\}=D_m[h^{ab}(N\partial_bM-M\partial_bN)]\). This identifies a structure coefficient with a characteristic metric. It does not make positive matter energy a constraint or supply the entire gauge algebra while holding the background fixed.
2. Full parametrized field theory introduces embedding pairs \((X^\mu,P_\mu)\) and constraints \(C_\mu=P_\mu+h_\mu[X,\phi,\pi]\approx0\). Their normal/tangential projections include the embedding momenta. The induced spatial metric is \(h_{ab}=G^{\rm target}_{\mu\nu}(X)\partial_aX^\mu\partial_bX^\nu\). It depends on canonical embeddings, but is not an independent gravitational canonical field. See [Varadarajan, Eqs. (1.1), (2.4)](https://arxiv.org/pdf/gr-qc/0607068).
3. Dynamical gravity requires independent \((h_{ab},\pi^{ab})\), their symplectic structure and gravitational constraints. The correct GR branch is

\[
\mathcal H_\perp=\frac{16\pi G}{\sqrt h}
(\pi^{ab}\pi_{ab}-\tfrac12\pi^2)
-\frac{\sqrt h}{16\pi G}({}^{(3)}R-2\Lambda_{\rm cos})
+\mathcal H_m,\quad
\mathcal H_a=-2h_{ab}D_c\pi^{bc}+\mathcal H_{m,a}.
\]

The displayed split applies after integrating out the scalar loop, with minimally coupled remaining sources. Retaining an explicit nonminimal curvature-coupled scalar requires its full coupled momenta and Hamiltonian.

The former C5/G1 expression omitted the momentum-dependent kinetic term and used the opposite potential sign. A potential depending only on \(h\) has zero Poisson bracket with itself and cannot generate the nontrivial normal-normal deformation bracket. The primary [ADM equations (3.14)](https://arxiv.org/pdf/gr-qc/0405109) contain both terms. [Hojman–Kuchař–Teitelboim](https://doi.org/10.1016/0003-4916(76)90112-3) starts from a canonical metric and its momentum under additional representation hypotheses; it does not derive their existence from a matter energy-density bracket.

A code audit narrows the older numerical claim: `pft_constraints.py` evolves and brackets matter quadratic forms on a specified metric. It does not implement independent embedding momenta or a dynamical gravitational metric. Thus its convergent bracket/arrival comparison is retained, while full PFT closure is a continuum framework assumption, not a complete lattice result. Nor does the 1+1 reconstruction by itself reconstruct all components of a four-dimensional metric. The new four-dimensional operator is a supplied covariant extension.

Integrating out matter generates a functional of a metric source. It does not enlarge the integration domain or phase space. Varying only embeddings of a fixed target gives embedding/gauge equations; it does not authorize arbitrary variations of the target curvature. In a flat fixed target, the four-dimensional pullback curvature remains zero under coordinate embeddings. Its ADM curvature and extrinsic-curvature terms combine with the divergence term accordingly; computing their coefficients does not create a bulk graviton degree of freedom within that restricted embedding family. This missing independent metric phase space, with the requisite gauge generators and anomaly control, is the principal unresolved gravitational problem.

## 7. Hydrodynamic and protected-sector direction

Hydrodynamic conservation can motivate collective variables and slow response kernels. A useful negative control is the perfect-fluid action \(\int\sqrt{-g}F(b)\), with \(b=\sqrt{\det(g^{\mu\nu}\partial_\mu\phi^I\partial_\nu\phi^J)}\) and volume-preserving internal relabelings. This is the established fluid construction in [Dubovsky et al., section II](https://arxiv.org/pdf/1107.0731).

Around \(\phi^I=x^I+u^I\), expand the determinant to obtain, up to spatial boundary terms,

\[
L^{(2)}=\frac{\rho+p}{2}\left[\dot u_i\dot u_i-c_s^2(\partial_i u_i)^2\right].
\]

For \(\rho+p>0\), the velocity Hessian is \((\rho+p)\delta_{ij}\), of rank three. There are no primary constraints from these three displacement velocities. Transverse modes lack a leading gradient term but retain a kinetic term; this is not the lapse/shift constraint structure. Volume-preserving relabelings depend on internal coordinates, not arbitrary functions of spacetime time, and their conserved charges are not the GR Hamiltonian constraint. The code records this rank control explicitly.

Eulerian reduction of a fluid can produce degenerate Lie–Poisson brackets and Casimirs. Those structures also need an explicit comparison to the gravitational normal and tangential generators; their existence alone does not establish the hypersurface-deformation algebra.

Protected quantum sectors similarly supply selected observables and possibly approximate redundancies. To produce gravitational constraints one must additionally exhibit an appropriate constrained/presymplectic collective phase space, local generators closing with a **dynamical** metric structure function, a universal matter action, and the correct reduced tensor degrees of freedom. An invertible susceptibility or a conservation law does not supply these. A composite acoustic metric can vary with fluid variables without supplying six independent metric coordinates and their GR conjugate momenta. No universal impossibility is asserted; the candidate mechanism has not been constructed here.

## 8. Revised conclusions and validation

| Question | Audited conclusion |
|---|---|
| Intrinsic negative Newton obstruction? | No. It is a prescription-specific induced shift; the same scalar has the opposite shift in covariant proper time. |
| WP5 correspondence with positive physical norm? | Yes for the covariant scalar calibration, with matched cutoff, matter response, counterterms and nonminimal contact. No negative-norm physical matter is required. |
| Four-dimensional EH structure? | Yes through two derivatives, supported by independent temporal/spatial loop coefficients and all-component linearized Ward tests. Covariance and the operator are supplied. |
| Microscopic constraints derived? | No. Matter bracket evidence, assumed full PFT constraints and hypothetical GR constraints must remain separate. |
| Why is the structure metric not dynamical gravity? | The target geometry is fixed; neither independent metric canonical pairs nor their gravitational gauge generators are generated by a source effective action. |

Seven tests pass, including an eigenvalue-multiset comparison with the original operator, noncommuting finite-difference variations, direct proper-time integration, matched cone/counterterm/shell comparisons, full metric-component Ward tests, and an independent Christoffel check. All six spatial sector/coupling combinations were computed for both prescriptions. Existing WP5 and WP10 experiments were read but not rerun. The earlier WP11 versions and misleading numerical interpretation are archived, so the correction is reviewable.

Reproduction: `python -X utf8 research-history/working-papers/wp11-constrained-gravity/code/common_measure_audit.py --spatial`, followed by `python -X utf8 -m pytest research-history/working-papers/wp11-constrained-gravity/code/tests/test_common_measure_audit.py -q`. The supplied geometry, Gaussian matter, vacuum/planar replica setting, fixed-cutoff conventions, finite lattice errors and derivative-expansion limits are part of the result.
