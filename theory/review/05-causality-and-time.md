# How do physical interventions and modular theory give rise to spacetime structure?

*Quantum Relational Theory · Review note 05*

## 5.1. What can a distance tell us about the transmission of a signal?

Suppose two links each require an average of two transmission attempts to establish a Bell pair. In [note 02](02-how-do-resource-costs-give-rise-to-a-metric.md) we assigned them the same preparation cost. If an attempt on the second link takes ten times as long, the expected time spent on transmission is ten times as great, although the two resource prices agree. Running several links in parallel would further change the relation between elapsed time and the total number of attempts.

The spatial metric of [note 03](03-geometric-reconstruction.md) therefore leaves open how fast a disturbance travels. Before we assign a speed, we can ask a question that requires no clock. Can a choice of intervention at one event change the statistics of a measurement at another?

We begin with the regions of access and admissible processes introduced in [note 01](01-what-constitutes-a-quantum-relation.md). We distinguish the order in which a process accepts inputs and produces outputs, the parameter of a continuous flow of observables and the time measured by a physical clock.

## 5.2. A criterion for causal influence

Let $\mathcal A$ be the input algebra of a process and $\mathcal A_i\subseteq\mathcal A$ the observables accessible at input $i$. Let $\mathcal B_j$ be the algebra of a selected output $j$. In the Heisenberg picture a normal unital completely positive map

$$
T:\mathcal B_j\longrightarrow\mathcal A
$$

assigns to a measurement $b$ at the output the observable $T(b)$ whose expectation we can evaluate in the input state $\omega$.

Suppose we can apply any unitary $u\in\mathcal A_i$ before the process. Performing the same measurement with and without this intervention gives the difference

$$
\Delta_\omega(u,b)
=\omega\!\left(u^\dagger T(b)u\right)-\omega(T(b)).
$$

If this quantity is nonzero for some admissible preparation, intervention and measurement, the choice at $i$ can be detected at $j$ by repeating the experiment.

For the converse, suppose the difference vanishes for every normal input state. Since these states separate observables, we obtain $u^\dagger T(b)u=T(b)$, or equivalently $[u,T(b)]=0$. If this holds for all the unitaries of $\mathcal A_i$, it holds for their linear span. We have proved

$$
\boxed{
i\nrightarrow j
\quad\Longleftrightarrow\quad
T(\mathcal B_j)\subseteq\mathcal A_i'\cap\mathcal A .
}
$$

The commutant $\mathcal A_i'$ consists of the operators that commute with every element of $\mathcal A_i$. The criterion assumes that the available preparations separate the relevant observables and that the specified unitaries are physically admissible. A restricted experiment may fail to detect an influence that a larger family of interventions would reveal.

### Two qubits

Take a pair of qubits $A,B$ and measure the Pauli observable $Z_B$ at the output. If the process is the identity, $T(Z_B)=I\otimes Z$ commutes with every intervention on $A$, even for a Bell state. The two outcomes can be perfectly correlated while the choice at $A$ leaves the statistics at $B$ unchanged.

Now let the process be a controlled-NOT gate $U$ with $A$ as control and $B$ as target. We obtain

$$
T(Z_B)=U^\dagger(I\otimes Z)U=Z\otimes Z.
$$

Conjugating by $X_A=X\otimes I$ reverses the sign of this operator. Starting from $|00\rangle$, the expectation at $B$ changes from $+1$ to $-1$. The input was a product state, and the process permits perfect transmission of a classical bit.

## 5.3. From influence to causal order

It is useful to label events separately from the laboratories that perform them. A laboratory can send a signal and receive a reply later. A directed cycle between laboratory names need not be a cycle between events.

Write $p\to q$ when a direct influence is possible. To obtain a strict causal order, assume that there is an ordering of stages $g$ such that $g(p)<g(q)$ along every directed link. The numbers $g(p)$ need only order the stages. They need not measure durations.

Define $p\prec q$ when a directed path runs from $p$ to $q$. Concatenating paths proves transitivity, and the strict increase of $g$ rules out cycles. Adding equality gives a partial order. We have supplied an orientation through the stages of the process. Deriving a thermodynamic arrow of time would require a different argument.

There is a further condition if we want a path to represent a signal that can actually be transmitted. For example, suppose a switch set before an experiment disables exactly one of three successive channels. Either consecutive pair can work in a suitable experiment, yet no setting enables the whole chain. To interpret reachability as signalling, we must be able to relay a detectable difference through each successive link within one compatible protocol.

### A finite propagation cone

