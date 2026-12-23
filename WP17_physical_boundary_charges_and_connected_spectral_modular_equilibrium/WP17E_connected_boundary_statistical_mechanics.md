# WP17E — Connected boundary statistical mechanics

28 November 2026. **Physical gluing changes the count. A finite-state gluing rule can be counted exactly, and a nonarithmetic matrix-renewal theorem controls the actual smooth-shell entropy derivative. An equal-area strip instead has an arithmetic count law; its thermally selected modular coefficient is a different quantity.**

All state counts below refer to the declared physical trace. A transfer matrix is useful only after its entries have been derived from actual distinguishable configurations. It does not by itself turn a graph into a surface or a virtual bond label into a physical state. No historical novelty is claimed for Perron–Frobenius or Markov renewal theory.

## E1. What survives from the independent-patch baseline

WP16D counted ordered disjoint patches with \(\nu=\sum_\alpha d_\alpha\delta_{a_\alpha}\) and \(\Omega=\sum_{n\ge0}\nu^{*n}\). Its transform is \(1/(1-Q(s))\) only where \(Q(s)=\sum_\alpha d_\alpha e^{-sa_\alpha}<1\). Its nonarithmetic smooth-shell theorem concerns an actual state \(\rho_x=\psi(\widehat A-x)/W(x)\), not merely the coarse scalar \(\log W\).

Connected boundaries require a new physical configuration space. Arbitrary words cannot be retained if shared ports forbid some joins. Conversely, identifying two distinguishable port arrangements as gauge without a physical quotient removes real states. Both mistakes change the entropy coefficient.

The present finite-state formulation describes an ordered connected chain or strip whose already verified geometry can be assembled one admissible piece at a time. It is not a count of arbitrary closed two-dimensional surfaces. A branching complex, a nonlocal topology constraint or a genuine tensor-valued transfer problem needs a different configuration measure.

## E2. A physical finite-state path count

Let \(i,j\) label finitely many physically measurable interface conditions. A transition \(i\to j\) has \(N_{ij}\) distinct allowed joins, each with the same independently reconstructed area increment \(a_{ij}>0\). Parallel transitions with different areas can instead be retained as separate edge types. Initial and final conditions have nonnegative integer weights \(u_i,v_j\). These count genuine physical end states if they exceed one.

Assume:

- Allowed transitions are derived from shape-matched geometric gluing and any independent register/gauge constraints.
- Different counted paths or parallel joins are orthogonal physical states unless an explicitly performed gauge reduction identifies them.
- Area is additive on the assembled intrinsic geometry, with one common scale on overlaps.
- There are finitely many interface/edge types and a strictly positive minimum area increment.
- The directed transition graph is irreducible, and the selected nonzero end vectors couple to it.

The physical direct-sum Hilbert space has one orthogonal basis state for each such allowed decorated path. The area operator is diagonal with the sum of its edge increments. Define the matrix measure
\[
\mathsf B_{ij}(dA)=N_{ij}\delta_{a_{ij}}(dA),\qquad
M(s)_{ij}=N_{ij}e^{-s a_{ij}}.
\]
The physical count measure is
\[
\Omega(dA)=u^\top\sum_{n\ge0}\mathsf B^{*n}(dA)v,
\qquad
Z(s)=u^\top(I-M(s))^{-1}v
\quad\text{when }\rho(M(s))<1.
\tag{E1}
\]

**Proof.** Matrix multiplication sums intermediate interface conditions; multiplication of entries counts independent choices of actual joins; convolution adds their areas. Summing path length includes the physical end marker. The positive minimum increment makes every bounded area shell finite. The convergent matrix geometric series proves the transform. The zero-edge term is a physical empty/end configuration only if the boundary specification includes it; removing it changes no large-area result. ∎

This derivation explains each multiplicity. If an internal seam index merely records two descriptions of the same physical join, it is not an extra \(N_{ij}\). If a global gauge constraint correlates all joins, it must be imposed before using (E1); a local compatibility matrix may then cease to be adequate.

## E3. Perron root and the arithmetic equal-area theorem

Suppose \(\rho(M(0))>1\). Perron–Frobenius theory and positivity give a unique \(\eta>0\) with
\[
\rho(M(\eta))=1.
\tag{E2}
\]
Indeed the Perron root is continuous and strictly decreasing in \(s\), starts above one, and tends to zero as \(s\to+\infty\). With positive left/right eigenvectors \(l,r\), normalized by \(l^\top r=1\),
\[
\frac{d}{ds}\rho(M(s))
=-\sum_{ij}l_iM(s)_{ij}a_{ij}r_j<0
\]
at a unit-root point. A graph with Perron root one at \(s=0\) does not automatically have a positive entropy density.

For the special case of identical area increments \(a\), let the physical adjacency/multiplicity matrix \(T\) be primitive and \(\nu=\rho(T)>1\). For \(g_n=u^\top T^nv\),
\[
g_n=c\nu^n[1+O(\theta^n)],\quad
\log g_n=n\log\nu+\log c+O(\theta^n),
\quad
\log(g_{n+1}/g_n)\longrightarrow\log\nu,
\tag{E3}
\]
where \(c=(u^\top r)(l^\top v)>0\) and some \(0<\theta<1\).

