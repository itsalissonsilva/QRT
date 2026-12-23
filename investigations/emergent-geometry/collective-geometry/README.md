# Does a collective phase of quantum relationships support spacetime geometry?

An occupied ground state on a connected three-dimensional lattice can support inverse-square relational information and a common **flat** infrared geometry. In two earlier critical controls, a flat entropy calibration also predicts the leading trend of a smooth curved-ball response as the detector separation becomes small compared with the ball. The three experiments below delimit what can be inferred about a **curved** collective phase. No one state in these tests establishes a common curved Lorentzian metric, its equilibrium entropy coefficient and its gravitational field equation.

## 1. Curved entropy at fixed proper volume

We determined the information per area on flat slabs and then varied curvature at fixed proper ball volume, detector resolution and microscopic couplings. The operational observable is the half-mutual information across a collar, with the matter-only contribution subtracted. This finite separated-region observable and the single-region conditional entropy \(S(C_B|M_B)\) answer different questions.

**Wilson geometry field.** One negative-energy Wilson flavor carries the correlations. The model's regional subtraction reduces exactly to that field's information. We used equal-width slabs and shells, with width equal to the gap \(\epsilon\). The table shows the ratio of the measured entropy derivative to the parameter-free prediction \(\eta_{\rm plane}\dot{\mathcal A}\). A value of one means the flat planar coefficient predicts the curved response.

| Ball radius / proper gap | Prepared radial profile | Single stationary wave | Localized stationary profile |
|---:|---:|---:|---:|
| 3 | 0.786 | 0.830 | 0.868 |
| 4 | 0.876 | 0.902 | 0.925 |
| 6 | 0.944 | 0.956 | 0.966 |
| 8 | 0.968 | 0.975 | 0.981 |

The three profiles have equal normalized area slopes and fixed volume. Their different information slopes survive mesh and step refinement. The ratios approach unity over the measured range. The curved-shell numbers are partial-wave calculations in the continuum sector of the critical Wilson model. For both stationary profiles we verified the microscopic commutator by mixing degenerate reflected momenta. The single wave's gain per mixing angle falls with period. A fixed band of waves gives a localized rod curvature that survives enlargement to 64 ball radii in the longitudinal direction. This is a prepared eigenstate of the unchanged Hamiltonian. On a fixed material mask the stationary family has zero single-region entropy derivative. In the radial preparation the same material sphere keeps its proper volume, and its single-region conditional entropy is exactly constant even as its proper area changes. [Wilson experiment and numerical controls](dirac_shell/README.md) · [Plot at common mesh resolution](response.png)

**Elastic geometry field.** We also measured a complete BCC link vacuum on native three-dimensional lattice masks. With an affine boundary strain the bulk is stationary, the port is empty, and the RMS rod metric is intrinsically curved. At \(R=2.5a,\ \epsilon=2a\), increasing the dimensionless central rod gradient from zero to 0.35 raised the proper area by 1.4573. The plane predicted an information increase of 0.000903 nats. The measured change was \(-0.000430\pm0.000115\) nats. At gradient 0.60 the prediction was \(+0.002413\) and the result \(+0.000468\pm0.000179\) nats. Errors quantify registration over 1,024 translated lattice specimens. The ball is only a few lattice spacings across in radius.

There is an analytic comparison for the smooth continuum acoustic mode, with inner ball and exterior observed across a collar. Calibrating on the **flat sphere's radial entropy derivative** gives, for the tested tangent,
\[
\frac{\dot E}{\eta_{\rm sphere}\dot{\mathcal A}}=1-\frac{5}{12}\frac{\epsilon^2}{R^2}.
\]
This coefficient is calibrated differently from the planar coefficient in the table. An independent radial covariance solver reproduced the formula at two resolutions. A prepared perturbation confined to the collar can even leave both observed masks identical while changing the area. Its spatial variation is on the detector scale. [Elastic lattice and continuum analysis](elastic_ball/README.md)

## 2. Stable collective dynamics with occupied matter

In a modified BCC Hamiltonian two mobile Wilson flavors are half filled and interact with a shift-symmetric acoustic field through a unitary link phase and its associated momentum coupling. The law is exactly related to a free acoustic field and two filled seas by a product of on-site joint unitaries. Its stability and acoustic spectrum follow at finite matter density. No separation distribution of pairs enters.

For slabs of width and gap \(u\), data processing gives a positive lower bound and a finite upper bound proportional to \(u^{-2}\) for the complete-minus-matter information density \(F\) in the continuum scaling regime. This proves inverse-square **order**. At \(u=48a\), \(0.0010074\le u^2F\le0.0150095\) in the model's units. A unique limiting coefficient and the gain-invariance equation for this occupied ground state remain undetermined. The technical report also gives direct non-Gaussian two-station measurements and a separately identified, exactly subtractable stationary mixed state. [Proof, numerical bounds and direct checks](protected/README.md)

A second model lets strain change the hopping **magnitude**. A bounded gain keeps the energy bounded below and exact displacement symmetry forbids uniform pinning with the band occupied. The adiabatic elastic Hessian at the minimum along the uniform hydrostatic branch gives speeds 0.99962 to 1.00278 along [100], while the clamped Dirac speed is 1.03248. This calculation supplies a candidate with genuine bandwidth response. Its quantum entropy scaling and real-time collective poles still need to be determined. [Hamiltonian and static filled-sea test](strain/README.md)

## 3. Rods, matter, clocks and modular transformations in the same state

In the occupied phase-coupled ground state the inclusive rod sums over outgoing flavors. It reads unit gain for any strain. The propagating density, a neutral particle–hole Ramsey clock and the joint continuum ball modular flow all agree with a flat metric when the acoustic and Dirac speeds have been chosen equal. This speed equality is an input. At strain \(\pi/2\) a rod retaining only one outgoing flavor becomes 1.30649 times as expensive. The packet still travels at 0.99984 in material units. The occupied clock gives 0.79977 of its rest rate near speed 0.6, where the selected rod with the same rest-time standard would predict 0.62089. The joint and matter-only modular algebras can be distinguished directly in two-station density matrices. [Rod, propagation, clock and modular tests](common/README.md)

We also varied the displacement across the **same occupied model**, using a boundary-supported mean \(q=sx+bxy\) which solves the discrete harmonic equation in the bulk. Its flavor-selected rod metric has nonzero intrinsic scalar curvature. At one station the two directional rod speeds are 0.88237 and 0.95181. The occupied material field and inclusive rod have speed one in both directions. A single adjustment of clock units cannot reconcile this directional discrepancy. Local unitary equivalence also fixes the joint modular flow for any given material region. [Curved rods and two directional measurements in the occupied state](common/harmonic.md)

The physical operations that read a geometry must also generate propagation and time translations consistent with it. Even in a phase passing that test, finite detector resolution can add shape dependence to its statistical response. Identifying an equilibrium single-region entropy with the thin-collar area coefficient remains a further physical assumption.

## Reproduction

The archive includes the earlier stationary control solvers and numerical archives in their original relative paths. The per-experiment notes link each calculation and its raw output. With Python, NumPy, SciPy and threadpoolctl installed, run the following from the extracted directory. Matplotlib is needed only to regenerate the figure.

~~~powershell
python -B investigations/emergent-geometry/collective-geometry/verify.py
python -B investigations/emergent-geometry/collective-geometry/elastic_ball/verify_ball.py
python -B investigations/emergent-geometry/collective-geometry/plot.py
~~~
