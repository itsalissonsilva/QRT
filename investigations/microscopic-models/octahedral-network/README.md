# Can equilibrium or quantum chaos force area and entropy to respond proportionally?

In the [centred ball experiment](../../../theory/review/archive/microscopic-model-comparison.md), changing the phases of the bonds changed the area while leaving the entropy fixed. We would like to know whether that freedom survives once we let the bonds equilibrate.

We can answer this question exactly in a finite quantum network. **Exchange forces a common response on six independent face deformations when the transmission probability averaged over exchange is affine in the conserved occupation.** The same exchange fails when the detector can distinguish two ensembles with the same mean occupation through their probabilities of double occupation. A change of the detector phase takes us between the two cases without changing the equilibrium state or the dynamics.

We also keep the detector at the setting that passes the exchange test and replace random exchange by a fixed interacting unitary drive. The drive has spectral statistics close to the unitary random matrix control in four tested sectors. Each sector still admits a stationary perturbation that changes a face area at zero first-order entropy cost.

## 1. The microscopic system

Take the six vertices of an octahedron as stations. Each of its twelve edges carries two qubits with occupation projectors $n_a,n_b$. Define

$$
K_e=n_a+n_b,\qquad D_e=n_a-n_b,\qquad Q_e=n_a n_b.
$$

The bare energy is $H_0=\Delta\sum_e K_e$. We start with a product Gibbs state with occupation $q=1/4$ on every qubit, so $\lambda=\beta_{\rm th}\Delta=\log 3$. Both release protocols conserve every $K_e$. This is a restriction of the model. A stationary ensemble can remember where the energy was placed.

For a face $f$, the accessible region consists of the six qubits on its three edges. Let $B_{fe}$ equal one when edge $e$ belongs to $f$ and zero otherwise. At the reference, the logarithm of the reduced state is a constant minus $\lambda\sum_{e\in f} K_e$. Writing $k_e,d_e,u_e$ for the changes in the expectations of $K_e,D_e,Q_e$, the entropy first law gives

$$
\delta S_f=\lambda (Bk)_f .
$$

This is the von Neumann entropy of the physical edge registers in nats. The same formula holds for correlated variations because the reference logarithm is additive. The faces overlap, so adding their entropies would count each edge twice at first order. We keep the eight readings separate.

### Measuring a length

A carrier with an unknown qubit and a path degree of freedom crosses an edge through a controlled rotation. The angle is

$$
\theta=\frac{\pi}{4}+\phi+\alpha(n_a-1/2)+\beta(n_b-1/2),
\qquad \alpha=0.23,\quad\beta=0.49 .
$$

The transmitted port has amplitude $\cos\theta$ and the erasure port flags failure. The rotation acts identically on both logical states. Each attempt uses a fresh preparation of the edge, with no separate access to its controls in the communication task. Repeating the attempt on half of a locally prepared Bell pair costs $1/p_e$ attempts on average, where $p_e=\langle\cos^2\theta\rangle$.

We give one attempt unit length. In this service model the only nonlocal resources available to the stations are the successful transmissions. To connect two stations by a terminating protocol, the graph of successes must contain a path between them. The expected number of attempts on each edge is the expected number of successes there divided by $p_e$, even with adaptive choices, since each new trial has the same conditional success probability. The expected cost is therefore bounded below by the shortest path with lengths $1/p_e$. Swapping along that path attains the bound. At both reference settings each direct edge costs less than two attempts, so a detour cannot undercut it for small variations.

We reconstruct each face from its three lengths by Heron's formula. At an equilateral reference with probability $p$ and side $\ell=1/p$, the derivative with respect to each side is $\ell/(2\sqrt3)$. Thus

$$
\delta A=-C B\,\delta p,\qquad C=\frac{1}{2\sqrt3\,p^3}.
$$

The entropy and communication measurements use repeated preparations of the same state. Neither measurement requires the result of the other.

### Holding the volume fixed

