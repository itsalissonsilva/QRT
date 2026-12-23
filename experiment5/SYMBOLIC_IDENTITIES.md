# WP5 symbolic calculation record

These are hand-derived exact identities. Reports contain assumptions and complete proofs or explicitly labelled sketches. Numerical scripts test selected consequences; no computer-algebra system or automated proof assistant was used.

## Fixed observables and equilibrium projection

For UCP $T$ and faithful invariant $\omega$, a fixed $x$ satisfies
$$
0\le D_x=T(x^*x)-x^*x,\qquad \omega(D_x)=0,\qquad D_x=0.
$$
The same argument for $xx^*$ puts $x$ in the multiplicative domain. Thus fixed products are fixed. Without faithfulness,
$$
T(x)=\operatorname{diag}(x_{00},x_{11},(x_{00}+x_{11})/2)
$$
fixes $D=\operatorname{diag}(1,-1,0)$ but not $D^2$.

For a state-preserving conditional expectation $E:M\to N$,
$$
\langle y\Omega,(x-E(x))\Omega\rangle
=\omega(E(y^*x))-\omega(y^*E(x))=0,\quad y\in N.
$$
Cyclicity for $N$ makes $(x-E(x))\Omega=0$; separation for $M$ gives $x=E(x)$. Hence $N=M$. This blocks a proper common-standard inclusion produced by such an expectation, without assuming finite dimension.

See [WP5A, A2–A6](../reports/WP5A_generalized_einselection_pointer_algebras.md) and [WP5C, C1–C3](../reports/WP5C_dynamical_algebras_modular_spacetime.md).

## Scalar determinant and replica derivative

For $L=-\nabla^2+m^2+\xi R$ and a single regulator $\chi_\epsilon$,
$$
J_\epsilon=\int_0^\infty\chi_\epsilon(s)e^{-m^2s}s^{-2}\,ds,\qquad
W_R=-\frac{(1/6-\xi)J_\epsilon}{32\pi^2}\int\sqrt g\,R.
$$
Comparison with Euclidean $-\int\sqrt g\,R/(16\pi G)$ gives
$$
G_{\rm ind}^{-1}=\frac{1-6\xi}{12\pi}J_\epsilon.
$$
The cone difference uses
$$
C_\xi(n)=\frac{n^{-1}-n}{12}-\xi(1-n)+O((n-1)^2),\qquad
W_n-nW_1=-\frac{A_\Sigma J_\epsilon}{8\pi}C_\xi(n).
$$
Since $C_\xi'(1)=-1/6+\xi$,
$$
S_{\rm cone}=\frac{A_\Sigma(1-6\xi)J_\epsilon}{48\pi}
=\frac{A_\Sigma}{4G_{\rm ind}}.
$$
Ordinary flat-space matter entropy is $A_\Sigma J_\epsilon/(48\pi)$; the difference is the contact term $-\xi A_\Sigma J_\epsilon/(8\pi)$. At nonzero $\xi$ the stated cone formula is only a first-order defect expansion.

For the sharp cutoff, $z=m^2\epsilon^2$,
$$
J_\epsilon=\epsilon^{-2}(e^{-z}-zE_1(z)).
$$
For $\chi_\epsilon=(1-e^{-s/\epsilon^2})^3$ and $m=0$, integration by parts gives
$$
\epsilon^2J_\epsilon
=3\int_0^\infty(e^{-x}-2e^{-2x}+e^{-3x})\,\frac{dx}{x}
=3\log(4/3).
$$
See [WP5D, D2–D5](../reports/WP5D_quantum_relational_induced_gravity.md) and [WP5E, E3–E5](../reports/WP5E_microscopic_replica_gravitational_thermodynamics.md).

## Gaussian density and thermal replicas

With $\Omega=\sqrt V$, define
$$
D=\Omega_{AB}\Omega_{BB}^{-1}\Omega_{BA},\quad
a=\Omega_{AA}-D/2,\quad b=D/2.
$$
Integration over $B$ yields
$$
\rho_A(x,x')=\sqrt{\frac{\det(a-b)}{\pi^k}}
e^{-x^Tax/2-x'^Tax'/2+x^Tbx'}.
$$
Cyclic multiplication and integration give
$$
\log\operatorname{Tr}\rho_A^n
=\frac n2\{\log\det(a-b)-k\log\pi\}
+\frac{nk}2\log(2\pi)-\frac12\log\det Q_n.
$$
Each cyclic edge contributes to both symmetric blocks, including duplicate edges at $n=2$ and the diagonal at $n=1$. Independently, symplectic eigenvalues give
$$
\log\operatorname{Tr}\rho_A^n
=-\sum_r\log[(\nu_r+1/2)^n-(\nu_r-1/2)^n].
$$
See [WP5E, E2](../reports/WP5E_microscopic_replica_gravitational_thermodynamics.md).

For one time-lattice oscillator put $\eta=2\operatorname{arsinh}(a_\tau\omega/2)$. The cyclic Fourier polynomial factors as
$$
\prod_{k=0}^{M-1}\left[4\sin^2\frac{\pi k}{M}+a_\tau^2\omega^2\right]
=4\sinh^2(M\eta/2).
$$
Each factor is $2(\cosh\eta-\cos(2\pi k/M))$; the product follows from the $M$th roots of unity. Replacing $M$ by $nM$ while holding $a_\tau$ fixed gives regulated thermal replicas. Tests compare determinant and transfer formulas at $n=1,2,3$.

## Relative entropy and graded composition

For faithful $\sigma$ with eigenvalues $p_i$ and traceless Hermitian $A$,
$$
D(\sigma+\varepsilon A\Vert\sigma)
=\frac{\varepsilon^2}{2}\sum_{ij}|A_{ij}|^2
\frac{\log p_i-\log p_j}{p_i-p_j}+O(\varepsilon^3).
$$
The continuous value for equal eigenvalues is $1/p_i$. The logarithm's resolvent derivative proves this positive BKM quadratic form. It has no automatic gravitational canonical-energy interpretation.

For positive contractions, with zero eigenvalues contributing zero,
$$
\mathcal M_a(t)=\operatorname{Tr}a^{1-t}
=\sum_{k\ge0}\frac{\operatorname{Tr}a(-\log a)^k}{k!}t^k.
$$
Tensor eigenvalues multiply, giving
$$
\mathcal M_{a\otimes b}=\mathcal M_a\mathcal M_b,\qquad
c_k(a\otimes b)=\sum_{i+j=k}c_i(a)c_j(b).
$$
Direct-sum addition holds without renormalizing the summands. Unital trace-preserving mixing increases the full evaluation for $0<t<1$, by concavity and a doubly stochastic eigenvalue matrix. Individual coefficients need not increase.

See [WP5E, E6](../reports/WP5E_microscopic_replica_gravitational_thermodynamics.md) and [WP5F](../reports/WP5F_graded_spectral_invariants.md).
