# Regional modular charges in the cyclic BCC vacuum

The original two-station BCC quotient has eight Wilson links, an antiperiodic twist in the \(x\) direction, and four occupied fermions among eight orbitals. Retain all 70 matter configurations. The region contains the four matter orbitals at the first station and the ends of its physical frames. Entropies use natural logarithms. A derivative is per unit parameter of its specified anti-Hermitian generator. The archived inputs supply the Wilson matrices and the even block of the three-angle cyclic rotor. [Original construction](../../../statistical-mechanics/statistical-foundation/cyclic/README.md)

## The exact split

Write \(w\) for a binary word of absolute endpoint momenta and \(m(w)\) for its number of nonzero entries. The zero total charge and independent even reflection of each physical frame give \(2^{m(w)}\) equally weighted signed records. Let \(A_w\) be the \(16\times16\) matrix of complex amplitudes for left and right matter occupations. Define \(p_w=\mathrm{tr}(A_w A_w^\dagger)\) and \(\sigma_w=A_w A_w^\dagger/p_w\). Tracing out the right station leaves one block \(p_w\sigma_w/2^{m(w)}\) for each signed record. Orthogonality of the unobserved partner momenta gives this block structure without a measurement.

With \(\rho_M=\sum_w p_w\sigma_w\) and actual signed momentum record \(r\), the regional modular generator acts by

\[
 K_B|_r=K_R(r)+K_{M|w},\qquad
 K_R(r)=-\log p_w+m(w)\log 2,\qquad K_{M|w}=-\log\sigma_w .
\]

