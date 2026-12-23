# WP-X 03 — Intrinsic branch geometry and fixed-volume response

**[R/N/O]** The frozen common system has nondegenerate three-dimensional pair-Gram geometry in every one of its 32 controller records, physically shared faces, variable area and volume at fixed constituent number, and two independent fixed-mean-volume geometric response directions. These are positive results about *recorded wire-Gram observables*. They do not establish the complete spectral geometry required by WP-X: the actual four-party service price differs strictly from the tetrahedron's \(V_1\) in every cell. The exact discrepancy also contaminates the alternating service curvature valuation.

The model is [frozen v1](FROZEN_MODEL_v1.md), SHA256 68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5. No metric, area potential, extra charge or revised service is chosen after this test. [Complete service/geometry proofs](proofs/spectral_service_obstruction.md) give the native price derivation and all qualifications.

## 1. Reconstructing each physical measurement branch

**[D/R]** A nondestructively measured controller record is \(z=(z_0,\ldots,z_4)\), \(z_v=\pm1\). All incident arms at vertex \(v\) use the same controller and the same coupling,
\[
g_v=\frac{\pi}{4}+\frac{z_v}{20},\qquad
p_v=\sin^2g_v,\qquad
r_v=p_v^{-1},\qquad \xi=1.
\]
The calibrated instrument's reliable shared-label price gives the pair lengths \(\ell_{vw}=r_v+r_w\). The three cells are \(0123,0134,0142\). Their Gram matrices determine face areas, volumes and dihedrals; no coordinate geometry was supplied before these prices.

**[P/R/O]** This is a reset/preparation service on the same hopping hardware: communication carriers are initialized, and neither the probe memories nor the interacting Gibbs state provide free pre-existing shared entanglement. Controller measurement and arm isolation are actual interventions. The reliable price is therefore not the cost of communication in the undisturbed equilibrium state. This necessary task distinction is retained when comparing service geometry with physical propagation and modular data.

**[D/L/R]** Each cell has a genuine singleton quantum functional with weights \(r_v/s_T\) and scale \(c_T=s_T=\sum_{v\in T}r_v\). On a shared face \(U\), the complete normalized functional restriction has exponent \(e_{UT}=s_U/s_T\) and scale \(c_U=c_Te_{UT}=s_U\). The same terminal factors and controllers appear on both sides, so full normalized face evaluations and scale transport agree. This is stronger than matching three edge lengths, but it still does not make the full cell prescription the Euclidean \(V_1\) prescription.

**[N]** Exhaustive evaluation of the 32 records gives 96 positive-definite cell Grams. The smallest Gram eigenvalue is \(6.6135732075\). Every shared-face area agrees when calculated from either cell. Independent cross-product and Heron calculations agree. There are six boundary triangles, three internal triangles and one interior edge, \(01\). Its link is a circle; all boundary edge links are intervals. These topology conditions justify using the usual Regge interior and boundary coefficients.

**[D/R]** The branch observables are
\[
V(z)=\sum_T\frac{\sqrt{\det G_T(z)}}6,\qquad
A(z)=\sum_{f\subset\partial K}{\rm Area}_f(z),
\]
\[
Q(z)=\ell_{01}(z)\left(2\pi-\sum_{T\supset01}\theta_{01,T}(z)\right).
\tag{3.1}
\]
Each branch is an intrinsic piecewise Euclidean three-ball with its own volume and boundary area. A global embedding into Euclidean three-space is unnecessary. The controller/matter Hilbert space and number of cells do not change.

| Recorded quantity | Minimum over 32 records | Maximum over 32 records |
|---|---:|---:|
| Total volume \(V\) | 17.0080391890 | 31.0217519128 |
| Boundary area \(A\) | 34.3651344451 | 51.3010312864 |
| Interior integrated curvature \(Q\) | 8.3745300361 | 12.7467146958 |
| Summed service discrepancy \(\sum_T\Delta_T\) | 1.9146134689 | 2.3392957615 |

