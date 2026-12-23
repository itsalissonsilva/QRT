# An exterior coupling changes the continuum vacuum inside a flat ball

There is a continuum check on why intrinsic ball geometry cannot generally determine the regional vacuum state. It uses an infinite-volume, flat reference of the same massless Dirac scaling theory. The finite periodic exterior experiment starts from the curved specimen and has its own quantitative response. [Microscopic comparison](../vacuum_and_susceptibility.md)

Let the uniform reference hopping be \(J_0>0\) and let \(D_0\) have unit speed. In the counting-measure representation the one-particle Hamiltonian is \(\{J,D_0\}/2\). Varying \(J\) couples to the symmetrized kinetic-energy density \(\varepsilon_D\) in \(H_0=J_0\int\varepsilon_D\,d^3x\). For the free massless Dirac field this is the energy density of the symmetric stress tensor at separated insertions. Pick a nonnegative smooth perturbation \(f\) of compact support separated from the ball by a positive collar, and put \(J=J_0+b f\). The local rod tensor and local Hamiltonian inside the ball stay fixed for sufficiently small \(b\).

Ground-state perturbation theory gives the first variation of an interior energy reading as minus the integral of its connected Euclidean covariance with the perturbing Hamiltonian over Euclidean time. At a point chosen as the spatial origin, put \(r=|z|\) and \(u=J_0\tau\). In four spacetime dimensions the separated energy-density covariance in unit-speed coordinates is

\[
 C_T\frac{[1-2u^2/(r^2+u^2)]^2-1/4}{(r^2+u^2)^4}.
\]

This is the \(00,00\) component of the conformal stress-tensor two-point function. Both energy insertions receive the same Euclidean continuation sign. Contact terms cannot contribute across the collar. For one four-component massless Dirac species the usual stress normalization gives \(C_T=2/\pi^4\). [Osborn and Petkou, Eqs. 2.23 and 5.6](https://arxiv.org/pdf/hep-th/9307010)

The time integral of the fraction in this expression is \(\pi/(8r^7)\) in \(u\) units. For example, with \(I_n=\int_{-\infty}^{\infty}(1+t^2)^{-n}dt\), its dimensionless coefficient is \(3I_4/4-4I_5+4I_6\). Consequently

\[
 \left.\partial_b\langle\varepsilon_D(0)\rangle\right|_{0}
 =-\frac{\pi C_T}{8J_0}\int\frac{f(z)}{|z|^7}\,d^3z .
\]

The result is strictly negative for any nonzero nonnegative exterior source. Smearing the interior observable with a nonnegative smooth function preserves the sign and gives a measurement supported strictly inside the ball. The same integral has a well-defined limit for a bounded transverse slab with a collar, where it reduces to \(-\pi^2 C_T/(20J_0)\int f(x)|x|^{-5}dx\).

Thus two ground-state preparations can be distinguished inside a ball with identical intrinsic geometry. In a common faithful finite regulator, different normalized regional states have different modular Hamiltonians even after allowing for an additive scalar. The continuum argument identifies the state dependence independently of digital boundary effects. A local modular operator with coefficients depending on the exterior could also change. The spatial range of the continuum operator requires additional information.
