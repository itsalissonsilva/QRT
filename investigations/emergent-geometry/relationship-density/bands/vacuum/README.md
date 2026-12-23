# Mutual information across a collar of fixed proper thickness

Two parallel slabs of the microscopic BCC Dirac sea share a nonzero density of information per proper area. We hold their proper widths and separation fixed, use the rods to select lattice layers, and calculate the three entropies \(S(A),S(B),S(A\cup B)\) from the state. For slab and collar widths all equal to one, the finest calculation gives \(I(A:B)/(2A_{\rm proper})=0.0063562,\ 0.0063642,\ 0.0063686\) nats per unit proper area at uniform gains \(0.8,1,1.2\). The collar thickness is a physical input to this observable.

## State and regional measurement

Use the exact negative-energy ground-state projector \(P_-(p)=[1-H_0(p)/E_0(p)]/2\) of the four-component Wilson band with \(r=1/2\). A positive, homogeneous gain multiplies the massless Hamiltonian by \(j\), preserving this entire projector. This also preserves the equal-time vacuum throughout the microscopic homogeneous time-dependent sharp drive, since all the Hamiltonians are proportional to \(H_0\). Take [100] slabs of proper width \(W\), separated by a proper gap \(D\). Each has \(n=jW/a\) layers and the collar has \(jD/a\) layers. The layer faces are drawn halfway between neighboring stations. All chosen dimensions are commensurate. The same \(W,D\) define every gain comparison.

The slabs are infinite in the transverse thermodynamic limit. At given \(q_y,q_z\), Fourier transform the projector in \(k_x\) and restrict the resulting covariance to the two slabs. The occupation eigenvalues of the restricted covariance give the von Neumann entropy through the binary entropy function. We integrate the half-mutual information per transverse momentum over the entire surface Brillouin zone \([-\pi/2,\pi/2)^2\) in dimensionless momentum \(q\). There is one such transverse state per area \((2\pi a)^2/d^2q\), with the full spinor multiplicity included in the integrand \(m\). Thus

\[
 \frac{I(A:B)}{2A_{\rm proper}}
 =\frac{j^2}{(2\pi a)^2}\int m(q)\,d^2q,\qquad
 m(q)=S_q(A)-\tfrac12 S_q(A\cup B).
\]

The computation uses a finite antiperiodic longitudinal circumference of 48 slab widths. This avoids choosing an occupation for a zero mode. It includes the remote periodic image of the collar. Doubling the circumference provides a check of that effect. The collar protocol is a two-region information measurement. Its relation to mutual-information regularization of entanglement and the free-fermion covariance formula both predate this test. [Peschel, correlation-matrix method](https://arxiv.org/abs/cond-mat/0212631) · [Casini, Huerta, Myers and Yale, mutual-information regularization](https://arxiv.org/abs/1506.06195)

## Numerical results

All entries are nats per proper area of one facing plane, with \(W=D=1\). The reference is the same-spacing \(j=1\) result. The large-transverse-area limit is built into the calculation. A finite wrapped specimen also has two possible routes around the longitudinal ring.

| \(a\) | \(j=0.8\) | \(j=1\) | \(j=1.2\) | Largest relative deviation from flat |
| ---: | ---: | ---: | ---: | ---: |
| 0.2 | 0.008175 | 0.007227 | 0.006401 | 13.11% |
| 0.1 | 0.006153 | 0.006180 | 0.006229 | 0.79% |
| 0.05 | 0.006291 | 0.006322 | 0.006339 | 0.49% |
| 0.025 | 0.006356 | 0.006364 | 0.006369 | 0.13% |

In the continuum, dilation invariance of the massless vacuum predicts \(I/(2A_{\rm proper})=W^{-2}F(D/W,L_x/W)\) in this wrapped geometry. The ratios are fixed across gains, so the continuum comparison carries no adjustable coefficient. The finite-spacing approach is appreciable when a slab is only four to six layers wide. Keeping **material** slabs and collars fixed gives an exact control. The covariance and all three entropies then stay identical for every \(j\), and division by the proper area gives a factor \(j^2\).

At \(j=1\), \(a=0.05\), \(W=1\), changing \(D\) from 0.5 to 1 to 2 gives densities 0.034025, 0.006322 and 0.000902. A universal microscopic entropy coefficient cannot be read off these numbers without an independent physical justification for the collar and region.

At fixed transverse momentum the Clifford symbol uses the longitudinal kinetic matrix, one transverse kinetic matrix, and the Wilson matrix. It splits into two Pauli blocks related, up to a spin rotation, by longitudinal reflection. Reflection preserves the entropy of one slab and of the symmetric union. Directly diagonalizing the original four-component restricted covariances at five transverse momenta checks the reduced implementation to \(8.2\times10^{-14}\) nats in half the mutual information. Across thicknesses 4, 12 and 48, increasing transverse quadrature changes the density by at most 0.0051%, and doubling the longitudinal circumference changes it by less than 0.0009%. As a separate infrared check, at \(q_y=q_z=0\), \(n=48\), the lattice value is 0.0963607. For the two continuum massless Dirac blocks on the same ring the equal-interval chord-length formula gives \(\frac13\log[\sin^2(2\pi/48)/(\sin(\pi/48)\sin(3\pi/48))]=0.0963717\). [Full numerical results](results.json) · [Free Dirac interval correlations](https://arxiv.org/abs/0903.5284)

## What carries the correlation

Every controller Bell pair in the sharp state is confined to a nearest-neighbor bond, whose [100] projection spans one material layer. The intervening collar includes at least four empty layers in these comparisons, so no single pair has one endpoint in each slab. Since independent bonds are prepared in a product and the sharp state factorizes between controllers and matter, the complete two-slab information obeys exactly

\[
 I(C_A M_A:C_B M_B)=I(M_A:M_B),\qquad I(C_A:C_B)=0 .
\]

The complete system therefore supplies a positive proper-area density for this finite-resolution two-region experiment, entirely from its matter correlations. Subtracting the matter contribution leaves zero. A single slab separately has half-pairs with positive entropy across its own boundary. This test neither measures the entropy of those half-pairs at fixed material cut nor establishes a shared-lapse response on a curved ball.

Reproduce from the workspace root with Python and NumPy.

~~~powershell
python -B investigations/emergent-geometry/relationship-density/bands/vacuum/slabs.py
~~~
