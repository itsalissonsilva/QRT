# Tetrahedral matter velocities, routing prices and a local quadratic measurement

The homogeneous four-link Wilson–Dirac system has an isotropic low-energy band. A physical protocol that charges every successful nearest-link transfer yields a different spatial distance, even after one calibration. A separate positive statistic of the **same four local hopping channels** reproduces the entire infrared inverse spatial metric, including for anisotropic hopping strengths. Its accuracy depends on the internal spinor structure of the Hamiltonian. [Original microscopic Hamiltonian](../../../microscopic-models/relational-qca/01_microscopic_dr_qca_and_emergent_light_cone.md) · [Independent executable](../code/tetrahedral_3d.py) · [Computed data](../results/tetrahedral_3d.json)

## What propagates

Use the four tetrahedral translation vectors $v_1=(1,1,1),v_2=(1,-1,-1),v_3=(-1,1,-1),v_4=(-1,-1,1)$ on one connected BCC component. The hopping on the oriented bond $a$ has matrix $T_a=J_a(i\Gamma_a-r_W\beta)/2$, where $\Gamma_a=\boldsymbol\alpha\cdot s_a$, and in the archive basis the internal three-vectors $s_a$ have the same entries as the translations $v_a$. The local Wilson term completes the Bloch Hamiltonian

$$
H(k)=-\sum_a J_a\sin(k\cdot v_a)\Gamma_a+
r_W\sum_aJ_a[1-\cos(k\cdot v_a)]\beta .
$$

Throughout this report the four $J_a>0$ are spatially homogeneous, $\hbar=1$ and $r_W=1/2$. This is a continuous-time hopping Hamiltonian with a supplied clock. Its positive band near the isolated node satisfies $\omega^2=k^{\mathsf T}G k+O(|k|^4)$ with $A=\sum_a J_a s_a v_a^{\mathsf T}$ and $G=A^{\mathsf T}A$. For $J_a=1$ its group speed tends to 4 in all directions. The group velocity was independently obtained by diagonalizing the four-spinor Bloch Hamiltonian and finite-differencing its positive eigenvalue at matched $|k|=10^{-3}$. It is not a threshold measurement of the earliest nonzero lattice amplitude. [Archived implementation and B2 definitions](../../../microscopic-models/relational-qca/code/verify_bottom_up_qrt.py)

## Endpoint routing through the unmodified Hamiltonian

Initialize a qubit in a two-dimensional spinor subspace of a single occupied site, with an otherwise empty lattice in this service run. Evolve with **all** specified hopping and onsite terms for a fixed clock duration $\tau=0.25$. Project onto a preassigned neighbour $v_a$ at the receiver. The four-spinor transmission amplitude is the Fourier coefficient $B_a(\tau)=\int_{\rm BZ}e^{ik\cdot v_a}e^{-i\tau H(k)}d\mu(k)$ with normalized Brillouin measure. Choose the two strongest right singular modes for encoding and invert the two output amplitudes down to the smaller one by a local filter. This gives input-independent success probability $p_a=\sigma_2(B_a)^2$ and an exact qubit on success. The integral used periodic sample sizes 24 and 32 in flat-space tests. They gave the same probabilities to $10^{-14}$ absolute tolerance. Inversion symmetry gives the same probabilities on reverse bonds.

Run this protocol on fresh preparations to stock neighbouring Bell pairs. Discard failures. Later local measurement, memory and classical correction records are allowed for deterministic entanglement swapping during the endpoint service. Its price counts elementary bond attempts; it does not charge storage or classical announcement time. Let $w_a=1/p_a$. The optimal expected number of trials for one pair in this declared inventory is the shortest sum of $w_a$ between the marked endpoints. Indeed, on every eventually successful transcript the graph of obtained Bell pairs must connect the endpoints, because local operations cannot entangle disconnected product components. Its successful edges have total weight at least the weighted shortest-path distance. The expected sum of successful-edge weights equals the expected total number of attempts by conditional expectation, even for adaptive schedules with finite expected counts. Stocking one pair on each bond of a shortest path attains the bound. Sending one unknown qubit afresh through an unheralded erasure after each failure would be a different, generally invalid, protocol.

