# Can the transmission symmetry follow from microscopic dynamics?

In the [octahedral network](../README.md) the response of area became proportional to the response of entropy at one setting of the carrier. Changing the phase of the transmission gate spoiled the result without changing any of the equilibrium properties of the links. We would like to know whether the apparatus itself can acquire the required response through its dynamics.

**The original link dynamics leaves the phase undetermined.** We can derive the symmetry in an extension of the same network by allowing a path qubit to exchange excitations with the two link qubits. The calculation also separates two conditions that coincided in the original gate. The area law needs the transmission probability to be affine in the mean occupation after equilibration. Interchanging transmission and erasure upon complementing both bits is a stronger condition.

## 1. Why the original gate cannot select its phase

Let $n_a,n_b$ be the two occupation projectors and $K=n_a+n_b$. The previous gate had probabilities

$$
P_{ij}=\cos^2\!\left[\frac{\pi}{4}+\phi+\alpha(i-1/2)+\beta(j-1/2)\right].
$$

Swapping the two qubits removes the difference between the single-occupation readings. It leaves the coefficient of double occupation unchanged,

$$
\chi=P_{11}+P_{00}-P_{10}-P_{01}
=2\sin(2\phi)\sin\alpha\sin\beta .
$$

At $\alpha=0.23,\ \beta=0.49$, the choices $\phi=0$ and $\phi=0.12$ give $\chi=0$ and $\chi=0.0510072$ with identical link evolution. The parameter $\phi$ enters only when we read the link. Any derivation from that evolution alone would have to predict the same answer in these two experiments.

We therefore keep the edge state, transmission cost and regional entropy of the original model, and replace its prescribed readout by a microscopic interaction. This changes the apparatus. It does not cause a pre-existing value of $\phi$ to relax.

## 2. An exchange contact

A carrier has a logical qubit and a path qubit $c$. The logical qubit is a spectator. After contact with the link, $c=0$ routes the logical qubit to the receiver and $c=1$ flags an erasure. Each charged attempt uses a fresh link preparation. The entropy measurement uses a separate copy of the link before contact, since the carrier can take an excitation away.

In units with $\hbar=1$, take

$$
H=\sum_{i=a,b,c}\epsilon_i n_i
+\sum_{i<j}V_{ij}n_i n_j
+\sum_{j=a,b}J_j(\sigma_c^+\sigma_j^-+\sigma_j^+\sigma_c^-).
$$

Both hoppings are nonzero. We allow different hopping strengths, arbitrary site energies and arbitrary diagonal interactions. The contact conserves $N=K+n_c$. In particular the interaction energy of a double occupation can differ from the sum of two single occupation energies.

### A microscopic source of dephasing

At random times a fresh environmental qubit collides with site $i$ through the controlled phase $\exp(i\pi n_i n_{\rm env})$. The environmental qubit is occupied with probability $q=1/4$, as in the link reference. Tracing it out sends $\rho$ to $(1-q)\rho+qZ_i\rho Z_i$, with $Z_i=I-2n_i$. For independent Poisson arrival rates $\nu_i>0$ the reduced dynamics is

$$
\frac{d\rho}{dt}=\mathcal L\rho
=-i[H,\rho]+\sum_i q\nu_i(Z_i\rho Z_i-\rho).
$$

