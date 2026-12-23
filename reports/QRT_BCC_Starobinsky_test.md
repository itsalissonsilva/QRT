# A microscopic test of the Starobinsky mass relation on the BCC lattice

**The entropy coefficient was positive, and it missed the measured mass.** On the primary box, $L=24$, the planar-cut entropy gave $\beta_{\rm ent}=0.0579743$ in squared lattice lengths. Its Starobinsky prediction was $m=1.69553$ in inverse lattice lengths. A weak matter impulse excited a curvature mode with a gap of $1.52665$, an 11.1% overprediction relative to the measured gap. The same mode had a dispersion slope of 0.00795 where the Starobinsky prediction is 1. The regulated null cut had a small positive Markov defect. These are three measurements in one half-filled fermion state with dynamical semiclassical links. [Experiment code](../QRT_nonequilibrium_beyond_einstein/code/test_bcc_starobinsky.py) · [Numerical data and impulse traces](../QRT_nonequilibrium_beyond_einstein/data/bcc_starobinsky_test.json)

![Entropy-predicted masses drift downward with box size, while three measured gaps are near 1.527. At L=24 the curvature mode has much flatter dispersion than the entropy prediction.](QRT_BCC_Starobinsky_test.png)

## Measurement protocol

The protocol uses the connected BCC Wilson–Dirac graph, one half-filled fermion species, antiperiodic boundary conditions in x, periodic boundary conditions in y and z, and the closed classical Ehrenfest links from the coupled BCC experiment. The Wilson parameter is 0.5, the bare link rest value is 1, the spring stiffness is 10 and the inertia is 0.2. The link force includes the entire occupied Dirac sea. Its uniform equilibrium and infrared fermion speed are determined before either measurement. Time is converted to length using that speed. All entropies use natural logarithms.

- **Geometry.** Keep the lattice coordinates as spatial rods. An isotropic fractional modulation of hopping is a lapse perturbation in the infrared Dirac cone. For a static sinusoid of amplitude ε, choose the sign convention in which the linear Ricci scalar at a lapse maximum is +2 ε q̂², with q̂ = 2 sin(q/2). This tests one explicit assignment of a spacetime metric to the material.
- **Entropy calibration.** Use the half-torus slab with two planar faces at equal maxima of the imposed lapse modulation. Determine η from its flat entropy divided by its total area. Read β from the slope required by the Wald boundary density η(1 + 2βR), using centered amplitudes ±0.005. Use ±0.01 to test linearity. The primary box has L = 24 and mode number 2. Repeat at L = 16 and 32 and at mode number 4 as controls. Uniform rescaling of every link must leave the fermion ground-state entropy invariant.
- **Markov defect.** Measure conditional mutual information of three contiguous spatial slabs. Separately, sample the incoming Dirac components on a discrete null sheet and complete them to canonical fermion modes using the inverse square root of their anticommutator matrix. Compare two disjoint extensions of a common null cut. Report regulator dependence, including the change under another canonical orthogonalization. These measurements do not enter the entropy calibration.
- **Independent dynamics.** Linearize the coupled matter projector and link equations at the same uniform equilibrium. Probe axial modes 1, 2 and 3 with an impulse in the fermion bond energy. Identify the pole with the largest link spectral weight and record its residue in the matter-driven response, competing peaks and finite-momentum dispersion. Estimate the zero-momentum intercept from the dynamical data alone. The uniform link oscillator provides a separate frequency check. Its uniform curvature residue is zero.
- **Comparison.** A positive entropy coefficient predicts a real mass 1/√(6β) and the dispersion (ω/c)² = 1/(6β) + q̂². A negative coefficient gives a negative predicted mass squared. Compare signs, sizes and momentum dependence directly. Keep the Hamiltonian, metric convention and entropy calibration fixed throughout.

## Conditional mutual information on the cuts

