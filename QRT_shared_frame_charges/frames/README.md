# Shared station frames and regional modular charges

A physical delay at one station changes both the neighboring transfer prices and the matter and frame modular expectations. A staggered delay gives a sharper test. At first order it changes the local energy and the regional modular expectation while every single-edge price distribution stays fixed. The joint distribution across edges changes. Both effects occur with both Wilson spin polarizations occupied.

## Station Hilbert space and lapse

Put one compact angle at each BCC station. The relative phase is $U_{xy}=U_x^\dagger U_y$, so $U_{xy}U_{yz}=U_{xz}$, and $C_e=\mathrm{Re}\,U_{xy}$. Each station translation acts oppositely on incoming and outgoing phases. This is an explicit choice of microscopic composition. Each Wilson hopping and its endpoint Wilson counterterms use the same amplitude $A_e=1+gC_e$. The independent spin-averaged squared transfer experiment measures $J_e=\sqrt{\langle A_e^2\rangle}$. All computations fix $g=1/4$, $r_W=1/2$, and $T_x=0.075L_x^2$, except for the decoupled control $g=0$. Units have $\hbar=1$. No entropy or curvature measurement fixes these parameters.

Let $h_e$ contain the fermionic terms of edge $e$. We assign each onsite kinetic term to its own clock and divide the shared bond energy symmetrically between its two identical endpoints. Then

\[
H=\sum_xT_x+\sum_e A_e h_e,\qquad
H[f]=\sum_x f_xT_x+\sum_{e=(xy)}\bar f_e A_e h_e,\qquad
\bar f_e=(f_x+f_y)/2.
\]

For the commutator pulse $Y=[H,H[f]]$, take $\psi(s)=e^{sY}\Omega$. Using the commutativity of the diagonal angles gives the exact operator identity

\[
[Y,C_a]=\sum_x\sum_{e\ni x}(\bar f_e-f_x)[[T_x,A_e],C_a]h_e .
\]

To derive it, commute each kinetic term with each bond in both orders and collect their two lapse weights. The matter-matter term is a sum of $A_e A_b[h_e,h_b]$ and commutes with every $C_a$. Kinetic terms commute with each other. Only sites shared by $a,e$ contribute. For a continuous rotor $T_x=L_x^2/(2I)$ the double bracket is $-g(\partial_x C_e)(\partial_x C_a)/I$. This latter differential identity requires the continuum rotor. The simulations evaluate the exact finite cyclic double bracket, whose action on the occupied vacuum agrees with the direct commutator to $3\times10^{-15}$ in the one-spin runs. The derivative of an expectation is $\partial_s\langle C_a\rangle=-\langle[Y,C_a]\rangle$.

## BCC quotient, occupied state, and readouts

Use integer BCC coordinates with nearest displacements $(\pm1,\pm1,\pm1)$ and periods $(4,2,2)$. In this quotient four stations form a ring, with four parallel physical ports leading to each adjacent station. A common station angle forces those four ports to have the same amplitude. Summing the four Wilson blocks on the bundle $x\to x+1$ gives $e^{i\pi/4}(i\alpha_x-r_W\beta)/2$ and $r_W\beta/2$ at each endpoint. The twist is antiperiodic along $x$, periodic along $y,z$. The transverse Dirac terms cancel on this quotient. The two remaining Clifford matrices give two identical two-component spin copies. Fermions occupy four of eight orbitals in **each retained copy**. At zero coupling this fills the negative-energy band. At finite coupling we diagonalize the coupled rotor–fermion Hamiltonian in the stated particle-number and zero global cyclic-charge sector. Its lowest vector includes the entanglement produced by the interaction. A global frame orbit is restored before any spatial partial trace. We make no selection claim about other charge or filling sectors.

For one spin copy we keep $d=3,5,7,9$ equally spaced angles per station, with Fourier kinetic eigenvalues $0.075m^2$. For both copies $d=3$ gives $3^3\binom84^2=132300$ coupled states in the diagonalization. The second copy shares the same four rotors. The one-copy region is either one station or two neighboring stations. The two-copy region is station 0. In each case the subsystem contains **all** local fermion modes retained by the calculation and the physical station frame. After tracing the complement with the appropriate fermion reorderings, compute $K_X=-\log\rho_X$ on its support and $\delta K_X=2\operatorname{Re}\langle Y\Omega|K_X|\Omega\rangle$. The joint, matter, and frame reduced density matrices are calculated separately. The correlation contribution is $\delta K_{CM}-\delta K_C-\delta K_M=-\delta I(C:M)$. All tabulated responses are first derivatives per unit commutator parameter $s$.

The endpoint energy $H_0=H[\mathbf1_{x=0}]$ is an independently measured microscopic energy. A symmetry-averaged eight-port station has scalar gain $j_x=(J_{x-1}+J_x)/2$; its transverse proper area per unit material area is $j_x^{-2}$. All four $J_e$ are equal in the reference state. An alternating pulse therefore fixes both the reconstructed metric and every reconstructed regional volume to first order. This is a finite station or slab experiment. It cannot measure the ball stress kernel of a three-dimensional conformal vacuum.

