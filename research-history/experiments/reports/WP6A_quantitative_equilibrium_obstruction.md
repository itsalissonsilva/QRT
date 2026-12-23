# WP6A — Quantitative equilibrium-projection obstruction

28 November 2026. **Result:** the proposed inequality is correct with constant one when the error is the full dual functional norm. It gives a conditional preparation-cost bound. For a fixed proper common-standard inclusion there is a stronger compactness conclusion: conditional expectations have a strictly positive state-preservation gap. Merely losing normality is not an escape while a faithful normal state is exactly preserved.

Throughout WP6: **[L]** established literature; **[T]** source statement and hypotheses checked, not necessarily its complete proof; **[P]** proof written here, with no historical novelty claimed; **[PS]** proof sketch; **[N]** numerical result; **[A]** supplied input; **[C]** conjecture; **[I]** interpretation. Natural logarithms are used. See the [source ledger](../06-information-flow/LITERATURE_VERIFICATION.md) and [research log](../06-information-flow/RESEARCH_LOG.md). WP5 is preserved.

## A1. Audit of the exact statement

Let $N\subset M\subset B(\mathcal H)$ be unital von Neumann algebras, $\|\Omega\|=1$, and $\omega(x)=\langle\Omega,x\Omega\rangle$. An expectation here is a unital positive projection onto **the given ordinary subalgebra** $N$, fixing $N$ and satisfying its bimodule identity. Such an expectation is CP and contractive. Normality is initially not required.

**[P]** If $\omega E=\omega$, then for $x\in M,y\in N$,
$$
\langle y\Omega,(x-E(x))\Omega\rangle
=\omega(y^*x)-\omega(E(y^*x))=0.
$$
If $N\Omega$ is dense, $(x-E(x))\Omega=0$. If $\Omega$ separates $M$, $x=E(x)$; hence $M=N$. The proof does not use finite dimension, a trace, a bound on a modular generator, or normality of $E$.

**[L,T]** This is a standard conditional-expectation/modular-theory consequence, not a claim of a new historical theorem. Takesaki's criterion identifies existence of a normal expectation preserving a faithful normal state with invariance of $N$ under the **whole** modular group. WP5 checked an alternative primary proof in [Accardi–Cecchini, §5](https://www.academia.edu/14326746/Conditional_expectations_in_von_Neumann_algebras_and_a_theorem_of_Takesaki). That audit is retained. The elementary proof above is independently rechecked.

| Map/property | Does the argument apply? |
|---|---|
| Conditional expectation onto $N$, preserving $\omega$ | Yes, with the cyclic/separating hypotheses |
| UCP projection with range an ordinary C*-subalgebra | Yes: its fixed elements are in its multiplicative domain; bimodularity follows |
| CP projection onto an operator system with a projected product | No ordinary-subalgebra conclusion without checking that product |
| Generalized Accardi–Cecchini or Petz map | Not automatically; it may fail to fix $N$ or be a projection |
| Recovery of one reference state | Not enough for bimodularity or projection |
| Correctable observable algebra | Requires a code/channel/recovery problem; not automatically such an ambient expectation |
| Approximate recovery | Requires explicit errors and quantifiers |
| Two-sided modular invariance | Equivalent to the appropriate state-preserving expectation under Takesaki's hypotheses |
| Half-sided inclusion | Has different hypotheses; proper common-standard examples cannot admit that expectation |

## A2. Exact normalization of the approximate inequality

Define
$$
\epsilon=\|\omega-\omega E\|_{M^*}
=\sup_{\|a\|\le1}|\omega(a)-\omega(E(a))|.
$$
It lies in $[0,2]$. In finite dimension it is the trace norm of the density-matrix difference, **not half** that norm. If error is reported as trace distance, replace $\epsilon$ below by twice that distance.

Put $z=x-E(x)$. Bimodularity gives the exact identity
$$
\langle y\Omega,z\Omega\rangle=(\omega-\omega E)(y^*x).
$$
Consequently
$$
\boxed{|\langle y\Omega,z\Omega\rangle|\le
\epsilon\|y\|\|x\|.}
$$
**[P]** The only remaining step is $\|y^*x\|\le\|y\|\|x\|$. There is no extra factor two.

Let $a=\|z\Omega\|$, $d=\|z\Omega-y\Omega\|$. Then
$$
a^2=\langle y\Omega,z\Omega\rangle+
\langle z\Omega-y\Omega,z\Omega\rangle
\le\epsilon\|y\|\|x\|+da.
$$
The inequality concerns real upper bounds after taking absolute values. If $a>d$ and $\epsilon>0$,
$$
\boxed{\|y\|\ge \frac{a(a-d)}{\epsilon\|x\|}.}
$$
For a **normalized** target $\psi=z\Omega/a$, if $\|y\Omega-\psi\|\le\eta<1$,
$$
\boxed{\|y\|\ge\frac{a(1-\eta)}{\epsilon\|x\|}.}
$$
This version follows by pairing $y\Omega-\psi$ with $z\Omega$.

