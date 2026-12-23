In Quantum Relational Theory (QRT) we ask whether the geometry of space can be recovered from the physical relations between quantum systems. Suppose, for instance, that we can identify two laboratories $A$ and $B$ by the observables they control, but have assigned neither of them a position. How far apart are they?

Let $C_{AB}$ be the least expected number of transmission attempts required to prepare a Bell pair between $A$ and $B$, starting without shared entanglement. We allow local operations, classical communication and storage at no cost. If the only available channel succeeds independently with probability $p$ and signals each failure, then

$$
 C_{AB}=\sum_{n=1}^{\infty}n p(1-p)^{n-1}=\frac{1}{p}.
$$

Varying $p$ changes the cost of preparing the pair while leaving its state unchanged.

Taking one attempt as the unit of length, we define $d_{AB}=C_{AB}$. If $C$ shares a Bell pair with each of $A$ and $B$, it can entangle them by a joint measurement on its two qubits. This gives the triangle inequality

$$
 d_{AB}\leq d_{AC}+d_{CB}.
$$

For example, let three laboratories communicate only through a relay, with mean link costs $1,2,3$. Each of the two links used in a preparation must succeed at least once. The distances between the terminals are therefore $3,4,5$. By the cosine rule the angle opposite the longest side satisfies

$$
 \cos\theta=\frac{3^2+4^2-5^2}{2\cdot3\cdot4}=0.
$$

We have obtained a right angle without specifying the positions of the terminals.

## Strassen's asymptotic spectrum
Can we extend the prices of Bell pairs to arbitrary multipartite states in a way that respects the possible conversions between them?

Represent a pure state by a tensor $T$ and write $T\preceq U$ if local linear maps transform $U$ into $T$. A point of Strassen's asymptotic spectrum is a normalized nonnegative function $F$ satisfying

$$
 F(T\oplus U)=F(T)+F(U),\qquad F(T\otimes U)=F(T)F(U),
$$

with $F(1)=1$ and $F(T)\leq F(U)$ whenever $T\preceq U$. The direct sum describes a coherent alternative and the tensor product describes having both resources. Strassen's theorem states that $U$ can supply $T$ asymptotically at unit rate if and only if $F(T)\leq F(U)$ for every spectral point.

Writing $D_{ij}=|00\rangle+|11\rangle$ for an unnormalized Bell pair, we seek a single $F$ and a scale $c>0$ that reproduce all the measured distances simultaneously,

$$
 \boxed{d_{ij}=c\log_2 F(D_{ij}).}
$$

The OpenAI paper *Euclidean geometry in the asymptotic spectrum of tensors* proves that every Euclidean configuration admits such an assignment. When the assignment extends to the whole plane, the price of $|000\rangle+|111\rangle$ is half the perimeter of the triangle. In our example this gives $6$, whereas three independent pairs cost $3+4+5=12$.

The relay can indeed prepare this state by establishing one pair on each link and teleporting one qubit to each terminal, at a mean cost of $1+2+3=6$. Such agreement must be checked physically, since ordinary restriction identifies $T$ with $\sqrt p\,T$ for any $p>0$ and loses the probability of success.

## From local geometry to curvature
The relay itself cannot be placed in the preceding triangle. It would have to lie on both segments of lengths $3$ and $4$, at unit distance from their common vertex. We must therefore check where the distances admit a Euclidean realization.

For a set of neighbouring laboratories, form the matrix

$$
 g_{ij}=\frac{d_{0i}^2+d_{0j}^2-d_{ij}^2}{2}.
$$

If $g$ is positive semidefinite it is the Gram matrix of the edges issuing from $0$. Its rank gives the dimension, and its entries determine the angles and volumes. In three dimensions we can join tetrahedra along isometric faces. The deficit $2\pi-\sum_{\sigma\supset e}\theta_{\sigma e}$ in the sum of the dihedral angles measures curvature around the edge $e$.

Two transmissions of equal cost may take different times. We determine causal order by testing which interventions can influence other measurements. We assume that signal propagation, clock readings and the reconstructed distances admit a common smooth spacetime limit.

## Entropy and gravitation
Consider a spatial ball $B$ of radius $\ell$ in the rest frame of an observer with four-velocity $u$ in Minkowski spacetime. We compare nearby configurations at fixed volume. To first order the area variation and the entanglement first law for a conformal field in its vacuum give, respectively,

$$
 \left.\delta A\right|_V=-\frac12\int_B w\,\delta R^{(3)}\,dV,\qquad
 \delta S_{\rm M}=\delta\langle K_B\rangle
 =\frac{2\pi}{\hbar}\int_B w\,\delta\langle T_{uu}\rangle\,dV,
$$

where $R^{(3)}$ is the spatial scalar curvature, $K_B$ is the vacuum modular Hamiltonian and $T_{uu}$ is the energy density measured by the observer. The same weight occurs in both expressions,

$$
 w(r)=\frac{\ell^2-r^2}{2\ell}.
$$

Following Jacobson, suppose that $S_{\rm gen}=S_{\rm geom}+S_{\rm M}$ is stationary at fixed volume, with $\delta S_{\rm geom}=\eta\,\delta A$ for a universal $\eta>0$. An increase in matter entropy must then be accompanied by a decrease in boundary area. Since the reference slice has vanishing extrinsic curvature, the Gauss equation gives $\delta R^{(3)}=2\delta G_{uu}$. Hence

$$
 0=\left.\delta S_{\rm gen}\right|_V
 =\int_B w\left(\frac{2\pi}{\hbar}\delta\langle T_{uu}\rangle-\eta\,\delta G_{uu}\right)dV .
$$

Dividing by $\int_B w\,dV=4\pi\ell^4/15$ and shrinking the ball gives $\eta\,\delta G_{uu}=(2\pi/\hbar)\,\delta\langle T_{uu}\rangle$ at its centre, provided the fields are continuous and the integrated errors are $o(\ell^4)$. Repeating this at every point for all observers gives the linearized semiclassical Einstein equation

$$
 \boxed{\delta G_{\mu\nu}=8\pi G\,\delta\langle T_{\mu\nu}\rangle,\qquad
 G=\frac{1}{4\hbar\eta}.}
$$

In a finite model of QRT the mean occupation of the qubits on each link determines both the transmission probability and the first variation of the entropy of a triangular face. This explains how an area response can arise. It remains to obtain the balance above for entire balls in one microscopic system and compare the predicted $G$ with an independent measurement of the gravitational coupling.
