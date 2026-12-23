# WP17 principal model — frozen specification v2

28 November 2026. This is a **new, explicitly versioned model**, frozen before its numerical entropy/area or local-transfer tests. MODEL_SPEC_v1.md remains unchanged as the sole matter-capacity comparison. All geometry, physical interface definitions, gluing restrictions, five-slot capacity, flavor interlock, U(1) charge normalization, calibration, numerical couplings and area prescription are exactly those of v1 except for the changes listed here.

## Physical reason for the new version

V1 imposed a single matter quantum across all five positions. That is a real global capacity constraint: after tracing exterior positions, a regional vacuum can also mean that the quantum is outside. Its local statistical weight contains the independently calculable factor 1+(5−|R|)e^(−λ). This is a physical reservoir/completion effect, not a normalization that may be discarded.

The principal question concerns independently accessible local matter ports and overlapping regions. V2 therefore equips **each** of the five ports with its own occupiable matter qubit. Simultaneous occupations at different sites are physical states. This removes the global one-particle capacity restriction rather than changing an entropy definition, geometric tariff, fitted coefficient or conservation law.

The restriction's consequences remain visible in the v1 comparison. The boundary's own prefix and flavor constraints are unchanged, and can still produce local completion terms. V2 is not declared successful before those terms and its full tangent domain are tested.

## Matter state space and dynamics

\[
\mathcal H_M=(\mathbb C^2)^{\otimes5},\qquad
N_M=\sum_{i=1}^5n_{M,i}.
\]

Replace the v1 b_i by the physical lowering operator σ^-_i on the i-th matter qubit. The end-growth interaction remains
\[
H_{\rm ex}=0.23\sum_{i,c}
(T_{i,c}\otimes\sigma_i^-+T_{i,c}^\dagger\otimes\sigma_i^+).
\]
Replace the hopping term by actual nearest-neighbor exchange,
\[
H_{\rm hop}=0.17\,I_G\otimes\sum_{i=1}^4
(\sigma_i^+\sigma_{i+1}^-+\sigma_i^-\sigma_{i+1}^+).
\]
Keep H0=Q=N_G+N_M and H=H0+H_ex+H_hop. Charge conservation and physical regional flux must be evaluated from these operators.

## Reference and common physical domains

Keep λ=βω=1, chosen independently of geometry and counting:
\[
\sigma=Z^{-1}e^{-Q}=\sigma_G\otimes\sigma_M.
\]
This is the Gibbs preparation for H0 and, if conservation holds, a stationary generalized equilibrium for H. It is not asserted to be a Gibbs state of H. An actual Gibbs state of H may be evaluated as a reference control in the same architecture.

The global domain remains all faithful supported state variations at fixed normalization, mean Q and mean H. Its complete Hermitian tangent space must be tested.

The physically conditional local domain is declared now, before evaluating local residuals. For the overlapping intervals R1={1,2,3,4} and R2={2,3,4,5}, fix the expectations of their regional total charges Q_R and of the **physical endpoint occupation/flavor projectors** at slots 1,2,4,5. These are observable seam conditions and local preparation budgets, not functions selected from the entropy gradient. They do not assert conservation under unrestricted hopping dynamics.

Use the intersection of these constraints with the global domain as one common parent tangent space for both regions. The central slot 3 and matter exchange there remain available. Test whether the endpoint conditions actually control the geometric completion terms, whether the local entropy/area and compensation certificates hold on the complete common domain, and whether multiple independent positive end-growth directions survive. Also test unrestricted regional directions and the nonzero crossing flux, so a conditional success is not promoted to arbitrary-cut stationarity.

## Model accounting and immutable protocol

V2 is the principal connected realization; v1 is its one additional, physically different matter-capacity comparison. A tetrahedral Gram calculation, if used, is only an analytic geometry countercontrol with explicit supplied filling assumptions, not a third developed physical model.

No changes to the physical rules or coefficients are allowed after examining v2 residuals. Mathematical derivations, exact bounds, additional verification of the same defined operators and clearer reporting do not constitute a model change.
