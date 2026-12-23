# WP14E — Causal-diamond generators from the microscopic modular limit

28 November 2026. **Result:** for the single QCA and reference state specified in WP14C, the limiting actual regional modular flow is the interval Möbius flow on each characteristic coordinate. The resulting 1+1 diamond vector field preserves the operational boundary and has the same central-section length convention as the independently calibrated line resource geometry. This establishes a restricted agreement of operational, modular and line geometries. It does not establish a nontrivial scalar-curvature adjoint identity in one spatial dimension or construct a 3+1 gravitational model.

The reference is a supplied checkerboard-product vacuum, with two independent flavors per chirality. The finite experiments use its actual regional covariance logarithms. The analytic convergence proof is [WP14C, C2–C5](WP14C_operational_modular_localization.md); it is the missing microscopic bridge that WP13D explicitly did not provide. The gauge and twisted-duality qualification in C6 applies throughout this report. Labels P/L/N/A/O have the meanings specified there.

## E1. Recovering the flow and its sign

For a bounded characteristic interval \(I=(a,b)\), put

\[
y_I(x)=\frac{x-a}{b-x},\qquad
g_{I,s}(x)=
\frac{a(b-x)+b e^{-2\pi s}(x-a)}{(b-x)+e^{-2\pi s}(x-a)}.
\tag{E.1}
\]

The limiting Hardy-vacuum CAR net obtained in C has interval modular covariance. Its point flow satisfies \(y_I(g_{I,s}(x))=e^{-2\pi s}y_I(x)\). For antilinear annihilators the corresponding test function is

