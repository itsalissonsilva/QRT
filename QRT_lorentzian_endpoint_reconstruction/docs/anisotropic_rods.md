# Three-dimensional endpoint rods under anisotropic hopping

A four-port meter with a floating reference yields genuine shared-label prices proportional to Dirac travel distance for **every homogeneous positive set of tetrahedral hopping strengths** in the specified model. It uses four locally calibrated amplitudes and the elementary closed port loop. No signal velocity, Fourier-band measurement or reconstructed metric enters the controller. This is a particular service with a constitutive choice: each port has resistance proportional to the inverse of its hopping amplitude. The original equal-gain meter and a meter using transition rates have distinct, measurable responses on the same material. [Original compulsory-cut meter](random_cut_rods.md) · [Local amplitude calibration and propagation](three_dimensions.md) · [Independent calculation](../code/conductance_rods.py)

## Local electronics and the closed loop

Use the fermion hopping system, clock, laboratory ports and regional reference of the three-dimensional model. Add an ancillary controller with four identically calibrated commuting quadrature readouts $z_a$. Standard vacuum quadrature units make the joint law $N(0,I_4)$. Admit a fresh four-channel reading if $\sum_a z_a^2\le 9$. This is a test on classical quadrature **outcomes**. It bounds the voltage while preserving rotational invariance of their joint distribution. Its acceptance probability is $1-5.5e^{-4.5}$. The quadratures, including their spherical statistics, are part of the measuring apparatus. [Three-dimensional model](three_dimensions.md)

Measure the positive local hopping amplitudes $J_a$ from the onset of native, spin-averaged, single-hop transition probabilities. Fix units with a reference hopping and the supplied clock. Give port $a$ the transimpedance $1/J_a$. Use the same common adjustable current offset $m$ in the four ports and set it by the zero sum of the signed voltage drops around the elementary port loop. Thus

$$
h_a=\frac{z_a-m}{J_a},\qquad \sum_a h_a=0,\qquad
m=\frac{\sum_a z_a/J_a}{\sum_a1/J_a}.
$$

The last expression is the solution of the loop-balance equation and gives an elementary electronic or digital implementation. An event reached by a signed word $n\in\mathbb Z^4$ in the four translation generators has controller height $H(n)=\sum_a n_a h_a$. The kernel of the translation homomorphism is $\mathbb Z(1,1,1,1)$, so equivalent paths have exactly the same height. For $J_a=1$ this is precisely the independently specified projected equal-gain meter $h_a=z_a-\bar z$. A port gain that does not vary when the material changes is a different instrument. Constitutive selection of this particular inverse-amplitude response by the unobserved vacuum has not been derived.

For a fixed chart of target laboratories $V$, choose a single uniform threshold $\theta$ over $[-B,B]$, with $B$ chosen before a task from a bound on graph-word voltages. For example $6\max_{n\in V}\|n\|_1/\min_a J_a$ suffices. The implementation uses the tighter Cauchy bound from the controller's known radial cutoff. Readings that leave the entire chart on one side can be rejected **before** the subset task is assigned. For every admitted trial, a requested subset that occupies just one side costs zero and one that occupies both sides costs one successful logical crossing for a single coherently shared bit. Metered crossings are mandatory. A task-dependent choice of whether to accept a cut would change the price.

Connectivity, rank lower bound, and the constructive pay-once schedule follow from the [cut-meter service](random_cut_rods.md). In particular, on the full homogeneous graph the increments along a word can be reordered so a route within a given halfspace stays on that side, and a route to the opposite side crosses exactly once. An arbitrarily shaped finite target chart need not itself contain this route; outside-chart relays in the homogeneous housing are allowed. The apparatus prices successful registered logical communication across the drawn cut. It leaves intra-side delays, physical work and communication unbilled. It does not count every instantaneous hopping term of an unmodified Hamiltonian or purport to supply this entanglement from the vacuum without extra operations.

## Which metric the instrument recovers

The derivation below compares the output with the microscopic band **after** the prices have been specified. It also makes coordinate choices explicit. Write the four signed translation steps as rows of $V_0$ in any three independent laboratory coordinates. Put the internal three-vectors of the four Clifford currents in the rows of $S$. The Hamiltonian has $S S^{\mathsf T}=4I_4-\mathbf 1\mathbf 1^{\mathsf T}$, $S^{\mathsf T}S=4I_3$ and $\mathbf 1^{\mathsf T}V_0=0$. Write $D=\mathrm{diag}(J_a)$, $A=S^{\mathsf T}D V_0$ and $G=A^{\mathsf T}A$. Positive $J_a$ make $A$ invertible: $V_0$ and $S$ each map onto the same three-dimensional loop-orthogonal port subspace and $D$ is positive there as a quadratic form. The Dirac dispersion satisfies $\omega^2=k^{\mathsf T}Gk+O(k^4)$.

