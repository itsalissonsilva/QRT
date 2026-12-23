# From the microscopic stress loop to a transverse optical measurement

The calculation uses natural units and a light scalar of mass \(m=1\). We take the Lorentzian flat saddle of the generally covariant scalar determinant with \(N=2^{20}\) minimally coupled scalar species of mass \(M=2\). One of these species provides the probe. The extra light flavor supplies the preparation. The invariants of the pulses extend to \(\sqrt{s}=3.84<2M\). Thus the heavy bath has a real retarded linear response on the entire packet support. The source and detector are distinct flavors, which isolates the singlet exchange channel between their stress vertices. A single light flavor in the loops, collective loops and changes of the external vertices are subleading in \(1/N\). Their corrections at finite \(N\) have not been bounded here.

## The spatial stress kernel

Expand the scalar model about its tuned flat saddle. In a bookkeeping representation the metric is auxiliary at the microscopic level. Eliminating it gives the scalar determinant interaction. At leading large \(N\), the response to a conserved scalar source is obtained by summing the scalar stress bubbles. The flat-saddle condition cancels the zero-momentum part of the collective inverse propagator. All numbers below use the minimally coupled model with no bare curvature or curvature-squared terms. The vacuum subtraction and the covariant regulator determine the remaining coefficients before the optical comparison. The microscopic determinant already fixes how trace and traceless stresses enter its quartic vertex. The massless pole comes from the collective sum. [Original construction](https://arxiv.org/abs/1610.08521) · [Covariant Pauli–Villars version](https://arxiv.org/html/2512.06132v1)

Here is a direct evaluation independent of the curvature expansion. At Euclidean rest momentum \(Q\), write \(x=Q^2\), \(A=\ell^2+M^2\), \(B=(\ell+Q)^2+M^2\). The spatial stress vertex inside the two-propagator loop is

\[
v_{ij}=\ell_i\ell_j-\frac{\delta_{ij}}{4}(A+B-x).
\]

The connected stress correlator is \(2N\int v_{ij}v_{kl}/(AB)\) with covariant Pauli–Villars weights. Analytically continue \(x\) to \(-s-i0\). For \(a=M^2,\ L=\Lambda^2,\ \Lambda=512\), define \(W(t)=e^{-at}-e^{-Lt}[1+(L-a)t+(L-a)^2t^2/2]\) and \(I_p(z)=\int_0^\infty dt\,W(t)e^{-zt}/t^p\). With a Feynman parameter \(\alpha\), set \(z=x\alpha(1-\alpha)\) and use angle brackets for integration over \(\alpha\in[0,1]\). The momentum-dependent correlator is

\[
\Delta C_{ij,kl}=\frac{N}{8\pi^2}
\left[A_1(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})+B_1\delta_{ij}\delta_{kl}\right],
\]
\[
A_1=\tfrac14\langle I_3(z)-I_3(0)\rangle,\qquad
B_1=A_1+\tfrac{x}{4}\langle I_2(z)\rangle+
          \tfrac{x^2}{16}\langle I_1(z)\rangle-\tfrac{x}{8}I_2(0).
\]

The last term arises when a numerator cancels one of the two internal propagators. Dropping it changes the trace response at order \(s\). The code evaluates the radial tadpole from its regulated proper-time integral and uses primitives of \(I_1(z)\) for the finite differences, avoiding the subtraction of two nearly equal quartic moments. [Six-component loop solver](collective_loop.py)

For small \(x\), \(A_1=-xI_2(0)/24+O(x^2)\) and \(B_1=xI_2(0)/12+O(x^2)\). With a unit-normalized basis of symmetric spatial tensors, the eigenvalues of \(\Delta C\) on the five traceless and one trace components are therefore \(M_{\rm P}^2s\) and \(-2M_{\rm P}^2s\), with \(M_{\rm P}^2=N I_2(0)/(96\pi^2)\). The spatial Gram strain is \(h=-2\Delta C^{-1}T\); the factor follows from the two scalar metric vertices, each normalized by the action. Thus

