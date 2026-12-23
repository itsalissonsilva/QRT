# Directional quantum transfers, tilted receivers and vacuum shear

Three independent readouts give different information about the same family of signed hopping transformations. Sending an encoded Bell half measures an anisotropic light cone, including its off-diagonal component. A heralded protocol that must restore the occupied sea measures direction-dependent resource costs under remote shear. Finally, sampling fermion modes at different physical times yields two tilted regional algebras with opposite vacuum modular responses. These observations separate propagation geometry, state-dependent resource price, and the actual statistical response of the cut.

## 1. A clocked Bell transfer measures an oblique metric

Start with the native cubic \(\pi\)-flux hopping. A two-site translation along \(x\) preserves the magnetic cell. Composing it with the magnetic \(y\)-link shift gives a unitary shift with displacement \((2,1,0)\). Supply this oriented route and its inverse as a coherent hopping term, with independently chosen amplitude \(d\). This is an additional native transmission route in the test, implemented at the Hamiltonian level; simply running three ordinary hops successively would include other paths. For positive Hermitian hopping magnitudes \(a,b,c\) along the original axes, one Clifford block near the original node has
\[
 h(p)=2\left[a\sin p_x\,\alpha_x+
       \{b\sin p_y-d\sin(2p_x+p_y)\}\alpha_y+c\sin p_z\,\alpha_z\right].
\]
Here \(p\) is offset from the \((\pi/2,\pi/2,\pi/2)\) node, and the \(\alpha\)'s are the parity matrices of the magnetic cell. Different representations of their Clifford algebra give the same packet dispersion. In the linear limit \(h=\boldsymbol\alpha\cdot Vp\), \(G=V^TV\), with \(V=2\left(\begin{smallmatrix}a&0&0\\-2d&b-d&0\\0&0&c\end{smallmatrix}\right)\). We first measured transfers and then compared them with \(G^{-1}\).

Prepare two identical rails of the half-filled chain of transformations. Encode half of a Bell pair in a positive-energy packet in either rail, leaving the other half with the sender. At clock time \(t\) swap the packet mode translated by an even magnetic-cell displacement \(r\) into the receiver. Within this two-dimensional input code the capture Kraus operator is \(A(t,r)I\), where, after a common carrier phase,
\[
 A(t,r)=\int dp\,|F(p)|^2 e^{ip\cdot r-iE(p)t}.
\]
Thus a successful capture delivers a Bell pair with unit conditional fidelity and probability \(|A|^2\). This operation is insensitive to the arbitrary phases of the positive-energy eigenspinors; the launch and capture implement the same mode. The metric price examined here is **elapsed time to reach the best-capture receiver with high probability**. The spacetime unit is fixed by the native Hamiltonian time, \(\hbar=1\). The active operations are preparation, free propagation and capture. This is a restricted communication service. It does not prove optimality against arbitrary assisted protocols or establish a multipartite asymptotic-spectrum price.

For each launch we searched the actual overlap for the translated receiver and retained an even lattice displacement. A band-frequency gradient seeds the search, and a separate nearest-cell search measures the peak. Six launches determine the six entries of the matrix \(h_{\rm flight}\) from \(r^T h_{\rm flight} r=t^2\). Five independent launches test the result. In the differentiable conical band the ray velocity \(u=Gp/\sqrt{p^TGp}\) obeys \(u^TG^{-1}u=1\); its reverse construction attains every ray direction. To control the packet limit, the Gaussian momentum width obeys \(\sigma/k_0\to0\), \(k_0\to0\), and \(t=10/\sigma\). Packet spreading contributes phase error \(O(t\sigma^2/k_0)\), which vanishes, and rounding the displacement to a magnetic cell contributes relative error \(O(1/t)\). The transfer distances exceed the initial packet widths by more than an order of magnitude. Wave packets have Gaussian tails; this is a calibrated ballistic transmission speed.

Two independent instruments test the same coefficients.

