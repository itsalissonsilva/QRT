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

How general is this agreement? Ordinary tensor restriction identifies $T$ with $\sqrt p\,T$ for every $p>0$. It therefore forgets the very probability that enters the physical cost $1/p$.

For example, replace the relay by three direct links of costs $3,4,5$. The pair distances are unchanged. To share a common bit the successful links must connect all three laboratories. Every connected set of successes has cost at least $3+4$ when each success is weighted by its mean cost. Retrying the two cheapest links attains this bound of $7$ attempts on average. Thus the same triangle can arise from two networks with different costs for the same multipartite state.

## Local geometry and curvature

Even in the first network we cannot place the relay in the plane of the triangle. It would have to lie on both $AB$ and $AC$, at unit distance from $A$. We must therefore determine on which sets of laboratories a Euclidean description is possible.

Choosing a vertex $0$, form the matrix

$$
 g_{ij}=\frac{d_{0i}^2+d_{0j}^2-d_{ij}^2}{2}.
$$

If $g$ is positive semidefinite it is the Gram matrix of the edges issuing from $0$. Its rank gives the dimension, and its entries determine the angles and volumes. In three dimensions we can join tetrahedra along isometric faces. The deficit $2\pi-\sum_{\sigma\supset e}\theta_{\sigma e}$ in the sum of the dihedral angles measures curvature around an interior edge $e$.

A transmission cost gives no duration. We must also determine which interventions can influence other measurements and how long signals take to propagate. Suppose these observations and the reconstructed distances admit a common smooth spacetime limit.

## Entropy and gravitation

Consider a ball $B$ of radius $\ell$ in the rest frame of an observer $u$ in Minkowski spacetime. At fixed volume the first variation of its boundary area and the entanglement first law for a conformal field near its vacuum give

$$
 \left.\delta A\right|_V=-\frac12\int_B w\,\delta R^{(3)}\,dV,\qquad
 \delta S_{\rm M}=\delta\langle K_B\rangle
 =\frac{2\pi}{\hbar}\int_B w\,\delta\langle T_{uu}\rangle\,dV,
$$

where $R^{(3)}$ is the spatial scalar curvature, $K_B$ the vacuum modular Hamiltonian and $T_{uu}$ the measured energy density. Both integrals have the same weight $w(r)=(\ell^2-r^2)/(2\ell)$.

Following Jacobson, suppose the generalized entropy is stationary at fixed volume and $\delta S_{\rm geom}=\eta\,\delta A$ for a universal $\eta>0$. Since the reference slice has vanishing extrinsic curvature, the Gauss equation gives $\delta R^{(3)}=2\delta G_{uu}$. Hence

$$
 0=\eta\left.\delta A\right|_V+\delta S_{\rm M}
 =\int_B w\left(\frac{2\pi}{\hbar}\delta\langle T_{uu}\rangle-\eta\,\delta G_{uu}\right)dV .
$$

Dividing by $\int_B w\,dV=4\pi\ell^4/15$ and shrinking the ball gives the local equation, provided the fields are continuous and the integrated errors are $o(\ell^4)$. Repeating this at every point for every observer yields the linearized semiclassical Einstein equation

$$
 \boxed{\delta G_{\mu\nu}=8\pi G\,\delta\langle T_{\mu\nu}\rangle,\qquad
 G=\frac{1}{4\hbar\eta}.}
$$

In the finite link models of QRT the mean occupation of a qubit can affect both its entropy and the cost of transmission. The open problem is to derive the entropy balance for an entire ball from the dynamics that determines these costs, and to test the predicted $G$ against the motion of an independent probe.
