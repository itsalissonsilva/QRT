# Equal-energy pulses, modular energy and optical area in one interacting Lorentzian vacuum

**A shear-producing matter pulse changes the optical aperture in this vacuum. The independently calibrated entropy density predicts the opposite sign.** Six rotations of the preparation span all six independent spatial stresses. The six optical readouts also have full rank in each of three frequency bands. The failure persists when the probe moves at \(0.981c\), when the affine moment is reversed at fixed energy and when both the sign and magnitude of a hypothetical common coefficient are left open. [Combined numerical results](results.json) · [Derivation](method.md)

## Equal energy, different affine moments

In a \(3+1\)-dimensional Lorentz-invariant scalar field theory, a pulse of a light field changes the propagation of a second field by exchange of a massive mediator. Each pulse is a normalizable vacuum–pair superposition. The total excitation energy is \(10^{-4}m\), where \(m\) is the light pole mass. Changing the relative phase from \(\pi/6\) to \(5\pi/6\) preserves that energy and the unweighted half-horizon flux. It reverses the interference contribution to the first affine moment. Integration of the whole transverse plane keeps the modular measurement on an ordinary Rindler wedge. The following values are for a pure \(xz\) shear in the \(3.2m\) band and the screen with normal \((x+z)/\sqrt{2}\). The probe momentum is \(0.55\) times its rest mass. [Packet construction](pulses/README.md) · [Probe measurement](optics/README.md)

| Calculated observable | \(\varphi=\pi/6\) | \(\varphi=5\pi/6\) |
|---|---:|---:|
| Total energy above the vacuum | \(10^{-4}m\) | \(10^{-4}m\) |
| Unweighted incident flux, interference part | \(+3.09741\times10^{-4}m\) | \(+3.09741\times10^{-4}m\) |
| First affine moment, interference part | \(-1.66819\times10^{-4}\) | \(+1.66819\times10^{-4}\) |
| \(c=-\delta\langle K\rangle\), nats | \(+1.04815\times10^{-3}\) | \(-1.04815\times10^{-3}\) |
| Area predicted by \(c/\eta\), \(m^{-2}\) | \(+1.46945\) | \(-1.46945\) |
| Area reconstructed from probe frequency shifts, \(m^{-2}\) | \(-1.25120\times10^{-14}\) | \(+1.25120\times10^{-14}\) |

The energy row is the total mean in each prepared state. The modular and area rows isolate the change of sign between the preparations. Phase-independent excited-state terms cancel in their difference. An independent integration of the spacelike energy density reproduces the wedge modular response. The phase-resolved flux on a central ray also agrees with direct integration in null time. [Spacelike boost check](calibration/boost.json) · [Time-domain and finite-aperture checks](pulses/packets.json)

## Six stress components and a single vacuum coefficient

We fixed \(\eta^{(0)}=0.00071330\,m^2\) using the vacuum mutual information between two half-spaces separated by one light Compton wavelength, divided by twice their area. Both the collar width and this definition of entropy were fixed before the pulse comparison. The leading coefficient suffices for the product \(\eta\,\delta A\) at the first nonzero order in the interaction. An infinite-resolution gravitational entropy density would require a further identification. [Vacuum calibration and convergence](calibration/README.md)

The six input rotations and six screen orientations give a \(6\times6\) response matrix. In each band all 36 entries have the opposite sign to their positive-\(\eta\) predictions, and the measured matrix has six nonzero singular values. We also ran a pure trace, a pure shear and a mixed source. The pure shear changes sign on rotating the screen from \((x+z)/\sqrt2\) to \((x-z)/\sqrt2\), as the independent probe detects. The complete record covers nine preparations, seven screens, two phases, three frequency bands and four probe momenta. These 1,512 entries share the same vacuum and include symmetry-related readouts. [Finite-mediator optical record](optics/packet_spectroscopy.json)

A common coefficient of either sign would require the ratio in the last column below to equal one. The entries use the phase-dependent \(c\) and the finite-mediator area \(d\). These ratios are diagnostics evaluated after the predictions were made.

| Band center \(\omega/m\) | Predicted shear area \(m^2\delta A\) | Probe shear area \(m^2\delta A\) | \((c/d)_{\rm trace}/(c/d)_{\rm shear}\) |
|---:|---:|---:|---:|
| 2.6 | \(+1.02519\) | \(-5.713\times10^{-15}\) | 3.087 |
| 3.2 | \(+1.46945\) | \(-1.251\times10^{-14}\) | 1.954 |
| 3.6 | \(+1.61518\) | \(-1.740\times10^{-14}\) | 1.667 |

![Predicted and measured shear areas for both phases, and trace-to-shear consistency at all three frequencies](pulse_areas.png)

The first two panels use different vertical units. On the \(3.2m\) shear pulse the finite-mediator probe at \(0.981c\) gives \(-1.25120\times10^{-14}m^{-2}\). Reading the raw phase of the same probe gives \(-1.25124\times10^{-14}m^{-2}\). The frequency shifts are local interferometric signals during passage of the pulse. They measure the probe mass shell and transverse spacing. Integrating neighboring ray trajectories provides an additional check on the aperture in the effective metric. [Optics and detector protocol](optics/README.md) · [Tagged-ray calculation](comparison.json)

## Interpretation for QRT

At rest-frame frequency \(\omega\), the wedge measurement requires a spatial strain proportional to \(\big[(\mathrm{tr}\,T)\mathbf1-2T\big]/\omega^2\) if the same \(\eta\) is to work for every oriented screen. The microscopic interaction transfers shear into the detector with the opposite sign, and the ratio of its trace and traceless responses varies with frequency. Altering the entropy collar can rescale the prediction, but cannot make those two responses proportional. This gives a test of the proposed statistical phase which remains meaningful even when the absolute gravitational entropy density is unsettled. [Tensor derivation](method.md)

The result is a perturbative calculation in one weakly coupled continuum theory. Its strongest conclusion is the failure of a common coefficient for this vacuum and this detector. The comparison uses the first variation of the vacuum boost and the first nonzero optical interaction. It leaves the full interacting entropy, a direct optimization of exterior completion, universality across different physical probes, and the existence of a gravitational relational phase open. The calculation imports neither gravitational field equations nor a spin-two propagator. [Vacuum wedge theorem](https://escholarship.org/uc/item/2z26t9cd)

## Reproduction

With Python, NumPy, SciPy and Matplotlib installed, run the verifier from the workspace root.

~~~powershell
python investigations/numerical-experiments/interacting-vacuum/verify.py
~~~

It copies the Python sources into an empty temporary directory, regenerates the numerical records, checks them against the archived values and regenerates the figure. [Verification record](verification.json) · [Verification script](verify.py)
