# Can spectral geometry retain physical success probabilities?

A Bell pair prepared after ten attempts has the same state as one prepared on the first attempt. Its preparation history is different. In [note 02](../../../theory/review/02-how-do-resource-costs-give-rise-to-a-metric.md) we use the number of attempts to measure distance, whereas the ordinary tensor spectrum evaluates the output tensor. To compare the two we have to specify which object carries the probability.

There are two positive results. For pure states we can use the existing spectrum of local operations and classical communication (LOCC) to give every triangular face a probability-sensitive spectral point. Two faces then agree on all pure states of a common edge. For physical attempts we can retain classical success flags and recover the expected cost from a generating function. These constructions have different limits. Removing the probability dependence of a tensor valuation and taking the mean cost of a preparation are distinct operations.

## 1. The part already established in the literature

Ordinary tensor restriction identifies $\psi$ with $\sqrt p\,\psi$ whenever $p>0$. A function monotone under restriction in both directions must take the same value on the two tensors. No choice of ordinary spectral point can repair this loss after the identification.

[Jensen and Vrana](https://arxiv.org/abs/1807.05130) change the preorder. For normalized inputs and targets, a successful LOCC branch with probability $p$ can be represented by the transformation $\psi\to\sqrt p\,\phi$ under a trace-nonincreasing LOCC map. A point of their pure-state spectrum has an exponent $0\leq\alpha\leq1$ with

$$
F_\alpha(\sqrt p\,\phi)=p^\alpha F_\alpha(\phi),\qquad
F_\alpha(\psi)\ge p^\alpha F_\alpha(\phi).
$$

The functions still add on coherent direct sums and multiply on tensor products. For $\alpha>0$ the inequality gives an upper bound on $p$. A single spectral inequality need not determine the optimal one-shot success probability. The asymptotic theory relates rates to exponential decay of success probability.

For two parties the complete family is

$$
F_\alpha(\psi)=\sum_i \lambda_i^\alpha,
$$

where $\lambda_i$ are the squared Schmidt coefficients, including the norm of the state. At $\alpha=0$ we count positive coefficients. Thus the states with weights $(0.9,0.1)$ and $(0.5,0.5)$ both have rank two, while at $\alpha=1/2$ their values are approximately $1.265$ and $1.414$ respectively.

[Vrana's multipartite construction](https://arxiv.org/abs/2008.11108), Theorem 1.1 and Definition 4.1, supplies a family $F_{\alpha,\theta}$ over complex pure states with a probability vector $\theta$ on the parties. At $\alpha=0$ it gives the corresponding [ordinary quantum functional](https://arxiv.org/abs/1709.07851). We use this family below. We do not assume that every ordinary spectral point has such a continuation.

## 2. A compatible family on triangular faces

Suppose we have measured three positive lengths $d_{AB},d_{AC},d_{BC}$ satisfying the triangle inequalities. Define

$$
w_A=\frac{d_{AB}+d_{AC}-d_{BC}}2
$$

and similarly for $w_B,w_C$. Each weight is nonnegative, $d_{ij}=w_i+w_j$, and $L=\sum_iw_i$ is the semiperimeter. A nondegenerate face has strictly positive weights.

Choose a common scale $\kappa>0$ in units of length per bit of log probability. On each face define

$$
\theta_i=\frac{w_i}{L},\qquad
\alpha=\frac{\kappa}{L+\kappa},\qquad
P_\kappa(\psi)=(L+\kappa)\log_2 F_{\alpha,\theta}(\psi).
$$

The exponent varies with the size of the face. This gives every chart the same response to a change in branch probability,

$$
\boxed{P_\kappa(\sqrt p\,\psi)=P_\kappa(\psi)+\kappa\log_2p.}
$$

The shift is negative when $p<1$. It discounts the value delivered on a rare branch. The number of attempts needed to acquire that branch will have the opposite behaviour.

### Why the prices agree on an overlap

Take any normalized pure state supported on edge $ij$, with squared Schmidt coefficients $\lambda$. The third laboratory holds a product state. In the variational expression for Vrana's functional, the two active parties have identical empirical spectra $x$ and the spectator has zero entropy. This follows by putting the two parties in Schmidt form, in which their Schur sectors are paired. The probability of a sector is the usual single-marginal spectrum-estimation probability, with rate $D_2(x\Vert\lambda)$. Here $D_2$ denotes relative entropy with base-two logarithms.

The price therefore reduces to the following formula, with $H$ in bits and $d=d_{ij}$,

$$
\begin{aligned}
P_\kappa(\psi_{ij})
&=\sup_x\{d H(x)-\kappa D_2(x\Vert\lambda)\}\\
&=(d+\kappa)\log_2\sum_r\lambda_r^{\kappa/(d+\kappa)}.
\end{aligned}
$$

Indeed the maximizing distribution is proportional to $\lambda_r^{\kappa/(d+\kappa)}$. Subtracting $(d+\kappa)$ times the relative entropy to that distribution from the second line gives the expression inside the supremum. Zero eigenvalues are omitted.

Only $d$ and $\kappa$ remain. Two faces with the same calibrated edge thus agree on **every pure state of that edge**, including subnormalized branches. In particular,

$$
P_\kappa(\Phi_{ij})=d_{ij},\qquad
P_\kappa(\mathrm{GHZ}_{ABC})=L
$$

for the normalized Bell and three-party GHZ states. The second equality follows from coherent direct-sum normalization and scalar homogeneity. The same construction works on any triangulation with consistent edge lengths. It gives a collection of local points with compatible edge prices.

### The limit and its scope

At fixed measured lengths, $\kappa\downarrow0$ gives the ordinary quantum functional. To see the limit on a normalized input, Vrana's variational formula gives a supremum of $L H_\theta(x)-\kappa I_\psi(x)$ over empirical marginal spectra, where $H_\theta$ is the weighted marginal entropy and $I_\psi$ the nonnegative large-deviation rate. The expression is bounded above by the supremum of $L H_\theta$ over the finite-rate domain. Evaluating it at any fixed finite-rate point gives the reverse bound in the limit. The closure of that domain gives the same entropy supremum by continuity. On an edge the price tends to $d\log_2\operatorname{rank}_{\rm Schmidt}\psi$. On the face the normalized shared bit still costs half the perimeter. These agree with the corresponding wire and triangular shared-label values of [OpenAI's Euclidean theorem](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), Theorem 1.1. Agreement on these resources does not identify the value of an arbitrary placed tensor in a whole Euclidean flat.

For $\kappa>0$ the **unnormalized** binary wire costs $d+\kappa$. Even when the endpoints coincide, its norm contributes $\kappa$. This is exactly the [earlier scalar obstruction](../../../research-history/working-papers/wp-s-process-spectra/WPS5_geometric_and_gravitational_extension.md). We use normalized Bell states for measured lengths and keep the original functional on unnormalized tensors. Subtracting the norm contribution from every tensor would generally break coherent direct-sum additivity.

On the $3,4,5$ triangle, $w=(1,2,3)$ and $L=6$. For $\kappa=1$, $\alpha=1/7$. A normalized Bell pair on $AB$ is worth 3, and its branch at probability $1/4$ is worth 1. On a second triangle with sides $3,2,2.5$, the exponent changes to $1/4.75$ but these two edge prices are unchanged. The [calculation](probability.py) also checks a nonuniform Schmidt spectrum on this overlap.

## 3. Retaining the preparation record

A success or failure record is a classical alternative. It must not be represented as a coherent sum of amplitudes. Let a record have outcomes $i$ with probabilities $p_i$ and normalized outputs $\psi_i$. For a fixed spectral point of exponent $\alpha>0$, the LOCC branch inequality gives

$$
\sum_i p_i F_{\alpha,\theta}(\psi_i)^{1/\alpha}
\le F_{\alpha,\theta}(\psi_{\rm in})^{1/\alpha}
$$

for an LOCC instrument on a pure input with pure conditional outputs. See the characterization in [Jensen and Vrana, Theorem 3.1](https://arxiv.org/pdf/1807.05130). In the units of Section 2 the corresponding value of the recorded alternatives is

$$
\mathcal V_\kappa=\kappa\log_2\sum_i p_i 2^{P_\kappa(\psi_i)/\kappa}.
$$

For a single retained branch this gives the scalar shift already derived. For independent records the sums multiply before taking the logarithm. The instrument inequality applies to free LOCC steps. Sending a qubit along an edge is a charged service in our model, so the inequality alone does not set its price.

### An extension for any ordinary spectral point

We can also retain the distribution of outcomes when only an ordinary spectral point $F$ is available. This extension covers records whose branches have been resolved classically. On finite nonnegative measures $\mu=\sum_i p_i\delta_{T_i}$ of nonzero tensors use addition of measures and independent product with $T_i\otimes T_j$. Order records by splitting their weights, applying ordinary restrictions separately in each branch and discarding weight. For $b>0$,

$$
M_{b,F}(\mu)=\sum_i p_i F(T_i)^b
$$

is additive, multiplicative, unital and monotone for this order, by direct expansion. Allowing arbitrary finite weights closes the set under addition. This is a semiring of labelled records. Its addition is distinct from the coherent direct sum inside each tensor. At $b=1$ the inner evaluation is $F$ itself. For general $b$, $F^b$ need not be additive on coherent sums.

This keeps externally supplied probabilities even for an ordinary Euclidean spectral point. It cannot infer the probability of an unrecorded filter. Allowing arbitrary local restrictions inside a recorded branch also means this restricted order cannot serve as a model of the physical cost of implementing those filters.

## 4. The cost of an erasure link

We now measure lengths in attempts. Each attempt costs one unit, prepares one Bell pair with probability $p>0$ and gives a flagged product state on failure. Trials are independent, and storage and classical communication are free. Suppose we require the value of this lottery to equal its unit charge. Writing $s=1/\kappa$ in these units, the proposed calibration is

$$
1=\frac1s\log_2(1-p+p2^{s d_s}).
$$

This is a pricing choice. It determines the value assigned to a successful Bell pair,

$$
\boxed{d_s(p)=\frac1s\log_2\left(1+\frac{2^s-1}{p}\right).}
$$

There is an independent operational interpretation. If $N$ is the number of attempts until success, then

$$
\mathbb E\,2^{-sN}
=\sum_{n\ge1}p(1-p)^{n-1}2^{-sn}
=\frac{p}{2^s-1+p}=2^{-s d_s(p)}.
$$

The same length is obtained by taking the negative scaled logarithm of the Laplace transform of the stopping time. The full transform determines the waiting-time distribution. Adding independent waiting times adds these lengths. Positive $s$ gives greater weight to short successful runs.

### Why adaptive routing cannot improve this value

Consider a finite connected undirected network of such independent services. At each step a protocol may choose an edge based on all previous results. No entanglement is supplied initially, and a failure supplies no entanglement across the failed link. The cost counts attempts, including failed ones. For a terminating exact Bell preparation define

$$
D_s(A,B)=-s^{-1}\log_2\sup_\pi\mathbb E_\pi 2^{-sN_\pi}.
$$

**Claim.** $D_s$ is the shortest-path distance with edge lengths $d_s(p_e)$.

A fixed shortest path attains this value by retrying each edge and swapping. For the converse, let $S$ be the set of edges on which a success has occurred. Give these edges zero length, even if their resources were consumed. Let $D(S)$ be the resulting shortest distance and put $V(S)=2^{-sD(S)}$. Setting one additional edge to zero saves at most its original length, so

$$
V(S\cup\{e\})\le 2^{s d_s(p_e)}V(S).
$$

Conditionally on choosing $e$, the expected discounted value after one step is at most

$$
2^{-s}\big(1-p_e+p_e2^{s d_s(p_e)}\big)V(S)=V(S).
$$

A terminating preparation must have a path of successes, since otherwise the two terminals would still be separated by a cut across which no entanglement was created. Hence $V=1$ at termination. Iterating the bound up to a finite stopping horizon and taking the limit gives $\mathbb E_\pi 2^{-sN_\pi}\le V(\varnothing)$. This proof allows adaptive routing. It assumes no alternative quantum path through failed trials, correlated erasures or initially shared stock.

The [numerical check](results.json) solves the optimization recursively for each set of successful links on the octahedron and on a second graph with unequal probabilities. It tests four choices of $s$ including the mean-cost endpoint. Across $4(4096+64)=16640$ states and parameter choices the largest discrepancy with shortest paths was below $3\times10^{-15}$.

## 5. The two limits

The distinction between state and process becomes visible when we tie their scales together by the unit-charge convention of Section 4.

$$
\begin{aligned}
s\downarrow0\quad(\kappa\to\infty):&& d_s(p)&\longrightarrow 1/p,\\
s\to\infty\quad(\kappa\downarrow0):&& d_s(p)&=1-\frac{\log_2p}{s}+o(1/s).
\end{aligned}
$$

The first limit takes the mean number of attempts. The second keeps the cheapest possible successful run. Its first correction still records $-\log_2p$. Equivalently, for a fixed measured distance $d=1/p$ and $0<p<1$, strict Jensen inequality gives $s^{-1}\log_2(1-p+p2^{sd})>1$ for every $s>0$. At $p=2/3$ and $s=1$ the value is $1.14988$ attempts. We cannot impose both pricing conventions simultaneously at positive $s$.

### The hub in note 02

For terminal success probabilities $1,1/2,1/3$, let $w_i=d_s(p_i)$. The shortest path joins two terminals through the hub and costs $w_i+w_j$. These are exactly the weights used in Section 2, so the spectral point on the three terminals is now selected by the service data and the choice of $s$.

| $s$ | $AB$ | $AC$ | $BC$ |
|---:|---:|---:|---:|
| Mean limit | 3 | 4 | 5 |
| 0.1 | 2.9352 | 3.8134 | 4.7485 |
| 1 | 2.5850 | 3.0000 | 3.5850 |
| Infinite limit | 2 | 2 | 2 |

To recover the ordinary spectrum **on the measured $3,4,5$ triangle**, first extract the mean costs from the preparation records, then hold these lengths fixed and take $\kappa\downarrow0$ in Section 2. This is a two-step construction. Identifying both scales throughout the limit gives the equilateral triangle instead.

### The microscopic model in note 08

At the reference $p=2/3$, $\delta p=-\delta\langle K\rangle/3$. Replacing the operational edge length by $\ell=d_s(p)$ gives, from the same area and entropy derivatives as [note 08](../../../theory/review/08-microscopic-realization.md),

$$
\eta_s=\frac{6\sqrt3\log 3}{d_s(p)[-\partial_p d_s(p)]},
$$

where $\log 3$ is the natural logarithm. The measured mean gives $\eta_0=3.38285$ nats per square attempt. At $s=1$ the coefficient is $6.65168$. As $s$ increases without bound, $\partial_p d_s$ tends to zero and the limiting length loses its physical response to occupation. A limiting coefficient inferred by division then diverges.

Two limitations remain when the measured mean lengths are used for the ordinary spectral comparison.

1. The three edges of one equilateral face of length $\ell$ give a spectral price $3\ell/2$ for a normalized GHZ state. Under the one-shot erasure protocol, connecting three terminals requires at least two successful transmissions. Two successes along a tree suffice by preparing two pairs, applying a controlled gate at the common vertex and measuring the extra qubit with a communicated correction. At $\ell=3/2$ this gives a spectral price of $2.25$ and an expected physical cost of $3$ attempts. The agreement on Bell states does not extend automatically to all tasks.
2. The octahedral equator has side lengths $\ell$ and shortest-path diagonals $2\ell$. The [ordinary spectral four-point inequality](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=23) would require $8\ell^2\le4\ell^2$. The global graph metric fails at every scale. This excludes a global ordinary spectral point for these prices. It does not assert the same inequality for every positive-exponent LOCC point.

## 6. Consequence for QRT

Keep the physical distribution of attempts and the state spectrum as separate data. The first fixes a distance once we choose how to charge for preparation. The second tests which resource conversions are consistent with those distances. They can agree on normalized Bell states and on shared-edge prices while disagreeing on the cost of a multipartite preparation.

What remains open here is a probability-sensitive continuation on general Euclidean charts beyond the triangle construction, together with a physical reason for the choice of calibration. We have not classified the spectrum of arbitrary quantum channels, coherent routing or catalytic processes.

## Reproduction

Run the following in this directory with Python and NumPy installed.

~~~powershell
python probability.py --verify
~~~

The [script](probability.py) compares the edge optimization with the closed formula, tests the branch shift, solves the adaptive routing problem and differentiates the entropy and Heron area on one face. Running without the verification flag regenerates the [record](results.json).
