# How do resource costs give rise to a metric?

*Quantum Relational Theory · Review note 02*

## 2.1. Resource theory

A resource theory specifies the transformations we can perform freely and the resources we have to supply for the remaining transformations. In the Bell pair preparation problem of [note 01](01-what-constitutes-a-quantum-relation.md), we take local operations, classical communication and storage to be free and charge one unit for each attempted transmission, including failed attempts. We start without shared entanglement and allow the same laboratories to assist in every preparation.

Let $\Pi_{ij}$ be the set of protocols that terminate with probability one and produce an exact Bell pair shared by $i$ and $j$. If $N_\pi$ is the number of charged transmissions in a run of $\pi$, define

$$
C_{ij}=\inf_{\pi\in\Pi_{ij}}\mathbb E[N_\pi].
$$

We assume that we can run two protocols on fresh registers with the same initial resources, retaining the output of the first while we run the second. Their costs add because we count all transmissions. The distinction matters if we decide instead to measure elapsed time or charge for storage.

Assume that each pair of laboratories admits a preparation of finite expected cost. For any $\varepsilon>0$, we can choose two protocols with expected costs below $C_{AC}+\varepsilon/2$ and $C_{CB}+\varepsilon/2$. Once both pairs are available, $C$ measures its two qubits in the Bell basis and sends the outcome to $B$, which applies the corresponding Pauli correction. This [entanglement swap](https://arxiv.org/pdf/0809.3629#page=1) leaves $A$ and $B$ sharing a Bell pair at no additional cost, so

$$
C_{AB}\leq C_{AC}+C_{CB}+\varepsilon.
$$

Since we can make $\varepsilon$ arbitrarily small,

$$
\boxed{C_{AB}\leq C_{AC}+C_{CB}.}
$$

This argument also covers the case in which no single protocol attains the infimum.

The remaining metric properties have direct physical interpretations. Costs are nonnegative, and $C_{ii}=0$ because a laboratory can prepare both halves of a Bell pair locally. We have $C_{ij}=C_{ji}$ because the target is the same shared pair in either order. The cost of transmitting an unknown state from $i$ to $j$ would be a different task, for which symmetry could fail.

For these costs to define a metric, distinct laboratories must have positive separation,

$$
i\ne j\quad\Longrightarrow\quad C_{ij}>0.
$$

In the model above, every successful preparation between distinct laboratories requires at least one charged transmission, since local operations and classical communication cannot create entanglement from a product state. In a model that supplies free Bell pairs, distinct laboratories could have zero cost. In that case the triangle inequality implies that they have identical distances to every other laboratory, so identifying laboratories at zero distance gives a metric on the resulting classes.

## 2.2. Why introduce the asymptotic spectrum?

We already have a metric under the preceding assumptions. What do we gain by introducing a theory of tensors?

The argument so far compares protocols with a single target. Suppose we can prepare several pairs together, or distribute a coherent quantum label among three or more laboratories. We would like to know whether the prices we assigned to pairs are consistent with the conversions available among all these resources. For this purpose QRT uses a particular mathematical model of resource conversion.

Fix a set $V$ of at least two laboratories. Represent a multipartite pure state by an unnormalized tensor

$$
T\in\bigotimes_{i\in V}\mathbb C^{n_i}.
$$

We write $T\preceq T'$ if there are local linear maps $L_i$ such that

$$
T=\left(\bigotimes_{i\in V}L_i\right)T'.
$$

In this convention the resource on the right supplies the one on the left. This relation is reflexive because we can use identity maps and transitive because we can compose the maps at each laboratory. Such a relation is called a **preorder**.

This choice of free transformation is called *tensor restriction*. It retains the possibility of a successful local filtering outcome and discards its probability. For example, for $0<p<1$ an invertible diagonal map on the first qubit converts

$$
\sqrt p\,|00\rangle+\sqrt{1-p}\,|11\rangle
\quad\text{into}\quad
|00\rangle+|11\rangle,
$$

and its inverse converts back. As $p$ approaches zero, the two tensors remain equivalent under restriction even though the probability of obtaining a Bell pair by filtering the normalized input tends to zero for this filter. We therefore need a separate argument whenever we identify a spectral price with an expected experimental cost.

### Combining resources

The tensor product $T\otimes T'$ describes having both resources available, with each laboratory holding its factors from both tensors. The direct sum $T\oplus T'$ places the two possibilities in distinct local subspaces, so that every laboratory has a coherent record of the same choice.

For example, let $1$ denote the product tensor with a one-dimensional factor at each laboratory. Then $1\otimes 1$ is again a product tensor, whereas

$$
1\oplus 1=|0\cdots 0\rangle+|1\cdots 1\rangle
$$

is a coherent bit shared by all the laboratories. This example explains why the rule for adding resources contains information about entanglement even when each summand is a product state.

After identifying mutually convertible tensors, these two operations give a commutative semiring $\mathcal T_V$ with zero tensor $0$ and product unit $1$.

## 2.3. Spectral points and prices

A **spectral point** is a function $F:\mathcal T_V\to\mathbb R_{\geq 0}$ that satisfies

$$
\begin{aligned}
F(0)&=0, & F(1)&=1,\\
F(T\oplus T')&=F(T)+F(T'),\\
F(T\otimes T')&=F(T)F(T'),\\
T\preceq T'&\ \Longrightarrow\ F(T)\leq F(T').
\end{aligned}
$$

