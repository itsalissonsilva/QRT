# Curved Lorentzian geometry on the tetrahedral lattice

Spatially varying link strengths give the Wilson–Dirac field a curved, ultrastatic spacetime in its continuum limit. Locally calibrated resource rods measure its spatial metric. The same metric predicts the bending of an oblique beam and the proper time accumulated by a moving two-flavour quantum clock. The original single-cut service fails a separate test at finite separation. A station's flag can depend on the path used to reach it, even as the lattice spacing tends to zero.

## What was held fixed

Use one connected BCC lattice with Cartesian port steps $a(1,1,1)$, $a(1,-1,-1)$, $a(-1,1,-1)$ and $a(-1,-1,1)$, together with their reverses. Set each bond's strength at its midpoint to $J(x)=1+0.30\sin(x/L)$, with $L=32$ in the propagation experiments. The two orientations of a physical bond have the same strength. Keep the Clifford matrices, Wilson coefficient $r_W=1/2$, local Wilson completion, uniform rest-mass term, clock unit and price normalization fixed. Express time in units in which the homogeneous massless speed at $J=1$ is one. The material and its profile are inputs to this experiment. [Previous Hamiltonian](../QRT_lorentzian_endpoint_reconstruction/docs/three_dimensions.md)

The previous work had two meters that agree in the homogeneous reference material. The principal test uses the previously specified *inverse-amplitude* controller. Its four quadratures, spherical acceptance window, common offset, threshold law and rule for charging crossings stay fixed. Only its four measured input amplitudes vary with position. Each oriented port uses its outgoing midpoint strength; a reversed traversal uses the negative of the stored edge drop. The separate *equal-gain* controller, whose electronics do not respond to hopping, is a control. It continues to measure Euclidean lengths throughout the sample. [Prior pricing rule](../QRT_lorentzian_endpoint_reconstruction/docs/anisotropic_rods.md) · [Frozen-controller implementation](docs/curved_rods.md)

## Curvature from local rods

Four native, spin-averaged short-pulse probabilities determine the incident link amplitudes at each of 129 stations. The local rod tensor is obtained by applying the inherited linear controller and the homogeneous Gaussian width normalization to those data. Direct cut trials on small native stars separately check the local pricing calculation. No flight or clock readings enter either reconstruction. Against $h_{ij}=J^{-2}\delta_{ij}$, the worst relative operator error over the 129 stations is 0.493%, 0.246%, 0.123% and 0.0614% at $a=1/2,1/4,1/8,1/16$. The leading error comes from sampling the four outgoing bond midpoints around each site. [Pulse tomography](code/local_tomography.py) · [Tensors and lattice spacings](results/local_tomography.json)

With this spatial metric and the independently fixed clock, the matter line element and spacetime scalar curvature are

