# Curvature of the flavor-resolved rods in the occupied acoustic model

A stationary, spatially varying strain gives the flavor-postselected rods a curved metric in the bulk. At one station the rods assign two different light speeds to two rays, while the neutral matter cone has the same speed along both. The mean field, hopping matrix, occupied sea, bulk coupling and rest clock are the same in both experiments. Retaining both outgoing flavors gives a flat rod metric. [Model and calibrations](README.md) · [Numerical record](harmonic.json)

## Stationary specimen

Keep \(M=1,\ \kappa=1/4,\ \gamma=1/2\) and the original half-filled Wilson sea in each flavor. On one BCC component at native Cartesian step one choose the mean

\[
\bar q(x)=s x_1+b x_1 x_2,\qquad s=\pi/4 .
\]

It obeys the eight-neighbor harmonic equation exactly in the bulk. Opposite directions cancel the first derivatives and the signed mixed increments sum to zero. One finite realization periodically wraps the polynomial on a cube of period 128 and applies the linear force \(f=\kappa\mathcal L\bar q\) on the wrap seams, with \((\mathcal Lq)_x=\sum_{y\sim x}(q_x-q_y)\). Subtract its constant mean and select the uniform acoustic coordinate with a common weak harmonic regulator. The regulator drops out of every bond difference. The boundary forces select the strain while preserving the oscillator Hessian. Completing the square gives the stationary Gaussian displacement of the original acoustic vacuum. Dressing it and the occupied sea with the original onsite \(U\) gives the physical stationary state. This constructs an interior patch at fixed specimen size. Extending the same quadratic polynomial to all space at fixed \(b\) would give an unbounded strain and an increasing average elastic energy density. [Protected Hamiltonian](../protected/README.md)

For a forward edge \(x\to x+e_a\), the mean increment is exactly \(d_a=e_a\cdot\nabla\bar q(x+e_a/2)\). The oscillator variance is identical for all four directions by cubic symmetry. Summation over the periodic Fourier modes gives \(V_e=0.69366896\) at period 128 and \(0.69366877\) at 64. With \(p(d)=[1+\exp(-2\gamma^2V_e)\cos(2\gamma d)]/2\), the retained output probability is \(p(d_a)\), referenced to the same bare edge pulse as the flat test. Set \(J(d)=\sqrt{p(d)/p(0)}\), \(r_a=1/J(d_a)\). The four-forward-port reading is

\[
L=\operatorname{diag}(r)-\frac{rr^T}{\sum r_a},\qquad h=\frac14E^TL^2E ,
\]

