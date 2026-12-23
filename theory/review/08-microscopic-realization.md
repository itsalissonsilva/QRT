# How can microscopic dynamics give rise to an entropy area law?

*Quantum Relational Theory · Review note 08*

## 8.1. Microscopic realization

In [note 07](07-gravitation.md) we assumed that the first variation of the geometric entropy of a region is proportional to the variation of its boundary area,

$$
\delta S_{\mathrm{geom}}=\eta\,\delta A.
$$

In [note 06](06-statistical-mechanics.md) we obtained such a relation by assembling a surface from triangular cells of fixed area. We would now like to keep the same cells and vary the distances between their vertices. Since we measure these distances by the cost of establishing Bell pairs, we need to understand how the state of a quantum link affects both its entropy and the transmission of a qubit.

Consider six laboratories connected by the twelve edges of an octahedron. Each edge $e$ carries two qubits $a,b$ with occupation projectors $n_a,n_b$. We write

$$
K_e=n_a+n_b,\qquad H_0=\Delta\sum_e K_e.
$$

We prepare the links in a product Gibbs state at inverse temperature $\beta$ and choose the mean occupation of each qubit to be $q=1/4$. We then have

$$
q=\frac{1}{1+e^{\beta\Delta}},\qquad
\beta\Delta=\log 3.
$$

For each triangular face we can determine the entropy of the six qubits on its three edges and reconstruct its area from the three transmission costs. We perform the two measurements on separate copies of the same preparation, since sending a carrier through a link can change its state.

## 8.2. The entropy of a face

Let $\rho_f^{(0)}$ be the reference state of the qubits belonging to a face $f$. Its modular Hamiltonian is

$$
-\log\rho_f^{(0)}=\beta\Delta\sum_{e\in f}K_e+\text{constant}.
$$

From the entanglement first law we obtain

$$
\boxed{\delta S_f=(\log 3)\sum_{e\in f}\delta\langle K_e\rangle.}
$$

The simplicity of this expression follows from the form of the reference state. We can introduce correlations in the perturbed state and the same first variation still applies.

We would like to determine whether the transmission cost depends on the same sum of occupations. In particular, the two qubits can have a given mean total occupation with different probabilities of being simultaneously occupied. A transmission measurement sensitive to this difference could distinguish preparations whose entropies agree to first order.

## 8.3. How does a carrier interact with a link?

In addition to the qubit carrying the information, let the carrier have a path qubit $c$. After interacting with the link, the carrier reaches the receiver if $c=0$. The other path signals a failed attempt. The interaction acts identically on the two logical states of the transmitted qubit.

During the contact, in units with $\hbar=1$, take

$$
H=\sum_{i=a,b,c}\epsilon_i n_i
+\sum_{i<j}V_{ij}n_i n_j
+\sum_{j=a,b}J_j
\left(\sigma_c^+\sigma_j^-+\sigma_j^+\sigma_c^-\right).
$$

The last term allows an excitation to move between the carrier and either end of the link. Both couplings must be nonzero, although their strengths can differ. We also allow different site energies and interactions between the occupations. The total occupation

$$
N=n_a+n_b+n_c
$$

is conserved during the contact.

We now allow each of the three qubits to interact at random times with fresh environmental qubits. A collision with site $i$ applies the phase $\exp(i\pi n_i n_{\mathrm{env}})$. If the environmental qubit is occupied, the collision reverses the relative phase of the two states of $i$. Otherwise it leaves them unchanged.

Taking the environmental occupation probability to be $q$, tracing out the environmental qubit gives

$$
\rho\longmapsto(1-q)\rho+qZ_i\rho Z_i,\qquad Z_i=I-2n_i.
$$

For independent Poisson collisions of rates $\nu_i>0$, the equation of motion becomes

$$
\frac{d\rho}{dt}=-i[H,\rho]+\sum_i q\nu_i(Z_i\rho Z_i-\rho).
$$

The collisions suppress coherences in the occupation basis while preserving the identity operator. This latter property holds even though the two environmental populations are unequal.

## 8.4. Equilibrium during transmission

Suppose first that there is a single excitation. It can occupy $a,b$ or $c$. At equilibrium the density matrix must be diagonal in this basis, since the rate of change of its purity is

$$
\frac{d}{dt}\operatorname{Tr}\rho^2
=-\sum_i q\nu_i\operatorname{Tr}
\left([Z_i,\rho]^\dagger[Z_i,\rho]\right).
$$

Every term must vanish in a stationary state. The equation of motion then reduces to $[H,\rho]=0$. For two configurations $x,y$ connected by hopping, this gives

$$
H_{xy}(\rho_{yy}-\rho_{xx})=0.
$$

The three configurations therefore have equal probabilities, so the excitation occupies the path qubit with probability $1/3$. With two excitations the vacancy can move between the same three sites. The path qubit is then occupied with probability $2/3$.

The empty and fully occupied states complete the four possibilities. In a sector with $s$ excitations we obtain

