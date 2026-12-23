# WP5E — Microscopic replicas and gravitational thermodynamics

27 November 2026. **Result:** WP5 now contains common-measure quantum replica calculations, going beyond WP4's derivative of an inserted geometric action. A finite Gaussian model computes its density matrix, modular spectrum and glued replica determinant independently. A continuum scalar benchmark matches the induced curvature and generalized-entropy area coefficients with one regulator. Neither benchmark derives the geometry from selected algebras, and ordinary matter entropy fails to match the action coefficient for nonminimal coupling.

Labels follow WP5A. Numerical data: [gaussian_replica.json](../05-algebra-selection/results/gaussian_replica.json), [induced_gravity.json](../05-algebra-selection/results/induced_gravity.json), [integrated_model.json](../05-algebra-selection/results/integrated_model.json).

## E1. From WP4's geometric identity to a quantum measure

WP4 proved, with its Euclidean sign and specified cone continuation,
$$
I_E(n)-nI_E(1)=(n-1)\frac{v_\Sigma}{4G}.
$$
It did not independently compute a normalized microscopic state. In the new calculation, $G$ is not fitted to an entropy: the coefficient is first extracted from a matter determinant and compared with a replica derivative of that same matter measure.

For any normalized finite density matrix,
$$
Z_n=\operatorname{Tr}\rho^n
=\operatorname{Tr}(\rho^{\otimes n}V_{\rm cycle}),
\qquad S=-\partial_n\log Z_n|_{n=1}.
$$
The first identity is proved by expanding matrix indices around the cycle. Independent copies without the permutation instead give $(\operatorname{Tr}\rho)^n=1$. The cyclic operation is indispensable. If $W_n=-\log\mathcal Z_n$ is the unnormalized path-integral action, then
$$
-\log Z_n=W_n-nW_1,\qquad
S=(n\partial_n-1)W_n|_1.
$$
**[P]** This fixes the normalization and signs used below.

## E2. An explicit finite quantum model with a complete replica dictionary

**[A]** Start with four canonical oscillators and positive potential $V$, supplied by a chain with $V=m^2I+\kappa L_{\rm chain}$. This is a geometric control, not emergent locality. Its ground wavefunction is
$$
\psi(q)=\left(\frac{\det\Omega}{\pi^N}\right)^{1/4}
e^{-q^T\Omega q/2},\qquad \Omega=V^{1/2}.
$$
The covariance matrices are $X=V^{-1/2}/2$, $P=V^{1/2}/2$. Both the vacuum and the physical evolution follow from the same Hamiltonian $H=(p^Tp+q^TVq)/2$.