For homogeneous $J_a=1$ each pulse gives $p=0.06043542384$ and costs $1/p=16.546587$ attempts on average. The graph comprises all eight sign choices of the body-diagonal step. For any reachable displacement $d$ the minimum hop count is $\|d\|_\infty$. Every hop changes each Cartesian component by at most one. Conversely one can choose the required positive and negative increments of each coordinate independently over $\|d\|_\infty$ hops because the reachable coordinates have the same parity. An independent breadth-first search checks all the tabulated values. Fix the one conversion from expected attempts to travel time on a single $(1,1,1)$ hop in the infrared, $b=p\sqrt 3/4$. Subsequent predictions use the same $b$.

| Displacement | Actual minimum hops | Total expected attempts | Matter group speed | Calibrated route time / matter infrared time |
|---|---:|---:|---:|---:|
| $(2,2,2)$ | 2 | 33.0932 | 3.999996 | 1.000000 |
| $(2,0,0)$ | 2 | 33.0932 | 3.999998 | 1.732051 |
| $(0,2,0)$ | 2 | 33.0932 | 3.999998 | 1.732051 |
| $(0,0,2)$ | 2 | 33.0932 | 3.999998 | 1.732051 |
| $(2,2,0)$ | 2 | 33.0932 | 3.999996 | 1.224745 |
| $(4,2,0)$ | 4 | 66.1863 | 3.999997 | 1.549193 |

The mismatch is independent of the overall price scale. For any fixed finite generating set in this translation-invariant path model with positive constant fees, the large-distance unit ball is the convex hull of the signed steps divided by their fees. Convexity follows from macroscopic path concatenation; for the converse every finite path displacement divided by its cost lies in that convex hull. Rational finite combinations and bounded rounding costs reach its interior in the scaling limit. A finite polytope cannot be a three-dimensional ellipsoid. This argument applies to charging every traversed bond of an additive path. A chosen global threshold that charges a crossing only on a particular partition implements a different meter. [Threshold-cut endpoint rods](random_cut_rods.md)

## Independent shear and rotation checks

Set $J_a=1+\epsilon q_a$ with $q=(1,-1,0.5,-0.5)$. The matter travel time on an elementary arm is $t_b=(v_b^{\mathsf T}G^{-1}v_b)^{1/2}$. At $\epsilon=0$, differentiating gives $\partial_\epsilon\log t_b=-2q_b/3$ because $\sum_a q_a=0$. The often-proposed link cost $1/J_b$ has slope $-q_b$ and by itself specifies no optimal conversion protocol. An isolated hopping channel with compensated onsite phases can give such an inverse-coupling time if that extra control is supplied. The native fixed-duration Bell attempt price above has slope $-2.03893555q_b$, measured using centered variations at $\epsilon=\pm10^{-5}$ on the full torus. Thus the prior $2/3$ discrepancy is retained and the actual independently chosen heralding instrument responds differently again. The earlier B2 three-axis stretch helper inserts a diagonal triad and its inverse metric directly. That comparison does not establish equality for the four-arm physical shear. [B2 implementation](../../../microscopic-models/relational-qca/code/verify_bottom_up_qrt.py) · [Earlier audit](../../../../research-history/audits/QRT_results_synthesis_2026-12-01.md)

## A local statistic that does recover the infrared metric

Restrict the source to one vertex in the full hopping system. Prepare a uniformly mixed input spinor at that site and measure the probability $P_a(t)$ of arriving at neighbour $v_a$ after a short pulse. Since $B_a(t)=-itT_a$ or its adjoint at leading order,