$$
\langle n_c\rangle_{\mathrm{eq},s}=\frac{s}{3}.
$$

The same dissipation argument excludes persistent oscillations. An operator with no decay must be diagonal, and the commutator of a diagonal operator with $H$ has no diagonal part. Its oscillation frequency must therefore vanish.

Let $r$ be the initial occupation probability of the path qubit. Since the weights of the four sectors are conserved, averaging over them gives the transmission probability of edge $e$,

$$
\boxed{p_e=1-\frac{r+\langle K_e\rangle}{3}.}
$$

The factor $1/3$ follows from the number of sites accessible to an excitation. We have obtained a transmission probability that depends only on the mean occupation of the link, even when its initial state contains coherences.

## 8.5. Where does the transmission symmetry come from?

Before the carrier reaches the link, suppose its two paths can mix according to

$$
H_{\mathrm{in}}=\Omega X_c+\delta n_c,\qquad \Omega\ne0,
$$

with the same phase collisions. As before, the stationary state must be diagonal. Since it must also commute with $X_c$, its two populations are equal. Hence

$$
\rho_c^{\mathrm{eq}}=\frac{I}{2},\qquad r=\frac12.
$$

Substituting this result into the transmission probability gives

$$
P_{00}=\frac56,\qquad P_{10}=P_{01}=\frac12,\qquad P_{11}=\frac16.
$$

Complementing both occupations interchanges the probabilities of transmission and erasure,

$$
\boxed{P_{ij}+P_{1-i,1-j}=1.}
$$

We can now distinguish the effects of the two stages. Equilibration during contact gives $\delta p_e=-\delta\langle K_e\rangle/3$ for any fixed entrance population. Equilibration before contact selects $r=1/2$, which gives the complementary probabilities and fixes the reference transmission cost.

## 8.6. Reconstructing the area

At our reference state $\langle K_e\rangle=2q=1/2$, so $p_e=p=2/3$. Each attempt uses a fresh preparation of the link. Sending half of a locally prepared Bell pair until transmission succeeds costs $1/p=3/2$ attempts on average. With the resource convention of [note 02](02-how-do-resource-costs-give-rise-to-a-metric.md), a path through another station costs at least two attempts. The direct edge therefore remains the shortest path for small variations.

Taking one attempt as our unit of length, we have

$$
\ell_e=\frac{1}{p_e},\qquad
\delta\ell_e=-\frac{\delta p_e}{p^2}
=\frac{\delta\langle K_e\rangle}{3p^2}.
$$

At the equilateral reference the area of a face is $A_f=\sqrt3\,\ell^2/4$. By symmetry its three partial derivatives with respect to the individual side lengths are equal. Varying all three sides together gives their sum, so each derivative is $\ell/(2\sqrt3)$. For an arbitrary variation of the three lengths we obtain

$$
\delta A_f=\frac{\ell}{2\sqrt3}\sum_{e\in f}\delta\ell_e
=\frac{1}{6\sqrt3\,p^3}\sum_{e\in f}\delta\langle K_e\rangle.
$$

Comparing with the entropy calculated in Section 8.2 gives

$$
\boxed{\delta S_f=\eta\,\delta A_f,\qquad
\eta=6\sqrt3\,p^3\log 3\simeq3.38285.}
$$

The coefficient is measured in nats per square attempt. If one attempt corresponds to a physical length $\xi$, the entropy per unit physical area is $\eta/\xi^2$.

## 8.7. What have we established?

In this system the mean occupation enters the entropy variation through the modular Hamiltonian of the face. It enters the area variation because the carrier exchanges excitations with the same qubits and samples their occupation at equilibrium. These two calculations determine a common coefficient for all eight faces.

The [numerical calculation](../../investigations/microscopic-models/octahedral-network/contact/contact.py) varied the site energies, interactions, hopping amplitudes and collision rates across 32 contacts. For each contact we checked three initial path populations. The largest error in the stationary transmission operator was below $6\times10^{-15}$. We also differentiated the entropy and area independently along 165 perturbations of the network that preserve the volume to first order. Six independent face responses remain, and the [relative discrepancy](../../investigations/microscopic-models/octahedral-network/contact/results.json) is approximately $2.6\times10^{-9}$.

There are two limitations to applying this result to gravitation. The first concerns the dynamics. We have specified an environment and two stages of the carrier's motion, and the exact relation holds in the limit of long equilibration times. We still need to determine whether a single autonomous Hamiltonian can produce these stages and select the same calibration.

The second concerns the region whose entropy we measure. The faces share edges, so summing their entropies would count each edge twice at first order. In addition, at a regular octahedron the first variation of the total area vanishes at fixed volume, even though the individual face areas can change. To complete the argument of note 07 we need a corresponding calculation for the entropy of an entire region whose boundary area has a nonzero first variation at fixed volume.

*Further reading.* The [microscopic derivation](../../investigations/microscopic-models/octahedral-network/contact/README.md) gives the stationary state in each occupation sector, the finite-time calculation and the dependence of the response on the entrance preparation.
