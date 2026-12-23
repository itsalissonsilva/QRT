# Homogeneous transmission and the entropy area law

The [autonomous exchange model](../autonomous-contact/README.md) gave the transmission probabilities of [note 08](../../../theory/review/08-microscopic-realization.md) by assigning different hopping operators to successive bonds of a three-site cell. We can remove that cell entirely. Two realizations distinguish what follows from symmetry and what requires calibration.

* With the two link registers at rest, ordinary nearest-neighbour hopping and on-site density interactions reproduce all four probabilities. We solve for the couplings and incident momentum using the desired probabilities.
* When the link registers move with the carrier, reflection and equal coupling of the registers give proportionality over a continuous range of parameters. The absolute coefficient still depends on the coupling and the incident packet.

Both Hamiltonians have a unit cell of one site. The probabilities arise from scattering or ballistic spreading in a closed system, with one final readout. We do not obtain a Gibbs state of the full apparatus.

## 1. What must the detector measure?

Let $P_{ij}$ be the probability of delivering the logical qubit when the two link registers have occupations $i,j$. All interactions below preserve these occupations and act identically on the two logical states. The probability operator is therefore diagonal on the link, including when the input has coherences.

Writing $K=n_a+n_b$, we want the detector to respond only to $\langle K\rangle$. This requires

$$
P_{10}=P_{01},\qquad
\chi=P_{00}+P_{11}-P_{10}-P_{01}=0.
$$

The first condition removes sensitivity to the imbalance. The second removes sensitivity to double occupation. If in addition the probabilities are complementary upon reversing both bits, they have the form

$$
(P_{00},P_{01},P_{10},P_{11})
=(1/2+D,1/2,1/2,1/2-D).
$$

For $D>0$ the reference of note 08 gives $p_*=1/2+D/2$, since each link qubit has mean occupation $1/4$. Measuring length in attempted transmissions gives $\ell=1/p_*$. Differentiating Heron's area and the von Neumann entropy independently gives, for each face $F$,

$$
\delta A_F=\frac{D}{2\sqrt3\,p_*^3}\sum_{e\in F}\delta\langle K_e\rangle,\qquad
\delta S_F=(\log 3)\sum_{e\in F}\delta\langle K_e\rangle.
$$

Thus the common coefficient is

$$
\eta(D)=\frac{2\sqrt3\,p_*^3\log 3}{D}.
$$

Matching the full transmission law of note 08 requires $D=1/3$. The entropy measurement uses separate copies of the initial link state. Each trial uses a fresh preparation, and the sender has no access to the internal link labels or to a choice of incident packet during the communication task.

## 2. Two stationary registers and a mobile carrier

Let the carrier hop with amplitude $J>0$ on a line. At any site $x$ a stationary register can be absent, in state 0 or in state 1. Write $B_{x,s}$ for the projector onto presence in state $s$, and $N_x$ for the carrier number. Take

$$
H=-J\sum_x(c^\dagger_{x+1}c_x+c^\dagger_xc_{x+1})
+\sum_{x,s}U_s N_x B_{x,s}.
$$

All coefficients are independent of $x$. Translating both species by one site leaves $H$ unchanged. The two occupied sites 0 and 1 belong to the preparation, as does the position of the incoming packet. In that sector the carrier sees two adjacent potentials. The registers have zero hopping in this model. The distinction between a homogeneous Hamiltonian and a localized link state matters since a carrier travelling through an empty homogeneous chain could not read a particular link.

### Solving the scattering problem

Work in units of $J$ and let the two potentials be $u,v$. For a right-moving incident wave with momentum $0<k<\pi$, put $s=\sin k$ and $c=\cos k$. The free energy is $-2c$. The site equation at potential $w$ reads

$$
\begin{pmatrix}\psi_{x+1}\\\psi_x\end{pmatrix}
=\begin{pmatrix}2c+w&-1\\1&0\end{pmatrix}
\begin{pmatrix}\psi_x\\\psi_{x-1}\end{pmatrix}.
$$

Multiplying the two matrices and matching an incoming and a reflected wave on the left to a transmitted wave on the right gives

$$
T(u,v,k)=\frac{4s^2}{4s^2+[uv+c(u+v)]^2+s^2(u-v)^2}.
$$