Consider events $(n,j)$ with $n$ a stage and $j$ an integer label. Suppose an event can relay a bit to $j-1$, $j$ or $j+1$ at the next stage. After $N$ stages, the reachable events satisfy

$$
|j'-j|\leq N.
$$

Every link changes the label by at most one, and any label within the bound can be reached by moving and then waiting. If independent measurements assign length $a$ to a step and duration $\tau$ to a stage, the bound becomes

$$
|\Delta x|\leq v_{\max}\Delta t,\qquad v_{\max}=\frac a\tau.
$$

The cone follows from the allowed relays. Its speed comes from calibrating length and duration. This example assumes a chain and a common stage duration. A finite signalling speed alone does not establish Lorentz symmetry.

Even in a smooth relativistic spacetime, a positive rescaling $g_{\mu\nu}\mapsto\Omega(x)^2g_{\mu\nu}$ preserves the light cones and causal order while changing proper times. Under suitable causal regularity assumptions the order determines the conformal geometry. Recovering the scale requires further physical data.

## 5.4. A flow determined by a state

A different route to time begins with a region and a reference state. In a finite system take a density matrix $\rho$ with strictly positive eigenvalues. Define its modular Hamiltonian and modular flow by

$$
K=-\log\rho,\qquad
\sigma_s(A)=\rho^{is}A\rho^{-is}=e^{-isK}Ae^{isK}.
$$

The logarithm is natural and $s$ is dimensionless. The maps preserve products and adjoints, obey $\sigma_{s+t}=\sigma_s\circ\sigma_t$ and leave the reference state invariant. To see what moves, write $\rho=\sum_a p_a|a\rangle\langle a|$. Then

$$
\sigma_s(|a\rangle\langle b|)
=e^{is\log(p_a/p_b)}|a\rangle\langle b|.
$$

For a qubit with probabilities $3/4$ and $1/4$, the off-diagonal matrix unit $|0\rangle\langle1|$ acquires phase $s\log3$. For a maximally mixed qubit the flow is the identity, even if an independently specified Hamiltonian produces nontrivial dynamics. The reference state matters.

### When does modular time agree with clock time?

Set $\hbar=c=k_B=1$. For a thermal state $\rho=e^{-\beta H}/Z$ we have $K=\beta H+\log Z$. The scalar term cancels in conjugation, giving

$$
\sigma_s(A)=e^{-i\beta sH}Ae^{i\beta sH}
=\alpha_{-\beta s}(A),
\qquad
\alpha_t(A)=e^{itH}Ae^{-itH}.
$$

Here the physical Hamiltonian and inverse temperature identify $t=-\beta s$ in the chosen convention. The state alone determines the product $\beta H$ up to a scalar, so a physical time unit still requires calibration. The sign reverses if we use the inverse modular flow.

### Local observables in quantum field theory

A local algebra in continuum quantum field theory need not admit a density matrix representing its state with an ordinary trace. Tomita–Takesaki theory extends the construction to a von Neumann algebra $\mathcal M$ and a reference vector $\Omega$ that is cyclic and separating. Cyclicity means that $\mathcal M\Omega$ is dense in the Hilbert space. Separation means that $A\Omega=0$ for $A\in\mathcal M$ implies $A=0$.

On the dense set $\mathcal M\Omega$ define the antilinear map $S_0 A\Omega=A^\dagger\Omega$. The polar decomposition of its closure gives

$$
S=J\Delta^{1/2},\qquad
\sigma_s(A)=\Delta^{is}A\Delta^{-is}.
$$

The modular operator $\Delta$ is positive. The modular flow preserves $\mathcal M$, and the antiunitary modular conjugation satisfies $J\mathcal M J=\mathcal M'$. The reference state satisfies the modular equilibrium condition, called the KMS condition. This construction gives a reversible one-parameter group associated with the pair $(\mathcal M,\Omega)$. Identifying its action with a geometric transformation requires information about other regions.

## 5.5. How two modular flows generate translations

Suppose we have two nested algebras $\mathcal N\subset\mathcal M$ with a common cyclic and separating vector $\Omega$. The modular flow of $\mathcal M$ preserves $\mathcal M$. Suppose in addition that it maps the smaller algebra into itself for one sign of the parameter,

$$
\Delta_{\mathcal M}^{is}\mathcal N\Delta_{\mathcal M}^{-is}
\subseteq\mathcal N,\qquad s\leq0.
$$

This is a *half-sided modular inclusion*. To understand the geometry it can encode, consider the half-lines $(0,\infty)$ and $(1,\infty)$. Dilations about their respective endpoints act as

