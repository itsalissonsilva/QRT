# Starobinsky test with springs between neighboring BCC links

**Neighboring links transmitted curvature. The entropy-derived β missed the gap by 11.0% on the primary box.** Calibrating the gradient stiffness against the flat fermion speed gave a measured dispersion slope of 1.0024 and a gap of 1.52730 in inverse lattice lengths. The entropy coefficient $\beta_{\rm ent}=0.0579743$ predicts a gap of 1.69553. A separate static calibration gave slope 0.6815 at essentially the same gap. All measured frequencies used independent matter and link response calculations. [Reproducible experiment](../QRT_nonequilibrium_beyond_einstein/code/test_bcc_neighbor_starobinsky.py) · [Poles, entropy measurements and detector traces](../QRT_nonequilibrium_beyond_einstein/data/bcc_neighbor_starobinsky_test.json)

![Measured frequencies rise with momentum after adding neighboring springs. A plane impulse produces a curvature response four planes away.](QRT_BCC_neighbor_Starobinsky_test.png)

## Fixed protocol

Two undirected links are neighbors when they meet at a BCC vertex. Add one spring energy $\kappa(J_e-J_{e'})^2/2$ for every unordered neighboring pair. Each link has fourteen neighbors. The original on-link stiffness $K=10$, inertia $M=0.2$, fermion Hamiltonian, half filling and boundary conditions are retained.

Fix both calibrations before computing entropy or dressed response. For the primary run, obtain the long-wavelength fermion speed $c_*$ from the flat, half-filled reference at $L=24$. The bare acoustic link stiffness is $4\kappa |q|^2$, so set $\kappa=M c_*^2/4$ once for all sizes. This assigns the same limiting speed to the two bare sectors. Use a separate static elastic control with $\kappa=K/14$: displacing one link among fixed neighbors costs as much in the neighboring springs as in its on-link spring. This control uses only $K$ and coordination. Neither choice uses β or a dressed pole.

Repeat the clamped entropy calibration on $L=16,24,32$, with mode 2 and amplitudes ±0.005 as the primary measurement. Repeat the amplitude and wavelength controls from the earlier test. Compare the measured curved-link response with $(\omega/c)^2=1/(6\beta_{\rm ent})+\hat q^2$, where $\hat q=2\sin(q/2)$. Select the dominant link pole as in the baseline and record its separate fermion-source residues. Fit the measured intercept and slope using axial modes 1–3 as descriptive measurements only. Check mode 4 against the parameter-free prediction. The uniform link oscillation and an explicit incidence-matrix real-time check are independent controls.

For a propagation check on $L=24$, give the links crossing one x plane a unit initial velocity. Recover the curvature at distances 4 and 6 from the impulse response, using all axial Fourier modes and the interval $0\le t\le3$. Include the zero-neighbor-coupling run as a baseline. Compute an additional long-wavelength control at $L=48$ and the entropy derivative at $L=64$.

## How the coupling is calibrated

Let $B$ be the unsigned incidence matrix of the original BCC lattice. If $\mathbf J$ is the vector of link strengths, the new potential is $\kappa\mathbf J^T(16I-B^TB)\mathbf J/2$. Each column of $B$ contains its two endpoints. Thus the diagonal of $16I-B^TB$ is 14 and an off-diagonal entry is −1 precisely for a pair meeting at one endpoint. In a midpoint Fourier basis the matrix is $16I-4vv^T$, where $v_a=\cos(q\cdot d_a/2)$ for the four bond vectors $d_a$. Its lowest eigenvalue is $8(1-\cos q_x\cos q_y\cos q_z)$. Along a lattice axis it is exactly $4\hat q^2$, and the common displacement of all four orientations is its eigenvector.

The flat Dirac cone gives $c_*=4.63080905$ in lattice coordinates per unit time. A small-momentum numerical derivative of its Bloch energy sets the primary stiffness to **1.07221962**. The independent static rule gives **0.71428571**. Both numbers are fixed across lattice sizes. The primary rule supplies a bare dispersion slope of 1, and the static rule gives 0.666175 at $L=24$. Interactions with the filled fermions determine the dressed slopes measured below.

Clamping a lapse profile changes the force required to hold it by $\kappa(16I-B^TB)\mathbf J$. The fermion Hamiltonian at that prescribed profile is identical in both calibrations. The new classical spring energy contributes no quantum cut entropy. The recomputed entropy coefficient and uniform null-cut defect therefore provide controlled comparisons with the earlier test. [Previous BCC test](QRT_BCC_Starobinsky_test.md) · [Original higher-curvature derivation](../QRT_nonequilibrium_beyond_einstein/03_nonmarkovian_fR_gravity_and_phase_diagram.md)

## Mass and dispersion

At $L=24$, the flat cut entropy was 296.69801 nats. The centered entropy slope was 18.43584 nats per unit fractional lapse modulation. Their ratio, with the fixed curvature normalization, gave $\beta_{\rm ent}=0.05797434$. Doubling the probe amplitude gave 0.05797780. The flat regulated null-cut conditional mutual information reproduced $9.7520\times10^{-5}$ nats.

| L = 24 | Gap in inverse lattice lengths | Slope of $(\omega/c)^2$ against $\hat q^2$ |
|---|---:|---:|
| Starobinsky prediction using entropy β | 1.69553 | 1 |
| Speed-matched neighbor springs | 1.52730 | 1.00240 |
| Static-cost neighbor springs | 1.52630 | 0.68149 |
| Zero neighbor coupling | 1.52665 | 0.00795 |

The target curve used β measured from mode 2 of the entropy experiment. Modes 1–3 of the independent dynamical experiment provide the descriptive intercept and slope above. Mode 4 was held out of those fits. Even with the correct primary slope, the fixed target overpredicts that fourth frequency by **7.40%**. Across all four modes, at most 0.181% of the total primary link spectral weight lies within 1% of the predicted frequency.

| Axial mode | Starobinsky frequency | Speed-matched frequency | Static-cost frequency |
|---:|---:|---:|---:|
| 1 | 7.94421 | 7.17373 | 7.13964 |
| 2 | 8.20945 | 7.47143 | 7.33741 |
| 3 | 8.61458 | 7.91193 | 7.65058 |
| 4, held out | 9.11556 | 8.48764 | 8.03084 |

The frequencies use the Hamiltonian clock. The candidate is selected by its link spectral weight, following the prior protocol. Fermion bond-energy and on-site scalar-density impulses both couple to it. At mode 4 the selected primary pole carries 24.8% of the link weight, indicating mixing with particle–hole excitations. The localized propagation test below uses the full spectrum.

## Propagation across the lattice

The curvature observable is the Ricci scalar of the assigned lapse metric at linear order, $\delta R_q=2\hat q^2\delta J_q/\bar J$. Following a unit velocity kick on one plane, its initial time derivative is confined to that plane and its immediate neighbors. The Fourier reconstruction reproduced this initial stencil to $2.4\times10^{-15}$ or better. In the primary run the largest curvature recorded four planes away during the three-unit observation window was **0.11752 at $t=2.45$**. Six planes away it was **0.09087 at $t=2.81$**. The zero-coupling peaks in the same window were 0.01180 and 0.00310. Matter also transmits a small signal in the original model. The springs increase the two remote peaks by factors of about 10 and 29. These are peak times in a finite window.

## Finite size and the origin of the gap

| Box length | β from entropy | Predicted gap | Speed-matched gap | Speed-matched slope | Static-cost slope |
|---:|---:|---:|---:|---:|---:|
| 16 | 0.055523 | 1.73256 | 1.52420 | 1.02193 | 0.69035 |
| 24 | 0.057974 | 1.69553 | 1.52730 | 1.00240 | 0.68149 |
| 32 | 0.059645 | 1.67162 | 1.52705 | 0.99553 | 0.67742 |
| 48 | 0.061874 | 1.64123 | 1.52688 | 1.00693 | 0.66727 |
| 64 | 0.063399 | 1.62137 | — | — | — |

The $L=48$ and $64$ entropy controls use the zero-amplitude projector derivative. The mass discrepancy narrows to 7.49% at $L=48$, the largest box with a finite-momentum response measurement. The observed drift in β leaves its infinite-volume value unresolved.

A uniform displacement stretches none of the neighboring springs. It also rescales the flat fermion Hamiltonian, whose filled-state projector commutes with that perturbation. The exact uniform link gap is therefore $\sqrt{K/M}/c=1.52696$ on the primary box. The uniform curvature residue vanishes, which is why the reported curvature gap is inferred independently from finite momenta. Matching the exact uniform gap would require $\beta=Mc^2/(6K)=0.0714813$ at $L=24$. This value is a diagnostic calculated after the run. The new interaction supplies a gradient stiffness but leaves the on-link restoring force as the mechanism setting the gap.

## Verification

The explicit real-space link incidence matrix reproduced the Fourier spring operator to $5.4\times10^{-15}$ or better on axial, face-diagonal and body-diagonal waves. On a smaller $L=8$ lattice, real-time integration evolved all four link orientations and the independently kicked fermion projector. For the primary coupling, halving the time step from 0.02 to 0.01 reduced the maximum curvature-trace discrepancy against the normal-mode solution from $8.86\times10^{-6}$ to $5.53\times10^{-7}$. The static-cost control gave $7.91\times10^{-6}$ and $4.94\times10^{-7}$. The dressed dispersion comparison is axial. The model has quantum fermions, classical links and fixed spatial rods.

From the workspace root run `python QRT_nonequilibrium_beyond_einstein/code/test_bcc_neighbor_starobinsky.py` to regenerate the results and figure. The code reuses the original entropy, matter-susceptibility and evolution routines.