All four entropies in $I(A:C\mid B)=S(AB)+S(BC)-S(B)-S(ABC)$ come from the same fermion ground state. For three adjacent equal-time slabs of width three at $L=24$, $I=1.702616$ nats. The null-cut measurement uses two disjoint transverse extensions of one common cut. The two spinor components carrying flux across the sheet are sampled on every transverse pencil at $x=0,2,4$, with $t=x/c$ in the flat state. The first two layers form the common region. The terminal layer splits into the two extensions. [Gaussian reduced-state method](https://arxiv.org/abs/cond-mat/0212631) · [Continuum null-plane Markov property](https://arxiv.org/abs/1703.10656)

| Null-cut construction at $L=24$ | Conditional mutual information in nats |
|---|---:|
| Symmetric orthogonalization, two common layers | 0.0000975202 |
| Same events, orthogonalizing the common region first | 0.0000892814 |
| Symmetric orthogonalization, three common layers | 0.000109018 |
| Same samples and two common layers at equal time | 0.0000658487 |

The lattice operators at unequal times have a nontrivial anticommutator matrix, with eigenvalues 0.663–1.493 in the primary null cut. Each orthogonalization defines a valid finite set of canonical fermion modes. Their differing results quantify an ambiguity in assigning those modes to sharp null regions. In a follow-up check, the sampling times followed the optical null sheet of each weakly curved background. The defect was 0.0000974559, 0.0000975202 and 0.0000975957 at amplitudes −0.005, 0 and +0.005. The change over that curvature sweep is smaller than the change from the choice of cut algebra. The data establish a finite-regulator defect. Inferring a continuum violation of null Markov gluing, or making the defect the cause of the entropy response, would require further evidence.

## Coefficient from the entropy response

The observable is the entropy of the occupied fermions in a slab. The classical links carry no quantum entanglement in this approximation. A static source can hold each sinusoidal link configuration while the fermions occupy its negative-energy states. The spatial rods and slab area are fixed. Both faces are centered at maxima of the same lapse profile, so both have the same linear curvature. On the primary flat state, $S_0=296.698008$ nats and $\eta=S_0/(2L^2)=0.25755035$. Matching the local Wald entropy term on these planar faces gives

$$
\beta_{\rm ent}(\hat q,L)=
\frac{1}{4\hat q^2 S_0}\left.\frac{\partial S}{\partial\epsilon}\right|_{\epsilon=0}.
$$

At $L=24$ the measured entropy slope was 18.43584 nats per unit modulation. Doubling the centered amplitude changed β from 0.0579743 to 0.0579778. An independent derivative of the filled-band projector at zero amplitude gave 0.0579732. The uncertainty from wavelength and cutoff is much larger. At the same size, doubling the wavenumber gave 0.0536584. [Target Wald normalization](../QRT_nonequilibrium_beyond_einstein/03_nonmarkovian_fR_gravity_and_phase_diagram.md) · [Fixed-generalized-volume identity](https://arxiv.org/abs/1612.04374)

| Box length | Primary-mode β from entropy | Predicted mass | Dynamical gap from finite momenta |
|---:|---:|---:|---:|
| 16 | 0.055523 | 1.73256 | 1.52724 |
| 24 | 0.057974 | 1.69553 | 1.52665 |
| 32 | 0.059645 | 1.67162 | 1.52676 |
| 48 | 0.061874 | 1.64123 | — |
| 64 | 0.063399 | 1.62137 | — |

The last two rows are follow-up entropy-only calculations using the exact derivative at zero amplitude. The mass mismatch shrinks relative to the uniform-link gap as the probed wavelength grows. The five sizes do not determine a limiting β. The apparent coefficient also contains a contribution from the lattice Wilson term. An exact decomposition of the original axial hopping vertex gives 0.0374113 from its Wilson mass modulation and 0.0205619 from the symmetrically placed lapse term at $L=24$. Thus 64.5% of the entropy slope at this cutoff comes from the Wilson contribution. The comparison uses their measured sum throughout.

## Curvature response to an independent matter impulse

The experiment evolves the linearized occupied-state projector with the dynamical links. The driving term couples to fermion bond energy. A follow-up drive couples to the on-site Dirac scalar density and excites the same candidate mode. Neither input uses a gravitational field equation or the entropy coefficient. The output is the linear Ricci curvature of the specified lapse geometry, $\delta R_q=2\hat q^2\delta J_q/\bar J$. It vanishes at exactly zero momentum, so the mass measurement uses finite momenta. The homogeneous equilibrium is $\bar J=1.1577023$ and the low-energy fermion speed is $c=4\bar J=4.6308090$ at $L=24$.

| Axial mode | Lattice momentum $\hat q$ | Predicted frequency | Measured frequency | Link spectral weight within 1% of prediction |
|---:|---:|---:|---:|---:|
| 1 | 0.26105 | 7.94421 | 7.06997 | 0.00044% |
| 2 | 0.51764 | 8.20945 | 7.07367 | 0.00287% |
| 3 | 0.76537 | 8.61458 | 7.07639 | 0.01293% |

Frequencies in the table use the Hamiltonian clock. The measured lines have the largest link spectral weights at these momenta. They are also the strongest curvature lines under the independent scalar-density impulse at $L=24$. Fitting only these three measured frequencies to $(\omega/c)^2=a+b\hat q^2$ gives $\sqrt a=1.52665$ and $b=0.00795$. The β calibrated from entropy fixes both the intercept and the unit slope of the predicted curve, with no adjustable parameter. The finite-volume spectrum contains weak particle–hole lines near the predictions. The table gives their total link weight.

The microscopic equations explain the nearly flat branch. Uniform hopping rescales the entire free-fermion Hamiltonian, so its perturbation commutes with the filled projector. The uniform link oscillation consequently has $\omega^2=K/M$ exactly. The bare link Hamiltonian has only on-bond springs, and the measured matter-induced spatial dispersion is weak. A curvature-sensitive entropy and a gapped scalar response coexist here, while the dynamics independently sets the gap.

## Numerical checks and scope

- A direct diagonalization of the inhomogeneous $L=8$ Hamiltonian agreed with the transverse-momentum calculation to $1.5\times10^{-13}$ nats in slab entropy. Uniform rescaling of every link changed the $L=24$ entropy by less than $5\times10^{-13}$ nats.
- The second derivative of the static sea energy and the zero-frequency dynamical susceptibility agreed within $3.4\times10^{-8}$ per bond for the primary modulation. This checks the matter–link normalization in the two independent calculations.
- An independent real-time integration retained the full perturbed one-particle density matrix at the driven momentum and all four link orientations on $L=8$. Against the normal-mode solution, halving the step from 0.02 to 0.01 reduced the maximum curvature-trace error from $5.68\times10^{-6}$ to $3.54\times10^{-7}$, for a peak signal of 0.0770.

This tests the local entropy coefficient and linear scalar response in one semiclassical lattice model. The assigned lapse uses the infrared Dirac cone and fixed spatial rods. The entropy measurement uses planar cuts and includes finite-spacing contributions. A microscopic derivation of the Wald functional and the generalized volume of a causal diamond, a fully quantum link state and a continuum null-region algebra remain open.

Run the experiment from the workspace root with `python QRT_nonequilibrium_beyond_einstein/code/test_bcc_starobinsky.py` to regenerate the JSON and figure. The script uses NumPy, SciPy, threadpoolctl and Matplotlib.
