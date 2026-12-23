# Does the entropy of the geometry-carrying system obey the fixed-volume curvature law?

**The shared lapse gives the correct area response. The complete regional entropy can stay exactly constant under the same fixed-volume change in curvature.** This occurs within the previously studied affine family at a curved reference. It also occurs to first order about a flat reference on a centered spherical extension using the same microscopic couplings. The model does exhibit a positive entropy–area law for a particular moving-cut protocol. Comparing the two protocols identifies its origin in how many entangled bonds the material boundary crosses.

The entropy used here is the von Neumann entropy of **all physical degrees of freedom belonging to the region**, including the ends of the links that encode geometry and the matter modes. The global specimen can be pure. The local register assignment, lattice cutoff and price rule are held fixed. The tests compare actual regional spectra or independently counted crossing bonds. No entropy coefficient is chosen from a curvature response. [Previous common-geometry sector](../../emergent-geometry/common-state-sector/README.md)

## A fixed-volume change even a flat-reference test can see

Mark one material sphere of radius \(L\) and leave the same stations inside. Prepare the isotropic gain \(J=A(c)+c|\mathbf x|^2\) on a causal patch. Use the measured proper volume alone to set the homogeneous offset \(A(c)\). Spherical symmetry keeps the material origin the proper center and the boundary a geodesic sphere in the continuum. The reference at \(c=0\) is flat. The massless field is prepared in the same conformal vacuum on the initial slice. Its modular lapse \(w=(L^2-r^2)/(2LJ)\) satisfies the full spatial adjoint equation on the resulting constant-curvature slices. At the reference,

\[
 \frac{dV}{dc}=0,\qquad
 \frac{d R^{(3)}}{dc}=24,\qquad
 \frac{d\mathcal A}{dc}
 =-\frac12\int_B w_0\frac{dR^{(3)}}{dc}\,dV
 =-\frac{16\pi L^4}{5}.
\]

Changing the bond records is an end-local unitary operation. Across this fixed material partition it factors into interior and exterior unitaries. The field covariance and the regional entanglement spectrum stay fixed. Hence \(dS_{\rm full}/dc=0\). The entropy left after subtracting the field contribution also has zero derivative. **Every nonzero \(\eta\)** fails the proposed equality on this preparation. The unit-radius test gives an area slope of **−10.05310** from the native price stencil. On the 59-station specimen the full entropy is **469.212695 nats** for all three measured profiles. In a separate matter-only direction on the very same reference the full entropy slope is **+13.95731** nats per unit occupation, with zero curvature change. [Derivation, physical preparation, scope and numerical checks](docs/centered_ball.md)

In the original affine sector a second experiment fixes the material boundary and proper volume, allowing the geodesic center to drift. At gradient \(b=0.12\) the area derivative and the weighted scalar derivative both give **+0.60170224** per unit \(b\). The complete entropy derivative is again zero. Normalizable relative-angle rotor states supply smooth preparations related by single-end phase translations. At finite phase width the entropy invariance is exact and the native pulse onset can be calibrated directly. The deterministic common Lorentzian geometry holds in the sharp-clock and field continuum limits. The discrete ideal clock on its own has discrete sharp labels. [Original affine family and finite-volume retuning](docs/fixed_cut.md)

![Full entropy on a fixed material sphere and bond entropy under two moving-cut protocols](results/entropy_balance.png)

## Where the expected response is present

Use the affine gain \(J=j+bx\), keep its proper center and volume fixed, and let \(j\) denote the central gain. With equal one-end entropy \(s_e\) per crossed bond and Cartesian lattice spacing \(a\), independent flat cuts give the coefficient \(\eta_C=\sqrt3\,s_e/(2a^2)\). For a sphere larger than half a bond length in material coordinates, averaging its location relative to the BCC lattice yields the exact relation

\[
d\overline S_C=\eta_C\,d(j^2\mathcal A).
\]

When \(j=1\) is held fixed, this is **precisely** the proposed weighted-curvature response for the controller entropy. The entanglement of each pair stays constant; changing the number of pairs cut by the moving ball supplies the entire response. When \(j\) varies with gradient and proper volume fixed, the proper area and curvature are constant, yet the material cut and its entropy change. Conversely a fixed material aperture can keep the averaged complete entropy constant as the proper area changes. A single finite cut has discrete changes in station membership. We report both unaveraged native balls and controlled averages. [Exact counting and flat calibration](docs/cut_density.md) · [Native balls, field entropy and registration controls](docs/moving_cut.md)

