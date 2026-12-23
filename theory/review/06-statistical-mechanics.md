# How do we define entropy and equilibrium in a quantum relational system?

*Quantum Relational Theory · Review note 06*

## 6.1. What does a resource price tell us about entropy?

In [note 02](02-how-do-resource-costs-give-rise-to-a-metric.md) we assigned a price to the preparation of a coherent bit shared by two laboratories. Suppose we now have a pair of qubits in the state

$$
|\psi(p)\rangle=\sqrt{1-p}\,|00\rangle+\sqrt p\,|11\rangle,
\qquad 0<p<1.
$$

An invertible diagonal linear map on the first tensor factor can change the two coefficients to any other nonzero pair. Since the tensor restriction used in note 02 discards the probability of the successful outcome, all these states are mutually convertible under that rule. Every spectral point therefore assigns them the same value.

A measurement on the first qubit, however, gives outcome $1$ with probability $p$. The reduced state and its entropy are

$$
\rho_A(p)=\operatorname{Tr}_B|\psi(p)\rangle\langle\psi(p)|
=\begin{pmatrix}1-p&0\\0&p\end{pmatrix},
\qquad
S_A(p)=-(1-p)\log(1-p)-p\log p.
$$

At $p=1/2$ the entropy is $\log 2$. As $p$ approaches zero it tends to zero. The joint state remains pure throughout, so $S_{AB}=0$. Here the entropy of the restriction to $A$ measures its entanglement with $B$. For a mixed joint state the entropy of $A$ can also reflect uncertainty in the preparation.

The spectral comparison lost information about the populations that we need for statistical mechanics. We must return to the state, the accessible observables and the physical counting of the admissible configurations introduced in [note 01](01-what-constitutes-a-quantum-relation.md).

## 6.2. The ensemble of an accessible region

Let $\omega$ be the state of the full system. A region $R$ has access to an algebra $\mathcal A_R$, and its state is the restriction $\omega_R=\omega|_{\mathcal A_R}$. In a finite description with a specified physical trace $\tau_R$, write

$$
\omega_R(A)=\tau_R(\rho_R A),\qquad
\rho_R\geq0,\qquad \tau_R(\rho_R)=1.
$$

If the observables of $R$ form a tensor factor with the ordinary trace, the partial trace gives this restriction. In a system with constrained sectors the trace must also account for the physical multiplicities. For example, if a measurement resolves only two sectors containing one and three equally weighted microstates, the probabilities of the sectors are $1/4$ and $3/4$. Assigning equal probability to the two labels would describe a different preparation.

For a positive statistical weight $W_R$ the normalization and entropy are

$$
Z_R=\tau_R(W_R),\qquad \rho_R=\frac{W_R}{Z_R},\qquad
\boxed{S_R=-\tau_R(\rho_R\log\rho_R).}
$$

We set $k_B=1$ and use natural logarithms, so the entropy is in nats. The base-two logarithm in our resource prices measured the number of coherent bits. Throughout the finite-dimensional derivation we use the ordinary trace on the physical support, with the multiplicities included.

## 6.3. Deriving the entanglement first law

Choose a reference state $\sigma$ that is strictly positive on the support under consideration. Hold the algebra, the trace and this support fixed. Let

$$
\rho(\varepsilon)=\sigma+\varepsilon X+O(\varepsilon^2),
\qquad X=X^\dagger,\qquad \operatorname{Tr}X=0.
$$

Write $\delta$ for the derivative at $\varepsilon=0$. We want the first variation of

$$
S(\rho)=-\operatorname{Tr}(\rho\log\rho).
$$

The perturbation $X$ need not commute with $\sigma$. We can still differentiate the trace as we would a scalar function. For a positive integer $n$, the product rule gives $n$ terms and cyclicity makes their traces equal,

$$
\left.\frac{d}{d\varepsilon}\operatorname{Tr}(\sigma+\varepsilon X)^n\right|_0
=\sum_{j=0}^{n-1}\operatorname{Tr}(\sigma^j X\sigma^{n-1-j})
=n\operatorname{Tr}(\sigma^{n-1}X).
$$

The same identity extends to $f(x)=-x\log x$ by a convergent power series on a neighbourhood of the positive spectrum. Since $f'(x)=-\log x-1$,