where \(E\) has rows \((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\). The microscopic gains measure transmission through each actual directed edge. The Gram matrix is the calibrated metric of a small star of direct spectral prices. Its smooth continuation across overlapping interior charts is a local metric reconstruction. It supplies no global endpoint price. [Four-port instrument](../../curved-geometry/docs/curved_rods.md)

## Analytic curvature and native station check

In the smooth local chart assign the four directional slopes at one material point. Write \(\xi=(x_1+x_2)/\sqrt2,\ \zeta=(x_2-x_1)/\sqrt2,\ u=s+\sqrt2 b\xi,\ v=s+\sqrt2 b\zeta\). The parity-even transmission gives two gains \(J(u),J(v)\). The eigenvalues of \(E^T\operatorname{diag}(J_a)E/4\) along \(\xi,\zeta,z\) are \(J(u),J(v),[J(u)+J(v)]/2\). The price Gram is its inverse squared. In coordinates \(dX=d\xi/J(u),\ dY=d\zeta/J(v)\), the metric therefore reads

\[
h=dX^2+dY^2+f^2 dz^2,\qquad f=\frac{2}{J(u)+J(v)} .
\]

With the sphere-positive sign convention its scalar curvature is \(-2(f_{XX}+f_{YY})/f\). At the origin \(f_{XX}/f=f_{YY}/f=-b^2J(s)J''(s)\), so

\[
R_{\rm midpoint}(0)=4 b^2 J(s)J''(s)=-0.68329609\, b^2 .
\]

An actual station samples four distinct midpoints. Each increment is \(d_a=e_a\cdot\nabla\bar q(x)+b e_{a1}e_{a2}\). The last term is first order in \(b\) at fixed spacing and is included separately for every orientation. We reconstruct the station Gram and take fourth-order derivatives on the Cartesian sublattice of actual stations to calculate its Levi–Civita scalar. The two stencils use spacings four and two independently. A further check at spacing \(1/4\) differentiates the smooth analytic continuation of the four-star formula between stations. Only spacings four and two are microscope readings at physical stations.

| \(b\) | Actual star, step 4 | Actual star, step 2 | Star interpolation, step \(1/4\) | Analytic co-located slopes |
|---:|---:|---:|---:|---:|
| 0 | 0 to roundoff | 0 to roundoff | 0 to roundoff | 0 |
| 0.1 | −0.00694134 | −0.00685988 | −0.00685512 | −0.00683296 |
| 0.05 | −0.00171084 | −0.00170970 | −0.00170963 | −0.00170824 |
| 0.025 | −0.000427166 | −0.000427148 | −0.000427147 | −0.000427060 |
| 0.0125 | −0.000106771 | −0.000106770 | −0.000106770 | −0.000106765 |

The curvature comes from joint variation of the directional gains. Reading only a single RMS gain at each site would discard the angular information in this calculation.

## Same-state propagation, clocks and modular motion

At \(x=(4,2,0), b=0.05\), the four forward retained probabilities are \(0.649080,\ 0.784478,\ 0.762114,\ 0.680330\). Direct quadrature of the Gaussian bond readout reproduces all four. At the same site \(h_{11}=1.194260,\ h_{22}=1.193956,\ h_{12}=0.090292\). The null coordinate speeds from this metric and the pre-existing unit rest lapse follow from \(1/\sqrt{n^Thn}\), for material unit ray direction \(n\). Moving-clock rates at material speed \(0.6\) follow from \(\sqrt{1-0.6^2n^Thn}\).

| Ray | Retained-rod speed | Neutral matter speed | Retained-rod clock rate | Neutral clock rate |
|---|---:|---:|---:|---:|
| \([1,1,0]\) | 0.882368 | 1 | 0.733223 | 0.8 |
| \([1,-1,0]\) | 0.951813 | 1 | 0.776290 | 0.8 |

The matter and clock values are infrared predictions from exact evolution under the onsite change of variables. Neutral density observables commute with \(U\), their real-time correlations are those of the undressed sea, and the previously defined transported neutral particle–hole clock has the free material dispersion. The curved profile changes the background phases seen by bare charged operators. A bare wave packet can have sidebands. The acoustic fluctuation speed remains one, and the inclusive detector gives \(h=\mathbf 1\) because each edge flavor matrix is unitary. A single change of local time unit could not remove the directional split. The table evaluates the characteristic cone and moving-clock formula pointwise. Direct time-domain wave packet and Ramsey simulations were made in the homogeneous comparison. [Observable definitions and packet checks](README.md)

For any fixed set of material stations \(B\), the joint reduced density matrix is the free product reduction conjugated by the onsite dressing and the displacement of the acoustic mean. Consequently the modular correlations of neutral densities for that same set are exactly the free ones. The vacuum spherical lapse in the continuum refers to a **material sphere**. A geodesic ball chosen by the retained rods generally selects a different material shape. Its modular generator is the free generator for that shape with the indicated local conjugation. No curved-lapse calculation for that irregular region is implied. Thus the curved postselected rod metric is realized in the same occupied state as planar information bounds, yet its propagation cone already disagrees with the neutral matter cone before any identification of curved modular lapses is attempted.

Run **python -B investigations/emergent-geometry/collective-geometry/common/harmonic.py** from the workspace root. The script evaluates the finite specimen's bond variance, the four transmitted probabilities, the bulk harmonic equation, the native curvature stencils and the analytic reference, then regenerates the numerical record. [Implementation](harmonic.py) · [Outputs](harmonic.json)
