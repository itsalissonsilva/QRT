# When does the relational information functional have an equilibrium?

There is an exact conditional variational principle at fixed detector regions. It identifies two measurable correlations that can prevent stationarity. A finite quantum system realizes a strict decrease under matter–relationship energy exchange with equal and opposite first derivatives of the proposed matter and geometric terms. A second system, prepared in a faithful Gibbs state, has a nonzero first derivative even when the entire distribution of total energy is fixed. Both use the same definition of the candidate functional.

## The omitted systems

Let \(X=C_A m\) and \(Y=C_B n\) be the two complete collar outputs, with \(m=M_A,\ n=M_B\). Write \(D=M_{\mathcal B}\) for matter in the central ball. Its reduction can overlap \(X\). Define \(2E=I(X:Y)-I(m:n)\) and \(\mathcal S=S(D)+E\). At finite cutoff purify \(XY\) with \(R\), including the unobserved collar, any other systems and a purifier of the total state if needed. All entropies are in nats.

Purity gives \(I(X:Y)+I(R:Y)=2S(Y)\). Consequently
\[
 \mathcal S=S(D)+S(Y)-\tfrac12 L,\qquad
 L=I(Y:R)+I(m:n)\ge0.
\]
The first term in \(L\) is \(S(Y)+S(XY)-S(X)\), which can be measured from the two complete outputs and is independent of the purification. Choosing the outer region \(Y\) makes explicit the information it shares with omitted degrees of freedom. Exchanging \(X,Y\) gives an equally valid identity. A continuum interpretation requires the cancellations between terms to be preserved by the regulator.

Fix a reference \(\sigma\) and write \(K_D=-\log\sigma_D,\ K_Y=-\log\sigma_Y\). For faithful reference marginals, or states supported on their supports, the entropy difference identity gives
\[
 \Delta\mathcal S
  =\Delta\langle K_D+K_Y\rangle
  -D(\rho_D\Vert\sigma_D)-D(\rho_Y\Vert\sigma_Y)-\tfrac12\Delta L .
\]
Each expectation refers to its original subsystem. Assume independently specified physical Hamiltonians \(H_D,H_Y\) give Gibbs marginals at a common \(\beta\) in the reference. Then \(\Delta\langle K_D+K_Y\rangle=\beta\Delta\langle H_D+H_Y\rangle\). If allowed transformations conserve this energy on an admissible family and \(L\) is minimized at \(\sigma\) on that family, \(\sigma\) maximizes \(\mathcal S\) there. The sufficient case \(L(\sigma)=0\) requires no ansatz for the sign of \(\Delta L\). More generally the first-order residual on such transformations is exactly \(-\dot L/2\) when the derivatives exist and the two reference marginals are faithful. A nonzero constant \(L\) on the family suffices. The condition on \(L\) is directly testable from regional marginals.

Even without a minimum of \(L\), the same common-temperature and energy hypotheses give the finite bound \(\mathcal S(\rho)-\mathcal S(\sigma)\le L(\sigma)/2\), because \(L(\rho)\) and the two relative entropies are nonnegative. A small absolute \(L(\sigma)\) consequently limits the possible entropy improvement. For a macroscopic omitted collar the more relevant test may be the directional *variation* of \(L\).

These are independent hypotheses only when the physical conservation law, the spectrum-to-temperature relation and the permitted transformations have been determined microscopically. For the QRT ball, its vacuum modular weight need not be a time-translation Hamiltonian at uniform temperature. A conserved modular charge could play this role if its conservation under the admitted variations were derived. For a state-dependent moving detector, pulling back both readouts to a common output algebra permits the algebraic identity, but energy and \(L\) can both acquire derivatives from the changing readout. Fixed proper volume alone controls neither derivative.

## A coherent, energy-conserving exchange with nonzero cancellation