$$
D_0(s)x=e^{-2\pi s}x,\qquad
D_1(s)x=1+e^{-2\pi s}(x-1).
$$

For $s\leq0$, the first dilation maps $(1,\infty)$ into itself. Apply the second dilation and undo the first,

$$
D_0(-s)D_1(s)x=x+e^{2\pi s}-1.
$$

The two scale factors cancel. The difference between the centres of dilation leaves a translation.

The [half-sided modular inclusion theorem of Wiesbrock, with the proof completed by Araki and Zsidó](https://arxiv.org/pdf/math/0412061#page=7), establishes the converse at the algebraic level. Starting with the inclusion above, the closure of the following operator on the common logarithm domain is a positive translation generator,

$$
P=\overline{\frac{\log\Delta_{\mathcal N}-\log\Delta_{\mathcal M}}{2\pi}}
\ \geq 0.
$$

With $U(a)=e^{iaP}$ we have

$$
\begin{aligned}
U(a)\Omega&=\Omega,\\
\mathcal N&=U(1)\mathcal M U(-1),\\
\Delta_{\mathcal M}^{is}U(a)\Delta_{\mathcal M}^{-is}
&=U(e^{-2\pi s}a).
\end{aligned}
$$

These are the relations between translations and dilations of a line. No endpoints were supplied to the theorem. The half-lines above explain the result and fix the sign convention. Interpreting the line as a physical null ray requires agreement with the translations measured by propagation.

There is a useful check on the scope of this theorem. In finite dimensions unitary conjugation preserves the dimension of $\mathcal N$, so the half-sided containment would be equality. Also, the spectrum of $P$ would have to be invariant under every positive rescaling. A finite spectrum with that property contains only zero. The nontrivial translation construction needs an infinite-dimensional setting.

### From a half-line to a bounded interval

Write $\mathcal M_a=U(a)\mathcal M U(-a)$. For $a<b$ a candidate interval algebra is

$$
\widehat{\mathcal A}((a,b))=\mathcal M_a\cap\mathcal M_b'.
$$

These are the observables of the first half-line that commute with the second. For a standard inclusion the reference vector is also cyclic for the relative commutant $\mathcal N'\cap\mathcal M$. In the chiral setting this additional condition supports the reconstruction of bounded intervals. We must still check that the algebra generated by physical operations in the interval equals the reconstructed intersection. Commutation alone gives only an inclusion under the usual locality and inclusion assumptions.

## 5.6. From a line to spacetime

In one spatial dimension introduce two compatible null coordinates $u=t+x$ and $v=t-x$. Positive displacements in both directions satisfy

$$
\Delta u\geq0,\quad\Delta v\geq0
\quad\Longleftrightarrow\quad
\Delta t\geq|\Delta x|.
$$

Thus two commuting translation groups with the appropriate joint spectrum can supply the translation structure of a $1+1$ dimensional relativistic theory. Identifying this cone with the operational future still requires a comparison with the allowed interventions.

In $3+1$ dimensions, taking four independent copies of positive translations gives the positive orthant, with flat boundary faces. A Lorentz cone $\Delta t\geq\|\Delta\mathbf x\|$ has a round ball as its section at $\Delta t=1$. The orthant has a simplex as its section by the plane on which the four components sum to one. No invertible linear map identifies these cones. Additional relations between the modular groups are required.

There is a separate comparison with the spatial metric of note 03. Suppose the reconstructed spatial section carries Euclidean translations and rotations, and the physical pricing rule respects those same symmetries. If the resource distance induces the usual topology and equals the infimum of lengths of connecting paths, then on this homogeneous flat section

$$
d_{\mathrm{spec}}(x,y)=c_*|x-y|,\qquad c_*>0.
$$

Translation and rotation invariance first give $d_{\mathrm{spec}}(x,y)=f(|x-y|)$. Fine subdivisions of a straight segment measure its length using the small-scale ratio $f(h)/h$. By the triangle inequality and continuity this ratio tends to $\sup_{r>0}f(r)/r$ as $h$ tends to zero. Any connecting curve has length at least this factor times the endpoint separation, and the straight segment attains the bound. The length assumption then fixes $f(r)=c_*r$. Without it the distance $\sqrt{|x-y|}$ would respect the same symmetries but give every nonconstant path infinite length.

This comparison fixes the spatial scale up to one constant under the stated hypotheses. Obtaining compatible relativistic localization and a physical pricing rule in the same microscopic system remains an assumption in QRT.

## 5.7. The modular flow of a causal diamond

We can now examine a system where the spacetime and the modular action are both known. For a Rindler wedge in the Minkowski vacuum, under the hypotheses of the Bisognano–Wichmann theorem, the modular flow acts as Lorentz boosts of rapidity $-2\pi s$. In a conformal quantum field theory the vacuum modular action also has a [geometric description for double cones](https://arxiv.org/abs/funct-an/9302008).

Place two events at $(t,\mathbf x)=(-\ell,0)$ and $(\ell,0)$ in Minkowski spacetime. The causal diamond consists of the events that can receive a signal from the past tip and send a signal to the future tip. Its interior is

$$
D=\{(t,\mathbf x): |t|+r<\ell\},\qquad r=|\mathbf x|.
$$

Its central section at $t=0$ is the ball $B$ studied in [note 04](04-curvature.md). We work in the conformal vacuum, whose modular action on this diamond is known. The following calculation derives the shape of the flow from that action.

On a signed diameter introduce $u=t+x$ and $v=t-x$. Both lie in $(-\ell,\ell)$. The map

$$
y(q)=\frac{\ell+q}{\ell-q}
$$

takes this interval to the positive half-line. The conformal modular transformation acts by a dilation of each half-line,

$$
y(q_s)=e^{-2\pi s}y(q_0),\qquad q=u,v.
$$

Since $d\log y/dq=2\ell/(\ell^2-q^2)$, differentiation gives

$$
\frac{dq_s}{ds}=-2\pi\frac{\ell^2-q_s^2}{2\ell}.
$$

Adding and subtracting the equations for $u$ and $v$, and using rotational symmetry for the spatial part, gives the vector field of the modular flow,

$$
\frac{d}{ds}=-2\pi\zeta_D,\qquad
\zeta_D=
\frac{\ell^2-t^2-r^2}{2\ell}\,\partial_t
-\frac{t}{\ell}\sum_i x^i\partial_i .
$$

With $\sigma_s=\operatorname{Ad}\Delta^{is}$, increasing $s$ moves towards the past. The normalized field $\zeta_D$ points towards the future. Keeping them separate avoids changing the sign of the modular energy.

At the centre $x=0$, a trajectory starting at $t=0$ obeys $t(s)=-\ell\tanh(\pi s)$. The modular parameter extends over the entire real line, while proper time along this central trajectory between the tips is finite and equals $2\ell$. Away from the centre, the trajectory generally changes its spatial position as well.

## 5.8. Why the curvature weight reappears

On the central ball $t=0$ the spatial part of $\zeta_D$ vanishes. The normal component, called the lapse, is

$$
\boxed{\left.\zeta_D\right|_{t=0}=w_B(r)\partial_t,\qquad
w_B(r)=\frac{\ell^2-r^2}{2\ell}.}
$$

In note 04 we obtained this function by integrating the first variation of scalar curvature over a flat ball. Here it came from mapping a finite interval to a half-line and applying a dilation. Both calculations give $w_B(\ell)=0$ and $w_B'(\ell)=-1$.

We can now write the two responses side by side. On the geometric side, the first variation of area at fixed volume about a flat ball satisfies

$$
\left.\delta A\right|_V
=-\frac12\int_B w_B(r)\,\delta R^{(3)}\,dV.
$$

On the matter side, the [vacuum modular Hamiltonian of a conformal ball](https://arxiv.org/pdf/1102.0440#page=10) has a local stress tensor expression. For a state variation at fixed background and fixed reference generator, the additive normalization drops out and we obtain

$$
\delta\langle K_B\rangle
=2\pi\int_B w_B(r)\,\delta\langle T_{00}\rangle\,dV.
$$

Here $K_B$ denotes the regional generator in the usual reduced-state notation. The full modular generator $-\log\Delta$ acts on the region and its complement. The displayed expression uses the contribution on $B$, with a regulator or the corresponding finite variations understood.

The shared weight gives us a way to compare an area response and a matter response once both calculations refer to the same physical ball and units. It does not impose a balance between them. In note 06 we will examine which entropy has first variation $\delta S=\delta\langle K_B\rangle$, what must be held fixed in taking that variation and where an equilibrium assumption enters.

*Further reading.* The [QRT localization section](../../manuscripts/geometry-of-relationships/source/sections/s4_localization.tex) and [operational and modular proofs](../../manuscripts/geometry-of-relationships/source/appendices/c_modular.tex) detail the assumptions connecting the intervention algebra, bounded intervals and physical translations.
