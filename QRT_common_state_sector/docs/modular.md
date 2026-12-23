# The modular field in two geometric state sectors

A synchronized controller can change the rod and signal scale while leaving the comoving massless Fermi sea exactly invariant. A ball chosen by a fixed proper radius then samples different subsets of this sea. The continuum conformal vacuum predicts its modular flow without a new parameter. A direct BCC calculation recovers the direction of the homogeneous response on common probes. The smaller change induced by an affine spatial gradient is poorly resolved at the four tested lattice spacings.

## Homogeneous evolution

Let \(J(t)>0\) be the synchronous port gain, \(a(t)=1/J(t)\), and \(d\eta=J(t)\,dt\). The metric measured by the synchronous rods and the rest clock is \(ds^2=a(\eta)^2(-d\eta^2+d\mathbf x^2)\). On a sharp history \(H_0\) is the homogeneous massless Wilson–Dirac Hamiltonian and \(H(t)=J(t)H_0\). Every negative-energy mode remains occupied since the evolution is \(\exp[-iH_0(\eta-\eta_i)]\). This identity holds at finite lattice spacing. Its infrared vacuum on the spatially infinite patch is the conformal Dirac vacuum after the spinor rescaling \(\psi_{\rm flat}=a^{3/2}\psi_{\rm phys}\). Each statement here uses the matter field algebra conditioned on the controller sector. Including the record, a mixture of sectors or a massive occupied field would require its own regional modular calculation.

Fix a round rod ball of proper radius \(\ell\) at \(t_0\), and write \(\chi=\ell/a(t_0)\), \(u=\eta-\eta(t_0)\). Under conformal transport, the field-algebra modular vector divided by \(2\pi\) is

\[
\zeta=\frac{\chi^2-u^2-|\mathbf x|^2}{2\chi}\partial_\eta
       -\frac{u}{\chi}x^i\partial_i .
\]

Its orbits lie in the causal diamond \(|u|+|\mathbf x|<\chi\). Orientation depends on the sign convention for modular time. The local primary field also transforms by its conformal weight and spin representation. The vector is conformal Killing and can change proper intervals along its flow. At \(u=0\) its positive proper-time weight is

\[
w_{\rm phys}=\frac{\ell^2-a(t_0)^2|\mathbf x|^2}{2\ell}.
\]

