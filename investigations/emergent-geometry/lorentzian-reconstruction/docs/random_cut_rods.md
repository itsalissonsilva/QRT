# Three-dimensional spectral rods from a compulsory communication charge

Use the four oriented bonds of the homogeneous tetrahedral lattice. Laboratories can distinguish each port and its reverse and detect that one use of all four forward ports forms a closed path. A station reached by a word in the ports has address $n\in\mathbb Z^4/\mathbb Z(1,1,1,1)$. The service uses these graph addresses and transmission across a material interface. Its charge can be calculated without a site distance, wave velocity or Dirac matrix. It introduces a specified meter and a compulsory distribution of tasks. [Threshold trials](../code/gaussian_cut_meter.py) · [Graph routing](../code/random_cut_rods.py)

## Build the interface before assigning the task

1. Choose a finite chart $V$ of laboratories and an origin. Read one position quadrature from each of four identical independent oscillator vacua, one assigned to each port type, in equal oscillator units. The readings $Z_a$ are iid standard Gaussians. Retain a draw when $\sum_a Z_a^2\le9$. This fixed window bounds the fields and preserves rotation symmetry in the four ancillary quadratures. It requires no distribution of physical spatial directions.
2. Send the readings to the local interfaces. The height increment of a forward port is $Z_a-\bar Z$ and the reverse port has its negative. They sum to zero around the observed loop, so the height $H(n)=\sum_a n_a(Z_a-\bar Z)$ can be computed by local addition along any path. Draw a uniform threshold $t$ on a fixed interval $[-B,B]$ containing all chart heights for every retained draw. A bound obtained from graph words alone is $B=3\max_{n\in V}\|n\|_1$, since $|H(n)|\le3\|n-\bar n\mathbf1\|_2\le3\|n\|_1$. Each station has flag $\mathbf1_{H(n)>t}$.
3. Enable a trial if the interface splits the chart. Freeze it for the entire run. Only then assign a shared label $D_S(q)$ on $S\subset V$. Complete every admitted assignment. A qubit transmitted between unlike flags costs one charged transmission. Other qubit movements still use native links and take time, but carry zero price in this meter. All cross-interface channels used for the task are charged. The label registers start in product states. The fermionic reference sea is unavailable as free consumable entanglement.

This specifies controlled quantum relays on the graph, local encoded operations, flags and classical coordination. A fixed cut lasts for one independent task or an entire coding block. Start each block with product resources and reset it before a different referee draw. Thus no entanglement can be stocked under an earlier, cheaper cut or delivered after the cut changes. Routes may visit sites outside the finite chart. Flag setup and within-side communication take physical time. Requiring completion at a fixed deadline or charging every hop defines a different cost. The uncontrolled matter Hamiltonian does not select the meter. [All-hop control](three_dimensions.md)

## Minimum communication for an admitted task

For a binary shared label, the minimum is one if the cut splits $S$ and zero otherwise. A split target has Schmidt rank two across the interface. Product auxiliaries, local operations and classical messages cannot create it without quantum transmission. A transmitted qubit increases the available rank by at most a factor of two. Conversely each half of a height cut is connected on the graph. Between two high sites first execute all required steps with positive height increment, then the remaining steps. The route never falls below the smaller endpoint height. Reverse the ordering for two low sites. Between opposite sides, the steps can be ordered to cross exactly once. Prepare the label within one side, relay one coherent copy across if required, and distribute it within the second side. A $q$-valued label costs $\log_2q$ charged qubits per copy of the shared label in the split case in the asymptotic coding limit. [Five-party routing check](../results/random_cut_rods.json)

Let $W_S(Z)=\max_{i\in S}H(i)-\min_{i\in S}H(i)$. The thresholds splitting $S$ occupy an interval of length $W_S$. Splitting $S$ implies splitting $V$, giving the expected minimum charge per admitted trial

$$
C_V(D_S(q))=\log_2q\,\frac{\mathbb E W_S(Z)}{\mathbb E W_V(Z)}.
$$

