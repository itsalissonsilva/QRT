# The held-out weak-field experiment

The signed curvature at the energy peak agrees with the frozen Einstein comparison. Its absolute value is smaller by a factor of 318. The measured coupled clock shift is smaller by a factor of 602. The change of shape is visible within six reference lengths of the peak. Both measurements follow the microscopic elastic susceptibility. [Frozen fields and criteria](../freeze/record.json) · [First measurement](../results/first_measurement.json) · [Comparison data](../results/comparison.json)

![Frozen and measured curvature and clock across the source, with absolute and expanded axes](../results/weak_field.png)

## What was frozen

In São Paulo on December 1, 2026, the prediction was recorded at 21:36:57.668. The first principal measurement started at 21:37:58.697. Both machine-readable records use UTC. The freeze includes hashes of the Hamiltonian specification, source, geometry, statistical implementation and results, and the predicted field archive. This is a project-local chronological holdout. The model and its analytic form were known, and an isolated source had already been used to determine its addition energy. No response to the principal spatial mixture entered the prediction. The pre-measurement specification already recorded the failed entropy-area variation and the conditional status of the two potentials. All values below are deterministic numerical quantum expectations. No physical laboratory sample or shot-noise error bar is implied. [Prediction inputs](../freeze/record.json) · [Read-only verification](../code/verify_results.py)

The source is a single heavy particle with probability 0.2, otherwise vacuum. Its periodic Gaussian position distribution has widths $(2.4,2.0,1.8)$, with its peak at $(10,12,11)$ on the $24^3$ lattice. A particle costs 1.49305687 in energy including its elastic dressing. The mixture therefore carries 0.2986113743 in expected energy above the vacuum. The comparison preparation has the same expected energy and particle number and uniform position. The peak excess density relative to it is 0.00217243558. The potential zero mode is removed. The spatial comparison assumes a time-symmetric perturbation about flat space. The potential comparison also requires an independently justified common metric and negligible total anisotropic stress. [Source construction](specification.md)

## E1. Sign and propagation

At the energy peak the intrinsic curvature is positive. The coupled clock slows and the material rods lengthen. The free clock has a constant transition energy. The independently propagating Weyl packet has the same Hamiltonian, travel time and trajectory in the occupied and reference preparations. It experiences no deflection. The microscopic result therefore establishes a clock- and species-specific redshift with a spatial deformation. A universal attractive force, a shared gravitational slip and an optical lensing signal do not follow. [Geometry and propagation](geometry.md)

## E2. Absolute magnitude

| Observable at the density peak | Frozen comparison | Microscopic readout | Measured / predicted | Relative field error |
|---|---:|---:|---:|---:|
| Intrinsic $R^{(3)}$ | +0.0390732105 | +0.0001228396 | 0.003144 | 0.998178 |
| Coupled Ramsey $\Phi$ | −0.0288893096 | −0.0000479800 | 0.001661 | 0.999364 |
| Axial rods $\Psi$ | −0.0288893096 | −0.0000454239 | 0.001572 | 0.999374 |
| Independent clock | −0.0288893096 | 0 | 0 | 1 |

The relative field error is $\|f_{\rm meas}-f_{\rm pred}\|_2/\|f_{\rm pred}\|_2$ over the full torus. The frozen upper bound was 0.10. The maximum absolute predicted potential, 0.02889, meets the weak-field threshold of 0.10. The central material sum $\Phi+\Psi=-9.3404\times10^{-5}$ and difference $\Phi-\Psi=-2.5561\times10^{-6}$ refer to these two instruments. The agreement of signs and the small difference between their readings cannot establish lensing. [Field arrays](../results/principal_fields.npz)

## E3. Spatial profile

The normalized overlap of the fields is 0.82339 for curvature, 0.79322 for the clock and 0.80278 for the rods. Each lies below the frozen 0.95 threshold. The real-space comparison along the principal $x$ axis resolves the discrepancy independently of an overall normalization.

| Distance from density peak | Predicted $R^{(3)}$ | Measured $R^{(3)}$ | Predicted $\Phi$ | Measured clock $\Phi$ |
|---:|---:|---:|---:|---:|
| 0 | +3.9073e−2 | +1.2284e−4 | −2.8889e−2 | −4.7980e−5 |
| 4 | +9.4526e−3 | +1.2049e−5 | −1.4585e−2 | −1.2711e−5 |
| 6 | +1.3458e−3 | −3.1795e−6 | −6.9537e−3 | −2.1154e−6 |
| 8 | −2.3587e−4 | −1.2324e−6 | −2.6694e−3 | +2.5897e−7 |