The twelve edge lengths locally determine the shape of a convex octahedron up to rigid motion. The coordinate Jacobian in the [calculation](test_network.py) has rank twelve at the regular reference. By symmetry each partial derivative of volume is the same, and uniform scaling of $V=\sqrt2\,\ell^3/3$ fixes it,

$$
\delta V=\frac{\sqrt2\,\ell^2}{12}\sum_e\delta\ell_e .
$$

We test a common preparation space with $\sum_e k_e=\sum_e d_e=\sum_e u_e=0$. This preserves mean energy and volume to first order at both detector settings. It also preserves the total area to first order by regularity. The nontrivial measurements are the **individual face areas**. This is a test of local responses on a closed surface and cannot establish the total area law for a geodesic ball.

Each of the three zero-sum vectors admits eleven independent components. In the basis $00,10,01,11$ the population tangent on an edge is

$$
(-k+u,\ (k+d)/2-u,\ (k-d)/2-u,\ u).
$$

All signs are physically accessible for sufficiently small changes since the reference has full support. On zero-sum vectors the six nonzero singular values of $B$ are $2,2,2,\sqrt2,\sqrt2,\sqrt2$. The six directions describe shapes of the surface. We have made no identification with six components of a spacetime stress tensor.

## 2. What does exchange remove?

Denote the four transmission probabilities by $P_{ij}=\cos^2\theta(i,j)$. Expanding the diagonal measurement in the basis $I,K,D,Q$ gives

$$
\begin{aligned}
\delta p&=-gk+td+\chi u,\\
g&=P_{00}-(P_{10}+P_{01})/2,\\
t&=(P_{10}-P_{01})/2,\\
\chi&=P_{11}+P_{00}-P_{10}-P_{01}.
\end{aligned}
$$

On each edge a Poisson clock of rate $\gamma$ swaps the two qubits. The observer does not retain the random history. Swapping reverses $D$ and preserves $K,Q$. The state averaged over the histories therefore has $d(\tau)=e^{-2\gamma\tau}d(0)$. The entropy derivative remains fixed, while the area derivative becomes

$$
\delta A(\tau)=CB\left(gk-t e^{-2\gamma\tau}d-\chi u\right).
$$

The dynamics has detailed balance at the reference because each swap is its own inverse and leaves the Gibbs state unchanged. This is equilibration under an open random exchange process. Any correlations or coherences invisible to the displayed first variations may remain.

For $g>0$, comparison on the $k$ directions fixes $\eta=\lambda/(Cg)$ without fitting a perturbed face. The other two families of preparations give the complete test,

$$
\boxed{\delta S=\eta\,\delta A(\infty)\ \text{for all allowed inputs}
\quad\Longleftrightarrow\quad \chi=0.}
$$

Sufficiency follows by substitution. For necessity, increase $u$ on one edge and decrease it on the opposite edge while holding $k=d=0$. This moves probability from the two singly occupied states to the empty and doubly occupied states on the first edge and reverses the transfer on the second. The entropy derivative vanishes. Faces incident on just one of the two edges change area whenever $\chi\ne0$. No recalibration of a positive $\eta$ can remove this discrepancy.

The detector gives $\chi=2\sin(2\phi)\sin\alpha\sin\beta$. At $\phi=0$, complementing both bits interchanges transmission and erasure. The average of the two single-occupation probabilities lies halfway between the empty and double probabilities. Exchange then removes the sole remaining contribution that distinguishes the two qubits. At $\phi=0.12$ radians the same dynamics retains a double-occupation contribution $\chi=0.0510072$.

### Quantitative check

For each variable we use an orthonormal basis of zero-sum changes and give the three variables equal weight. Let $H_A,H_S$ denote the resulting $8\times33$ derivative matrices. The relative error on this choice of inputs is

$$
\frac{\|\eta H_A-H_S\|_F}{\|H_S\|_F}
=\frac{\sqrt{t^2 e^{-4\gamma\tau}+\chi^2}}{g}.
$$

The numerical check differentiates the entropy and Heron area separately along all 33 inputs. The following entries give the error in percent.