$$
\lim_{t\to0}\frac{P_a(t)}{t^2}
=\frac14\operatorname{Tr}(T_a^\dagger T_a)
=\frac{3+r_W^2}{4}J_a^2 .
$$

The positive $J_a$ are therefore observable locally. This readout uses four probabilities and the clock of the microscopic model. The cost comparison above uses the two best spin modes and a fixed-duration pulse, hence measures a different quantity. Now choose one of the four oriented translation arms uniformly and assign the measured vector $b_a=J_a v_a$. This is a **signed displacement weighted by its locally measured hopping amplitude**. The translation vectors can be labelled by any primitive integer basis. From each unoriented axis choose the signs so that the four translations sum to zero. Their unique linear relation determines the choices up to global reversal. The covariance is unchanged by that reversal. Sampling all eight signed vectors with equal weight would erase the mean on every anisotropic background and implement a different statistic.

The Clifford generators of the original hopping have the basis-independent internal Gram data

$$
g^{\rm spin}_{ab}=\tfrac14\operatorname{Tr}(\Gamma_a\Gamma_b)=4\delta_{ab}-1 .
$$

Consequently for every positive constant set of four hoppings, in any translation basis,

$$
\boxed{\quad G=16\,\operatorname{Cov}_a(b_a)
=4\sum_a b_a b_a^{\mathsf T}
-\Big(\sum_a b_a\Big)\Big(\sum_b b_b\Big)^{\mathsf T} .\quad}
$$

Indeed $\xi^{\mathsf T}G\xi=\|\sum_a J_a s_a(\xi\cdot v_a)\|^2$ follows from the actual Dirac band; its cross terms are fixed by $g^{\rm spin}_{ab}$. Independently $16\operatorname{Var}_a(\xi\cdot b_a)$ gives exactly the right-hand side from the four scalar tomography measurements. Positive definiteness follows from positive hopping and the three independent tetrahedral directions. The factor 16 corresponds to the fixed four-arm distribution and the native spinor normalization. Its overall value could equivalently be calibrated once at the isotropic point. No directional normalization or shear slope is fitted. This is a positive *statistical* measurement of the spatial cotangent tensor. Its inverse prices propagation times squared in the infrared. The mapping of this local quadratic measurement to genuine resource-priced endpoint rods is addressed separately. [Endpoint construction](random_cut_rods.md) · [Wedge modular limit](dirac_wedge.md)

Directional predictions from the four pulse probabilities were compared with eigenvalues and actual group-velocity vectors from the independent Fourier-band calculation. For $J=(1.17,0.81,1.09,0.94)$ and $(0.66,1.42,0.85,1.36)$, using $t=0.0025$ gave relative matrix errors $2.64\times10^{-5}$ and $3.13\times10^{-5}$. The largest relative group-vector error over six held-out directions on either anisotropic background was $1.54\times10^{-5}$. On the latter sample the relative matrix errors at $t=0.02,0.01,0.005$ were $0.002004,0.000501,0.000125$, consistent with the short-pulse limit. The uncentered statistic misses a positive rank-one term and gives respective matrix errors 0.0106 and 0.0454 even in the exact amplitude limit. A proper tetrahedral rotation permutes the four inputs and carries the covariance to its rotated tensor. A nonorthogonal change of the laboratory translation basis also preserves the identity to $9.5\times10^{-15}$ in absolute matrix norm.

The material hypothesis can be falsified. Rotate **one internal hopping spinor vector** by $30^\circ$, keeping its norm, the graph, and all four leading spin-averaged one-hop probabilities fixed. The off-diagonal Clifford Gram changes. On the first anisotropic sample the unchanged covariance now misses the true inverse metric by a relative **0.27553**. This example exhibits precisely the additional physical information supplied by the original tetrahedral Hamiltonian. The construction assumes that spin-current frame, the homogeneous positive hoppings, a clock, the marked translation group and a specified service. It does not derive these microscopic inputs, a curved gravitational field or an equivalence of arbitrary resource prices.
