# Does changing a quantum state change its spacetime geometry?

A change in a cross-site correlation can generate intrinsic spatial curvature under a fixed, homogeneous microscopic Hamiltonian. Two states of a harmonic crystal begin with identical one-site states, energy densities, rod lengths and regional modular Hamiltonians. The native dynamics makes their measured rod lengths diverge. The tetrahedra constructed from those lengths acquire opposite scalar curvatures at the initially correlated edge. The same preparations have different regional modular Hamiltonians and entropies. Their independently specified signal band continues to propagate identically, and their two clocks give incompatible rate changes.

A second, interacting model exhibits a complementary result. One preparation changes a calibrated shared-label spectral price and a Regge hinge while preserving regional entropy exactly. Another preserves the entire distribution of price records and total energy while changing regional entropy. Thus a common geometric sector, if it exists beyond the known symmetric examples, must select particular state variations. Equilibrium of the whole specimen alone does not supply that selection or fix its transfer times.

## The curved ball used as a reference

We independently rebuilt the \(P=32,\ A=0.30\) curved BCC vacuum, including its rod-defined region, from the native port matrices and occupied modes. The same 137 stations give the same regional Hamiltonian. The largest entrywise covariance difference from the previous result is \(7.8\times10^{-16}\). The full \(548\times548\) modular kernel agrees to \(8.0\times10^{-11}\) in relative Frobenius norm. No regional occupation required clipping. We also ran the original archive checks on its 20 rod masks and 23 modular comparisons. Only the 137-site case was independently rebuilt in full for this investigation. [Independent reconstruction](code/curved_baseline_check.py) · [Verification data](results/curved_baseline_check.json) · [Earlier curved-ball results](../../modular-theory/curved-modular-ball/README.md)

In interpreting that calculation, the constant-\(\lambda\) equation \((DR_h)^*w=\lambda h\) implies \(w\,dR^{(3)}=0\). It follows from the contracted Bianchi identity. It constrains an exact shared scalar lapse on a smooth region. The earlier positively curved round cap with its conformal vacuum supplies an exact solution. The sinusoidal BCC metric has spatially varying scalar curvature, so the independent scalar prediction there solves the **trace** equation and carries a tensor residual. The face-to-face Regge construction remains available for spatial measurements throughout this investigation. [Geometric derivation](../../modular-theory/curved-modular-ball/docs/geometric_lapse.md) · [Exact spherical cap](../../modular-theory/curved-modular-ball/docs/space_form_control.md)

## Three responses at fixed microscopic laws

| Preparation | Independent price or curvature | Regional modular and entropy measurement | Propagation or clock check |
|---|---|---|---|
| Change a localized oscillator-pair correlation; evolve freely | At \(t=1\) the central scalar changes from \(-0.021696\) to \(+0.021167\) | Quadratic modular coefficient changes by 6.40% in norm; \(\Delta S_B=+0.107481\) nats | Coupled and unit clocks give different rate changes; the Weyl cone and harmonic retarded response are fixed |
| Same correlated states at \(t=\pi/2\) | Every edge becomes identical between preparations | \(\Delta S_B=+0.089168\) nats; quadratic modular coefficient still changes | Both clock readings agree between the preparations |
| Rotate one qubit of the interacting controller complex | Mean edge and hinge change; the calibrated normalized shared-label spectral value changes | The supported unitary conjugates \(K_B\) and preserves \(S_B\) exactly | Native transfer time responds less than predicted from the calibrated edge |
| Change controller coherence at fixed energy | The full distribution of price records, including derived areas and volumes, is identical | \(dS_B/dt=+0.00625215\) nats per unit preparation and \(dK_B\ne0\) | The finite transfer probe resolves a small change |
| Change the Gibbs temperature on the same controller hardware | All three of edge, normalized spectral value and mean hinge respond | \(dS_B/d\beta=-0.630271\); \(K_B\) also changes | The time slope is about 37% below the edge prediction at both detection thresholds |
| Change quasifree occupations in a rod-defined BCC ball | Rods, independent geometric lapse and regional Hamiltonian stay fixed | The weighted local energy and modular residual both contribute to \(dS_B\) | The retarded fermion anticommutator is state independent |