**[N/O]** The reference branches already have nonzero central Regge curvature. None is claimed to approximate a flat round ball. The table establishes variation with controller state at fixed resource convention and scale; it does not establish a smooth classical metric for an arbitrary quantum superposition.

## 2. Why the full service is not this geometric valuation

**[D/O]** The crucial local identity is
\[
\Delta_T:=\sum_{v\in T}r_v-V_1(T)
=\frac1{2\pi}\sum_{v\in T}r_v\Omega_{v,T}>0,
\tag{3.2}
\]
where \(\Omega_{v,T}\) is the positive solid angle of the reconstructed tetrahedron at \(v\). The proof uses the classical edge-normal-cone formula for \(V_1\) and the spherical excess of the vertex link. It is exact for every positive arm tuple with a nondegenerate tetrahedral Gram matrix; the frozen records are a finite subset of that domain.

Pair prices agree with segment lengths, and every triple price agrees with the corresponding face's half perimeter. The four-label price is too large. In the regular analytic control, it is \(4r\), while \(V_1=6r(\pi-\arccos(1/3))/\pi\approx3.64904r\). The exact strict inequality follows from \(\arccos(1/3)>\pi/3\), not a floating-point fit.

**[D/O]** Genuine spectral extension therefore passes, while complete Euclidean generator identification fails. One may reconstruct a Euclidean tetrahedron from the wires; one may also invoke abstract Euclidean spectral existence for another prescription. Neither operation proves that the *measured complete service prescription* equals that Euclidean prescription. Recalibrating its full-label value alone would alter a measured service while preserving a desired answer.

**[D]** Define the geometric alternating valuation and boundary bending by
\[
\mathcal V_{\rm geom}=\sum_TV_1(T)-\sum_fV_1(f)+\sum_e\ell_e,
\qquad
Q_\partial=\sum_{e\subset\partial K}\ell_e
\left(\pi-\sum_{T\supset e}\theta_{e,T}\right).
\]
The actual link types give \(2\pi\mathcal V_{\rm geom}=Q+Q_\partial\). Thus subtracting \(Q_\partial/(2\pi)\) produces the interior geometric valuation \(Q/(2\pi)\).

**[D/O]** By contrast, replacing every simplex term by its measured shared-label price gives
\[
\mathcal V_{\rm service}-\frac{Q_\partial}{2\pi}
=\frac{Q}{2\pi}+\sum_T\Delta_T .
\tag{3.3}
\]
Correct boundary subtraction leaves the positive discrepancy. It cannot be called intrinsic scalar curvature merely because it came from genuine resource functionals. This local failure precedes any continuum, modular-lapse or entropy calculation.

**[D/R/O] Global pair-service control.** Opening all three hubs does not lower any vertex-pair cost in the declared native service. Every pair shares a hub, giving a Bell-distribution/entanglement-swapping protocol of expected cost \(r_i+r_j\). The two singleton-terminal erasure cuts require at least \(r_i\) and \(r_j\) charged attempts respectively; no physical arm crosses both cuts, so these bounds add. Shared controllers are fixed by the retained record, and all incident attempts count. Thus global pair cost equals the local edge's \(V_1\) for all ten pairs in every record. [Theorem S6](proofs/spectral_service_obstruction.md) proves this without presupposing a graph-distance formula. It does not identify the full intrinsic length space with global transport or repair the complete four-label valuation.

## 3. The actual fixed-volume preparation domain

**[P/R]** The frozen preparation domain consists of all nearby states on the physical \(N_M=1\) sector with fixed normalization and mean interacting energy. For the bounded geometry diagnostic it additionally fixes the mean of the recorded operator \(\widehat V\). It was declared before the entropy residuals. This is a preparation domain, not a claim that autonomous Hamiltonian evolution preserves the measured volume.

**[P/O]** Access to this full constrained state-preparation domain is supplied by frozen §8. The positivity construction below certifies state admissibility and integrability within that assumption; it does not prove that the frozen hopping pulses and local controls alone generate every such state. A native controllability theorem has not been established.

