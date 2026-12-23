# A three-dimensional rod, propagation and clock comparison in port coordinates

Three primitive bond prices, three bond-difference prices, and the long-wave speed in one direction suffice to predict six held-out massive clock readings. The prices come from the compulsory random-cut instrument at $M=1024$, and the energies and velocities come from separate four-spinor Wilson-Dirac Hamiltonians. At spacing $a=1/4096$, the largest rate discrepancy is 0.146% and the largest massless speed discrepancy is 0.02094%. Changing the random-cut probabilities destroys this agreement. This is a calculation for the ideal homogeneous BCC Hamiltonian and the declared meter. Regional wedge modular action on the same continuum matter field has an independent derivation. Identifying every allowed microscopic service or additional species with that spacetime would require separate tests. [Executable](../code/dirac_clock.py) · [Numeric record](../results/dirac_clock.json) · [Independent wedge derivation](dirac_wedge.md)

## Independent calibrations

The laboratory coordinates are the signed counts of the first three ports, modulo the elementary cycle through all four ports. The fourth primitive step is the negative of the sum of the first three. Write physical coordinate components as $r_i=a\,n_i$, where each increase of $r_i$ by $a$ follows primitive bond $i$. The phase on each of the four bonds for a momentum $p$ is

$$
q=a\,(p_1,p_2,p_3,-p_1-p_2-p_3).
$$

These coordinates use connectivity and distinguishable port orientations. No conversion to Cartesian coordinates is needed. Give a single reference bond length $a$. Compute three normalized price lengths $\ell_i/a$ and three normalized prices $\ell_{i-j}/a$ with the exact discrete random-walk convolution. The six numbers alone give

$$
h_{ii}=(\ell_i/a)^2,\qquad
h_{ij}=\frac{\ell_i^2+\ell_j^2-\ell_{i-j}^2}{2a^2}.
$$

The measured diagonal entries are one and all off-diagonal entries are $-0.333224830\ldots$. This Gram matrix exactly represents those six selected distances. Its prediction for all other distances at finite $M$ is a separate, falsifiable statement. The matter Hamiltonian and its internal tetrahedral spin coefficients are absent from the Gram calculation. [Cut-price calculation](../code/random_cut_rods.py)

For each flavour use the archived tetrahedral Wilson generator with uniform hopping in units $J=1/a$, Wilson coefficient $r_W=1/2$, and a new onsite internal mass label $m_j$:

$$
H_j(p)=-\frac1a\sum_{\nu=1}^4\sin q_\nu\,(\mathbf e_\nu\cdot\boldsymbol\alpha)
+\left[m_j+\frac{r_W}{a}\sum_{\nu=1}^4(1-\cos q_\nu)\right]\beta .
$$

The $\mathbf e_\nu$ in this formula are the signed three-component coefficients of the actual hopping matrices on the four labelled ports. They enter the microscopic generator. No rod length or spatial norm is computed from them in the experiment. Continuous laboratory time refers to the calibrated Hamiltonian units. At mass zero, measure an infrared group-velocity vector by finite differencing the actual positive eigenvalue along the three primitive momentum coordinates around $p=(10^{-5},0,0)$. Its norm in the measured $h$ gives the one speed calibration $c=2.30987086$. All remaining data use that same number. In the ideal CLT-meter limit the directly computed value would be $4/\sqrt3$ for these Hamiltonian units; calibrating away the finite discrepancy in other directions is excluded. [Prior hopping Hamiltonian](../../../microscopic-models/relational-qca/01_microscopic_dr_qca_and_emergent_light_cone.md)

## A clock independent of the massless calibration

Use two mass labels $m_\pm=0.8\pm0.0008$, positive energies in both flavours, and a common primitive momentum. Project the same spinor seed onto each two-dimensional positive-energy eigenspace and normalize. Evolve each four-spinor separately under $H_\pm$ for physical time 17. The measured phase is

$$
-\arg\!\left[\langle\psi_-(T)|\psi_+(T)\rangle
                  \langle\psi_+(0)|\psi_-(0)\rangle\right].
$$

Dividing by $T$ gives the beat rate. A separate $p=0$ measurement has rate $m_+-m_-=0.0016$. Normalizing to that rate involves no moving clock data. The phase is sufficiently small to have no winding ambiguity. For each mass, obtain $\nabla_p E_j$ from the four-spinor band eigenvalues by symmetric finite differences. The measured velocity is the average of the two group velocities. The metric then predicts the moving-to-rest rate $\sqrt{1-h(v,v)/c^2}$. This tests the plane-wave frequency and smooth-packet group-velocity limit. A separate calculation propagates a finite oblique packet in three dimensions, measures its position centroid and reads a moving local Ramsey aperture. [Three-dimensional local clock](dirac_packet_clock.md) · [One-dimensional local clock](moving_clock.md)