$$
\begin{aligned}
\delta S
&=-\operatorname{Tr}\big[(\log\sigma+I)X\big]\\
&=-\operatorname{Tr}(X\log\sigma).
\end{aligned}
$$

Normalization removed the identity term. In [note 05](05-causality-and-time.md) we defined the modular Hamiltonian of the reference state by $K_\sigma=-\log\sigma$. We therefore obtain the **entanglement first law**,

$$
\boxed{\delta S=\operatorname{Tr}(K_\sigma\,\delta\rho)
=\delta\langle K_\sigma\rangle.}
$$

On the right we vary the state in which we evaluate the expectation, keeping $K_\sigma$ fixed. For a reduced state of a pure bipartite system the left side is the variation of entanglement entropy. The trace identity itself holds for any faithful density matrix on a fixed finite support.

The support condition matters. Starting from a pure qubit and assigning population $\varepsilon$ to an initially empty level produces a term $-\varepsilon\log\varepsilon$ in the entropy. Its derivative at zero is singular.

## 6.4. What changes beyond first order?

The quantum relative entropy of $\rho$ with respect to $\sigma$ is

$$
D(\rho\Vert\sigma)=\operatorname{Tr}\big[\rho(\log\rho-\log\sigma)\big].
$$

Using $S(\sigma)=\langle K_\sigma\rangle_\sigma$ to express both terms as changes from the reference gives the exact identity

$$
\boxed{D(\rho\Vert\sigma)=\Delta\langle K_\sigma\rangle-\Delta S,}
$$