The microscopic linear elastic kernel with the given force, stiffness, readout matrix element and lattice spacing predicts the clock field to a relative error of 0.000465. Four times its discrete spatial Laplacian reproduces the separate nonlinear Regge readout to a relative error of 0.000552. The native response is screened. Background compensation explains the small opposite-sign tail in the clock. In the larger box of side 48, at $r=12$, the coupled clock gives $+6.84\times10^{-8}$ against a predicted $-3.07\times10^{-3}$. The finite-width source and periodic zero mode are included in every external prediction. [Native response equation](dynamics.md) · [All ray samples](../results/comparison.json)

## E4. Momentum dependence

Each coupling below is an absolute ratio formed with the independently measured Fourier density, with no normalization from the measured response. For curvature use $G_R=\widehat R/(16\pi\widehat{\delta\rho})$; for each potential use $G_{\Phi,\Psi}=-k^2\widehat{\Phi,\Psi}/(4\pi\widehat{\delta\rho})$. The frozen value is $G_{\rm cut}=0.3578181$ at **every** momentum. The nonzero modes of the inversion-symmetric source are quoted through the real part of the complex ratio.

| Mode index | Momentum magnitude | $G_R$ | $G_{\Phi}$ | $G_{\Psi}$ |
|---|---:|---:|---:|---:|
| (1,0,0) | 0.26180 | 0.000136572 | 0.000137381 | 0.000136605 |
| (0,1,0) | 0.26180 | 0.000136572 | 0.000137381 | 0.000136604 |
| (0,0,1) | 0.26180 | 0.000136573 | 0.000137381 | 0.000136604 |
| (1,1,0) | 0.37024 | 0.000268670 | 0.000270238 | 0.000267177 |
| (2,0,0) | 0.52360 | 0.000511923 | 0.000523816 | 0.000512139 |
| (3,0,0) | 0.78540 | 0.001041660 | 0.001096954 | 0.001043474 |

All six curvature and all six clock modes miss the 10% tolerance. Doubling the physical box at fixed spacing approximately quarters the lowest-mode coupling. This is the long-wave trend of a finite static susceptibility multiplied by $k^2$. [Mode data and reference kernel](../results/comparison.json)

## E5. Linear regime

With the branch distribution, particle vertex, physical clock and all elastic constants fixed, the calculation used occupation probabilities 0.025, 0.05, 0.10, 0.20 and 0.40. After scaling by their independently known source amplitudes, the largest relative departure from the primary field was $4.57\times10^{-5}$ for curvature and $5.54\times10^{-7}$ for the clock, well inside the frozen 0.01 tolerance. The small residuals were retained. This establishes linearity in the ensemble occupation over the tested interval. The finite displacement of an individual occupied branch is held fixed during this check. [Amplitude sweep](../results/comparison.json)

## System size and cutoff

Physical source widths and the mechanical coefficients $M,K,\kappa$ are held fixed. The first and second rows vary box size at fixed spacing. Rows one, three and five refine at fixed physical box size; rows three and four supply another volume check. $R_c$ is the directly measured central curvature. All primary and secondary field comparisons retain the frozen $G_{\rm cut}=0.3578181$. The last column separately gives the ratio to the statistical prior recalculated at the displayed spacing in the physical side-24 reference.

| Sites per side | Spacing | Physical box side | Lowest momentum | $R_c$ | $G_{\Phi}(k_{\min})$ | $G_{\Phi}/G_{\rm cut}(a)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 24 | 1 | 24 | 0.26180 | 1.22840e−4 | 1.37381e−4 | 0.000384 |
| 48 | 1 | 48 | 0.13090 | 1.22840e−4 | 3.47813e−5 | 0.0000972 |
| 48 | 1/2 | 24 | 0.26180 | 6.66850e−5 | 7.29817e−5 | 0.000825 |
| 96 | 1/2 | 48 | 0.13090 | 6.66850e−5 | 1.84785e−5 | 0.000209 |
| 96 | 1/4 | 24 | 0.26180 | 4.54036e−6 | 5.04332e−6 | 0.000230 |

The recalculated priors at the three spacings are 0.3578181, 0.0885094 and 0.0219392. Both the reference entropy per area and the vacuum fluctuation factor in the physical clock vary with refinement. There is no evidence for a common nonzero continuum coupling with either the frozen normalization or the independently recalculated one. At the finest spacing the narrowest source width covers 7.2 cells. The continuum mechanical length 0.5 covers just two cells there. The comparison samples distances 6–12 in boxes of side 24 and 48. The curvature length, estimated as $|R_c|^{-1/2}$ at the reference cutoff, is approximately 90 for the measured geometry and 5.1 for the external benchmark. The largest box improves the far-field comparison; the simulations have no parametrically wide range of scales. The finite static kernel and its analytic infrared expansion give a separate check on the interpretation of the finite boxes. [Entropy refinements](entropy.md) · [Source rotations and controls](source_controls.md) · [Equal-radius directional comparison at three spacings](../results/rotation_refinement.json)