The symmetry in $u,v$ immediately gives $P_{01}=P_{10}$. To solve for the remaining probabilities, define $\rho(u)=u(u+2c)/(2s)$. Expanding the denominator gives

$$
\frac{1}{T(u,v,k)}-1=\rho(u)\rho(v)+\frac{(u-v)^2}{4s^2}.
$$

For dimensionless couplings $x=U_0/J$ and $y=U_1/J$, choose the branch $\rho(x)=-1/\sqrt5$ and $\rho(y)=\sqrt5$. The two equal-register configurations now have transmissions $5/6$ and $1/6$. Requiring $T(x,y,k)=1/2$ gives $y-x=2\sqrt2\,s$ on the branch $y>x$. Subtracting the two equations for $\rho$ then gives $x+y+2c=6/\sqrt{10}$. The remaining equation reduces to

$$
3s^2-\frac{4s}{\sqrt5}-\frac1{10}=0.
$$

One exact choice is

$$
\begin{aligned}
s&=\frac{4+\sqrt{22}}{6\sqrt5},\qquad c=-\sqrt{1-s^2},\\
x&=\frac3{\sqrt{10}}-c-\sqrt2\,s,\qquad
y=\frac3{\sqrt{10}}-c+\sqrt2\,s.
\end{aligned}
$$

This is an inverse scattering calculation. It proves that a local homogeneous Hamiltonian can realize the readout. Translation invariance does not select these numbers.

### A normalizable incoming packet

For a Gaussian momentum density of width $\sigma=0.06$ restricted to $(0,\pi)$, the asymptotic transmission is the integral of $T$ against that normalized density. Keeping the plane-wave parameters gives a maximum probability error of $0.00436$. We therefore solved the three integrated equations again.

| Input | $U_0/J$ | $U_1/J$ | Central momentum |
|:---|---:|---:|---:|
| Plane wave | 0.794490 | 2.626590 | 2.436971 |
| Gaussian packet | 0.796693 | 2.623270 | 2.431725 |

We checked the packet solution by propagating the lattice Schrödinger equation independently of the transfer matrix. The initial amplitude is proportional to $\exp[-\sigma^2(x+140)^2+ik_0 x]$ on 1,362 sites. At $Jt=235$ we read the probability on sites $x\ge2$. The largest deviation from the four target probabilities was approximately $1.85\times10^{-11}$. This comparison tests the dynamics at the calibrated parameters. It is not a prediction of their values.

The [scattering calculation](scattering.py) then differentiates the face areas from these propagated probabilities and the entropies from the spectra of the prepared link states. For the 165 volume-preserving directions used in the preceding investigation the two response matrices together have rank six. The relative Frobenius error for $\eta=3.38284854$ using its unrounded value is $2.78\times10^{-10}$.

Increasing the central momentum by $0.02$ with both couplings fixed gives $\chi=0.001059$. The combined rank rises to twelve and the error at the original coefficient becomes $3.35\%$. The nonzero $\chi$ also rules out exact proportionality with any other positive coefficient. [Scattering results](results.json)

## 3. A mobile link with a symmetry-protected response

We now let the two link qubits travel as internal degrees of freedom of a single mobile object. The logical qubit is independent of them. Write $S|x\rangle=|x+1\rangle$ and take

$$
H=-J(S+S^\dagger)+ig(S-S^\dagger)(1-K).
$$

