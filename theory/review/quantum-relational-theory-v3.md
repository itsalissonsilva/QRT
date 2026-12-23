OpenAI showed in *Euclidean geometry in the asymptotic spectrum of tensors* that one can assign prices to tensors in such a way that the price of sharing a coherent bit between any two points of a Euclidean space is precisely their distance.

Let $x_1,\ldots,x_n$ be the sites at which we place the indices of a tensor $T$, and write $D_{ij}=|00\rangle+|11\rangle$ for an unnormalized Bell pair shared by $x_i$ and $x_j$. For any finite set of at least two distinct sites we can choose a point $F$ of Strassen's asymptotic spectrum and a scale $c>0$ such that for all pairs

$$
 \boxed{P(T)=c\log_2 F(T),\qquad P(D_{ij})=\|x_i-x_j\|.}
$$

The same $F$ evaluates all tensors on these sites. Moreover, the assignments can be chosen so that adding further sites leaves the prices of the original tensors unchanged.

To see what this requires, write $T\preceq U$ if $T$ can be obtained from $U$ by applying a linear map at each site. A spectral point is a nonnegative function with $F(1)=1$ satisfying

$$
 F(T\oplus U)=F(T)+F(U),\qquad F(T\otimes U)=F(T)F(U),
$$

and $F(T)\leq F(U)$ whenever $T\preceq U$. By Strassen's theorem, $U$ can supply $T$ asymptotically at unit rate if and only if this inequality holds for every spectral point. Taking logarithms makes the prices of independent resources additive.

Consider now three points $A,B,C$ forming a triangle of perimeter $L$. We can share three independent bits, one on each edge, or a single bit common to all three points. For any compatible assignment realizing distances throughout the Euclidean plane, the OpenAI paper gives

$$
 P(D_{AB}\otimes D_{BC}\otimes D_{CA})=L,\qquad
 P(|000\rangle+|111\rangle)=\frac L2 .
$$

More generally, the price of a common bit is the mean width of the convex hull of the sites, normalized to give a segment its length.

## The inverse problem

The theorem starts from a geometry and constructs a price. In Quantum Relational Theory (QRT) we ask how much of the geometry we can recover if we start instead from the physical cost of establishing quantum relations between systems.

Suppose three laboratories can communicate only through a relay $H$. They start without shared entanglement. Local operations, classical communication and storage are free. Each attempt to transmit a qubit costs one unit and succeeds independently with probability $p$. A failure is signalled and supplies no entanglement. The mean cost of establishing a Bell pair on a link is therefore

$$
 C(p)=\sum_{n=1}^\infty n p(1-p)^{n-1}=\frac1p .
$$

Let the costs on $AH,BH,CH$ be $1,2,3$, respectively. To entangle two terminals, each of their links must succeed at least once. Entanglement swapping at $H$ attains this bound. Taking one attempt as the unit of length, we obtain

$$
 d_{AB}=3,\qquad d_{AC}=4,\qquad d_{BC}=5.
$$

Since $3^2+4^2=5^2$, the angle at $A$ is a right angle. Furthermore, the relay can distribute a common bit by establishing one pair with each terminal and teleporting the three qubits. Its mean cost is $1+2+3=6$, precisely half the perimeter.

Ordinary tensor restriction identifies $T$ with $\sqrt p\,T$ for $p>0$, losing the probability that enters $1/p$. If we replace the relay by direct links of costs $3,4,5$, the triangle stays the same. Sharing a common bit requires successes on at least two links. Retrying the two cheapest until both succeed costs $3+4=7$ attempts on average, already above the spectral price of $6$.

## How can flat tetrahedra give rise to curvature?

Join two copies $ACB_1$ and $ACB_2$ of our triangle along $AC$. We can turn one face about $AC$ without changing any of the five lengths. A sixth measurement, say $d_{B_1B_2}=4$, fixes the shape of the tetrahedron $ACB_1B_2$.

Since $AB_1$ and $AB_2$ are perpendicular to $AC$, the angle between them is the interior dihedral angle $\theta$ at $AC$. The cosine rule in $AB_1B_2$ gives

$$
 \cos\theta=\frac{3^2+3^2-4^2}{2\cdot3\cdot3}=\frac19,
 \qquad \theta=\arccos(1/9)\simeq83.62^\circ.
$$

Suppose the regions share laboratories in such a way that $n$ tetrahedra $ACB_iB_{i+1}$ form a cycle around $AC$, with $B_{n+1}=B_1$. We can identify each common face $ACB_i$ provided both regions agree on its three lengths.

Take a section perpendicular to $AC$ at an interior point. Each tetrahedron contributes a sector of angle $\theta$, so a small circle of radius $r$ about that point has circumference $C(r)=nr\theta$. The angle missing from a full turn is the *Regge deficit*

$$
 \boxed{\epsilon_{AC}=2\pi-\frac{C(r)}r=2\pi-n\arccos(1/9).}
$$

For four tetrahedra the circle is shorter than $2\pi r$ and the deficit is $25.52^\circ$. For five it is longer and the deficit is $-58.10^\circ$. The curvature changes sign although all six lengths of each tetrahedron remain the same.

## Curvature from spectral prices

Near the edge the geometry is a cone times a line. The integrated Gaussian curvature of the cone is the deficit. Since the scalar curvature of this product is twice the Gaussian curvature, integrating along the edges of a closed triangulated three-manifold gives

$$
 \frac12\int R^{(3)}\,dV=\sum_e\ell_e\epsilon_e,\qquad
 \epsilon_e=2\pi-\sum_{T\supset e}\theta_{eT}.
$$

By the OpenAI result, the spectral price of sharing one coherent bit among the vertices of an edge, a face or a tetrahedron is its normalized mean width,

$$
 P(e)=\ell_e,\quad P(f)=\frac12\sum_{e\subset f}\ell_e,\quad
 P(T)=\frac1{2\pi}\sum_{e\subset T}\ell_e(\pi-\theta_{eT}).
$$

An edge belongs to as many faces as tetrahedra. The $\pi$ terms in $2\pi P(T)$ therefore cancel the face contributions, leaving

$$
 \boxed{\sum_e\ell_e\epsilon_e=2\pi\left(\sum_T P(T)-\sum_f P(f)+\sum_e P(e)\right).}
$$

Pair costs and the shared faces determine the left hand side. Using measured costs on the right also requires agreement with the spectral prices for three and four laboratories.
