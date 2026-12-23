# WP13H — Common physical model and decisive tests

28 November 2026. **The principal testbench is a number-conserving free-fermion network with independently declared preparation and process controls.** It supports operational modular tomography, energy calibration, lapse extraction and a nontrivial equilibrium failure in the same regional states. It does not supply an emergent three-dimensional spectral metric or gravitational backreaction.

## H1. What is common, and what remains a separate calibration

| Component | Physical realization and relation to the principal model | Scope |
|---|---|---|
| Exact operational tomography | Two adjacent sites of the half-filled chain; neutral filters, controlled copy permutations and sector counts | Same finite regional state used for the spectral–modular reconstruction |
| Line resource prices | Declared charge-preserving Bell-source services between labelled laboratories, with independently clocked additive budgets | An enriched process layer on a line; not selected uniquely by the chain vacuum |
| Interval lapse and variation domain | Regional covariance of the same hopping-chain vacuum and a same-H thermal control | Same state gives modular data, physical-energy responses and entropy residuals |
| Three-dimensional attempt | Supplied cubic Wilson–Dirac network, ball regions, vacuum and thermal states of the same H | Extends the Gaussian operational method; geometry/continuum symmetry not emergent |
| Exact modular continuum | Supplied chiral U(1)-current net/standard pair and controlled finite representation | A distinct continuum benchmark; no proof that the preceding lattice modular inclusions converge to it |
| QEC entropy mechanism | Explicit finite complementary-recovery encoding of chain logical degrees with edge sectors | An independently specified enrichment, not a derived holographic map or physical area |
| Spin geometry and WP11 action | Preserved WP12 spin-sector calculations and corrected WP11 scalar calibration | Existing benchmarks, not silently identified with the fermion model |

This separation is essential. The common finite Gaussian experiments genuinely use the same H and C within each row of the datasets. Combining different successful rows does not establish a common relativistic gravitational vacuum.

## H2. Operational regions, observables and independent energy calibration

Sites and accessible ports define regional incidence. The algebra of number-preserving observables on n modes is \(\bigoplus_q M_{\binom nq}\), acting on the finite fermionic Fock space. Bilinears and neutral coherent preparations suffice for Gaussian covariance tomography and the modular responses used here. A full charged field algebra requires a declared charge/phase reference; its accessibility is not assumed under a superselection rule. Disjoint even observable algebras commute. The site labels, incidence and control capabilities are supplied physical typing, not reconstructed manifold data.

In one dimension, \(h_{i,i+1}=h_{i+1,i}=-1\), with band energy \(-2\cos k\). In three dimensions the supplied Bloch Hamiltonian is

\[
h(k)=\sum_{j=1}^3\alpha_j\sin k_j+\beta\sum_{j=1}^3(1-\cos k_j),
\quad \alpha_j=\sigma_x\otimes\sigma_j,\quad\beta=\sigma_z\otimes I.
\]

The Wilson term lifts unwanted lattice nodes; expansion at k=0 gives an isotropic massless Dirac cone with unit speed in the supplied clock/link units. At finite momentum the lattice is not exactly Lorentz invariant. A 24³ antiperiodic box avoids an exact zero-mode ambiguity; a 32³ box is a control at fixed regional size.

`code/operational_energy_calibration.py` uses ideal synthetic process tomography of \(e^{-ith(k)}\), with a separately fixed clock time 0.07 and no state/modular input. Taking the principal matrix logarithm below its branch cut reconstructs H with maximum error \(9.3\times10^{-15}\). Sixteen momentum/direction probes recover the low-momentum velocities approaching 2 and 1 respectively. This verifies independence from the modular fit, not laboratory data or emergence of an absolute clock.

The local energy convention is fixed before examining C: \(E_x\) is the quadratic observable whose one-particle matrix is \(\{P_x,h_B\}/2\). Its sum is the regional hopping Hamiltonian. Relativistically normalized energy uses h/v. The local boundary/improvement convention is therefore explicit. Region boundaries break exact translational invariance; omitted nonlocal or boundary modular terms remain possible explanations of failed local fits.

## H3. Spectral geometry: the positive line result and the three-dimensional obstruction

WP13B constructs a genuine line/shared-label spectral fiber from independently measured Bell-service budgets under its declared transformation class. Every point in the fiber agrees on the geometric generators, so observables depending only on those generators need no distinguished full spectral point. The arbitrary-short-pulse/postselection control shows why an ordinary rank preorder alone cannot provide a positive time price.

For the cubic network, counting shortest nearest-neighbour communication links gives an L1 graph metric. The four corners of one square have sum of diagonal squared distances 8 and sum of side squared distances 4 in unit-link units, violating the Euclidean spectral four-point condition. Consequently these graph distances cannot simply be relabelled as Euclidean wire prices.