| Primitive momentum | Speed / $c$ | Measured rate ratio | Predicted rate ratio |
|---|---:|---:|---:|
| $(0.18,0,0)$ | 0.536906 | 0.843650 | 0.843642 |
| $(0.16,0.37,-0.21)$ | 0.811641 | 0.584091 | 0.584156 |
| $(-0.42,0.11,0.18)$ | 0.773019 | 0.634209 | 0.634383 |
| $(0.18,-0.30,-0.15)$ | 0.759225 | 0.650778 | 0.650828 |
| $(0.38,0.27,0.45)$ | 0.954382 | 0.299025 | 0.298590 |
| $(-0.38,-0.27,-0.45)$ | 0.954382 | 0.299025 | 0.298590 |

The maximum absolute relative gap in rate across these preparations is 4.42%, 5.96%, 4.87%, 2.92%, 1.62%, 0.896%, 0.319% and 0.146% at $a=1/4,1/8,1/16,1/32,1/64,1/128,1/512,1/4096$. The finite Wilson mass depends on momentum, so the approach need not be monotone at coarse spacings. In the long-wavelength limit the Hamiltonian gives $E_m^2=m^2+p^\mathsf{T}D p$ for a fixed positive band matrix $D$. Consequently $\partial_m E=m/E$ and $v=D p/E$ in the differential-clock limit. If the independently measured $h$ satisfies $h=c^2D^{-1}$, then $m/E=\sqrt{1-h(v,v)/c^2}$. The finite-$M$ rod approximation, finite lattice correction and finite splitting are retained in the numerical comparison.

## What makes the agreement possible, and where it fails

The bounded radial-Gaussian quadrature instrument provides a second independently specified meter with an exact expectation. Its tariff ratios give $\ell(n)^2/a^2=\sum_{\nu=1}^4(n_\nu-\bar n)^2/(3/4)$ in units of one primitive bond, by rotational invariance of the instrument's quadratures. Feeding its three bond and three difference prices through the same Gram reconstruction gives off-diagonals exactly $-1/3$. Repeating the six held-out clock comparisons with their own single massless calibration yields maximum relative rate discrepancies of 0.19750%, 0.02481%, 0.003071% and 0.000351% at $a=1/512,1/4096,1/32768,1/262144$. These calculations use the exact probabilities of the separately specified meter. The finite trial sample in the instrument experiment does not resolve the smallest of these errors. Approximating the Wilson lattice at very fine spacing requires no enormous finite box for this momentum-resolved calculation. [Quadrature apparatus implementation](../code/gaussian_cut_meter.py) · [Its sampling data](../results/gaussian_cut_meter.json)

* Both the limiting random-cut covariance and the uniform tetrahedral band's infrared propagation form respect the tetrahedral symmetry of the four ports. On the three-dimensional space of port coefficients modulo common shifts, a permutation-invariant symmetric bilinear form has only one free scale. This explains why a single physical speed suffices in the symmetric limit. It is an input about port couplings and the random-cut rule. The graph alone also admits asymmetric rules.
* Retaining the same band while drawing the four cuts with probabilities $(0.55,0.15,0.15,0.15)$ changes the reconstructed rod Gram. Even allowing the modified meter its own single calibration in the initial direction, the held-out massless speed ratios now range from **0.7233 to 1.1296**. The common cone is contingent on compatible port statistics.
* The finite-$M$ meter is a genuine specified *billing operation*, while a full tensor spectral extension of its finite prices cannot generally hold. For primitive bonds $x,y$, $d(x)=d(y)=1$, $d(x+y)=1.15451261417$ and $d(x-y)=1.63292671655$ at $M=1024$. Thus $d(x+y)^2+d(x-y)^2-2d(x)^2-2d(y)^2=-0.00065096210$. For the parallelogram generated by $X=x+y,\;Y=x-y$, the sum of squared diagonals exceeds the sum of squared sides by $0.00130192420$, violating the necessary spectral four-point inequality. In the isotropic mean-width limit the nonquadratic finite-price defect vanishes. Matching the calibrated pair and shared-label prices to a genuine continuum spectral point is a more restricted claim than physically implementing that point on every tensor task.
* The meter uses a compulsory global random cut and a specified accounting rule for crossing it. Its two half-spaces can be connected without granting instantaneous operations. Given a word of signed port moves between two stations above the threshold, take all positive height increments before the negative increments. The height never falls below the lower endpoint height. Reversing that order works for two stations below. For a route from below to above, taking the negative increments first yields a single upward crossing. With the cut known to the router, independently allowed local swaps and enough time, this implements the cut bill on the infinite nearest-neighbour graph; a route may leave the finite calibration chart. The within-side relays consume physical time even when they incur no selected-cut charge. A fixed routing schedule chosen before the cut or a prescribed null arrival deadline defines a different service. The existing failed shortest-hop test and the biased-meter failure remain alternative physical outcomes on the same graph.

These experiments identify a flat infrared metric for the indicated rods, massless band and two-mass clock, with a separately checkable scale and direction dependence. They do not prove that every source, detector, regional modular algebra or allowed microscopic communication protocol on the three-dimensional substrate selects this metric. [Operational metric identification theorem](metric_theorem.md)
