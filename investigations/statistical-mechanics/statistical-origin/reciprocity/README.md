# Which static susceptibility could produce the relational equation?

Two occupied three-dimensional BCC models give different answers. In the previous strain-dependent Wilson sea the static reciprocal response is measurable, but a slowly varying matter load mainly changes strain. Its curvature response per unit matter energy vanishes at long wavelength. In a new model a local collective relationship coordinate directly changes the hopping. Pairing the occupied Wilson sea with oscillator matter eliminates the vacuum load on this coordinate. Its measured static curvature per unit *excitation* energy has a finite infrared limit. A separate calculation of the flat detector entropy gives a coefficient orders of magnitude below the one that this excitation response would require in the relativistic ball law.

All variations in this report compare static preparations or their susceptibilities. The base lattice spacing, rest-clock unit and \(\hbar\) equal one. We keep the numerical choices \(\kappa=\gamma=1/4\) of the [occupied strain model](../../../emergent-geometry/collective-geometry/strain/README.md) in both experiments. We choose one detector and report its physical dimensions. Neither an entropy measurement nor a target curvature enters the microscopic parameters.

## Occupied strain and an independently measured Maxwell relation

In the earlier Hamiltonian each station carries a displacement \(Q\) and the bond \(d=(1,\pm1,\pm1)\) has strain \(e=d\cdot(Q_{x+d}-Q_x)/3\). Its native Wilson operator \(h_e\) has coefficient \(G(e)=1+\gamma\sin e\). There is a mechanical cost \(\kappa|\Delta Q|^2/2\) per edge. We use the half-filled matter ground state at each clamped configuration, then relax the static strain. This is the adiabatic energy surface of the joint problem, exact for the clamped fermions and leading in large oscillator inertia at fixed finite lattice. A quantum equilibrium with arbitrary finite inertia can renormalize these numbers. In particular zero-point fluctuations of the hopping enter an RMS rod.

The background hydrostatic strain \(s\) minimizes the sea-plus-spring energy on the uniform branch. For a nonzero wave vector \(q\hat x\), a longitudinal displacement induces a strain \(\sigma\cos(qx_{\rm mid})\) of equal amplitude on every bond direction. Apply a genuine onsite mass source \(-j\cos(qx)\psi^\dagger\beta\psi\), which leaves all hopping operators unchanged, and a generalized longitudinal pressure conjugate to \(\sigma\). A unit cosine has mean square \(1/2\), so the pressure term per station is \(-p\sigma/2\). These sources measure neighboring static equilibria. They need no prior knowledge of a modular operator.

Let \(h,m\) denote the Fourier amplitudes of bond energy and onsite mass polarization, and \(\Pi\) the clamped zero-temperature response matrix. First-order interband perturbation theory gives \(\Pi_{hm}=\Pi_{mh}\). About \(g_0=G(s)\), the force and matter equations are
\[
 C\sigma=p-G'\delta h,\qquad
 \delta h=\Pi_{hm}j-\Pi_{hh}G'\sigma,\qquad
 \delta m=\Pi_{mm}j-\Pi_{mh}G'\sigma,\qquad
 C=36\kappa+G''(s)h_0 .
\]
Here \(h_0\) is the occupied energy of the unscaled Wilson operator per station. The \(G''h_0\) term follows from differentiating the native gain twice. It is included before eliminating the strain. The small-wave strain is a derivative of a displacement, so the acoustic pole of displacement cancels in its static strain compliance. Differentiation of one relaxed ground-state energy yields
\[
 \partial_j \sigma=\partial_p m=
 -\frac{G'\Pi_{hm}}{C-(G')^2\Pi_{hh}}.
\]
Independent positive and negative sources in a real-space period-four torus give **0.0070272577** and **0.0070272590**, respectively. The two measurements minimize the native energy separately. In a stationary state of the full quantum Hamiltonian the mean displacement force also vanishes by the momentum commutator. Replacing the mixed expectation \(\langle G'(e)h_e\rangle\) by \(G'(\langle e\rangle)\langle h_e\rangle\) beyond the adiabatic limit would require another calculation.