This collision does not exchange occupations with the environment. Each collision preserves the identity operator even though the environmental populations are unequal. The environment can exchange energy with the interacting system through the switched couplings. The stationary state of the contact need not be a finite-temperature Gibbs state of $H$. For related spin transport with dephasing see [Žnidarič's analysis of an open quantum chain](https://arxiv.org/abs/1005.1271).

### Why the path qubit receives one third of the occupation

For any operator $Y$, the real part of the Hilbert–Schmidt product with the generator is

$$
\operatorname{Re}\operatorname{Tr}(Y^\dagger\mathcal L Y)
=-\frac12\sum_i q\nu_i\|[Z_i,Y]\|_2^2 .
$$

An eigenoperator with zero decay rate must commute with every $Z_i$, so it is diagonal in the occupation basis. For diagonal $Y$, the commutator with $H$ is purely off diagonal. An eigenoperator of this form must therefore have zero frequency and commute with $H$. Its diagonal values agree on any two configurations connected by hopping.

With both links to $c$ active, all configurations with the same $N$ communicate. For example, an excitation on $a$ can reach $b$ through $c$, and in the two-excitation sector the vacancy can follow the same path. The only stationary operators are linear combinations of the four sector projectors $\Pi_s$ for $s=0,1,2,3$. The sector weights are conserved. Since the finite quantum channel is bounded in time, there can be no growing Jordan block at zero, so

$$
\rho_\infty=\sum_{s=0}^3
\frac{\operatorname{Tr}(\Pi_s\rho_0)}{\binom{3}{s}}\Pi_s .
$$

In the sector with $s$ excitations, the fraction of configurations with $c$ occupied is $s/3$. Thus for a path qubit entering with population $r$,

$$
\boxed{p_{\rm tr}=1-\frac{r+\langle K\rangle}{3}.}
$$

The factor $1/3$ comes from counting the accessible configurations. No equality of the three site energies or hopping amplitudes went into the count. The result also holds for coherent link states and follows for any initial joint state with the stated means. For a measurement on the link alone we prepare the path independently and keep $r$ fixed.

## 3. Deriving the complementary probabilities

For every $r$ the effective measurement on the link is

$$
E_r=(1-r/3)I-K/3 .
$$

Hence $\chi=0$ even if we inject the path in the pure state $|0\rangle$. To recover the stronger symmetry we compute

$$
P_{ij}+P_{1-i,1-j}=\frac{4-2r}{3}.
$$

This is one exactly when $r=1/2$. We can obtain this population by letting the path evolve before contact under $H_{\rm in}=\Omega X_c+\delta n_c$ with $\Omega\ne0$ and the same dephasing collisions. The stationary operator must be diagonal and commute with $X_c$, so it is proportional to the identity. From either initial port, even with a detuning $\delta$, the path relaxes to $I/2$.

For a long preparation followed by a long contact we therefore predict

$$
(P_{00},P_{10},P_{01},P_{11})
=\left(\frac56,\frac12,\frac12,\frac16\right).
$$

These are precisely the probabilities of the old rotation with $\phi=0$ and $\alpha=\beta=\frac12\arcsin(2/3)$. This equivalence concerns the transmission probabilities. The exchange contact disturbs the link and need not reproduce the conditional output states of the old gate.

The two stages have different conservation laws. The entrance Hamiltonian mixes the two path states, while the contact conserves total occupation. We assume that passage through the apparatus switches between these interactions. A derivation of this switching from an autonomous carrier trajectory remains open.

## 4. The resulting area law

In the original network the reference occupation per link qubit is $q=1/4$. With $r=1/2$ we have $p=2/3$ and the expected cost per successful Bell pair is $1/p=3/2$ attempts. The direct edge remains cheaper than a path through another station. Let $B$ be the face-edge incidence matrix and $k_e=\delta\langle K_e\rangle$. For an equilateral face, differentiating Heron's formula with lengths $1/p_e$ gives

$$
\delta A=-\frac{B\,\delta p}{2\sqrt3\,p^3}
=\frac{Bk}{6\sqrt3\,p^3}.
$$

The six edge qubits bordering each face have an additive reference modular Hamiltonian, so the entropy first law gives $\delta S=(\log 3)Bk$. Therefore

$$
\boxed{\delta S=\eta\,\delta A,\qquad
\eta=6\sqrt3\,p^3\log 3=3.38284854}
$$

in nats per square attempt. A path entering empty gives $p=5/6$ and $\eta=6.60712605$ in the same units. The two preparations both yield proportionality with different absolute calibrations. In either case we use the same apparatus on all edges.

### Numerical checks

The [calculation](contact.py) builds the three-qubit generator and projects onto its stationary space using left and right null vectors. It then evolves the transmitted-port projector backwards to obtain the full $4\times4$ measurement on the link. This checks the coherences as well as the four diagonal probabilities.

The principal contact has site energies $(0.72,-1.17,0.36)$ in order $c,b,a$, hoppings $(1.31,0.79)$ to $b,a$, interactions $(1.04,-0.47,0.85)$ in order $cb,ca,ba$ and collision rates $(2.6,3.1,1.7)$. The entrance uses $\Omega=0.87$, $\delta=1.19$ and arrival rate $2.85$. Starting from an empty path, the following errors compare the numerically evolved effect with $E_{1/2}$. Each stage lasts the indicated time in the chosen inverse energy units.

| Time per stage | Operator norm error | Double occupation coefficient $\chi$ |
|---:|---:|---:|
| 1 | 0.17585 | −0.03734 |
| 3 | 0.02989 | 0.01128 |
| 10 | 0.000141 | 0.0000308 |
| 30 | $5.74\times10^{-11}$ | $-1.50\times10^{-11}$ |

The operator norm bounds the error in transmission probability for every normalized link state. In a separate sweep of 32 contacts with unequal fields, interactions, hoppings and collision rates we checked each at $r=0,1/2,1$. The largest stationary operator error in the 96 comparisons was approximately $5.98\times10^{-15}$. The times above apply to the principal contact only. For example, taking a hopping amplitude towards zero can greatly increase the relaxation time.

For the network we used three diagonal and twelve coherent traceless directions of a two-qubit state, each distributed over an eleven-dimensional space of zero-sum edge weights. These 165 perturbations preserve the total mean occupation and volume to first order. We differentiated the regional entropy from the eigenvalues of the edge states along product preparations and independently calculated each area from the measured transmission probabilities. The relative Frobenius error $\|\eta H_A-H_S\|_F/\|H_S\|_F$ for the two derivative matrices was $2.56\times10^{-9}$ with the relaxed path. Both response matrices and their vertical concatenation had rank six.

### Controls

Disconnecting $b$ from the path leaves a separate conserved occupation. The measurement becomes $p=3/4-\langle n_a\rangle/2$ for a relaxed path. Its four probabilities still obey the complement condition, but it distinguishes the two single-occupation preparations. Without a separate swap averaging step it fails the common response test.

We also added a directed jump $\sqrt{1.4}\,\sigma_c^+\sigma_a^-$ to the principal contact. This conserves total excitation number while breaking preservation of the identity within the accessible sectors. The limiting probabilities were $(0.77002,0.33762,0.33762,0.06761)$ and $\chi=0.16238$. A variation of double occupation at fixed mean occupation can again change the area while leaving the entropy stationary.

## 5. Scope

We can trace the common response to conservation of occupation, connectivity within each sector and collisions that preserve the identity and remove coherence. The complement symmetry also uses relaxation of the incoming path. These are explicit microscopic hypotheses whose consequences we can compute without fitting the entropy or prescribing a phase.

The contact is an open, staged apparatus with environmental qubits, a separate logical channel and a specified routing rule. We count attempts as in the previous study. We have not charged for waiting time, renewing the apparatus or preparing the environment. Exact proportionality here is a long-time statement. The geometry is still a regular octahedron with six independent face responses and zero first variation of total area at fixed volume. The calculation leaves the continuum fixed-volume ball and the normalization of gravitational coupling open.

## Reproduction

With NumPy and SciPy installed, run the following from this directory.

~~~powershell
python contact.py --verify
~~~

The script reuses the incidence matrix, reference populations and tangent basis of the [original calculation](../test_network.py). It checks the stationary effects, finite-time evolution, parameter sweep, network responses and controls against the [numerical record](results.json). Running without the verification flag regenerates the record.