Choose a declared accessible set of oscillators $A$, with complement $B$, and partition $\Omega$. Define
$$
D=\Omega_{AB}\Omega_{BB}^{-1}\Omega_{BA},\qquad
a=\Omega_{AA}-D/2,\qquad b=D/2.
$$
Direct Gaussian integration over $B$ gives
$$
\rho_A(x,x')=
\left(\frac{\det(a-b)}{\pi^k}\right)^{1/2}
\exp[-x^Tax/2-x'^Tax'/2+x^Tbx'],\quad k=|A|.
$$
**[P]** The normalization follows from the Schur complement
$a-b=\Omega_{AA}-D>0$, since the diagonal kernel integrates to one.

### Independent cyclic-gluing calculation

For integer $n$, multiply $n$ kernels and identify $x_{n+1}=x_1$:
$$
Z_n=N_A^n(2\pi)^{nk/2}(\det Q_n)^{-1/2}.
$$
The block matrix $Q_n$ has diagonal $2a$; each cyclic edge contributes $-b$ to both symmetric off-diagonal blocks. For $n=2$, the two cyclic edges both contribute; for $n=1$, the result is $2(a-b)$. The implementation includes these special multiplicities explicitly. **[P]** This determinant is obtained from the density kernel, not adjusted to match an entropy formula.

### Independent state-spectrum calculation

Let $\nu_r$ be the symplectic eigenvalues, calculated as the square roots of the eigenvalues of $X_A^{1/2}P_AX_A^{1/2}$. Williamson normal form gives independent thermal oscillator spectra:
$$
q_r=\frac{\nu_r-1/2}{\nu_r+1/2},\qquad
\rho_A\simeq\bigotimes_r(1-q_r)q_r^{\hat n_r}.
$$
Hence
$$
\log Z_n=-\sum_r\log[(\nu_r+1/2)^n-(\nu_r-1/2)^n],
$$
$$
S_A=\sum_r[(\nu_r+1/2)\log(\nu_r+1/2)
-(\nu_r-1/2)\log(\nu_r-1/2)].
$$
The reduced modular Hamiltonian has oscillator energies
$\varepsilon_r=-\log q_r$ and the corresponding normalization constant. In its intrinsic standard representation the full modular logarithm is the left/right difference. This does not establish common standardness of arbitrary ambient inclusions.

**[N]** Masses $0.5,1.3$, couplings $0.3,1$, regions $\{0\}$ and $\{0,1\}$, and $n=1,2,3,4$ give maximum determinant/state log-replica discrepancy $1.37\times10^{-15}$. Differentiating the analytic spectral expression near $n=1$ recovers entropy within $3.54\times10^{-11}$.

| $m,\kappa$ | Entropy of $\{0\}$ | Entropy of $\{0,1\}$ |
|---|---:|---:|
| 0.5, 0.3 | 0.085094 | 0.071033 |
| 0.5, 1.0 | 0.199131 | 0.178906 |
| 1.3, 0.3 | 0.009750 | 0.008778 |
| 1.3, 1.0 | 0.043544 | 0.036510 |

Entropy need not increase when a region grows in a pure finite system. These numbers are not interpreted as an area fit.

The same oscillator model supplies a Euclidean fluctuation operator and thermal determinant, with second-order time-lattice convergence documented in WP5D. Thus state, declared observable algebra, intrinsic modular data, physical fluctuation operator, effective action, replica partition functions and entanglement are all specified by one quantum measure. **The region family remains supplied.**

## E3. Continuum scalar action–entropy correspondence

**[A]** Use the same real scalar as WP5D, on Euclidean flat space cut along a half-space, with vacuum boundary conditions. Cyclic gluing produces a cone of opening $2\pi n$, with flat transverse entangling surface of area $A_\Sigma$. Boundary/domain prescriptions and analytic cone continuation are declared. The minimal scalar Laplacian uses its standard regular/Friedrichs prescription at the tip.

The cone heat trace relative to $n$ flat copies is
$$
\operatorname{Tr}K_n(s)-n\operatorname{Tr}K_1(s)
=\frac{A_\Sigma e^{-m^2s}}{4\pi s}\,
\frac{n^{-1}-n}{12}.
$$
**[L]** The primary determinant/cone calculation is given in [Larsen–Wilczek, §3](https://arxiv.org/pdf/hep-th/9506066). The explicit heat-kernel derivation and massive integral are also displayed in [Solodukhin, (24)–(31)](https://arxiv.org/pdf/1104.3712).

Inserting this trace into the very same proper-time action gives
$$
W_n-nW_1
=-\frac{A_\Sigma J_\epsilon(m)}{8\pi}
\frac{n^{-1}-n}{12},
$$
so
$$
\boxed{S_{\rm vN,reg}=\frac{A_\Sigma J_\epsilon(m)}{48\pi}
=\frac{A_\Sigma}{4G_{\rm ind}}\quad(\xi=0).}
$$
**[P]** This is independent evaluation from smooth-background curvature response and conical gluing, with a common measure and regulator. No adjustable matching constant enters. It is stronger than differentiating a chosen Einstein–Hilbert action.

The continuum entropy here is a regulated expression, not a finite density matrix produced by a sharp proper-time cutoff. The oscillator calculation separately supplies genuine density-matrix moments. A lattice regulator would require computing both the action and entropy in that regulator, or a justified conversion, before comparing numerical area coefficients.

## E4. Nonminimal coupling is a decisive counterexample to ordinary entropy matching

On flat space, changing $\xi$ does not change the vacuum field operator or ordinary half-space matter entropy. But it changes the response to curvature:
$$
\frac1{G_{\rm action,ind}}=\frac{1-6\xi}{12\pi}J_\epsilon(m).
$$
A conical curvature insertion contributes, to first order in $1-n$,
$$
C_\xi(n)=\frac{n^{-1}-n}{12}-\xi(1-n)+O((n-1)^2).
$$
The second term comes from the $\xi R\phi^2/2$ coupling and the integrated tip curvature $4\pi(1-n)$. Thus
$$
S_{\rm contact}=-2\pi\xi\int_\Sigma\langle\phi^2\rangle_{\rm reg}
=-\frac{\xi A_\Sigma}{8\pi}J_\epsilon(m),
$$
$$
\boxed{S_{\rm cone}=S_{\rm vN,reg}+S_{\rm contact}
=\frac{A_\Sigma}{4G_{\rm action,ind}}.}
$$
**[P]** Here $\langle\phi^2\rangle_{\rm reg}=J_\epsilon/(16\pi^2)$. This matches the induced action but is a generalized/Wald-type contribution, not ordinary matter entropy. At conformal $\xi=1/6$, the leading induced $R$ term and corresponding generalized area coefficient vanish, while ordinary scalar entanglement remains positive. For $\xi>1/6$, the regulated conical area coefficient is negative; that does not describe a negative finite von Neumann entropy.

The nonminimal formula is only a first-order defect statement. Products of distributional curvature and finite-$n$ cone potentials require smoothing, domains and further terms. The code does **not** claim an exact finite-$n$ nonminimal replica family.

**[N]** Across the declared masses, two regulators, two cutoff scales and three $\xi$ values, numerical cone derivatives agree with the independently calculated induced coefficient within $3.4\times10^{-11}$. The sharp/smooth values differ as shown in WP5D. Equality is internal to each regulator, not equality of unrenormalized coefficients across regulators.

## E5. Which coupling and entropy are physical?

The renormalized action has
$$
\frac1{G_{\rm ren}}=\frac1{G_{\rm bare}(\epsilon)}
+\sum_a\frac1{G_{{\rm ind},a}(\epsilon)}
$$
in the specified scheme, with analogous cosmological and higher-curvature counterterms. Its replica entropy contains the corresponding bare gravitational/Wald terms, matter entropy and required contact/edge contributions. Counterterm matching permits the same $G_{\rm ren}$ to appear in action and generalized entropy. **It does not determine its finite value without a renormalization condition.**

This is the appropriate resolution of the leading species counting in this benchmark: every added minimally coupled scalar changes both sides by the same regulated amount. It does not remove a microscopic species dependence from an induced-only model with a fixed physical cutoff.

For gauge fields, the accessible algebra and its centre can carry edge information. [Donnelly–Wall](https://arxiv.org/pdf/1412.1895) supplies a concrete Maxwell benchmark with a specified flux/brick-wall prescription. Changing algebra or boundary prescription changes entropy terms; merely counting local polarizations is inadequate.

The present comparison covers two explicit finite-region choices, different oscillator ground states and coherent displacements, scalar masses and multiplicities, nonminimal couplings, and two matched spectral regulators. It does not numerically verify all spins, interacting matter, arbitrary curved surfaces or arbitrary excited-state gravitational backreaction. For smooth finite-temperature/Hadamard-like states the leading local ultraviolet coefficients are state insensitive; finite state-dependent terms still require comparison. On a thermal circle the nonzero winding factors $e^{-k^2\beta^2/(4s)}$ illustrate why thermal changes do not alter local small-$s$ power coefficients.

## E6. State-sensitive tests beyond an area coefficient

The exact identity
$$
D(\rho\|\sigma)=\Delta\langle K_\sigma\rangle-\Delta S
$$
holds for every faithful reference. For traceless Hermitian perturbation $A$,
$$
D(\sigma+\varepsilon A\|\sigma)
=\frac{\varepsilon^2}{2}g_{\rm BKM,\sigma}(A,A)+O(\varepsilon^3),
$$
$$
g_{\rm BKM,\sigma}(A,A)=
\sum_{ij}|A_{ij}|^2\,
\frac{\log p_i-\log p_j}{p_i-p_j},
$$
with diagonal/degenerate value $1/p_i$. **[P]** The divided difference is obtained from the Fréchet derivative of the logarithm, equivalently its positive resolvent integral. This proves positivity and handles noncommuting perturbations.

**[N]** In the **same selected collective-noise model** used in WP5A–C/G, a logical noncommuting perturbation gives BKM coefficient $0.4368085634$. Values of $2D/\varepsilon^2$ at $\varepsilon=0.02,0.01,0.005$ are $0.4368318383,0.4368143816,0.4368100179$. The exact relative-entropy identity has residual below $2.3\times10^{-16}$. These are quantum response checks without a geometric interpretation imposed.

For the oscillator model, a coherent displacement leaves regional covariance and entropy unchanged. For a single accessible mode,
$$
K_\sigma=\tfrac12(G_q q^2+G_p p^2)+c,\quad
G_q=\varepsilon_{\rm mod}\sqrt{P_A/X_A},\quad
G_p=\varepsilon_{\rm mod}\sqrt{X_A/P_A}.
$$
Thus $D=\Delta K=(G_qd_q^2+G_pd_p^2)/2$. **[P]** This is an exact displaced-Gaussian comparison. At $d_q=0.1,d_p=0$, the two-oscillator control gives $D=0.020722910$, while the physical global energy increase is $0.0067$. Modular and physical energy are different even in one common quantum model.

The Gaussian effective action also obeys
$$
\delta W=\tfrac12\operatorname{Tr}(L^{-1}\delta L),\qquad
\delta^2W=\tfrac12\operatorname{Tr}(L^{-1}\delta^2L)
-\tfrac12\operatorname{Tr}(L^{-1}\delta L\,L^{-1}\delta L).
$$
For a linear operator perturbation its second term is nonpositive, whereas BKM is positive. Their variables and thermodynamic roles differ; an unqualified identification of these Hessians is false. A Legendre transform or a genuine on-shell geometric dictionary changes the comparison.

**[L, benchmark only]** [Lashkari–Van Raamsdonk](https://arxiv.org/pdf/1508.00897), §§2–3, relates holographic relative-entropy quadratic response to gravitational canonical energy with the AdS/CFT dictionary and appropriate perturbative constraints. No such dictionary, dynamical metric or on-shell gravitational perturbation exists in the selected finite model. Its positive BKM response is not a derivation of gravitational canonical energy.

## E7. Gravitational thermodynamics: remaining ingredients

| Ingredient | Common finite selected model | Supplied relativistic scalar benchmark |
|---|---|---|
| Equilibrium state | Gibbs state chosen and stationary | Vacuum/thermal preparation specified |
| Intrinsic modular flow | Explicit | Wedge geometric flow under QFT hypotheses |
| Calibrated temperature | Supplied $\beta$ and physical Hamiltonian | Acceleration/trajectory and units required |
| Local causal horizons | Absent | Background geometry supplied |
| Matter stress tensor | No spacetime-local $T_{\mu\nu}$ | Defined by variation of matter action |
| Universal entropy density | No geometric area | Regulated generalized coefficient |
| Clausius relation for all local horizons | Not derived | Additional equilibrium/backreaction input |
| Einstein equation | Not obtained | Could follow only after metric dynamics and thermodynamic assumptions |

WP4's audits of [Jacobson 1995](https://arxiv.org/pdf/gr-qc/9504004) and [entanglement equilibrium](https://arxiv.org/pdf/1505.04753) remain applicable. The first law alone supplies none of the missing horizon, stress-energy, universality or fixed-volume assumptions.

## E8. Result

M6 is achieved in a qualified benchmark sense: genuine state replicas equal glued Gaussian determinants, and a common scalar measure matches induced-action and generalized-entropy counterterms. This does not establish the finite physical value of $G$, ordinary entropy matching for nonminimal matter, or independent gravitational equations in the selected relational model. The new microscopic correspondence is real; the geometry-selection bridge remains open.