The crystal measures the billed cost of a heralded edge service. Positive simplices admit local spectral realizations of these lengths. The controller experiment also gives an explicit normalized tensor spectral evaluation for its shared-label generators using a calibration determined by the arm service. In the BCC experiment the rod service uses independent registers and the varied matter is unavailable to that service. These operational differences determine what a measured \(\delta C_F\) means in each system. All numerical measurements here are computations from the microscopic models. Parameters and reference calibrations were held fixed within each comparison. [Crystal preparation and modular matrices](docs/correlation_pulse.md) · [Controller prices and transfer experiment](docs/controller_states.md) · [BCC rod and matter protocols](docs/bcc_states.md)

![Central curvature for the two pulse signs and their regional entropy difference at the same six readout times](results/correlation_pulse.png)

The crystal experiment uses a uniform displacement to make its odd readout \(\langle\sin X\rangle\) sensitive to a changing variance. Setting that displacement to zero keeps all rods identical at **every** time while preserving the entropy differences. The finite pulse endpoints are entangled. The infinitesimal curvature response also exists for separable pair states. The result establishes sensitivity to the orientation of a correlation for this service. Repeating at three fixed-spacing box sizes tests finite-volume effects. A continuum limit would also have to resolve the correlation profile and the clock and signal measurements as the spacing decreases. [Full time, size and amplitude comparisons](results/correlation_pulse.json) · [Site fields and regional Gaussian matrices](results/pulse_fields.npz)

We tested a scalar modular lapse directly on the crystal. Allow it to weight the native oscillator energy by any spatial scalar. Such a generator has zero entries in specific quadratic blocks, including every \(XX\) coupling across two axial bonds. The measured modular response has nonzero entries in those blocks. At \(t=1\) the forbidden entries alone account for **19.95% of the response norm**. At \(t=\pi/2\) they account for **86.80%**. These are lower bounds on the discrepancy for every choice of the scalar lapse in the fixed microscopic basis. The finite data leave open the range of a coarse-grained continuum modular generator. [Direct test of the scalar-lapse form](docs/pulse_lapse_test.md)

## Which residuals cancel?

On a fixed regional algebra let \(K_0=-\log\rho_{B,0}\), \(K_{g,0}\) be an independently prescribed weighted native energy and \(K_{r,0}=K_0-K_{g,0}\). The first-law responses are

\[
\dot S_B=\operatorname{Tr}(\dot\rho_B K_{g,0})+
          \operatorname{Tr}(\dot\rho_B K_{r,0}),\qquad
\operatorname{Tr}(\rho_{B,0}\dot K_B)=0 .
\]

The last identity holds for the normalized modular Hamiltonian of a faithful state. A dot on \(K_B\) measures change in the generator. The two terms in \(\dot S_B\) instead use the **reference** generator. At finite amplitude, the exact correction to the first-law extrapolation is \(D(\rho_{B,1}\Vert\rho_{B,0})=\Delta\langle K_0\rangle-\Delta S_B\).

| Background and preparation | Weighted local-energy slope | Residual modular slope | Entropy slope |
|---|---:|---:|---:|
| Curved BCC, localized particle–hole occupation | +14.84142 | +2.02854 | +16.86995 |
| Curved BCC, supported energy-current rotation | −1.17899 | +1.17899 | 0 exactly |
| Flat BCC, stationary thermal occupations | +9.86770 | +5.18749 | +15.05519 |
| Flat BCC, localized particle–hole occupation | +16.06398 | +2.42781 | +18.49178 |
| Flat BCC, supported energy-current rotation | −2.26426 | +2.26426 | 0 exactly |