A threshold drawn within each individual's chart span without weighting the draw would yield a different directional average. Permitting the sender to reject expensive flags would also change the quantity measured.

## Why these shared-label prices have a genuine spectral completion

Let $P=I-\mathbf1\mathbf1^T/4$. The instrument reads $Z\cdot Pn$. Its projected law is radial on the three-dimensional translation quotient since the four Gaussian registers and their common acceptance window are orthogonally invariant. The radial magnitude factors from the angular distribution. Thus $\mathbb E W_S$ is proportional to the Euclidean mean width of the convex hull of $P S$. For pairs, $\mathbb E|H(n)-H(m)|$ is one constant times $\|P(n-m)\|_2$. The factor cancels for all subsets. Assign one primitive reference bond length $a$ in a reference chart and transport the resulting units by the measured chart-width ratios. Then

$$
d_{\rm rod}(n,m)=a\,\frac{\|P(n-m)\|_2}{\|Pe_1\|_2}
               =\frac{2a}{\sqrt3}\|P(n-m)\|_2 .
$$

The meter supplies the operational shared-label prices. The Euclidean spectral-flat theorem then gives a normalized genuine spectral point on each finite chart realizing all these prices, with compatible calibrated restrictions. The working meter has no demonstrated equality to that point on arbitrary multipartite tensors. An average of log cut ranks would generally fail additivity on coherent direct sums. The mean-width theorem supplies the additional extension step. The earlier manuscript identified the mean-width target and asked for a physical averaging mechanism. [Spectral-flat theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) · [Manuscript discussion](../../../../manuscripts/geometry-of-relationships/source/sections/s5_curvature.tex)

Exact finite-chart spectrality here concerns expectation values for ideal continuous quadratures. Finite resolution and shot count affect an implementation. The iid registers and the compulsory charge are design choices. They establish one physical prescription compatible with the spectral geometry and leave dynamical selection of the prescription open.

## Discrete meter and falsification tests

Draw $M$ signed labels from the eight equally likely graph ports. Let $Z_a$ be the forward-minus-reverse count of type $a$ divided by $\sqrt M$. Use the same height, threshold and billing rule. Its covariance is $I/4$. The multivariate central limit theorem and bounded second moments give convergence of the expected widths on each finite chart to those of a radial Gaussian. In the ten pair tests with one-bond calibration the largest deviation from the Dirac spatial length drops from 18.35% at $M=1$ to 0.0163% at $M=1024$. Nevertheless, at $M=1024$ one translated quadrilateral has diagonal-square sum exceeding side-square sum by 0.001302 bond lengths squared. Thus this discrete version lacks a full-family genuine spectral completion at that finite setting. The continuous-quadrature version has the radial distribution exactly. [Convolution and quadrilateral control](../results/random_cut_rods.json)

With biased port probabilities $(.55,.15,.15,.15)$ and symmetric signs, the largest pair discrepancy is 42.28% even after one-bond calibration. Holding the matter Hamiltonian fixed while changing the meter can change the reconstructed rods. Independent simulations sample the binary bills themselves and route shared labels along explicit native edges. [Continuous-quadrature bills](../results/gaussian_cut_meter.json) · [Discrete trials and routes](../results/random_cut_rods.json)

## Comparison with the independent matter Hamiltonian

The four port spin vectors of the homogeneous Wilson–Dirac Hamiltonian are the rows of $E$ with entries $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$ and $(-1,-1,1)$. Their trace Gram obeys $EE^T=4P$. In the chart $x=E^T n$ the continuum matter dispersion is isotropic and $\|\Delta x\|_2=2\|P\Delta n\|_2$. Therefore the meter gives exactly $\|\Delta x\|_2/\sqrt3$ in primitive bond units at every orientation. In three independent primitive coordinates its Gram has diagonal one and off-diagonal $-1/3$. A clock fixes the speed normalization. Agreement uses tetrahedral label symmetry in two separately specified parts of the experiment. Charging all hops on this same graph fails. [Native band](three_dimensions.md) · [Clock comparison](dirac_clock.md) · [Vacuum wedge](dirac_wedge.md)