At \(p=0\) the gain perturbation obeys \(\delta J=-(G')^2\delta h/C\). The strain-induced change of the three diagonal components of the four-port rod metric includes the midpoint factor \(\cos(q/2)\). The scalar curvature of the linearly interpolated perturbation is \(-4g_0q^2\cos(q/2)\delta J\). The reference matter energy density for this diagnostic is \(g_0^4\delta h/4\), since a material volume of four contains one BCC station. Thus
\[
 \frac{\delta R^{(3)}}{\delta\rho_{\rm bond}}=
 \frac{16 (G')^2}{Cg_0^3}\,q^2\cos(q/2).
\]
It measures 0.014926, 0.0037863, and 0.0009500 at \(q=2\pi/16,2\pi/32,2\pi/64\). A symmetric static susceptibility alone does not supply the required curvature transfer. A microscopic bond density can differ from a continuum stress tensor by derivative and regulator terms.

We also computed \(K_D\) directly from the restricted sea covariance, using a material sphere of radius 1.83 (nine stations) and preserving its proper volume to first order. The uniform compensating gain is fixed by volume alone and leaves the homogeneous sea projector unchanged. At period eight the modular slope is \(+8.501835876\) per unit onsite source and an independently rediagonalized real-space entropy gives \(+8.501835862\). At period 32 and fundamental momentum, both the matter slope \(+14.62271\) and the area slope \(+0.0000317502\) are positive. This small ball admits no positive coefficient for this tangent. The result includes the Wilson cutoff response to a mass source. We did not identify it with the conformal stress first law or transfer a flat coefficient from another reservoir. [Static derivation implemented in Bloch and real space](response.py) · [Susceptibilities, modular slopes and controls](results.json)

## A protected static gain with occupied matter

The candidate changes a microscopic interaction, while retaining the same connected BCC Wilson graph and price rule. Each station has a scalar oscillator \(u_x\), interpreted as a local relative displacement internal to a relationship register. The classical value of a metric is inferred only after measuring its hopping. The kinetic term is \(p_x^2/(2M)\), and the spring energy is \(\kappa\sum_{\langle xy\rangle}(u_x-u_y)^2/2\). The port gain is the endpoint average of \(1+\gamma\sin u_x\), hence positive and bounded. Fix the spatial mean at the outer boundary. Without that choice a constant physical gain labels a family of degenerate vacua in the static approximation.

For a frozen field let \(h[u]\) be the single-particle matrix of the massless native Wilson fermion. Its four anticommuting Dirac matrices possess an onsite chiral grading. In the grading basis \(h[u]=\left(\begin{smallmatrix}0&D[u]\\ D[u]^\dagger&0\end{smallmatrix}\right)\) for every edge profile. Occupying its negative levels gives energy \(-\sum_i s_i(D)\). Introduce one complex oscillator per column of \(D\), with canonical kinetic energy and squared frequencies given by \(D^\dagger D\). This quadratic matter interaction remains finite range because \(D\) contains only onsite and neighboring terms. Each complex normal mode contains two real oscillators. Their combined zero-point energy is \(+\sum_i s_i(D)\). Thus the static matter vacuum energy is exactly zero for **every** frozen gain pattern. On three finite profiles the two independently computed energies cancel to \(1.5\times10^{-14}\). The construction uses an explicit extra matter species and exact spectral pairing. It fixes no entropy or area coefficient. The pairing is a design hypothesis, including the equality of microscopic dispersions. We have not shown its protection against arbitrary changes of the Hamiltonian or proved supersymmetry for the moving relationship coordinates.

There is no chosen vacuum pressure or adjustable gradient counterterm. Positivity of the paired matter Hamiltonian at each fixed \(u\), plus the spring and kinetic energies, also gives a lower bound in the quantum joint model. A finite antiperiodic matter box makes the vacuum locally nondegenerate. In the large-inertia limit on a finite graph with the unbound mean mode fixed, quantum fluctuations of \(u\) are \(O(M^{-1/4})\). After a sitewise canonical rescaling, the leading relationship state is the ordinary acoustic Gaussian vacuum. Smooth variations of the gapped finite-volume matter vacuum give vanishing dressing in this limit. The diagonal adiabatic potential from the motion of the paired vacuum is of order \(1/M\), below the oscillator energies \(O(M^{-1/2})\). This is an order of limits, not a uniform bound at infinite volume. The experiments concern the leading static/adiabatic sector.

For a weak, stationary positive-band occupation, the native elastic equation is particularly simple. Consider the fundamental Fourier component \(u\cos(qx)\), with uniform mean support fixed. An axial BCC spring has eigenvalue \(\kappa\lambda(q)\), where \(\lambda(q)=8[1-\cos q]\). Let \(\delta h_{\rm ex}\) denote the per-station cosine component of the extra native matter energy, with each edge shared between its ends. It is an independently measurable expectation at the flat reference. The static variational equation is
\[
 \kappa\lambda(q)\,\delta u_q=-\gamma\,\delta h_{\rm ex}(q).
\]
This follows by differentiating the microscopic eigenenergy with respect to each \(u_x\). The factor \(\gamma\) measures the sensitivity of the physical hopping. A stable displacement cost proportional to \(q^2\), coupled *directly* to the measured gain, gives the inverse Laplacian. The same cost coupled through strain in the other model furnished a regular response.

We used an eigenstate preparation to measure the effect. An axial antiperiodic twist gives degenerate positive-band waves at opposite longitudinal momenta, at fixed transverse Bloch phases. Dilute excess occupation splits this multiplet in a cosine distortion and selects a stationary standing wave. The two translated choices of distortion have opposite first-harmonic signs. The linear response uses the lower branch on the positive side. The constant component of the excitation load is absorbed by the fixed mean, and equivalently cancels in a contrast of the translated branches. To first order, only the uniform and first-harmonic components occur. Independent finite dilute-density minimization of the sea-plus-companion-plus-excitation-plus-spring energy gives the same displacement. For example, at period 16 the analytic displacement slope per excess density is 0.26031445 and finite minimization at density \(10^{-4}\) gives 0.26032123. This uses the low-density occupation as a virtual thermodynamic control, not a time derivative or an assumption about the entropy of a stationary ball.

The three diagonal entries of the rod Gram now contain \(\cos^2(q/2)\), one midpoint factor from sharing the link between the two endpoint registers and one from the forward-star readout. The off-diagonal shear has zero contribution to the scalar curvature for a wave along \(x\). Writing \(\delta\rho_{\rm ex}=\delta h_{\rm ex}/4\) per unit proper volume at the flat reference gives
\[
 \frac{\delta R^{(3)}}{\delta\rho_{\rm ex}}=
 \frac{16\gamma^2q^2\cos^2(q/2)}{\kappa\lambda(q)}
 \longrightarrow \frac{4\gamma^2}{\kappa}.
\]

| Axial period | Measured curvature per excitation density |
|---:|---:|
| 8 | 0.898817 |
| 16 | 0.974398 |
| 32 | 0.993581 |
| 64 | 0.998394 |

The stiffness and gain give an infrared prediction of **1** at the fixed parameters. The ratio uses the signed Fourier component. In the ground-state density wave the sign of curvature follows the sign of the local excitation energy modulation. This is a microscopic example of a positive reciprocal curvature susceptibility in the static scalar channel. No spin-two response or equality of the sound and matter velocities follows.

Selection of a translated static branch is part of this measurement. Take the large-inertia limit at fixed finite box and nonzero dilute occupation before taking the one-sided occupation derivative, or select the translation phase at the boundary. At fixed finite inertia a translation-invariant stationary state on a finite torus can superpose the two distortions and have zero mean cosine signal. The calculation does not claim finite-size spontaneous symmetry breaking in that state.

## Independent entropy coefficient

At \(u=0\) the coordinate used by the rod is the acoustic relationship oscillator. The paired fermion **and** its bosonic companion belong to \(M\) in the complete-minus-matter detector. In the leading rescaled adiabatic vacuum described above, both factor jointly from the acoustic state. Their entire matter mutual information therefore cancels in \(E_\epsilon\). This permits a same-model flat entropy measurement at the physical coupling \(\gamma=1/4\), to this order, by computing only the acoustic covariance. A finite-inertia calculation would have to retain both dressed matter species in the subtraction. Treating the companion as an additional relationship register would define a different experiment.

For two flat slabs with equal width and separation, we integrated their Gaussian half mutual information per material area over the native transverse Brillouin zone. At the reference \(J=1\) this is the proper area. The symbol of the spring is \(8\kappa[1-\cos k_x\cos k_y\cos k_z]\). Independently changing the oscillator mass rescales all positions and momenta inversely and leaves every reduced entropy unchanged.

| Proper gap, \(a=1\) | Measured \(\eta_\epsilon\) | \(\epsilon^2\eta_\epsilon\) |
|---:|---:|---:|
| 2 | 0.000489662 | 0.00195865 |
| 4 | 0.000137030 | 0.00219248 |
| 8 | 0.0000351908 | 0.00225221 |
| 16 | 0.00000885429 | 0.00226670 |

If \(\delta\langle K_D\rangle_{\rm ex}=2\pi\int w\,\delta\rho_{\rm ex}\) and the curvature variation is the measured one, the fixed-volume ball law would require \(\delta R^{(3)}/\delta\rho_{\rm ex}=4\pi/\eta_\epsilon\). The stiffness prediction for that coefficient is \(\pi\kappa/\gamma^2=12.56637\), orders of magnitude above every measured flat density. No entropy coefficient was refitted. A local canonical change \(u\mapsto c u\) rescales the stiffness and gain derivative together and cannot remove the discrepancy.

This comparison concerns the excitation part of the modular first law. Changing the equilibrium gain can also change the two matter vacua, boundary terms, and their regional modular expectations on a fixed physical detector. The exact cancellation of the global vacuum energies does not establish cancellation of these regional terms. In addition, an exact curved common lapse has not been shown for this paired model. Inferring the entire ball balance from the excitation susceptibility would require those additional results. [Paired spectra, spontaneous density wave and independent slab calculation](paired_gain.py) · [Complete numerical measurements](paired_results.json) · [Fixed-volume equilibrium interpretation](https://arxiv.org/abs/1505.04753)

### The complete matter response on a finite ball

We directly evaluated the two matter modular generators on a period-eight BCC torus. Its three physical twist angles \((\pi,0.7\pi,0.45\pi)\) select the transverse band used in the force measurement. A central material radius 1.83 contains nine BCC sites. The readout compares the two translated static branches, both with the same excess density \(\nu\), via \((O_+-O_-)/(2\nu)\) as \(\nu\downarrow0\). Each branch fills the sea and adds equal small Gaussian occupations of its two lowest positive spin modes. The companion is in its frozen-field quantum vacuum. This contrast measures the spatially varying response at fixed total particle number between the two preparations. Both approach the same filled, paired reference. No material site crosses the central mask for sufficiently small perturbations. The proper-volume adjustment shifts the continuum-interpolated area by
\[
 \dot A=8\pi R^2\gamma\cos^2(q/2)\dot u_q
 \left[\frac{3j_1(qR)}{qR}-j_0(qR)\right]
 =0.26241111.
\]
The off-diagonal shear integrates to zero on this round reference. A separate equal-width, gap-one slab calibration gives \(\eta_1=0.00114960864\).

For the fermionic reference we formed \(k_D=\log[(1-C_D)/C_D]\). For the complex-oscillator reference, \(S_D=2\,\mathrm{tr}\,s(\sqrt{X_DP_D})\) on the complex representation, with \(s\) the entropy of one real oscillator. Its first differential is the linear reference modular functional of the two covariance changes. This includes both real quadratures of every complex matter oscillator. Independent diagonalizations for both branch signs give the following slopes per change in excess occupation per station, using the finest density \(3.125\times10^{-7}\).

| Contribution | Reference modular slope |
|---|---:|
| Extra fermions | −3.87587059 |
| Change of the occupied fermion vacuum | +0.02094421 |
| Change of the complex boson vacuum | +0.01122322 |
| Complete matter | **−3.84370316** |
| Complete matter plus \(\eta_1\dot A\) | **−3.84340149** |

The separate derivative of the two regional entropies is −3.84365380 at this density. Its difference from the reference modular slope shrinks with decreasing density. The seven-digit entries identify the numerical calculations. The finite detector is coarse, and no continuum convergence for its modular balance has been established. Both matter vacua respond despite the exact cancellation of their **global** static energies. This measurement directly checks the local quantity that the infrared excitation-only comparison leaves open. [Finite-volume computation](paired_ball.py) · [Raw marginal entropies, fixed-reference currents and refinement](paired_ball.json)

From the workspace root, with NumPy, SciPy and threadpoolctl installed, run

~~~powershell
python -B investigations/statistical-mechanics/statistical-origin/reciprocity/response.py
python -B investigations/statistical-mechanics/statistical-origin/reciprocity/paired_gain.py
python -B investigations/statistical-mechanics/statistical-origin/reciprocity/paired_ball.py
~~~
