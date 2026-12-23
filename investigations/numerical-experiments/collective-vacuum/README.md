# A collective Lorentzian saddle with trace reversal and an inverse-frequency-squared response

**The collective scalar model passes the infrared tensor test. It fails the absolute area prediction with the finite-separation entropy used in the previous experiment.** The scalar loops generate a massless response with the required trace reversal, and a separate scalar probe detects the expected sign in every entry of the six-stress, six-screen matrix. The fixed-collar entropy predicts areas about 6.95 million times larger than the probe response. A regulated replica calculation gives a different density, which agrees with the collective pole coefficient in the infrared. Its interpretation as the available information of a physical relational vacuum remains open. [Numerical results](pulses.json) · [Independent vacuum calculations](entropy/README.md)

## What generates the optical geometry?

We tested the flat Lorentzian saddle of the large-\(N\) reparametrization-invariant scalar determinant model of Carone, Erlich and Vaman. The microscopic action fixes the scalar interactions without a propagating fundamental metric. It does assume general covariance. Its flat-vacuum condition fixes one constant at a critical value; this is a genuine tuning independent of the pulse data. Expanding its determinant already fixes the tensor contraction in the elementary interaction. Summing the scalar stress fluctuations generates the massless pole. This package tests its implications for normalizable pulses, optical area and entropy at finite frequency. The existence of the collective pole itself is an earlier result. [Original scalar model](https://arxiv.org/abs/1610.08521) · [Clock-free analysis](https://arxiv.org/abs/1911.13166) · [Pauli–Villars calculation](https://arxiv.org/html/2512.06132v1)

In the rest frame of a timelike transfer the spatial strain is

\[
h_{ij}(\omega)=\frac{(\mathrm{tr}\,T)\delta_{ij}-2T_{ij}}{M_{\rm P}^2\omega^2}
                 +O(\omega^0T).
\]

Here \(M_{\rm P}^2=1.45008\times10^8\,m^2\) comes from the vacuum stress susceptibility. A calculation in a basis of six spatial tensors obtains this result by directly inverting the scalar loop. Independent oscillator and heat-kernel calculations reproduce the finite-frequency corrections in the trace and traceless channels. The probe reads out changes of transverse spacing from its driven frequency components and its rest-clock response. Its calculation takes no entropy density as input. [Microscopic derivation and detector](pulse_method.md) · [Independent kernel checks](composite/README.md)

## Equal-energy pulses

The leading large-\(N\) calculation uses \(2^{20}\) minimal scalar species of mass \(2m\), a light source of mass \(m\), and a common regulator mass \(512m\). A tagged species from that same bath serves as the optical probe. We chose the bath mass so that every packet lies below its pair-production threshold. Each of the six rotated spatial stresses and three additional trace, shear and mixed sources prepares a pulse of total energy \(10^{-4}m\). Two phases preserve both that energy and the unweighted incident flux while changing the first affine moment. We integrated the whole transverse plane and repeated the readout at three probe momenta. The record contains 1,134 readouts, including symmetry-related orientations and phases. [Pulse solver](pulse_test.py)

For the pure \(xz\) shear at band center \(3.2m\), the screen normal is \((x+z)/\sqrt2\). The following are the interference contributions; the phase difference eliminates the common diagonal term in both states.

| Whole-wedge observable | Phase \(\pi/6\) | Phase \(5\pi/6\) |
|---|---:|---:|
| Unweighted incident flux in units of \(m\) | \(+3.09741\times10^{-4}\) | \(+3.09741\times10^{-4}\) |
| First affine moment | \(-1.66819\times10^{-4}\) | \(+1.66819\times10^{-4}\) |
| Tagged matter response \(c=-\delta\langle K\rangle\), nats | \(+1.04815\times10^{-3}\) | \(-1.04815\times10^{-3}\) |
| Optical area in units of \(m^{-2}\) | \(+1.15033\times10^{-12}\) | \(-1.15033\times10^{-12}\) |
| Area predicted by the **fixed-collar** \(\eta\), in units of \(m^{-2}\) | \(+7.99123\times10^{-6}\) | \(-7.99123\times10^{-6}\) |
| Area predicted by the **regulated cone** \(\eta\), in units of \(m^{-2}\) | \(+1.15041\times10^{-12}\) | \(-1.15041\times10^{-12}\) |

Rotating to the other tilted screen reverses the shear. The six preparations span the symmetric spatial stresses in each band. Reading six screen orientations gives a \(6\times6\) matrix of optical responses of rank six. The table gives the errors of the independently fixed **cone** prediction. The matrix column is \(100\|\eta_{\rm cone}d-c\|_F/\|c\|_F\) for all six input rotations and six screens. The two signed columns show \(100(\eta_{\rm cone}d/c-1)\) for individual controls.

| Band center \(\omega/m\) | Matching signs in the matrix | Matrix error | Pure trace | Pure shear |
|---:|---:|---:|---:|---:|
| 2.6 | 36/36 | 0.0263% | +0.0263% | −0.00383% |
| 3.2 | 36/36 | 0.0412% | +0.0414% | −0.00720% |
| 3.6 | 36/36 | 0.0547% | +0.0550% | −0.00943% |

![Shear area read by the probe and predicted by each vacuum prescription, with the signed trace and shear corrections at three pulse frequencies](pulse_response.png)

The increasing difference between the two channels follows from the bath kernel. Thus even the cone equality is an infrared result. The table gives computed deviations on this saddle. It does not bound finite-\(N\) or ultraviolet-completion corrections.

## Which entropy is predictive?

The primary test retains the previous prescription \(I(L:R)/(2A)\) at proper gap \(1/m\). We recomputed it in this model. The Gaussian large-\(N\) covariance gives \(\eta_{\rm collar}=131.163\,m^2\). Separately, replicating the regulated minimal-scalar vacuum determinant gives \(\eta_{\rm cone}=9.11112\times10^8\,m^2\). Both numbers were computed independently of the pulses. Neither was fitted or adjusted across frequency, orientation or source. The closely matching cone result does not change the verdict for the original collar protocol. [Entropy and stress calibration](entropy/README.md)

The scale dependence explains the split. At fixed physical separation, the continuum mutual information is finite and emphasizes correlations across that gap. In this model the induced inverse gravitational coupling instead samples a vacuum moment growing as \(N\Lambda^2\). The cone area coefficient samples the same moment in a separate calculation. The signed Pauli–Villars contributions have no demonstrated interpretation as recoverable quantum information in a positive microscopic Hilbert space. Changing how an operational collar is defined to reproduce that ultraviolet moment would be a different test.

## What remains conditional?

The flat critical saddle, its Lorentzian continuation, and the large-\(N\) expansion are assumptions of the calculation. The clock-and-ruler gauge of the original scalar formulation degenerates at criticality. The pulse calculation uses the corresponding gauge-fixed matter and detector observables. The massless mode, frequency dependence, and six-stress comparisons are model-specific predictions within those assumptions. We did not construct a stable microscopic ensemble that selects this saddle or compute the modular generator of its full gauge-invariant relational wedge. The latter could receive order-one contributions from the combined response of the bath. A positive microscopic entropy and a physically defined complete region are still needed for the proposed QRT identification. [Model assumptions and tuning](composite/README.md)

A separate matrix-model control illustrates why a massless collective mode alone is insufficient. On a straight Moyal brane the two optical coupling vertices cancel its frequency pole. A simultaneous rotation of the source and screen preserves the matter boost but changes the sign of the probe area. The control has a preferred axis and is distinct from the Lorentz-invariant scalar saddle used above. [Matrix control and audit of the earlier IKKT claim](matrix/README.md)

## Reproduction

From the workspace root run the following with NumPy, SciPy and Matplotlib installed.

~~~powershell
python investigations/numerical-experiments/collective-vacuum/verify.py
~~~

The verifier copies only source code into an empty temporary directory, rebuilds the scalar and matrix calculations, compares all four numerical records, and regenerates the figure. The archive includes the previously developed packet quadrature in its original sibling path. [Verification record](verification.json) · [Verification script](verify.py)