Low-momentum process calibration gives a different, approximately Euclidean propagation cone. From that one may posit Euclidean simplex placements and invoke algebraic existence of their spectral fiber, but no independent resource-selection experiment for all those multipartite prices is obtained. The two routes cannot be equated by definition. This is the current failure of the three-dimensional part of Gate 1.

For the supplied embedding, operational cell count gives \(V=Na^3\), and exposed plaquettes give a cubical boundary area; the chain has volume n and two endpoints. These quantities are state independent. The radius used in the 3D fit is \(\ell=(3N/4\pi)^{1/3}\), obtained from the cell-count volume, not adjusted to improve modular agreement. A small voxel region is not an exact smooth ball, and the exposed-plaquette area is not substituted for a smooth spherical area theorem. Geometry reconstruction error is part of the failed certification.

## H4. State and modular data from the same model

For the chain vacuum, \(C_{ij}=\sin[\pi(i-j)/2]/[\pi(i-j)]\), \(C_{ii}=1/2\). For the 3D vacuum, Fourier-transform

\[
C(k)=\tfrac12[I-h(k)/E(k)],\qquad E(k)^2=\sum_j\sin^2k_j+\big[\sum_j(1-\cos k_j)\big]^2.
\]

For the thermal control multiply h/E by \(\tanh(\beta E/2)\), at \(\beta=2\), while retaining H. Restrict C to the same accessible sites. All regional eigenvalues used are strictly between zero and one. The dimensionless modular matrix is \(k_B=\log(I-C_B)-\log C_B\), and the Fock modular Hamiltonian is \(c^\dagger k_Bc+\mathrm{constant}\). The covariance convention is \(C_{ij}=\langle c_j^\dagger c_i\rangle\), so energy and modular responses are \(\operatorname{Tr}(h\delta C)\) and \(\operatorname{Tr}(k\delta C)\).

No eigenvalue clipping is used. The chain calculation uses 80-digit arithmetic because its 32-site covariance gap is about \(1.5\times10^{-23}\). The 123-site Dirac region has gap about \(6.3\times10^{-13}\) and is computed in double precision. Perturbing its covariance by operator norm \(10^{-15}\) and \(3\times10^{-15}\) changes the fitted coefficients by less than \(5\times10^{-9}\), while the full modular matrix is more sensitive. These are finite perturbation diagnostics, not certified interval-arithmetic error bounds.

The exact two-site reconstruction protocol in WP13C goes beyond these Gaussian formulas: it reconstructs the fixed relative modular superoperator on the actual neutral algebra from admissible filters and copy moments, then recovers the physical block modular flow. It requires known labelled algebra actions, not just a scalar Petz family. Sector probabilities are separately counted when needed.

## H5. Required spectral–modular compatibility experiment

The experiment performs the requested steps to the following extent:

1. Regions are operational site/port subsets, with explicit neutral observable algebras.
2. A line fiber is selected in the independently budgeted source model; three-dimensional geometric resource selection fails for direct graph distances and remains absent for the low-energy Euclidean cone.
3. Physical regional modular matrices are reconstructed from each region's own covariance.
4. Lapse coefficients are inferred from independently fixed energy responses. Sixty random Hermitian response directions train the model and forty validate it, within a physical-H low-energy subspace. A radial quartic ansatz has three free coefficients; no parabola or boundary normalization is imposed.
5. The inferred lapse is tested against the independent radius, the two boundary conditions and the three-dimensional adjoint formula. Results and failures are in WP13E.

The chain's held-out response error falls from 1.366% to 0.138% over 8–32 sites. For the 123-site three-dimensional vacuum, it is 6.77%, while the curvature-adjoint RMS defect is 1.13 and the full modular-matrix error exceeds one. The response design has condition number about 1066 there. This is not a geometric success.

A more decisive control uses only twelve physical-H modes in that same 123-site region. Its design has rank two, not three (smallest singular value about \(6.5\times10^{-15}\)), so the three lapse coefficients are **not identifiable**. A least-norm representative reproduces held-out modular responses to about \(1.3\times10^{-10}\), yet its adjoint defect is about 1.001. This is the defect of one nonunique representative, not a measured unique physical lapse. With 36 modes the design has rank three, response error is 11.22% and adjoint defect about 2.98. Thus excellent held-out agreement does not even establish identifiability, much less the required geometry. All these windows, ranks and unsuccessful outcomes are retained in `weight_reconstruction.json`.

The same-H thermal state has different modular data and lapse despite identical propagation. WP10's separate matched/mismatched-impedance example is also preserved: equal characteristic speeds do not fix the state, volume/field measure, lower-derivative structure or regional modular response. Modular information can discriminate these data without uniquely selecting a universal spacetime metric.