Put a qutrit \(M\) and a two-state geometry register \(C_A\) on the inside. Put an identical geometry qutrit \(Y=C_B\) on the outside. Here \(D=m=M,\ n\) is trivial. An independent exterior matter spectator with fixed state changes none of the responses. Both qutrits have a nondegenerate ground level \(g\) and an excited doublet \(e_1,e_2\) of common gap \(\Delta\). The inside geometry register is degenerate. The physical free Hamiltonian is \(H_0=H_M+H_Y\).

In the sector with one excitation, prepare
\[
 |\psi(p)\rangle=\sum_{i=1}^2 |i\rangle_{C_A}
 \left[\sqrt{p/2}\,|e_i,g\rangle_{MY}
       +\sqrt{(1-p)/2}\,|g,e_i\rangle_{MY}\right].
\]
At \(p=1/2\) both qutrit marginals have spectrum \((1/2,1/4,1/4)\), the Gibbs distribution at \(\beta\Delta=\log 2\). For every *pure* state in this sector \(L=0\), total energy is exactly \(\Delta\), and \(E=S(Y)\) by bipartite purity. The theorem gives \(\Delta\mathcal S=-D_M-D_Y\le0\) throughout that pure sector. Different states with identical reference marginals can attain the same maximum.

A two-qutrit resonant exchange pulse \(G=i\sum_i(|g,e_i\rangle\langle e_i,g|-|e_i,g\rangle\langle g,e_i|)\) commutes with \(H_0\). Under \(e^{-i\theta G}\) at the reference, \(\dot p=-1\). The two terms are \(S(M)=h(p)+p\log2\), \(E=h(p)+(1-p)\log2\), where \(h\) is the binary entropy. Therefore
\[
 \dot S(M)=-\log2,\qquad \dot E=+\log2,\qquad \dot{\mathcal S}=0 .
\]
The global state is stationary under \(H_0\) both before and after the pulse. The exchange fixes the nonzero tangent and is implementable on the two qutrits without access to \(C_A\). The strict maximum along this exchange results from purity, the energy sector and the common marginal Gibbs weights. Every point of the curve is an energy eigenstate, while only its midpoint in \(0<p<1\) is critical for \(\mathcal S\). This is a test of the statistical mechanism at fixed spatial registers. No curvature observable, lapse or area coefficient has been assigned to the qutrits. [Calculation and raw data](results.json)

### Independent preparation of the reference

The equal populations can be selected by a Hamiltonian with independently specified symmetries. In units of the physical qutrit gap, let \(Q=n_M+n_Y\), give each excited doublet spin \(1/2\), each ground level spin zero, and the ancilla spin \(1/2\). Prepare the ground state of
\[
 H_{\rm prep}=3(Q-1)^2+(1-\mathrm{Swap}_{MY})/2+\mathbf S_{\rm tot}^{\,2}.
\]
All terms are positive. In the single-excitation sector the even exchange eigenstate fixes the location amplitudes, and coupling the single excited spin to the ancilla in a singlet fixes their spin state. Together these conditions give a unique zero-energy state. Its qutrit marginals have ground probability \(1/2\) and probability \(1/4\) in each excited level. This is the preceding reference up to an ancilla basis change. Direct diagonalization gives a preparation gap of one and reproduces both entropy slopes. The resonant pulse conserves \(H_0=\Delta Q\) after the preparation terms are switched off. Exact conservation of \(H_{\rm prep}\) throughout the pulse would preclude leaving its unique ground state. [Preparation, exact diagonalization and pulse](preparation.py) · [Results](preparation.json)

## A full-rank Gibbs state with a nonzero residual