**[D]** Lift the diagonal branch functions in (3.1) to operators on the 512-dimensional sector, for example
\[
\widehat A=\sum_zA(z)|z\rangle\langle z|\otimes I_{16}.
\]
At the sole interacting reference \(\sigma=e^{-\beta H}/Z\), \(\beta=4/5\), the allowed affine tangent is
\[
\mathcal T=\{X=X^\dagger:\ {\rm Tr}X={\rm Tr}(HX)
={\rm Tr}(\widehat VX)=0\}.
\tag{3.4}
\]
Let \(\Pi\) be the Hilbert–Schmidt projection onto \(\mathcal T\). Set
\[
X_A=\frac{\Pi\widehat A}{\|\Pi\widehat A\|_{\rm HS}},\qquad
X_Q=\frac{\Pi\widehat Q-\langle\Pi\widehat Q,X_A\rangle X_A}
{\|\Pi\widehat Q-\langle\Pi\widehat Q,X_A\rangle X_A\|_{\rm HS}}.
\tag{3.5}
\]
When the two projected covectors are independent, both denominators are nonzero. These definitions construct witnesses in the independently fixed domain; they do not select a smaller domain to force an entropy law.

**[N]** The common statistical implementation finds constraint rank three, and the projected \(A,Q\) Gram matrix is
\[
\begin{pmatrix}
820.36590477&-623.26329763\\
-623.26329763&488.76155894
\end{pmatrix}.
\tag{3.6}
\]
Its eigenvalues are \(9.62381317\) and \(1299.50365054\), so the recorded macroscopic response rank is two. The real Hermitian tangent dimension \(512^2-3=262141\) is separately reported; it is not used as a substitute for the rank-two geometric check.

| Common physical direction | \(d\langle V\rangle\) | \(d\langle A\rangle\) | \(d\langle Q\rangle\) |
|---|---:|---:|---:|
| \(X_A\) | 0 analytically; numerical \(1.42\times10^{-14}\) | 28.6420303884 | −21.7604439760 |
| \(X_Q\) | 0 analytically; numerical \(2.98\times10^{-13}\) | 0 analytically; numerical \(4.55\times10^{-13}\) | 3.9044381034 |

**[D/N]** These are integrable two-sided state paths, not just formal derivatives. Both have Hilbert–Schmidt norm one, hence operator norm at most one. With \(m=\lambda_{\min}(\sigma)>0\),
\[
\rho_X(t)=\sigma+tX,\qquad |t|\le m/4
\quad\Longrightarrow\quad
\rho_X(t)\ge(3m/4)I .
\tag{3.7}
\]
Normalization, energy and mean volume remain constant along the entire ideal affine path because those constraints are linear. Here \(m=6.1837171945\times10^{-5}\), and the tested step is \(1.5459292986\times10^{-5}\). The analytic positivity bound is \(4.6377878959\times10^{-5}\); all directly evaluated endpoint eigenvalues are positive. Floating-point constraint errors are recorded, rather than described as exact numerical zeros.

**[O]** This is fixed *expected recorded* volume with changing distributions/coherences, not a continuously deforming sharp tetrahedral geometry. It is not a physical realization of the smooth condition \(\delta R^{(3)}_{\rm spec}\ne0\) on an established common spectral–modular metric. The variable \(Q\) is a branch-integrated Regge diagnostic, and (3.3) prevents replacing it by the full measured service valuation. These distinctions limit the claimed progress even though the affine paths are physical states under the declared preparation access.

**[N/O]** The same paths already fail the desired entropy mechanism. Along \(X_A\), the geometric-control and matter entropy slopes are approximately \(-2.85304328\) and \(2.77255306\); along \(X_Q\), they are \(-0.06880404\) and \(0.13176398\). The corresponding sums are \(-0.08049022\) and \(0.06295993\). They use the same interacting reference and literal marginals. Report 04 supplies the stronger full-domain and coefficient-independent obstruction; a ratio along one path is not an area law.

