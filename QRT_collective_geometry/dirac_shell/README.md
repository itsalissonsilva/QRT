# A curved-ball test in the critical Wilson control

The coefficient measured between parallel slabs accounts for most of the change in information across a smooth curved ball when the ball is large compared with the detector separation. At finite separation, three deformations with the same first-order proper volume and normalized area slope give different responses.

## What is measured

The microscopic specimen has two Wilson geometry flavors, on-site geometry–matter Bell pairs, and a vacuum test port. One geometry flavor fills its negative-energy sea. The fixed on-site dressing factors across any partition into entire stations. The matter marginal is a product of maximally mixed bits and vacuum ports. For disjoint sets of stations, half the complete mutual information minus half the matter mutual information therefore equals the Wilson half-mutual information. For a single region the conditional entropy is instead \(S(C_B|M_B)=S_{\rm flavors}(B)-N_B\ln 2\). At the flat reference \(S_{\rm flavors}=S_{\rm Dirac}\) for one occupied four-spinor. [Microscopic Hamiltonian and subtraction](../../QRT_stationary_relationship_scaling/control/README.md)

First use parallel material slabs with width and gap both \(\epsilon\) at unit rod gain. Denote their half-mutual information per transverse area by \(\eta_{\rm plane}\). Then take a reference sphere of radius \(R\), surround its surface by a gap of proper width \(\epsilon\), and observe the two adjacent shells, each also of proper width \(\epsilon\). The four interfaces lie at signed proper offsets \((-3,-1,1,3)\epsilon/2\). This gives the plane and sphere detectors the same cross-sectional profile. We hold the proper volume of the central ball and the proper resolution fixed. No shell measurement sets the normalization.

## Deformations with the original gain operator