**Proof.** The primitive Perron eigenvalue is simple and strictly larger in modulus than all others. The finite-dimensional spectral decomposition gives \(T^n=\nu^nrl^\top+O((\nu\theta)^n)\), choosing \(\theta\) strictly above the subleading spectral-radius ratio to absorb any Jordan polynomial. Multiplying by the end vectors and taking logarithms proves (E3). ∎

For words of \(n\ge1\) occupied tiles, the usual count is instead \(g_n=b^\top T^{n-1}c\); the constant acquires a factor \(1/\nu\), while the area density remains
\[
\eta_{\rm count}=\frac{\log\nu}{a}.
\tag{E4}
\]
The maximally mixed sharp-\(n\) state has actual entropy \(\log g_n\). Equation (E3) therefore controls its physical adjacent-shell entropy difference per area \(a\). It is a discrete derivative, not a continuum shape derivative.

Irreducibility alone permits periodic zero counts for some end conditions. Primitivity, or a separate analysis on the actual arithmetic residue classes, is essential to the simple form (E3). Removing an exponentially restrictive gluing condition changes \(\nu\), not just a negligible boundary correction.

## E4. General positive-increment matrix renewal theorem

The appropriate nonarithmetic condition is a condition on *paths*, not just on a list of irrational increments. Require that there be no \(h>0\) and state phases \(\gamma_i\) for which
\[
a_{ij}\in\gamma_j-\gamma_i+h\mathbb Z
\quad\text{for every allowed edge}.
\tag{E5}
\]
For parallel edge types the condition applies to each type. A state-dependent lattice offset can make a process arithmetic even when individual edge lengths are not all multiples of one displayed unit.

