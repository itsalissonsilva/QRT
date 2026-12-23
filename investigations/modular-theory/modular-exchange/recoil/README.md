# Autonomous modular exchange with finite-inertia BCC rotors

A normalizable state on a connected three-dimensional BCC graph undergoes matter–rotor exchange under the original bounded-below Hamiltonian. The exchange conserves energy and every bond's total rotor momentum. All local rod readings, the reconstructed ball volume and its area are stationary to first order. Nevertheless the two reference modular expectations and both correlation terms change, and their combination gives a nonzero defect. This test has one occupied carrier and finite rotor inertia. The conformal-vacuum shared-lapse theorem requires a different matter state and a sharp classical controller history.

## Hamiltonian, rods and masks

Use the existing [finite-inertia completion](../../../emergent-geometry/common-state-sector/docs/autonomous_rotor.md) and the amplitude records of the [affine common-geometry preparation](../../../emergent-geometry/common-state-sector/docs/affine_sector.md). On each oriented edge in the zero-total-momentum subspace let \(|k\rangle_e=|-k,k\rangle_e\), and let \(C_e\) be one half of the sum of the shifts \(k\mapsto k\pm1\). At spacing \(a=1/4\), use the massless native Wilson edge matrix \(h_e\), Wilson parameter \(1/2\), \(g=1/4\) and inertia \(I=4\):
\[
 H=\sum_e\left[\frac{k_e^2}{2I}+(1+g u_e C_e)h_e\right],
 \qquad u_e=\operatorname{clip}(0.48x_{e,\mathrm{mid}},-1,1).
\]
The edges belong to one periodic BCC component on a cube of side \(16a\), with the amplitude pattern repeated at the seam. The recorded amplitudes on this grid are multiples of \(1/50\) and can be stored on the original signed amplitude registers. Their sharp sectors commute with the evolution. If those registers are realized as fixed-offset endpoint pairs, their regional entropies add time-independent constants. The computation records only the terms with nonzero entropy derivatives.

A distinguishable, initially empty short-pulse probe measures the spin-averaged onset \(J_e^2=\langle(1+g u_e C_e)^2\rangle\). Each rotor's marginal in our state is diagonal in \(k_e\), so \(J_e=(1+g^2u_e^2/2)^{1/2}\). Moreover **every** \(\partial_t\langle f(C_e)\rangle=0\) initially for bounded polynomials \(f\). All hopping terms commute with \(f(C_e)\), and the expectation of its commutator with the diagonal kinetic energy vanishes. Thus the measured local price Grams have zero first derivative. Any fixed differentiable interpolation gives \(\dot A=\dot V=0\). At finite cutoff the cost of a postselected branch and propagation can differ. This calculation uses the independent-probe rod and makes no identification with a common matter cone.

The central ball has reference proper radius \(2.6a\). The observed shells have proper radial intervals \((1.1a,2.1a)\) and \((3.1a,4.1a)\). In the inherited four-port inverse-amplitude meter each length lies between material length divided by \(\max J_e\) and material length. For example the inverse of the spatial square root of its Gram is \(E^T\mathrm{diag}(J_e)E/4\) for the tetrahedral port matrix \(E\) with \(E^TE=4\mathbf1\). Its eigenvalues obey the same bounds as the \(J_e\). They pass to a smooth bounded interpolation and hence to geodesic lengths. No BCC site moves between these masks over this entire bracket on the initial slice. Differentiating a fixed-proper-volume ball therefore uses the same masks here. \(D\) retains only matter in the central ball. \(X,Y\) retain matter and all rotor endpoints at the stations in the respective shells. Consequently \(\mathcal R_B=\dot E_\epsilon\) for **any** independently calibrated \(\eta_\epsilon\) in this test.

## A physical current across the two shells

Take sites \(x=a(1,1,1)\) in \(X\), \(y=a(2,2,2)\) in \(Y\), and \(z=a(6,0,0)\) outside both detectors and the ball. Write \(|s\rangle\) for one occupied particle with the first Wilson spin component at \(s\). All bonds except \(xy\) start at \(k=0\). The state on that bond and the carrier is
\[
 |\Psi_\pm\rangle=\sqrt{p}|0\rangle|x\rangle
       \ \pm i\sqrt q\,|1\rangle|y\rangle
       +\sqrt r\,|0\rangle|z\rangle,\qquad (p,q,r)=(0.2,0.3,0.5).
\]
This correlated preparation tests the interaction of already distinguishable matter and rotor records. Both signs have the same mean energy \(2.0375\), the same masks and the same initial regional entropy spectra. Each evolves with the full, time-independent Hamiltonian.

The minus sign gives \(\dot p= g u_{xy}\sqrt{pq}/(16a)=0.002755676,\ \dot q=-\dot p,\ \dot r=0\). Here \(u_{xy}=0.18\), and the spin-preserving native Wilson link has real hopping matrix element \(-1/(16a)\). In particular \(\partial_t\langle k_{xy}\rangle=-\dot p\), a genuine torque from the occupied matter. Opposite phases reverse this current. Hopping to other sites and rotor momenta is included in the Hamiltonian tangent. The newly populated probability eigenvalues that start at zero have vanishing entropy derivatives along this two-sided pure-state path.

On this tangent \(S_X=H(p,q,r)\), \(S_Y=h(q)\), \(S_{XY}=h(r)\), \(S_D=S_m=h(p)\), \(S_n=h(q)\) and \(S_{mn}=H(p,q,r)\) give the values and derivatives at the reference. Here \(h,H\) denote binary and three-outcome Shannon entropies; \(m,n\) denote matter alone in the two shells. The entropy equalities need not persist at finite time. The solver separately forms the actual vector \(-iH|\Psi\rangle\) and takes seven partial traces by physical matter position and by *individual rotor endpoints*. A block's reference modular pairing is \(-\mathrm{Tr}_{\rm supp}(\dot\rho\,\log\rho)\). The expectation of \(i[H,K]\) is independent of the extension of the reference logarithm on its null space for this tangent. We also check symmetric entropy differences on the normalized tangent vector at three decreasing steps. Those checks verify the derivative and do not approximate a finite-time evolution.

| Preparation or control | \(\mathcal J_B=\dot S_D+\dot S_Y\) | \(\mathcal L_B=\dot L/2\) | \(\mathcal R_B=\dot E_\epsilon\) | \(\mathcal J_B-\mathcal L_B-\mathcal R_B\) |
|---|---:|---:|---:|---:|
| Minus phase | +0.001485300 | −0.001542120 | −0.000792759 | +0.003820178 |
| Plus phase | −0.001485300 | +0.001542120 | +0.000792759 | −0.003820178 |
| Rotor interaction disabled | 0 | 0 | 0 | 0 |

Rates are nats per unit laboratory time. We calculate the two contributions to \(L\) separately via \(\partial_t I(P:Y)=\dot S_Y+\dot S_{XY}-\dot S_X\) for the pure global system and \(\partial_t I(m:n)=\dot S_m+\dot S_n-\dot S_{mn}\). Their sum yields the stated \(\mathcal L_B\). Independently, the residual equals \(\dot S_D=\dot p\log[(1-p)/p]\). The graph's last term in the gravitational comparison vanishes because every local price has zero derivative. Thus a genuine native recoil can transport matter entropy through the central boundary without producing a compensating geometric response. Nothing in this test constrains equilibrium for the sharp, conformal-vacuum shared-lapse sector.

Run from the workspace root with Python, NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/modular-theory/modular-exchange/recoil/recoil.py
~~~

[Hamiltonian tangent, endpoint traces and checks](recoil.py) · [Raw rates](results.json)