where $\Delta$ denotes the finite change from $\sigma$ to $\rho$. Relative entropy is nonnegative and vanishes at $\rho=\sigma$. Its derivative along any differentiable two-sided perturbation through that minimum vanishes. This gives a [second derivation of the first law](https://arxiv.org/pdf/1305.3182#page=55) and explains the inequality $\Delta S\leq\Delta\langle K_\sigma\rangle$ for finite changes.

### The qubit from note 05

Return to $\sigma=\operatorname{diag}(3/4,1/4)$ and take $p=1/4+\varepsilon$ in the example of Section 6.1. Here

$$
K_\sigma=\begin{pmatrix}\log(4/3)&0\\0&\log4\end{pmatrix},
\qquad
X=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
$$

Along this diagonal family the change in modular energy is exactly $\varepsilon\log3$. On the entropy side,

$$
\frac{dS_A}{dp}=\log\frac{1-p}{p},
\qquad
\frac{d^2S_A}{dp^2}=-\frac1{p(1-p)}.
$$

Expanding at $p=1/4$ gives

$$
\Delta S_A=\varepsilon\log3-\frac83\varepsilon^2+O(\varepsilon^3).
$$

The same difference of modular eigenvalues that determined the phase frequency in note 05 now gives the slope of the entropy. At $p=1/2$ the entropy has increased by approximately $0.13081$ nats, while the modular energy has increased by $0.27465$. The difference, $0.14384$ nats, is the relative entropy.

Now change the coherence while keeping both populations fixed,

$$
\rho(\varepsilon)=\begin{pmatrix}3/4&\varepsilon\\\varepsilon&1/4\end{pmatrix},
\qquad |\varepsilon|<\frac{\sqrt3}{4}.
$$

The diagonal $K_\sigma$ gives $\Delta\langle K_\sigma\rangle=0$ along this entire family. The eigenvalues $1/2\pm\sqrt{1/16+\varepsilon^2}$ give $\Delta S=-2\log(3)\,\varepsilon^2+O(\varepsilon^4)$. The first law correctly predicts a vanishing slope even though the entropy decreases.

## 6.5. Which states are in equilibrium?

The qubit at $p=1/4$ obeys the first law and has a nonzero entropy slope under a population change. If that change is freely available, the state cannot maximize entropy. We must specify what the preparation holds fixed before we can decide whether a state is in equilibrium.

Suppose the admissible states satisfy

$$
\operatorname{Tr}\rho=1,\qquad
\operatorname{Tr}(\rho Q_a)=q_a,
$$

where the $Q_a$ are fixed physical observables such as energy or particle number. For these expectation constraints, the allowed first-order directions satisfy

$$
\operatorname{Tr}X=0,\qquad \operatorname{Tr}(XQ_a)=0.
$$

At a faithful maximum the first law requires $\operatorname{Tr}(K_\sigma X)=0$ for every such $X$. In the real space of Hermitian matrices, with inner product $\operatorname{Tr}(AB)$, the allowed directions are precisely the orthogonal complement of the span of $I$ and the $Q_a$. It follows that

$$
K_\sigma=\lambda_0 I+\sum_a\lambda_a Q_a.
$$

Exponentiating and fixing the normalization gives the generalized Gibbs ensemble,

$$
\boxed{\sigma=\frac{e^{-\sum_a\lambda_a Q_a}}{Z},
\qquad Z=\operatorname{Tr}e^{-\sum_a\lambda_a Q_a}.}
$$

Why is this a maximum? For any state obeying the same constraints, $\Delta\langle K_\sigma\rangle=0$, so

$$
S(\rho)-S(\sigma)=-D(\rho\Vert\sigma)\leq0.
$$

Equality requires $\rho=\sigma$. This proves uniqueness on the stated constraint set whenever such a faithful Gibbs state exists. If only a smaller family of preparations is physically accessible, stationarity must be checked on its actual variations.

With energy as the only constrained expectation and $H$ fixed, we recover $K_\sigma=\beta H+\log Z$ and $\delta S=\beta\,\delta\langle H\rangle$. For the qubit, take $H=E|1\rangle\langle1|$ with $E>0$. The reference probability $p=1/4$ corresponds to $\beta E=\log3$. Fixing $\langle H\rangle=E/4$ excludes population shifts and allows the coherence variation above. The entropy is maximal at zero coherence on this set.

The maximum entropy calculation identifies a reference ensemble. Whether the microscopic dynamics brings a preparation to that ensemble is a further physical question.

## 6.6. Equilibrium between two descriptions of one region

For QRT we need to compare the degrees of freedom entering the reconstruction of geometry with those entering the matter response. Let $\Phi_{\mathrm G}$ and $\Phi_{\mathrm M}$ be two physically specified reductions of the same state. For now take them to be fixed trace-preserving quantum channels with faithful reference outputs $\sigma_{\mathrm G}$ and $\sigma_{\mathrm M}$.

Suppose an exchange transfers energy $\delta E$ to the first description and removes the same amount from the second. If the reduced references are thermal with inverse temperatures $\beta_{\mathrm G}$ and $\beta_{\mathrm M}$, the first law gives

$$
\delta S_{\mathrm G}+\delta S_{\mathrm M}
=(\beta_{\mathrm G}-\beta_{\mathrm M})\,\delta E.
$$

If the exchange can proceed in either direction, the sum is stationary precisely when the two temperatures agree. More generally the same calculation works for several exchanged charges with common conjugate potentials.

### Testing all allowed variations

An exchange of one charge probes only one direction. To test stationarity of the entropy sum under every allowed perturbation $X$, define the adjoint of a reduction by $\operatorname{Tr}[A\Phi(X)]=\operatorname{Tr}[\Phi^*(A)X]$. The first law then gives

$$
\delta(S_{\mathrm G}+S_{\mathrm M})=\operatorname{Tr}(BX),
\qquad
B=\Phi_{\mathrm G}^*(K_{\mathrm G})+\Phi_{\mathrm M}^*(K_{\mathrm M}).
$$

The argument of Section 6.5 gives the complete criterion for fixed reductions and the full set of expectation-preserving variations,

$$
\boxed{\delta(S_{\mathrm G}+S_{\mathrm M})=0\ \text{for every allowed }X
\quad\Longleftrightarrow\quad
B\in\operatorname{span}_{\mathbb R}\{I,Q_1,\ldots,Q_m\}.}
$$

If this fails, the part of $B$ orthogonal to the constraint span is itself an allowed direction of increasing entropy sum.

The comparison requires care if the region changes. For $\rho_R(\varepsilon)=\Phi_\varepsilon(\rho(\varepsilon))$ on a common identified output space, differentiation gives

$$
\delta\rho_R=\Phi_0(X)+\dot\Phi_0(\sigma).
$$

The second term represents the change in which degrees of freedom are included in the description. We must include it when applying the first law to a moving reduction.

### The role of correlations

Even when the two reductions are ordinary partial traces, their entropy sum differs from the joint entropy by the mutual information,

$$
S_{\mathrm G}+S_{\mathrm M}=S_{\mathrm{GM}}+I(\mathrm G:\mathrm M).
$$

At joint equilibrium an allowed variation can have $\delta S_{\mathrm{GM}}=0$ and $\delta I\ne0$. The marginal entropies then fail to compensate. For two descriptions that overlap, even this tensor product identity needs a separate justification. The entropy entering a gravitational equilibrium condition must therefore be specified by the physics of the region.

## 6.7. Under what conditions does entropy respond to area?

A common potential $\lambda$ for an exchanged charge gives $\delta S_{\mathrm G}=\lambda\,\delta\langle Q_{\mathrm G}\rangle$. We still need a way to relate this charge to the area reconstructed in note 03. Suppose an independent measurement gives

$$
\delta\langle Q_{\mathrm G}\rangle=\kappa\,\delta A
$$

on the same set of variations. We then obtain

$$
\boxed{\delta S_{\mathrm G}=\eta\,\delta A,\qquad \eta=\lambda\kappa.}
$$

The [connected strip model in the manuscript](../../manuscripts/geometry-of-relationships/source/sections/s6_statistics.tex) illustrates how such a relation can arise. Each equilateral triangular cell has side $2\xi$ and area $a=\sqrt3\,\xi^2$. The number of assembled cells $N_{\mathrm G}$ can change while the total $N_{\mathrm G}+N_{\mathrm M}$ is conserved. At a common-potential reference the physical populations give $K_{\mathrm G}=\lambda N_{\mathrm G}+\mathrm{const}$. The mean area is $A=a\langle N_{\mathrm G}\rangle$, so

$$
\delta S_{\mathrm G}=\frac{\lambda}{\sqrt3\,\xi^2}\,\delta A.
$$

The geometry determines the area of a cell and the ensemble determines $\lambda$. This model varies the number of rigid cells. It has no enclosed three-volume and does not establish a universal coefficient for deformations of a curved boundary at fixed volume.

## 6.8. Entropy in a causal diamond

Return to the ball $B$ of radius $\ell$ in [note 05](05-causality-and-time.md). We restore $\hbar$ and keep the speed of light and $k_B$ equal to one. For a conformal vacuum in flat spacetime, the [regional modular Hamiltonian](https://arxiv.org/pdf/1102.0440#page=10) has the weight

$$
w_B(r)=\frac{\ell^2-r^2}{2\ell}.
$$

For a state variation on the fixed reference ball the first law gives

$$
\boxed{\delta S_{\mathrm M}=\delta\langle K_B\rangle
=\frac{2\pi}{\hbar}\int_B w_B(r)\,\delta\langle T_{00}\rangle\,dV.}
$$

In continuum quantum field theory the separate regional entropies can diverge. This formula uses regulated variations or finite relative-entropy comparisons for which the first variation exists. $K_B$ denotes the regional generator. The full generator $-\log\Delta$ also involves the complement and cannot simply replace $K_B$ here.

For the geometry of [note 04](04-curvature.md) we obtained independently, to first order about a flat ball,

$$
\left.\delta A\right|_V
=-\frac12\int_B w_B(r)\,\delta R^{(3)}\,dV.
$$

Suppose both descriptions use the same physical region, units and comparison maps, and all contributions from changing the comparison have been accounted for. If the physical generalized entropy is $S_{\mathrm{gen}}=S_{\mathrm{geom}}+S_{\mathrm M}$ with $\delta S_{\mathrm{geom}}=\eta\,\delta A$, then

$$
\boxed{\left.\delta S_{\mathrm{gen}}\right|_V
=\int_B w_B(r)\left[
\frac{2\pi}{\hbar}\delta\langle T_{00}\rangle
-\frac{\eta}{2}\delta R^{(3)}
\right]dV.}
$$

The first law determines the matter term. The geometric response requires an independently established area coefficient. Requiring the entire expression to vanish for the relevant fixed-volume variations is the additional [entanglement equilibrium hypothesis](https://arxiv.org/abs/1505.04753).

A single ball supplies one weighted integral constraint. In note 07 we will examine what changes when we impose this condition for a family of small balls and local rest frames, and what additional assumptions are needed to recover the linearized Einstein equation.

*Further reading.* The [statistical proofs](../../manuscripts/geometry-of-relationships/source/appendices/d_statistics.tex) give the entropy Hessian and the correlation obstruction. The [QRT equilibrium analysis](../proofs/statistical_equilibrium.md) treats constrained sectors and physical preparation domains.