Use \(X=M C_A,\ Y=C_B\) with three qubits. Take \(H_M=\Delta |1\rangle\langle1|\) and \(H_C=\Delta P_t\), where \(P_t\) projects onto the triplet of the geometry pair and \(P_s\) onto the singlet. At \(\beta\Delta=2\), prepare \(\sigma\propto\exp[-\beta(H_M+H_C)]\). The geometry dimer is entangled, as certified by its negative partial-transpose eigenvalue. Both individual geometry qubits are maximally mixed. Vary the ensemble along
\[
 \rho_t=\sigma+t\left(|1\rangle\langle1|\otimes P_s
              -|0\rangle\langle0|\otimes P_t/3\right).
\]
Both signs are admissible near zero. This perturbation only transfers probability inside the total-energy-\(\Delta\) eigenspace. Every state is stationary and every total-energy measurement has the same probability law. This is an ensemble variation. A closed unitary commuting with \(H_M+H_C\) leaves the full Gibbs state invariant.

The global first law gives \(\dot S(XY)=0\). Along this path \(X\) is the product of the matter marginal with a maximally mixed geometry qubit and \(S(Y)=\log2\). Thus
\[
 \dot S(M)=2,\qquad \dot E=1,\qquad \dot{\mathcal S}=3
\]
in nats per unit probability transferred. Here \(\dot L=-2\). The qutrit theorem would require an independently conserved energy for \(D,Y\) with their assigned Gibbs weights. The conserved microscopic energy of this example includes the dimer interaction across \(X,Y\). Fixing it does not imply that condition. This test separates stationarity of ordinary thermal entropy from stationarity of the candidate relational functional.

## What the data-processing equality establishes

There are two different reference states in play. The nonnegativity of \(2E(\rho)\) compares the state \(\rho_{XY}\) to its current product of marginals, before and after the local channel retaining just \(m,n\). Equality at a faithful reference is equivalent to a recovery channel that recovers both the joint state and that product. The product-reference Petz map factorizes into the two local Petz maps. The chain rule also gives \(2E=I(C_A:Y\mid m)+I(m:C_B\mid n)\). Both conditional mutual informations must vanish to saturate the inequality. At such a differentiable interior minimum \(\dot E=0\). Saturation can coexist with entangled matter, for instance when independent geometry flags are locally appended to an entangled matter state. It cannot by itself give a nonzero slope canceling the matter first law. [Petz on the equality condition](https://arxiv.org/abs/quant-ph/0209053) · [Hayden, Jozsa, Petz and Winter on the quantum Markov case](https://arxiv.org/abs/quant-ph/0304007)

One can also fix a physical, correlated reference \(\sigma\) and compare \(\rho\) with it. Denote by \(D_Z=D(\rho_Z\Vert\sigma_Z)\) each relative entropy and put \(\Lambda_X=D_X-D_m,\ \Lambda_Y=D_Y-D_n,\ \Lambda_{XY}=D_{XY}-D_{mn}\). Each loss is nonnegative by data processing. Define \(B_\sigma(\rho-\sigma)\) by replacing every entropy in \(\Delta\mathcal S\) with its modular prediction \(\Delta\langle K_Z\rangle\) at that fixed reference. The exact finite remainder is
\[
 \Delta\mathcal S-B_\sigma(\rho-\sigma)=-D_D+
 \tfrac12(\Lambda_{XY}-\Lambda_X-\Lambda_Y).
\]
A general full-rank noncommuting four-qubit check gives a positive remainder of 0.4533229 nats. For two product regions with only the matter state of the central region changing the remainder is \(-D_D<0\). This difference has no universal sign. At coincident faithful states every \(D_Z\) starts at second order, leaving the first derivative \(B_\sigma\), whose vanishing still requires a restriction on the variations. Fixed-reference reversibility and the minimum of \(E\) with its moving product reference therefore answer different questions.

## Reproduction

Run the following in this directory with NumPy and SciPy. It constructs the matrices, diagonalizes the physical marginals, evolves the resonant pulse, checks positivity for both signs of the Gibbs ensemble tangent and regenerates the archived results. The geometric entropy law would additionally require an area calibration on independent shapes and a common operational geometry in the same state.

~~~powershell
python -B check.py
~~~

[Implementation](check.py) · [Numerical record](results.json)
