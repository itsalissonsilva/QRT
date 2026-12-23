# An autonomous bond controller with a sharp geometric sector

The microscopic law assigns the same interaction to every port. A preparation selects the strength history through two correlations between the endpoints of each bond. Each endpoint by itself has the same reduced density matrix in every tested preparation. This construction provides a controlled example in which the geometry-bearing variable belongs to the state. The dependence of hopping on that variable and the synchronized preparation are physical inputs.

## One fixed update

Let each end of an oriented bond carry a register with group \(G=\mathbb Z_d\times\mathbb Z_L\), where \(L\) is odd. Write \(D=dL\). For each pair of offsets \((n,s)\) define

\[
|\Phi_{n,s}\rangle=D^{-1/2}\sum_{x\in G}|x\rangle_L |x+(n,s)\rangle_R .
\]

Every endpoint has marginal \(I_D/D\). The joint diagonal difference observables \(Q_e,S_e\) read out \((n,s)\) with certainty. Distinct offsets give mutually orthogonal states of the bond. The two ends have entanglement entropy \(\log D\) in each of these states. Assign \(u_s\in[-1,1]\) by taking the centered integer representative of \(s\) divided by \((L-1)/2\). All spatial port orientations use the same assignment relative to their stored bond. The reverse hop refers to that same record.

In units with period \(2\pi\), let \(\delta=2\pi/d\). Define the fixed controlled matter Hamiltonian for the propagation part of one tick by

\[
H_{\rm int} = m\sum_x\psi_x^\dagger\beta\psi_x+
  \sum_e \left[1+\tfrac14 u(S_e)\cos\!\left(\frac{2\pi}{d}(Q_e+\tfrac12)\right)\right] H_e.
\]

\(H_e\) is the native BCC Wilson term on the edge, including its share of the two onsite Wilson terms. At microscopic spacing one the forward block is \((i e_j\alpha^j-r_W\beta)/8\), its reverse is its adjoint, and its onsite contribution at each endpoint is \(r_W\beta/8\), with \(r_W=1/2\). At spacing \(a_{\rm lat}\) all of \(H_e\) scales by \(1/a_{\rm lat}\). The rest-mass term is supplied separately. Let \(T\) increment the right phase register of **every** bond by one, and leave its amplitude register alone. The identical one-tick unitary is

\[
U=T\exp(-i\delta H_{\rm int}).
\]

The shift is a product of onsite operations. The interaction is a sum of finite-range terms. This is an autonomous **discrete-time** law. A new hopping profile is never sent to the lattice between updates. A single exponential of a finite-range Hamiltonian has the usual continuous-time lattice tails during its propagation substep. No strictly local one-step QCA or finite-range continuous-time logarithm of this product is assumed. Refining \(d\) gives a family of such regulators. A snapshot at an integer tick is assigned phase \(2\pi n/d\); the interaction during the tick samples its midpoint. Native pulse tomography can sample that very midpoint gain. The integer-time snapshot value is equivalently obtained from its neighboring midpoint measurements in the refinement limit, or from a dedicated short readout with the same zero-offset cosine transduction. Finite midpoint and endpoint phases are different experimental timestamps.

There is a continuous-clock counterpart on a finite graph. Give the two endpoint phases continuous angles and replace the shift by the local momentum \(p_{R,e}=-i\partial_{\theta_{R,e}}\). The time-independent generator

\[
H_{\rm rotor}=\sum_e p_{R,e}+H_m+
\sum_e\left[1+\tfrac14 u(S_e)\cos(\theta_{R,e}-\theta_{L,e})\right]H_e
\]

transports each phase difference at speed one. The method of characteristics then gives precisely the time-ordered Wilson evolution along each initial phase trajectory. On a finite fermion lattice the interaction is a bounded perturbation of the self-adjoint translation generator. A normalizable packet supported within angular distance \(\varepsilon\) of the desired phase on each edge approximates its trajectory over any finite time \(T\). The difference of the conditional matter unitaries is at most \((T\varepsilon/4)\sum_e\|H_e\|\) by Duhamel's formula at fixed cutoff. Shifted relative-phase packets have identical individual endpoint marginals if their joint wavefunction depends only on the relative angle. This ideal directed rotor has momentum unbounded below; perfectly sharp angle states are generalized eigenvectors. The finite clock simulation uses the normalizable sharp offsets and discrete unitary above. A companion construction with quadratic rotor energies gives a bounded-below time-independent Hamiltonian and controls recoil at fixed cutoff and observation time. [Bound and numerical recoil test](autonomous_rotor.md)