Thus \(K_B=K_R+K_M+K_{\rm corr}\), where \(K_M=-\log\rho_M\) and \(K_{\rm corr}|_r=K_{M|w}-K_M\). All three operators refer to the same unperturbed state. The expectation of \(K_{\rm corr}\) is \(-I(R:M)\). Along a differentiable family of faithful regional states their fixed-operator slopes are \(dS(R),dS(M),-dI(R:M)\), respectively. Positive spectra on every tested charge record permit logarithms without a spectral floor. The modular transformation of a matter observable is exactly controlled by the regional record, \(O(s)|_r=e^{isK_{M|w}}Oe^{-isK_{M|w}}\). For product matter–frame statistics every record induces the same action. [First law of entanglement](https://arxiv.org/abs/1305.3182)

The matter marginal \(K_M\) requires an independent identification with integrated physical stress. The conformal vacuum in a ball supplies one case where it holds. The present single-station cut supplies a finite-region operator and cannot resolve the conformal boost profile. [Casini, Huerta and Myers](https://arxiv.org/abs/1102.0440)

## Physical frames shared across ports

Group the eight existing ports into banks \(g\). A bank owns one cyclic coordinate at each station. Every port in it reads the same relative frame \(C_g\). Sharing reduces the number of physical endpoint pairs while preserving all eight Wilson matrices. Ports \(i,i+4\) correspond to the two site origins and the same directional label in the original enumeration. The grouping is an architectural choice. Keep \(t=0.3\) per physical frame and the original pricing and hopping rules. Divide each frame's kinetic energy equally among its ports when defining a local normal source. This choice gives

\[
 H=H_W+\gamma\sum_g[tD_g+C_g h_g],\qquad
 h_g=\sum_{e\in g}h_e,\qquad
 H_e=(1+\gamma C_g)h_e+\gamma tD_g/|g|.
\]

Let \(f_g=|g|^{-1}\sum_{e\in g}f_e\), \(h_g[f]=\sum_{e\in g} f_e h_e\) and \(Y_f=[H,\sum_e f_e H_e]\). Commutativity of the \(C_g\) gives the exact identity

\[
 [Y_f,C_g]=\gamma^2t[[D_g,C_g],C_g](h_g[f]-f_g h_g).
\]

For the tangent \(Y_f|\Omega\rangle\) the price derivative is \(d\langle C_g\rangle=\langle[C_g,Y_f]\rangle\). Each independent one-port bank cancels identically. An independent on-site Wilson mass probe \(M=\psi_A^\dagger\beta\psi_A\) obeys \([[H,M],C_g]=0\) for every grouping because \([H,M]=\sum_e(1+\gamma C_{g(e)})[h_e,M]\). It preserves every joint price statistic even when normal sources move prices.

One frame shared by all ports provides an exact control. Here \(H=(1+\gamma C)H_W+\gamma tD\). At the tested \(0<\gamma<1\), \(1+\gamma C\) is positive definite. The variational principle then gives a strictly increasing rotor ground energy as a function of the electronic energy. The state factorizes into the filled sea and its selected rotor. Each factor remains entangled across the two stations. Here \(K_{\rm corr}=0\) exactly. All edge expectations in the bare sea agree, so all normal vacuum price slopes vanish even when the operator commutator moves the ground vector.

## Measured modular slopes

For the original eight independent frames and \(\gamma=0.008\), the following are derivatives of the **regional** generator. The completion sign used in the earlier pure-vacuum calculation is the opposite one.

| Tangent | Matter \(dS_M\) | Endpoints \(dS_R\) | Correlation \(-dI\) | Full \(dS_B\) |
|---|---:|---:|---:|---:|
| \([D_0,C_0]\Omega\) | \(5.3\times10^{-17}\) | 0.5271949720 | \(2.9\times10^{-13}\) | 0.5271949720 |
| \([D_0,C_0]h_0\Omega\) | \(-7.24446\times10^{-5}\) | −0.2947140731 | \(3.62\times10^{-11}\) | −0.2947865176 |
| \([H,M]\Omega\) | 3.4694485944 | \(3.59300\times10^{-6}\) | \(-3.24\times10^{-11}\) | 3.4694521874 |

The single-frame squeeze leaves the entire matter marginal unchanged by invariance of the partial trace. In the assisted experiment the matter term is measurable at finite \(\gamma\), while the endpoint term accounts for most of the modular response. In contrast the mass commutator has an order-one matter slope with every price statistic fixed. The endpoint charge probabilities and the cosine prices are different observables, so an endpoint modular slope can survive a price-preserving pulse.

The bare free sea fixes a physical reference for \(K_M\) in this cut. The diagonal site block of the negative-energy single-particle projector is \(P_A=(I-\beta/\sqrt5)/2\). Taking \(\log[(I-P_A)/P_A]\) gives \(K_M^{(0)}=2\,\mathrm{artanh}(1/\sqrt5)\,M+\mathrm{const}\), a fixed coefficient of \(0.96242365\). In the eight-frame interacting vacuum, the standard deviation of \(K_M-K_M^{(0)}\) divided by that of \(K_M\) is \(3.440\times10^{-4}\) at \(\gamma=0.25\) and \(5.267\times10^{-7}\) at \(\gamma=0.008\). In the single shared-frame control the same bare operator is exact. This is an identification with a particular site bilinear on the twisted torus. Its coefficient depends on the finite-region vacuum covariance.

## Temporal sources in the shared architectures

The table gives the numerical rank of the matrix \(A_{ge}=\partial_{Y_e}\langle C_g\rangle\) at \(\gamma=0.25\), its largest absolute entry, and the Euclidean norm of the modular response restricted to its kernel. The adaptive threshold is \(\max(10^{-11},10^{-7}s_{\max})\), where \(s_{\max}\) is the largest singular value. The five shared partitions were compared exploratorily. The eight independent edge weights include signed port profiles on this quotient, a larger set than smooth continuum lapse functions.

| Partition (port labels) | Rank | \(\max \lvert A_{ge}\rvert\) | \(\|\partial K_B\vert_{\ker A}\|\) |
|---|---:|---:|---:|
| Independent links | 0 | \(2.8\times10^{-16}\) | \(6.6\times10^{-14}\) |
| Opposite pairs \(\{i,i+4\}\) | 0 | \(4.1\times10^{-16}\) | \(2.5\times10^{-13}\) |
| One common frame | 0 | \(4.9\times10^{-16}\) | \(3.3\times10^{-15}\) |
| \(\{0,1,2\},\{3,4,5,6,7\}\) | 2 | \(2.36\times10^{-5}\) | \(4.02\times10^{-5}\) |
| \(\{0,1,4\},\{2,3,5\},\{6,7\}\) | 2 | \(4.70\times10^{-5}\) | \(1.07\times10^{-4}\) |
| \(\{0,1,2,4\},\{3,5,6,7\}\) | 2 | \(3.84\times10^{-5}\) | \(2.6\times10^{-14}\) |

For the three-plus-five partition, edge 2 alone gives \(d\langle C_{\{0,1,2\}}\rangle=+2.36219\times10^{-5}\) for the bank containing that edge and \(dS_B=-1.28404\times10^{-4}\). For a clean comparison choose the zero-mean unit profile \(f=(-5,-5,-5,3,3,3,3,3)/\sqrt{120}\). This follows entirely from the two bank sizes and is constant on each bank. The commutator formula proves that this profile preserves the **entire joint price distribution** at every flow time. Its modular response remains nonzero.

| \(\gamma\) | Matter \(dS_M\) | Endpoints \(dS_R\) | Correlation \(-dI\) | Full \(dS_B\) |
|---:|---:|---:|---:|---:|
| 0.25 | \(-6.56951\times10^{-5}\) | \(1.06026\times10^{-4}\) | \(-1.55027\times10^{-7}\) | \(4.01760\times10^{-5}\) |
| 0.08 | \(-2.07904\times10^{-5}\) | \(1.11494\times10^{-5}\) | \(-2.22834\times10^{-9}\) | \(-9.64328\times10^{-6}\) |
| 0.025 | \(-6.49072\times10^{-6}\) | \(1.09985\times10^{-6}\) | \(-2.08111\times10^{-11}\) | \(-5.39089\times10^{-6}\) |
| 0.008 | \(-2.07714\times10^{-6}\) | \(1.12993\times10^{-7}\) | \(-1.14\times10^{-13}\) | \(-1.96415\times10^{-6}\) |

An independent dense calculation expands every signed endpoint momentum, exponentiates the fixed generator and differences the three entropies. Its largest discrepancy across these four rows is \(1.0\times10^{-12}\) nats per unit pulse. The smallest correlation derivative in the table is below this cross-check's resolution. At modular time \(s=1/4\), measure the RMS difference between the full and marginal modular actions on \(O=\psi_A^\dagger\alpha_x\psi_A\), weighting by the reference density and dividing by the reference standard deviation of \(O\). The relative differences across the rows above are \(1.1171\times10^{-4},1.6275\times10^{-5},1.8106\times10^{-6},1.9340\times10^{-7}\). The on-site mass probe gives agreement within roundoff. This second observable resolves the conditional matter action that the mass probe misses. [Independent finite-unitary check](confirm.py) · [Verification data](confirm.json)

The asymmetric four-plus-four partition shows no resolved modular variation in the mean-price nullspace within this finite set of normal sources. Its mass commutator still gives a matter slope of \(4.30161\) at fixed prices. A fitted linear map in a small source family would not establish a geometric area functional, the normalization of a boost, or the gravitational equation.

## Reproduction and scope

Run **python investigations/gravitation/boundary-charges/modular/charges.py** at the workspace root. The solver diagonalizes each joint Hamiltonian and compares the original signed total derivatives and total entropy with the archived calculation. Independent SVDs of the matter, endpoint and full cuts check all three modular slopes under an exactly exponentiated assisted-edge pulse. The code evaluates the temporal price commutator directly on the state and by the derived formula. It uses a Euclidean unit norm on the eight lapse weights and an SVD of the measured price-response matrix to identify directions that preserve the mean prices. Such a profile is a diagnostic constructed from measured responses. A fresh application of its generator checks the cancellation.

All 24 runs completed. The largest ground-vector residual was \(6.80\times10^{-12}\), the largest assisted-pulse difference between the split and the finite differences was \(5.28\times10^{-12}\), and the largest change relative to the rerun original archived full observables was \(6.92\times10^{-9}\). The smallest conditional matter eigenvalue over all records and runs was \(0.00579\). Run **python investigations/gravitation/boundary-charges/modular/confirm.py** after the first solver for the independent finite bank-contrast and modular-flow checks.

The shared calculations are in the all-even, zero-frame-charge, half-filled sector. For the original eight-frame system previous work certified vacuum uniqueness over the other charge and filling sectors. The same first-order argument selects the zero-charge product in the weak-modulation limit for positive grouped occupied-band locking energies. The shared finite-coupling calculations report lowest-state candidates in the specified sector along with eigenvalue residuals. The two-site quotient measures no infrared wavelength, extended-ball shape, or observer-normalized stress integral. [Solver](charges.py) · [Numerical archive](charges.json)