## Measured slopes

Here the adjacent bundle joins 0 to 1. “Local” uses $f=(1,0,0,0)$, and “alternating” uses $f=(1,-1,1,-1)$. Results use the one-station region at 0. Zeros for the alternating rod are symmetry predictions.

| Spin copies | Angles | Pulse | $\delta J_{01}$ | $\delta K_{CM}$ | $\delta K_M$ | $\delta K_C$ |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 3 | Local | 0.000205016 | −0.192483 | −0.195118 | 0.00262886 |
| 1 | 3 | Alternating | 0 | 0.00529651 | 0.000008674 | 0.00529281 |
| 1 | 5 | Local | 0.000649159 | −0.166438 | −0.181946 | 0.0154413 |
| 1 | 5 | Alternating | 0 | 0.0319757 | 0.000023620 | 0.0319651 |
| 1 | 7 | Local | 0.000527739 | −0.163115 | −0.177365 | 0.0141931 |
| 1 | 7 | Alternating | 0 | 0.0300379 | 0.000019052 | 0.0300306 |
| 1 | 9 | Local | 0.000524954 | −0.163086 | −0.177300 | 0.0141583 |
| 1 | 9 | Alternating | 0 | 0.0299767 | 0.000018960 | 0.0299694 |
| 2 | 3 | Local | 0.000202497 | −0.388601 | −0.391169 | 0.00256664 |
| 2 | 3 | Alternating | 0 | 0.00514854 | 0.000006592 | 0.00514575 |

For both copies the local and alternating pulses give $\delta\langle H_0\rangle=0.0820130$ and $0.00347691$, respectively. The two pulses have opposite signs for the matter modular derivative despite the common sign for this energy. A nonzero microscopic energy derivative and a regional Schmidt response alone do not identify the diamond stress charge. At $d=5$ with one copy, the adjacent local gain increases and the two distant gains decrease by the same magnitude. The corresponding station transverse area derivative is $-0.000739811$. The full two-site entropy derivative for this pulse is zero to numerical accuracy, underscoring the dependence on the region.

Reflection about any one bundle interchanges its endpoints, leaves its cosine fixed, and reverses the staggered source. The twist $\pi$ is invariant under reversal up to a fermion gauge change. The homogeneous ground state has this symmetry. Thus every function of a single-edge cosine has zero staggered slope. The operators still move, and correlations between different edges can respond. With both spins the half-sum of absolute derivatives of the probabilities of the **joint** cosine record is $0.00508649$. This distinction rules out a linear relation to the reconstructed RMS-rod area on the tested perturbations while leaving room for observables built from correlations of several edges. The alternating pulse is a lattice-scale mode.

There is a stronger independent control. For a matter-only one-body source $M$, $Y_M=[H,M]=\sum_e A_e[h_e,M]$ commutes with every instantaneous angle measurement, hence preserves its entire joint distribution at any pulse amplitude. For $M=\psi_0^\dagger\beta\psi_0$ the measured joint speed is $1.7\times10^{-16}$ with both spins and $\delta K_{CM}=3.569668$. This externally available local mass source is distinct from a source generated by the native clock lapse. The uniform lapse gives zero response identically. At $g=0$ all single-edge transfer gains are constant; the local delay still acts on the fermions.

The common station action removes the independent-link commutator obstruction for generic lapses. The unequal responses above persist even after frame sharing. Neither angular-grid refinement nor inclusion of the second occupied spin copy identifies an observer-independent entropy coefficient, an unscreened curvature susceptibility, or a Lorentzian stress generator for the complete algebra.

## Reproduction

Run these commands from this folder with Python, NumPy, SciPy and threadpoolctl. They write the named JSON outputs alongside the scripts. The first four nonzero-coupling files record three region choices, every bundle slope, the norms of the commutators on the ground state, all three modular charges, and their correlation correction.

```powershell
python station.py
python station.py --angles 5
python station.py --angles 7
python station.py --angles 9
python station.py --coupling 0
python two_spin.py
python check_full_basis.py
```

The single-copy outputs are `station_d{angles}_g{coupling}.json`. The full-spin output is `two_spin_d3.json`. The eigensolver residual is below $2\times10^{-14}$ in the one-copy runs and $1.2\times10^{-12}$ for two copies. Physical size, transverse momenta and the full-spin angular cutoff remain finite.

The independent check in `full_basis_check.json` opens all global angular charge sectors at fixed one-copy half filling and three angle points. Its ground energy agrees with the zero-charge calculation within $1.8\times10^{-15}$. Its gap to the next state is $9.29\times10^{-5}$, so the much larger excitation gap reported in the main JSON belongs specifically to the neutral sector. Directly exponentiating the two pulse operators and differencing the actual gain and three reduced entropies at $s=\pm10^{-4}$ reproduces the analytic slopes within $7.5\times10^{-11}$.
