# Matter propagation and a moving internal clock

An oblique massless beam and a massive two-flavour clock traversed a region with a sinusoidal hopping profile. The static metric inferred from the tangent rod law predicts bending in this region and gives the proper time accumulated by the clock. Both measurements use the four-spinor lattice Hamiltonian. The comparison ray is integrated separately. These observations concern the specified matter dynamics and the spatially local rod law. Whether the original apparatus can price two distant stations is a separate integrability question.

## Specimen, clock and independent predictions

The four positive microscopic bonds have the Cartesian displacements $a e_v$ with $e_v=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. Give each undirected bond the amplitude $J(x_{\rm mid})=1+0.30\sin(x_{\rm mid}/32)$. Divide the spatial hopping generator by four to use the time unit in which the homogeneous massless speed is one. The discretized Hamiltonian scales as $1/a$ with the spacing. The Wilson coefficient is $r=1/2$. The forward bond block in the single-particle Hamiltonian is

$$
H_{u,u+ae_v}=\frac{J(x_{\rm mid})}{8a}\big(i\alpha\cdot e_v-r\beta\big).
$$

The backward block is its adjoint. The on-site term is $\beta[m+r\sum_{\rm eight\ incident\ bonds}J/(8a)]$, so the Wilson terms form a weighted graph Laplacian. Rest masses are spatially constant. At flat zero momentum the two rest energies differ exactly by the prepared splitting. The principal symbol of the continuum spatial Hamiltonian is $-J(x)\alpha\cdot p$. Midpoint ordering supplies the Hermitian derivative term. The characteristic cone and leading massive Hamilton–Jacobi equation correspond to

$$
ds^2=-dt^2+J(x)^{-2}(dx^2+dy^2+dz^2),\qquad
E^2=m^2+J(x)^2|p|^2.
$$

The independently integrated ray equations are $\dot{\boldsymbol r}=J^2p/E$, $\dot p_x=-JJ'|p|^2/E$, and $\dot p_y=\dot p_z=0$. The predicted proper-time rate for a massive ray is $m/E$. The static Hamiltonian conserves $E$. A second prediction uses the measured path and $\sqrt{1-|\dot{\boldsymbol r}|^2/J(x)^2}$. The amplitudes, masses, momenta, detector widths, laboratory units and flight times are fixed before comparing. One flat speed calibration suffices for every run.

