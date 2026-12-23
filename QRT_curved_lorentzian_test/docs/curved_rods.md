# Rod prices with spatially varying hopping

The existing inverse-amplitude controller recovers the local spatial metric of the variable-hopping material. Its cut meter assigns conflicting flags to the same station when its height is transmitted along different native routes. The discrepancy survives refinement at fixed physical separation. It occurs before any price can be defined from a global cut.

## Frozen instrument and calibration

Take the four port vectors \(e_a=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\) as the rows of the matrix \(E\). A positive bond goes from \(x\) to \(x+a e_a\). Its hopping strength is \(J_a=1+0.30\sin[(x_1+a e_{a1}/2)/L]\), sampled at the bond midpoint. Every reversed traversal uses the negative of the drop already assigned to the forward bond. On every run the whole array receives the *same* four-dimensional normal drive \(z\), conditioned on \(\|z\|\le3\), as in the homogeneous model. A new common threshold is drawn independently before task assignment. Distances use the homogeneous calibration in which the unperturbed speed is one. No quantities below are calibrated from a packet trajectory or clock reading. [Archived controller](../../QRT_lorentzian_endpoint_reconstruction/docs/anisotropic_rods.md)

At each site the forward-port gains fix the floating reference \(m=(\sum_b z_b/J_b)/(\sum_b 1/J_b)\). In these space units the forward height increment is \(4a(z_a-m)/J_a\). Thus the sum of the four forward increments *at one site* vanishes exactly. The voltage around a physical loop uses increments at different sites. The threshold experiment tests this distinction.

## Direct short rods

Write \(r_a=1/J_a\) and \(M=\operatorname{diag}(r)-rr^T/(\sum r_a)\). For a small star of direct outgoing edges the linear height covectors are the rows of \(P=E^T M\). Radial isotropy of \(z\) gives the calibrated price Gram \(PP^T/4\). For a native Hermitian Wilson–Dirac hopping frozen at those same four gains, the principal spatial matrix is \(A=E^T\operatorname{diag}(J)E/4\). The identity \(A P=E^T\) follows from \(EE^T=4I-\mathbf1\mathbf1^T\) and \(M\mathbf1=0\). Thus \(PP^T/4=(A^TA)^{-1}\). This finite-star comparison concerns the *frozen* principal matrix. In the field with a gradient, its limit is \(h_{ij}(x)=J(x)^{-2}\delta_{ij}\).

Across five stations at \(x_1/L=-\pi/2,-1,0,1,\pi/2\), the worst relative matrix discrepancies against that limit are 7.92%, 1.90%, 0.470% and 0.117% for \(a/L=1/4,1/16,1/64,1/256\). A second calculation sampled 800,000 drives for the five stars at the finest spacing. After the radial window, 751,310 remained. The 50 pair widths on these stars all agreed with the predicted direct-star widths within 2.91 marginal standard errors. These tests use the same drives across positions and pairs. The physically different fixed unit-gain meter gives spatially constant lengths, with local measured-to-matter length ratio \(J(x)\), ranging from 0.70 to 1.30 here. [Numerical records](../results/curved_rods.json)

## Two routes to one station

