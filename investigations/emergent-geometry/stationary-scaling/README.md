# Stationary scaling of geometry-bearing information on the BCC lattice

**2 December 2026.** A local Hamiltonian for quantum hopping links can produce the proposed inverse-square information density. The positive example is the acoustic ground state of connected, unpinned link springs in the empty-fermion sector. Direct measurements of the original compact rotors give a different result. Their stationary correlations can extend across several bonds, but the information registered by their relative angles in a weakly coupled filled sea falls much faster. We obtain an exact exclusion for a dilute native sector. The thermodynamic full-minus-matter entropy at finite filling and finite coupling in the original rotor model remains open.

## The statistical question

We measure

\[
F_J(u)=\frac{I(C_A M_A:C_B M_B)-I(M_A:M_B)}{2A_{\rm material}} .
\]

The two regions are separated by \(u\) in material coordinates. \(C\) designates the geometry-carrying registers and \(M\) the matter observables. Data processing makes this excess nonnegative. It contains both controller correlations and cross-region correlations involving matter. It is distinct from the single-region conditional entropy \(S(C|M)\). The statistical reason to study it is that direct spanning Bell pairs contribute their one-end entropy exactly, while a matter-only signal cancels exactly. [Previous derivation and controls](../relationship-density/README.md)

For homogeneous rods \(d\ell=|dx|/J\), the density per unit proper area is \(J^2F_J(J\epsilon)\). Invariance under \(J\) gives \((2+J\partial_J+u\partial_u)F_J=0\), with solution \(F_J(u)=J^{-2}f(u/J)\) for positive \(J,u\) on a domain connected along the characteristics. If the material statistics are gain-independent, this requires \(F(u)=c/u^2\). Slab shape is part of the observable. For an independently variable material thickness \(w\), the equation at fixed proper width adds \(w\partial_w\); using a fixed aspect ratio reduces it to the displayed equation. A scale-invariant distribution of prescribed pair lengths is unnecessary for any of the calculations here.

![Stationary link ground state and angle readout in a filled sea](scaling.png)

*Left.* Ground-state quantum information of the spring-coupled hopping coordinates and the information from directly measuring their positions. *Right.* Separate experiment on compact rotors and a filled Dirac sea. The plotted quantity is the leading weak-coupling coefficient of the relative-angle **measurement**, normalized at width four. It is not a computation of the full quantum excess in that sea.

## Where a collective mode produces the required law

Quantize the four hopping coordinates per BCC station and connect adjacent links with the two independently calibrated neighbor springs of the earlier propagation experiment. With the **original on-link stiffness \(K=10\)**, the ground-state information falls rapidly. With **\(K=0\)**, a common displacement stretches no spring; one collective mode has linear dispersion. The Hamiltonian supplies the correlations at every distance. The oscillator vacuum has nonzero logarithmic negativity between separated slabs, so this example carries quantum entanglement in the registers that set the hopping strength. The matter ports are empty. [Hamiltonian, signed-gain readout and negativity test](elastic/README.md)

| Slab width and gap \(u\), in material lattice steps | \(u^2F(u)\), unpinned ground state |
|---:|---:|
| 4 | 0.00219159 |
| 8 | 0.00225071 |
| 16 | 0.00226520 |
| 32 | 0.00226877 |

The effective inverse power on the last doubling is **1.9977**. Independently calibrating the short-pulse rod at \(J=0.8,1,1.2\) and holding the proper slab widths and gap at 20 gives a maximum difference of **0.076%** from unit gain. Quadrupling the longitudinal period and increasing transverse integration accuracy leaves that relative comparison stable within \(10^{-6}\) in the ratios. The common displacement preserves material entropy, so the rod collapse and inverse-square scaling express the same physics in different variables. The absolute number depends on resolution and shape. [Raw entropy and gain comparisons](elastic/results.json)

