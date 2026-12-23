# Equal-energy sources and material controls

Two source species deposit exactly the same excess energy density at every site and induce curvatures of opposite signs. A third species deposits the same total energy and leaves every rod and clock at its reference reading. The geometric readouts respond to the displacement driven by the signed impurity coupling \(g_s X_i n_{is}\). The energy spent on the impurity does not specify that displacement.

## Energy and geometric measurements

All comparisons use a \(24^3\) torus, \(a=1\), occupancy probability \(0.2\), the registered \(\nu=1/4\) and one rest-energy calibration per species or modified Hamiltonian before evaluating its response. Let \(D\) be the static stiffness matrix. A particle pinned at the origin adds energy \(E_s-g_s^2(D^{-1})_{00}/2\) after relaxation. We choose its constant rest offset so the mixture adds **0.298611374343684** in every case. The offset alters the energy ledger and leaves all material forces unchanged. Each source has its own uniform positional reference at the same energy. All continuum comparisons use that source's independently computed signed excess density together with the original \(G_{\rm cut}=0.357818124829\).

At the density maximum, the frozen principal prediction is \(R=0.03907321\), \(\Phi=-0.02888931\). The last two columns are whole-field native norms divided by the corresponding whole-field continuum norms. A ratio of one is the absolute normalization predicted by the trial coupling. The numerical record also gives maximum absolute fields, unscaled norms, source energies, fractional errors, the spatial readout \(\Psi\) and profile cosines. [Numerical record](../results/source_controls.json)

| Source or intervention | \(10^4 R\) at density peak | \(10^5\Phi_R\) at density peak | Curvature norm ratio | Clock norm ratio |
|---|---:|---:|---:|---:|
| Principal, \(g=+0.18\) | 1.22840 | −4.79800 | 0.002214 | 0.000802 |
| Opposite species, \(g=-0.18\) | −1.22851 | +4.79800 | 0.002214 | 0.000802 |
| Neutral species, \(g=0\) | 0 | 0 | 0 | 0 |
| Changed widths, same energy | 0.75584 | −3.48747 | 0.001926 | 0.000728 |
| Rotated by \(45^\circ\) | 1.22907 | −4.79758 | 0.002215 | 0.000802 |
| Half coupling, \(g=0.09\) | 0.61446 | −2.39989 | 0.001107 | 0.000401 |
| Double onsite stiffness \(K\) | 0.70067 | −2.64034 | 0.001233 | 0.000428 |
| Half inertia \(M\) | 1.14861 | −4.48634 | 0.002070 | 0.000750 |
| Double inertia \(M\) | 1.28814 | −5.03136 | 0.002322 | 0.000841 |
| Double the oscillator Hamiltonian | 0.61446 | −2.39989 | 0.001107 | 0.000401 |
| Two-attempt service | 0.95810 | −4.79800 | 0.001783 | 0.000802 |

## Species and the stress-energy question

The positive and negative impurities have the same rest energy and conditional energy profile, including the energy on every elastic bond. Under the simultaneous exchange \(g\to-g,\ X\to-X,\ P\to-P\), all terms in the occupied material Hamiltonian are invariant. Frozen impurities carry zero particle current. Direct calculation gives a maximum sitewise difference in excess energy density of zero. This tests the density entering the time-symmetric Hamiltonian constraint. The spatial response and the Ramsey clock reverse sign. The residual in \(R_++R_-\) is \(9.13\times10^{-5}\) of the positive response norm. The analogous clock residual is \(1.11\times10^{-6}\). These small even terms include nonlinearities of the readouts. The curvature profile cosine against the same energy prediction changes from \(+0.82339\) to \(-0.82341\).

The neutral impurity has bare energy 1.493056871718. Its excess density differs from the positive impurity's by \(1.23\times10^{-4}\) in relative norm because the neutral impurity stores no energy in an elastic dressing cloud. Its predicted peak curvature is 0.03908042. Its geometric response is zero everywhere. For half coupling the two field norms are 0.50020 and 0.50017 of their principal values. Its density differs by only \(9.26\times10^{-5}\) in relative norm. Every offset was calculated from the isolated source Hamiltonian.

Charge and energy conservation follow from pinned occupation and a time-independent lattice Hamiltonian. Both leave the sign of each \(g_s\) free. The intrinsic constraint at zero extrinsic curvature predicts the same intrinsic scalar for identical densities even if stresses are present. Thus the species comparison rejects that null independently of assumptions about pressure. Turning the lapse comparison into a test of a covariant field equation would require a physically identified stress tensor and its coupling to strain and time. Pinned sources lack tunable momentum, and their internal elastic stresses have yet to be identified with a continuum \(T_{ij}\). A diffeomorphism Ward identity and a transverse-traceless graviton measurement remain open. A separate probe measures propagation. [Geometry and propagation controls](geometry.md)