These are useful only with controlled properness in the state metric: $a/\|x\|$ must stay bounded below. Algebraic properness by itself gives no dimension-independent numerical lower bound on that ratio. Faithfulness is qualitative, not a uniform lower spectral bound in an infinite system.

## A3. Postselection and resources

A permitted success Kraus operator $K\in N$ is a contraction. If it prepares a normalized vector $\phi=K\Omega/\sqrt p$ with $\|\phi-\psi\|\le\eta$, put $y=K/\sqrt p$. Since $\|y\|\le1/\sqrt p$, the preceding bound gives
$$
\boxed{p\le
\min\!\left\{1,\frac{\epsilon^2\|x\|^2}
{a^2(1-\eta)^2}\right\}.}
$$
This is a bound on any single success branch satisfying the stated vector target, with a specified phase. It is not a deterministic preparation protocol.

If instead an unnormalized approximant $y\Omega$ has error $\eta$ and is implemented as $y/\|y\|$, the conservative bound is
$$
p\le\min\left\{1,
\frac{(1+\eta)^2\epsilon^2\|x\|^2}{a^2(1-\eta)^2}\right\}.
$$
This is the convention tabulated by the experiment. At $a=\|x\|=1,\eta=0.1$, errors $\epsilon=0.1,0.03,0.01$ require norms at least $9,30,90$ and give conservative probability bounds $0.0149383,0.00134444,0.000149383$.

**[I]** With those uniform assumptions, norm cost grows at least as $1/\epsilon$ and postselection probability falls at least quadratically. This is a **conditional** implication, not a constructed family attaining the bounds. If every accessible approximation has error near one, the cost statement is vacuous. If $a$ vanishes, it need not diverge.

Energy cost is not inferred from operator norm. An energy-constrained preparation class must separately specify a Hamiltonian, permitted instruments, energy budget and success accounting. Reeh–Schlieder gives no uniform norm/energy/probability guarantee; WP6C supplies an explicit preparation example and a modular-domain bound.

## A4. Approximate bimodularity, projection and range

Let $F:M\to M$ be UCP, with $\epsilon=\|\omega-\omega F\|$. For $y\in N$ assume
$$
\|F(y^*x)-y^*F(x)\|\le b\|y\|\|x\|.
$$
Then, without assuming idempotence,
$$
|\langle y\Omega,(x-F(x))\Omega\rangle|
\le(\epsilon+b)\|y\|\|x\|.
$$
**[P]** Add and subtract $\omega(F(y^*x))$. The first term is the state defect and the second the bimodule defect.

If $F(x)$ need only be within $r\|x\|$ of a chosen $n_x\in N$, replacing the residual by $x-n_x$ adds $r$ to the coefficient. One must also check that $F$ approximately fixes $N$; otherwise its range may represent a different algebra.

A separate projection defect $q=\|F^2-F\|$ controls
$$
\|F(x-F(x))\|\le q\|x\|.
$$
Using this route yields the weaker bound
$$
|\langle y\Omega,(x-F(x))\Omega\rangle|
\le[2(\epsilon+b)+q]\|y\|\|x\|,
$$
because $\|x-F(x)\|\le2\|x\|$. The sharper direct bound does not require $q$; $q$ is needed when calling the residual an approximately discarded sector. Small $q$ alone does not imply correct range or bimodularity.

**[P,N]** Let $E$ be the tracial expectation onto $M_2\otimes I_2$ and
$F_q=qE+(1-q)\operatorname{tr}_4(\cdot)I$. The trace state is exactly preserved. For $x=y=X\otimes I$,
$$
|\omega(y^*(x-F_qx))|=1-q,\qquad
\|F_q(y^*x)-y^*F_qx\|=1-q.
$$
The projection witness is $q(1-q)$. At $q=0$ it vanishes although the target-algebra fixing error is one. Omitting the bimodule/range check would give the false bound $1\le0$.

## A5. A stronger fixed-inclusion gap

**[P: compactness theorem].** Fix $M,N,\Omega$ with $N\subsetneq M$, $\Omega$ cyclic for $N$ and separating for $M$. If the set $\mathcal E(M,N)$ of conditional expectations onto $N$ is nonempty, then
$$
\boxed{g(M,N,\omega)=
\inf_{E\in\mathcal E(M,N)}\|\omega-\omega E\|>0.}
$$
This includes expectations not initially assumed normal.

