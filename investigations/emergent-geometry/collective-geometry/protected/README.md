# A shift-protected displacement field with a filled mobile band

An occupied Wilson sea on a connected three-dimensional BCC lattice can coexist with a stable gapless displacement field that controls a flavor-resolved measurement of an actual hopping link. For two slabs whose width equals their separation \(u\), the ground state's full-minus-matter information per material area is bounded above and below by functions of order \(u^{-2}\). The calculation gives bounds on the slab coefficient. A separate two-station calculation performs the complete subtraction directly. In this construction the coupling is exactly removable by a local change of joint matter–displacement variables. That fact protects the branch at every dressing strength and also explains why the inferred rods need not govern matter propagation.

## Microscopic Hamiltonian and fixed strain

At every BCC station place a real displacement \(q_x\), canonical momentum \(p_x\), and two four-component Wilson fermions \(f_{x,+},f_{x,-}\). Both flavors fill their entire negative-energy band. The matter ground state has four particles per station on average, with propagating particles and holes. Use the same massless BCC Wilson symbol as in the earlier occupied-vacuum calculation, in units where its IR speed is one. Define \(D_x=n_{x,+}-n_{x,-}\), \(M=1,\ \kappa=1/4,\ \gamma=1/2\), and count each native nearest-neighbor edge once. The physical Hamiltonian is

\[
H=U(H_q+H_W)U^\dagger,\qquad
U=\prod_x\exp(i\gamma q_xD_x),\qquad
H_q=\sum_x\frac{p_x^2}{2M}+\frac{\kappa}{2}\sum_{\langle x,y\rangle}(q_y-q_x)^2 .
\]

Thus the physical kinetic energy is \((p_x-\gamma D_x)^2/(2M)\). The forward hopping acquires the **unitary flavor matrix** \(\exp[i\gamma(q_x-q_y)\tau_z]\). The Hermitian conjugate is used on the reverse link. The onsite Wilson terms are unchanged. The positive square, flavor rotations, and density terms are fixed together by the microscopic law. Eliminating individual terms changes the model. It differs from the earlier native rotor with a linear modulation of hopping magnitude. [Earlier microscopic Hamiltonians](../../stationary-scaling/README.md)

The energy of the filled sea is bounded below in every finite box and its bulk energy per site is finite. The Hamiltonian has an exact bulk symmetry \(q_x\mapsto q_x+b\). A uniform displacement cannot lower the band energy. Its acoustic frequency is
\[
 \omega(\mathbf k)=\sqrt{8\kappa(1-\cos k_x\cos k_y\cos k_z)/M}
       \sim 2\sqrt{\kappa/M}\,|\mathbf k|.
\]
This spectrum is exactly preserved in the occupied, dressed ground state. A mass term for a single displacement is forbidden by continuous shift symmetry. The additional unitary equivalence establishes the full dispersion for the displayed interactions and leaves the stiffness positive. Shift symmetry alone would allow renormalization of stiffness, different velocities, derivative interactions and other collective phases. It does not prove criticality for arbitrary shift-invariant matter couplings. The equality of the two bare limiting speeds is an independent choice here.

Select \(q_x=s x_1+\phi_x\) with a fixed uniform strain in the [100] direction. Displacements are measured in fixed microscopic units. Every native bond has \(|d_1|=1\). The bulk harmonic fluctuation state is the same for each strain. Boundary displacement or a fixed strain sector supplies \(s\). A free boundary chooses zero strain in equilibrium. The global displacement mode of a finite periodic unpinned noncompact field has no normalized vacuum. Selecting the mean at the boundary, or taking the symmetry-broken thermodynamic state, deals with this mode. For the numerical bulk integrals we use antiperiodic fluctuations in the longitudinal direction and vary its period. The regulator is independent of the chosen strain. One must match the boundary transformations of the two fields when implementing \(U\) on a finite specimen.

## What reads the gain?

Prepare a flavor-even short-pulse test port and retain the same outgoing flavor. Empty distinguishable test rails with the same hopping allow this matrix measurement without Pauli blocking from the occupied background. The leading transmitted probability divided by the known bare edge matrix factor reads
\[
G(s)^2=\langle\cos^2[\gamma(q_y-q_x)]\rangle
       =\frac{1+e^{-2\gamma^2 v}\cos(2\gamma s)}2,\qquad
v=\langle(\phi_y-\phi_x)^2\rangle .
\]

