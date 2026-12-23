# Can one autonomous Hamiltonian produce the transmission law?

In [review note 08](../../../theory/review/08-microscopic-realization.md) we used fresh environmental qubits to equilibrate the carrier before and during its contact with a link. Can the motion of the carrier itself give the same result?

**Yes for the transmission observable on an infinite track.** We can start with a definite path, evolve a closed system under one time-independent Hamiltonian and read the path once at time $t$. The probability converges to

$$
p_\infty=\frac56-\frac{\langle n_a+n_b\rangle}{3}.
$$

The limit holds at late times without averaging over readout times. The complete system remains in unitary evolution. A finite track approximates the result before reflections become appreciable, and the proportionality of the first variations holds even before the coefficient settles.

## 1. Why a finite apparatus requires care

For a closed system of finite dimension with fixed Hamiltonian $H$, the expectation of a fixed detector $M$ is a finite sum of the form

$$
p(t)=\sum_\omega c_\omega e^{i\omega t}.
$$

If $p(t)$ converges to a constant, multiply its difference from that constant by $e^{-i\omega t}$ and take a long-time average. This extracts $c_\omega=0$ for every nonzero frequency. Thus a detector that starts away from its limiting value cannot converge permanently in this setting. Equilibration for most times is a different question, treated for example by [Short and Farrelly](https://arxiv.org/abs/1110.5759).

We allow one unbounded coordinate, the position of the carrier on a track. The track is an internal degree of freedom of the apparatus. Its coordinate supplies no distances to the octahedral network.

## 2. A static exchange Hamiltonian

Keep the two link qubits $a,b$ and let $c,d$ be two modes of a path register. We put one excitation in that register, for example $|0_c1_d\rangle$. At the final readout, $c=0$ means transmission. The logical qubit is a spectator throughout. The carrier begins at position $x=0$ on the integer line. We assume the path and position are prepared independently of the state of the link.

Let $C$ cycle three qubits and let $R$ exchange the two path modes,

$$
\begin{aligned}
C|a,b,c,d\rangle&=|b,c,a,d\rangle,\\
R&=\exp\!\left[-\frac{i\theta}{2}
(\sigma_c^+\sigma_d^-+\sigma_d^+\sigma_c^-)\right].
\end{aligned}
$$

Take $\hbar=1$ and hopping strength $J>0$. The Hamiltonian is

$$
H=J\sum_{x\in\mathbb Z}
\left(|x+1\rangle\langle x|\otimes T_x+
|x\rangle\langle x+1|\otimes T_x^\dagger\right),
\qquad
T_x=\begin{cases}
RC & x\equiv2\pmod3,\\
C & \text{otherwise}.
\end{cases}
$$

All bonds act throughout the experiment. The carrier moves coherently in either direction, with backward motion undoing the corresponding internal exchange. There is no intermediate measurement, external noise, clock pulse or reset during an attempt. The Hamiltonian is bounded and conserves $n_a+n_b+n_c+n_d$.

We have chosen a three-site pattern of couplings. It implements a definite order of exchanges in space. This is a physical assumption about the apparatus, and it will account for the denominator three in the transmission law. Only the coupling strengths and operators are specified at this point. The probability of finding the carrier in each part of the pattern still has to be calculated.

## 3. Following the carrier

Let $G_0=I$ and $G_{x+1}=T_xG_x$. Since a backward hop applies the inverse exchange, the internal transformation depends only on the final position. Writing $x=3m+s$ with $s=0,1,2$ gives

$$
G_{3m+s}=C^s R^m .
$$

This formula also holds for negative positions. Conjugating $H$ by the position-dependent change of basis $\sum_x |x\rangle\langle x|\otimes G_x$ reduces it to ordinary hopping on a line. This observation gives an exact solution and specifies the sense in which the construction is engineered. The internal gates are built into a freely propagating walk.

Write $\tau=Jt$. The probability of position $x$ is $J_x(2\tau)^2$, where $J_x$ denotes the Bessel function of the first kind. For the [continuous-time walk on a line](https://arxiv.org/abs/quant-ph/0408140), Fourier transformation gives the dispersion $2J\cos k$. Thus the characteristic function of position is

$$
F_\tau(u)=\sum_x e^{iux}J_x(2\tau)^2
=\int_{-\pi}^{\pi}\frac{dk}{2\pi}
e^{2i\tau[\cos k-\cos(k+u)]}
=J_0(4\tau\sin(u/2)).
$$

When $s=1$ the measured occupation is the original $n_a$, and when $s=2$ it is $n_b$. When $s=0$ the detector reads the path after $m$ exchanges. We trace over position at the final measurement. No individual position is selected.

Using the three Fourier components of the indicator of $x\bmod 3$ gives the probabilities

$$
w_0=\frac{1+2f}{3},\qquad w_1=w_2=\frac{1-f}{3},
\qquad f=J_0(2\sqrt3\,\tau).
$$

For the positions $3m$ the remaining path polarization is weighted by $\cos(m\theta)$. The term proportional to $\sin(m\theta)$ cancels between opposite positions, including for a coherent initial path. The surviving weight is

$$
h=\sum_m J_{3m}(2\tau)^2\cos(m\theta)
=\frac13\sum_{j=0}^2
J_0\!\left(4\tau\sin\frac{\theta+2\pi j}{6}\right).
$$

Let $r=\langle n_c\rangle$ initially and $K=n_a+n_b$. Combining the three readings gives

$$
\boxed{p(t)=\frac56-\frac{\langle K\rangle}{3}
+\frac{f}{3}(\langle K\rangle-1)-h(r-1/2).}
$$

At $t=0$ the result is $1-r$. For every fixed $\theta\notin2\pi\mathbb Z$, all four Bessel terms decay as $O(\tau^{-1/2})$ by their [large-argument asymptotics](https://dlmf.nist.gov/10.17). The result holds for every link state, with the exact worst-case probability error over allowed inputs given by

$$
\sup_{\rho}|p(t)-p_\infty|=\frac{|f|}{3}+\frac{|h|}{2}.
$$

The two contributions can attain their maximal absolute values with the same sign by choosing a definite path and an empty or doubly occupied link. The limit is slow for exchange angles near a multiple of $2\pi$. Equilibration here comes from the spreading of position and the cancellation of phases. No hypothesis of global thermalization enters the calculation.

## 4. The area response at a single time

For a fixed entrance preparation and time we obtain

$$
\delta p(t)=-\frac{1-f}{3}\delta\langle K\rangle.
$$

The dependence on double occupation vanishes at every time. The two link occupations have the same coefficient because the position distribution is reflection symmetric. At the reference of note 08, each link qubit has mean occupation $1/4$. With $|0_c1_d\rangle$ at entry the success probability is $p_*(t)=2/3-f/6+h/2$.

Use the same readout time on all edges and fresh input states for repeated attempts. The price of an edge is $1/p_e$ attempts. For an equilateral face $F$, differentiating the area with respect to its three side lengths gives

$$
\delta A_F=\frac{1-f}{6\sqrt3\,p_*^3}
\sum_{e\in F}\delta\langle K_e\rangle.
$$

The entropy variation of the original six qubits on the face, measured on separate copies before transmission, is $(\log3)\sum_{e\in F}\delta\langle K_e\rangle$. Hence for $t>0$,

$$
\delta S_F=\eta(t)\,\delta A_F,\qquad
\eta(t)=\frac{6\sqrt3\,p_*^3\log3}{1-f}
\ \longrightarrow\
6\sqrt3\left(\frac23\right)^3\log3=3.38284854 .
$$

The units are nats per square attempt. At exactly $t=0$ the area is insensitive to the link. The denominator vanishes and there is no finite calibration.

### Direct check

The [simulation](autonomous.py) constructs the sparse Hamiltonian in the original position and occupation basis. It evolves all eight input basis vectors, including both possible positions of the initial path excitation, then projects onto $c=0$ and retains all off-diagonal matrix elements. The comparison therefore tests the probability for arbitrary input superpositions.

For $\theta=1.27$ on 211 sites the observed errors are as follows. The last column compares the finite evolution with the infinite-track prediction at the same time, while the middle column measures the distance to the limiting probability operator.

| $Jt$ | Maximum error relative to the limit | Error relative to the finite-time prediction |
|---:|---:|---:|
| 1 | 0.15496 | below $10^{-12}$ |
| 3 | 0.11619 | below $10^{-12}$ |
| 10 | 0.04534 | below $10^{-12}$ |
| 20 | 0.04882 | below $10^{-12}$ |
| 30 | 0.06793 | below $10^{-12}$ |

At $Jt=30$ we differentiated the areas and entropies independently for 165 volume-preserving network perturbations. The coefficient predicted before differentiation is $\eta(t)=4.04930$. The relative Frobenius discrepancy is $5.58\times10^{-10}$ and the combined response has rank six. Using the limiting coefficient at this time gives a **16.46% discrepancy**. The local law can hold accurately while its calibration is still changing.

## 5. Which assumptions matter?

**Finite track.** On 25 sites at $Jt=100$ the maximum error relative to the limiting operator was $0.11125$, compared with $0.01436$ on the infinite line. On a finite track waves return from the ends. Taking the track length to infinity first is essential for permanent convergence. The error oscillates even on the infinite track.

**Path exchange.** At $\theta=0$ the initial preference survives with weight $1/3$ at late times. Starting with $c$ empty gives $p_\infty=1-\langle K\rangle/3$. The area response remains proportional to entropy, with a different calibration.

**Direction of exchange.** In the one-excitation path subspace replace the rotation generator $X$ by $\sqrt{1-z^2}X+zZ$, with $Z=n_c-n_d$. Spreading removes transverse components of the initial polarization but preserves the component parallel to this axis. For $c$ initially empty the limiting transmission probability increases by $z^2/6$. At $z=0.6$ this is $0.06$. The full limiting effect differs by $0.10$ in operator norm. This control preserves total occupation and shows why that conservation law alone does not select the calibration.

The model supplies a single autonomous Hamiltonian for one attempt. The static pattern of exchanges and the initial localization are inputs. The final path observable equilibrates, while the discarded position can still contain information about the input. The model supplies neither a stationary reusable source of fresh links nor a physical derivation of the three-site pattern. It also retains the restriction of note 08 to individual face responses.

## Reproduction

With Python, NumPy and SciPy installed, run from this directory

~~~powershell
python autonomous.py --verify
~~~

The [numerical record](results.json) includes the finite-track comparisons, the angle and tilt controls, the network calculation and sampled errors on the infinite line. The sampled maxima are diagnostics. The pointwise convergence proof uses the exact expression for $f$ and $h$.
