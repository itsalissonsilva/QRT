# Does a moving clock on the shift network measure the inferred proper time?

A coherent flavour clock can be carried by the same microscopic left- and right-moving rails used to measure the causal cone. In one controlled realization the clock rate approaches the proper-time prediction. A clock with the same rest frequency but a directly applied laboratory-tick phase reads a different duration. Neither result uses a fitted speed of light or a fitted clock frequency. [Numerical record](../results/moving_clock.json) · [Real-space evolution](../code/moving_clock.py)

## Preparation, operation and readout

The base QCA shifts the $R$ and $L$ modes oppositely by one port per tick. Its two flavours encode a qubit at fixed particle number. In a separate clock experiment on those same rails, before every shift turn on a homogeneous number-preserving $R/L$ rotation $C_j=e^{-i\theta_j\sigma_x}$, with independently programmed small angles $\theta_\pm=(m\pm\delta m/2)a$. Here $a=\delta t$, $m=0.8$, and the fastest unrotated excitation moves at one in the calibrated length and time units. Which local quadratic rotations the control system can realize is an apparatus assumption. The packet uses fresh one-particle preparations in the empty controlled channel, separately from the state used for modular reconstruction. The massive probe evolution is a repeated control schedule. Its ground state and regional modular group have not been identified with those of the massless reference. [Physical ports, flavours and routing controls](../../WP14_emergent_causal_diamonds_and_gravitational_equilibrium/WP14A_operational_causal_intervals.md)

Prepare the two flavours coherently with the same Gaussian momentum distribution. For each momentum, project a common spinor onto the corresponding positive-frequency band of each flavour. Relative phases are fixed by that preparation. Initially restrict both wave packets to the same even checkerboard sites. Odd ticks put both on the odd checkerboard, and even ticks return them to the even checkerboard. Restriction aliases $q$ and $q+\pi$; their update matrices differ only by a minus sign, so the two-tick dynamics on a single checkerboard have the same folded band used in the preparation. We evolve the actual onsite rotation and spatial shifts in real space. The elapsed physical time is 20 and the periodic spatial box has side 512.

Measure the velocity from the difference of the flavour-averaged position centroids at the two endpoints of the run. Independently measure the summed local flavour coherence $Z=\sum_{x\in A}\psi_-^\dagger(x)\psi_+(x)$ using a measuring window $A$ centred on the observed packet and extending three initial position standard deviations on each side. Flavour mixing and number measurements give its two quadratures. Summing local readouts on repeated preparations permits this spatially extended readout. Both flavours travel in the same packet over the observed interval with high overlap. Their group velocities differ slightly for nonzero splitting. Read the accumulated Ramsey phase from $-\arg[Z(T)Z(0)^*]$; all programmed splittings have $\delta m T<\pi$. Calibrate the rest frequency separately using the uniform positive-band checkerboard preparation at zero folded momentum and the same control angles. Its exact per-tick eigenphases are $\theta_\pm$, so its relative phase per physical time is $\delta m$.

## Why a proper-time law follows for this clock

At momentum $q=ap$ the one-tick matrix is

$$
U(q,\theta)=\operatorname{diag}(e^{-iq},e^{iq})e^{-i\theta\sigma_x},\qquad
\cos\omega=\cos q\cos\theta .
$$

A narrow positive-band packet has $v=\partial_q\omega=\sin q\cos\theta/\sin\omega$. A weak mass splitting at fixed momentum gives a moving-to-rest beat-frequency ratio $\partial_\theta\omega=\cos q\sin\theta/\sin\omega$. These derivatives are calculated directly from the unitary. Eliminating the unmeasured band angle gives the exact differential-clock identity

$$
\frac{\partial\omega}{\partial\theta}=\cos q\,\sqrt{1-v^2}
$$

on the positive-energy branch with $\sin\theta>0$. In ordinary units $v$ here is the measured speed divided by the free shift speed $c=a/\delta t$. The cosine predicts a failure of the continuum proper-time law at finite spacing. At fixed physical $p,m$ with $a\to0$, the physical eigenfrequency $\omega/a\to E=\sqrt{p^2+m^2}$, $v\to p/E$ and $\partial_m E=m/E$. A narrow packet and vanishing mass split consequently give $\delta\omega_{\rm lab}/\delta\omega_{\rm rest}=\sqrt{1-v^2/c^2}$. Equal laboratory momenta for the two flavours ensure the spatial plane-wave phases cancel in the Ramsey readout. The localized calculation retains the actual packet width, finite splitting, readout aperture and finite observation time. At fixed finite width/splitting a small residual is expected even after the lattice dispersion converges.

## Numerical comparison

The main sweep uses both signs of each of three nonzero momenta, the zero-momentum packet, momentum width 0.035, splitting 0.032, and spacings $1/2,1/4,1/8,1/16$. At $a=1/16$:

| Central momentum magnitude | Measured speed magnitude | Measured moving/rest rate | Endpoint-metric prediction |
|---:|---:|---:|---:|
| 0 | 0 | 0.999020 | 1 |
| 0.3 | 0.35018 | 0.935738 | 0.936683 |
| 0.8 | 0.70619 | 0.706802 | 0.708020 |
| 1.5 | 0.88177 | 0.469481 | 0.471688 |

The stationary packet has finite momentum spread; the independent uniform rest reference is monochromatic. Reversing momentum preserves the measured rate and reverses the measured centroid velocity to within $5\times10^{-8}$. At the fastest central momentum the fractional discrepancies across the four spacings are −26.84%, −6.97%, −1.78% and −0.468%. A further narrow-packet sweep at $p=1.5$, width 0.022, splitting 0.016 and $a=1/16,1/32,1/64$ gives −0.449%, −0.120% and **−0.0377%**, respectively. Narrowing the momentum distribution does not insert the proper-time factor into the evolution.

At $a=1/8$, $p=0.8$, doubling the main width changes the fractional discrepancy from −0.546% to −0.686%; narrowing it to 0.022 gives −0.518%. Halving or doubling the main splitting at fixed width gives −0.5461% or −0.5463%. In the main runs and these bandwidth/splitting controls the minimum visibility $2|Z|/(P_-+P_+)$ was 0.99960, at least 99.69% of the packet remained in the moving aperture, and reading the entire packet instead changed the rate ratio by less than $3\times10^{-5}$. All results are numerical quantum expectations.

## A counter on the same rails that reads the laboratory tick

Keep both $R/L$ rotation angles equal to $ma$ and apply the relative internal phase $\delta m\,a$ directly to the two flavours after each laboratory tick. This is another allowed number-preserving control with the same rest beat frequency. Its two motional wavefunctions agree up to the programmed phase. At measured speed 0.706157 the rate ratio is **1.000000**, while $\sqrt{1-v^2/c^2}=0.708055$. This clock counts externally applied ticks while travelling. Comparing the two protocols establishes a material realization of proper time for one infrared probe and resolves a physical limitation on universal clock claims for the externally controlled architecture.