There is a specific obstacle to promoting this example to a half-filled theory. In the earlier linear-link Hamiltonian, shifting every unpinned hopping coordinate by \(b\) changes the energy of a normalized trial state containing the filled sea by \(bE_{\rm sea}(1)\), with \(E_{\rm sea}(1)<0\). Its kinetic and neighbor-spring energies are unchanged. The energy is unbounded below in that sector. A boundary condition can select the mean of the empty-sector acoustic state; a boundary alone does not stabilize the thermodynamic filled linear model. The original compact-rotor coupling is bounded, so this variational instability does not apply to it. [Stability proof and independent Bloch calculation](elastic/README.md#why-simply-unpinning-the-filled-model-fails)

## What the native rotor interaction supplies

**Stationary correlations on a connected three-dimensional cell.** A BCC primitive cell with eight stations and thirteen native Wilson bonds includes several noncoplanar loops. At inertia 4 and coupling \(1/4\), its one-fermion sector ground-state doublet gives half the full-minus-matter information of **0.003982 nats** across the two outermost station planes. Turning off the gain amplitude gives zero to roundoff. Every measured region and every partial trace uses the endpoint rotors and physical fermion occupations. The same finite cluster has different gains on different bonds and cannot supply a homogeneous planar exponent. [Finite-cell spectra, traces and controls](native/README.md)

**Full subtraction in a half-filled native ground state.** We also diagonalized the massless Wilson Hamiltonian with eight fermions in sixteen orbitals on a four-station star with three linearly independent BCC links. On two distinct outer stations, the full mutual information is 0.7624587970 nats and the matter-only value is 0.7622871475 at conserved amplitude 0.10. Their half-difference is **\(8.58247\times10^{-5}\) nats**. At amplitude 0.05 it is **\(2.20050\times10^{-5}\) nats**, and it vanishes at zero amplitude. The three links have identical short-pulse gains within each run. The two nonzero amplitudes give gains 1.00322041 and 1.00081407. Increasing the total rotor excitation cutoff from two to three changes the two excess values by \(4.03\times10^{-8}\) and \(6.21\times10^{-10}\) nats, respectively. This provides a stationary joint-state signal at finite filling. The finite star offers only one distance between outer stations and cannot establish a planar density. [Fock-space calculation](native/half_filled.py) · [Ground-state results](native/half_filled.json)

At amplitude 0.05, a further check bounds the effect of **removing the rotor cutoff altogether**. Read only the binary flag of zero versus nonzero rotor momentum on each outer station and retain all its matter modes. The resulting excess lower-bounds the full result by data processing. A variational residual and a lower bound on the energy gap control the trace distance to the true sector ground state. Applying entropy continuity to the finite flag-and-matter outputs leaves a conservative lower bound of **\(1.0\times10^{-5}\) nats** at that separation. The bound uses ordinary floating-point evaluations and analytic error inequalities. It establishes more than a positive value at a particular truncation. [Ground-state error calculation](native/half_filled.json)

**A sector that can be excluded analytically.** In the native Hamiltonian, each excited rotor momentum has a kinetic cost, and a fixed number \(N_f\) of fermions can lower the energy by only \(O(N_f)\). A Gibbs variational bound on the endpoint entropies then bounds the total ground-state excess by \(O(N_f\log[1+N_{\rm ends}/N_f]+N_f)\). At fixed particle number this grows more slowly than a planar area, irrespective of the separation. A separate relative-entropy argument proves the same vanishing density at fixed positive temperature for separated slabs. Under translation invariance the exclusion extends to vanishing particle density for fixed-thickness slabs. These statements concern the specified conserved rotor sectors without preloaded long-range records; they do not exclude a finite-density collective phase. [Bounds and hypotheses](native/README.md)

**Bulk test at half filling.** For the periodic three-dimensional Wilson sea coupled to bounded rotors, use the original conserved amplitude label to vary the effective coupling \(t\) while leaving the law fixed. Retain complete bonds in both slabs and read all four orientations. The coefficient \(K_{\rm angle}\) in the classical half mutual information per material area, \(t^4 K_{\rm angle}+O(t^6)\), is determined by the native bond-energy correlators and the free rotor gap. In a box of side 160, the two-interface measurement with thick slabs gives \(K_{\rm angle}=3.71\times10^{-10},\ 2.23\times10^{-13},\ 1.55\times10^{-17}\) at gaps 4, 8, 16, respectively. The \(u^2\)-weighted result falls by about a factor of 415 on the first doubling. This excludes an inverse-square interpretation of the measured leading signal on those scales. It does not exclude such a term in the complete joint entropy or at stronger coupling. An additional mass in the fermion Hamiltonian suppresses the signal further. [Perturbative derivation, direct spectral tests and volume checks](bulk/README.md)

The full-minus-matter observable has a useful experimental ordering. A local readout on \(C_A,C_B\) that retains \(M_A,M_B\) gives a lower bound after the *same* matter subtraction, by data processing. Dropping matter from both outputs and computing the classical information of the gains alone gives no such general bound on the excess. This distinction is relevant to comparing the finite star with the extended filled-sea experiment.

## Independent positive control

Replacing the rotors with a critical geometry-carrying Wilson field gives a second stationary construction. Its measured flavor density affects the probe hopping. A fixed on-site interaction with matter records is unitarily reducible, so its complete subtraction can be calculated, even though the regional matter and geometry are correlated. Across gains 0.9, 1 and 1.1, the proper densities at separation 40 agree to 0.053%; adding a fixed material mass destroys the long-distance plateau. This tests the criterion on a different microscopic realization with a selected critical Hamiltonian and constrained flavor populations. It is independent of the acoustic calculation and is not evidence of spontaneous rotor criticality. [Control Hamiltonian, matter trace and massive comparison](control/README.md)

## Physical conclusion and reproducibility

A collective low-energy field can generate the required information hierarchy in the physical variables that control a rod. Within the empty-sector harmonic Hamiltonians, uniform-displacement symmetry protects the acoustic branch for every positive neighbor stiffness at \(K=0\). Stability under general interactions with occupied matter is a different physical requirement. The remaining native question concerns the **full separated-region density of a stable, finite-density interacting state** over a range of material gains and separations. A matter-subtracted entropy measured across a curved cut at fixed proper volume would still be required to identify a gravitational coefficient. Stationarity of the density matrix in these experiments does not establish extremality of the complete entropy under the simultaneous matter and geometry variations of entanglement equilibrium.

The original scaling criterion and transient two- and three-link results are in the [operational-density report](../relationship-density/README.md). The named [WP3C report](../../../research-history/experiments/reports/WP3C_quantum_thermodynamic_consistency.md) concerns earlier thermodynamic and modular benchmarks. The previously missing supplements are available here as [native-access calculations](../relationship-density/native/README.md) and [two-receiver calculations](../relationship-density/readout/README.md).

The method reports above identify the inputs and commands for each run. From the workspace root, the oscillator calculations can be repeated with NumPy, SciPy and threadpoolctl. Matplotlib is used for the figure. The larger native ground-state and filled-sea runs require more memory and time. All reported entropies use natural logarithms.

~~~powershell
python -B investigations/emergent-geometry/stationary-scaling/elastic/slabs.py
python -B investigations/emergent-geometry/stationary-scaling/elastic/stability.py
python -B investigations/emergent-geometry/stationary-scaling/plot.py
python -B investigations/emergent-geometry/stationary-scaling/verify.py
~~~