A concrete example is the matrix rank obtained by grouping all tensor indices on one side of a fixed bipartition into a row index and the remaining indices into a column index. Local maps cannot increase this rank, block diagonal sums add ranks and Kronecker products multiply them.

The collection of all spectral points is the *asymptotic spectrum*. To understand the adjective, suppose that we want $n$ copies of $T$ and allow ourselves $n+o(n)$ copies of $T'$, so the excess number of copies per target tends to zero. The comparison takes the form

$$
T^{\otimes n}\preceq (T')^{\otimes(n+o(n))}.
$$

Applying any spectral point and taking $n$th roots gives $F(T)\leq F(T')$ in the limit. [Strassen’s duality theorem](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_2025.pdf#page=37) supplies the converse for the asymptotic preorder. If the inequalities hold for every spectral point, the asymptotic conversion is possible. A single point supplies one consistent evaluation of the resources. It need not decide every conversion.

For a nonzero tensor define its price by

$$
p_F(T)=\log_2 F(T).
$$

Every nonzero tensor can be restricted to a product tensor by selecting a nonzero coefficient, so $F(T)\geq 1$. The price is therefore nonnegative. Taking the logarithm gives

$$
p_F(T\otimes T')=p_F(T)+p_F(T').
$$

This is the reason for the logarithm in the distance formula. The costs that entered the triangle inequality added when we supplied two independent resources together.

## 2.4. Deriving the triangle inequality from tensor restriction

For a nonempty set $S\subseteq V$, write

$$
D_S(q)=\sum_{a=0}^{q-1}\bigotimes_{i\in S}|a\rangle_i
$$

with one-dimensional factors at the other laboratories. The tensor $D_{ij}(2)$ represents a Bell pair between $i$ and $j$. We keep the full set of laboratories fixed when comparing different pairs.

Consider the two pairs used in the entanglement swap. Grouping the two factors at $C$ together gives

$$
D_{AC}(2)\otimes D_{CB}(2)
=\sum_{a,b=0}^1 |a\rangle_A\,|a,b\rangle_C\,|b\rangle_B.
$$

Apply the linear functional $L_C=\langle 00|+\langle 11|$ at $C$. Since $L_C|a,b\rangle=\delta_{ab}$, the only surviving terms are

$$
\sum_{a=0}^1 |a\rangle_A|a\rangle_B=D_{AB}(2).
$$

This is one Bell measurement outcome up to normalization. The physical protocol in Section 2.1 accepts every outcome and corrects it. For the tensor preorder the existence of this one map suffices to prove

$$
D_{AB}(2)\preceq D_{AC}(2)\otimes D_{CB}(2).
$$

Monotonicity and multiplicativity now give

$$
F(D_{AB}(2))\leq F(D_{AC}(2))\,F(D_{CB}(2)).
$$

Choosing a common calibration $c>0$ for the region and taking logarithms, we obtain

$$
\boxed{\ell_{ij}=c\log_2 F(D_{ij}(2)),\qquad
\ell_{AB}\leq\ell_{AC}+\ell_{CB}.}
$$

The derivation uses an exact conversion of two pairs, so we need no limit here. The asymptotic spectrum enters when we ask how the same evaluation applies to arbitrary combinations of resources.

### When is the result a metric?

The pair is unordered, so $\ell_{ij}=\ell_{ji}$. A label held at a single laboratory is a product tensor, which gives $\ell_{ii}=0$. Furthermore,

$$
1\preceq D_{ij}(2)\preceq D_V(2)=1\oplus 1,
$$

where the second restriction follows by contracting every unwanted factor with $\langle 0|+\langle 1|$. Consequently $1\leq F(D_{ij}(2))\leq 2$, and every pair length lies in $[0,c]$.

The lengths define a metric on $V$ precisely when

$$
\boxed{F(D_{ij}(2))>1\quad\text{for every }i\ne j.}
$$

For example, take the matrix rank across the partition $A\mid BC$. Both $D_{AB}(2)$ and $D_{AC}(2)$ have rank two across this partition, while $D_{BC}(2)$ has rank one because both halves of the pair lie on the same side. We obtain

$$
\ell_{AB}=\ell_{AC}=c,\qquad \ell_{BC}=0.
$$

The rank satisfies every spectral axiom but cannot distinguish $B$ from $C$ by distance. Changing $c$ cannot repair this degeneracy.

## 2.5. A network in which the two costs agree

Consider three terminal laboratories connected only through a central station $H$. Each link $iH$ independently transmits a qubit with probability $\eta_i>0$ on each attempt, and an erasure leaves no shared entanglement across that link. We keep the assumptions of free local operations, classical communication and storage. Define

$$
r_i=\frac{1}{\eta_i}.
$$

The station can establish a Bell pair with each of $i$ and $j$ and then perform a swap at an expected cost $r_i+r_j$. To see why no protocol can do better, separate $i$ from the rest of the network. Until a transmission succeeds on $iH$, the state remains separable across that partition. Every successful protocol must therefore pay for at least the attempts up to the first success on $iH$. Their expected number is $r_i$. The same argument applies to $jH$, and the two sets of charged attempts are disjoint. Hence

$$
\boxed{C_{ij}=r_i+r_j\quad(i\ne j).}
$$

We can read the triangle inequality directly from this expression. For three distinct terminals,

$$
C_{ik}+C_{kj}-C_{ij}=2r_k.
$$

Preparing two separate pairs through terminal $k$ requires two successes on its link, which accounts for the extra $2r_k$ attempts on average.

### Matching the spectral prices

Take the terminals as the parties of the tensor model and let $s=r_A+r_B+r_C$. The station assists with preparation and holds no part of the final pair. Assign weight $\theta_i=r_i/s$ to the partition separating terminal $i$ from the other two.

The [quantum functional of Christandl, Vrana and Zuiddam](https://arxiv.org/pdf/1709.07851#page=9) for these single-party partitions gives a spectral point $F_\theta$. Its logarithm maximizes the weighted sum of the single-party entropies in bits over normalized states obtainable by local filtering, allowing limits. For a Bell pair $ij$, only $i$ and $j$ can have nonzero entropy, each bounded by one bit. The Bell pair already attains both bounds, so

$$
\log_2 F_\theta(D_{ij}(2))=\theta_i+\theta_j
=\frac{r_i+r_j}{s}.
$$

If an independent calibration assigns a length $\xi$ to one charged attempt, taking $c=\xi s$ yields

$$
\ell_{ij}=c\log_2 F_\theta(D_{ij}(2))=\xi C_{ij}.
$$

Here the measured success probabilities determine the relative prices. Multiplying by $\xi$ fixes the unit. We have matched the two descriptions for the pair preparations of this network.

### A numerical example

Let $\eta_A=1$, $\eta_B=1/2$ and $\eta_C=1/3$. Then $(r_A,r_B,r_C)=(1,2,3)$ and $c=6\xi$. The distances are

$$
\ell_{AB}=3\xi,\qquad \ell_{AC}=4\xi,\qquad \ell_{BC}=5\xi.
$$

The three terminal distances admit a Euclidean realization as a right triangle with its right angle at $A$, since $(3\xi)^2+(4\xi)^2=(5\xi)^2$. We needed no coordinates to obtain these lengths.

What happens if we include the station itself as a fourth point? Its distances to the terminals are $\xi,2\xi,3\xi$. Since $\ell_{AB}=\ell_{AH}+\ell_{HB}$, a Euclidean realization would have to place $H$ on the segment $AB$. The same equality for $AC$ puts $H$ on $AC$ as well. Those two segments meet only at $A$, yet $\ell_{AH}=\xi>0$.

Thus the same preparation rule gives a metric on all four laboratories, although no Euclidean space can realize all six distances simultaneously. This distinction leads to the next question in QRT. Given a table of calibrated distances, how can we decide whether it describes a Euclidean simplex and recover its dimension, angles and volume?

The physical question of whether matter propagates according to this geometry remains open even when the simplex exists.

*Manuscript reference.* [Section 3](../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex) develops the resource construction, and [Appendix A](../../manuscripts/geometry-of-relationships/source/appendices/a_spectral.tex) gives the conditions for extending a table of prices to a spectral point.
