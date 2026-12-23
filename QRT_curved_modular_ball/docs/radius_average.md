# Uniform proper-radius control for the leading modular response

At \(P=T=32\) choose \(R\) uniformly on \([3.7,4.3]\). Fix the 16 spinor probes at nominal \(R_0=4\), with the same scalar/p-wave envelopes as the main experiment and width 0.80. Their entire support lies inside the smallest ball for every amplitude. The probes, averaging interval, signed amplitudes \(A=\pm0.01,\pm0.02,\pm0.04\), polarizations and normalization are fixed before the calculation. The experiment measures a family of balls. Its averaged generator is a diagnostic across regions.

## Quantum measurement

Each site's proper distance comes from short-pulse rod tomography, the local spatial metric, and geodesic integration. For every \(A\) we construct one actual negative-energy covariance restricted to the union of stations reached by \(R=4.3\). Between successive distinct station distances the ball's station set is constant. On each interval, diagonalize the covariance restricted to that set, take its regulated modular logarithm, compress to the same interior probes \(Q\), and weight by the interval width. Thus
\[
\overline M(A)=\frac1{0.6}\sum_j (R_{j+1}-R_j)
  Q^\dagger\log[(1-C_j)/C_j]Q .
\]
The interval sum integrates exactly in \(R\) for the reconstructed distances, up to the stated numerical precision. The Regge construction converges to these distances as its virtual simplicial mesh is refined. A station's entry at a single radius has zero measure in this average. At nonzero \(A\), symmetry-related flat shells may split and intermediate subsets may have different modular operators. The two one-sided differences and their symmetric mean are recorded independently to distinguish that effect from ordinary smooth variation. [Rod distances and Regge construction](rod_ball.md) · [Script](../code/radius_average.py)

## Geometric prediction

For the same radius interval the derivative of the local proposal, compressed to the probes, is averaged by Gauss quadrature:
\[
  \overline M'_{\rm geo}=\pi\left\langle
  Q^\dagger\left(\{W'_0(R),H_0\}+\{W_0(R),H'_0\}\right)Q\right\rangle_R.
\]
\(W_0\) is the diagonal flat geometric lapse. The signed first variation \(W'_0\) includes the geometric boundary motion through the independent shape-derivative Green function. \(H'_0\) is the exact derivative of the affine-in-amplitude microscopic hopping matrix. A second calculation divides the lapse by the independently predicted mean proper boundary slope before taking the derivative. Both predictions use the same quantum probes and include the absolute \(2\pi\) normalization. The Gauss comparison uses 12 and 20 nodes. [Geometric first variation](geometric_lapse.md)

## Measured response

The difference below is \(\|M'-G'\|_F/\|G'\|_F\); the direction cosine uses the real Hilbert–Schmidt inner product. The primary row uses the symmetric difference at \(A=\pm0.01\).

| Comparison | Quantum norm | Geometric norm | Relative difference | Direction cosine |
|---|---:|---:|---:|---:|
| Flat averaged generators, both normalizations | 29.69671 | 27.36264 | 8.605% | 0.999941 |
| Curvature response, fixed \(\lambda=2/R\) | 1.98334 | 6.22065 | 69.606% | 0.967827 |
| Curvature response, unit mean boundary slope | 1.98334 | 1.70883 | 28.141% | 0.977003 |

The symmetric quantum norm is 1.98336 at step 0.02 and 1.98342 at 0.04. The one-sided norms at step 0.01 are 1.94595 and 2.02197. Their matrix difference is 6.29% of the symmetric norm. These are finite-system signed derivatives with the fixed degeneracies of the digital ball; the two one-sided limits need not coincide. At \(A=0\) the averaging interval contains three distinct constant-region intervals, rising to six at every nonzero amplitude tested. Changing the occupancy regulator among \(10^{-10},10^{-12},10^{-14}\) leaves the symmetric derivative unchanged at printed precision. The two geometric quadratures agree to \(2.5\times10^{-16}\) relative. The maximum smooth-versus-pulse-rod distance difference over the sampled stations is below \(5\times10^{-7}\).

Radius averaging gives a curvature response largely along both independently predicted directions. Its magnitude is much closer to the unit-slope prediction. A finite discrepancy remains with both normalizations. [All P32 shell intervals, projected matrices, regulators, and signed comparisons](../results/radius_average.json)

## Scaled radius window at a second resolution

At \(P=T=40\) use \(R_0=5\), the uniformly weighted interval \([4.625,5.375]\), and exactly the same dimensionless probe preparation. All three lengths increase by \(40/32\) in native lattice units. The P40 results at \(A=\pm0.01\) are:

| Comparison | Quantum norm | Geometric norm | Relative difference | Direction cosine |
|---|---:|---:|---:|---:|
| Flat averaged generators | 31.60185 | 29.79132 | 6.209% | 0.999924 |
| Curvature response, fixed \(\lambda=2/R\) | 1.32007 | 6.75207 | 81.283% | 0.965520 |
| Curvature response, unit mean boundary slope | 1.32007 | 1.83755 | 34.511% | 0.972300 |

At step 0.02 the normalized direction cosine is 0.972309 and the relative difference is 34.476%. The ratio of measured to unit-slope derivative norms moves from 1.161 at P32 to 0.718 at P40. The consistency of the direction across these two resolutions is stronger than the evidence for convergence in magnitude. This comparison concerns the radius-averaged probe matrices and leaves the continuum limit and equality of individual regional operators open. Reproduce both datasets with \(\texttt{python -B code/radius_average.py --period 32}\) and \(\texttt{python -B code/radius_average.py --period 40}\). [All P40 measurements](../results/radius_average_P40.json)
