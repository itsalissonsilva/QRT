# WP-S2G — Spectral equilibrium and gravity

28 November 2026. Optimization in the spectrum has a rigorous resource meaning. It does not by itself imply vacuum entanglement equilibrium. A precise variation obstruction and a conditional Jacobson dictionary identify the missing inputs.

## G1. Three different variational problems

| Problem | Variables / constraints | Meaning of optimum | Additional input needed for physics |
|---|---|---|---|
| Conversion duality | F in a spectral space or a compatible fiber | Tight resource comparison bound | A specified operational task; no equilibrium follows |
| Quantum functional | Local filters / normalized projective orbit closure | Jointly attainable weighted marginal entropy | Probability/energy cost of filters if used physically |
| Vacuum entanglement equilibrium | State and geometry variations at fixed physical volume | Stationarity of total generalized entropy | Vacuum, local algebra, regulator, geometric entropy, dynamics |

An optimizer at an orbit-closure boundary may require unbounded filters and vanishing success probability. Entropy maximization there is not equilibration of a constrained microscopic Hamiltonian. Tensor scaling is an algorithmic flow on filter variables; its time is not automatically physical time.

## G2. A variation obstruction for the complete ordinary spectrum

**P G.1.** Let T(p)=sqrt(p)|000〉+sqrt(1−p)|111〉, 0<p<1. The entire spectral evaluation profile is constant in p, because all these tensors are locally invertibly equivalent. Therefore any differentiable functional depending only on that profile has derivative zero. But a one-party physical entropy has

\[
 \frac{d}{dp}S(\rho_A(p))=\ln\frac{1-p}{p},
\]

in nats, which is nonzero at p=2/3. The modular first-law variation at that faithful one-party reference has the same nonzero derivative. ∎

This rules out a universal equality between an orbit-profile-only entropy response and actual regional matter entropy response under those allowed state variations. It also rules out deriving the latter by averaging over a **class-only** selected spectral ensemble. A state-dependent selection based on probabilities, energy or intervention data can vary, but it changes the input and requires independent justification. The obstruction does not apply to every possible constrained vacuum variation; it identifies a necessary restriction on any proposed physical dictionary.

## G3. Direct sums, Boltzmann weights, and ensembles

The identity exp(P(T⊕U)/W)=exp(P(T)/W)+exp(P(U)/W) is exact algebraically. It does not identify P with free energy: standard free energy is −β^−1 log Z and has both a physical measure and an energy function.

Ordinary restriction has the further problem F(cT)=F(T) for every c≠0. Encoding a Boltzmann weight as c=exp(−βE/2) in a branch amplitude therefore leaves its spectral value unchanged. Unnormalized tensor coefficients alone cannot make F a thermal partition function. A probability-sensitive resource theory or explicit multiplicities/energies must be introduced.

There is a valid conditional ensemble construction. Given a prior probability ν₀ on a nonempty compact fiber, a continuous real cost c(F), and β>0, minimize

\[
 \mathcal J(\nu)=\int c(F)d\nu(F)+\beta^{-1}D_{\rm KL}(\nu\Vert\nu_0).
\]

Relative-entropy nonnegativity gives the unique density dν*/dν₀=Z^−1exp(−βc), with minimum −β^−1log Z. This is a mathematical Gibbs variational principle. The prior, cost, physical units and temperature have been supplied; none follows from semiring duality. Changing the prior changes the selected ensemble. It is not a noncircular gravitational mechanism until a microscopic stochastic or quantum model supplies these inputs.

## G4. Conditional Jacobson calculation with constants checked

[Jacobson's 2016 argument](https://arxiv.org/html/1505.04753), equations (7), (13) and the stationarity construction, concerns small geodesic balls about a locally maximally symmetric vacuum, first-order variations, and a UV area entropy. Conformal matter gives a local modular Hamiltonian; the nonconformal extension needs additional assumptions. [The 1995 equation-of-state argument](https://arxiv.org/html/gr-qc/9504004) uses local horizons and a Clausius relation instead. Neither equilibrium postulate is a consequence of a tensor resource theorem.

In four spacetime dimensions with c=k_B=1, a flat reference ball of radius ℓ, an approximately uniform stress variation over the ball, and natural entropy units,

\[
 \delta A|_V=-\frac{4\pi\ell^4}{15}\delta G_{00},\qquad
 \delta S_{IR}=\frac{8\pi^2\ell^4}{15\hbar}\delta\langle T_{00}\rangle.
\]

The second coefficient follows directly by integrating the ball modular weight:

\[
 \frac{2\pi}{\hbar}\int_0^\ell4\pi r^2\frac{\ell^2-r^2}{2\ell}\,dr
 =\frac{8\pi^2\ell^4}{15\hbar}.
\]

If **A** S_UV=ηA and **A** δS_total|_V=0, then

\[
 \delta G_{00}=\frac{2\pi}{\eta\hbar}\delta\langle T_{00}\rangle.
\]

With η=1/(4Għ), the coefficient is 8πG. Extending the statement to every timelike normal and imposing conservation yields the usual cosmological-constant freedom. This is a conditional gravitational implication, not a derivation of the equilibrium condition.

The spectral version would require, before this step: an independent operational volume functional; a calibrated spectral geometric entropy with the same allowed geometric variations as area; the regional modular response of matter; a common regulator/counterterm prescription; and a microscopic reason for fixed-volume stationarity. F.1 and G.1 show why neither an ordinary positive grading nor orbit entropy maximization supplies those inputs automatically. Three-dimensional V₁ curvature is not the four-dimensional codimension-two area entropy.

## G5. Compatibility with the corrected WP11 programme

Use the revised WP11 sign audit, F and H reports. A matched covariant scalar determinant and replica construction gives consistent induced action and generalized entropy, including the nonminimal contact term. The former positive-physical-norm sign no-go was withdrawn. WP-S2 does not revive it or rerun induced gravity under another name.

That corrected calibration still supplies covariance and a geometric background; it does not make the metric an independently dynamical canonical variable with derived gravitational constraints. Spectral compatibility imposes algebraic resource inequalities, not Poisson brackets of normal and tangential deformations. No map from the former to WP11's structure functions is constructed.

## G6. Equilibrium verdict

Outcome 1 in the brief, microscopic derivation of equilibrium from spectral duality and dynamics, is **not obtained**. Outcome 2, compatibility of an **additional** equilibrium principle with enriched spectral data, is possible under the explicit assumptions above. Outcome 3 applies to the specific attempt to identify class-only spectral entropy response with all physical amplitude variations: G.1 forbids it.

There is no independently defined operational volume plus spectral area entropy satisfying the required variations in this package. There is no selected temperature, gravitational coupling or physical spectral ensemble. Gate 8 remains open; the conditional Jacobson calculation is retained with all assumptions exposed.
