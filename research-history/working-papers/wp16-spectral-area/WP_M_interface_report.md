# WP16 interface to WP-M

## Purpose and boundary

WP-M is the independent investigation of general relativistic modular localization. WP16 has not rerun it or inferred its completion. This report specifies the statistical data that WP16 can supply and the localization data required to turn them into a gravitational equilibrium statement.

## Data supplied by WP16

| Export | Exact content | Qualification |
|---|---|---|
| Entropy decomposition | Physical direct-sum extension, center/conditional/interface terms and complete differential | Depends on the actual regional algebra and extension |
| Spectral geometry | Three-terminal compatible genuine spectral prices and calibrated variable triangle area | Reliable-channel rates and ordinary tensor spectrum are distinct but explicitly related layers; no spacetime net or 3-volume |
| Counts | Ordered physical species counts, gauge/statistics alternatives, asymptotic and smoothed derivative results | Explicit ensemble, independence and resolution hypotheses |
| Statistical reference | Charge-sector and finite-temperature compensation theorems | Same physical constraints and support must be supplied |
| Area certificate | Full operator/differential criterion and residual bound | Must be checked, not inferred from a count at one state |
| Local transfer | Exact complement/mutual-information/interface defect and annihilator criterion | Requires physical extension and flux/gluing constraints |
| Measure audit | Same replicated trace/action requirement; normalization and multiplicity distinctions | No common emergent gravitational measure constructed |
| Negative result | Common finite model has compensation and area variation but fails area correspondence | A useful falsification of a candidate entropy, not a no-go for all boundary entropies |

## Data required from WP-M

1. **Physical regions and algebras.** An independently justified family of local algebras, inclusions and overlaps, with a physical meaning for complements. A convenient labeling of tensor factors is insufficient.
2. **Representation independence.** Intertwiners must preserve probabilities, physical costs and relevant measures, rather than only the abstract modular spectrum.
3. **Reference state.** The actual joint reference and its restriction to every region, with faithfulness or a specified support/relative-entropy replacement. The finite controller Gibbs state is not a relativistic vacuum.
4. **Modular dynamics.** The actual regional generator and state-preserving comparison maps; distinguish it from the full-system modular operator. State and Hamiltonian limits must converge in a topology that controls the observables used.
5. **Relativistic and causal interpretation.** Lorentz/causal structure, operational clocks, and a justified passage from the localization construction to the physical diamond family.
6. **Common spatial geometry.** The same spectral length/area reconstruction, a genuine three-volume, and shape matching across overlaps. A supplied background metric cannot silently replace the operational reconstruction.
7. **Matter response.** A proven or controlled small-ball modular-energy relation, including nonconformal terms and subtraction conventions.
8. **Compatible perturbations.** One physical tangent family shared by geometry, statistics and matter, with independently motivated conservation/flux constraints. The family must be rich enough to test all normals and to distinguish area from other charges.
9. **Continuum estimates.** Uniform derivative, regulator and small-ball error bounds; in three spatial dimensions the integrated defect must be o(ℓ^4).
10. **Common coupling.** A measure/renormalization prescription identifying the statistical density with the gravitational coefficient without counting the same modes twice.

## Proposed interface object

A candidate implementation should provide, for each region R, a record

\[
\mathfrak D_R=
(\mathcal A_R,\sigma_R,\mathcal E_R,T_R,C_R,
\Psi_R,A_R,V_R,L_R,K_R,\mu_R;\epsilon_R).
\]

Here \(\mathcal E_R\) is the physical extension/comparison, C_R are independently specified constraints, Ψ_R is the actual spectral data, μ_R is the statistical and replica measure, and ε_R lists controlled approximation errors. Inclusion and overlap maps must preserve the corresponding records in the asserted sense.

WP16 then tests:

\[
(dS_{\rm geom}+dS_M)|_{T_R}=0,\qquad
(dS_{\rm geom}-\eta dA_R)|_{T_R}=0,
\]

together with the local-transfer defect and the common-measure replica identity. WP-M tests the localization and actual modular-energy response. Neither side can replace the other's failed test by declaring a new constraint after seeing the residual.

## What would count as closure

One physical construction must simultaneously pass those tests on an open constrained family of regions and perturbations, with one calibrated η and the needed derivative limits. A finite first-law identity, a separate local QFT example and a separate count-derived coefficient do not constitute closure.

No communication with external researchers, modification of another chat, or assertion about uninspected WP-M results is part of this work.