The orthogonal flavor carries the remaining probability. Summing both outcomes gives unit gain independent of the strain. At \(s=0,\pi/4,\pi/2\), \(v=0.69366897\) and the flavor-resolved gains are 0.923830, 0.865988 and 0.707107. The amplitude is blind to a common shift but sensitive to the critical field's *gradient*. Signed-gradient covariances are obtained from the BCC oscillator vacuum. For equally oriented links separated by \(r=8,16,32\) along [100], they are \(-4.5913\times10^{-5},-3.0290\times10^{-6},-1.9223\times10^{-7}\). This is consistent with two differences of a \(1/r^2\) displacement correlation. At \(\sin(2\gamma s)\ne0\) the intensity covariance has a term linear in this gradient covariance. At zero strain the first nonzero term is quadratic. All intensities and their correlation use the same fixed coupling \(\gamma\). They do not measure the full link information. In particular, phase folding and restriction to flavor-even intensity entail a further coarse-graining. [Calculated gain, variance and correlation data](results.json)

## Exact inequalities in the occupied ground state

Denote the displacement algebra by \(C\) and the fermions by \(M\). Let \(I_0^q,I_0^f\) be the respective mutual informations between any two separated regions in the undressed ground state, including **both** filled flavors in \(I_0^f\). Onsite unitaries preserve the mutual information of the complete regions, so \(I_\mathrm{full}=I_0^q+I_0^f\). Measuring the displacements in both regions in the undressed Gaussian vacuum gives a classical mutual information \(I_\mathrm{pos}\).