Prepare a product of edge states with sharp offsets and an independent matter input. In each joint eigenspace \(H_{\rm int}\) acts on the matter precisely as the Wilson Hamiltonian with those edge coefficients. The subsequent shift maps each bond coherently to \(|\Phi_{n+1,s}\rangle\). Iteration gives factorization between clocks and matter at every integer tick for every matter input. These statements also hold for other controller states supported in a single joint difference eigenspace. A diagonal mixture of matching endpoint labels in place of the Bell state realizes the same conditional dynamics. Consequently the test establishes a role for relational data and leaves the necessity of entanglement open.

For homogeneous \(n,s\), the resulting bright and dark branches \(u=1,0\) have \(J(t)=1+\cos(t+\phi)/4\) and \(J(t)=1\). These two preparations on the same hardware realize different entire histories. Two choices of \(\phi\) alone are translated origins of time for the same periodic history. For a spatially varying sharp encoding, choose \(u_e\) independently on each bond, for example the value of a smooth material profile at its midpoint. All one-end marginals remain identical. The free shift preserves each encoded amplitude indefinitely. Thus the spatial pattern is prepared data in a conserved register, and the alignment of the phases is prepared initial order. On a finite patch an affine ramp can be represented exactly if the spacing of the amplitude levels divides its native bond increment and its offset. For generic rounding, \(\Delta u\to0\) controls coefficient values. The stronger \(\Delta u=o(a_{\rm lat}^2)\) suffices to make level rounding disappear even in pointwise centered second differences. A more economical encoding can use exact ramps or smoothing with a declared resolution.

## Explicit controller and price measurements

The controller calculation retains both endpoint registers in their product basis, with \(d=32,L=3\), so each has 96 levels. The eight-dimensional probe comprises the two ends of one native Wilson port and its four spinor components. We apply the full controlled edge exponential and local cyclic shift for eight ticks starting from a phase-sensitive matter superposition. The largest vector-norm distance to the predicted shifted Bell records times the independently evolved matter state is \(4.90\times10^{-15}\). Final endpoint marginal entries agree with \(I_{96}/96\) within \(1.0\times10^{-16}\). The exact factorization proof above covers the simultaneous overlapping bonds of the whole lattice. This finite simulation directly tests one edge of the control construction.

For the snapshot meter, we compute spin-averaged short-pulse transfer on each of the four actual Wilson ports, with the other ports detached. This has the same first nonzero hop coefficient as the intact array. Two durations (\(0.02,0.01\)) eliminate the leading finite-duration bias in the inferred gain. The unchanged inverse-amplitude circuit converts the four measured gains into the price Gram. Its maximum absolute discrepancy from \(J^{-2}I\) is \(6.7\times10^{-12}\). Separately, we draw 240,000 four-port Gaussian drives. Of these, 225,266 pass the radial gate. One independent uniform threshold in the fixed interval \([-9,9]\) determines all bills in each admitted drive. The finite chart is its center and four outgoing neighbors. Raw prices below are calibrated using the known truncated-normal projection constant, retaining both the fixed threshold width and chart admission fractions. Errors shown are one binomial standard error; all computations use fresh statistical copies. [Archived service, routing hypotheses and spectral identification](../../QRT_lorentzian_endpoint_reconstruction/docs/anisotropic_rods.md)

| Clock phase before native tick | \(u\) | Actual midpoint \(J\) | Predicted outgoing edge length | Calibrated bill from sampled cuts |
|---|---:|---:|---:|---:|
| \(0\) | 1 | 1.248796 | 1.38698 | \(1.39764\pm0.01178\) |
| \(\pi/2\) | 1 | 0.975496 | 1.77556 | \(1.78022\pm0.01318\) |
| \(\pi\) | 1 | 0.751204 | 2.30570 | \(2.30295\pm0.01482\) |
| \(0\) | 0 | 1 | 1.73205 | \(1.73484\pm0.01303\) |