For each $x\in M$, $E(x)$ lies in the ultraweakly compact ball of $N$ of radius $\|x\|$. The product of these balls is compact. Linearity, positivity, unitality, fixing $N$, and the bimodule equations are closed in the point-ultraweak topology. Multiplication here is by a **fixed** element of $N$, hence ultraweakly continuous. These conditions characterize a compact set of expectations.

The error is a supremum, over the unit ball of $M$, of continuous functions
$E\mapsto|\omega(x)-\omega(E(x))|$; normality of the vector state supplies continuity. It is lower semicontinuous and attains its minimum. A zero minimum would contradict A1. This proves the positive gap; it does not calculate a universal constant or prove expectations exist for every inclusion.

**Automatic normality [P].** More generally, a positive unital $F:M\to M$ preserving a faithful normal state is normal. For $0\le x_i\uparrow x$, set $b=\sup_iF(x_i)\le F(x)$. Normality and preservation give
$\omega(b)=\sup_i\omega(x_i)=\omega(x)=\omega(F(x))$.
Faithfulness forces $b=F(x)$. Thus $F$ preserves bounded increasing nets.

This sharpens WP5's list of speculative escapes: **loss of normality alone cannot work if the limiting state is still faithful and normal and preservation is exact.** The exact cyclicity proof already did not need map normality.

## A6. What survives a changing-system limit?

The fixed-inclusion result is not a theorem about every sequence of finite Hilbert spaces. A sufficient convergence setup is:

- all maps are represented on one fixed $M$ with values in one ultraweakly closed $N$;
- they are UCP and asymptotically fix every element of $N$;
- their bimodule defects vanish for every fixed $x\in M,y\in N$;
- $\|\omega-\omega F_L\|\to0$ for one normal state.

A point-ultraweak cluster map then has the expectation properties and preserves $\omega$. If $\omega$ is faithful it is automatically normal. Proper common standardness is impossible. Exact expectations are a special case.

For varying states represented on that same algebra,
$$
\|\omega-\omega F_L\|
\le2\|\omega-\omega_L\|+
\|\omega_L-\omega_LF_L\|.
$$
Norm convergence of states therefore suffices. Weak state convergence with simultaneously varying images does not justify exchanging the two limits.

| Proposed convergence | What must be supplied |
|---|---|
| Operator-norm convergence of maps on a fixed inclusion | Preserves the algebraic equations and uniform state error |
| Point-strong convergence on uniformly bounded images | Fixed representation and range/fixing control; vector-state matrix elements then converge |
| Point-ultraweak convergence | Fixed normal state, closed range, and fixed-element bimodule tests |
| Weak convergence of states alone | Insufficient for the moving maps and normality of a limiting state |
| GNS/scaling convergence | Explicit comparison maps, limiting representation, domains and algebra closures |
| Energy-bounded tests | Only a restricted operational conclusion unless their control extends to the whole required unit ball |
| Compatible finite restrictions | Compatibility alone on a C*-union is not a supplied normal extension to the claimed von Neumann inclusion |

A singular representation change, nonuniform preparation costs or failure of the expectation equations may prevent the sufficient setup from applying. This is not an explicit HSMI construction. A limit that retains a faithful normal state and an actual preserving expectation remains obstructed, independently of dimension.

## A7. Finite diagnostic and interpretation

[quantitative_obstruction.py](../06-information-flow/quantitative_obstruction.py) uses
$\rho_\lambda=\lambda|\Phi^+\rangle\langle\Phi^+|+(1-\lambda)I_4/4$,
$0\le\lambda<1$, the tracial expectation onto $M_2\otimes I$, and $x=Z\otimes Z$.
Exactly,
$$
\epsilon=3\lambda/2,\quad a=1,\quad
\operatorname{proj}_{N\Omega}(x\Omega)=\lambda\Omega,\quad
\operatorname{dist}(x\Omega,N\Omega)=\sqrt{1-\lambda^2}.
$$
The least-squares calculation verifies these expressions and the inequality. As preservation improves, this target becomes **less** accessible. Cyclic rank remains $4$ of $16$. The nonfaithful endpoint $\lambda=1$ is not used to claim an ambient separating state.

The result constrains exact equilibrium isolation. It does not show that every relativistic correlation is indispensable or that all coarse-graining discards correlations: expectations preserve $N$-observables and bimodule relations, while changing other observables. Relativistic local algebras can be operationally identifiable without being images of such a vacuum-preserving projection. Establishing their physical selection remains the task of WP6B–D.
