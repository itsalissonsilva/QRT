# Under which conditions does generalized entropy equilibrium imply the Einstein equation?

*Quantum Relational Theory · Review note 07*

## 7.1. What does equilibrium tell us about one ball?

In [note 06](06-statistical-mechanics.md) we obtained the first variation of the generalized entropy of a region. Suppose we add a small amount of matter energy near the centre of a ball. For a conformal vacuum the matter entropy increases to first order. If the generalized entropy is stationary and the geometric entropy increases with area, the boundary area must decrease at fixed volume. In [note 04](04-curvature.md) we saw that an increase in the weighted spatial scalar curvature produces precisely such an area deficit.

We would like to determine how much curvature is required and whether this argument fixes all the components of the gravitational field equation. A single measurement of area gives us one number, whereas the Einstein equation in four spacetime dimensions equates two symmetric tensors with ten components each.

We work to first order about Minkowski spacetime with signature $(-+++)$, setting $c=k_B=1$ and retaining $\hbar$. At an event $p$ choose a future-directed unit timelike vector $u^a$. The observer with this four-velocity assigns a spatial ball $B_\ell(p,u)$ of reference radius $\ell$ to the hyperplane through $p$ orthogonal to $u^a$. We use the weight

$$
w_\ell(r)=\frac{\ell^2-r^2}{2\ell},\qquad 0\leq r\leq\ell.
$$

Holding the volume fixed during the variation of one ball is compatible with considering balls of different radii. For each $\ell$ we compare the perturbed ball with its own reference ball and allow the boundary to move so that $\delta V=0$. We then repeat the comparison at another $\ell$ for the same physical perturbation.

## 7.2. The equilibrium postulate

Suppose the generalized entropy is $S_{\mathrm{gen}}=S_{\mathrm{geom}}+S_{\mathrm M}$ and the two contributions obey

$$
\delta S_{\mathrm{geom}}=\eta\,\delta A,
\qquad
\delta S_{\mathrm M}=\delta\langle K_B\rangle.
$$

Here $\eta>0$ is a common entropy per unit area in the phase under consideration. The second equality is the entanglement first law with the reference modular Hamiltonian held fixed. The first requires an independently established relation between the statistical ensemble and the reconstructed geometry.