Throughout the central spatial slice, \(\operatorname{Hess}_h w=-h/\ell\), \(\Delta_h w=-3/\ell\), and \(\mathrm{Ric}_h=0\). Thus \((DR_h)^*w=2h/\ell\), including the unit negative outward boundary slope. The slice can have nonzero extrinsic curvature. The calculation concerns the intrinsic adjoint scalar-curvature equation on that slice. Stress-tensor renormalization can add a background scalar to the generator, which drops out of the modular automorphism. These formulas assume an infinite-space conformal vacuum or an equivalent diamond restriction whose causal closure fits the conformal patch. [Vacuum diamond and stress weight](https://arxiv.org/abs/1102.0440)

Fixing the *comoving* radius instead makes the field restriction independent of \(J\). Along that family \(w_{\rm phys}\) scales as \(1/J\) and the physical native-energy generator scales as \(J\). The operator \(\pi\{w_{\rm phys},H_B\}\) is identical on the same comoving sites at every sharp clock setting, up to \(3.6\times10^{-15}\) in the stored calculations. Equal-time modular data alone cannot measure this scale factor. Nonzero changes for proper-radius balls reflect which algebras the rod service selects.

## BCC test at fixed proper radius

Take \(\ell=1.03\), comoving box length 8, and grid spacing \(8/P\). The three sharp phase gains \(J=0.75,1,1.25\) are extrema or a midpoint of \(1+\tfrac14\cos\phi\). The spin-averaged one-hop probability divided by squared pulse duration has the zero-duration value \(\operatorname{tr}(T^\dagger T)/4\) for native bond \(T\). The existing inverse-amplitude meter acts on the four recovered port gains. Its Cartesian Gram selects the sites of each ball. All state and geometric calculations use this selection. [Port protocol](../../QRT_curved_lorentzian_test/docs/curved_rods.md)

We computed the actual restriction of the filled negative Wilson band by Fourier transformation on the connected equal-parity BCC component, with antiperiodic longitudinal and periodic transverse boundary conditions. For each list of sites \(k_B=\log[(1-C_B)/C_B]\). Independently, the rod-derived \(w_{\rm phys}\) fixes \(k_w=\pi\{w_{\rm phys},H_B\}\) from native onsite and bond matrices. Sixteen orthonormal probes comprise four spin components of a compact radial envelope and its three first spatial moments. Their support and normalization in comoving coordinates are **identical** across the three balls at a given resolution. This allows taking differences of the \(16\times16\) probe matrices even though the two full regional algebras have different sizes. The result gives no difference of density matrices, relative entropy or first-law derivative on a fixed algebra.

The first three error columns give \(\|Q^\dagger(k_B-k_w)Q\|_F/\|Q^\dagger k_BQ\|_F\) at the indicated \(J\). The last two columns compare the signed changes \(0.75\to1.25\) on the same probes. Their error denominator is the measured response norm.

| \(P\) | \(J=0.75\) | \(J=1\) | \(J=1.25\) | Response cosine | Response error |
|---:|---:|---:|---:|---:|---:|
| 24 | 22.64% | 21.06% | 14.09% | 0.9971 | 8.66% |
| 32 | 19.84% | 8.10% | 7.17% | 0.9979 | 19.81% |
| 40 | 10.99% | 6.43% | 7.50% | 0.9986 | 6.37% |
| 48 | 4.70% | 7.07% | 9.83% | 0.9992 | 15.55% |

For \(P=48\) the three balls contain 113, 259 and 531 stations. Their matter entropies in nats are 70.455, 123.967 and 195.564. These are cutoff-dependent entropies of differently sized regions. The signed change of the modular matrix has norm 23.808 versus the prediction 20.204. Four occupations in the largest ball cross the reference \(10^{-12}\) clip. Changing the clip to \(10^{-10}\) and \(10^{-14}\) gives response errors of 15.23% and 15.55%. At \(P=32\) doubling the physical box at fixed spacing gives 19.82% in place of 19.81%. The directional agreement is reproducible and the amplitude error varies across shell selections. A microscopic convergence rate has yet to be determined. [Calculation](../code/modular_ball.py) · [Data including all pairwise changes](../results/modular_ball.json)

## Spatially curved affine patch

On the central hyperplane take \(J(x)=1+bx\), \(h=J^{-2}\delta\). Spatial sectional curvature is \(-b^2\). In the conformal flat description the region is a Euclidean ball of centre \(\xi=(\cosh b\ell-1)/b\) along \(x\) and radius \(\rho=\sinh(b\ell)/b\). This follows from \(\cosh(b r_h)=1+b^2|\mathbf x|^2/(2J)\), where \(r_h\) is the hyperbolic distance from the origin. If the restricted state is the conformal vacuum, the Euclidean ball modular vector in the flat chart pulls back to

\[
w_{\rm phys}=\frac{\rho^2-|\mathbf x-\xi\hat{\mathbf x}|^2}{2\rho J}
 =\frac{\cosh(b\ell)-\cosh(b r_h)}{b\sinh(b\ell)} .
\]

The first formula for \(w_{\rm phys}\) uses the physical clock rate relative to the conformal inertial frame. For example, at the time slice of an accelerated Minkowski chart, a time translation has inertial normal lapse \(J\), while the physical rest clock in \(J^{-2}ds^2_{\rm flat}\) records \(dt\). The second formula gives \(w=0\) and \(\partial_n w=-1\) on the sphere. Substitution into \((DR_h)^*w\) gives \(2b\coth(b\ell)\,h\). This is an exact shared-lapse result under the conformal-vacuum and causal-diamond hypotheses. It continues to apply on a slice with time-dependent \(b(t)\) when the ambient conformal chart and the vacuum cover the diamond. [Derivation of the adjoint operator in space forms](../../QRT_curved_modular_ball/docs/space_form_control.md)

At the physical centre the prediction is \(w_{\rm phys}(0)=\tanh(b\ell/2)/b\). Its ratio to the flat central value \(\ell/2\) is \(1-(b\ell)^2/12+O((b\ell)^4)\). At \(b\ell=0.12\) this gives a 0.120% reduction. The central proper-time weight has no term odd under \(b\mapsto-b\).

### Continuum limit of the bounded modular transformations

For the specified homogeneous negative-band sea on the infinite BCC graph and either limiting ball above, the bounded one-particle modular unitaries converge strongly on fixed continuum probes at each fixed modular time. The argument uses the actual covariance and a sharp station mask; it gives no numerical rate for a finite mesh. The finite-volume simulations below are separate checks.

1. Identify the discrete one-particle spaces with cellwise constant spinor fields on the BCC fundamental cells of volume \(4d^3\), for coordinate spacing \(d\), using the isometric normalization. The cell projections tend strongly to the identity. On fields of smooth compact Fourier support, sampling into a single BCC Brillouin zone and averaging over cells have the same norm limit as \(d\to0\). The occupied Wilson projector is a bounded Fourier multiplier and its symbol tends pointwise almost everywhere at finite physical momentum to the massless continuum Dirac projector \(P\). Dominated convergence on these test fields followed by density gives strong convergence of the embedded projectors. Take the infinite graph here; the corresponding finite-box statement needs the box size to tend to infinity as well.
2. Let \(M_d\) project onto cells whose station is in the rod-defined ball. On every compact neighborhood containing the relevant paths, the homogeneous rod metric is exact and the interpolated affine metric differs from its limit by \(O(d|b|)\) in relative norm. The resulting distance functions converge uniformly in this neighborhood. The grid cells have vanishing diameter and the sphere boundary has zero measure. Accordingly \(M_d\to M=\mathbf1_B\) strongly. The bounded operators \(T_d=M_d P_d M_d+(I-M_d)/2\) on the common space converge strongly to \(T=MPM+(I-M)/2\). The \(1/2\) extension acts only on the orthogonal complement; its modular phase equals one.
3. \(T\) has no spectral mass at either endpoint 0 or 1. A regional eigenvector there would be a bounded-support \(L^2\) spinor with wholly negative or wholly positive continuum energy. Its Fourier transform on every real line \(s\mapsto s\mathbf n\) extends to an entire function because its spatial support is bounded. For \(s>0\) the Dirac projector selects one eigenspace of \(\boldsymbol\alpha\cdot\mathbf n\); for \(s<0\) it selects the other. Analytic continuation along the line forces the spinor to vanish. The phase at interior spectral values is \(f_s(\nu)=\exp[-is\log((1-\nu)/\nu)]\). It is bounded and continuous away from the endpoints. Replace it by continuous bounded functions equal to it on \([\epsilon,1-\epsilon]\). Strong convergence for these continuous functions follows from polynomial approximation. Spectral weights of any fixed vector in the two endpoint neighborhoods can then be made arbitrarily small using the continuum no-atom result and continuous cutoffs. This proves \(f_s(T_d)\to f_s(T)\) strongly. Bounded endpoint values on a regulator with exact zero or one modes can be chosen arbitrarily in this comparison.

On free CAR fields this identifies the limiting modular transformation on fixed Cauchy smears with that of the continuum ball. The conformal vacuum transports it to the geometric diamond flow above. This is a field-algebra result for these particular preparations and regions. It controls neither the unbounded logarithm in norm, the derivative with respect to \(b\), nor modular flow on the controller or price instrument. It also does not assign the full nonlinear finite-cutoff kernel a local stress-tensor form. [Related lattice argument for a wedge](../../QRT_lorentzian_endpoint_reconstruction/docs/dirac_wedge.md)

The finite-torus test prepares the **homogeneous** filled sea and then restricts it to the measured curved ball. It does not fill the negative modes of a different globally completed inhomogeneous Hamiltonian. There is an independent reason this is a natural preparation for an ideal globally affine generator. In momentum space the midpoint Hamiltonian is \(H_0+b\{x,H_0\}/2\). Its off-diagonal transition from occupied to empty bands in the commutator with \(P_-\) is proportional to \(\{H_0,\partial_{k_x}P_-\}\). The derivative is interband and the two Wilson bands have energies \(\pm E(k)\), so this anticommutator vanishes wherever \(E(k)\ne0\). The derivative singularity at an isolated three-dimensional Dirac point is locally integrable. This is a bulk calculation for the ideal affine generator on a common smooth domain. A positive bounded continuation outside a physical patch or the periodic seam can modify the global state. The finite experiment specifies the preparation directly.

For \(\ell=1.03,\ b\ell=0.12\), \(b=0.116505,\ \xi=0.0618742,\ \rho=1.032474\). To select the actual fixed-radius ball, the four native outgoing bond gains are evaluated at their physical midpoints. In axes \(x,(y+z)/\sqrt2,(y-z)/\sqrt2\), the meter's Gram is diagonal with entries \(J^{-2},(J+b\,\Delta x/2)^{-2},(J-b\,\Delta x/2)^{-2}\). The code checks this expression directly against the four-port Gram. Integrating this smooth interpolation of the measured metric defines a station mask. A metric bound decides well-separated stations and a two-endpoint geodesic integration resolves the remaining shell. Six sites at \(P=40\) change membership relative to the ideal hyperbolic sphere. At the other three spacings the two station selections agree. The geometric prediction uses the independently known continuum lapse on these sites and the true midpoint \(JH_0\) with its Wilson completion. The same interior basis compares the curved and flat results.

| \(P\) | Sites, flat to affine | Absolute error on affine ball | Measured change, Frobenius norm | Predicted change | Relative error of change |
|---:|---:|---:|---:|---:|---:|
| 24 | 27 to 27 | 21.02% | 0 | 0.06793 | Undefined |
| 32 | 65 to 64 | 7.70% | 0.20762 | 0.36077 | 190.71% |
| 40 | 137 to 147 | 10.03% | 1.88165 | 0.47074 | 91.34% |
| 48 | 259 to 246 | 4.14% | 1.66879 | 0.53892 | 83.99% |

No occupation in these affine runs required clipping at any tested threshold. At \(P=24\) the two station masks are identical and equal-time covariance gives exactly the same \(k_B\). At \(P=48\) the affine profile agrees on the probes to 4.14%, while the much smaller flat-to-affine difference has cosine 0.618 and an 83.99% discrepancy. The change combines the displaced boundary at order \(b\) and the intrinsic sectional curvature at order \(b^2\). The data do not isolate an intrinsic curvature coefficient. The exact analytic identification concerns the ideal continuum sector. Direct finite-lattice evidence for the affine modular *response* is inconclusive. [Affine calculation](../code/affine_modular_ball.py) · [Shell, cutoff and response data](../results/affine_modular_ball.json)

### Averaging over lattice shells

For a separate, predetermined test, take the same proper-radius window as the preceding curved-ball study, uniform on \([0.925\ell,1.075\ell]\). The slope \(b\) and all sixteen material probes stay fixed as the radius varies. The measured matrix is constant between successive station membership radii. We integrated it on every such interval using its exact interval length and integrated the smooth predicted matrix by Gauss quadrature. Three- and six-point geometric integrations agreed within \(1.2\times10^{-9}\) relatively. The sampling is a family of balls. At \(P=48\) it covers 36 distinct affine masks. A half-turn about the \(z\)-axis interchanges the two gradient signs and acts by a known unitary on the probes; directly recomputing both signs at \(P=24\) confirmed the matrix relation to \(5.4\times10^{-13}\).

| \(P\) | Unaveraged error in \(k_{+b}-k_{-b}\) | Window error | Window cosine | Window measured norm | Window prediction |
|---:|---:|---:|---:|---:|---:|
| 24 | Undefined (zero measured change) | 100.86% | 0.140 | 0.38974 | 0.12968 |
| 32 | 934.20% | 81.43% | 0.847 | 0.49200 | 0.71971 |
| 40 | 55.50% | 30.00% | 0.964 | 1.13706 | 0.93936 |
| 48 | 43.70% | 28.48% | 0.987 | 1.42878 | 1.07551 |

These errors compare the *signed* difference on equal-weight \(+b\) and \(-b\) families. The 83.99% single-radius error above uses \(+b\) versus flat and answers a different question. The signed window test confirms sensitivity to boundary shells and gives better magnitude agreement at the finer lattices. Both signs have identical intrinsic curvature \(-b^2\). The odd comparison responds to the reversed orientation of the gradient and the displaced centre in common material coordinates.

The even matrix \(\tfrac12(\overline{k}_{+b}+\overline{k}_{-b})-\overline{k}_0\) removes the odd translation response. The overbar is the same uniform average over proper radius on all three specimens. It retains terms from intrinsic curvature and the second-order displacement of the rod-defined boundary. The prediction uses precisely the same matrix combination and normalization.

| \(P\) | Window measured norm | Window prediction | Window cosine | Window error | Unaveraged error |
|---:|---:|---:|---:|---:|---:|
| 24 | 0.15485 | 0.02048 | −0.167 | 103.03% | Undefined |
| 32 | 0.23984 | 0.02577 | −0.647 | 107.26% | 91.47% |
| 40 | 0.36503 | 0.03168 | 0.958 | 91.72% | 101.50% |
| 48 | 0.15599 | 0.03558 | 0.640 | 87.17% | 97.59% |

The window reduces the two finest even-response discrepancies, but the measured norms exceed the predictions by factors of 11.5 and 4.38. The finite calculation resolves neither the magnitude nor a stable direction for this second-order effect. No regional occupations crossed the reference clip in the affine windows. All six complex measured and predicted window matrices per resolution are retained for independent comparison. [Compressed matrices](../results/affine_shell_matrices.npz)

Run the linked Python scripts from the project with the neighboring research packages available. They require NumPy, SciPy and threadpoolctl and write the numerical records above. [Radius-window implementation](../code/affine_shell_average.py) · [Measured response and controls](../results/affine_shell_average.json)
