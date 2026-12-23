# Pre-freeze modular feasibility assessment

This is a supporting selection ledger, not an additional principal report or a frozen model specification. It records recommendations before numerical residual testing. The parent specification will determine the actual architecture, parameters, state, services and tests.

## A single controller–matter architecture

The preferred candidate is a connected tetrahedral incidence network. A cell has a fermion hub and four terminal vertex ports. Two cells sharing a face share the same three physical port modes. A vertex controller sets the hopping strength of each incident hub–port arm. Two matter flavors can carry a fixed-number dual-rail logical qubit. The communication probes and unmeasured matter dynamics then use the same physical hopping channels rather than unrelated calibration and matter sectors.

Schematically,

\[
H=H_G+\sum_{\sigma}\sum_{v\in\sigma}\sum_f
g(q_v)(c_{\sigma f}^\dagger c_{vf}+c_{vf}^\dagger c_{\sigma f}).
\]

This specifies an incidence mechanism, not an emergent metric or a relativistic continuum. A finite complex can contain an interior edge without supplying a Euclidean embedding; one possible combinatorial cluster consists of the tetrahedra 0123, 0134 and 0142. The parent task may choose a smaller bounded instance if the first compatibility obstruction already occurs in one cell.

An isolated fixed-duration arm transfer gives a possible physical service probability \(p_v=\sin^2(g_v\tau/\hbar)\). Its expected attempted-use price \(1/p_v\) requires an explicit heralded reliable-service definition, local failure flag/reset, and charging every transport attempt. It is not the ordinary nonzero-success tensor restriction, which by itself forgets success probabilities. No service converse is asserted here without the spectral workstream's specified operational rules.

## The earlier full-generator obstruction

The spectral workstream identified a decisive pre-freeze issue with this service. Suppose its genuine singleton-cut point gives pair lengths \(l_{ij}=\xi(r_i+r_j)\) and four-party value \(\xi\sum_i r_i\), with all \(r_i>0\). Even when the pair lengths define a nondegenerate Euclidean tetrahedron, the entire spectral point cannot be identified with that tetrahedron's all-subset intrinsic-\(V_1\) point.

For the standard intrinsic-volume convention,

\[
V_1(T)=\frac{1}{2\pi}\sum_{i<j}l_{ij}\beta_{ij}
=\xi\sum_i r_i-\frac{\xi}{2\pi}\sum_i r_i\Omega_i
<\xi\sum_i r_i.
\]

Here \(\beta_{ij}\) is the exterior dihedral angle and \(\Omega_i>0\) the interior solid angle at vertex \(i\). The second equality follows from
\(\sum_{j\ne i}\beta_{ij}=2\pi-\Omega_i\), obtained from the spherical triangle at that vertex. Thus pairwise Euclidean realizability, genuine spectrality, and agreement on shared faces do not together imply the required full Euclidean spectral fiber.

This is an architecture/service-specific failure, not a universal no-go theorem for QRT. It should be checked before expensive modular fitting. A weaker pair-Gram geometry may still be useful as an expressly weaker diagnostic, but it cannot be promoted to the requested common genuine geometry. This assessment changes the order of tests, not the model after residuals.

## The actual reference must determine modular data

An independently selected joint reference such as
\(\rho_{GM}=Z^{-1}e^{-\beta H}\) is preferable to inserting a separate convenient free vacuum. The model must state its physical trace and reference-selection mechanism. Finite-temperature faithfulness holds on the declared finite physical Hilbert space for a finite Hamiltonian; it does not establish a continuum vacuum or geometric modular action.

Quadratic hopping at fixed \(q\) does not make the controller–matter problem Gaussian. With commuting classical controller sectors,

\[
\rho_{GM}=\bigoplus_q w_q\sigma_q,\qquad
\rho_M=\sum_qw_q\sigma_q,
\]

the \(\sigma_q\) may be Gaussian but their mixture generally is not. For distinct modes \(i,j\), a gauge-invariant Gaussian branch obeys
\(\langle n_i n_j\rangle_q=(C_q)_{ii}(C_q)_{jj}-(C_q)_{ij}(C_q)_{ji}\).
The mixture's departure from Wick factorization at the averaged covariance is

\[
\operatorname{Cov}_w((C_q)_{ii},(C_q)_{jj})
-\operatorname{Cov}_w((C_q)_{ij},(C_q)_{ji}),
\]

which need not vanish. Therefore \(\log[(1-\bar C)/\bar C]\) generally generates a different Gaussian state. If \(H_G\) does not commute with the controllers, even the block-classical description fails. The reference and regional restrictions must then be computed from the full interacting density matrix or an explicitly controlled approximation. See the inspected [Peschel source](modular_sources.md).

On the faithful accessible support of an actual reduced state, \(K_R=-\log\rho_R\) is the state modular Hamiltonian. Its modular automorphism is
\(\rho_R^{it}O\rho_R^{-it}=e^{-itK_R}Oe^{itK_R}\).
The standard-form modular operator is instead \(L_{\rho_R}R_{\rho_R^{-1}}\). Neither formula says that the flow is spatially geometric.

## What would count as a modular test

Regional algebras and comparison maps must come from the physical ports, allowed operations, gauge constraints and shared-mode identifications. A partial trace in an independently declared ambient extension is legitimate, but compression to a constrained code need not be an algebra homomorphism. Charged CAR fields and parity-even observables have different locality statements.

After a frozen specification, a bounded test can compare the actual regional modular flow on accessible observables with independently defined transported/localized observables. It must not infer locality merely because a modular flow remains inside its own full matrix algebra, fit a lapse to unrelated energies, or subtract logarithms belonging to different subsystem Hilbert spaces without a declared comparison.

For example, conditional expectations onto independently specified local operator spaces can quantify flow leakage; even observables can test ordinary commutators without silently dropping the fermionic grading. A nonzero finite-cutoff residual alone does not prove the absence of a continuum limit. Conversely a small residual on a few observables does not prove convergence of algebras, commutants, modular conjugations or common-standard inclusions.

No such residual has been run in this pre-freeze assessment. The earlier full-generator failure is not replaced by an exact finite-dimensional half-sided-inclusion no-go.

## Why the supplied continuum alternative is not selected

A supplied Minkowski CFT vacuum has a geometric ball modular flow under the conformal assumptions described by Casini–Huerta–Myers. That is a useful normalization and locality benchmark, but its causal structure, localization and vacuum are input. Appending arbitrary quantum resource controllers would not derive their compatibility with that geometry. The controller–matter incidence architecture more directly exposes the requested common-mechanism test, even if it fails an earlier gate.

The fresh primary-source and predecessor-read scopes are recorded in [modular_sources.md](modular_sources.md) and [modular_baseline_inventory.md](modular_baseline_inventory.md).