## Shape and direction

The six registered Fourier modes give a direct scale-by-scale comparison, with no fitted parameter. At \((1,0,0)\) the curvature-inferred \(G\) is \(+0.000136572\), \(-0.000136625\) and zero for positive, negative and neutral species. The clock-inferred values are \(+0.000137381\), \(-0.000137381\) and zero. The frozen value is \(+0.357818125\). Every intervention fails the registered requirement that all mode estimates lie within 10% of that value. A separate experiment with moving sources tests how an explicitly prepared current affects the geometry. [Moving wavepacket source](wavepacket_source.md)

Changing the packet widths from \((2.4,2.0,1.8)\) to \((1.8,2.8,2.4)\) preserves total energy and changes the continuum prediction at the peak to \(R=0.02779987,\ \Phi=-0.02429129\). The curvature profile cosine is 0.81345 and the clock cosine is 0.81577, both below the registered 0.95 threshold. Rotating the original distribution through \(45^\circ\) changes its energy map by 13.06% in fixed lattice coordinates. Its continuum peak changes by less than 0.002% in either field, while its native curvature peak changes by about 0.055%. Both controls miss the absolute prediction by large factors.

At modes \((3,0,0)\) and \((2,2,1)\), \(k^2=0.6168503\) for both. The discrete axial Laplacian gives 0.5857864 and 0.6040467, respectively. Dividing the Ramsey signal by its own source position weight mode by mode gives an oblique-to-axial ratio of 0.9960319 for both the original and the rotated preparation. The linear elastic Green function predicts 0.9960339. An isotropic continuum kernel predicts one. Dividing the Regge response by its own energy-density mode gives 1.02710 and 1.02708 for the two preparations. A further \(90^\circ\) rotation, undone by a site permutation about the source centre, reproduces the density and clock to relative error below \(10^{-14}\) and the nonlinear Regge curvature to \(9.95\times10^{-7}\). This last check also samples the orientation of the tetrahedral diagonals.

## Inertia, stiffness and choice of service

Changing only \(M\) leaves the static displacement at a fixed pin unchanged. The ground-state position variance changes, and the readout contains \(\langle\sin X\rangle=e^{-\mathrm{var}(X)/2}\sin\langle X\rangle\) in each displaced Gaussian branch. At half and double inertia, measured clock norms change to 0.93504 and 1.04864 of the principal norm. The independently computed \(4^3\) cut entropy is 67.0731814144 nats for all three systems. Their ground states are related by a product of onsite canonical squeezes.

Doubling the onsite stiffness alone changes both the static kernel and the ground state. The same cut now has entropy 66.8172009426 nats, corresponding to a candidate \(G_{\rm cut}=0.3591889463\) in its own reference. The curvature norm falls to 0.55702 of the principal value. A second stiffness intervention doubles the entire oscillator Hamiltonian by doubling \(K\) and the gradient stiffness and halving \(M\). Its vacuum wavefunction, covariance, cut entropy and flat rods are identical to the principal values. Its zero-momentum oscillator frequency doubles, while its static compliance halves. At fixed \(g\) the geometry fields coincide with those obtained by halving \(g\) in the original crystal. The different source rest offsets match energy independently in each case. This gives a same-entropy change in the material response.

The alternative service spends two attempts per block and uses the independently calibrated axial reference length \(a\). It leaves the physical Hamiltonian and Ramsey clock unchanged. The empty-state curvature is \(-0.05566009535\). Its uniform occupied reference gives \(-0.05565997026\). The alternate curvature subtracts that latter value from the service's raw local field. Curvature norm falls to 0.80534 of the principal value, and all clock readings are identical. The calibrated square face area becomes \(0.98544707a^2\), while the physical cut entropy stays fixed. Using this area would give an alternate regional candidate of 0.35261082. The table retains the frozen prior throughout.

## Reproduction

Run the source-controls script from the package directory after the principal readout. It validates the freeze record, checks reproduced principal fields against the stored arrays, verifies the energy match in every case, and tests the sitewise equality of the opposite-species densities and the vanishing neutral response. [Source and checks](../code/source_controls.py) · [Complete control record](../results/source_controls.json)
