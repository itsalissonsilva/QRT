# BCC gap after subtraction of the Dirac logarithm

**Removing the predicted logarithm leaves a nearly constant β along each fixed-mode sequence. Its mass prediction is about 14% high for both fixed springs.** At $L=1024$ the primary remainder is 0.05503736. The independently measured gap requires 0.07148133. Keeping more periods of the perturbation in the box moves the remainder slightly farther from the required value.

![The subtracted entropy coefficients approach nearly horizontal curves. Both measured gaps lie below the two entropy mass predictions.](QRT_BCC_Dirac_subtraction.png)

## Independent scale

The axial flat-band Hamiltonian in lattice coordinates is $H(k)=4J[\sin(ka)\alpha_x+r_W(1-\cos(ka))\gamma_m]$, where $\gamma_m$ is the Wilson mass matrix. Its Dirac velocity is $v_D=4Ja$, and the positive one-particle energy at the axial zone boundary is $8Jr_W$. Their ratio fixes a microscopic inverse length. The overall hopping $J$ cancels, so the same scale applies on every lattice and for either spring. Direct evaluation of the Bloch matrix with $J=1$ gives an edge energy of 4 and an axial cone slope of 4 in lattice units.

$$
\mu_W=\frac{2r_W}{a}=\frac1a,\qquad
A=\frac{1}{240\pi\eta_{256}}=0.005151221434\,a^2,\qquad
\beta_{\rm sub}=\beta_{\rm ent}-A\ln\!\left(\frac{\mu_W}{\hat q}\right).
$$

Here $r_W=0.5$, $\eta_{256}=0.2574712055/a^2$, and $\hat q=2\sin(\pi n/L)/a$. The coefficient is the previous planar-slab prediction for a single four-component Dirac cone. The logarithm uses the inverse angular wavenumber as its length. This prescription keeps the Wilson contribution and every finite contribution to the original entropy response. [Dirac logarithm and BCC normalization](QRT_BCC_long_wavelength.md) · [Conformal surface term](https://arxiv.org/abs/0802.3117) · [Free-field Dirac normalization](https://arxiv.org/abs/1112.1277)

## Convergence with increasing wavelength

| $L$ | Subtracted β, 2 periods | Subtracted β, 4 periods |
|---:|---:|---:|
| 128 | 0.05503940 | 0.05453772 |
| 256 | 0.05504029 | 0.05456868 |
| 384 | 0.05503909 | 0.05456957 |
| 512 | 0.05503838 | 0.05456875 |
| 768 | 0.05503768 | 0.05456740 |
| 1024 | 0.05503736 | 0.05456664 |

On the last doubling, the two raw coefficients rose by 0.00356944 and 0.00356805. After subtraction their changes were $-1.02\times10^{-6}$ and $-2.12\times10^{-6}$. A small fixed-mode dependence survives as the wavelength increases because the slab width in wavelength units stays at $n/2$. The gap comparison below uses the measured remainders themselves.

Using continuum $q$ in the logarithm changes the two largest-box remainders by $3.2\times10^{-8}$ and $1.3\times10^{-7}$. A second control subtracts the anomaly at the entropy level and divides by each slab's own flat density, equivalent here to using $A_L=1/(240\pi\eta_L)$. At 1024 this changes either remainder by less than $8\times10^{-8}$. The main calculation deliberately freezes the earlier normalization at $L=256$. Finite-size stabilization supports a plateau over the observed range. Even a very small difference between $A_{256}$ and the exact infinite-volume amplitude can leave an asymptotic logarithmic drift in that frozen prescription.

### Finite-box dependence at fixed wavelength

The additional measurements at $L=512,768$ make it possible to enlarge the box while holding the wavelength and the subtraction term fixed. Each column below is the same response measured with a different number of periods across the box.

| Wavelength $\lambda/a$ | 2 periods | 4 periods | 8 periods | 16 periods |
|---:|---:|---:|---:|---:|
| 24 | 0.05495563 | 0.05449051 | 0.05445567 | 0.05445361 |
| 32 | 0.05500551 | 0.05453772 | 0.05450235 | 0.05450017 |
| 48 | 0.05503333 | 0.05456348 | 0.05452773 | 0.05452546 |
| 64 | 0.05503940 | 0.05456868 | 0.05453281 | — |
| 96 | 0.05504090 | 0.05456957 | 0.05453360 | — |

At $\lambda=48a$, increasing the number of periods from 2 to 4 changes β by $-4.70\times10^{-4}$, from 4 to 8 by $-3.58\times10^{-5}$, and from 8 to 16 by $-2.27\times10^{-6}$. With 8 periods, increasing the wavelength from $64a$ to $96a$ changes β by only $7.91\times10^{-7}$. Together these comparisons place the long-wavelength, many-period remainder near **0.05453** at the tested resolution. The longest 8-period wave predicts a mass of **1.74820**. No shape correction or infinite-volume intercept was fitted.

## Comparison with the measured link gaps

Use the archived intercepts from axial pole modes 1–3 at $L=1024$, with on-link stiffness $K=10$ and inertia $M=0.2$. Entropy is measured on clamped links, so a given mode supplies one mass prediction for both springs.

| Fixed neighbor spring | Measured gap | Required β | Mass from 2 periods | Mass from 4 periods |
|---|---:|---:|---:|---:|
| Matter-speed calibration, $\kappa=1.0722196212$ | 1.5269614552 | 0.07148132611 | 1.74019 (+13.96%) | 1.74768 (+14.45%) |
| Static elastic calibration, $\kappa=0.7142857143$ | 1.5269614558 | 0.07148132605 | 1.74019 (+13.96%) | 1.74768 (+14.45%) |

For example, the primary entropy measurement gives $0.07770508-0.02266771=0.05503736$, a coefficient 23.00% below the required value. The mass prediction uses $1/\sqrt{6\beta_{\rm sub}}$ directly. The two gaps agree because a uniform link displacement leaves the neighbor springs unstretched. Comparing both springs checks two independent gradient calibrations against the same limiting gap. [Archived pole measurements](../QRT_nonequilibrium_beyond_einstein/data/bcc_long_wavelength_test.json)

The Dirac anomaly specifies how β changes with scale. Its finite part depends on the matching prescription. For example, doubling the subtraction momentum would lower every remainder by $A\ln2=0.00357055\,a^2$. At the independently specified Wilson scale and zero finite counterterm, the logarithm accounts for the scale dependence and the finite remainder fails the absolute scalaron mass test.

## Reproduction

The earlier study had already reported the gap. The Wilson-scale rule, zero finite counterterm, primary modes, direct convergence checks and additional 8- and 16-period runs were specified before evaluating the subtracted remainders. No parameter was estimated from the gap or from the entropy intercept.

Run `python QRT_nonequilibrium_beyond_einstein/code/test_bcc_dirac_subtraction.py` from the workspace root. It reads the original long-wavelength archive, recomputes the additional entropy modes at 512 and 768, and writes the figure and results. The JSON records the input archive hash, flat-band calibration, raw entropy coefficients, subtracted terms, wavelength controls and both spring comparisons. [Analysis driver](../QRT_nonequilibrium_beyond_einstein/code/test_bcc_dirac_subtraction.py) · [Numerical results](../QRT_nonequilibrium_beyond_einstein/data/bcc_dirac_subtraction_test.json)