The additional physical hypothesis is [entanglement equilibrium](https://arxiv.org/abs/1505.04753). For every admissible first-order variation of the vacuum reference at fixed volume, assume

$$
\boxed{\left.\delta S_{\mathrm{gen}}\right|_V=0.}
$$

Only stationarity enters this derivation. Establishing a maximum would also require information about higher variations. The postulate must constrain the joint matter and metric response. If we define the allowed variations by imposing the Einstein equation in advance, we have already assumed the result we are trying to recover.

From note 04, the first-order area response about a flat ball is

$$
\left.\delta A\right|_V
=-\frac12\int_{B_\ell}w_\ell\,\delta R^{(3)}\,dV
=-2\pi\,\delta\mathcal C_{\mathrm{spec}}[w_\ell].
$$

The second equality assumes that the curvature reconstructed from resource prices has the required continuum limit and that its first variations converge. We can therefore write equilibrium in the variables of QRT as

$$
\boxed{\delta\langle K_B\rangle
=2\pi\eta\,\delta\mathcal C_{\mathrm{spec}}[w_\ell].}
$$

For this equation to have physical content, the two sides must refer to the same region, state, units and perturbation. The identification of observables between nearby configurations must include any change in the region itself. Agreement between integrals computed in two unrelated systems would leave this condition untested.

## 7.3. The local matter response

The energy density measured by our observer is $T_{uu}=T_{ab}u^au^b$. For the conformal vacuum on a ball, [Casini, Huerta and Myers, Eq. (2.20)](https://arxiv.org/pdf/1102.0440#page=10), give the regional modular Hamiltonian used in [note 05](05-causality-and-time.md). Its first variation in expectation is

$$
\delta\langle K_B\rangle
=\frac{2\pi}{\hbar}\int_{B_\ell}
w_\ell\,\delta\langle T_{uu}\rangle\,dV.
$$

Here the reference generator and background are fixed, and the reference stress has been subtracted. In a continuum theory we use finite regulated or relative-entropy variations. For a more general matter theory we need the same leading response with an error $o(\ell^4)$ in four spacetime dimensions. The first law by itself gives no local formula for $K_B$. [Casini, Galante and Myers](https://arxiv.org/abs/1601.00528) discuss complications from relevant operators of low scaling dimension.

Combining this response with the area variation gives

$$
\int_{B_\ell}w_\ell
\left[
\frac{2\pi}{\hbar}\delta\langle T_{uu}\rangle
-\frac{\eta}{2}\delta R^{(3)}
\right]dV=o(\ell^4).
$$

We have included in the remainder the combined error from the physical identifications and approximations. Section 7.5 explains the required power of $\ell$.

## 7.4. Why the Einstein tensor appears

The curvature in the area formula is intrinsic to the three-dimensional spatial slice. To relate it to four-dimensional spacetime curvature, let $h_{ab}=g_{ab}+u_a u_b$ be the metric induced on the slice and let $\mathcal K_{ij}$ be its extrinsic curvature, with trace $\mathcal K=h^{ij}\mathcal K_{ij}$. The contracted Gauss equation gives

$$
R^{(3)}+\mathcal K^2-\mathcal K_{ij}\mathcal K^{ij}
=R^{(4)}+2R_{ab}u^au^b.
$$

Since $g_{ab}u^au^b=-1$, the right-hand side is

$$
2\left(R_{ab}-\frac12 R^{(4)}g_{ab}\right)u^au^b
=2G_{ab}u^au^b.
$$

This is a geometric identity. We have used no gravitational field equation.

The reference hyperplane in Minkowski spacetime has $\mathcal K_{ij}=0$, so both terms quadratic in extrinsic curvature have zero first variation. The background Einstein tensor also vanishes, which removes the terms involving variations of the normal. Thus

$$
\boxed{\delta R^{(3)}=2\,\delta G_{ab}u^au^b.}
$$

The perturbed slice may have nonzero extrinsic curvature. Only its reference value entered the cancellation. This extrinsic curvature describes the spatial slice in spacetime, while the sphere forming the boundary of the ball has nonzero mean curvature $2/\ell$ even in the reference geometry.

Substitution into the entropy equation cancels the factor $1/2$. Define the symmetric residual tensor

$$
E_{ab}=\delta G_{ab}
-\frac{2\pi}{\hbar\eta}\,\delta\langle T_{ab}\rangle.
$$

The remaining statement is

$$
\boxed{\int_{B_\ell(p,u)}w_\ell(r)\,E_{ab}(x)u^au^b\,dV=o(\ell^4).}
$$

We now have to recover the value of this tensor at the centre from its weighted integrals.

## 7.5. From a weighted integral to a local equation

For the moment keep $p$ and $u$ fixed and write $F(x)=E_{ab}(x)u^au^b$. The total weight in a flat three-ball is

$$
\begin{aligned}
M_\ell&=\int_{B_\ell}w_\ell\,dV\\
&=\frac{4\pi}{2\ell}\int_0^\ell(\ell^2-r^2)r^2\,dr\\
&=\frac{4\pi\ell^4}{15}.
\end{aligned}
$$

Dividing by $M_\ell$ gives a weighted average of $F$. Since $w_\ell\geq0$, its deviation from the value at the centre satisfies

$$
\left|\frac1{M_\ell}\int_{B_\ell}w_\ell F\,dV-F(p)\right|
\leq\sup_{x\in B_\ell}|F(x)-F(p)|.
$$

If the perturbations are continuous at $p$, the right-hand side tends to zero as the ball shrinks. Equilibrium makes the normalized integral tend to zero as well, because $o(\ell^4)/M_\ell=o(1)$. We conclude that

$$
\boxed{\delta G_{ab}(p)u^au^b
=\frac{2\pi}{\hbar\eta}\,\delta\langle T_{ab}(p)\rangle u^au^b.}
$$

An error of order $\ell^4$ with a nonzero leading coefficient would survive this division and change the local equation. In a microscopic theory with resolution $a$, the argument requires a continuum regime in which $a/\ell\to0$ while $\ell$ becomes small compared with the scale over which the fields vary. At fixed nonzero resolution, shrinking the ball indefinitely is unavailable.

### Why one radius can give a misleading result

Choose a fixed radius $L$ and consider a smooth scalar residual on the slice,

$$
F(r)=F_0\left(1-\frac{7r^2}{3L^2}\right),\qquad F_0\ne0.
$$

Direct integration gives $\int w_\ell r^2\,dV/M_\ell=3\ell^2/7$, hence

$$
\frac1{M_\ell}\int_{B_\ell}w_\ell F\,dV
=F_0\left(1-\frac{\ell^2}{L^2}\right).
$$

The ball of radius $L$ passes the equilibrium test exactly even though $F(0)=F_0$. A ball of radius $L/2$ returns $3F_0/4$. The contributions of opposite sign cancel at the original radius. This example illustrates the loss of information in one average at one centre.

## 7.6. From one observer to the tensor equation

A single observer at rest in our coordinates gives $E_{00}=0$. To see how the other components enter, choose an orthonormal frame at $p$ and consider observers with three-velocity $\mathbf v$,

$$
u^a=\gamma(1,\mathbf v),\qquad
\gamma=(1-|\mathbf v|^2)^{-1/2}.
$$

For each observer we take the ball in that observer's own simultaneity plane. The metric perturbation and stress perturbation must be the same spacetime fields in all these comparisons. Dividing $E_{ab}u^au^b$ by $\gamma^2$ gives

$$
P(\mathbf v)=E_{00}+2\sum_i E_{0i}v^i+\sum_{i,j}E_{ij}v^iv^j.
$$

Equilibrium for an open set of timelike directions implies that this polynomial vanishes on an open set of velocities. All its coefficients must vanish.

We can also see the reconstruction explicitly. Choose the rest frame inside that open set and let $v$ be a sufficiently small positive speed, with $v<1/\sqrt2$. The vectors $e_i$ are the three spatial basis vectors. Then

$$
\begin{aligned}
E_{00}&=P(0),\\
E_{0i}&=\frac{P(ve_i)-P(-ve_i)}{4v},\\
E_{ii}&=\frac{P(ve_i)+P(-ve_i)-2P(0)}{2v^2},\\
E_{ij}&=\frac{P(ve_i+ve_j)-P(ve_i)-P(ve_j)+P(0)}{2v^2},
\qquad i<j.
\end{aligned}
$$

The rest measurement, six opposite axial boosts and three mixed boosts determine ten independent components. The odd part under reversal of velocity detects the momentum terms, while the even part detects the stresses. These ten directions suffice for the exact algebraic reconstruction once we have the local contractions. The small-ball limit is still needed for each direction.

Repeating the argument at every point of a neighbourhood gives

$$
\boxed{\delta G_{ab}=\frac{2\pi}{\hbar\eta}\,\delta\langle T_{ab}\rangle.}
$$

The same entropy density $\eta$ must apply to these comparisons. Allowing a separate value for every observer would prevent us from defining a single residual tensor $E_{ab}$.

## 7.7. Where does Newton's constant enter?

The preceding calculation fixes a gravitational coupling in terms of the entropy per unit area,

$$
G_{\mathrm{ent}}=\frac{1}{4\hbar\eta},
\qquad
\frac{2\pi}{\hbar\eta}=8\pi G_{\mathrm{ent}}.
$$

If this coupling agrees with the independently measured Newton constant $G_{\mathrm N}$, we recover the **linearized semiclassical Einstein equation** about the flat reference,

$$
\boxed{\delta G_{\mu\nu}=8\pi G_{\mathrm N}\,\delta\langle T_{\mu\nu}\rangle.}
$$

The factor $2\pi$ came from the normalization of modular flow. The factor of two in the Gauss identity cancelled the half in the area response. The remaining factor of four in the conventional $8\pi G_{\mathrm N}$ comes from identifying the area coefficient with $1/(4\hbar G_{\mathrm N})$.

### An independent physical test

For a static weak field with negligible anisotropic stress, take the metric

$$
ds^2=-(1+2\Phi)\,dt^2+(1-2\Phi)\,d\mathbf x^2,
\qquad |\Phi|\ll1.
$$

The spatial perturbation is $q_{ij}=-2\Phi\,\delta_{ij}$. Using the linearized curvature formula from note 04,

$$
\delta R^{(3)}=\partial_i\partial_j q_{ij}-\nabla^2 q_{ii}
=-2\nabla^2\Phi+6\nabla^2\Phi=4\nabla^2\Phi.
$$

Thus $\delta G_{00}=2\nabla^2\Phi$. In the nonrelativistic limit with energy density perturbation $\delta\rho$, the equilibrium prediction becomes

$$
\nabla^2\Phi=4\pi G_{\mathrm{ent}}\,\delta\rho.
$$

This gives a way to test the normalization when the matter assumptions extend to this regime. Determine $\eta$ from the entropy response of the microscopic model, then independently measure the potential experienced by slow probes around a known source. Deriving both quantities by inserting the same field equation would make the comparison circular. The conformal vacuum calculation alone does not establish the response of massive nonrelativistic matter.

## 7.8. What the derivation establishes

For the stated family of variations, equilibrium on small balls implies the tensor equation once the following conditions hold together.

1. The resource metric and the geometry governing matter propagation describe the same smooth spacetime region. The curvature and its first variations have a controlled continuum limit.
2. The physical geometric entropy has a common first-order area response, and the remaining matter entropy has the local stress response of Section 7.3 at the required accuracy.
3. The reference is flat with vanishing slice extrinsic curvature and subtracted background stress. We compare the same fields on the full family of fixed-volume balls.
4. The weighted errors are $o(\ell^4)$ for the normals used, and the fields are continuous at every centre. The available normals determine every component of a symmetric tensor.
5. The entropy coupling must agree with the measured gravitational coupling to identify the result with Einstein gravity at its observed strength.

The first four conditions yield the linearized equation with $G_{\mathrm{ent}}$. Conversely, inserting that equation into the weighted integral recovers stationarity to the same accuracy under the common response assumptions. The entropy postulate is therefore a way of expressing the gravitational condition in regional variables. A microscopic explanation must still establish why the physical ensemble obeys it.

This argument fixes the full first-order tensor about the chosen reference. It does not determine the absolute vacuum curvature or a cosmological constant, prove the nonlinear equations, or establish that the stationary state is stable. The [causal-diamond analysis of Jacobson and Visser](https://arxiv.org/abs/1812.01596) treats a broader class of maximally symmetric reference spacetimes.

The passage from entanglement equilibrium to gravitation follows [Jacobson's argument](https://arxiv.org/abs/1505.04753). The specific question for QRT is whether the curvature reconstructed from quantum resource prices, the modular response of matter and the entropy density arise in the same physical system. In note 08 we will examine how the microscopic dynamics of a quantum link can give rise to a common first variation of entropy and area.

*Further reading.* The [QRT gravitational equilibrium section](../../manuscripts/geometry-of-relationships/source/sections/s7_gravity.tex) states the conditional theorem. The [weighted response appendix](../../manuscripts/geometry-of-relationships/source/appendices/e_gravity.tex) gives the geometric identities, error estimates and kernel moments.