\[
h_{ij}=\frac{(\operatorname{tr}T)\delta_{ij}-2T_{ij}}{M_{\rm P}^2s}
   +O(s^0 T).
\]

The trace eigenvalue is the response to a conserved timelike source. There are six constrained responses at timelike transfer, not six on-shell gravitational polarizations. The independent curvature-form-factor and scalar oscillator calculations reproduce the inverse kernel at finite \(s\). Terms of order \(s\) relative to the pole split the two channels. [Independent calculation](composite/README.md)

## Preparation and statistical response

We regenerate the free external legs of the tagged light field on this saddle with the same normalized three-dimensional packet construction and source tensors as the previous experiment. In each of the three bands the invariant-mass half-width is \(0.24\) and \(|\mathbf P|<0.24\). A real preparation \(B^{ij}T_{ij}\) selects a normalized pair \(\Phi_B\). Its mean energy \(E_B\) fixes \(a^2=E_\star/(E_B-E_\star)\) for the state \((|\Omega\rangle+a e^{i\varphi}|\Phi_B\rangle)/\sqrt{1+a^2}\). The total excess energy is \(E_\star=10^{-4}\) for every band and orientation. The phases \(\pi/6,5\pi/6\) have the same sine and opposite cosine. In the interference part of the unweighted half-horizon flux the weighting is \(\sin\varphi/D\). In its first affine moment the weighting is \(-\cos\varphi/D^2\), with \(D=P\cdot k>0\). The diagonal excited-state contribution is identical for the two phases. The reported moment and area for the first phase are half their respective differences between the states.

For the tagged matter wedge, \(c=-2\pi\int d^2y\int_0^\infty dv\,v\,\delta T_{kk}\). Integrating the entire plane restricts \(\mathbf P\) to \(q\mathbf n\), retaining the original full packet normalization. The boost transformation of its stress into the rest frame is performed mode by mode. This uses the wedge boost of the tagged field at leading order. In the full generally covariant theory a perturbation of size \(1/N\) in each of \(N\) bath species can change the total stress at order one. Computing a gauge-invariant regional modular observable, including gravitational dressing or boundary variables as applicable, is an independent open problem. [Previous packet implementation](../QRT_interacting_vacuum_pulse_test/pulses/packets.py)

## Optical readout during the pulse

For a tagged mass-\(M\) probe with incident on-shell momentum \(\ell\), acquire the driven response at \(\ell+\sigma P\) with \(\sigma=\pm1\). The spatial vertex in the rest frame of \(P\) is

\[
V^{(\sigma)}_{ij}=2\ell_i^*\ell_j^*+\delta_{ij}\sigma(\ell\cdot P).
\]

Stars refer to rest-frame spatial components. This vertex follows by differentiating the massive scalar action. Contracting it with the inverse bubble and the preparation gives a sideband field proportional to \(-V^{(\sigma)}:h/[2(s+2\sigma\ell\cdot P)]\). This specifies an in-pulse, gauge-fixed interferometer calculable from the model. We remove the known free-probe detuning and average the two observed sidebands. Counterpropagating launches in a transverse direction remove terms odd in the launch momentum. Subtracting \(E_\ell^2/M^2\) times the independently computed rest-clock signal removes the longitudinal boost of the clock. The slopes for two orthogonal transverse directions, divided by \(2|\boldsymbol\ell|^2\) and summed, give the transverse area. The test uses \(|\boldsymbol\ell|/M=0.55,2,5\).

For the full-plane aperture the transverse displacement divergence integrates away. As a check the measured area per mode reproduces \((h_{11}+h_{22})/2\). In the infrared, conservation then gives \(\delta A=T_{kk}/(M_{\rm P}^2D^2)\); combining it with the separately computed boost fixes the *required* density \(2\pi M_{\rm P}^2\). Neither this equality nor either entropy density was used in the detector. [Pulse and detector calculation](pulse_test.py)