By Kirchhoff closure $h=V_0 p$ for a covector $p$. Eliminating the common offset gives

$$
A p=S^{\mathsf T}z,\qquad
H(n)=p^{\mathsf T}x_n=(S^{\mathsf T}z)^{\mathsf T}A^{-\mathsf T}x_n,\qquad
x_n=V_0^{\mathsf T}n .
$$

The vector $S^{\mathsf T}z$ has uniformly distributed direction in three dimensions independent of its radius. Indeed $S/2$ embeds the internal three-dimensional coordinate space isometrically in controller space and the truncated $z$ is spherically symmetric there. For any nonempty subset $U$ the mean height range is therefore the normalized Euclidean first intrinsic volume of the points $A^{-\mathsf T}x_n$, multiplied by a **single constant independent of $J_a$**:

$$
\mathbb E[\max_{n\in U}H(n)-\min_{n\in U}H(n)]
=c_4 V_1(\operatorname{conv}\{A^{-\mathsf T}x_n:n\in U\}),\qquad
c_4=\frac{8}{3\pi}\mathbb E[R\mid R\le 3],
$$

where $R\sim\chi_4$. For a unit segment this constant is $\mathbb E|(S^{\mathsf T}z)_1|$. The projection has length factor 2, and one coordinate of the uniform four-dimensional unit sphere has mean absolute value $4/(3\pi)$. This gives $c_4=1.51424765$ in the declared readout units. Integrating the uniform threshold at fixed $z$ gives the range divided by $2B$. Conditioning on splitting the chart then gives the **ratio of the mean ranges**, with denominator evaluated on the whole chart. It does not give the mean of the ratios.

The resulting dimensionless binary shared-label price is exactly $V_1(U)/V_1(V)$ in the transformed geometry of that finite chart. A common homogeneous calibration converts the raw range into $V_1(U)$; recovering this scale from conditional bills requires retaining $2B$ and the chart acceptance fraction. For two endpoints the calibrated distance is

$$
d(i,j)=\sqrt{(x_i-x_j)^{\mathsf T}G^{-1}(x_i-x_j)}.
$$

For a $q$-level shared label the asymptotic cost is the binary price times $\log_2 q$. The Euclidean spectral-flat theorem provides genuine ordinary tensor spectral points on every finite nondegenerate chart with exactly these shared-label evaluations, including consistent physical prices on overlaps after accounting for chart width. This use of the theorem applies to the exact apparatus distribution at finite chart size. A finite transcript estimates its expectations. The meter does not operationally evaluate every arbitrary multipartite tensor, and its averaged flattening rank should not be extended to arbitrary tensors by assuming additivity. [Euclidean prices theorem](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

## Independent numerical checks and failed alternatives

An independent implementation measured the four $J_a$ from native spin-averaged neighbour probabilities at pulse durations 0.005 and 0.0025 followed by a two-point extrapolation in $t^2$. The largest absolute gain error across the three backgrounds was $4.70\times10^{-10}$. It generated 1.44 million four-port drives per background, physically interpreted as independent candidate cuts, for an eight-point chart containing 28 distinct pair tasks and seven larger subsets. After calculating all bills it compared their values to an independent intrinsic-volume computation, using span in dimension one, half the perimeter in dimension two, and the sum of edge lengths times exterior dihedral angles divided by $2\pi$ in dimension three. The matter dispersion was independently read from the four-spinor Fourier Hamiltonian. No gain or scale was adjusted to a bill or band slope. [Trials and individual comparisons](../results/conductance_rods.json)

| Material $J_a$ | Admitted cuts | Maximum absolute chart-normalized price error | Worst raw-width error for equal gains, exact mean | Worst raw-width error for gains proportional to $J_a^2$, exact mean |
|---|---:|---:|---:|---:|
| $(1,1,1,1)$ | 336855 | 0.00125 | 0 | 0 |
| $(1.17,0.81,1.09,0.94)$ | 355705 | 0.00210 | 12.90% | 13.88% |
| $(0.66,1.42,0.85,1.36)$ | 300643 | 0.00215 | 33.01% | 25.92% |

Relative errors in the last two columns use the required absolute raw widths for the relevant material. Equal-gain, inverse-amplitude-feedback and inverse-rate-feedback meters all agree at the isotropic calibration. They disagree under anisotropy. A different failure is obtained by rotating one internal spinor hopping frame at fixed probability onsets: the Clifford Gram then changes while meter gains do not. [Spin-frame control](three_dimensions.md)

These calculations concern spatially constant positive link amplitudes in the specified homogeneous tetrad. Slowly varying response coefficients would give a local tangent estimate, but the same voltage assignment need not be integrable around every spatial loop of an inhomogeneous sample. No identification with a curved metric, regional modular evolution of an individual external controller, or universal optimal resource theory follows from the homogeneous construction.
