# Changing the state on a fixed quantum-controlled incidence complex

The interacting controller model admits a direct state-only response of a resource price. On the same hardware one can also prepare states with exactly the same distribution of all price records and different regional entropies. This gives both an example of the proposed mechanism and a restriction on the entropy balance it could support.

## Hamiltonian, service and regional state

We retain the [frozen five-controller Hamiltonian and service rules](../../../../research-history/working-papers/wp-x-common-realization/FROZEN_MODEL_v1.md). Five qubits control the hopping of one dual-rail particle between five vertex ports and three tetrahedron hubs. The reference state is the exact density matrix of the full 512-dimensional charge-one sector, `sigma = exp(-0.8 H) / Z`. On the first tetrahedron, region R0 contains its four controllers, four vertex ports and hub. If the particle lies outside, the region sees its local vacuum. The regional algebra has blocks of dimensions 16 and 160 with the physical block trace. We recompute the reduced density and its matrix logarithm after each preparation. R1, the overlapping second tetrahedron, is also included in the data.

In each copy the service measures a controller record z. A pulse of fixed duration one on its isolated arm succeeds with probability pᵢ = sin²(π/4 + zᵢ/20). Independent flagged attempts cost rᵢ = 1/pᵢ per successfully transmitted logical bit. The protocol fixes the pair price ℓᵢⱼ = rᵢ + rⱼ in that record. The state dependence is the change in the distribution of the measured records and therefore in the mean observable bill. For a fixed record, target tensor and service all costs stay fixed. Independent copies sample records, and all quoted means concern the recorded service with no pooling of failed or unmeasured branches.

On shared-label tensors Dₛ(q), the mean cost is (Σᵢ∈ₛ ⟨rᵢ⟩) log₂ q for |S| ≥ 2. The same spectral calibration applies to all these generators in a cell T. Set c = Σᵢ∈ₜ ⟨rᵢ⟩ and μᵢ = ⟨rᵢ⟩/c. The genuine singleton upper functional at μ gives log₂ Fμ(Dₛ(q)) = (Σᵢ∈ₛ μᵢ) log₂ q, so multiplication by c reproduces their mean bills. The inferred μ and c follow from the fixed arm service. This identifies a calibrated spectral completion **on the measured generators**. Equality of service cost to this completion on arbitrary tensors, and identification of all subset prices with intrinsic volumes, would require additional results. The original finite-cell analysis finds a discrepancy for the latter identification. [Service analysis](../../../../research-history/working-papers/wp-x-common-realization/proofs/spectral_service_obstruction.md)

All three tetrahedra share the physical hinge 01. From their pair-price Grams we compute the interior dihedrals and the branch deficit 2π − Σθ₀₁. The mean of this deficit and the deficit of the ten mean lengths are distinct quantities. Both are in the data. This finite geometry supplies no curved-ball modular lapse or spacetime light cone.

## Three preparations

Each table entry is the derivative at the same Gibbs reference. Entropy is in nats, the deficit in radians and the modular column uses the Frobenius norm of the derivative of K = −log ρ_R0 with its trace normalization fixed.

| Parameter varied | d⟨ℓ₀₁⟩ | d⟨deficit⟩ | d log₂ Fμ(D₀₁(2)) | dS_R0 | ‖dK_R0‖ |
|---|---:|---:|---:|---:|---:|
| Controller-0 rotation angle θ | −0.0112599 | −0.00399734 | −0.000691428 | 0, exact | 1.34504 |
| Energy-compensated coherence t | 0, exact | 0, exact | 0, exact | +0.00625215 | 1.49112 |
| Inverse temperature β | +0.0293742 | −0.0137178 | −0.00196093 | −0.630271 | 18.0597 |

**Controller rotation.** Apply U = exp(−i θ Y₀/2) to the whole correlated reference, then use the original hardware. This changes the Z record. Since the rotation is entirely inside R0, ρ_R0(θ) = U σ_R0 U†. Its entropy is exactly constant while its modular operator rotates. At θ = 0.30 the mean edge changes by −0.00394678 from 4.07120262, the mean deficit by −0.00140114 from 2.57698125, and ‖ΔK_R0‖ = 0.402001. The deficit of the mean lengths changes by −0.00137857. Energy is stationary to first order only. This prepared state need not commute with H.

