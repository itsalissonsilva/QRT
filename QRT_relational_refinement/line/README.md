# A propagating test of relational refinement

A massive wave can propagate while a redistribution of local travel time is unobservable. A transmission line realizes this statement when capacitance and inductance change together, endpoints retain their total delay, and instruments locate their sources and receivers by travel time. The test below uses the coupled ground state and independently propagates a pulse on the same circuit.

## Continuum identity

Let \(\Phi(x)\) be the node flux and \(Q_x(x)\) the conjugate charge per unit material length. Use a grounded line, capacitance \(c(x)>0\), inductance \(l(x)>0\), and a local shunt with inverse inductance density \(c(x)[m^2+\lambda g(s)]\). Canonical quantization of lossless circuits supplies the flux and charge variables. [Yurke and Denker, *Quantum network theory*](https://doi.org/10.1103/PhysRevA.29.1419)

\[
H=\tfrac12\int dx\left[\frac{Q_x^2}{c}+\frac{(\partial_x\Phi)^2}{l}+
                      c(m^2+\lambda g)\Phi^2\right].
\]

Write \(a=\sqrt{lc}\), \(s(x)=\int_0^x a\,dx\), \(Z=\sqrt{l/c}\), and \(\pi_s=Q_x/a\). The identity \(\int dx\,Q_x\,\delta\Phi=\int ds\,\pi_s\,\delta\Phi\) preserves the canonical commutator. The transformed Hamiltonian is

\[
H=\tfrac12\int_0^S ds\left[Z\pi_s^2+
      Z^{-1}\left((\partial_s\Phi)^2+[m^2+\lambda g(s)]\Phi^2\right)\right].
\]

At fixed \(S,Z(s),m\), boundary conditions and source profile, the function \(a(x)\) disappears. The generating functional for sources specified in \(s\), quantum evolution, and every normalized replica of a receiver algebra specified in \(s\) inherit this equality with a common regulator. In particular the derivative of \(\log\operatorname{Tr}\rho_{AB}^n-\log\operatorname{Tr}\rho_B^n\) with respect to a delay redistribution vanishes for every \(n\). Its negative \(n\)-derivative at 1 gives \(S(A|B)\). For constant \(Z\), \(\lambda=0\), disturbances solve the massive Klein–Gordon equation in \(s,t\), with front velocity 1 and packet velocity \(k/\sqrt{k^2+m^2}\). Gaussian packets used here probe the group transit time. Finite lattices introduce dispersion.

## Measurement

We take \(S=20,\ m=0.30\) and compare \(a=1\) with \(a(x)=1+0.46\sin(2\pi x/20)\). The circuit has edge inductances \(\int_e Z\,ds\) and nodal capacitances \(\int_{\rm dual}ds/Z\). The endpoints are grounded. Across the two profiles a uniform grid in \(s\) assigns identical circuit elements to different material coordinates. This first comparison tests exact transport of the cutoff. In a second comparison the warped line has uniform steps in \(x\), genuinely unequal delays and different oscillator matrices. At 640 intervals its delay steps span 0.01688 to 0.04562, versus 0.03125 for the uniform delay grid.

Two compact receiver profiles \(f_i\propto[1-((s-s_i)/1.17)^2]^3_+\) are centered at 8.7 and 11.2. Disjoint supports and normalization give canonical pairs \(X_i=\int f_i\Phi\,ds,\ P_i=\int f_i\pi_s\,ds\). We trace the Gaussian ground state to these two modes. A material receiver uses the same profiles in \(x\) with \(dx,Q_x\) in place of \(ds,\pi_s\). In the warped line its first center moves from \(s=8.7\) to \(s=11.508\). The smooth physical pinning source is \(g(s)=\exp[-(s-9)^2/2]\). Quoted source slopes are central differences at \(\lambda=\pm0.001\). Entropies are in nats. The replica column is \(\operatorname{Tr}\rho_{AB}^2/\operatorname{Tr}\rho_B^2\).

| Circuit and receiver, 640 intervals | \(S(A|B)\) | \(I(A:B)\) | Source slope of \(S(A|B)\) | Replica ratio |
|---|---:|---:|---:|---:|
| Straight, unit impedance, proper grid and receivers | 0.369404 | 0.060277 | −0.377263 | 0.804745 |
| Warped, unit impedance, proper grid and receivers | 0.369404 | 0.060277 | −0.377263 | 0.804745 |
| Warped, unit impedance, material grid and proper receivers | 0.369294 | 0.060278 | −0.377238 | 0.804808 |
| Warped, unit impedance, proper grid and material receivers | 0.337292 | 0.058631 | −0.214267 | 0.824253 |
| Warped, impedance step from 1 to 1.8, proper grid and receivers | 0.409205 | 0.056266 | −0.479412 | 0.781347 |

For the genuinely different circuits the absolute difference in \(S(A|B)\) for transported receivers is \(0.0017725,\ 0.0004405,\ 0.0001101\) at 160, 320 and 640 intervals. The corresponding differences in its source slope are \(0.0004158,\ 0.0001006,\ 0.0000251\).

A right-moving packet with carrier \(k=6\), envelope width 0.80 and launch center 3.65 crosses receivers at \(s=6.5,12.2\). The unperturbed continuum carrier predicts a delay of 5.70712. Measured envelope-maximum delays at 160, 320 and 640 intervals are 6.1405, 5.8138 and 5.7346 on the proper grid, and 6.5017, 5.9031 and 5.7559 on the warped material grid. The 80-interval packet is under-resolved and omitted. The impedance step at \(s=10\) changes the fine-grid output/input amplitude ratio from 0.99556 to 1.28001. Dividing by the unit-impedance ratio gives 1.28571, consistent with the interface transmission \(2Z_2/(Z_1+Z_2)\) from continuity of flux and \(Z^{-1}\partial_s\Phi\). The interface leaves each homogeneous side's limiting speed unchanged.

## Vacuum contact and scope

The code retains the entire zero-point sum \(E_0=\tfrac12\sum_j\omega_j\). At 640 intervals the transported regulators give 13022.94 on both profiles. The material regulator gives 14668.65. At 160, 320 and 640 intervals the ordinary source slope \(\partial_\lambda E_0\) on the proper grid rises from 1.069 to 1.207 to 1.346, consistent with the coincident field variance of a massive scalar in one spatial dimension. The material-grid values are 1.005, 1.143 and 1.281. These are raw regulated measurements. Smeared receiver observables converge across these grids even though absolute vacuum energy is regulator dependent. The exact equivalence applies to transported physical cutoffs, or in the continuum to observables for which that limit exists.

The delay redistribution is externally prescribed. A source tied to a material mark or a change in \(Z(s)\) is independently detectable. This controlled example supplies a propagating realization of the statistical invariance within one dimension. Spatial curvature, a surface entropy coefficient and backreaction require other degrees of freedom.

Run *line.py* from this directory with Python, NumPy and SciPy to execute the checks. Add *--write* to regenerate *line.json*, which contains all four resolutions and the three receiver observables and their measured source slopes.