The path construction and values come from [reproduce_statistics.py](code/reproduce_statistics.py) and [statistics_diagnostics.json](data/statistics_diagnostics.json), independently owned by the statistical investigation. This report reads those outputs and implementation; it does not add a second reference or rerun an old model.

## 4. Required flat-ball control, kept separate from the hardware

**[D]** For the supplied Euclidean ball \(B_\ell\), let
\[
f(r)=\frac{r^2-3\ell^2/5}{L^2},\qquad h_\varepsilon=e^{2\varepsilon f}h_0 .
\]
Since the ball average of \(r^2\) is \(3\ell^2/5\),
\[
\delta V=3\int_Bf=0,\qquad
\delta R=-4\Delta f=-\frac{24}{L^2}.
\]
At the boundary \(f(\ell)=2\ell^2/(5L^2)\), giving
\[
\delta A=2(4\pi\ell^2)f(\ell)
=\frac{16\pi\ell^4}{5L^2}.
\tag{3.8}
\]
The independent integral
\[
\int_B\frac{\ell^2-r^2}{2\ell}\,dV=\frac{4\pi\ell^4}{15}
\]
therefore yields \(-\frac12\int_Bw_B\delta R=16\pi\ell^4/(5L^2)\), as required.

**[D]** Exact nearby fixed-volume metrics can be constructed by
\[
h_{\boldsymbol t}=e^{2u_{\boldsymbol t}}h_0,\quad
u_{\boldsymbol t}=t_1f_1+t_2f_2+
\frac13\log\frac{V_0}{\int_Be^{3(t_1f_1+t_2f_2)}dV_0},
\]
where \(f_1=f\) and \(f_2=(r^4-3\ell^4/7)/L^4\). Their first scalar-curvature profiles are independently constant and proportional to \(r^2\). The quadratic direction gives (3.8), while the quartic direction gives \(\delta A=32\pi\ell^6/(7L^4)\). The exact normalization has zero first derivative because both profiles have zero mean. This is an analytic geometric family, not a preparation supplied by the quantum network.

**[N]** The [flat-ball implementation](code/reproduce_flat_ball.py) and [data](data/flat_ball_benchmark.json) verify these constants, exact volume normalization and second-order finite-difference convergence at \(\ell=1.3,L=1.7\). The quadratic area slope is \(9.9351726261\), the quartic slope \(8.2997734741\). Pure boundary displacement of a round flat sphere gives \(\delta A=(2/\ell)\delta V\), hence no first-order area signal at fixed volume. That control distinguishes metric variation from boundary motion.

**[O]** The frozen finite system has neither an independently reconstructed round ball nor a modular radius/lapse nor a controlled refining continuum. The analytic control cannot supply these absent physical premises. In particular it is not combined with the statistical paths to claim a gravitational realization.

## 5. Scientific conclusion and reproduction

**[D/R/N]** What passes: native state-dependent service prices; genuine singleton completion; full normalized shared-face agreement; a connected piecewise Euclidean three-ball reconstructed from pairs in every record; correctly normalized interior/boundary Regge geometry; and two independent, positive, fixed-energy/fixed-mean-volume recorded-observable paths.

**[O]** What fails first: complete local Euclidean generator identification, with the exact positive solid-angle discrepancy (3.2). Its curvature consequence is (3.3). The remaining missing smooth metric, common modular localization and statistical compensation are not repaired by the wire-Gram diagnostic. This architecture therefore does not attain cumulative X1–X6.

**[N]** Running [reproduce_geometry.py](code/reproduce_geometry.py) generates 553 distinct passing named checks: 484 numerical, 68 exact indexing/topological/algebraic checks, and one frozen-hash check. The exact geometric obstruction is proved analytically; the numerical checks independently exercise every frozen record. All outputs remain inside WP-X, and prior packages are read-only.