* **Temporal composition.** One pulse evolves for a constant time, the other applies endpoint-weighted hopping with a sinusoidal elapsed-time profile. Combine the two real quadratures of the latter to obtain a momentum transfer \(q\). The native order exchange has block
  \[
  h(p+q)\frac{h(p+q)+h(p)}2-\frac{h(p+q)+h(p)}2 h(p)
       =\frac{E^2(p+q)-E^2(p)}2 I.
  \]
  This is exact at any momentum in the band. Signed small kicks around three noncollinear momenta measure all entries of \(G\) from pulse order. The calculation multiplies the Hamiltonian matrices before comparing with the metric inferred from Bell transfers.
* **Moving clock.** A staggered onsite term anticommutes with all four odd-displacement hoppings, giving \(E_\mu^2=E^2+\mu^2\). Coherently prepare two rails with a small difference in rest gap. Interfere them after propagation, mapping their band spinors back to a common rail basis. Divide the phase slope by the independent stationary rest-gap splitting. The packet velocity is obtained from a separate pair of opposite momentum kicks. The predicted ratio is \(\sqrt{1-u^T h_{\rm flight}u}\). This tests this species of clock with an external time reference.

For \((a,b,c,d)=(1.12,0.94,0.86,0.16)\), the results are:

| Launch offset \(k_0\) | \(h_{{\rm flight},xy}\) | Minimum capture probability | Largest held-out relative time error | Relative inverse-metric difference, pulses vs. transfer | Relative clock error |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 0.07105 | 0.80376 | 0.02773 | 0.04606 | 0.01695 |
| 0.10 | 0.07917 | 0.88670 | 0.00702 | 0.01144 | 0.00405 |
| 0.05 | 0.08114 | 0.93896 | 0.00175 | 0.00287 | 0.00099 |
| 0.025 | 0.08162 | 0.96829 | 0.00043 | 0.00072 | 0.00023 |

The independent nodal prediction is \(h_{xy}=0.0817635\). At the smallest offset the moving-clock ratio is 0.699020 versus 0.698857 from the flight metric. With the oblique route reversed in sign to \(d=-0.12\), the measured \(h_{xy}\) is \(-0.04515\). With all axial strengths one and no extra route it is \(-0.00008\), tending to zero. This constructs a full directional propagation metric from successful physical transfers and compares it with the brackets. The conductances are fixed independently in each experiment. Translating between identical cells glues the homogeneous readouts. The experiment provides no state equation for them. [Transfer solver](transmit.py) · [All launches, metrics, capture probabilities and clock interferograms](transmit.json)

## 2. A state-dependent price for distributing the same quantum resource

Return to ordinary isotropic hopping and repeat the earlier shear preparation, modifying \(x\) and \(y\) hopping by equal and opposite amounts on a slab. The resource here is a Bell pair shared by two specified local ports. The cost is *copies of the prepared two-rail sea per delivered pair* under the following instrument. At \(A\) inject a dual-rail qubit using the successful Kraus operator \(\sum_r c^\dagger_{Ar}\langle r|/\sqrt2\); at \(B\) extract it using \(\sum_s |s\rangle c_{Bs}/\sqrt2\). These are contractions since the corresponding sums of two fermion occupancies are bounded by two. The final herald checks whether the medium has returned to its initial vacuum. At finite regulator this is a measurement of its ground-state projector or a reversal of its preparation followed by the corresponding population check. The external ancillas supply and recover the particle. The global herald and its communication are part of the service. Its duration and reset work are not billed in the copy price. It cannot signal outside the light cone using locally available flags alone.

For two identical independent rails, the unnormalized qubit channel on this success branch is a scalar times the identity. At distinct endpoints its amplitude is \(-C_{AB}/2\) up to conventions, so
\[
 p_{\rm Bell}=|C_{AB}|^2/4,\qquad {\cal P}_{AB}=4/|C_{AB}|^2 .
\]
Preparing a Bell pair locally with one half as input gives exactly the target pair on success. Independent attempts achieve the displayed mean copy cost. We checked the full two-rail Fock amplitudes and conditional Bell fidelity on a separate four-site graph. Thus this is a transformation with a counted resource and a definite herald. The equal-time correlator predicts its cost, and is not by itself the resource protocol.

