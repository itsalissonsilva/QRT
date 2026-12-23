# Long-wavelength convergence of the BCC entropy coefficient

**The entropy-derived coefficient passes through the value required by the link gap and continues to grow.** At $L=1024$ the primary entropy result is 0.07770508, 8.71% above the gap-required 0.07148133. It predicts a mass of 1.46453 against a measured 1.52696 for both fixed springs. The primary mode crosses the target between 256 and 384 lattice spacings, and the shorter-wavelength control crosses between 512 and 768. The observed growth agrees with the independently normalized logarithmic entanglement of a massless Dirac field. [Previous neighbor-spring experiment](QRT_BCC_neighbor_Starobinsky_test.md)

![The entropy coefficients for two wavelengths rise through the coefficient inferred from the gap. Their increases per doubling approach the Dirac prediction.](QRT_BCC_long_wavelength.png)

## Gap and dispersion at fixed springs

The model has on-link stiffness $K=10$ and inertia $M=0.2$. The primary neighbor spring, $\kappa=1.072219621216242$, was calibrated from the matter speed on the original flat $L=24$ box. The second, $\kappa=0.7142857142857143$, was set by the energy of a static displacement of one link with 14 neighbors. The clamped fermion entropy is common to both experiments. The propagation measurement uses the dynamical links in each experiment.

For each size and spring, select the pole carrying the most link spectral weight at axial modes 1, 2 and 3. Measure the intercept and slope of $(\omega/c)^2=m^2+b\hat q^2$ using those three frequencies, with $c$ measured from the flat fermion cone. Here the gap refers specifically to this curvature-carrying link excitation. The fermion sector has gapless excitations of its own. The measured link gap yields $\beta_{\rm gap}=1/(6m^2)$ in squared lattice lengths, independently of entropy.

| Neighbor spring | Measured gap at 1024 | Required β | Measured slope $b$ |
|---|---:|---:|---:|
| Matter-speed calibration | 1.5269614552 | 0.07148132611 | 1.0000002 |
| Static elastic calibration | 1.5269614558 | 0.07148132605 | 0.6661538 |

Both intercepts also agree with the independent uniform-mode result $m_0=\sqrt{K/M}/c=1.5269614552$. At $L=1024$, $c=4.6308096304$ in lattice units. A uniform rescaling of the occupied-band Hamiltonian leaves its projector invariant, and a uniform link displacement stretches no neighbor spring. This accounts for the common gap. The two bare gradient slopes $4\kappa/(Mc^2)$ are 0.99999975 and 0.66617465, respectively.

## Entropy response in the long-wavelength limit

At fixed spacing $a=1$, take $q=2\pi n/L$ to zero with $n=2$ or $4$ and $\hat q=2\sin(q/2)$. For a sinusoidal lapse of amplitude $\epsilon$, both faces of the half-torus slab see the same curvature. Compute the static derivative of the occupied fermion projector at zero source and use the original Wald normalization,

$$
\beta_{\rm ent}=\frac{\partial_\epsilon S}{4\hat q^2 S_0},\qquad
\eta_L=\frac{S_0}{2L^2},\qquad m_{\rm ent}=\frac{1}{\sqrt{6\beta_{\rm ent}}}.
$$

| Linear size $L$ | Entropy β, mode 2 | Entropy β, mode 4 | Predicted mass, mode 2 |
|---:|---:|---:|---:|
| 64 | 0.06339925 | 0.05918739 | 1.62137 |
| 128 | 0.06699748 | 0.06293146 | 1.57723 |
| 256 | 0.07056738 | 0.06652677 | 1.53682 |
| 384 | 0.07265453 | 0.06861515 | 1.51458 |
| 512 | 0.07413563 | 0.07009584 | 1.49938 |
| 768 | 0.07622350 | 0.07218284 | 1.47870 |
| 1024 | 0.07770508 | 0.07366389 | 1.46453 |

By $L=1024$, mode 2 underpredicts the gap by 4.09% and mode 4 underpredicts it by 1.49% ($m_{\rm ent}=1.50417$). The original midpoint vertex can be split exactly into a symmetrized lapse term and a Wilson mass term. For mode 2 the Wilson term rises by only 0.00000282 on the last doubling, reaching 0.03801947. The symmetrized term supplies 99.92% of the total increase. The flat entropy density is already stable at $\eta_{1024}=0.25747034$.

## Why the entropy grows

