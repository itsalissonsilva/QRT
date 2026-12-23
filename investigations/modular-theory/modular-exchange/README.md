# Does the curved shared lapse generate relational equilibrium?

We returned to the original affine BCC clock, its occupied Wilson sea, and the detector statistic \(E_\epsilon=[I(X:Y)-I(M_X:M_Y)]/2\). Advancing the clock with its original law can change the curvature of a fixed-proper-volume ball while the matter modular expectation on a marked material ball has zero first derivative. With a positive independently calibrated information density, the relational equation fails on that tangent. Native recoil can give a real matter–relationship exchange in the finite-inertia extension. The calculated exchange also has a nonzero residual.

## The exact result in the shared-lapse sector

Here \(D\) denotes the matter in the central ball. The detectors \(X,Y\) include matter and relationship registers on opposite sides of its collar. For a purifier \(P\) of \(XY\), the correlation term is \(L=I(P:Y)+I(M_X:M_Y)\). Each regional generator \(K_i=-\log\sigma_i\) uses the reference state at the readout. The finite-regulator identity \(E_\epsilon=S(Y)-L/2\) gives \(\mathcal J_B-\mathcal L_B-\mathcal R_B=\delta\langle K_D\rangle+\eta_\epsilon\delta A\) by the first law on common supports. Comparing this with \(\delta\langle K_D\rangle-2\pi\eta_\epsilon\delta\mathcal C_{\rm spec}\) additionally uses the fixed-volume geometric identity. [Statistical derivation and conventions](../../statistical-mechanics/relative-information/variational/README.md)