At \(L=24\), twelve layers from the source center, the axial flat price is 101.03955 attempts. A positive shear source changes the \(x\) price by \(-0.00186208\) attempts per source unit and the \(y\) price by the opposite amount. The symmetry forces all scalar onsite prices to have zero slope there. The same response follows from \(b_x=-\langle h_x\rangle/2\) for a signed bond, \(b_y=b_x\) in the reference, and differentiating \(4/b_x^2\).

**Off-axis check.** In a bipartite half-filled vacuum with only inter-sublattice hopping and a finite-size gap the covariance is \((I-\mathrm{sign}\,h)/2\). Two different sites on the same sublattice have zero coherence, also in the perturbed vacuum. Both face-diagonal transfers therefore have zero direct success probability. Composing the two available axial services by storing pairs and swapping at a corner costs \({\cal P}_x+{\cal P}_y\) for this routing protocol. Assigning this same cost to both face diagonals violates the parallelogram identity for any Gram form with axial lengths \({\cal P}_x,{\cal P}_y>0\). Even on the homogeneous reference this copy price does not give a common simplicial metric for these operations. The successful time-of-flight metric and the shear-sensitive copy price are different physical readings of the same medium.

## 3. A state-sensitive Gram matrix from the cost of composing successful transfers

There is a positive local-to-global construction using the same heralded pairs. Store one end of a Bell pair at a vertex. At each native routing attempt sample a port fairly from \(m\) oriented pairs of routes and sample the forward or reverse direction fairly. First prepare a new link pair by the preceding heralded protocol. On success use local teleportation, with its outcome communicated and corrected, to move the stored half to the next vertex. On failure keep the stored pair in memory. Each attempt consumes one fresh two-rail vacuum preparation. Local memories and final receipt confirmation are available; only copies are priced. Poisson attempt times of unit rate implement independent fair asynchronous port selection. This explicit routing law is part of the experiment. Spatially optimized or directed routing is a different service.

Let \(p_l\) be the independently measured success on route displacement \(d_l\). The displacement after mean attempt budget \(\tau\) has characteristic function
\[
 \mathbb E e^{ik\cdot X}=\exp\left[\frac{\tau}{m}\sum_l p_l(\cos(k\cdot d_l)-1)\right],
 \qquad \Sigma=\frac{1}{m}\sum_l p_l d_l d_l^T .
\]
If a run ends at the specified target \(r\), the banks actually share the preserved Bell pair. Restart unsuccessful runs. The mean total cost to deliver a pair is exactly \(\tau/P_\tau(r)\), even though the number of attempts and endpoint in one run are correlated. For a generating set containing the three axes the local central-limit theorem gives, for \(r=O(\sqrt\tau)\),
\[
 P_\tau(r)\sim(2\pi\tau)^{-3/2}(\det\Sigma)^{-1/2}
 e^{-r^T\Sigma^{-1}r/(2\tau)}.
\]
It follows either by expanding the displayed characteristic function at its unique torus maximum, or by independent Poisson thinning on the routes. In this diffusive scaling, minimizing the actual cost gives the preferred attempt duration \(\tau_* \sim r^T\Sigma^{-1}r/5\). The leading minimum copy cost is proportional to \(\sqrt{\det\Sigma}(r^T\Sigma^{-1}r)^{5/2}\). The optimal budget and the equal-cost surfaces therefore both identify an operational Gram tensor. The intrinsic distance is the square root of five times the optimal budget at large distances. Copy totals do not grow linearly with that distance. The experiment measures a statistical communication geometry, with physically specified reset, storage and routing operations.

In the homogeneous \(\pi\)-flux vacuum, the face diagonal still has zero elementary amplitude; large off-axis endpoints are now reached by many physically different routes. The solver evaluates the finite endpoint probabilities independently via modified Bessel functions, sums over the possible use of the extra oblique route, and minimizes cost without seeding the minimizer with the Gaussian prediction. The optional fourth route connects sites separated by \((2,1,0)\) using the same vacuum-return test. Its inclusion changes which transfers are attempted; it does not change the matter Hamiltonian. For displacements \(96(1,\pm1,0)\), the difference of the two measured optimal budgets gives \(h_{xy}=-5.68418\) in native attempt units compared with \((\Sigma^{-1})_{xy}=-5.68280\). With only axial ports this entry is zero. The best budgets for the more distant test points agree with their independent moment predictions to relative error below \(10^{-3}\). The absolute costs, which can exceed \(10^{14}\) preparations in this restricted protocol, are tabulated.

