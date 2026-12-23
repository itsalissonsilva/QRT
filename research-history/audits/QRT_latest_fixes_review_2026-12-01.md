# Audit of the revised QRT models

December 1, 2026. The coupled BCC experiment now shows a matter-induced propagation delay while the source and links continue to evolve. The fuzzy-sphere matrices also contain a rotation-invariant tower of 91 scalar modes at the tested cutoff. Both are concrete finite-model results. A common microscopic derivation of resource cost, modular localization, curvature response and gravitational coupling remains open. [Previous BCC audit](QRT_coupled_BCC_fix_audit_2026-12-01.md) · [Original QRT audit](QRT_results_audit_2026-12-01.md)

## Coupled BCC propagation

E3 starts from the final damped E2(a) source wavefunction, link strengths and link momenta. All four Runge–Kutta stages evolve them alongside a passive probe. The observable is the time its unwrapped circular centroid reaches $x=25$, starting at $x=7$ on the periodic $L=32$ graph. [Evolution and detector](../../investigations/numerical-experiments/bcc-lattice/code/run_coupled_bcc_experiment.py) · [Archived measurements](../../investigations/numerical-experiments/bcc-lattice/data/coupled_bcc_experiment_results.json)

| Field seen by the probe | Arrival in lattice time units | Delay from flat | Fractional delay |
|---|---:|---:|---:|
| Uniform links | 7.490464 | 0 | 0 |
| E2(a) source and links continue evolving | 7.494914 | 0.004451 | 0.0594% |
| E2(a) final link field held fixed | 7.511304 | 0.020841 | 0.2782% |
| Separate six-packet source calibrated to a static 15% well | 7.753080 | 0.262616 | 3.5060% |

The live delay agrees with the earlier independent integrator. The earlier step-halving test changed it by about 0.0000034 lattice time units. Relating this centroid shift to gravitational Shapiro delay requires an independent spacetime metric and source equation. [Independent propagation control](bcc_quench_snapshot_control.py)

**The delay survives a strictly positive-energy preparation.** On the periodic graph, the four-spinor Bloch Hamiltonian vanishes at $k=0$. The builder includes that momentum and takes the last two eigenvectors even there. Direct projection onto spatially constant spinors gives zero-energy probabilities of 0.8115% for the source and 0.2291% for the probe in their initial flat-lattice preparations. I removed that component from each packet, normalized both, repeated the damped quench and used the same detector. The new flat, frozen and live arrivals were 7.499951400, 7.520891293 and 7.504429597. Against its own flat reference the live delay was **0.00447820 (+0.059710%)**. This verifies the effect under the stricter preparation claimed in the report. [Packet builder](../../investigations/numerical-experiments/bcc-lattice/code/run_coupled_bcc_experiment.py) · [Projection and propagation control](qrt_latest_fixes_controls.py)

**E2 and E4.** The corrected commutator has the sign required for $\dot J=+\Pi/M$. The initial total force weakens the links in aggregate, while 10,352 of 32,768 bond expectations have the opposite sign. E2(b) verifies the response of the specified driven oscillator and bath. A collective relaxation rate of the undriven matter–link system remains unmeasured. E4 correctly identifies the simulated wave speeds as two-mode interference crests at different momenta. The analytic group-speed ratio at matched momentum is 1.00167. The additive hop cost retains an axial excess of exactly $\sqrt{3}$ per unit Euclidean length in the infrared. [BCC derivation and results](../../investigations/numerical-experiments/bcc-lattice/01_coupled_bcc_experiment_report.md)

## Reproducibility of the BCC entropy slope

The antiperiodic boundary condition gives 500 occupied and 500 empty levels with $\min |E|=1.23994$. It fixes the half-filled ground-state projector. Across 12 shapes at one lattice size, the fit to cut links gives $R^2=0.99388$, compared with 0.91380 for site volume. The modular perturbation still uses one eigenvector from each of two fourfold-degenerate band edges. The code leaves the choice within each eigenspace to the diagonalizer. [E1 implementation](../../investigations/numerical-experiments/bcc-lattice/code/run_coupled_bcc_experiment.py)

| Run of the submitted E1 routine | Modular slope | Relative first-law error |
|---|---:|---:|
| Submitted archive | 0.07623384 | 4.09 × 10⁻⁶ |
| OpenBLAS, 1 thread | 0.10457065 | 2.92 × 10⁻⁶ |
| OpenBLAS, 2 threads | 0.10008987 | 3.60 × 10⁻⁶ |
| OpenBLAS, 4 threads | 0.12470466 | 3.17 × 10⁻⁶ |

Restricting the region's modular Hamiltonian to each band edge gives the full range of slopes for the allowed one-particle–one-hole choices, **0.04665463 to 0.15722216**. These are different physical perturbations of the same vacuum. Equal averaging over each complete multiplet defines a reproducible perturbation with slope **0.10193840**. The first-law agreement survives for each tested choice. [Independent band-edge calculation](qrt_latest_fixes_controls.py)

## Rotations of the fuzzy three-sphere

