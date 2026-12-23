# The weight of the same excitation in different balls

In one occupied BCC vacuum the microscopic completion calculation gives a nonconstant modular cost for an excitation of fixed energy. Both the location of the excitation and the choice of ball change that cost. The measured rods keep the same metric in every preparation. Consequently the statistical weight acquires the relativistic spatial dependence while the proposed curvature compensation fails.

## What defines a completion in this system?

The fixed Hamiltonian is the previously studied \(H=U(H_q+H_f)U^\dagger\), with two half-filled Wilson flavors, an acoustic relationship coordinate, and the onsite joint unitary \(U=\prod_x\exp[iq_x(n_{x,\uparrow}-n_{x,\downarrow})/2]\). We use zero mean strain, the previously matched acoustic and Dirac speeds, and units \(a=c=\hbar=1\). A finite periodic regulator fixes the acoustic zero mode and uses a twist for the fermions to remove zero eigenvalues. All readouts use the dressed Dirac algebra \(U{\cal A}_{f,B}U^\dagger\). The full ball algebra gives the same modular expectation difference for the preparations below because the phonon factor stays in its reference. The bare reduced fermions alone generally have a non-Gaussian state. [Original interacting model and physical algebras](../../../emergent-geometry/collective-geometry/common/README.md)

For this massless system the environment completes quantum amplitudes in imaginary time. At finite volume the physical ground-state preparation is the long cylinder of the microscopic transfer operator \(e^{-sH}\), with fixed normalizations on the regulator. The unobserved ports are summed over before closing the cut across \(B\). The free dressed representation makes this calculation independent of a supplied regional state or modular weight. Let \(h\) be the measured one-body Wilson hopping matrix, with inside and exterior blocks \(a,e,b\), respectively \(h_{BB},h_{\bar B\bar B},h_{B\bar B}\). Exact elimination yields
\[
 G_B(z)=\big[z-a-b(z-e)^{-1}b^\dagger\big]^{-1},\qquad
 C_B=\tfrac12\left[I+\tfrac{1}{\pi}\int_0^\infty (G_B(i\omega)+G_B(i\omega)^\dagger)\,d\omega\right].
\]
These follow from a block inverse and the sign-function representation of the filled projector. The matrix self-energy contains propagation out of the ball, through all compatible exterior orbitals, and back. At temperature zero the normalized many-body completion operator is
\[
 W_B=\det(I-C_B)\exp[-f^\dagger k_B f],\qquad k_B=\log[(I-C_B)/C_B].
\]
The determinant and exponential are interpreted on Fock space; the determinant prefactor is scalar. Distinct compatible exterior amplitudes can interfere. For the global interacting model the onsite \(U\) transports this result to the dressed algebra. Its action factorizes across *every* material cut.

An independent calculation starts with the actual real-space edges of a period-eight graph, eliminates 113 exterior stations and integrates its resolvent at 40 quadrature points. The 60 interior one-particle occupations agree to \(2.2\times10^{-15}\) with Fourier projection onto filled modes and direct ball reduction. The two methods give the particle-hole modular cost 2.37203426655. No geometric lapse entered either one. [Exterior contraction](exterior.py) · [Measured agreement and two-copy control](exterior.json)

## The relativistic limit and the independent rods