The spin connection can also be identified for this profile. In the conformal spin frame for $h=J^{-2}\delta$, the three-dimensional spatial Dirac operator is $D_h=J^2 D_0 J^{-1}$. Multiplication by $U=J^{-3/2}$ maps the spatial volume norm to the lattice counting norm. Therefore $U D_h U^{-1}=J^{1/2}D_0J^{1/2}=(JD_0+D_0J)/2$, precisely the Hermitian continuum limit of the midpoint bonds for the sign convention of the flat operator $D_0$. The static time leg contributes no additional lapse or extrinsic-curvature term. This identification uses the common isotropic spatial profile. [Conformal spinor transformation, Proposition 2.1](https://ammann.app.uni-regensburg.de/preprints/comin/comin.pdf#page=8)

## How the readouts work

The beam starts at $x=-23$ with longitudinal Gaussian probability width $3.5$, central momentum $(1.35,0.72,-0.28)$ and zero initial transverse displacement. A local positive-energy spinor at the central momentum and local hopping defines the polarization across the packet. The two flavours have masses $1.3\pm0.004$. Their interference is normalized by the independent rest splitting $0.008$. The same experiment with zero mass measures the null trajectory. The periodic longitudinal box has length $2\pi\,32$ and the flight duration is $T=60$.

Position in the inhomogeneous direction is the density centroid. Transverse momentum is sharp in this test, so individual beam states are extended in $y,z$. The two transverse displacements are the native transverse currents integrated through laboratory time, as for the centre of an increasingly broad beam. The current operators are obtained by differentiating the bond Hamiltonian with respect to a uniform spatial twist. A Gaussian detector centred at the observed longitudinal centroid weights local flavour coherence. Its standard deviation is four initial packet widths. The unwrapped difference of initial and final phases gives the Ramsey frequency. The detector position does not enter the ray calculation.

## No-fit measurements

| Longitudinal lattice sites | Massless endpoint error | Massive endpoint error | Moving/rest Ramsey rate | Proper-time rate on the measured path |
|---:|---:|---:|---:|---:|
| 1,024 | 7.040% | 4.170% | 0.747381 | 0.699033 |
| 8,192 | 0.509% | 1.298% | 0.723273 | 0.713813 |
| 16,384 | 0.449% | 0.646% | 0.722008 | 0.717820 |
| 32,768 | 0.434% | 0.359% | 0.721400 | 0.719960 |
| 131,072 | 0.430% | 0.309% | 0.720955 | 0.721624 |

Errors are norms of final displacement residuals divided by the predicted displacement norm. The massless ray ends at $(23.2892,34.8291,-13.5447)$ and the pointlike massive ray ends at $(8.4166,20.9558,-8.1495)$. Their finest measured positions are $(23.0349,34.8004,-13.5481)$ and $(8.3213,21.0109,-8.1953)$. The massive point ray predicts a moving/rest rate of 0.721342. On the finest lattice the fringe rate differs by −0.054% from this point-ray value and by −0.093% from the metric integrated along the measured beam. Keeping homogeneous rods throughout the same measured trajectory would give 0.761057. The detector retained 92.33% of the beam response with visibility 0.999915. Halving its width gives a frequency ratio of 0.721064. Integrating over the entire beam gives 0.719940. [Dense time series and resolution controls](../results/curved_packet_refinement.json)

A finite-width beam samples a range of momenta and local amplitudes. Refining $a$ alone leaves that averaging in place. Preparing the same finite width with zero central momentum gives a rate of 0.99315 and very small centroid motion. The mathematical rest calibration uses the independent flat zero-momentum gap. [Direct lattice runs, flat specimens, mass-splitting and width controls](../results/curved_packet.json)

## Numerical checks

The baseline implementation constructs a sparse, Hermitian nearest-neighbour site matrix on the full longitudinal box at fixed transverse Fourier momentum. In a uniform specimen it checks the matrix and all three currents on a plane wave against the exact Wilson symbol and its derivatives. The 1,024- and 2,048-site baseline runs exponentiate the full site matrix.

For larger grids the sinusoidal midpoint modulation gives an exact Fourier representation in which each longitudinal momentum $k$ couples only to $k,k\pm1/32$. For a shift $\ell$ the sine hopping symbol is evaluated at $k+\ell/2$. The Wilson site diagonal contains the corresponding $\cos(a\ell/2)$. The code retains 289 longitudinal modes, checks the omitted initial norm and measures the source into the first excluded modes throughout propagation. A second calculation keeps 369 modes. At 16,384 sites the two cutoffs agree in Ramsey rate within $2\times10^{-14}$. At 1,024 sites and the same time cadence, the real-space and restricted calculations agree in velocity, position and Ramsey rate within $2.2\times10^{-14}$. The dense current checks use 257 laboratory times. Doubling the time resolution changes the finest integrated proper-time rate by less than $10^{-8}$.

Subsampling the smooth field for the detector leaves the physical bond matrix elements at spacing $a$. Native currents use the spectrally translated field at $x+a$, including the midpoint conductance. The 512-node detector grid resolves the Fourier modes in the retained field bilinears without alias at zero frequency. At 1,024 detector nodes the finest Ramsey ratio changes by less than $10^{-12}$. The Gaussian detector integrates these reconstructed wave functions numerically. [Real-space matrix and readouts](../code/curved_packet.py) · [Fourier representation](../code/packet_fourier.py) · [Fine-spacing experiment](../code/curved_packet_refinement.py)
