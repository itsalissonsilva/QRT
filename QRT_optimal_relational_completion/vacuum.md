# What selects an extension at a pure vacuum?

Consider a finite regulated physical sector with a specified native Hamiltonian \(H\). It can include interactions across the cut. The matter receiver measures Hermitian records \(A_i\) in its algebra. When its entire marginal is fixed, take a real basis of all independent observables of that algebra modulo the identity. The record of a state is \(a_i(\rho)=\operatorname{Tr}A_i\rho\). Every extension uses the same physical sector, record and original-energy budget. A volume prescription, if used, must be supplied by the physical protocol. No area meter enters the selection below.

## 1. A preparation which solves the global optimization exactly

Apply a native, static matter control \(B=\sum_i\lambda_i A_i\). Prepare the nondegenerate ground state \(\psi_B\) of \(H-B\) and measure its matter record and **original** energy \(E_B=\langle H\rangle_{\psi_B}\). Any density matrix with the same record and \(\langle H\rangle\le E_B\) obeys
\[
 \operatorname{Tr}(H-B)\rho\ \le\ E_B-\langle B\rangle_{\psi_B}
 =\inf\operatorname{spec}(H-B).
\]
Equality is forced. Therefore \(\rho=|\psi_B\rangle\langle\psi_B|\). The maximum of global entropy \(F_M^*\) is zero, and optimized exterior conditional entropy equals \(-S(\rho_M)\) exactly for this preparation. This proof also applies to a unique, normalizable ground state without a gap given a well-defined finite-energy variational problem. Degeneracy restricts support to the lowest eigenspace and can leave many extensions. At finite gap \(\Delta_B\), a native energy tolerance \(\varepsilon\) and error \(|\delta\langle B\rangle|\le\varepsilon_B\) give \(1-\langle\psi_B|\rho|\psi_B\rangle\le(\varepsilon+\varepsilon_B)/\Delta_B\).

If the source is in two overlapping receivers, both full completion optimizations select exactly the same prepared state at this budget. A sum of independently controlled sources can similarly be certified by a receiver covering their union. A patch that drops part of the source can lose this certificate. Global agreement for these preparations makes no factorization assumption about unobserved seam correlations and does not imply that two independent local recovery channels can produce the joint optimum.