This is uniform nearest-neighbour hopping with a spin-dependent contribution to the current. Since $1-K=(Z_a+Z_b)/2$, the coupling is a sum of terms acting separately on each spin. There is no product $n_an_b$ in the Hamiltonian. The mechanism changes the physical location of the registers compared with Section 2. It is appropriate when the channel provides a mobile object in the link state. It does not describe two qubits that stay at the endpoints. For background on spin-dependent hopping phases see the [experimental work on density-dependent Peierls phases](https://arxiv.org/abs/2001.10357).

Prepare a real wave packet supported entirely on the sending side,

$$
|\psi\rangle=\sqrt{1-\lambda^2}\sum_{j=0}^\infty\lambda^j|-j\rangle,
\qquad 0<\lambda<1.
$$

Transmission means finding the carrier on $x>0$ at a late time. The initial momentum density is even and equals

$$
w(k)=\frac{1-\lambda^2}{2\pi(1-2\lambda\cos k+\lambda^2)}.
$$

For $m=1-K$ the band energy and velocity are

$$
E_m(k)=-2J\cos k+2gm\sin k,\qquad
v_m(k)=2J\sin k+2gm\cos k .
$$

The long-time probability on the right is the initial weight of positive velocities. To see this, in momentum space the position operator evolves as $X(t)=X+tE'_m(k)$. Equivalently, in the characteristic function of $X(t)/t$ the momentum argument shifts by $u/t$ and the phase difference tends to $uE'_m(k)$. The velocity distribution has no mass at zero, so the right-half probability converges. The [continuous-time walk on the line](https://arxiv.org/abs/quant-ph/0408140) gives the corresponding free propagation setting.

The identity $v_{-m}(-k)=-v_m(k)$ now gives complementary transmission probabilities for any even momentum density. In the single-occupation sector $m=0$ the probability is $1/2$. Since the two spins couple equally, it makes no difference which one is occupied. Together these statements force $\chi=0$ without solving for a coupling.

For $m=1$ the interval of positive velocities is $(-\phi,\pi-\phi)$ with $\phi=\arctan(g/J)$. Integrating $w(k)$ on this interval gives $P_{00}=1/2+D$ with

$$
D=\frac1\pi\arctan\left(
\frac{2\lambda}{1-\lambda^2}\frac{g}{\sqrt{J^2+g^2}}
\right).
$$

For $\lambda=1/\sqrt2$ we obtain the following limiting values.

| $g/J$ | $D$ | $\eta$ in nats per square attempt |
|---:|---:|---:|
| 0.2 | 0.16121 | 4.62052 |
| 0.5 | 0.28706 | 3.53320 |
| $\sqrt{3/5}$ | $1/3$ | 3.38285 |
| 1 | 0.35242 | 3.33903 |
| 2 | 0.38018 | 3.28976 |

Proportionality holds throughout this family for $g>0$. The value $D=1/3$ requires a specific ratio of the hopping and current coupling for this packet. A spin-dependent change of basis can remove a uniform hopping phase on the line, but it also changes the momentum distribution of the prepared packet. The preparation relative to the hopping phase is physical input to this experiment.

### Propagation and controls

The [mobile calculation](mobile.py) evolves the packet by multiplying its Fourier amplitudes by $\exp[-it E_m(k)]$. It uses successively larger periodic chains so that the wavefront remains far from the periodic seam. At $Jt=7000$ the largest absolute probability error over the five couplings was $0.000203$. At the calibrated coupling and $Jt=100000$ it fell to approximately $0.0000134$. The rank-six checks for this model use the limiting probabilities. Finite-time readings retain a small dependence on the initial position.

To test the role of the launch, we multiplied the position amplitude by $e^{0.2ix}$. At $Jt=3500$ the double-occupation coefficient was about $-0.2502$. Giving the two spins unequal current couplings instead split the two single-occupation probabilities to $0.5870$ and $0.4123$. Both changes preserve spatial translation invariance. [Mobile results](mobile_results.json)

## 4. What follows for the microscopic theory?

We can dispense with the three-site exchange pattern. The fixed-register experiment establishes existence with ordinary local density interactions. The mobile experiment explains why a common response survives changes in the coupling. It uses reflection of the velocity distribution together with interchange of the two spin labels. The numerical value of the coefficient remains sensitive to the preparation and dynamics.

Neither construction derives the propagation coordinate from quantum resource prices. We still assume a carrier, an incident state, a rule for detecting transmission and independent trials. These are microscopic models of the measurement entering the area law. The fixed-volume ball, universal matter coupling and generalized entropy equilibrium of note 07 remain separate requirements.

## Reproduction

With Python, NumPy and SciPy installed, run these commands from this directory.

~~~powershell
python scattering.py --verify
python mobile.py --verify
~~~

The first calculation includes quadrature, the numerical calibration, a direct finite-chain evolution and the octahedral response tests. The second uses the same network routine and adds the mobile carrier and control preparations. Running without the verification flags regenerates the two JSON records.
