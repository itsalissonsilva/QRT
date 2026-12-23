# Does the relational entropy functional inherit equilibrium in the Wilson control?

It need not. At a thermal reference of the native BCC Hamiltonian in a fixed flavor and empty-port sector, there is a family of stationary states with exactly fixed mean energy, particle number, rod prices and proper ball volume. The total von Neumann entropy is stationary. The derivative of \(S(M_D)+E_\epsilon\) is strictly positive for sufficiently small positive inverse temperature. A separate calculation tests a curvature-changing tangent in the previously studied zero-temperature sector.

## A stationary variation at fixed rods

Use the massless Wilson symbol \(h(k)\), including its assigned Wilson onsite term, and the existing on-site dressing that couples a geometry flavor to the matter bits. Let the probe port and the flavor orthogonal to a chosen uniform flavor be empty. These conditions specify an invariant sector. On this sector undoing the physical dressing gives a four-component fermion Hamiltonian plus independent on-site Bell-projector Hamiltonians. Use a Gibbs state at inverse temperature \(b>0\) and zero chemical potential for the entire sector, including the spin pairs. Half filling denotes the mean occupation. The following \(b\) is an inverse temperature. [Microscopic Hamiltonian](../../../emergent-geometry/stationary-scaling/control/README.md)

Set the covariance of the active geometry flavor to
\[
 C_t(k)=C_0(k)+tT(k),\qquad C_0=(1+e^{b h})^{-1},\qquad T(k)=\cos(4k_x)h(k).
\]
Keep the on-site pairs in their original Gibbs states and restore the same local dressing. Both signs of sufficiently small \(t\) give physical Gaussian states on the active flavor by \(0<C_0<1\). Every state is stationary since \([T,h]=0\). The mean energy variation per station is \(4\langle \cos(4k_x)\varepsilon(k)^2\rangle=0\), where \(\pm\varepsilon(k)\) are the doubly degenerate eigenvalues of \(h(k)\). The trigonometric polynomial \(\varepsilon^2\) has axial degree at most two. Number is fixed because \({\rm tr}\,T(k)=0\). Both constraints hold at finite \(t\). Since the reference is Gibbs on its support, \(S_{\rm all}(0)-S_{\rm all}(t)=D(\rho_t\|\rho_0)\).

The perturbation shifts the hopping kernel by \(\pm4a\) along \(x\). Its two-station compression vanishes on every native rod, including the complete onsite blocks. All four RMS gains therefore retain their independently measured values. The uniform reference flavor polarization is selected for gain one before evaluating any entropies. The reconstruction is flat throughout, so proper volume, area and spectral curvature are fixed even at finite \(t\).

Each physical matter bit is tracial, including at finite spin temperature. In the undressed state each on-site spin pair has a tracial one-bit reduction. The physical dressing is controlled by the matter bit and acts on geometry parity. In the trace over its partner spin, all off-diagonal matter branches vanish, and conditioning on any string of bit values leaves a unit-trace geometry density matrix. The matter-only regional state is therefore exactly a tensor product of tracial bits and vacuum ports. With \(D\) the central ball, \(S(M_D)=|D|\ln 2\) and \(I(M_-:M_+)=0\). The local dressing factors across the separated whole-station regions. Their full mutual information reduces exactly to the active Wilson field.

The deformation changes a specific conserved quadratic charge. In the undressed variables \(Q_T=f^\dagger T f\) has finite range and commutes with \(H\). Its expectation derivative per station is
\[
 \frac{1}{N}\frac{d\langle Q_T\rangle}{dt}
 =4\langle\cos^2(4k_x)\varepsilon(k)^2\rangle=\frac{21}{16}.
\]
The cube average of \(\varepsilon^2\) is \(21/32\). The on-site dressing transports this charge to the physical variables. One preparation is to equilibrate the active band with a commuting source and remove it before observation. To first order its one-body Hamiltonian is \(h_t=h-4t T\cosh^2(b\varepsilon/2)/b+O(t^2)\), obtained from \(b^{-1}\log[(1-C_t)/C_t]\). This source has rapidly decaying couplings since the multiplier is analytic in the finite-range \(h\). The tangent changes preparation weights. An isolated unitary commuting with \(H\) leaves the original Gibbs state invariant. Holding the occupation of every conserved mode fixed would remove this tangent, as would holding \(Q_T\) fixed. These are substantive restrictions on the class of preparations.

## Finite lattice calculation and an exact coefficient