| Detector phase | Initial | $\gamma\tau=1$ | $\gamma\tau=3$ | Equilibrium |
|:---|---:|---:|---:|---:|
| $0$ | 38.988 | 5.276 | 0.0966 | 0 exactly |
| $0.12$ | 39.009 | 15.541 | 14.7531 | 14.7528 |

At the symmetric setting $\eta=3.392265$ nats per square attempt. The stacked matrix of the two responses goes from rank twelve to rank six in the limit, while each instrument retains rank six. The numerical residual is $1.21\times10^{-9}$ before conversion to percent. With the detector detuned, the stacked rank stays twelve. The percentage depends on how we weight the inputs. The existence of the zero-entropy counterexample does not.

## 3. Does chaotic evolution give the same result?

We replace the clocks by a fixed periodic drive on the same 24 qubits. We order the edges along an Euler circuit so that successive edges touch. In each of three layers we apply a fixed two-dimensional unitary to the $K_e=1$ subspace of each edge and the identity to the remaining states. We then couple successive edges along the open ordering by gates $\exp(iJ_e D_eD_{e+1})$. The local rotations are sampled once from Haar measure and the couplings once from $[0.35,1.15]$. We repeat the same period $U$.

Every $K_e$ is conserved. In particular $Q_e=K_e(K_e-1)/2$ survives **any** drive with these conservation laws. The detuned counterexample of Section 2 can be prepared as a mixture proportional to the identity inside each occupation sector, so it is stationary even if scrambling within every sector is complete. The [review of thermalization in isolated systems](https://arxiv.org/abs/1509.06411) and the [study of operator spreading with conserved charge](https://arxiv.org/abs/1710.09835) give background on this distinction.

We therefore give the drive the more favourable test at $\phi=0$, where $\chi=0$. In a sector with the first $n$ edges singly occupied and the remaining edges empty, the period is a $2^n$ dimensional unitary. We compare consecutive eigenphase gaps around the circle using the mean of the smaller gap divided by the larger. The controls are an independent Haar unitary and independent uniform phases at the same dimension.

| Dimension | Fixed drive | Haar control | Independent phases | RMS diagonal $D_e$ |
|---:|---:|---:|---:|---:|
| 64 | 0.608 | 0.600 | 0.386 | 0.1373 |
| 128 | 0.609 | 0.602 | 0.366 | 0.1279 |
| 256 | 0.614 | 0.585 | 0.394 | 0.0844 |
| 512 | 0.624 | 0.627 | 0.395 | 0.0513 |

The spacing ratios are consistent with level repulsion. Four finite sectors of one drive cannot establish a thermodynamic chaos or thermalization claim. The last column measures the root mean square of $\langle j|D_e|j\rangle$ over active edges and eigenvectors of the period. With nondegenerate eigenphases these diagonal elements survive the infinite-time average. Small values for typical states still allow violations of an exact identity on the full preparation space.

### How much can scrambling suppress?

As a separate benchmark, suppose the eigenbasis within a sector is Haar distributed. An active $D_e$ has zero trace and $D_e^2=I$. For a uniformly random normalized vector $v$ in dimension $m$, the second moment of $|v\rangle\langle v|$ is $(I+\mathsf{Swap})/[m(m+1)]$, since it is invariant under common rotations, supported on the symmetric subspace and has unit trace. Contracting with $D_e\otimes D_e$ gives

$$
\mathbb E\!\left[\langle v|D_e|v\rangle^2\right]
=\frac{(\operatorname{Tr}D_e)^2+\operatorname{Tr}D_e^2}{m(m+1)}
=\frac{1}{m+1}.
$$

At $m=512$ the predicted root mean square is $0.0442$, compared with $0.0513$ for our drive. For a conditional probability tangent $w_j/m$ with $|w_j|\le1$, Cauchy–Schwarz bounds the residual imbalance on each edge by the root mean square of its diagonal entries. Scrambling can therefore suppress this error for bounded changes of population in the random eigenbasis model. It has no such effect on the double-occupation probability, which is constant within each sector and varies between sectors.

### Constructing a stationary counterexample

Write $F_{je}=\langle j|D_e|j\rangle$ in one sector of dimension $m$. Vary the conditional eigenstate probabilities by $\epsilon w_j/m$, keeping the weight of that sector in the original Gibbs state fixed. We choose $w$ perpendicular to both the constant vector and $F\mathbf1$. These constraints preserve normalization and the sum of the imbalances, hence also the volume. All $K_e$ remain fixed, so every face has zero entropy derivative.

To find a nonvanishing signal we project each face's vector of imbalance readings onto this allowed space and use the longest projection, rescaled to $\max_j|w_j|=1$. This is a deliberately selected preparation. The density matrix is positive for $|\epsilon|<1$ and commutes with $U$. No waiting time changes the result.

For the 512-dimensional sector the largest absolute face area derivative is $0.00272434$ per unit sector probability. The Gibbs weight of that sector is $2.61005\times10^{-5}$, giving a derivative of about $7.11\times10^{-8}$ in the full state. This small signal disproves exact proportionality at finite size for the stated preparations. It does not bound the error for local preparations in a large system. Preparing the witness requires control of eigenstate populations.

## 4. What can force proportionality?

For a general linear release let $\Pi$ denote its long-time projection on observables, using a time average for a closed finite system. If $M_f$ is the area derivative written as an observable and $L_f=-\log\rho_f$ is the reference modular Hamiltonian extended to the full system, the exact criterion is

$$
\operatorname{Tr}\!\left[X\,\Pi(L_f-\eta M_f)\right]=0
$$

for every admissible preparation tangent $X$ and every face. We assume the reference is stationary and the measurement apparatus is held fixed. The criterion follows by moving the linear release from the state to the observables in the trace. In this model the projected detector must be insensitive to all independent variations that entropy cannot see, and its remaining sensitivity to occupation must have the same coefficient on every edge.

We can even run the two mechanisms together. Add independent Poisson jumps by $U$ and $U^\dagger$ at equal rates to the swap process. In the Hilbert–Schmidt inner product the negative generator has a quadratic form that is a positive weighted sum of squared commutators with the jumps. Hence every stationary observable commutes with every swap and with $U$. The projection of $D_e$ vanishes because one swap reverses its sign, whereas $K_e,Q_e$ are fixed by all jumps. The exact criterion of Section 2 survives at any positive exchange rate. This argument depends on the symmetry of the exchange, independently of the spectrum of $U$.

The [earlier equilibrium theorem](../../statistical-mechanics/relational-mechanics/equilibrium.md) selected a unique map by transporting the implementations of a receiver. Here a different mechanism works directly on the physical registers. Exchange removes the imbalance, and a symmetry of the carrier removes sensitivity to double occupation. The symmetry is an input to the successful setting. We have no derivation that a microscopic vacuum must select it.

For gravitation we would also need the entropy of the appropriate region, a dynamical reason for the carrier coupling, and a continuum family of fixed-volume balls with a nonzero total area response. The six face directions establish a finite example of proportionality under equilibration. They do not establish the matter boost normalization or generalized entropy equilibrium of [note 07](../../../theory/review/07-gravitation.md).

## Can the carrier acquire the symmetry dynamically?

In a [three-qubit exchange contact](contact/README.md), the path of the carrier exchanges excitations with the two link qubits. Equilibration makes transmission depend only on their mean occupation. Relaxing the incoming path before contact also gives complementary transmission probabilities without setting a rotation angle.

## Reproduction

From this directory run the following with Python, NumPy and SciPy installed.

~~~powershell
python test_network.py --verify
~~~

The [script](test_network.py) regenerates the volume Jacobian, the eight response comparisons, the four spectral tests and the stationary witnesses in memory and checks them against the [saved results](results.json). Running without the verification flag writes a fresh record. The drive seed is 1900. The table uses one draw per control and dimension.