## H6. Required equilibrium experiment and physical tangent domain

Take the reference regional C above and the independently declared family of faithful, number-conserving Gaussian preparations. At fixed graph/geometry impose fixed expected regional number and energy:

\[
\operatorname{Tr}X=0,\qquad\operatorname{Tr}(h_BX)=0,\qquad X=\delta C.
\]

These are physical preparation budgets, not a claim that regional energy is globally conserved under the coupled Hamiltonian. Smooth purifications/preparations can realize such nearby regional states; selecting only local unitaries, only a unique global pure ground state, or an exact global energy eigenspace would be a different domain. WP13F separately checks global-state overlap consistency and a globally conserved expectation-budget example.

Let \(R=k_B-\Pi_{\operatorname{span}\{I,h_B\}}k_B\). When \(R\ne0\), set \(X=R/\|R\|_F\). Then

\[
\delta V=0,\quad\delta S_{\rm geom}=0,\quad\delta\mathcal S_{\rm spec}=0,
\qquad\delta S_{\rm matter}=\delta\langle K_B\rangle=\|R\|_F>0.
\]

The zero curvature response refers to holding the supplied metric fixed; it is not a newly measured operational 3D spectral curvature. Any fixed geometric entropy coefficient gives the same nonzero residual. A sufficient two-sided positivity interval is \(|t|<m/\|X\|\) where \(m=\min\operatorname{spec}(C,I-C)>0\); the stored conservative step uses m/(4\|X\|). In large near-pure blocks this interval and the necessary experimental precision can be extremely small. Finite-difference checks are performed on smaller well-conditioned states in WP13F.

At chain sizes 4, 6, 8 and 10 the corresponding entropy slopes are about 0.947, 2.964, 5.490 and 8.439. The exceptional two- and three-site states are accidental Gibbs forms in the constrained observable span and are explicitly retained as zero-gradient controls. The 3D vacuum residuals at 27, 57 and 123 sites are approximately 15.72, 61.93 and 106.85 for unit Frobenius tangents; these slopes use a declared tangent normalization, not an extensive physical energy normalization.

The QEC extension computes an independent central edge entropy and exact complementary recovery, but still has a fixed-geometry nonstationary tangent. A supplied Gibbs ensemble with independently fixed H,N and edge degeneracies does have a strict constrained entropy maximum. This positive statistical theorem is not a relativistic vacuum or gravitational equilibrium mechanism. An ensemble with an engineered area penalty is included only as a circularity control.

## H7. Continuum and inherited negative controls

WP13D tests full modular unitary products, covariance, derived translations, commuting translations, positive-energy wave packets and localization witnesses in a supplied continuum standard pair. It does not infer inclusion from a single commutator. Its finite matrices have negative global eigenvalues for the log-difference generator and cannot obey exact dilation covariance. Packet convergence and the actual infinite standard pair are distinguished.

| Required negative control | Certificate retained or extended |
|---|---|
| Constant complete ordinary spectral profile with nonzero symplectic form | WP12 GHZ(p,φ); WP13A/B |
| Identical scalar modular measure, inequivalent operators | WP10 finite pairs and WP13C same-dimension labelled-operator controls |
| State-preserving expectation versus common standardness | Exact proof and finite quantitative examples in WP13D |
| Finite bounded exact dilation failure | Spectral/norm proof and negative global finite log-difference spectrum, WP13D |
| Same propagation, different modular response | Same H vacuum/thermal data here; WP10 impedance example |
| Singleton spectral shape blindness | Fixed-label SU(2) intertwiner Schur-lemma result, WP12D |
| Area matching without face-shape matching | Explicit WP12 equal-area tetrahedra and invariant gluing |
| Independent matter variations with nontrivial K | Tangent projection here and exact QEC calculation in WP13F |
| WP12 nonstationary fixed-volume model | Preserved entropy slope −0.02697893522 under gauge-preserving quench |
| Engineered area-penalty ensemble | WP13F explicitly identifies the circular choice and excludes it from evidence |
| Good modular fit without identifiability or geometric certification | Twelve-mode 3D rank-two design; a nonunique least-norm fit has near-zero response residual but order-one adjoint defect |
| Few curvature probes without lapse uniqueness | WP13E polynomial moment-null direction |

## H8. Decision

The protected spin-network sector remains a valid intrinsic quantum-shape model, but it is not yet an adequate modular continuum realization. The Gaussian network provides a more tractable modular testbench. Neither supplies the required nontrivial correlated geometry–matter tangent domain or independent three-dimensional spectral price reconstruction. The present result is an enriched finite operational correspondence with decisive geometric and equilibrium failure tests, not a complete microscopic theory of gravity.
