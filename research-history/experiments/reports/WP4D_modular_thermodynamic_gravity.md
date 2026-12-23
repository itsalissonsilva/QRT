# WP4D — Modular thermodynamics, clocks and gravitational consistency

Research continuation, 27 November 2026. **Result:** the proposed clock-Hamiltonian coupling exactly rescales every clock mechanism for sharp matter energy. General matter states give mixtures of rates, and the inherited numerics contain readout and energy-truncation caveats. Modular reconstruction can supply symmetry and KMS structure conditionally, but a local stress tensor, physical temperature, universal coupling and an entropy–area coefficient remain additional inputs to thermodynamic gravity.

Labels: **[L]** literature; **[P]** proof here, without historical novelty asserted; **[PS]** proof sketch; **[N]** numerical observation; **[C]** conjecture; **[I]** interpretation; **[A]** assumption.

## 1. Page–Wootters: what the calculation establishes

**[L]** [Page–Wootters, 1983](https://doi.org/10.1103/PhysRevD.27.2885), §III, equations (25)–(29), derive conditional evolution from a stationary total state using a clock/rest split and an additive noninteracting Hamiltonian. The original text was read through an [accessible reproduction](https://www.scribd.com/document/184900939/PhysRevD-27-2885). They discuss limitations of general interactions. A clock observable and subsystem split are inputs, not outputs of stationarity alone.

**[P: ideal conditional calculation]** Assume

$$
(H_C+H_S)|\Psi\rangle=0,\quad |t\rangle_C=e^{-itH_C}|0\rangle_C,
\quad |\psi(t)\rangle_S={}_C\langle t|\Psi\rangle.
$$

Then $i\partial_t\langle t|=-\langle t|H_C$, so $i\partial_t|\psi(t)\rangle=H_S|\psi(t)\rangle$. Normalization, allowed energies, domains and the clock POVM must be handled in the chosen model. An arbitrary finite spectrum need not provide an ideal time observable or a nonempty energy-matched physical sector.

**[N, inherited]** `D/relational_clocks.py` constructs a finite resonant energy-matched history state and reports maximum infidelity about $2.22\times10^{-16}$ against the specified Schrödinger orbit. This verifies that finite construction. It neither derives its Hamiltonian nor establishes exact clocks for all systems and interactions.

**[L]** [Höhn–Smith–Lock](https://arxiv.org/pdf/1912.00033), §§III–V, treat covariant clock POVMs, constraints, physical inner products and reduction maps. Their detailed trinity results assume the specified additive constraint; the main treatment restricts to nondegenerate continuous-spectrum clocks. Theorems 3, 5 and 6 identify reduced relational observables and expectation values on the allowed energy-projected physical space. This supports careful conditional dynamics, not universal gravitational coupling or an unrestricted theorem for arbitrary clock spectra/interactions.

## 2. Exact scope of universal clock rescaling

**[A]** Consider

$$
H_{CM}=H_C\otimes(I+\kappa H_M)+I\otimes H_M. \tag{1}
$$

For matter energy eigenvalue $E$,

$$
U(t)|\phi\rangle_C|E\rangle_M
=e^{-itE}\big(e^{-it(1+\kappa E)H_C}|\phi\rangle_C\big)|E\rangle_M.
$$

**[P]** Every clock observable follows its free orbit at rescaled parameter $t_C=(1+\kappa E)t$, independently of the clock spectrum. This is an exact sufficient mechanism. It applies beyond the three tested examples, under (1), sharp $E$, common calibration and no other interactions. Adding a matter-dependent scalar to the clock Hamiltonian changes only an unobservable clock phase in this regime.

There is a useful narrower necessity statement: if, on a fixed full matrix algebra, one autonomous Hamiltonian's Heisenberg evolution equals another's at a constant rescaling for **every** observable and state, differentiating at zero gives $[H_{\rm eff}-aH_C,O]=0$ for all $O$, hence $H_{\rm eff}=aH_C+bI$. **[P]** This does not establish necessity of the particular operator coupling (1) for all physical clocks, all readouts, time-dependent dynamics, effective theories or gravitational situations. Those hypotheses are much stronger than the inherited experiment.

### Matter superpositions and fluctuations

For an initially uncorrelated $\rho_C\otimes\rho_M$, trace over the matter energy sectors. The exact reduced clock channel is

$$
\rho_C(t)=\sum_Ep_E\,e^{-it(1+\kappa E)H_C}\rho_C
e^{it(1+\kappa E)H_C},\qquad p_E=\operatorname{Tr}(\Pi_E\rho_M). \tag{2}
$$

The formula also covers continuous spectra with a spectral integral. Initial clock–matter correlations require a modified conditional-state expression. Equation (2) is generally not a single unitary at the mean energy. Clock energy gaps sample the entire matter characteristic function:

$$
\rho_{ab}(t)=\rho_{ab}(0)e^{-it(E_a-E_b)}
\sum_Ep_Ee^{-i\kappa tE(E_a-E_b)}. \tag{3}
$$

Consequently equal mean matter energies need not give equal readout peaks, coherence or apparent rates. Narrow distributions or short times can approximate a common mean rate, with dephasing controlled by higher moments; that approximation requires an error estimate. **[P]**

**[N]** New `D/clock_audit.py` compares (2) against direct joint evolution for ladder, anharmonic, shifted-spin and irregular spectra and a three-energy matter superposition. Matrix-norm discrepancies are $2.5\times10^{-16}$ to $1.3\times10^{-15}$. This tests the full reduced density matrix, not a fitted reading peak.

## 3. Audit of inherited clock results

The old output is preserved at `D/results/relational_clocks.json`; corrections are recorded separately in `clock_audit.json`.

**[N, code audit]**

| Item | Correct interpretation |
|---|---|
| Sharp matter energy $E=2$, $\kappa=0.05$ | All three fitted rates 1.0990203, close to exact 1.1; deviation reflects the reading grid |
| “Three independent mechanisms” | Ladder $E_n=n$ and shifted spin $E_n=n-11.5$ have identical gaps; they are the same free phase mechanism up to a scalar |
| Stored “visibility” | The routine multiplies an already normalized peak overlap by $N=24$; divide by 24 |
| Oscillator requested mean $E=2$, 12 levels | Actual mean 1.837423359; retained untruncated probability 0.888075999 |
| Oscillator requested mean $E=1$ | Actual mean 0.998073700; truncation much smaller |
| All clocks/species at nominal $E=2$ | Rate spread 0.022001, not one universal rate |
| Anharmonic readout | Equal-weight time-state overlaps on an arbitrary finite window are not automatically a normalized covariant time POVM |

Corrected sharp-energy peak overlaps are close to one. Superposition peaks can fall near one half and vary by mechanism, consistent with (2)–(3). The truncated oscillator's mean-rate estimate is $1+0.05(1.837423359)=1.091871168$, not 1.1; even that mean does not capture the complete channel.

The inherited mechanism-specific couplings fail a common-rate fit in those examples. This demonstrates that some alternative couplings are nonuniversal; it does not exhaust all alternatives. No general “if and only if” conclusion is warranted.

For positive $\kappa E$, (1) makes a clock run **faster** relative to the chosen parameter. A gravitational redshift sign, potential, source equation and comparison between locations have not been derived. Calling this coupling “gravitational” requires those additional identifications. **[I]**

The zero of matter energy also needs calibration: replacing $H_M$ by $H_M+cI$ inside the interaction changes the coefficient of $H_C$. It is not merely an overall phase of the interacting model. This is another reason a clock-rate fit alone cannot fix a physical gravitational coupling.

## 4. Can universality follow from a deeper principle?

**[P: reparametrization counterexample]** With an ideal reference pair $(R,P_R)$, one first-class constraint can be

$$
C=P_R+H_M+\sum_iH_{C_i}+H_M\sum_i\kappa_iH_{C_i}=0.
$$

It is reparametrization invariant and gives autonomous, energy-conserving relational evolution in $R$, while sharp-energy clock rates are $1+\kappa_iE$. For $E=2$, $\kappa_1=0.05$, $\kappa_2=0.10$, rates are 1.1 and 1.2. The relative rate $1.1/1.2$ is invariant under a common reparametrization. One constraint and energy conservation therefore do not force universality.

| Proposed source | What it can supply | What remains missing |
|---|---|---|
| Reparametrization invariance | Redundant common parameter and relational observables | Equal sector couplings, as the counterexample shows |
| Common Hamiltonian constraint | Joint energy matching/physical state condition | A unique decomposition or coupling coefficients |
| Quantum reference-frame change | Equivalent descriptions of fixed relational predictions | New physical equality of unequal rate ratios |
| Modular covariance | Algebraic transformation relations | Identification of every physical clock Hamiltonian with a common geometric generator |
| Low-energy universality | Potential suppression of mechanism-dependent operators | An explicit flow, stable regime and quantitative bounds |
| Equivalence principle | Common metric proper-time coupling if postulated | A derivation from more primitive quantum data |

**[C]** A common emergent metric plus a symmetry enforcing minimal coupling may produce universality, or it may arise as an effective low-energy property. Neither has been demonstrated here. It is legitimate to introduce a calibrated equivalence principle as an additional axiom, provided it is not described as a consequence already established by the clock simulation.

**[I]** WP3's matter-token slowdown measures competition for update resources. It supplies no proper-time observable, lapse, universal clock response or metric field equation. It must not be called gravitational time dilation. A physical delay would need a measured relational clock ratio and a dynamical account of its source.

## 5. Modular thermodynamics: identity versus physical content

For a faithful reference density matrix $\sigma$, define the **dimensionless** modular Hamiltonian $K_\sigma=-\log\sigma$. A trace-preserving infinitesimal variation gives

$$
\delta S=-\operatorname{Tr}(\delta\rho\log\sigma)
=\delta\langle K_\sigma\rangle. \tag{4}
$$

**[P]** This follows by differentiating the entropy; the additional trace variation vanishes. More generally $D(\rho\|\sigma)=\Delta K_\sigma-\Delta S$, so (4) is the vanishing first derivative of relative entropy at its minimum. `A/foundational_checks.py` checks the exact finite difference identity and the positive BKM quadratic form for noncommuting perturbations. These equations hold without gravity.

A modular generator acquires physical energy content only through an independently justified relation to dynamics. In a relativistic vacuum wedge with the Bisognano–Wichmann property,

$$
K_R=2\pi\int_{x^1>0}x^1T_{00}(0,\mathbf x)\,d^{d-1}x+\text{constant}, \tag{5}
$$

under the usual regulated/reduced-state interpretation and $\hbar=c=1$. The full modular generator is a difference of wedge contributions, not a positive reduced energy. KMS analyticity in boost rapidity becomes a proper-time temperature $T=a/(2\pi)$ only after specifying the accelerated trajectory, acceleration and clock calibration. **[L,I]** The wedge hypotheses and distinction from general modular flow are discussed in [Borchers](https://norlx65.nordita.org/~brandenb/print/Borchers00.pdf), §§III.1–III.3. His counterexamples also caution that covariance on translations does not automatically establish local geometric action in every direction.

An abstract half-sided inclusion supplies no local operator $T_{\mu\nu}$, physical length unit or acceleration. A conformal/Poincaré net can improve the geometric interpretation, but the existence, conservation and correct coupling of a stress tensor are further properties. Global Minkowski symmetry is also not a derivation of curved local causal horizons.

In continuum type-III algebras raw local von Neumann entropy is generally not finite or defined by a trace-class density matrix. Relative entropy and modular operators remain meaningful; cutoff entropies and their first laws need compatible regulation and domains. This distinction is essential when passing from the finite tests to horizon thermodynamics.

## 6. Jacobson's routes: exact inputs still needed

**[L]** [Jacobson 1995](https://arxiv.org/pdf/gr-qc/9504004), equations (1)–(6), assumes local Lorentzian geometry and approximately stationary local Rindler horizons, Unruh temperature, matter stress-energy flux, a universal area entropy density $\eta$, and the Clausius relation for every null direction. With Raychaudhuri focusing and stress-energy conservation this yields Einstein's equation with $G=1/(4\hbar\eta)$ and an undetermined cosmological constant. The area coefficient and local equilibrium are assumptions, not consequences of the entanglement first law.

For clarity, the local comparison in the above conventions is

$$
\delta Q=-\kappa\int\lambda T_{ab}k^ak^b\,d\lambda\,dA,
\quad T=\hbar\kappa/(2\pi),
\quad\delta A=-\int\lambda R_{ab}k^ak^b\,d\lambda\,dA.
$$

Setting $\delta Q=T\eta\delta A$ gives $R_{ab}k^ak^b=[2\pi/(\hbar\eta)]T_{ab}k^ak^b$. It is the assumed validity for all null directions, with conservation, that upgrades this to a tensor equation. An affine modular group alone does not provide those comparisons. **[I]**

**[L]** [Jacobson 2015/2016](https://arxiv.org/pdf/1505.04753), §§II–V, assumes a finite universal leading area entropy and entanglement equilibrium at fixed volume for small geodesic balls near a maximally symmetric vacuum. For first-order variations of conformal matter the geometric modular Hamiltonian enables the Einstein relation; the nonconformal extension uses an additional entropy-variation conjecture. Finite-volume constraints and the UV entropy coefficient are indispensable inputs, not consequences of arbitrary KMS states.

| Ingredient | Supplied by selected modular structure? | Status in this programme |
|---|---|---|
| Modular automorphisms/KMS analyticity | Yes for standard data | Mathematical |
| Positive abstract translations | Yes under half-sided order | Conditional theorem |
| Lorentz/Poincaré group action | Under additional compatible configurations | Conditional theorem, not a generic pair |
| Wedge thermal interpretation | With geometric modular action and clock calibration | Benchmark QFT property |
| Local curved horizons and Raychaudhuri geometry | No | Extra effective geometry |
| Local conserved stress tensor | No general implication | Extra field/net property |
| Universal finite entropy density | No | Missing microscopic derivation |
| Clausius or fixed-volume entanglement equilibrium | No | Additional physical principle |
| Universal coupling and matching $G$ | No | Missing shared action–state dictionary |

Passivity helps characterize equilibrium for a chosen dynamics; it does not establish all rows. Relative-entropy positivity constrains allowed perturbations but cannot turn an arbitrary modular energy into matter heat without (5) or an equivalent dictionary.

## 7. Relation to the geometric route

WP4C proves the classical curvature valuation and WP4E shows that its specified replica variation produces the same formal coefficient $1/(4G)$. This is a substantive normalization and boundary consistency check. It does not independently fix the entropy density assumed in Jacobson's argument, because the replica calculation already inserts the geometric action and $G$.

**[C]** A stronger test must obtain the quantum state, modular response, effective action and regulator from one microscopic construction. It should compare more than a single area term: first variations, relative entropy/canonical-energy quadratic terms, matter-species dependence and the same renormalized coupling. Tuning a geometric coefficient to one entropy value is not independent agreement.

## 8. Outcome

The clock coupling is exactly sufficient under sharp-energy conditions; realistic energy fluctuations expose the full rate-mixture channel. General necessity and a derivation from reparametrization symmetry are not established. Modular reconstruction supplies parts of thermodynamic kinematics but does not by itself give Jacobson's local geometry, stress tensor, equilibrium postulate or universal entropy density. WP4E states the resulting limits on unification and the precise next consistency test.