These distinctions also apply to matter. At period 32, a smoothed fixed-volume comparison at \(b=0.12,\ j=1\) gives \(dN_{\rm cut}/dj=370.36\) and \(dS_{\rm Dirac}/dj=104.65\) nats per unit gain, with \(dR^{(3)}/dj=d\mathcal A/dj=0\). The field is the same occupied sea: the shape change selects different field modes. Applying the matter first law on a single fixed algebra to this change of region would misidentify it as an excitation. [Measured tangents](results/moving_cut_tangents.json)

## What one statistical principle does give

Let \(C\) be the regional controller endpoints and \(M\) the regional matter. The exact identity is

\[
S_{\rm full}=S(CM)=S(C)+S(M)-I(C:M).
\]

On a fixed algebra and fixed support, the complete entropy first law uses the full reference generator \(K_{CM,0}\). If \(dS(M)\) is separately counted as the matter modular response, the remaining candidate for the geometric contribution is \(d[S(C)-I(C:M)]\). Adding \(dS(M)\) to \(dS_{\rm full}\) would count matter twice. The purity of internal sharp bond records can make their support change between preparations. In that case direct comparison of the spectra gives entropies even when a relative entropy to a particular pure record is infinite.

Two independent tests distinguish this first law from a gravity law.

- **Change entropy inside a single sharp geometric history.** A local preparation gate entangles two otherwise invisible phase labels across the boundary. Every bond difference, every endpoint marginal, the matter state, the native mean energy, the rods and the volume stay fixed. The complete entropy acquires the binary entropy \(h_2(p)\); at \(p=1/4\) its derivative is \(\ln3\) nats per unit \(p\). This is a fixed-support variation at a correlated reference. It extends the independent Bell-pair preparation while retaining all its measured kinematics. [State, gate and support calculation](docs/statistical_principle.md)
- **Allow real matter recoil.** On a native bond with kinetic rotors, two pure equal-mean-energy inputs start with the same regional entropy. They produce different final angular momenta and final complete entropies. At inertia 4 these entropies are **2.79651** and **2.80800** nats. For a smooth mixture between the inputs the full modular first law and the mutual-information correction agree numerically. This is bidirectional statistical dynamics. A single bond supplies no three-dimensional scalar-curvature measurement. [Autonomous calculation and controls](results/rotor_entropy.json)

Thus the common statistical identity identifies the operator pairing that must be tested. It supplies neither a proportionality of conditional entropy to curvature nor a reason that variations of matter energy must source the required gain profile. For example, on the fixed material cut there are independent curvature-only and matter-only preparation directions. Along the former, stationarity of the full entropy would be automatic regardless of the curvature response; along the latter it generally fails.

## Implication for the equilibrium argument

The results separate two physical requirements. First, the ultraviolet degrees of freedom contributing entropy must respond to **proper** boundary area. The present lattice carries a fixed number of entangled resources per unit **material** area. The two areas agree in a restricted protocol and separate under independent rod deformations. For this isotropic geometry a proper-area density \(\eta\) would require entropy per unit material area proportional to \(\eta J^{-2}\), after allowance for surface orientation and the regulator. This is a measurable missing property of the microscopic system.

Second, the equilibrium state or its dynamics must select joint variations of geometry and matter. Fixed proper volume, the complete first law, and even a common field modular lapse do not impose that selection. Jacobson's hypothesis concerns a local vacuum of both geometry and fields under a specified entanglement comparison. The prepared controllers in this experiment have no independently established gravitational vacuum. A covariant subtraction or a different microscopic ultraviolet sector could change the result; either would need independent physical specification. The present calculation gives a counterexample to deriving the area response from the existing kinematics alone. [Manuscript equilibrium assumptions](../../../manuscripts/geometry-of-relationships/source/sections/s7_gravity.tex) · [Jacobson's fixed-volume hypothesis](https://arxiv.org/abs/1505.04753)

## Reproduction

The calculation scripts, archived JSON and figure are in this directory. Keep the neighboring BCC packages in place. The technical notes identify the numerical conventions and individual rerun commands. The audit rechecks the fixed-volume identities, angular and occupation responses, complete entropy decomposition, and local file links.

~~~powershell
python -B code/centered_ball.py
python -B code/fixed_cut.py
python -B code/cut_density.py
python -B code/moving_cut.py
python -B code/rotor_entropy.py
python -B code/plot_entropy.py
python -B code/verify.py
~~~