This is a physical protocol when the matter fields can be applied and the biased ground state can be prepared, for example by adiabatic switching along a gapped path. In a gapless field theory adiabatic preparability requires its own control. Turning the source off and freely evolving can change the state. The same one-preparation argument at finite temperature uses the Gibbs state of \(H-B\). For fixed native energy and fixed source expectation, the relative entropy to that Gibbs state is exactly its entropy advantage over a feasible competitor. Constrained extrema and their source dual have established antecedents in density-functional theory. [Levy](https://pmc.ncbi.nlm.nih.gov/articles/PMC411802/) · [Mermin](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.A1441)

## 2. Selection with a genuine excess-energy allowance

Suppose the unique vacuum \(|0\rangle\) has native energy \(E_0\) and gap \(\Delta>0\) in the specified finite sector. Let \(Q=1-|0\rangle\langle0|\), let \(D=Q(H-E_0)Q\) restricted to its positive support, and let \(q_i=Q A_i|0\rangle\). Prescribe a smooth matter record \(a(s)=a(0)+s b+O(s^2)\). All density matrices in the sector satisfying these records and the native mean-energy cap \(E_0+e s^2+O(s^3)\) are admissible. The same conclusions below hold for energy equality because the matching lower construction attains it. Smoothness through the orders used is understood. Extra affine budgets can enter as additional records when regular. Restricting the competitors to a single unitary orbit or to a fixed-rank family changes the entropy problem.

Assume the real matrix
\[
 \chi_{ij}=2\,\mathrm{Re}\langle q_i,D^{-1}q_j\rangle
\]
is nonsingular after removing exact affine record redundancies. This is a physical response test. For a full marginal of full Schmidt rank in an unrestricted bipartite space the first differential of the marginal map is surjective. Additional conserved sectors can change the rank. A nontrivial record with zero linear response must be checked at its first nonzero order; deleting it can change the optimization.

Define
\[
 \xi_* =D^{-1}\sum_i q_i(\chi^{-1}b)_i,\qquad
 e_*=\langle\xi_*,D\xi_*\rangle=\tfrac12 b^\mathsf{T}\chi^{-1}b.
\]
For the real tangent map \((L\xi)_i=2\mathrm{Re}\langle q_i,\xi\rangle\), this is the unique least-native-energy vector with \(L\xi=b\). Every other coherent lift is \(\xi_*+z\) with \(Lz=0\), and its quadratic cost is \(e_*+\langle z,Dz\rangle\). The derivative of the physical ground state of \(H-s\sum_i(\chi^{-1}b)_i A_i\) is \(\xi_*\) in the phase convention \(\langle0|\xi_*\rangle=0\).

**Pure-reference entropy selection theorem.** For \(e>e_*\), let \(c=(e-e_*)/\Delta\) and let \(g_1\) be the multiplicity of the first native gap within the sector. Then the maximum global entropy has the two-term expansion
\[
 F_M^*(s)=c\,s^2\,[|\log s^2|+1+\log(g_1/c)]+o(s^2).
\]
Every entropy-maximizing state has the trace-norm expansion
\[
 \rho_M^{\rm opt,global}(s)
 =|0\rangle\langle0|+
 s\big(|\xi_*\rangle\langle0|+|0\rangle\langle\xi_*|\big)+o(|s|).
\]
Thus the actual entropy optimum at a slack energy budget and the independently prepared weak matter-source ground state predict the same first-order records. The static source and possible environment for preparing the state are physical inputs. The entropy program by itself does not force a closed apparatus after an arbitrary pulse to re-equilibrate.

**Proof.** The ground state \(\phi(\lambda)\) of \(H-\sum_i\lambda_i A_i\) is smooth near the isolated simple vacuum. Differentiating the eigenequation gives \(Q\partial_i\phi(0)=D^{-1}q_i\). Its record Jacobian is \(\chi\). The inverse function theorem supplies a smooth local potential \(B_s\) giving the *exact* target \(a(s)\), with \(\phi_s=|0\rangle+s\xi_*+O(s^2)\). By section 1 this is the minimum-energy extension, and its native energy is \(E_0+e_*s^2+O(s^3)\). This also establishes infeasibility at \(e<e_*\).

Define \(K_s=H-B_s-E_{\min}(H-B_s)\). Every feasible state gives \(\operatorname{Tr}\rho K_s\le d_s=(e-e_*)s^2+O(s^3)\). For \(\beta_s=\Delta^{-1}\log[g_1/(cs^2)]\), use the Gibbs upper bound
\[
 S(\rho)\le \beta_s d_s+\log Z_s,\qquad Z_s=\operatorname{Tr}e^{-\beta_s K_s}.
\]
There are \(g_1\) excitation energies \(\Delta+O(s)\). All others remain separated from \(\Delta\). Thus \(\log Z_s=cs^2+o(s^2)\), and the upper bound has the stated expansion.

For the matching lower bound take the normalized projector \(\pi_1\) onto the original first excited eigenspace. Choose a smooth weak-source ground state \(\phi(s,t)\) with record \([a(s)-t a(\pi_1)]/(1-t)\) by the same inverse function theorem. The candidate \((1-t)|\phi(s,t)\rangle\langle\phi(s,t)|+t\pi_1\) then has the exact target record. The derivative of its native energy in \(t\) at \(s=t=0\) equals \(\Delta\). Choosing \(t=cs^2+O(s^3)\) by the implicit function theorem attains the exact energy budget. Its ground vector has projection \(O(s)\) in norm on the first-gap subspace. Diagonalizing the mixture in the span of that projection and its orthogonal component gives \(g_1-1\) eigenvalues \(t/g_1\), one \(t/g_1+O(ts^2+t^2)\), and the remaining large eigenvalue. Its entropy is \(h_2(t)+t\log g_1+o(s^2)\). This matches the upper bound including the term of order \(s^2\).

For any maximizer the relative entropy to \(e^{-\beta_sK_s}/Z_s\) is bounded above by the now \(o(s^2)\) gap between these bounds. Pinsker's inequality gives trace-norm distance \(o(|s|)\). The comparison Gibbs state itself differs from \(|\phi_s\rangle\langle\phi_s|\) by \(O(s^2)\) in trace norm, proving the selection claim. If \(e=e_*\) and the data are feasible, the budget above \(\langle H\rangle_{\phi_s}\) is \(o(s^2)\). The gap of \(K_s\) then implies \(o(|s|)\) trace distance from \(\phi_s\) for every feasible extension. The positive-slack entropy expansion applies only to \(e>e_*\). \(\square\)

For fixed matter and additional measured frame records suppose both optimizations are regular in the same physical sector and the energy allowance exceeds both minima. Write their energy-minimizing vectors as \(\xi_M,\xi_{MR}\). The nested global-entropy slack from the previous package now satisfies the singular-vacuum counterpart
\[
 \lim_{s\to0}\frac{F_M^*(s)-F_{MR}^*(s)}{s^2|\log s^2|}
 =\frac{e_{MR}-e_M}{\Delta}
 =\frac{\|\xi_{MR}-\xi_M\|_D^2}{\Delta}.
\]
This result differs in scaling from the finite faithful Hessian. When the regulator fixes the matter marginal and it has a finite-entropy first law, \(F_M^{*\,\prime}(0)=0\) still gives \(C_M'=-\operatorname{Tr}K_M\dot\rho_M\). The optimizer theorem additionally identifies which geometric records that *particular* extension predicts.

## 3. The faithful limit and physical factorization

For a thermal regulator \(\sigma_\beta=e^{-\beta H}/Z\), let \(p_n\) denote its populations. The response to a calibrated native field in \(H-\lambda A_j\) is the centered Duhamel covariance multiplied by \(\beta\). In the energy basis the coefficient of a matrix-element product is \((p_n-p_m)/(E_m-E_n)\) for unequal energies and \(\beta p_n\) at equal energies. At fixed finite gap and dimension, only vacuum–excited terms survive as \(\beta\to\infty\); the susceptibility tends to \(\chi\). Fixing the native mean energy in this linearized thermal experiment takes a Schur complement of its energy covariance. Its subtraction is \(O(\beta e^{-\beta\Delta})\) and vanishes. The selected faithful lift tends to \(|\xi_M\rangle\langle0|+\mathrm{h.c.}\), and its squared Bogoliubov–Kubo–Mori norm divided by \(2\beta\) tends to \(e_M\). This order of limits first differentiates the faithful problem, then cools. The pure-reference logarithmic law above separately differentiates preparations at the singular reference.

For any independent fixed record \(O_\alpha\) used by a rod, calculate
\[
 B_{\alpha i}=2\,\mathrm{Re}\langle QO_\alpha 0,D^{-1}q_i\rangle,\qquad
 \dot o_{\alpha,\rm sel}=(B\chi^{-1}b)_\alpha .
\]
For a nonlinear reconstruction, compose this expression with the actual derivative of the meter including its square root or logarithm and any transport of the readout. These equations select the domain before testing geometry. On the independently admissible fixed-volume matter data \(b\), the requested kernel condition compares the resulting rod-response matrix with the actual matter covector \(b\mapsto-\operatorname{Tr}K_M\dot\rho_M\). Area proportionality further requires its agreement with the specific area row and the same independently calibrated \(\eta\); the kernel condition alone establishes only linear factorization through the measured strain.

A thermodynamic Lorentzian vacuum can have continuous spectrum down to zero. Existence of the susceptibility then requires infrared control of matrix-element measures with weight \(1/E\), and a normalizable differentiable ground-state vector under these sources generally requires control with \(1/E^2\) as well. The coefficient of the pure entropy expansion contains \(1/\Delta\). Its proof, the finite-dimensional entropy bound, and inversion of \(\chi\) are not uniform under a general gapless limit. Degeneracy, sector restrictions, a type III regional algebra, or an unavailable source control need separate treatment. A geometric normal deformation is a matter control in this argument only if the physical apparatus actually implements it in the measured algebra.

## 4. Independent finite-dimensional check

We solved the **global** constrained quantum entropy dual for two qubits with noncommuting matter observables. The reference has Schmidt probabilities \(0.68,0.32\) and excitation energies \(1,1.7,3.1\); the excited eigenbasis mixes the three orthogonal excitations. All three components of the first qubit's Bloch record are prescribed. The readout is \(X\) of the other qubit. This is a check of the mathematics and has no spatial interpretation. Native excess energy is \(0.35s^2\). The least-energy cost is \(0.06619950s^2\) for the matter data and \(0.08913149s^2\) when a displaced additional readout is fixed.

At \(s=0.0003\), the entropy optimizer gives frame slope \(0.1981140\) against the parameter-free prediction \(0.1980833\). Its entropy divided by \(s^2\) is \(5.245174\), against \(5.245468\) from the two-term law. Additional data give \(4.843764\) against \(4.843597\). The scaled entropy slack at this \(s\) is \(0.024743\), approaching its leading coefficient \(0.022932\) with a slow logarithmic correction. At inverse temperature 40 the independent thermal covariance calculation gives \(0.1980833354\) for the frame slope and \(0.0661994964\) for the rescaled norm. The script checks the exact Gibbs upper bound at its numerical solution, moment and energy residuals, and convergence of the coherent tangent. [Executable check](vacuum_check.py) · [Numerical record](vacuum_check.json)