**Exactly conserved energy and price records.** Let Dⱼ = Zⱼ σ Zⱼ − σ and γ = Tr(H D₀)/Tr(H D₄) = 1.00818715. The family ρ(t) = σ + t(D₀ − γD₄) has constant energy and trace. Both terms vanish on every diagonal controller record, including after tracing matter. It follows that every measured-record distribution, the expected area, the volume and the hinge curvature are constant throughout this family. Positivity holds whenever |t| ‖σ⁻¹ᐟ²(D₀ − γD₄)σ⁻¹ᐟ²‖ < 1. The norm is 0.226890 and all reported states passed direct spectral checks.

Controller 4 is outside R0, so the reduced tangent is Z₀ σ_R0 Z₀ − σ_R0. Consequently dS_R0/dt at zero equals the relative entropy D(Z₀ σ_R0 Z₀ ‖ σ_R0), strictly positive for this reference. At t = 0.30 the entropy increases by 0.00131238 nats, and ‖ΔK_R0‖ = 0.446306. This path belongs to the previously prescribed nearby-state domain fixing total energy and mean volume. In particular **no choice of a constant η makes S_R0 + η⟨A⟩ stationary over that domain** when A is any observable of the measured records. The signed affine preparation is a family of positive densities. An operational comparison is also possible with two ordinary random-unitary mixtures, σ + tD₀ and σ + γtD₄. At equal positive t they have identical energies and records, and the second leaves R0 exactly unchanged.

**Stationary preparations.** Changing β prepares different exact Gibbs states of the same Hamiltonian. At β = 0.96, the mean price changes by +0.00447646, the mean deficit by −0.00223626 and S_R0 by −0.105413 nats. Thus prices, curved spatial geometry, regional modular data and entropy all vary along one stationary state family. These changes alone do not determine a local geometric modular term.

## Independent transfer-time comparison

There is a separate way to test whether a change in price predicts a change in propagation time. Retain the full controller marginal of each preparation, discard the previous particle, and launch a fresh carrier at terminal 0. Read out its probability at terminal 1 under the original **unclamped** H. This source reset defines the probe for every state and removes initial controller–particle correlations during the transfer. The same correlations are retained in the regional entropy calculation. We use the first rising crossings of two fixed probabilities and calibrate one overall time/price conversion per threshold using only the reference.

| Probability threshold | Reference time | Thermal slope dt/dβ | Price prediction | Rotation slope dt/dθ | Price prediction |
|---|---:|---:|---:|---:|---:|
| 0.005 | 0.283031 | +0.00129055 | +0.00204210 | −0.000513974 | −0.000782787 |
| 0.010 | 0.339680 | +0.00153211 | +0.00245083 | −0.000621741 | −0.000939463 |

The thermal transfer response is about 37% smaller than the response predicted by proportionality to the calibrated pair price. Even for the exactly record-preserving direction the transfer time has small slopes, −2.22 × 10⁻⁷ and −3.94 × 10⁻⁷, obtained by implicit differentiation of the exact probability and checked by finite differences. This probe resolves effects of controller coherences that the measured-record service ignores. The comparison concerns propagation through a few ports and its specified detection thresholds. A wavelength-resolved continuum measurement would address a different question.

## Entropy response and checks

For every preparation, regional density matrices have full rank on the physical blocks. The entropy slope is Tr(K₀ δρ_R). The change of modular generator is computed separately using the divided-difference Fréchet derivative of −log, and Tr(σ_R δK_R) vanishes to roundoff. For finite displacements we check Δ⟨K₀⟩ − ΔS = D(ρ_R ‖ σ_R) ≥ 0 in both regions. Centered differences at parameter ±0.0001 verify the modular, entropy, price, curvature and transfer responses. The data also give the Shannon entropy slope of the measured regional Z records and its difference from dS_R. This is an operational record decomposition. An identification of either term with geometric dilation would need a separate operator comparison.

From the workspace root run `python -B investigations/emergent-geometry/state-dependence/code/controller_states.py`. This uses the original frozen hash and the prior charge-sector restriction. [Calculation](../code/controller_states.py) · [Full results for both regions, twelve finite states and tangent checks](../results/controller_states.json)