At the root (E2), define
\[
P_{ij}=M(\eta)_{ij}\frac{r_j}{r_i},\qquad
\pi_i=l_ir_i,\qquad
\mu=\sum_{ij}\pi_iP_{ij}a_{ij}>0.
\tag{E6}
\]
Here \(P\) is a stochastic matrix and \(\pi\) is its normalized stationary distribution. Finite irreducibility gives recurrence; finite strictly positive increments give finite positive drift. The imported matrix renewal theorem then yields the translated limit for the exponentially tilted count measure,
\[
e^{-\eta(x+y)}\Omega(x+dy)
\ \Longrightarrow\
\frac{(u^\top r)(l^\top v)}{\mu}\,dy
\quad (x\to\infty),
\tag{E7}
\]
against bounded compactly supported continuous test functions. This is the finite-state specialization of [Alsmeyer, Theorems 1.1 and 1.3](https://www.uni-muenster.de/SFB878/publications/files/phpThpTAi5847.pdf).

For clarity, the left side denotes translation of the *tilted measure* \(e^{-\eta A}\Omega(dA)\), not multiplication of an unshifted distribution by an independently varying \(y\). The derivation uses the harmonic transform in (E6): each path count becomes its Markov path probability times \(e^{\eta A}r_{\rm start}/r_{\rm end}\). The matrix renewal limit is \(r_il_j\,dy/\mu\); the end vectors give (E7). No uniform convergence rate is asserted.

The theorem applies to physically justified finite-state gluing with nonarithmetic increments. It does not apply directly to the principal identical-tile strip, whose increments lie in \(a\mathbb Z\). That strip is governed by E3.

## E5. Actual smooth-shell entropy and controlled derivative

On the fixed physical path Hilbert space, let \(\widehat A\) be the additive area operator. Fix a nonnegative nonzero resolution kernel \(\psi\), with both \(\psi\) and \(g=\psi\log\psi\), extended by zero at zeros of \(\psi\), in \(C_c^1(\mathbb R)\). Define
\[
W(x)=\operatorname{Tr}\psi(\widehat A-x),\quad
\rho_x=\psi(\widehat A-x)/W(x),\quad
V(x)=\operatorname{Tr}g(\widehat A-x).
\tag{E8}
\]
Every such state has finite support, and its actual entropy is exactly
\[
S(\rho_x)=\log W(x)-V(x)/W(x).
\tag{E9}
\]

**Theorem E.1.** Under E2's physical count assumptions, the positive-root and nonarithmetic assumptions of E4, and the stated kernel regularity,
\[
S(\rho_x)=\eta x+c+o(1),\quad S'(\rho_x)\to\eta,\quad
\overline A(x)=x+c_A+o(1),\quad \overline A'(x)\to1.
\tag{E10}
\]
Consequently \(dS/d\overline A\to\eta\) along this physical shell-center family.

**Proof.** Set \(C_0=(u^\top r)(l^\top v)/\mu\). For \(h\in C_c^1\), translation of (E7) and integration by parts give
\[
e^{-\eta x}T_h(x)\to C_0\int h(y)e^{\eta y}dy=:C_h,\quad
e^{-\eta x}T_h'(x)\to\eta C_h,
\]
where \(T_h(x)=\operatorname{Tr}h(\widehat A-x)\). Local finiteness permits differentiation, and \(C_\psi>0\) ensures eventual positivity of \(W\). Thus \(W'/W\to\eta\), while the derivative of \(V/W\) tends to zero. This proves the entropy part of (E10). Since \(\overline A=x+T_{y\psi(y)}/W\), the same quotient calculation proves its mean-area claims. The \(C^1\) extension of \(g\) controls eigenvalues entering or leaving the support. ∎

This extends WP16's actual weighted-state argument to independently constrained connected counts. It is a fixed-spectrum, fixed-gluing, fixed-resolution, one-parameter theorem. It does not establish an all-tangent modular identity or a common matter equilibrium.

## E6. Arithmetic and derivative failure controls

For an equal-area spectrum \(a\mathbb N\), a fixed-width smooth shell can retain dependence on \(x\bmod a\). It is invalid to substitute E10 for E3. The obstruction is visible without asymptotic analysis: if \(p_n(x)\) are the shell probabilities and the conditional states are uniform,
\[
S(\rho_x)=H(p(x))+\sum_np_n(x)\log g_n.
\]
With ideal \(g_n=c\nu^n\),
\[
S(\rho_x)=\eta_{\rm count}\overline A(x)+\log c+H(p(x)).
\tag{E11}
\]
The shell's Shannon term can vary with its center even though the exponential count law is exact. A modified smoothing or many-copy limit needs its own derivative estimate; increasing resolution width without analysis is not a theorem.

Likewise, uniform \(r=o(A)\) values do not imply \(dr=o(dA)\). Moving shape, composition, overlap scale, boundary conditions or conditional weights adds their derivatives. A uniform multi-parameter statement requires uniform control of the relevant weighted renewal response and its derivatives, especially near arithmetic limits or a closing transfer gap. The finite-state root and a single shell-center limit supply neither automatically.

## E7. Which density is physical?

The count root is fixed by geometry, actual multiplicities, admissible joins and end conditions. It need not be independent of the physical phase. For a differentiable family of transfer matrices, implicit differentiation of the simple root gives
\[
d\eta=-\frac{l^\top(dM)r}{l^\top(\partial_sM)r}.
\tag{E12}
\]
Here \(dM\) differentiates independently supplied weights or area increments at fixed \(s\). Literal multiplicities are integers; arbitrary smooth \(dN_{ij}\) is not a dimension derivative. Actual changes in distinguishability or gauge reduction use finite comparisons.

For a charge-selected reference \(\sigma_G\propto e^{-\lambda N_G}\) on identical tiles, the full modular coefficient is instead \(\eta_{\rm charge}=\lambda/a\). The sector probabilities are \(p_n\propto g_ne^{-\lambda n}\), so the count contribution cancels out of \(K_G=\lambda N_G+cI\). This is the physical population mechanism analyzed in F. Equality of count and charge coefficients is a separate critical/ensemble question, not a consequence of the Perron equation.

The large-area count limit here is not the small-region continuum limit needed for gravitational equilibrium. Connected intrinsic geometry, physical boundary entropy, a charge-selected first law and its local matter compensation must still be checked in one common realization.

## E8. Actual frozen-strip count and its limitation

In [v2](MODEL_SPEC_v2.md), the local physical docking interlock gives
\[
T=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
g_0=1,\qquad g_n=(1,1)T^{n-1}(1,1)^\top=F_{n+2}\quad(n\ge1).
\]
The cap-five counts are \(1,2,3,5,8,13\), totaling 32 physical interface states. The count is the same in v1; only the independently specified matter capacity changes. Ignoring the interlock would incorrectly replace \(g_n\) by \(2^n\) and change the leading rate. No such illegal configurations are counted.

Every nonempty recorded branch is connected through the actual shared-bus geometry. The empty branch remains in the faithful thermal reference, with zero area; it is not a connected nonempty strip or a normalized spectral point. The variable area is the mean of these recorded branch areas. The explicit local response in G lies entirely between two- and three-tile branches and therefore does not use creation of connectedness from the vacuum.

For this physical count, \(\nu=\varphi\), \(a=\sqrt3\), and \(\eta_{\rm count}=\log\varphi/\sqrt3=0.2778277767\ldots\). The independently fixed thermal potential instead gives \(\eta_{\rm charge}=1/\sqrt3\). F proves the resulting full-tangent reference first law and explains why these two coefficients differ.

[connected_counting.py](code/connected_counting.py) reproduces exact finite counts and transfer powers, the Binet/Perron limit and adjacent-shell entropy differences, actual population cancellation, finite-cap and nearcritical limits, and the common physical replicas. It also checks the actual weighted entropy derivative in the arithmetic principal count: a fixed cubic kernel of width \(2.3a\), evaluated at five phases near \(40a\), has a maximum \(|S'-\eta_{\rm count}\overline A'|\) about \(0.10307\). This is the predicted lattice-phase obstruction, not numerical evidence for a false continuous renewal theorem. The formal count continuation beyond five tiles is a geometry-counting limit; it does not assert an uncapped interacting matter dynamics.

The program has 34 distinct named checks. General nonarithmetic E10 remains a proved conditional theorem with an imported renewal input, not a second simulated physical realization.