**Does this tensor agree with the propagation tensor?** Keep the three axial routes and vary \(H\) by \(s(h_x-h_y)\) uniformly. The nodal inverse flight metric has \(\partial_s\log G_{xx}=2\). The independent logarithmic variance slope is \(\partial_s\log\Sigma_{xx}=2\partial_s\log|C_x|\), measured as 1.61999, 1.57907, and 1.57745 at periods \(8,16,24\); the \(y\) slope has the opposite sign. With one overall flat calibration the response to this shear differs. In a slowly varying preparation, local route experiments on intermediate scales, long compared with one hop and short compared with a gradient length, define an analogous local tensor. This extension is a homogenization assumption where no scale separation is demonstrated. [Exact routing implementation](route.py) · [Achieved costs and geometry controls](route.json)

## 4. Building the regional algebra on a tilted slice

In the isotropic reference the spectroscopic cone speed is \(c=2\). For a chart with \(\beta=v/c\) along axis \(a\), define a set of events by
\[
 t_i=\beta(x_{i,a}-x_{0,a})/c,\qquad
 |\mathbf x_i-\mathbf x_0|^2-\beta^2(x_{i,a}-x_{0,a})^2<R^2 .
\]
The second condition is an intrinsic spherical survey on the plane, using the flat propagation metric. It does not use the entropy or a fitted axis rescaling. The reference cone specifies this receiver; a state-dependent spectral metric for the perturbed receiver is not presumed.

Each site event corresponds to the native Heisenberg annihilator \(d_i=c_i(t_i)\). In the one-particle energy basis let \(W_{i\lambda}=u_{i\lambda}e^{-iE_\lambda t_i}\). Their anticommutators form \(G_W=WW^\dagger\). The canonical receiver modes are the rows of \(U=G_W^{-1/2}W\) and its algebra is their CAR algebra. One implementation coherently collects the orthonormal waveforms on a common slice by a passive fermion-mode unitary, followed by swaps to memory modes. The waveform coefficients follow from the measured free evolution and the chosen site events; no vacuum probabilities enter their definition. Complex hoppings and onsite phases can synthesize arbitrary finite mode rotations on a connected controllable array. This measurement assumes that mode routing and phase control are available. Directly measuring a site at each listed time destructively would disturb later measurements. The span definition, coherent memory and its finite-regulator spatial tails specify a different, implementable instrument. No independent Lorentz transformation of the lattice oscillators has been postulated.

The actual reference covariance and its modular matrix are
\[
 C_B=UP_-U^\dagger,\qquad k_B=\log[(I-C_B)/C_B].
\]
We change the ground preparation by a physical static source \(s f(z)(h_x-h_y)\) centered on the opposite side of the periodic box. From the occupied–empty resolvent \((\delta P)_{+-}=-(fD)_{+-}/(E_+-E_-)\), the measured fixed-reference slope is \(\operatorname{tr}(k_B U\delta P U^\dagger)\). At \(L=8,12\) we additionally carry the measuring modes with the source Hamiltonian \(h+s fD\), rediagonalize, and measure the reference vacuum through that *same* transported receiver. Subtraction removes the reference shape/evolution derivative at first order. For \(L=12,R=2.4,\beta=0.6\) the un-subtracted physical slope is \(-0.000145927\), the reference-transport contribution is \(-0.0000220631\), and the difference is \(-0.000123864\). The fixed-reference modular logarithm gives \(-0.000123864\) independently. Real-space diagonalization on \(8^3\) sites also checks the independent magnetic-cell solver.