A massless Dirac field in four spacetime dimensions has a universal logarithmic entanglement term. On a planar surface with vanishing extrinsic curvature the relevant density is $[c_D/(2\pi)] C_{abab}\ln(\ell/a)$, with both normal directions summed and $c_D=1/20$ for one four-component Dirac field. At fixed mode number $\ell$ scales with $L$. For this lapse perturbation the Euclidean metric is $(N(x)^2\,d\tau^2+dx^2)+dy^2+dz^2$. The curvature lies entirely in the normal plane. Consequently $R_{abab}=R_{aa}=R$, the normal Weyl contraction is $C_{abab}=R/3$, and the intrinsically flat faces have zero Euler density. [Solodukhin, Eqs. 2.9 and 5.1](https://arxiv.org/pdf/0802.3117#page=4) · [Huerta, free Dirac normalization](https://arxiv.org/abs/1112.1277)

Matching this term to the measured entropy response $2\eta\beta R$ predicts

$$
\frac{d\beta}{d\ln L}=\frac{1}{240\pi\eta},\qquad
\beta(2L)-\beta(L)=\frac{\ln 2}{240\pi\eta}=0.00357055.
$$

The numerical prediction uses $\eta_{256}=0.2574712055$. It uses neither a measured gap nor an entropy slope. On this geometry the normal Weyl term and a local Wald term proportional to $R$ have the same linear curvature dependence. The measured logarithm is consistent with entanglement of the gapless matter cone. Interpreting the entire raw response as a constant local $R^2$ coefficient would assign a different scalaron mass to each wavelength. The comparison tests that raw identification at fixed cutoff. An independently defined renormalized gravitational coupling would be a different observable.

| Held-out doubling | Measured $\Delta\beta$, mode 2 | Measured $\Delta\beta$, mode 4 | Dirac prediction |
|---|---:|---:|---:|
| $384\to768$ | 0.00356897 | 0.00356770 | 0.00357055 |
| $512\to1024$ | 0.00356944 | 0.00356805 | 0.00357055 |

All four increments agree with the prediction to within 0.081%. As a separate check, extrapolate the primary entropy series from $L=192,256,384,512$ using two parameters per candidate size dependence. At 1024 a constant plus $\ln L$ misses the measured β by $1.32\times10^{-6}$, a constant plus $1/L$ by 0.00235, and a constant plus $1/L^2$ by 0.00355. Two earlier four-size windows give the same ordering. Only entropy data enter these descriptive extrapolations. If the massless Dirac scaling persists in the infrared, the raw mass prediction decreases as $1/\sqrt{\ln L}$ while the uniform link gap stays finite.

### Wavelength and box size

A supplementary calculation puts more periods of the same perturbation in the box. At wavelength $16a$, the estimates with 4, 8 and 16 periods are 0.05918739, 0.05915367 and 0.05915197. The last box doubling changes β by $1.7\times10^{-6}$. Keeping 8 periods and doubling the wavelength from $16a$ to $32a$ raises β by 0.00374242. This directly distinguishes a finite-box correction at fixed wavelength from the measured growth as the wavelength itself increases. It also explains why the two primary curves have slightly different offsets. The numerical limit tested here takes the spacing as fixed throughout.

## Numerical method

The lattice has $L^3/4$ BCC sites, reaching 268,435,456 sites at $L=1024$. Transverse translations, reflections and axis exchange reduce the occupied-band calculation to weighted one-dimensional sectors. In each sector the cross-slab block $T=P_{A\bar A}$ of the pure sea projector satisfies $TT^\dagger=P_A(1-P_A)$. Its singular values give the slab entropy and its first derivative. The computation retains both spin blocks and both slab faces. Long-ranged sectors use the full half torus. Short-ranged sectors use boundary layers selected from both the projector and its curvature-normalized derivative kernels with a threshold of $2\times10^{-12}$. A reduced singular-value calculation is accepted only after a direct residual check.

For dynamics the scalar link resolvent reduces to an arrowhead secular equation over the matter transition poles. Positivity and the unit sum of link residues bound the largest possible weight of an unvisited pole. At 768 and 1024, the nearby matter poles are retained individually and a Taylor expansion of order 18 evaluates the distant part. Its per-pole numerical bound and the remaining link weight are recorded in the data. The full momentum grid, including every transverse sector with its multiplicity, enters both observables.

The original four-spinor slab derivative and the new calculation agree in β to $4\times10^{-14}$ for both modes at $L=24$. The two spring spectra agree with the archived dense calculations within $7.2\times10^{-13}$ in frequency at $L=24,48$. The full-cut entropy calculation at $L=96$ and the direct all-pole comparison at $L=384$ provide controls for the large-lattice reductions. These are deterministic sums, so the reported precision checks concern numerical approximations and finite size.

## Comparison specified before the large-lattice run

Use the previous run's archived spring constants, on-link stiffness and inertia throughout. At each linear size compare the entropy derivative for axial mode 2 and the check at mode 4, at fixed lattice spacing and half-torus cut. Recompute the strongest link pole at modes 1–3 for both springs wherever using direct pole extraction. Infer its zero-momentum intercept from those three measured finite-momentum frequencies, independently of entropy. Compare with the exact uniform-link gap as a check. The reference coefficient is $1/(6m^2)$ in inverse-gap units squared.

Start with lattice sizes 64, 96, 128, 192, 256, 384 and 512. Check the implementation against earlier dense results. Compare successive doublings and common physical momenta between sizes as well as fixed-mode sequences. Test a constant plus inverse size, a constant plus inverse size squared, and a logarithm plus constant by predicting larger sizes from smaller sizes. These describe the size dependence only. No measured response or required β is used to choose the Hamiltonian, normalize the entropy, or shift either curve.

After inspecting sizes through 384, reserve 768 and 1024 as additional holdouts. The four-dimensional Dirac conformal-anomaly interpretation predicts an increment of **0.00357055 per doubling** for either fixed mode, using the independently measured flat entropy density at 256. This quantitative check was specified before the holdout entropy values were available.

## Reproduction

From the repository root, run `python QRT_nonequilibrium_beyond_einstein/code/test_bcc_long_wavelength.py`. The driver reads the archived calibration and regenerates the joint results and figure. Use `--part entropy` or `--part dynamics` and `--sizes` to run a subset. [Simulation and analysis](../QRT_nonequilibrium_beyond_einstein/code/test_bcc_long_wavelength.py) · [Size-resolved measurements and checks](../QRT_nonequilibrium_beyond_einstein/data/bcc_long_wavelength_test.json)
