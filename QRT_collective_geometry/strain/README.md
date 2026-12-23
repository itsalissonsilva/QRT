# A shift symmetry with strain-dependent hopping magnitude

Can an occupied sea coexist with a protected acoustic mode when the physical hopping magnitude changes? A shift symmetry gives an exact answer for uniform displacements. The response to nonuniform strain requires a calculation.

On one connected three-dimensional BCC component equip each station with \(Q_x\in\mathbb R^3\) and conjugate momentum \(P_x\). Use the four distinct bond directions \(d=(1,\pm1,\pm1)\). Write \(h_{x,d}\) for the inherited Wilson edge operator, including its allocated onsite Wilson term. With one half-filled four-component Wilson species, set
\[
 H=\sum_x\frac{|P_x|^2}{2M}
 +\sum_{x,d}\left\{\frac{\kappa}{2}|Q_{x+d}-Q_x|^2+
 [1+\gamma\sin e_{x,d}]\,h_{x,d}\right\},\qquad
 e_{x,d}=\frac{d\cdot(Q_{x+d}-Q_x)}{3}.
\]
The numerical experiment fixes \(M=1,\ \kappa=\gamma=1/4\). The hopping multiplier lies in \([0.75,1.25]\), so the fermionic energy admits a lower bound proportional to minus the number of stations. The acoustic uniform mode requires the usual mean fixing or a boundary condition. Global physical displacements \(Q_x\mapsto Q_x+C\) leave every term invariant even at finite fermion density. This forbids a potential for a uniform displacement. At uniform strain \(Q_x=sx\), the bandwidth changes, which can be read by spectroscopy.

## Response of the occupied sea

At fixed classical affine strain the exact filled-sea energy per edge plus the elastic term is \(3\kappa s^2/2+e_h(1+\gamma\sin s)\), with \(e_h=-0.39426\) on the finer momentum grid. Its minimum on the uniform hydrostatic branch is \(s=0.1303046\). This is a clamped-coordinate calculation. The full quantum strain equilibrium can receive zero-point and nonadiabatic corrections.

We differentiated the static filled-band energy for a displacement wave, including the change of each edge to second order and the interband response to its first-order change. Dividing the eigenvalues of this force matrix by the bare inertia gives squared frequencies in the adiabatic harmonic approximation. The matrix at zero momentum vanishes exactly. On a separate period-four torus, direct many-orbital diagonalization and a finite difference reproduce the longitudinal and transverse second derivatives to \(6\times10^{-10}\) in the displayed units.

| Uniform strain | Two transverse speed estimates along [100] | Longitudinal speed estimate | Clamped Dirac speed |
|---:|---:|---:|---:|
| 0 | 0.99661 | 0.99994 | 1.00000 |
| 0.13030 | 0.99962 | 1.00278 | 1.03248 |
| 0.35000 | 1.00474 | 1.00742 | 1.08572 |

Here \(|q|=0.0375\) and the fermion quadrature uses 48 nodes along the extended Brillouin direction. Data include two grid sizes, three momenta, and both [100] and [111] directions. These values describe the tested small-momentum harmonic modes. They do not establish positivity at every wave vector or determine an interacting real-time phonon pole. The symmetry protects the zero mode while allowing distinct elastic and matter speeds. The quantum matter-subtracted information, common modular flow and curved entropy response of this magnitude-coupled system remain open.

Run from this directory with Python, NumPy, SciPy and threadpoolctl.

~~~powershell
python -B occupied.py
~~~

[Static Hessian and independent finite difference](occupied.py) · [Parameter scans](results.json)
