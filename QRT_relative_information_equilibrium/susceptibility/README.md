# Fixed-geometry susceptibility of the occupied geometry field

In the thermal active Wilson flavor, the matter-plus-collar functional has a nonzero response to stationary variations preserving the native rods, volume, particle number and mean energy. This experiment measures the largest linear response in a specified five-dimensional span per unit statistical displacement. It also fixes an additional band charge and tests a family that preserves cubic symmetry.

## Detector, states and cost

Use the same connected BCC geometry as the native thermal test at \(\beta=2\). Each specimen has period \(L=32\) or 40 in material units and \(N=L^3/4\) physical stations. The central radius 2.6 and unit resolution give 14 inner and 38 outer shell stations. The inactive flavor and test port remain empty. The fixed onsite dressing preserves both the full-system relative entropy and the complete regional information. The central matter entropy and the separated matter-only mutual information have zero derivative on this ensemble. All measurements below therefore apply to \(E_\epsilon\) and to \(S(M_D)+E_\epsilon\). [Native model and region construction](../native/stationarity.py)

Let \(h(k)\) be the four-component Wilson symbol with energies \(\pm e(k)\), each twice degenerate. Vary the active covariance as \(C_t=C_0+t h(k)\sum_i c_i f_i(k)\), using \(f_i=\cos(d_i k_x)\), \(d_i=4,6,8,10,12\). These commuting, finite-range bilinears specify different stationary ensembles. Both signs of \(t\) preserve valid occupations near zero. Their real-space kernels vanish onsite and on all native nearest-neighbor edges, which fixes the rod operator's entire two-site covariance even at finite \(t\). Number conservation follows from the traceless symbol. Mean energy is fixed because the \(k_x\) harmonics of \(e^2\) have order at most two. All statements refer to expectation values of the charges unless a distribution is explicitly specified.

Write \(p(k)=[1+\exp(\beta e)]^{-1}\). The statistical cost is the relative entropy of the full states per physical station. For these commuting variations its Bogoliubov–Kubo–Mori metric is
\[
 \frac{D(\rho_t\Vert\rho_0)}{N}
 =\frac{t^2}{2}c^\mathsf{T}G c+O(t^3),\qquad
 G_{ij}=4\left\langle\frac{e^2 f_i f_j}{p(1-p)}\right\rangle_k .
\]
The four counts spin and both conjugate energy branches. The normalized momentum average can use the complete cube, which covers each physical momentum four times. At finite \(t\) the code computes the full Bernoulli relative entropy at each momentum. For a total cost \(D\) on the entire sample the quoted susceptibility is divided by \(\sqrt N\). The per-station convention permits comparing the same local detector on two boxes with global translation-invariant changes.

## Gradient and optimal directions

The entropy gradient on each actual shell is \(\mathrm{tr}[\log((1-C_Z)/C_Z)\delta C_Z]\), evaluated from its restricted covariance. Combining the inner, outer and union gradients gives \(g_i=\partial_{t_i}E\). Normalize the directions by \(c^\mathsf T G c=1\). Cauchy–Schwarz gives the sharp response in this span,
\[
 \chi=\sqrt{g^\mathsf{T}G^{-1}g}.
\]
For the charge \(Q_4=\mathrm d\Gamma[h(k)\cos(4k_x)]\), write \(a_i=\partial_i\langle Q_4\rangle/N=4\langle e^2\cos(4k_x)f_i\rangle_k\). Imposing \(a^\mathsf Tc=0\) replaces \(\chi^2\) with
\[
 \chi_\perp^2=g^\mathsf TG^{-1}g-
 \frac{(a^\mathsf T G^{-1}g)^2}{a^\mathsf T G^{-1}a}.
\]
The same calculation was repeated for the cubic-invariant harmonics \(f_i=[\cos(d_i k_x)+\cos(d_i k_y)+\cos(d_i k_z)]/3\), with a freshly evaluated cost matrix and direct shell restrictions. For this family fixing the charge for the \(x\) direction fixes its \(y,z\) counterparts as well.

| Family and constraints | \(\chi\), \(L=32\) | \(\chi\), \(L=40\) |
|---|---:|---:|
| Axial, rods, number and energy fixed | 0.02735691 | 0.02735691 |
| Axial, also \(Q_4\) fixed | 0.00295584 | 0.00295584 |
| Cubic invariant, rods, number and energy fixed | 0.04684278 | 0.04684278 |
| Cubic invariant, also \(Q_{4,x},Q_{4,y},Q_{4,z}\) fixed | 0.00512034 | 0.00512034 |

The unnormalized gradient on either family is \((0.088826071,0.001132854,-0.000008551,0,0)\). The last two tangents cannot enter a covariance on these finite masks owing to their support. They can contribute to the minimum cost for a prescribed combination of observed changes. In the axial basis \(a=(21/16,5/32,0,0,0)\). One simple exact extra-charge-preserving choice is \(T_6-(5/42)T_4\), whose information derivative is about \(-0.00944\) before cost normalization. The four native edge-compression changes were below \(2\times10^{-16}\). Central differences of actual entropies along the optimizer agree with the analytic variation. For the unconstrained axial direction at period 40 and \(t=10^{-5}\), the measured central slope was 0.027356910 and the positive-step relative entropy per station was \(4.9999982\times10^{-11}\), against the quadratic prediction \(5.0\times10^{-11}\).

This establishes an ensemble susceptibility within the tested commuting span. It leaves open what directions a microscopic equilibration protocol can generate. Isolated dynamics conserves all mode occupations in the free active sector. Maintaining one more band charge constrains part of this response. Maintaining every mode occupation excludes the entire ensemble variation tested here.

Run the following from this directory with NumPy, SciPy and threadpoolctl. The native stationarity module and its microscopic Hamiltonian dependencies use the workspace's original relative paths.

~~~powershell
python -B response.py
~~~

[Numerical implementation](response.py) · [Gradients, cost matrices, maximizing directions and finite perturbations](results.json)
