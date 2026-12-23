# The vacuum modular Hamiltonian of a curved BCC ball

We computed the filled-band vacuum of the inhomogeneous massless BCC Wilson–Dirac Hamiltonian, selected a three-dimensional ball using the local resource rods, and obtained its regional modular Hamiltonian from the exact finite-system covariance. An independent curvature calculation on the same ball rules out an exact shared scalar lapse for the sinusoidal background. Its Dirichlet trace lapse gives an approximate local operator. The curvature response and a matched exterior control distinguish the actual modular generator from that prediction.

## One material and one region

In Cartesian lattice units the midpoint hopping is \(J(x)=1.3+A[\cos(2\pi x/P)-1]\). The specimen at \(A=0.30\) is the previous curved material translated by a quarter period to place the ball centre at the crest. The family \(A=0,\pm0.15,\pm0.30\) keeps the central hopping, rest mass (zero), Wilson coefficient (one half), clock unit, spin matrices and rod rule fixed. The reference propagation speed at homogeneous \(J=1\) is one. We take \(\ell=P/8\) for \(P=24,32,40,48\). To return to the preceding model with material scale 32, multiply lengths and times by \(a=2\pi\,32/P\). This keeps the material wavelength, proper radius and reference box size physically fixed under refinement. Longitudinal fermions are antiperiodic and transverse fermions are periodic. One additional series doubles the number of longitudinal periods and enlarges the transverse box. [Preceding curved model](../../emergent-geometry/curved-geometry/README.md)

**Regional ball.** Native short-time transition probabilities give the amplitudes supplied to the same inverse-amplitude rod meter. Integrating the resulting local lengths defines a proper-distance ball. A piecewise Euclidean tetrahedral construction uses shared edge lengths and bounds the distance finely enough to select the same sites. Virtual subdivisions refine the geometry only. On all 20 specimens the measured rods select precisely the stations selected independently by the smooth metric \(h=J^{-2}\delta\). At \(P=48\) the curved ball has 499 stations and the flat ball 531. The measured station sets define the quantum subsystems. [Rod measurements and Regge construction](docs/rod_ball.md) · [Membership and shell margins](results/rod_balls.json)

**Regional vacuum.** In each transverse momentum sector we diagonalize the full longitudinal Hamiltonian and occupy every negative-energy eigenvector. Summing all sectors back to actual station coordinates gives \(C_B=1_B\,\mathbf1_{(-\infty,0)}(H)\,1_B\). We take the restriction after filling the entire box. Thus the regional generator contains the state of its exterior. For this gauge-invariant Gaussian vacuum the one-particle generator and normalized many-body modular Hamiltonian are

\[
k_B=\log[(1-C_B)/C_B],\qquad -\log\rho_B=c^\dagger k_B c-\log\det(1-C_B).
\]