$$
ds^2=-dt^2+J(x)^{-2}(dx^2+dy^2+dz^2),\qquad R=4JJ''-6(J')^2 .
$$

The lapse is constant, so the curvature is purely spatial. A cubic interpolation of the measured tensor components, followed by the Ricci contraction, gives $L^2R=+0.8404,-0.5408,-1.5598$ at $x/L=-\pi/2,0,+\pi/2$. The independent continuum values are $+0.84,-0.54,-1.56$. The nonzero intrinsic curvature distinguishes this geometry from a spatial reparametrization of the homogeneous model. [Derivation](geometry.md) · [Curvature from measured rods](code/compare_measured_metric.py)

## Predicting matter propagation

For each physical packet spacing we also measured the four native amplitudes on 97 actual station layers of its periodic box. The rod rule alone converts their onset probabilities into the local spatial tensor. Using a componentwise cubic interpolation, launch a geodesic at the prescribed position, mass and phase gradient. The calculation uses no measured flight times or displacements to set its parameters. At the finest spacing the maximum relative tensor error on these layers is $1.51\times10^{-5}$. [Measured fields](results/local_tomography.json) · [Ray solver and comparisons](results/measured_metric_comparison.json)

The oblique massless beam bends from **29.78° to 47.98°** relative to the longitudinal axis. After 60 clock units its measured displacement is $(46.035,34.800,-13.548)$. The local rods predict $(46.289,34.829,-13.544)$, an endpoint discrepancy of **0.430%** of the predicted displacement. The homogeneous unit rods would miss the endpoint by 9.67 coordinate units; the local rods miss by 0.256. The massive beam's endpoint discrepancy is **0.309%**. Each beam is localized in the direction of the gradient. Its transverse drift follows from the measured currents. The additional clock preparation below is localized in every direction. [Microscopic propagation and refinement controls](docs/curved_packet.md)

## Measuring proper time

A moving Ramsey clock compares two nearby mass states whose rest splitting is fixed in advance. The predicted proper time on its *observed* trajectory is $\int\sqrt{1-h_{ij}(x)v^i v^j}\,dt$. The independently evolved local interference phase supplies the observed clock ticks. For the finest massive beam, the clock gives **0.720955** of its rest rate, the independently measured local rods give **0.721622**, and the fixed homogeneous rods give **0.761057** on the same trajectory. Refining the temporal sampling from 257 to 513 measurements changes the continuum-profile proper-time estimate by less than $10^{-8}$. For an ideal geodesic on this ultrastatic background $d\tau/dt=m/E$ is constant. The beam bending and the test on the measured trajectory provide more information than a comparison with that constant alone. [Ramsey measurements](docs/curved_packet.md) · [Independent rod predictions](results/measured_metric_comparison.json)

The three-dimensional clock has finite width in all three coordinates, an oblique launch, and a detector localized around its observed position. At 32,768 longitudinal sites it travelled 2.51 initial root-mean-square radii. The main detector read **0.719069** of the rest rate, compared with **0.718600** from the locally measured rods and **0.758822** from homogeneous unit rods on the same trajectory. Removing the lattice spacing while keeping this packet and detector finite gives a clock rate of **0.718464**, against **0.720841** from the continuum metric on its measured centroid trajectory, a difference of **−0.330%**. The homogeneous rods give **0.761009** on that trajectory. The closer match at the finite spacing therefore overstates the limiting accuracy. The continuum readout was repeated on two integration grids. [Fully localized preparation and cutoff controls](docs/localized_clock.md) · [Continuum clock data](results/localized_4096_2_0.3_continuum.json)

![Curvature from local rods, oblique propagation, conflicting endpoint routes, and the moving clock](results/curved_metric_test.png)

## Where the endpoint price fails

Start at $(0,0,0)$ and finish at $(0,2L,0)$. Interchange the order of two straight segments of $L/a$ native hops. The two routes have the same number of steps and run through opposite sides of the hopping profile. With the same controller drive the two height assignments give limiting calibrated widths **$1.76525L$ and $2.33713L$**. The geodesic distance assembled from the local rod tensor for these very endpoints is **$1.97129L$**. In two million common threshold draws, 16,718 of 1,877,918 radially accepted draws gave opposite flags at the same endpoint. The flat control had zero disagreements. These are route-conditioned diagnostics of an inconsistent flag assignment. A unique global task price would require that assignment to succeed first. [Native routes, direct cut trials and geodesic calculation](docs/curved_rods.md) · [Raw results](results/curved_rods.json)

The failure has a structural explanation. In this meter a single draw supplies three independent effective random components $b_I$, and each site's height must integrate the one-form $b_Ie^I$ along any path to that site. If this holds for almost every draw, each $e^I$ must be locally exact. The three resulting independent potentials are then coordinates in which $h=\sum_I e^I\otimes e^I$ is Euclidean. A genuinely curved $h$ is therefore incompatible with globally integrable heights **for this particular linear meter**. Integrating the lengths of successive local rods gives a legitimate curved length and a corresponding geodesic distance. A single communication task across the whole region and a sequence of local measurements have different operational definitions. [General argument](geometry.md)

## Interpretation

This experiment varies spatial hopping on a prescribed, time-independent background. It supports local agreement of resource lengths with matter and clock kinematics and identifies a specific failure in the global endpoint construction. It leaves open the dynamical origin of the background, a variable lapse or gravitational redshift for clocks at rest, a curved vacuum modular-flow identification, and the existence of a different global pricing instrument compatible with curvature.

## Reproducing the comparison

Run the following from this directory with Python, NumPy, SciPy, Matplotlib and threadpoolctl. The first command reads the archived pulse and propagation results and regenerates the metric comparison. The second renders the scientific figure.

```powershell
python -B code/compare_measured_metric.py
python -B code/plot_comparison.py
```

To repeat the microscopic simulations, run `code/curved_rods.py`, `code/local_tomography.py`, `code/curved_packet.py` and `code/curved_packet_refinement.py` with `python -B`. The programs archive the route trials, local pulse measurements, beam flights and controls in `results`. The separately localized clock has its own preparation and detector in [localized_clock.py](code/localized_clock.py). Each `localized_N_R_A_BACKEND.json` record can be regenerated with `python -B code/localized_clock.py --n N --radius R --amp A --backend BACKEND`. Then rerun the comparison above.