After tracing out all displacements, the actual physical matter state on the two regions has the form
\[
\rho'_{M_AM_B}=\int dx_A dx_B\,p(x_A,x_B)
       (V_{x_A}\otimes V_{x_B})\rho^0_{M_AM_B}(V_{x_A}\otimes V_{x_B})^\dagger .
\]
Here \(V\) rotates the local fermions by their measured displacement. Thus it can be prepared by local channels starting from the original matter and the two classical position records. Their initial mutual informations add, and data processing gives \(I'_{M}\le I_0^f+I_\mathrm{pos}\). Positivity of \(I'_M\) gives the other bound. With \(F=(I_\mathrm{full}-I'_M)/(2A_\mathrm{mat})\),
\[
\frac{I_0^q-I_\mathrm{pos}}{2A_\mathrm{mat}}\le F(u)\le
 \frac{I_0^q+I_0^f}{2A_\mathrm{mat}} .
\]
The lower bound is on the joint information remaining after matter subtraction. It does not require an independent rotor pair decomposition or a detector that can resolve every momentum. The physical \(p\) marginal itself is modified by the dressing.

The continuum lower coefficient is strictly positive for the massless 3D scalar and self-similar separated slabs. One way to see this is to keep the momentum information in each nonzero transverse Fourier mode. For its restricted undressed Gaussian covariance \(V=X\oplus P\), entropy has the representation
\[
 S(V)=n+\tfrac12\int_{-1/2}^{1/2}\log\det(V+i t\Omega)\,dt .
\]
It follows by reducing to each symplectic eigenvalue and integrating \(\log(\nu^2-t^2)\). The log-determinant mutual information for each positive matrix \(V+i t\Omega\) obeys the ordinary Gaussian chain rule (one half of the complex Gaussian convention). At each \(t\), dropping momentum leaves exactly the position mutual information. The conditional momentum covariance given both position sets is \(P-t^2X^{-1}\). The uncertainty principle implies \(X^{-1}\le4P\). For any two momentum smearings supported in opposite slabs, write \(c\) for their absolute normalized correlation under \(P\). Cauchy–Schwarz then bounds their normalized conditional correlation from below by \((c-4t^2)_+\), wherever this is positive. The joint excess over position information also includes nonnegative mixed conditional terms. Inserting \(-\log(1-r^2)\ge r^2\) and integrating over \(|t|<\sqrt c/2\) gives
\[
 \tfrac12(I_0^q-I_\mathrm{pos})\ \ge\ \tfrac{2}{15}c^{5/2}
\]
per real transverse oscillator channel. This lower estimate is conservative. [Gaussian log-determinant inequalities](https://arxiv.org/abs/1703.06149)

Choose the same positive smooth momentum window in each slab at every scale. For \(\lambda=u|\mathbf k_\parallel|\) in a compact interval above zero, the normalized correlations have a nonzero continuum limit. The longitudinal off-diagonal kernel of \(\sqrt{k_x^2+\lambda^2}\) at separation \(d>0\) is \(-\lambda K_1(\lambda d)/(\pi d)\). Its convolution with the two positive, disjoint windows has one sign and is nonzero. The smeared local variances are finite. Integrating any such transverse interval gives a positive constant times \(u^{-2}\). The scalar and free Dirac mutual informations on the right have finite \(u^2 I/A\) in the separated continuum slab geometry by transverse reduction. Their UV surface divergences cancel. These lower and upper estimates give inverse-square **order** in the long-distance scaling regime. They allow a nonconverged coefficient or bounded dependence on scale in the true joint ground-state subtraction. The exact PDE or an absolute coefficient for that ground state would require a sharper result. [Dimensional reduction for separated free-field entropy](https://arxiv.org/abs/0905.2562)

| Material slab width and gap \(u\) | Lower bound on \(u^2F\) | Upper bound on \(u^2F\) | Smeared-witness lower estimate |
|---:|---:|---:|---:|
| 4 | 0.00122847 | 0.0185429 | \(1.460\times10^{-7}\) |
| 8 | 0.00113041 | 0.0145598 | \(1.302\times10^{-7}\) |
| 16 | 0.00106050 | 0.0148509 | \(1.264\times10^{-7}\) |
| 32 | 0.00102111 | 0.0149842 | \(1.254\times10^{-7}\) |
| 48 | 0.00100740 | 0.0150095 | \(1.252\times10^{-7}\) |

The scalar calculation uses the entire surface Brillouin zone and the equal-time \(X=1/(2M\omega),P=M\omega/2\) symbols. The positive lower column subtracts the classical position mutual information calculated from log determinants. At gap 16, doubling the longitudinal period from \(96u\) and increasing quadrature changes that lower scaled bound from 0.00106050 to 0.00106064. These quantities are ordinary double-precision evaluations of analytic inequalities. The fermion upper contribution was calculated by restricting the two occupied Wilson projectors, using the previous independently tested solver. Physically varying the mean strain only displaces the \(q\) state and rotates the fermions by deterministic local phases, so every material regional entropy in this experiment is exactly strain-independent. The equal-width/gap shape is held fixed. [Solver](run.py) · [Full data](results.json)

## Direct subtraction on two entire stations

For isolated stations separated along [100] the two-site Wilson covariance has four independent equivalent orbital blocks, from two spins and two flavors. Each block has two orbitals on each station. We form the Gaussian density matrix in each fixed-number sector by taking the corresponding minors of \(C(1-C)^{-1}\) and multiplying by \(\det(1-C)\). The tensor product includes all sixteen physical fermion modes. Conservation of total flavor charge reduces the displacement trace to multiplication of each entry \(i,j\) by
\[
  \exp[-\tfrac12\gamma^2\,{\rm Var}(q_A-q_B)(D_{A,i}-D_{A,j})^2].
\]
A nonzero winding also supplies a deterministic onsite unitary, which preserves every entropy. Diagonalizing the physical matter matrix *after* this trace accounts for its non-Gaussian statistics. The complete-region information was obtained independently by the exact on-site unitary identity and the one-mode-per-site acoustic covariance.

| Station separation | Complete mutual information (nats) | Physical matter mutual information | Half-difference |
|---:|---:|---:|---:|
| 2 | 0.05883033 | 0.04142753 | 0.00870140 |
| 4 | 0.002241325 | 0.001071555 | 0.000584885 |
| 8 | 0.0000773950 | 0.00000504923 | 0.0000361729 |

Increasing the three-dimensional Brillouin-zone quadrature at separation four changes the half-difference by \(1.9\times10^{-10}\) nats. Removing the dressing reproduces the original free matter entropy to \(5\times10^{-15}\) nats. These are point-region measurements with fixed apertures. They do not determine the coefficient for the self-similar slab geometry. [Occupation-space calculation](two_sites.py) · [Two-site results](two_sites.json)

## An exactly subtractable stationary comparison

The same Hamiltonian admits \(U(|\Omega_q\rangle\langle\Omega_q|\otimes\mathbf1_f/2^{n_f})U^\dagger\), with one half of the fermionic modes occupied on average and finite density. This is a generalized stationary preparation, with the acoustic field cold and matter tracial. The physical matter marginal is exactly tracial under every conditional phase rotation, hence \(F=I_0^q/(2A_\mathrm{mat})\) at every separation. It isolates what the matter trace does and permits a direct proper-gain comparison at three strains. It is a different state from the zero-temperature, half-filled mobile sea. Equilibrium of both sectors at a common finite temperature need not reproduce these zero-temperature scaling functions.

Normalize the even-flavor rod to its reading at \(s=\pi/2\) and select gains 0.8, 1 and 1.2 from the intensity equation before looking at any entropy. For the tracial-matter comparison at proper separation 20, the resulting proper densities are \(5.67027,5.67457,5.67690\) in units of \(10^{-6}\) nats per proper area. The worst difference is 0.076% from the reference. This verifies the flat-slab scaling of the comparison state using the specified rod. The inclusive port assigns another length. [Ground bounds and comparison-state data](results.json)

## Reproduction

From the workspace root run the scripts below with NumPy, SciPy and threadpoolctl. The first script imports the prior BCC free-fermion slab solver. The second uses a direct occupation-space density matrix on two entire physical stations, integrating out correlated displacement phases before taking any entropy. The station result tests the nonlinear matter marginal at finite separation and adds no inference about the planar coefficient.

~~~powershell
python -B investigations/emergent-geometry/collective-geometry/protected/run.py
python -B investigations/emergent-geometry/collective-geometry/protected/two_sites.py
~~~