The massless Wilson cone tends to a Dirac field in flat space. For the conformal vacuum, the cut Euclidean ground-state preparation about a planar entangling surface is angular evolution through \(2\pi\). Euclidean rotation invariance and reflection positivity identify its generator with the physical boost. The conformal map from the wedge to the causal domain of the ball transports this angular evolution to the ball modular flow. At \(t=0\) the transported vector is \(2\pi w_B\partial_t\), where \(w_B=(R^2-|x-c_B|^2)/(2R)\). The generator of this stress-tensor transformation gives \(K_B=2\pi\int_Bw_BT_{00}d^3x+\mathrm{constant}\). This derivation uses a Lorentz-invariant conformal vacuum and its physical stress tensor. Neither a classical count nor overlap consistency in isolation implies it. The finite-regulator Wilson logarithm used below is an independently calculated matrix. [Vacuum ball conformal map](https://arxiv.org/abs/1102.0440)

The original inclusive resource instrument reads all the outgoing flavors of the Wilson port. Its link factor \(V_{xy}=\exp[i(q_x-q_y)\tau_z/2]\) has \(V_{xy}^\dagger V_{xy}=I\) as an operator. The squared inclusive gain is consequently one for each of the four directions on the physical specimens, regardless of the occupations of the tested flavor. The native distinguishable readout rail avoids Pauli blocking. In the calibrated cut service, \(L=I-\boldsymbol1\boldsymbol1^T/4\) and the tetrahedral direction matrix \(D\) gives \(D^T L^2D/4=I_3\). Material translations therefore have their Euclidean proper length, and every ball here has its proper volume and proper area fixed under the source. Varying the center or radius selects a *different* ball; no radius change is made to force an entropy identity for a given ball. In the transported matter preparations the acoustic vacuum remains unchanged, as does its contribution to the flat collar mutual information after subtracting the dressed matter mutual information.

## Equal-energy translations and the completion weights

Start from a Gaussian material orbital with envelope \(g(x)\propto e^{-|x|^2/(4s^2)}e^{ik_0x_1}\) and spinor \((1,0,0,0)^T\). Translation moves the same source. Use the physical band filter \(p=P_+g/\|P_+g\|\) and the chiral partner \(v=\Gamma p\), with \(\{\Gamma,h\}=0\), to add a particle and remove a valence electron. Both are exact in-band states and the preparation preserves total charge. The projected state is localized with tails; the computations use its complete energy density. A source that prepares the pair with probability \(\lambda\) gives the one-sided tangent \(\delta C=pp^\dagger-vv^\dagger\) at \(\lambda=0\). It can equivalently be prepared by mixing opposite phases of a coherent two-orbital rotation. This is a virtual comparison of physical preparations. The traveling pair is not a stationary ground state; the static source experiment below addresses that requirement separately.

The excitation's physical energy is \(2p^\dagger h p\). The local energy increment is \(e_x=2\,{\rm Re}\,p_x^\dagger(hp)_x\), assigning half of every bond energy to each end. Its sum equals the measured total energy. We independently compute the exact cost \({\rm Tr}_B k_B\delta C_B\) and \(2\pi\sum_{x\in B}w_B(x)e_x\). The latter uses the full packet, including the loss of energy beyond the ball. No point-particle fit, effective radius or lapse rescaling is used.

At period 64, \(R=8.5,\ s=0.245R,\ k_0R=1.75\), every row has physical excitation energy 0.80796552. The independent continuum column uses an ideal Dirac dispersion and the corresponding continuously projected Gaussian of the same scaled width and carrier. These data refer to one flavor; rotating both the carrier and separation through \(90^\circ\), rotating the spin, and using the second flavor gives the same energy and regional modular cost by symmetry and direct recalculation.

| Proper displacement | Particle probability in \(B\) | Regional logarithm | Finite-band energy with \(2\pi w_B\) | Continuum stress integral |
|---:|---:|---:|---:|---:|
| 0 | 0.9575 | 16.9605 | 16.7626 | 17.6955 |
| 2 | 0.9443 | 15.7664 | 15.6149 | 16.4718 |
| 4 | 0.8871 | 12.4514 | 12.3385 | 12.9875 |
| 6 | 0.7369 | 7.9263 | 7.7060 | 8.1045 |

One can hold the physical packet at the origin and displace each measuring laboratory by the negative of the tabulated displacement. With the packet prepared at reference scale 7.5, its energy is 0.89821944 for both radii. The concentric \(R=5.5,7.5\) balls give costs 9.1762 and 17.1577. Moving each ball center by four gives 4.2664 and 11.2651. These are distinct regional costs for a single fixed global preparation.

To assess finite resolution, we held \(s/R,k_0R\) fixed and repeated the central-ball measurement at \(R/a=5.5,7.5,8.5\). The costs were 15.4210, 17.1577 and 16.9605. At \(R/a=5.5\), enlarging the period from 48 to 64 changes the result by 0.0116. The finite-radius data depend on mask registration and do not give a monotone extrapolation. At \(R=8.5\), changing the occupation-log cutoff from \(10^{-13}\) to \(10^{-11}\) changes the central cost by 0.00151. A separate spectral calculation of the ideal continuum wave and angular/radial quadrature on the sphere gives limiting center cost 17.6955. Two continuum grid and box choices change it by less than 0.00002. Here \(ER\to7.2837\). The energy of the extended scaled packet itself falls with \(R^{-1}\), but the *absolute* modular response stays finite, and \(\eta_\epsilon\delta A=0\) at every scale. [Lattice packets and logarithms](packets.py) · [Raw spatial and regulator measurements](packets.json) · [Continuum solver](continuum.py) · [Continuum quadrature](continuum.json)

The statistical change can also be inspected directly. In a vacuum entanglement mode of occupation \(c_i\), conditioning on its two outcomes leaves exterior squared norms \(c_i\) and \(1-c_i\). Their log odds yield the individual \(k_B\) eigenvalues from the actual slit preparation. The change of the mean reference log completion weight is minus the measured modular cost. This equality describes one readout of \(W_B\); it cannot provide an independent dynamical compensation. A second measurement compares two completed copies by swapping the region. Let \(t={\rm Tr}(\sigma_B\rho_{B,{\rm pair}})/{\rm Tr}\sigma_B^2\). At displacements 0, 2, 4 and 6 it is \(0.003722,\ 0.006136,\ 0.022162,\ 0.103651\). The effective number \(({\rm Tr}\rho_B^2)^{-1}\) thus has logarithmic slope \(2(1-t)\), directly following from the mixture. This is a check of the changing statistical distribution, with no interpretation as an additional gravitational entropy. Determinant calculation on the full small-ball modes reproduces the rank-two overlap calculation, with noncommuting input covariances.

## Overlap consistency and virtual ground-state response

On the period-32 specimen consider radii 3.5 and 4.5 with centers separated by 2. Their intersection contains 51 stations. Independently diagonalizing and reconstructing both Gaussian regional states gives the same overlap covariance to \(1.4\times10^{-15}\). Nevertheless the embedded one-body generators have \(\langle p|i[k_A,k_B]|p\rangle=4.22350\) for the same positive-energy packet. Their flows are nontrivial, and changing the region changes its generator. Partial-trace consistency across overlaps imposes no cancellation against a rod-area response on the individual ball.

For a separate **two-sided static test** add the ordinary source \(h_s=h+s|g\rangle\langle g|\) in one flavor, taking the occupied negative-energy ground state anew at each \(s\). The smeared orbital is the same physical port at every translation. We also ran a strictly onsite number potential by taking \(g\) to be a single site and spinor. The latter changes no hopping edge. A smeared source can act on several nearby matter sites; it is an applied matter potential, and the source-free diagnostic rail still measures the original link. The derivative of the vacuum projector is calculated from physical particle-hole propagation,
\[
 \dot P_-=-\int_0^\infty (|a_t\rangle\langle b_t|+|b_t\rangle\langle a_t|)\,dt,\quad
 a_t=e^{-t|h|}P_+g,\quad b_t=e^{-t|h|}P_-g .
\]
The first-order *total* reference energy is zero for every translation by ground-state stationarity. The first nonzero coefficient of the excitation energy is \(\sum_{e_h<0<e_p}|\langle p|g\rangle\langle g|h\rangle|^2/(e_p-e_h)\), independent of position. On period 32 it is \(+0.23202047\) for the smooth source and \(+0.09461579\) for the onsite source, in units multiplying \(s^2\). The modular slope itself is first order. At \(R=5.5\), smooth sources at distances 0, 2, 4 give \(-0.0354371,-0.0544058,-0.1055702\) nats per unit potential. Their energy-density-weighted values are \(-0.0462026,-0.0385630,-0.0112506\); the finite-band local-stress approximation is poor for this vacuum polarization. The strict onsite slopes are \(+0.0000880,-0.0024740,+0.0018616\). A direct period-eight rediagonalization at opposite source strengths checks the susceptibility for the smooth source. No continuum value for the ultraviolet onsite susceptibility is inferred. Since each ball's rod area is unchanged, these are also finite-regulator virtual equilibrium defects. [Static sources, direct diagonalization and overlap tests](static_source.py) · [Data](static.json)

The preparation weights, modular logarithm, physical energy, rods and area in this test belong to one model. Quantum completions reproduce a spatial lapse in the conformal sector. In the same structure the inclusive gain is insensitive to the measured stress. An independently nonzero flat information density cannot overcome this missing reciprocal response.

## Reproduction

Run the four scripts from a copy of the research archive with NumPy, SciPy and threadpoolctl. The packet and static-source programs accept a shorter verification command using their archived results.

~~~powershell
python -B investigations/statistical-mechanics/completion/spatial/exterior.py
python -B investigations/statistical-mechanics/completion/spatial/packets.py --quick
python -B investigations/statistical-mechanics/completion/spatial/static_source.py --quick
python -B investigations/statistical-mechanics/completion/spatial/continuum.py
~~~