The revised oscillator swap selects 91 of 182 equal-Casimir modes and reproduces all six scalar eigenvalue multiplicities. Ordinary chirality selects 70. The swap test therefore fixes the previous counting error. Its 91-dimensional subspace fails a stronger test. The coordinate $X^4$ is swap-even, but the infinitesimal rotation $[L_z-R_z,X^4]$ lies entirely in the swap-odd subspace and has Frobenius norm 2.44949. The rotation takes a retained coordinate outside the selected space. [Submitted M1 projector](../../investigations/microscopic-models/matrix-quantum-mechanics/code/verify_matrix_qm_qrt.py)

The revised chapter identifies a second construction using the coordinate matrices. I built the fully symmetrized images of traceless homogeneous polynomials of degrees zero through five. Their ranks are **1, 4, 9, 16, 25 and 36**, with combined rank **91**. Across all six rotation generators, the largest Frobenius norm outside the corresponding degree subspace was $2.82\times10^{-14}$. The largest residual for the predicted Casimir eigenvalue was $1.84\times10^{-13}$. This verifies a rotation-covariant scalar tower directly in the $24\times24$ matrices. Both copies lie in the kernel of the proposed higher-spin penalty, so dynamical isolation of this particular tower still needs a mechanism. [Matrix construction](../../investigations/microscopic-models/matrix-quantum-mechanics/01_matrix_vs_tensor_qm_and_fuzzy_s3.md) · [Independent rotation control](qrt_latest_fixes_controls.py)

## Out of equilibrium

- **Resource geometry, N2.** When the norm is the maximum of exactly two positive quadratic-form norms, the parallelogram identity fails for some pair of vectors precisely when neither form dominates the other. The revision handles the larger-spectrum counterexample where a third form dominates both. The two tested defects are $1.42\times10^{-14}$ for the nested control and 0.500 for the crossing example. These are statements about the resource norm. The README navigation and driver overview still advertise vacuum dark curvature. [Corrected theorem](../../investigations/gravitation/nonequilibrium/02_irreversible_finsler_and_quantum_fisher_gravity.md) · [README](../../investigations/gravitation/nonequilibrium/README.md)
- **Entropy response, N3.** The tested finite-trace Type I model has a smaller entropy Hessian for off-diagonal perturbations than the bare matter Fisher metric. Chapter 2 still identifies this with gravitational backreaction and decoherence in lines 49–52. The executable and JSON also label N3 as Type II₁ gravity. The calculation compares entropy weights. A decoherence claim needs an evolution or channel, and a canonical-energy claim needs an independently constructed gravitational observable. [Chapter 2](../../investigations/gravitation/nonequilibrium/02_irreversible_finsler_and_quantum_fisher_gravity.md) · [Archived suite labels](../../investigations/gravitation/nonequilibrium/data/verification_results_beyond_einstein.json)
- **Higher curvature, N4.** On a flat four-dimensional reference, $f(R)=R+\beta R^2$ gives generalized volume density $1+3\beta R$. The reference sphere's $dA/dV=2/\ell$ supplies the required bulk subtraction $6\beta/\ell$. The scalaron mass is $1/\sqrt{6\beta}=1.02062$ at $\beta=0.16$. The implementation constructs $T_{00}$ from the proposed static field equation, so its small residual tests the Wald–Green identity. A microscopic determination of $\beta$ remains open. [Revised derivation](../../investigations/gravitation/nonequilibrium/03_nonmarkovian_fR_gravity_and_phase_diagram.md) · [Bueno, Min, Speranza and Visser, Eq. B6](https://arxiv.org/pdf/1612.04374#page=15)
- **Phase diagram, N5.** The revised diagram describes four separate benchmarks. The driver combines their outputs and inserts zero at equilibrium for axes three and four. It performs no evolution or parameter sweep in which all four controls act on one microscopic system. [N5 implementation](../../investigations/gravitation/nonequilibrium/code/verify_beyond_einstein.py)

## ABJM comparison

The revised introduction and comparison table identify the open interior-diamond modular operator, bulk conversion protocol and extra-dimensional mode decoupling. Item H4 still says the computation answers the microscopic coupling-identification problem. The driver starts from one leading large-$N$ sphere free energy, defines both the entropy density and stress-tensor normalization from it, and constructs the equilibrium coupling from the same entropy density. The roundoff-level agreement checks the chosen dictionary. Independent determinations in the same interior diamond remain open. [ABJM README](../../investigations/microscopic-models/holography/README.md) · [H4 calculation](../../investigations/microscopic-models/holography/code/verify_3plus1D_uv_realization.py)

## Verification

The review covers the 12 source, documentation and data files revised after the earlier BCC audit, through 13:14 São Paulo time on December 1. All three changed drivers ran from temporary copies under Python 3.14.3, NumPy 2.4.2 and SciPy 1.17.1. BCC passed 4/4, matrix quantum mechanics 5/5 and nonequilibrium 5/5. With one BLAS thread, all archived numerical fields matched at absolute and relative tolerance $10^{-8}$ apart from runtime and the three E1 slope/error fields. The ABJM revision affected its README. The separate E1 thread-count comparison used fresh processes and verified the active OpenBLAS thread counts.

Run `python research-history/audits/qrt_latest_fixes_controls.py` for the band-edge, rotation and wavepacket controls. Add `--propagate` to repeat the quench and detector measurement after removing the constant spinor from both packets. [Audit controls](qrt_latest_fixes_controls.py)