For the comparison instrument we measure \(\delta D(z)=\delta\langle h_x-h_y\rangle\) directly. Interchanging the axes and time-reversal symmetry give \(\delta T_{00}=\delta T_{0i}=0\) and \(\delta T_{xx}=-\delta T_{yy}=\delta D/2\) in the infrared Dirac interpretation. For a stationary planar response and a conformal continuum ball the predicted \(x\)-tilt slope is
\[
 \frac{2\pi}{c}\,\frac{\gamma^2\beta^2}{2}
 \int_{-R}^R \frac{\pi(R^2-z^2)^2}{4R}\,
       \delta D(z_0+z)\,dz .
\]
The factor multiplying the stress in this last integral is obtained by integrating the quadratic ball lapse over the two other proper coordinates. We use a local linear interpolation of measured planes and archive a Fourier interpolation as a regulator control. Short-wavelength plane data can make Fourier interpolation very sensitive to the remote source. Neither interpolation enters the receiver's modular matrix. The ideal continuum relation follows by mapping actual Dirac Cauchy data between planes using the conserved Dirac inner product; a Lorentz transformation maps their CAR algebras and the Poincaré vacuum unitarily. Applying that unitary to the known rest-ball modular operator transports the actual continuum generator. Its validity presupposes that continuum field and regulator limit. [Conformal ball modular flow](https://arxiv.org/abs/1102.0440)

| \(24^3\) torus, \(x\) tilt | Registered modes | Measured modular slope | Independently integrated stress | Ratio |
|---|---:|---:|---:|---:|
| \(R=1.8,\ \beta=0.6\) | 29 | \(-0.000006282\) | \(-0.000063762\) | 0.099 |
| \(R=2.4,\ \beta=0.6\) | 81 | \(-0.000028406\) | \(-0.000209480\) | 0.136 |
| \(R=3.2,\ \beta=0.6\) | 165 | \(-0.000295771\) | \(-0.000709814\) | 0.417 |
| \(R=3.6,\ \beta=0.6\) | 245 | \(-0.000751656\) | \(-0.001190407\) | 0.631 |
| \(R=4.3,\ \beta=0.6\) | 407 | \(-0.001714531\) | \(-0.002663074\) | 0.644 |

Changing the tilt from \(x\) to \(y\) reverses the sign. Reversing \(\beta\) on the same axis preserves the signal. The untilted ball has zero slope by its exact symmetry. A translated, overlapping radius-2.4 ball has slope \(-0.000030414\); reducing its central counterpart's speed to \(\beta=0.35\) gives \(-0.000026642\). The small regions are strongly regulator-sensitive. On \(8^3\) the central ball of radius 2.4 even has an opposite-signed response compared to its stress prediction. In the largest \(24^3\) receiver the Gram lower edge is 0.604, and the Fourier-interpolated prediction is \(-0.00230953\). Treating the raw time samples as independent fermion registers would change the observable. These checks identify a sign-changing, direction-sensitive modular response on physical time-sampled regions. They do not establish absolute convergence of its coefficient or arbitrary-rapidity covariance. [Tilted vacuum solver](tilt.py) · [All source profiles, receivers and normalization controls](tilt.json)

## 5. Absolute flat completion and a fixed-volume area comparison

We also measured the flat coefficient of a *specified completion*. Take the unique half-filled vacuum, retain one regional fermion algebra and track the original energy. At the reference energy the only compatible full state is the vacuum and \(S_{\max}(E|B)=-S(B)\). On finite smooth neighboring preparations the energy excess is second order so the same identity holds to first order. Use three half-torus slabs on a **single** \(12\times16\times24\) periodic material complex (antiperiodic carrier twists). These slabs retain equal proper volume, 2303.518 in the three-axis route metric. Each cut has two flat interfaces. Its actual covariance gives the entropy. The axial lengths are obtained independently from the local successes, normalized once to make the \(24^3\) flat reference lattice step unity. The slabs' areas are 768.269, 575.819 and 383.825; their conditional entropies are −150.4653, −112.5717 and −74.9831 nats per rail. The finite difference between the two extreme flat interfaces gives \(\eta_{\rm slab}=-0.196342\) nats per area, the other two contrasts −0.196902 and −0.195780. This is a measured flat finite difference across receiver orientations and shapes at the same volume. It estimates a leading flat coefficient at this cutoff and is not a derivative for a continuous rotation of a slab. Its sign follows from the actual pure-vacuum exterior completion. If two identical rails are counted as matter, both the entropy and its slope double.