Write the affine gain on a causal patch as \(J=A(t)+\mathbf b(t)\cdot\mathbf x>0\). The rods give \(h=J^{-2}\delta\), and the rest clocks give \(g=-dt^2+h\). In densitized material variables the conformal vacuum on each affine slice is the same homogeneous Dirac sea. On a materially fixed sphere of radius \(r_0\), with its center at the material origin, the conformal vacuum has weight \(f=(r_0^2-r^2)/(2r_0)\) and its proper modular lapse is \(w=f/J\). The geometric adjoint scalar-curvature equation gives this same lapse. This result is for a matter algebra and a vacuum on a diamond contained in the affine patch. [Original curved construction](../../emergent-geometry/common-state-sector/docs/affine_sector.md) · [Vacuum ball modular flow](https://arxiv.org/abs/1102.0440)

Let a dot denote a single physical tangent and use the article's sign convention. At fixed proper volume the three proposed terms have an independent check,
\[
 \mathcal B=\mathcal J_B-\mathcal L_B-\mathcal R_B
 =\dot{\langle K_D\rangle}+\eta_\epsilon\dot A,\qquad
 \mathcal R_B=\dot E_\epsilon-\eta_\epsilon\dot A .
\]
Here \(\mathcal L_B=\dot L/2\). Separating the terms requires a detector prescription even though their sum simplifies. On the fixed material matter algebra the conformal vacuum has \(\dot{\langle K_D\rangle}=0\). For the affine rods \(R^{(3)}=-6|\mathbf b|^2\), spatially constant. Thus any such native trajectory preserving the ball's proper volume to first order satisfies
\[
 \boxed{\mathcal B=6\eta_\epsilon\,\mathbf b\cdot\dot{\mathbf b}
             \int_D w\,dV .}
\]
The integral is positive. Within this class a nonzero \(\eta_\epsilon\) makes balance equivalent to stationarity of the sectional curvature. The original clock law admits trajectories with \(\mathbf b\cdot\dot{\mathbf b}\ne0\). Equal-time invariance of the densitized sea explains why there is no compensating matter entropy current. This argument requires neither a fit to the individual correlation terms nor a hypothesis about their signs.

For an explicit example use the original synchronized phase law with \(J=1+\sqrt2\,0.1(\kappa+x)\cos(\pi/4+t)\), choosing \(\kappa=0.07948114\) solely from \(\dot V=0\) for the unit material sphere. Then \(b=0.1,\dot b=-0.1,\dot R^{(3)}=+0.12\), and \(\mathcal B/\eta_\epsilon=\dot A=-0.04939139\) per unit clock time. Continuing the ball at exactly fixed volume requires zero first-order change of its material radius at this event. The bound on the amplitude clips the profile only outside \(|x+\kappa|<1.7677\). To check the diamond, set \(q=x+\kappa\) in the auxiliary flat embedding \(T=T_0+q\sinh\theta,\ X=X_0+q\cosh\theta\). At \(|t|\le1.5\), \(|\theta|\le0.213\) and \(|X_0|<0.161\). The lateral edges remain outside the material sphere's unit Minkowski diamond, and \(|T|>1\) on both end slices throughout the affine slab. This event can therefore use the curved shared-lapse vacuum. [Volume and phase calculation](../../gravitation/entropy-balance/docs/fixed_cut.md) · [Autonomous realization with finite rotor inertia](fixed_event/README.md)

## Measurements of all three terms

We evolved the half-filled Wilson sea from the original flat slice through 64 ticks of the physical BCC clock to phase \(\pi/3\). Its saved amplitudes and microscopic update were held fixed. The same three site masks survived the two adjacent ticks. We checked this by integrating geodesics in the metric reconstructed from the four finite-spacing port gains and selecting the sphere of fixed proper volume at each readout. The per-area information density, \(85.98587\), came from a separate flat measurement with the same collar. The pure sharp-clock records require identifying the exterior clock support across ticks. The numbers below are centered entropy rates in that identification. The central matter modular expectation can also be evaluated directly on its untransported, fixed algebra. [Evolved covariances](trajectory/history.json) · [Four-port geodesics, masks and areas](trajectory/four_ports.json)

| Torus period at spacing \(a=0.25\) | \(\mathcal J_B\) | \(\mathcal L_B\) | \(\mathcal R_B\) | \(\mathcal J_B-\mathcal L_B-\mathcal R_B\) |
|---|---:|---:|---:|---:|
| 24 | −0.0000134445 | −0.0000079992 | −0.16853883 | +0.16853338 |
| 32 | −0.0000015582 | −0.0000007864 | −0.16853883 | +0.16853806 |

These are rates in nats per phase radian, at the same clock and lattice spacing. Increasing the volume reduces the observed matter response while leaving the geometric residual resolved. On period 24 the instantaneous central matter commutator gives \(-0.0000054477\), compared with \(-0.0000054452\) from adjacent ticks. The resolved spanning pairs contribute constant information on these fixed masks. The proper area increases, leaving a positive balance residual. This finite-spacing measurement and the continuum marked-sphere formula use different choices of the central laboratory and different native gain trajectories. Their residuals can have opposite signs.

At twice the clock resolution the same period-24 test gives \(+0.16855596\) with the original entropy-per-pair normalization. The larger clock register has a larger Schmidt rank. Using its own independent flat calibration gives \(+0.17717738\). [Combined data at both clock resolutions](trajectory/native_balance.json)

For the original sharp clock we also followed a ball with a **fixed central laboratory** and fixed proper volume at phase \(\pi/3\), using the earlier gain \(1+0.12x\sin t\). Its boundary moves through material coordinates. The inner and outer detectors have proper gap 0.14. Flat planes with the same gap and a spherical average of orientations set \(\eta_\epsilon\) before curvature was varied. In the first two rows below the readout is conditioned on the registered mask, and the averaging includes the entropy changes when stations cross a detector boundary. The third uses a single fixed algebra between crossings at the marked-sphere event described above. It uses a finite-inertia, support-faithful preparation and its own flat calibration.

| Native trajectory and readout | \(\mathcal J_B\) | \(\mathcal L_B\) | \(\mathcal R_B\) | \(\mathcal B\) |
|---|---:|---:|---:|---:|
| Original affine clock, averaged moving ball, \(a=0.25\) | +0.77932 | +0.92591 | −0.32261 | +0.17602 |
| Same trajectory and gap, \(a=0.20\) | +1.21794 | +1.52240 | −0.52046 | +0.21600 |
| Marked sphere, advancing rotors, \(I=256,\ a=0.08\) | 0 | 0 | +11.39868 | −11.39868 |

The units are nats per unit clock time (the common phase advances by one radian per time unit). Different rows with different calibrations do not estimate one universal number. In the first row \(\dot E_\epsilon=-0.154249\), while \(\eta_\epsilon\dot A=+0.168360\). The change in which native bonds span the proper gap has the opposite sign to the area prediction. The residual reconstructed separately from the central matter slope and the lapse integral is \(+0.176018\pm0.000018\), where the uncertainty measures the numerical angular integration. A direct tick on a single fixed registration also fails to balance. In the marked-sphere test, measuring the rotor commutators and integrating the curvature response independently give \(\dot V=0\) and \(\dot A=-0.04943772\). The one-end probability currents can be nonzero even though their entropy derivatives vanish. [Sharp trajectory, registration protocol and finite ticks](trajectory/README.md) · [Fixed-algebra experiment](fixed_event/README.md)

## What the transformations actually conserve

The vacuum expectation of \(i[H,K_D+K_Y]\) on fixed masks can vanish for state-specific reasons. The sum is not an operator charge of the native evolution. For example, restricting the Wilson matter block of its commutator to two indices inside the central ball removes the exterior matter contribution. At spacing 0.30 this block has a positive eigenvalue 3.32095 using the ball logarithm evaluated directly from its restricted sea covariance. The fixed-algebra central modular current at the reference is zero within \(2\times10^{-15}\). The continuum check is the packet response \(2\pi(J\nabla f-f\nabla J)\cdot p\). It is generically nonzero inside a vacuum ball. Applying the reference ball's own modular group simply leaves its marginal invariant. That transformation alone cannot establish a transfer of entropy to the curvature-carrying bonds. [Operator and expectation tests](fixed_event/README.md)

An independent experiment changes an initial bond clock phase and propagates both preparations with the same microscopic update. At the turning point the two perturbed histories have identical instantaneous rod readings to first order. The sea retains a record of their earlier hopping. The highest tested finite lattice gives \((\mathcal J_B,\mathcal L_B,\mathcal R_B)=(-0.00350746,-0.00092343,0)\), and \(\mathcal B=-0.00258403\) nats per radian of initial phase variation. This is a derivative between physically initialized histories, distinct from advancing one history in time. The perturbed histories need not have the same vacuum modular symmetry as the reference. [Causal phase-history and modular response calculations](generators/README.md)

For a genuine matter-dependent torque we also evolved an entangled one-carrier preparation under the unchanged finite-inertia Hamiltonian. All rod rates and the area and volume rates vanish at the event. Direct reduction of the Hamiltonian tangent gives \((\mathcal J_B,\mathcal L_B,\mathcal R_B)=(+0.00148530,-0.00154212,-0.00079276)\), with residual \(+0.00382018\) nats per unit time. Reversing a physical phase reverses all three terms. Removing the rotor interaction eliminates the signal. The broad rotor state and one-carrier matter sector do not realize the conformal-vacuum lapse. [Native recoil and the seven reduced-state derivatives](recoil/README.md)

## Scope of the conclusion

The moving-mask terms contain detector-shape derivatives. A sharp clock can move a pure interior record to orthogonal support in one tick. A bare fixed-reference logarithm then has no finite expectation in the new state. The registered results use a conditional detector with a specified support identification. The separate finite-inertia preparation makes the literal fixed-algebra derivative well defined on invariant supports. At finite BCC spacing the smooth rod metric is an interpolation, and the exact curved shared lapse belongs to the conformal continuum sector.

In the sharp branch the geometry registers are independent nearest-neighbor pairs. At fixed positive proper gap, refinement eventually makes each link too short to span the gap. The flat area coefficient from these registers then vanishes. Balance obtained that way carries no nonzero gravitational coupling. Conversely the tests with a resolved bridge give nonzero residuals under genuine native dynamics. Thus this realization supplies a common geometric lapse without supplying the requested statistical exchange law. It leaves open whether a different collective phase can carry the matter response, nonzero proper-area information density, and compensating curvature on the same admissible histories.

## Reproduction

The archive includes the raw data, the present solvers, the earlier statistical balance package, and the native Hamiltonian and shared-lapse source files used here. From an extracted copy, with Python, NumPy, SciPy and threadpoolctl installed, run

~~~powershell
python -B investigations/modular-theory/modular-exchange/verify.py
~~~
