# A clock localized in all three directions

We evolve a coherent wave packet of two nearby masses on the same midpoint-link Wilson lattice used for the propagation experiment. The Gaussian in the longitudinal direction has initial standard deviation 3.5. A finite coherent superposition of transverse momenta lets us reconstruct where the clock was detected in all three directions. The readout is the phase of the local flavour interference, and the trajectory is the centroid of the measured station probabilities. [Code](../code/localized_clock.py) · [Hamiltonian](../code/curved_packet.py)

## Preparation and readout

The longitudinal period is $2\pi L$, each transverse period is $B=\pi L$, $L=32$, and $J=1+0.30\sin(x/L)$ on the curved run. The material, rest calibration and elapsed time use the units of the slab test. The two rest energies are 1.296 and 1.304. Their difference 0.008 fixes the reference beat of a homogeneous zero-momentum clock. The initial longitudinal centre is $-23$, its central momentum is 1.35, and the two transverse carrier modes are $(12,-4)\,2\pi/B$. These carrier values allow single-valued periodic states. A five-by-five grid of offsets around those modes has separable amplitude weights $1,4,6,4,1$ in each direction. The corresponding scalar envelope has amplitude proportional to $\cos^4[\pi(y-y_0)/B]\cos^4[\pi(z-z_0)/B]$. We set $y_0=-10,z_0=4$ to keep the flight well inside the readout chart. At each fibre the same locally positive-spinor prescription as the slab test prepares both masses.

An $x$ plane of the BCC lattice contains stations with both transverse integer parities equal to the longitudinal parity. The position marginals and the interference include the relative phases of all occupied transverse modes on those stations. The code sums each parity plane separately. A direct sum of spinor fields on a 32-by-32 test plane agrees with the implementation based on their matrix of overlaps. The latter evaluates the full native-site sums without a three-dimensional array of station amplitudes. The transverse momentum grid is the exact support of the prepared state. Because the hopping depends only on $x$, the dynamics preserve that support.

The main detector follows the measured centroid using a Gaussian sensitivity of standard deviation 14 in $x$ and factors $\cos^8[\pi(y-y_c)/B]\cos^8[\pi(z-z_c)/B]$ transversely. A narrower detector uses the eighteenth power in each transverse direction. The normalized fringe rate is the phase accumulated over 60 laboratory time units divided by $60\times0.008$. The nominal mass separation times the elapsed time is 0.48 radians. Nothing in either detector uses a ray, the Dirac dispersion or a predicted proper time.

The metric prediction along the experiment uses the station positions at 17 equally spaced times. A cubic spline gives their velocity, and Simpson integration gives the mean of $\sqrt{1-|\dot{\mathbf{x}}|^2/J(x)^2}$. Repeating the calculation with nine positions checks temporal quadrature. Periodic circular centroids provide an independent diagnostic for tails near the chart seam. The central-ray prediction uses only the launch parameters. A unit-rod comparison uses the same measured trajectory and the constant homogeneous value $J=1$.

## Numerical checks

At 1,024 longitudinal stations we evolved all 50 fibre and mass combinations in real space and repeated the calculation with the independent Fourier representation of the midpoint-link operator. The main fringe rates agree within $6\times10^{-16}$. For the refinements, longitudinal Fourier integers from $-144$ to $144$ carry each spinor. The fine calculations return the spinors to the full physical station grid before measuring the three position marginals or either gate. The omitted initial norm and the largest coupling from the retained modes to their omitted neighbours at sampled times are recorded for every run. The latter diagnostic is a sampled residual. The direct finite-spacing cross-check and residuals give separate checks on mode truncation. [Real-space result](../results/localized_1024_2_0.3_direct.json) · [Fourier check](../results/localized_1024_2_0.3_fourier.json) · [Fourier solver](../code/packet_fourier.py)

| Longitudinal stations | Lattice spacing | Local clock | Metric on measured trajectory | Constant unit rods on same trajectory |
| ---: | ---: | ---: | ---: | ---: |
| 1,024 | 0.196350 | 0.745666 | 0.698601 | 0.737297 |
| 4,096 | 0.049087 | 0.723770 | 0.705588 | 0.745917 |
| 16,384 | 0.012272 | 0.719691 | 0.716460 | 0.756717 |
| 32,768 | 0.006136 | 0.719069 | 0.718605 | 0.758822 |
| Continuum Hamiltonian | 0 | 0.718464 | 0.720841 | 0.761009 |

At 32,768 stations the central ray predicts 0.719334 and the narrower detector reads 0.719045. The main detector retains 47.14% of the packet with final visibility 0.999918. The measured displacement is $(31.184,21.822,-7.305)$, 2.51 times the initial three-dimensional root-mean-square radius. The largest marginal probability in the outermost tenth of any periodic coordinate is 0.050%. The circular centroids give a proper-time rate of 0.718436. Retaining nine ordinary centroid samples gives 0.718605. The packet has finite momentum width, the detector samples a portion of it, and different centroid choices can produce distinct proper-time estimates. [4,096 stations](../results/localized_4096_2_0.3_fourier.json) · [16,384 stations](../results/localized_16384_2_0.3_fourier.json) · [32,768 stations](../results/localized_32768_2_0.3_fourier.json)

The homogeneous control with 8,192 stations, identical momentum preparation, masses, detector and flight time gives a fringe rate of 0.643659, a rate of 0.634447 on the measured path and a central-ray rate of 0.639108. A finite-spacing discrepancy also occurs on a flat background. The proper-time prediction on the curved background uses the specified hopping profile and the original homogeneous calibration. [Homogeneous control](../results/localized_8192_2_0.0_fourier.json)

In the final row we evolve the same finite packet directly with the continuum Hamiltonian in the same periodic box. In the spin convention of the lattice code the longitudinal term is $-\alpha_x(Jp_x+p_xJ)/2$; the transverse term is $-J(\alpha_y p_y+\alpha_zp_z)$, and the mass term is $m\beta$. Multiplication by the sine profile connects only adjacent longitudinal modes. This calculation takes the limit in the operator before time evolution. The sampling mesh then controls only spatial readout and initial Fourier projection. Doubling its longitudinal samples from 2,048 to 4,096 changes the clock rate by $2.3\times10^{-9}$ and the centroid-based prediction by $5.2\times10^{-7}$. The finite packet reads 0.330% below the proper time of its observed centroid and 0.121% below the central-ray prediction. The change in sign of the centroid discrepancy between the 32,768-site and continuum computations shows why the closer finite-spacing match cannot be used to quote a continuum accuracy. A narrower detector in the continuum gives 0.718440. [Continuum Hamiltonian](../code/localized_continuum.py) · [First sampling mesh](../results/localized_2048_2_0.3_continuum.json) · [Refined sampling mesh](../results/localized_4096_2_0.3_continuum.json)

Run the following commands from the experiment directory to reproduce the finite real-space control or change the longitudinal resolution. Each run writes one JSON file with the station positions, detector checks and boundary diagnostics.

~~~powershell
python -B code/localized_clock.py --n 1024 --radius 2 --backend direct
python -B code/localized_clock.py --n 32768 --radius 2 --backend fourier
python -B code/localized_clock.py --n 8192 --radius 2 --backend fourier --amp 0
python -B code/localized_clock.py --n 4096 --radius 2 --backend continuum
~~~