We tested the strongest geometric interpretation of the local route readout. Under the remote source, after the single isotropic flat calibration, the three-axis Gram prescription gives \(\delta h_{xx}=-\delta h_{yy}=a(z)=\delta D(z)/(2b)\), \(\delta h_{zz}=0\), with \(b\) the measured reference bond coherence. Keep the reference proper clock and zero shift; time reversal and transverse interchange forbid a scalar lapse response here. This is a **candidate spacetime extension** of the locally measured spatial metric. No time-component response is inferred by redefining a clock using the modular data. On the \(x\)-tilted plane, in rest observer coordinates the induced perturbations are \(\gamma^2 a,-a,0\). Their linearized intrinsic scalar curvature is \(-\gamma^2\beta^2 a''(z)\). Equivalently, applying the fixed-volume surface and volume variations on the original round sphere gives
\[
 \delta A_{B,x}\big|_V=\frac{\gamma^2\beta^2}{2}\int_{-R}^R
         W''(z)\,a(z_0+z)\,dz,\qquad
 W(z)=\frac{\pi(R^2-z^2)^2}{4R}.
\]
The boundary displacement is included by the constant-mean-curvature term in the area derivative. Both \(W\) and its first derivative vanish at the endpoints, permitting the displayed two integrations by parts; the \(y\) tilt reverses the signed result. Using the same local interpolation and the independent flat completion gives the following coefficients per unit shear source on \(24^3\).

| Radius, \(\beta=0.6\), \(x\) tilt | Route-metric fixed-volume \(\delta A\) | Completion slope from \(-\delta K\) | \(\eta_{\rm slab}\delta A\) | Defect \(\delta K+\eta_{\rm slab}\delta A\) |
|---:|---:|---:|---:|---:|
| 2.4 | \(-3.549\,10^{-5}\) | \(+2.841\,10^{-5}\) | \(+6.968\,10^{-6}\) | \(-2.144\,10^{-5}\) |
| 3.6 | \(-2.471\,10^{-4}\) | \(+7.517\,10^{-4}\) | \(+4.853\,10^{-5}\) | \(-7.031\,10^{-4}\) |
| 4.3 | \(-5.755\,10^{-4}\) | \(+1.715\,10^{-3}\) | \(+1.130\,10^{-4}\) | \(-1.602\,10^{-3}\) |

The modular measurement subtracts the old state in the same transported receiver. The geometric column uses the local route tensor and the linearized continuum area of its interpolant. The areas are estimates from locally calibrated homogeneous services; no macroscopic inhomogeneous optimal routing calculation or continuum limit of the same boosted detector is asserted. Even allowing that extension, neither this independent coefficient nor a single ratio across radii reproduces the data. The measurements show which interpretation fails at this resolution. They leave a dynamical three-dimensional spacetime phase open.

## Scope of the geometric comparison

In the source-free neighborhood the signed cone hopping and its local clock calibration retain their reference values. In the continuum propagation construction, local flight rays that stay there have the same metric for every source strength. Consequently this metric gives zero fixed-volume area slope for either tilt while the actual regulated modular receiver has a nonzero slope. Finite packets and finite lattice clocks have spatial tails. The direct elementary copy prices fail the parallelogram check; coarse-graining stochastic routing does give a state-sensitive Gram form, whose shear susceptibility differs from that of the cone. These outcomes identify the remaining need for one physical transformation law carrying both the statistically responsive tensor and the causal geometry. No gravitational equation, independently priced Regge area in a curved vacuum, or boundary boost charge has been obtained in this sector.

Run the three programs with Python, NumPy, SciPy and threadpoolctl. Each prints its numerical archive and accepts \(\texttt{--write}\) to regenerate the adjacent JSON.