The normalized pair bill for a particular fixed homogeneous chart is a ratio of mean spans. Its overall scale cancels. Integrating out the sampled threshold gives the same estimated ratio 0.335024 for every listed preparation. Thus the calibrated raw lengths distinguish the four metric scales up to coincidences, while the normalized shared-label spectral value of each pair is invariant under uniform dilation. The local price circuit is inherited and uses no measured flight time. The transduction from measured gain to resistance \(1/J\) is a constitutive choice. A field changing appreciably during a long communication task would require specifying when the referee samples and retains the cut. The snapshot rods here use separate, identically prepared specimens; global dynamical event prices are a stronger observable.

## Which homogeneous clock states support one matter history?

Take an independent incident probe and arbitrary controller states supported on branches homogeneous across the tested material. After tracing out the registers the massless matter channel is a random unitary,

\[
\mathcal E_k(\rho)=\sum_b p_b e^{-i H_0 I_b(k)}\rho\, e^{iH_0 I_b(k)},\qquad
I_b(k)=\delta\sum_{j=0}^{k-1}J_b(j+\tfrac12).
\]

The statement also covers coherent superpositions of the homogeneous branches because their shifted clock eigenspaces stay orthogonal. Coherences within operationally degenerate histories are unrestricted. At a fixed time an exactly unitary output channel on the full matter algebra requires all supported unitaries to be proportional. This follows from the rank-one Choi matrix of a unitary channel, or by requiring every pure input to stay pure. For all times over an interval, with a nonzero continuously resolvable energy difference, equality forces equality of the accumulated \(I_b\) and then the speed histories. A finite stroboscopic test can have phase aliases; access to arbitrarily short probes, or to an interval of Bloch energy differences, removes them. For the cosine law equality of two successive gains with \(\sin(2\pi/d)\ne0\) fixes the real and imaginary parts of \(u_b e^{i\phi_b}\). Thus support on **one effective complex amplitude** is necessary and sufficient in this homogeneous class for deterministic single-history propagation of arbitrary probes, under that temporal or energy resolution. This includes the degeneracies \((u,\phi)\sim(-u,\phi+\pi)\) and the phase blindness at \(u=0\). A coarse observation, one initial spinor, or one final time need not discriminate branches. This criterion addresses matter propagation; the vacuum and modular comparisons specify additional requirements on the state.

For the equal mixture of \(u=1\) and phases \(0,\pi\), the first instantaneous coherent slope is set by \(\mathbb E J=1\), while short-pulse transfer onsets measure \(\sqrt{\mathbb E J^2}=1.030776\). Their equality on all inputs would require \({\rm Var}(J)=0\) at that instant. After eight ticks the directly propagated carrier has purity **0.98968145**, although every homogeneous sharp branch preserves input purity exactly. The trace distance to propagation at the mean integrated speed is 0.00518617. This distinguishes classical or coherent uncertainty across resolved clock histories from one geometry for unconditioned matter. The finite response persists despite identical one-end clock marginals. Measuring and conditioning on the recorded branch defines a different process.

## Regional algebra and energy

For the product of sharp Bell clocks, complete interior bonds are pure and cut bonds expose maximally mixed endpoint halves. On their regional support the clock modular operator contributes an additive constant and zero modular commutator. The modular tests concern the propagating field algebra, on which the clock sector factorizes. Comparing full controller algebras across distinct pure interior records requires choosing how to identify different support projections. At a fixed material cut the clock entropy is the number of crossing edges times \(\log D\); a change in the selected site mask can change that number. The controller acts one way on these sharp histories, and the law supplies no equation for its response to stress, no general stationarity of entropy and no energetic cost for preparing synchronization. The finite discrete-time model also supplies no separate conserved continuous laboratory energy. [Reproducible calculation](../code/controller.py) · [Numerical data and negative control](../results/controller.json)