In the continuum put \(q=E^Tz\). At the isotropic reference \(4(z_a-\bar z)=q\cdot e_a\). The limiting height increment with the frozen controller is \(dH_{\rm trial}=q\cdot dx/J(x_1)\). Its exterior derivative contains \((1/J)'q_2\,dx_1\wedge dx_2\) and \((1/J)'q_3\,dx_1\wedge dx_3\). Where \(J'\ne0\), a common height potential for all paths fails for almost every drive. This calculation uses ordinary increments, with no assumed connection for transporting the random drive.

Start at \(O=(0,0,0)\). The positive excursion takes \(L/a\) hops along \(e_0\), followed by \(L/a\) along \(e_2\). The negative excursion reverses the order of the two legs. Both reach \(T=(0,2L,0)\). Each route has the same native hop count. The longitudinal and third-direction contributions cancel on both routes. The continuum heights assigned to \(T\) by the positive and negative excursions are \(q_2 d_+\) and \(q_2 d_-\), where

\[
d_+=2\int_0^L\frac{dx_1}{J(x_1)}=1.765254887L,\qquad
d_-=2\int_{-L}^0\frac{dx_1}{J(x_1)}=2.337127635L .
\]

The homogeneous calibration divides the mean absolute height by \(\mathbb E|q_2|\) in both cases. The resulting route widths differ by \(0.571872749L\), or 32.40% of the positive excursion width. These are *two implementations of the endpoint height for exactly the same pair*. They are not lengths integrated along the two paths. A curved metric ordinarily assigns different lengths to different routes. It still assigns a single geodesic distance to a pair and the pricing apparatus requires a single flag per station on each trial.

Both candidate widths are also outside a rigorous interval for that geodesic distance. For any path connecting the two stations let \(u=\max|x_1|/L\). Splitting the path at an extremal point and using the Euclidean triangle inequality gives coordinate path length at least \(2L\sqrt{1+u^2}\). Along it \(J\le1+0.30u\). Its \(h\)-length is at least \(2L\sqrt{1+u^2}/(1+0.30u)\), whose minimum over \(u\ge0\) is \(2L/\sqrt{1.09}\). The straight \(x_1=0\) route has length \(2L\), giving \(1.91565L\le d_h(O,T)\le 2L\). One choice of voltage route undershoots even the lower bound, and the other exceeds the upper bound.

The actual geodesic distance is **\(1.971287546L\)**. To see why the ray used here minimizes globally, a minimizing path exists since \(h\) is smooth, bounded above and below by constant multiples of the complete Euclidean metric. Combining its upper bound \(2L\) with the preceding length bound confines it to \(u\le0.60/0.91\). Projection onto the first two coordinates shortens a path with transverse motion in the third. Within the confinement slab, reflection of negative \(x_1\) into positive \(x_1\) increases \(J\) and reduces the optical length. With coordinates divided by \(L\), a minimizing ray therefore lies in \(0\le x_1\le 0.60/0.91\), where \(J\) increases and \(J'\) is positive and decreasing. Conservation of transverse momentum and the strict decrease of the optical index give one turning point \(s\), with identical outgoing and returning spans. If \(j_s=J(s)\) and \(w=\sqrt{j_s^2-J(x_1)^2}\), the half-span in \(x_2\) is

\[
\int_0^{\sqrt{j_s^2-1}}\frac{dw}{J'(J^{-1}(\sqrt{j_s^2-w^2}))}=1 .
\]

Both the upper limit and the integrand on their common domain increase with \(s\), so the turning point is unique. Numerical quadrature gives \(s=0.145653097\). Multiplying this integrand by \(j_s/(j_s^2-w^2)\) gives the half-length and the quoted endpoint distance. The archived code records the ray span, turning point and distance.

| \(a/L\) | Positive excursion width / \(L\) | Negative excursion width / \(L\) | Mean calibrated absolute loop voltage / \(L\) |
|---:|---:|---:|---:|
| 1/4 | 1.764940 | 2.338666 | 0.573921 |
| 1/16 | 1.765236 | 2.337226 | 0.572003 |
| 1/64 | 1.765254 | 2.337134 | 0.571881 |
| 1/256 | 1.765255 | 2.337128 | 0.571873 |
| Continuum | 1.765255 | 2.337128 | 0.571873 |

For a placement control one can compute the floating reference from all four local scalar gains at each edge midpoint. This gives \(\bar z\) on every edge, and a finest-mesh mean calibrated absolute loop voltage of \(0.571873011L\), compared with \(0.571873259L\) for the four-forward-port electronics. Both prescriptions reach the same failed path-independence test.

## Simulated cut readouts

The trial chart is \(O,R,T\), with \(R=(L,L,L)\) reached directly along the first port. The routes to \(O,R\), common threshold, and four drive readings are held identical in the two calculations. Only the route used to assign the height at \(T\) changes. The threshold interval \([-49L,49L]\) encloses all reachable heights on this chart under the declared drive cutoff. Chart admission requires at least one flag on each side and precedes task assignment. For the pair \(O,T\) the split indicator is the nominal one-bit bill if a consistent cut exists. Here it is a diagnostic of the contradictory assignments. No global routing or successful entitlement to a spectral price is inferred from these simulated flags.

Of two million proposed drives, 1,877,918 passed the radial gate. The two routes assigned different flags to \(T\) on **16,718** accepted drives, or 0.8902% at this threshold range. The corresponding exact probability at this mesh is 0.8836%. The positive excursion produced 51,025 pair splits and 69,848 chart splits. The negative excursion produced 67,743 and 83,799. Their conditional pair-split fractions were **0.730515 and 0.808399**. The raw widths after applying the homogeneous calibration were \(1.75847L\) and \(2.33462L\), with paired difference \(0.57615\pm0.00444L\) (one sampling standard error). Using identical drives and thresholds at \(J=1\) gave zero disagreements and identical pair-split counts. [Simulation code](../code/curved_rods.py) · [Sampling record and all refinements](../results/curved_rods.json)

Local rod readings can be used to reconstruct a Riemannian length by integrating their pointwise norm and taking an infimum over paths. That geometric reconstruction uses local data. It would constitute an additional rule if used to define a global endpoint bill from this apparatus. The failed cut test concerns this fixed meter and leaves other curved pricing constructions open.