In units \(a=1\), center a ball of radius \(2.6\) on a BCC station. Take gap and shell thickness both one. The ball contains 15 stations. The two shells, with radial endpoints \(1.1,2.1,3.1,4.1\), contain 14 and 38. These detector masks stay exactly fixed. For a mask \(X\), the active-flavor entropy derivative is \({\rm tr}\{K_X T_X\}\), with \(K_X=\log[(1-C_{0,X})/C_{0,X}]\). Subscripts denote compression to the mask, and lower-case traces are one-body traces. [Gaussian regional density matrices](https://arxiv.org/abs/cond-mat/0212631)

| Period | Inverse temperature | \(d[S(M_D)+E_\epsilon]/dt\) in nats |
|---:|---:|---:|
| 16 | 2 | 0.08882568 |
| 24 | 2 | 0.08882607 |
| 24 | 3 | 0.23591515 |

For the middle run the inner, outer and joint derivatives are \(-0.05483695,-0.05998030,-0.29246939\) nats. Taking half the first two minus half the third gives the middle entry. Central differences at steps 0.004 and 0.002 give 0.08882221 and 0.08882510. The same positive displacements lower the global entropy per station by \(8.6650\times10^{-5}\) and \(2.1671\times10^{-5}\) nats, respectively, as expected at second order. All four rod readings are one at each measurement.

There is also a finite lattice proof independent of numerical matrix logarithms. Expansion of the Fermi factor and the restricted logarithm gives
\[
 K_X=b h_X+\frac{b^3}{12}\big[h_X^3-(h^3)_X\big]+O(b^5).
\]
The linear term has zero trace against \(T_X\) by range. For \(X\) the inner shell, outer shell and their union, multiply \(h\) by 16 and \(T\) by 32. In these units the traces of \([h_X^3-(h^3)_X]T_X\) are the integers \(-14144,-17408,-73984\) after multiplication by \(16^3\,32\). The script generates all three-step paths from the onsite kernel and the eight signed BCC neighbor hops. Thus
\[
 \left.\frac{d}{dt}[S(M_D)+E_\epsilon]\right|_{0}
 =\frac{221}{16384}b^3+O(b^5).
\]
The finite masks and the finite perturbation range keep the path count independent of the box once periodic images are out of reach. This proves exact nonstationarity at sufficiently high finite temperature in this specified sector. The vacuum gravitational equation concerns a more restricted reference state and class of variations. At this thermal reference every area term in the proposed balance vanishes, so the entire statistical slope would enter the additional-information remainder.

## A curvature-changing comparison at zero temperature

We used the previously reconstructed localized standing profile at \(R=24a\) as the microscopic input and recomputed the plane integral and negative-energy spherical-shell partial waves at \(R/\epsilon=4\). No entropy coefficient entered the texture or the proper-volume compensation. The fixed-material Wilson entropy is even under reversing the flavor rotation. For the proper central ball, the uniform compensation makes both the integrated material gain variation and the angular mean of the central boundary velocity vanish at first order. The material count, averaged uniformly over lattice registrations or represented by a homogeneous continuum density, has zero derivative. Hence the moving central matter term \(\ln 2\,\delta |D|\) vanishes in this protocol. On an individual finite specimen the station count is piecewise constant.

| Radial cells per gap | Normalized differencing step | \(dE_\epsilon/d\theta\) | \(\eta_\epsilon\,dA/d\theta\) | Difference |
|---:|---:|---:|---:|---:|
| 8 | 0.0125 | +0.00206087 | +0.00222902 | −0.00016815 |
| 12 | 0.0125 | +0.00207330 | +0.00224135 | −0.00016805 |
| 12 | 0.00625 | +0.00207328 | +0.00224135 | −0.00016807 |

Derivatives are nats per radian of the **microscopic** mixing angle \(\theta\). The differencing step acts on the normalized interface displacement, and the code converts the measured slope back to \(\theta\). Direct quadrature of \(-\frac12\int_D w\,\dot R^{(3)}dV\) gives \(0.02205622617\) in units of \(R^2\) per radian, matching the area slope. The measured derivative of \(S(M_D)+E_\epsilon\) is consequently nonzero at the stationary reference in the tested continuum sector. This second calculation uses moving proper shells, an empty propagating matter port, and a curvature-carrying eigenstate deformation within the degenerate band. It does not represent a coupled matter–gravity variation preserving the original flavor preparation. [Microscopic waveband and stationary-sector scope](../../../emergent-geometry/collective-geometry/dirac_shell/waveband.md) · [Detector and partial-wave regulator](../../../emergent-geometry/collective-geometry/dirac_shell/README.md)

Run the [solver](stationarity.py) from the workspace root with Python, NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/statistical-mechanics/relative-information/native/stationarity.py
~~~

[Integer path counts, numerical entropy slopes, finite differences and curved reruns](results.json)