\[
(T_{I,s}f)(x)=\sqrt{g_{I,-s}'(x)}\,f(g_{I,-s}(x)).
\tag{E.2}
\]

The square root preserves the CAR L2 normalization and is essential. The actual finite \(e^{-is k_{h,I}}J_hf\) converges to \(J_hT_{I,s}f\) in the sense proved in C. It is not a comparison between eigenvalue spectra alone.

The primary sign check is [Carpi–Kawahigashi–Longo, Theorem 2](https://arxiv.org/pdf/0705.3609): the interval modular parameter is the Möbius dilation parameter \(-2\pi s\). An independent free-fermion check is [Longo–Martinetti–Rehren, equation (3.3) and §3.1](https://arxiv.org/pdf/0912.1106), where the uniformizing coordinate changes by \(-2\pi s\) and the KMS condition fixes the actual modular action. The logarithm convention in this package is \(K=-\log\rho\), \(\sigma_s(A)=e^{-isK}Ae^{isK}\). Confusing the \(K\)-generated Heisenberg evolution with \(\sigma_s\) reverses the geometric direction. **P/L**

For \(N=\mathcal F((d,b))\subset M=\mathcal F((a,b))\), \(a<d<b\), negative s moves every point right and gives

\[
\Delta_M^{is}N\Delta_M^{-is}\subset N\quad(s\le0).
\tag{E.3}
\]

The same relation holds on the separately defined chiral even/neutral vacuum subnets. On the full field space common cyclicity and separation of M,N hold; additional cyclicity of an ordinary relative commutant is not smuggled into the graded statement.

There is a useful direct geometric check on the logarithm difference. Write
\(w_I(x)=(x-a)(b-x)/(b-a)\).
The infinitesimal point flow is \(-2\pi w_I\partial_x\), and

\[
w_{(a,b)}(x)-w_{(d,b)}(x)
=\frac{d-a}{(b-a)(b-d)}(b-x)^2.
\tag{E.4}
\]

Under \(y_I\), this is a positive translation with displacement parameter \((d-a)/(b-d)\). Thus the limiting common-representation operator

\[
P=\frac1{2\pi}\overline{\log\Delta_N-\log\Delta_M}
\]

has the positive orientation and dilation factor \(e^{-2\pi s}\) of the Araki–Zsidó theorem. The polynomial calculation checks the geometry; essential self-adjointness, positivity and the closed operator formula use the theorem's common domain. Subtracting unrelated finite subsystem k matrices would supply none of these properties. **P/L**

## E2. The operational diamond and the limiting 1+1 symmetries

Use \(c=1\) temporarily and shift the midpoint of the two operational tips to \((t,x)=(0,0)\). With tip separation \(2\ell\), the limiting event region is

\[
D=\{(t,x):|t|+|x|<\ell\},\qquad
u=t-x\in(-\ell,\ell),\quad v=t+x\in(-\ell,\ell).
\tag{E.5}
\]

Its field algebra is the graded product of the two characteristic interval algebras obtained by the microscopic pullbacks. Its modular unitary is the product of their commuting, even modular unitaries. The point flow is \((u,v)\mapsto(g_s(u),g_s(v))\), hence its future-directed vector field, before the modular sign and factor \(-2\pi\), is

\[
\boxed{\zeta_D=
\frac{\ell^2-t^2-x^2}{2\ell}\partial_t
-\frac{tx}{\ell}\partial_x.}
\tag{E.6}
\]

The modular point velocity is \(-2\pi\zeta_D\). Each face \(u=\pm\ell\), \(v=\pm\ell\) is invariant; the coefficient is positive toward the future inside D, and the tips are fixed. This diamond was first specified by microscopic reachability. Formula (E.6) is then derived from the modular limit on its actual characteristic algebra, not used to define which events are in the diamond.

Both independent Hardy polarizations have positive vacuum translation generators \(P_u,P_v\). Their Fock actions commute because they act in independent chiral factors. For a boost B(χ),

\[
B(\chi)P_uB(\chi)^{-1}=e^{-\chi}P_u,
\qquad B(\chi)P_vB(\chi)^{-1}=e^{\chi}P_v.
\tag{E.7}
\]

These give a positive-energy 1+1 translation/boost representation. Restoring units,

\[
H=\hbar c(P_u+P_v),\quad P_x=\hbar(P_v-P_u),
\qquad H^2-c^2P_x^2=4\hbar^2c^2P_uP_v\ge0.
\tag{E.8}
\]

The dense finite-particle Gårding vectors, obtained by smooth group averaging, form a common invariant domain and core for these symmetry generators; their closures and exponentials define the unitary representation. These limit translations agree with the strong limit of the actual shifts under the smear maps, with physical speed \(c=a/\tau\). Positivity is tied to the selected vacuum polarization; the discrete shift alone has no unique positive Hamiltonian logarithm. No extra interacting directions, Lorentz rotations or 3+1 spectrum condition are inferred. **P/A**

The local stress tensor may be defined in this free limit by normal-ordered fermion bilinears. Its normalization is fixed by the independently calibrated translation generator, not by fitting a modular lapse. On the central slice the familiar **formal regional expression** is

\[
K_{D,\mathrm{formal}}=\frac{2\pi}{\hbar c}\int_{-\ell}^{\ell}
\frac{\ell^2-x^2}{2\ell}\,T_{00}(0,x)\,dx+\text{constant}.
\tag{E.9}
\]

Equation (E.9) denotes a regulated stress-tensor expression or a finite first-law pairing for perturbations with a well-defined weighted energy difference. It does **not** assert that a sharp regional integral defines a self-adjoint operator affiliated with the local type-III algebra: its modular automorphisms are generally outer. The actual self-adjoint operator on the common vacuum representation is \(-\log\Delta_D\), the full Möbius generator, whose action includes the complementary region. No convergence of sharp regional charges, regional entropy or their additive constants follows from C. At finite cutoff the actual k generally has long-range matrix elements; what has been proved to converge is its induced action on fixed smeared fields and the stated regional-GNS modular unitaries. There is no limiting trace-class regional density matrix whose entropy could be recovered from the constant in (E.9).

## E3. Clock, central section and geometry: what is independently fixed

The microscopic protocol supplies the number of ticks and \(c=a/\tau\). The spectral source service supplies line-length prices and their normalization as detailed in WP14B. These calibrations identify the same coarse cells of length \(h=2a\); they do not use a fitted coefficient in the modular covariance. The modular parameter s is dimensionless. At the central trajectory x=0 and t=0, \(|dt_{\rm physical}/ds|=\pi\ell/c\). Away from this event it varies along the orbit. Modular time therefore cannot be equated to a constant-rate laboratory clock throughout the diamond.

The middle time is selected in this symmetric model by the supplied tick history between the two tips and the background R↔L/spatial-reflection symmetry. In null coordinates the central spacelike section is \(u+v=0\). A generic causal partial order has many antichains and does not supply that section uniquely. The finite central characteristic window is a time slice for the free background; other maximal antichains need not be. The construction remains tied to the stated clock and symmetric endpoints.

Nor is Tomita conjugation an unspecified time reversal. In the limiting chiral Fermi net the geometric interval reflection is implemented by \(ZJ_I\), with the parity twist, as specified by the imported theorem. It maps an interval to its complement. That operation is not automatically the spacetime map \(t\mapsto-t\) fixing a chosen central section. A central reflection requires the already identified geometric action and the exchange of chiral coordinates. The comparison does not assume convergence of microscopic modular conjugations.

| Quantity | Independent origin | What this model establishes |
|---|---|---|
| Operational null cone | Exact shifts and allowed chirality-switch interventions | Cone plus checkerboard constraint; smooth limit removes the lattice parity spacing |
| Null coordinates | Pulled-back wire labels and calibrated ticks | The same support coordinates used in the CAR scaling maps |
| Line length | WP14B operational source-service prices | Shared cell scale h and interval length; service inputs remain explicit |
| Modular lapse | Actual regional covariance logarithms and the proven limit | Möbius weight \((\ell^2-x^2)/(2\ell)\) on that line |
| Central section | Midpoint tick, endpoint symmetry, characteristic-window identity | A distinguished section for this symmetric protocol, not for arbitrary causal orders |
| Volume measure | Cell density and independently declared operational line geometry | Ordinary dx in the continuum; not determined by conformal order alone |
| Physical clock | Tick τ and speed c | Conversion from dimensionless s; no universal global thermal clock |
| Gravitational entropy density | No microscopic identification in this model | Unestablished |

Conformal order, metric scale, measure and clock are different data. WP10C's same-speed/different-impedance example remains pertinent: matching a propagation cone need not fix a symplectic normalization, state covariance or volume density. Here the covariance and cell measure have been given and tested in addition to the propagation rule. The agreement is therefore more informative than a dispersion fit, but does not prove that those inputs were uniquely selected by dynamics.

## E4. What the finite experiments test

The complete records are [actual modular scaling](data/modular_microscopic_scaling.json), [thermal control](data/modular_thermal_control.json), and [disconnected control](data/modular_disconnected_control.json). All use [microscopic_modular_scaling.py](code/microscopic_modular_scaling.py).

For I=(0,1), the code compares complete vectors \(e^{-is k_{h,I}}J_hf\) with the inverse-flow half density (E.2), for three compact C∞ packets at \(s=\pm0.1,\pm0.2\). Maximum relative errors decrease from 0.611861 at 16 cells to 0.150373 at 64. The narrow packets and finite modular times bring support toward the endpoints; these substantial errors are reported without selecting only the easiest packet. The reverse-sign flow remains decisively different. This finite sweep is a convention/implementation test, not the proof of convergence.

For a packet in N=(0.4,1), use M=(0,1)'s **own** modular evolution and measure its norm on cells left of 0.4. The allowed negative-time leakage decreases from 0.075494 to 0.008060. Positive-time leakage can reach 0.911772 at 64 cells. The latter is an expected failure of the opposite half-side, not a discarded numerical error. At no finite size does a complete exact HSMI appear.

Neutral observables are tested through rank-one bilinear kernels. Their relative kernel discrepancy decreases from 0.307509 to 0.078715. Formula (C.8) relates the underlying field-vector convergence to operator-norm convergence of every fixed bounded neutral polynomial. Thus a charged field is used as a computational generator while physical neutral response remains explicitly covered.

The Gaussian two-point expectation is a separate consistency test against \(\langle f,P_+f\rangle=[1+\operatorname{erf}(p\sigma)]/2\). Its error decreases from 0.00392133 to 0.000245774. Agreement of this scalar quantity alone would not prove modular convergence; the endpoint and functional-calculus proof in C is indispensable.

### Same dynamics, thermal reference

The QCA admits many continuous-time logarithms. For this control explicitly choose the quasienergy branch
\(\varepsilon_h(k)=-k/h\), \(-\pi<k<\pi\),
in a future-oriented coarse null coordinate. This is a **nonlocal** continuous-time interpolation of the same one-cell shift; it is not claimed to be a uniquely selected local microscopic energy density. Its filled negative-energy vacuum is (C.2). Its gauge-invariant β-KMS occupation is

\[
n_{h,\beta}(k)=\frac1{1+e^{-\beta k/h}},\qquad
(C_{h,\beta})_{mn}=\frac1{2\pi}\int_{-\pi}^{\pi}
e^{ik(m-n)}n_{h,\beta}(k)\,dk.
\tag{E.10}
\]

Both references commute with the same exact shift. The code integrates (E.10) at high precision, compresses the actual covariance, and logarithmizes it. It does not replace k with a thermal local-lapse ansatz. The continuum comparison follows by conjugating the Möbius flow with \(y=e^{2\pi x/\beta}\), giving

\[
w_{I,\beta}(x)=\frac{\beta}{\pi}
\frac{\sinh[\pi(x-a)/\beta]\sinh[\pi(b-x)/\beta]}
{\sinh[\pi(b-a)/\beta]}.
\tag{E.11}
\]

At β=0.3, s=0.12, the thermal-flow relative error decreases from 0.0270490 to 0.00771214 as cells increase from 16 to 32. The discrepancy with the **vacuum** target is 0.920242 and 0.930728. The covariance is faithful in both computations. This demonstrates state dependence with identical propagation and a declared identical Hamiltonian branch. A finite-temperature state can still have a geometric chiral interval flow, but its weight is not the vacuum parabola. The simpler stationary mixed-reference control in C7 makes the same logical point without choosing a thermal Hamiltonian logarithm. **P/N/A**

### Disconnected regions

For \(E=(0,0.4)\cup(0.6,1)\), restrict the same actual infinite-chain covariance to its nonconsecutive lattice cells. A packet initially entirely in the left component develops a right-component norm fraction of 0.114061 (32-cell full grid) and 0.125336 (64-cell grid), at s=0.15. Two independent component-local scalar-lapse flows cannot do this. The result is consistent with the rigorous free-fermion multi-interval modular mixing of [Longo–Martinetti–Rehren, §3](https://arxiv.org/pdf/0912.1106). Charge-neutral products can also split charge between components. The single-interval geometric conclusion must not be extended to arbitrary unions of operational regions. **N/L**

### Parity and finite-dimensional controls

The old full-chain half-band reference gives exactly \(C=I/2\) on the reachable checkerboard interval; its modular flow is the identity. Same wiring therefore does not guarantee the desired vacuum modular geometry. Finite exact positive dilation is also impossible: if bounded P obeys \(UPU^*=e^{-2\pi s}P\) for all s, unitary norm invariance forces P=0. Regional covariance eigenvalues approaching 0 and 1 are consequently essential to the nontrivial limit; they are not discarded as numerical pathologies. The code evaluates their logs before conversion to finite precision.

## E5. Relation to established modular constructions and to gravity

[Hislop–Longo](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-84/issue-1/Modular-structure-of-the-local-algebras-associated-with-the-free/cmp/1103921046.pdf) construct geometric double-cone modular action for the continuum massless scalar vacuum. That theorem is an instructive comparison; it does not identify this QCA's limiting field algebra. [Brunetti–Guido–Longo](https://arxiv.org/abs/math-ph/0203021) take a Poincaré representation and the Bisognano–Wichmann relations as input for modular localization. Those premises cannot be cited as a derivation of a microscopic causal structure. Here C supplies a direct microscopic-to-Hardy-CAR identification before using the conformal-net theorem. The 1975/1976 Bisognano–Wichmann field-theory assumptions remain substantive in their own domains.

For the central one-dimensional interval, the weight in (E.9) has
\(w|_\partial=0\) and outward derivative \(\partial_nw=-1\).
However intrinsic scalar curvature in one dimension is identically zero, and

\[
DR^*w=\nabla\nabla w-g\Delta w=0
\]

for **every** smooth w. The n=1 line case therefore does not test the nonzero higher-dimensional adjoint equation or its rigidity. It cannot promote a line-lapse agreement to a 3-ball area–volume identity. WP14D/F give the higher-dimensional rigidity and conditional geometric identities with their independent hypotheses. **P/O**

Nothing here derives the allowed coupled geometry–matter variation domain, generalized-entropy stationarity or a universal \(1/(4\hbar G)\). The exact state family in WP14G preserves actual shift/translation modular compatibility while changing regional entropy; the vacuum Möbius property at the reference alone does not forbid those variations. A spectral or modular reconstruction theorem is not an entropy extremum principle.

The achieved causal-diamond statement is consequently restricted but substantive: actual microscopic regional modular flows converge; their characteristic coordinates and boundaries are the operational ones; the selected line scale is independently calibrated; and the resulting 1+1 geometric action is explicit. Observable-only ordinary-commutant reconstruction of the full globally neutral net, higher-dimensional curvature compatibility, dynamical metric response and gravitational equilibrium remain separate missing steps.

## E6. Reproduction

~~~powershell
python -X utf8 WP14_emergent_causal_diamonds_and_gravitational_equilibrium/code/microscopic_modular_scaling.py
~~~

The run performs 10 assertions and writes the three cited modular JSON records. High-precision spectral work is required because double precision can round regional occupation numbers to zero or one before the logarithm is taken. No eigenvalue clipping or fitted lapse enters the calculation. The polynomial-vector convergence theorem, rather than an extrapolated finite error rate, justifies the continuum statement.