**Prepared radial texture.** Write the material metric inferred by the rods as \(h=J^{-2}\delta\). In units \(R=1\), set \(J=A(c)+cr^2\), where \(\int_0^1 r^2J^{-3}dr=1/3\) fixes the uniform offset. Then \(A'(0)=-3/5\), \(\dot{\mathcal A}=-16\pi/5\), and \(\dot R^{(3)}=24\). One may obtain this target smooth gain at leading order in lattice spacing by choosing the local flavor angle through the original two-site RMS calibration. Spatially varying on-site rotations leave all fixed-material regional spectra invariant at preparation. They need not be stationary. The continuum computation uses this prescribed smooth gain on the measured patch. It does not add a background field to the material Dirac kinetic operator.

For this radial experiment the sphere at fixed material radius is itself a geodesic sphere. Its proper volume is held fixed by construction. Selecting the same stations and applying on-site flavor rotations leaves \(S(C_B|M_B)\) exactly constant on that mask. Nevertheless the smooth rod area has the nonzero derivative above. The separated shells move in material coordinates to maintain their proper widths, which permits their information response.

**Stationary axial texture.** There is also a deformation that commutes with the microscopic band Hamiltonian. For \(\bar k=(-k_x,k_y,k_z)\), the Wilson energies satisfy \(E_k=E_{\bar k}\). Let \(P_k\) project onto the negative band, and mix the two flavors with the Hermitian one-particle generator \(B\otimes\sigma_y\), where \(B_{k,\bar k}=P_kP_{\bar k}\) on the reflection pairs with \(2k_x=\pm q\) modulo \(2\pi\), and zero otherwise. It obeys \(h_k B_{k,\bar k}=B_{k,\bar k}h_{\bar k}\). Rotating the occupied orbitals before restoring the original on-site dressing yields an exact stationary state in the empty-port sector. The texture need not minimize the energy at the original fixed flavor populations.

Read the gain directly from the two-site expectation \(\sqrt{\langle G_e^2\rangle}\). Its linear variation follows \(a_q\cos(qx)\) evaluated at the bond midpoint. Adding a uniform commuting flavor rotation makes the mean gain variation inside the ball vanish. Thus
\[
 j(x)=\dot J=a_q\{\cos(qx)-W\},\qquad W=3j_1(\zeta)/\zeta,\quad \zeta=qR=\pi/2 ,
\]
where \(j_\ell\) are the spherical Bessel functions. At first order \(\dot{\mathcal A}/\mathcal A=-2a_q[j_0(\zeta)-W]\) and \(\dot R^{(3)}=4\Delta j\). These are intrinsic spatial rod measurements. For the flat-reference lapse \(w=(R^2-r^2)/(2R)\), integration by parts gives \(-\frac12\int_B w\,4\Delta j\,d^3x=-2\int_{\partial B}j\,dA\) since \(\int_B j=0\). This checks the geometric side of the shared-lapse formula in this tangent.

A uniform on-site reflection of the unfilled flavor maps the states at opposite mixing angles into one another, including the uniform compensation. It leaves every fixed-material regional entropy even in the angle. Eigenvalues initially zero or one can contribute \(O(\theta^2|\log\theta|)\), giving zero first derivative. A direct 15-station region at period eight gives the same entropy, 15.8167753 nats, at \(\theta=\pm0.04\), while the two measured rod gains are 0.996265 and 1.003736. At zero angle the entropy is 15.7474656. These finite-mask readings are a check on the uncorrected standing mode. At fixed mixing angle the derivative of the intensive gain falls with box size because only resonant momentum planes mix. For the first harmonic \(a_q\) falls from 0.02889 at period 32 to 0.01457 at period 64. The construction supplies a finite-volume stationary curvature tangent. [Stationary generator, microscopic rod and fixed-region test](standing.py) · [Stationary data](standing.json)

For an initially spherical geodesic ball the directional displacement of its boundary can be nonzero. Its angular average vanishes here by fixed proper volume and the compensated bulk mean. Rotational invariance of the reference material vacuum makes only the angular average of each interface displacement enter the first derivative of the shell information. In \(R=1\) units it is \(\int_1^r \bar j(t)dt\), where \(\bar j(t)=a_q[j_0(qt)-W]\). Both area and information derivatives below were divided by the same microscopic amplitude, choosing \(\bar j(1)=2/5\) to compare with the radial texture. No entropy measurement enters this rescaling. Nonlinear curvature response would require the nonspherical surfaces themselves.

**A localized stationary deformation at increasing box size.** The same commuting generator can mix a smooth band of reflected momenta. Keeping that band and \(R=24a\) fixed produces a profile localized along one axis and extended across each transverse plane. Its curvature tangent survives enlargement of the specimen. At longitudinal period \(1536a\), the fractional area derivative is \(+0.00175518\) and the central scalar-curvature derivative is \(-0.000133861\,a^{-2}\) per radian of microscopic mixing. The measured modes of the four rod orientations agree. The uniform flavor rotation was chosen by proper volume alone. A finite-volume check including that compensation gives identical single-region entropies, 15.76685210 nats, for opposite rotations. The mode mixing prepares a degenerate eigenstate in the empty-port sector and uses nonlocal operations. This localized texture does not show that an equilibrium phase spontaneously orders. [Microscopic bandwidth and volume checks](waveband.md)

## Measured response and convergence

The table shows the held-out ratio \(\dot E/(\eta_{\rm plane}\dot{\mathcal A})\) for the massless Dirac continuum sector. The radial texture uses 16 radial cells per gap, the axial profiles 12. The last column uses all 41 positive wave numbers of the finest microscopic profile. Its mean interface motion is the sum of the corresponding spherical Bessel integrals with weights fixed by the rod, with the independently determined constant volume compensation. The numerical differencing step acts on this normalized interface tangent. For the stationary textures the calculation evaluates the derivative at zero by moving the interfaces along this tangent.

| \(R/\epsilon\) | Prepared radial texture | Single stationary wave | Localized stationary profile |
|---:|---:|---:|---:|
| 3 | 0.78612 | 0.83025 | 0.86779 |
| 4 | 0.87621 | 0.90201 | 0.92502 |
| 6 | 0.94381 | 0.95556 | 0.96639 |
| 8 | 0.96815 | 0.97483 | 0.98104 |

At \(R/\epsilon=4\), increasing the single-wave resolution from 12 to 16 gives 0.90210. Halving its differencing step changes the value by 0.000002 or less. The localized profile gives 0.92517 at 16 cells and half the original step, compared with 0.92502 at 12 cells. Halving the radial-texture step changes its 16-cell result by 0.000011. Extending the distant radial wall or increasing the angular cutoff changes the latter ratio by less than 0.000001. The correction at fixed \(\epsilon/R\) persists as the regulator is refined. Across these four aspect ratios the measured response approaches the planar area term. The runs do not fix an asymptotic curvature coefficient.

The spherical solver restricts the negative-energy projector of the flat material vacuum to each pair of moving masks. A boundary-adapted mesh represents the same material operator at both signs of the deformation. For each positive integer \(\kappa\), the radial Dirac chain has staggered mass \((-1)^j\kappa/r_j\) and hopping \(1/[2\sqrt{\Delta r_j\Delta r_{j+1}}]\). Multiplicity \(4\kappa\) includes the two angular signs and magnetic degeneracy. The independent plane solver integrates two transverse polarizations with measure \(k\,dk/\pi\), using the same normal regulator. At 8, 12 and 16 cells per gap the plane gives \(\epsilon^2\eta_{\rm plane}=0.00631631,0.00635123,0.00636325\). The earlier direct BCC flat measurement at 40 layers gives 0.00636421. The curved shell ratios are continuum-sector measurements. The commutator, gain and fixed-region entropy checks use actual BCC orbitals. [Radial Dirac reduction](https://doi.org/10.1103/PhysRevD.108.086015) · [Mutual information of separated regions](https://arxiv.org/abs/0812.1773)

## Reproduction

With NumPy, SciPy and threadpoolctl, run the following from this directory. The first command sets the plane calibration used by the third.

~~~powershell
python -B radial.py
python -B standing.py
python -B standing_shells.py
python -B waveband.py
python -B waveband_shells.py
~~~

[Radial and planar data, including every angular mode](results.json) · [Single-wave tangent and numerical controls](standing_shells.json) · [Localized profile and held-out shell results](waveband_shells.json)