An independent full-torus diagonalization on a small system reproduced the vacuum projector to \(3.5\times10^{-15}\) maximum entrywise error. The reference computation uses occupation clipping at \(10^{-12}\) and separately tests \(10^{-10}\) and \(10^{-14}\). At \(P=32, A=0.30\) the archive contains the full \(548\times548\) covariance and modular kernel, the site ordering, the regional Hamiltonian, the independent lapse and the occupations. [Actual matrices](results/P32_T32_R4_A+0.3.npz) · [Construction, independent checks, and exterior controls](vacuum_and_susceptibility.md) · [Gaussian covariance formula](https://arxiv.org/abs/cond-mat/0212631)

## Geometric lapse and its first curvature correction

Let \(\mathcal R\) be the scalar curvature and \(r\) the proper distance from the centre. The divergence identity

\[
\nabla^i((DR_h)^*w)_{ij}=-\tfrac12 w\,\partial_j\mathcal R
\]

shows that a nonzero lapse solving \((DR_h)^*w=\lambda h\) with constant \(\lambda\) requires constant scalar curvature wherever \(w\ne0\). For this material \(\mathcal R=4JJ''-6(J')^2\) varies inside every tested curved ball. Consequently **no such exact scalar exists**, even if its normalization is free. This follows from the tensor equation alone. [Proof and boundary conditions](docs/geometric_lapse.md)

The independent scalar prediction uses \(-2\Delta_h w-\mathcal Rw=3\lambda\), \(w|_{\partial B}=0\). With \(\lambda=2/\ell\) it gives \(w_0=(\ell^2-r^2)/(2\ell)\) in flat space. In geodesic coordinates its leading central correction is \(w(0)/\ell=1/2+5\ell^2\mathcal R(0)/144+\cdots\); the full expansion also contains a direction-dependent traceless Ricci term. At \(A=0.30\) the trace calculation gives **\(w(0)/\ell=0.469302\)** and a **1.211%** volume-RMS traceless defect relative to \(\|\lambda h\|\). The mean outward slope magnitude is 0.951860. A second independently prescribed normalization sets this mean to one and gives \(w(0)/\ell=0.493037\). Neither normalization uses modular data. [Lapse solver and leading terms](docs/geometric_lapse.md) · [Order and small-radius controls](results/geometry.json)

## Direct comparison with the modular operator

The candidate one-body operator is \(k_g=\pi\{w,H_B\}\) in the lattice counting-measure representation. The factor \(2\pi\) multiplying the local energy and the anticommutator discretization are fixed before comparison. The Wilson onsite and midpoint terms enter through the original matter Hamiltonian. Sixteen orthonormal interior probes consist of four spinors times a compact smooth envelope and its three first spatial moments. We compare the full complex matrices of their elements, their action on the probes and bounded modular-time evolution. A second envelope, native bonds and disjoint supports give additional observables. [Comparison implementation](code/compare.py) · [All reduced matrices and signed comparisons](results/comparison.json)

| Sites per material period | Flat projected error | Curved projected error, fixed \(\lambda\) | Curved projected error, unit mean slope |
|---:|---:|---:|---:|
| 24 | 9.70% | 15.49% | 11.34% |
| 32 | 11.69% | 10.47% | 6.14% |
| 40 | 2.02% | 6.99% | 2.67% |
| 48 | 5.78% | 9.08% | 4.60% |

Here \(A=0.30\) in the curved columns. The denominator is the norm of the measured modular matrix on the same probes. Evaluating the flat parabola at the measured ball's smooth proper distance instead gives 3.55% error on the finest curved specimen. The flat-control scatter and the dependence on normalization limit the precision with which these totals can discriminate a curvature correction. At \(P=32\), doubling the longitudinal box and increasing its transverse side from 32 to 48 changes the fixed-source error from 10.47% to 10.54%.

**Response to a change in curvature.** At the flat reference, differentiating the occupied projector between filled and empty bands and differentiating the regional logarithm by divided differences gives an independent first-order modular response. At fixed finite station set its compression agrees with a signed direct difference to \(6.9\times10^{-6}\) relatively. For the 32-site period the response norm is 0.27150. The trace prescription with the geometrically moving Dirichlet boundary gives 5.47343 at fixed source, or 1.58862 with unit mean boundary slope. In this infinitesimal lattice derivative the set of stations stays fixed. The smooth ball moves continuously, so those numbers alone do not test a continuum shape derivative. [Analytic susceptibility and matrices](results/vacuum_linear_response_P32.npz) · [Checks and conventions](vacuum_and_susceptibility.md)

For the actual rod-defined ball at finite signed amplitude, we recompute its membership before restricting the state. At \(P=32\), changing from \(A=0\) to \(+0.30\) changes the projected generator by 8.01% of its flat norm. Holding the sites fixed and changing the vacuum gives 0.31%; holding the vacuum fixed and changing only the sites gives 7.99%. The matrix changes add with an interaction term. Their norms need not add. This explains the irregular dependence on lattice resolution and motivates averaging the proper radius over a narrow window to measure the boundary response. [Boundary and vacuum decomposition](results/shape_response.json)

**Leading response with a moving boundary.** We used a uniform proper-radius window of ±7.5% about \(P/8\), with the same narrower 16 probes for every radius and amplitude. The vacuum calculation integrates the projected modular matrices over the exact intervals between measured rod shells. The geometry calculation averages its independently derived shape and material derivatives over the same radii. For the symmetric amplitude step \(A=\pm0.01\), the following values compare the entire complex response matrices. The discrepancy is their difference in Frobenius norm divided by the predicted norm, and the cosine is their normalized trace inner product.

| Period | Measured derivative norm | Fixed-source prediction | Unit-slope prediction | Unit-slope cosine | Unit-slope discrepancy |
|---:|---:|---:|---:|---:|---:|
| 32 | 1.9833 | 6.2207 | 1.7088 | 0.9770 | 28.14% |
| 40 | 1.3201 | 6.7521 | 1.8376 | 0.9723 | 34.51% |

Doubling the amplitude step gives essentially the same result at each resolution. The unit-slope lapse captures a reproducible direction of change across these probes. The measured-to-predicted norm ratio moves from 1.16 to 0.72 under refinement. The available results do not determine a matching continuum coefficient. These window averages describe a family of regions, distinct from a single ball. [Full method, one-sided derivatives and controls](docs/radius_average.md) · [32-site data](results/radius_average.json) · [40-site data](results/radius_average_P40.json)

![Curved trace lapse, modular comparisons, and effects of changing the measured ball](results/curved_modular_ball.png)

## Exterior dependence and spatial range

We changed hopping **only outside the ball and a surrounding collar**. Every path reaching the altered material already has proper length greater than \(\ell\). The rod ball, local Hamiltonian \(H_B\) and geometric lapse are identical in the paired specimens. The reconstructed \(C_B\) nonetheless changes by \(1.13\times10^{-4}\) in Frobenius norm at \(P=32\). Its modular matrix changes by 0.057% of the reference norm on the 16 interior probes. Between two smooth probes separated by more than one native bond, the modular block changes by 0.001413; every weighted nearest-neighbour Hamiltonian has zero matrix element there. The exterior effect persists with smaller amplitude in a larger box. [Exterior experiment](results/exterior_P32_T32_Nx1.json) · [Separated-probe and volume controls](vacuum_and_susceptibility.md)

There is an independent continuum test. Around the infinite flat Dirac vacuum, switching on a nonnegative exterior perturbation \(bf\) changes the interior energy density at first order by \(-\pi C_T(8J_0)^{-1}\int f(z)|z|^{-7}d^3z\). This follows by integrating the separated stress-tensor two-point function. Hence the geometry inside the ball cannot in general determine its restricted vacuum state. This statement about the continuum state, and the measurement of finite-cutoff modular matrix elements between separated supports, leave the range of the continuum modular kernel open. [Derivation and domain of the continuum result](docs/continuum_exterior_response.md)

## Where a curved shared lapse is exact

For a round cap of proper radius \(\ell\) in the conformal Dirac vacuum on the Einstein static cylinder with sectional curvature \(k>0\), the independently known modular weight is

\[
w(r)=\frac{\cos(\sqrt k\,r)-\cos(\sqrt k\,\ell)}{\sqrt k\sin(\sqrt k\,\ell)}.
\]

It satisfies the full tensor equation exactly with \(\lambda=2\sqrt k\cot(\sqrt k\,\ell)\) and unit boundary slope. At small \(k\) its first correction to the flat lapse is \(k(\ell^2-r^2)^2/(24\ell)\). This is a separate analytic control on the interpretation of a curved shared lapse. The numerical BCC vacuum above has a different geometry and state. [Spherical-cap derivation and primary source](docs/space_form_control.md)

## Consequence for the fixed-volume argument

Write \(E=(DR_h)^*w-\lambda h\) for the trace solution. Then \(E\) is traceless. For a metric perturbation \(q=\delta h\) on a ball with fixed boundary embedding, integration by parts gives the exact identity

\[
\int_B w\,DR_h[q]\,dV
=2\lambda\,\delta V+\int_B\langle E,q\rangle_h\,dV
+\int_{\partial B}(\partial_n w)\,\mathrm{tr}_{\partial B}q\,dA .
\]

Here \(n\) is the unit outward normal and \(w=0\) on the boundary. In the flat ball or the normalized spherical cap, \(E=0\) and \(\partial_n w=-1\), so the last term equals \(-2\delta A\). In the tested BCC geometry the bulk shear term survives for general variations and the boundary weighting is angle-dependent. On the matter side the first law uses the measured \(K_B\), including its difference from the weighted local energy. These are distinct corrections to track in any extension of the flat-ball entanglement-equilibrium argument. Treating the hopping profile as prescribed supplies no equation for its backreaction. [Existing equilibrium argument](../../../manuscripts/geometry-of-relationships/source/sections/s7_gravity.tex)

## Reproduction

From this directory, `python -B code/verify.py` checks the archive and recovers the covariance by exponentiating the stored modular Hamiltonian. `python -B code/summarize.py` and `python -B code/plot_results.py` regenerate the comparison and figure. Each physical run is reproduced by `python -B code/compare.py --P P --A A`, substituting the period and amplitude from its filename. The enlarged-box series also uses `--T 48 --periods-x 2` at `--P 32`. Add `--save-matrix` for the full native matrices. The geometric solver and rod checks are `code/geometry.py` and `code/rod_ball.py`. The independent susceptibility and exterior experiments have [separate reproduction commands](vacuum_and_susceptibility.md). The shape decomposition uses `python -B code/shape_response.py`. Run `python -B code/radius_average.py --period 32` and again with `--period 40` to reproduce the radius-window comparison. All calculations are theoretical or numerical and use no backreaction equation.