These \(P=32\) entries are nats per unit of the indicated preparation parameter. Each row keeps its own background fixed. The curved rows use the Dirichlet trace lapse with \(\lambda=2/\ell\). Giving it unit mean boundary slope instead leaves a positive particle–hole residual of \(1.27794\). The area, volume and the pairing of the geometric shear defect with \(\delta h\) have **zero variation** along these matter-state paths, even on the curved ball. The nonzero weighted local-energy column measures a matter expectation. Thus the numbers show reinforcement and cancellation *within the modular response*. They also give a nonzero statistical residual in a direction where the geometric defect contributes zero. For a deformation on which both the geometric defect and statistical residual are nonzero, their relative magnitude and sign remain open. [Curved state variations](docs/curved_state_variation.md) · [Flat state variations and second resolution](docs/bcc_states.md)

## What the state dependence establishes

**Stationarity can fail even at fixed energy and volume.** In the controller model the price-preserving family has a nonzero entropy derivative at the Gibbs reference. Every area observable of its records has vanishing derivative on this family. Thus no constant \(\eta\) makes \(S_B+\eta\langle A\rangle\) stationary on the model's full stated preparation domain. This is a finite physical counterexample to automatic stationarity on that domain. Jacobson's local causal-diamond equilibrium postulate concerns a more restricted class. [Exact preparation and positivity proof](docs/controller_states.md)

**Modular locality and spacetime curvature require different tests.** In the known thermal interval of a massless \(1+1\) CFT, \(K_B\) has an exact local stress-tensor weight that changes with temperature in a fixed flat spacetime. A fixed free chain reproduces both its entropy response and the change in that weight on four smooth chiral probes. At 256 sites and \(\beta/\ell=0.75\) the measured entropy increase is \(0.687719\) nats and the continuum answer is \(0.687667\). The same bipartition also illustrates operational dependence of prices: exact bipartite rank cost is constant at full support, whereas the vanishing-error asymptotic ebit preparation cost changes with entropy. Neither cost on its own specifies a spacetime length. [Continuum result, lattice controls and resource regimes](docs/state_classes.md)

**There is a test for a candidate sector.** Before testing a sector, specify its allowed state variations, the price records, the stress operators, and the probes on which modular flow is claimed to be geometric. If the residual entropy response can be reconstructed from prices at first order, every allowed variation invisible to the prices must also have zero residual expectation. For a faithful finite specimen with linear constraints this is an exact linear-algebra test: project the lifted residual operator onto the span of the price gradients and constraint operators. Any remaining component supplies a counterexample tangent. A claim about the full modular flow requires the analogous condition for all measured modular matrix elements. It then also requires matching rod, clock and propagation responses and, where applicable, a solution of the independent geometric lapse equation. The interacting controller and curved BCC examples give explicit directions that violate the corresponding necessary conditions on their full state spaces. The conformal spherical cap remains a positive curved example under its stated symmetry and vacuum assumptions. Identification of a *dynamically selected family* supporting nonzero common Lorentzian curvature and generalized-entropy stationarity is open. [Tangent criterion and scope](docs/state_classes.md)

## Reproduction

From this directory use Python with NumPy, SciPy, threadpoolctl and Matplotlib. The scripts refer to the specified model packages beside this directory.

- Run [curved_baseline_check.py](code/curved_baseline_check.py) to regenerate the curved vacuum from the microscopic modes and measured ball.
- Run [curved_state_variation.py](code/curved_state_variation.py) and [bcc_states.py](code/bcc_states.py) for the curved and flat fixed-material perturbations.
- Run [correlation_pulse.py](code/correlation_pulse.py) for the Gaussian pulse and field archive, and [plot_pulse.py](code/plot_pulse.py) for its figure.
- Run [pulse_lapse_test.py](code/pulse_lapse_test.py) on the field archive to check the operator support of an arbitrary scalar weighting of native energy.
- Run [controller_states.py](code/controller_states.py) and [thermal_interval.py](code/thermal_interval.py) for the interacting controller and thermal interval.
- Run [verify_results.py](code/verify_results.py) to check the saved data, recover the pulse covariances from the modular generators, and verify the cited local files.
