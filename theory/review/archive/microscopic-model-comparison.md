# Can a single physical system satisfy all these conditions simultaneously?

*Quantum Relational Theory · Archived comparison of microscopic models*

## 1. What would count as a microscopic realization?

Suppose we prepare a small excitation near the centre of a ball. We can repeat the preparation to measure the cost of transmitting a qubit between neighbouring stations, determine the propagation of a matter wave and reconstruct the state accessible inside the ball. In the preceding notes we used these measurements to define a metric, a causal structure and an entropy. We would now like to calculate all three from the same microscopic dynamics and determine whether the curvature produced by the excitation agrees with the value predicted by the entropy.

**None of the models examined so far establishes the full result.** We can see where the difficulty arises by following a perturbation through each calculation, keeping track of which physical degrees of freedom enter the measurements.

We take the accessible systems and operations of [note 01](../01-what-constitutes-a-quantum-relation.md) as given. We choose a reference state and specify which changes of the preparation are physically possible with the available resources. The [costs](../02-how-do-resource-costs-give-rise-to-a-metric.md) must then give a [spatial geometry](../03-geometric-reconstruction.md) whose [curvature](../04-curvature.md) and first variation converge as we refine the stations. We can check the interpretation of this geometry by sending matter through it and comparing arrival times and clock readings with the predictions of the metric. The [modular flow](../05-causality-and-time.md) of the physical region must also have the normalization required by these clocks.

Consider a fixed-volume ball $B=B_\ell(p,u)$ and an allowed first variation $X$ about the reference. Write

$$
a_B(X)=\left.\delta_X A_B\right|_V,\qquad
b_B(X)=-\delta_X\langle K_B\rangle,
$$

where $K_B$ is the reference matter modular Hamiltonian. The [first law](../06-statistical-mechanics.md) gives $\delta_X S_{\mathrm M}=-b_B(X)$. The two further statements we used in [note 07](../07-gravitation.md) are

$$
\delta_X S_{\mathrm{geom}}=\eta\,a_B(X),\qquad
\delta_X S_{\mathrm{geom}}=b_B(X)
$$

to leading order. The first identifies a physical entropy with a geometric response. The second expresses stationarity. Measuring the geometric entropy separately lets us distinguish a failure of the area law from a failure of equilibrium.

For example, let $a_1,b_1$ and $a_2,b_2$ denote the leading coefficients of the responses to two preparations. If both obey the same law, eliminating $\eta$ gives

$$
b_1a_2-b_2a_1=0.
$$

If $a_1\ne0$, the first preparation fixes a candidate ratio $b_1/a_1$ and the second tests it. A preparation with $a_2=0$ must have $b_2=0$. If both responses vanish for every preparation, we learn nothing about the value of $\eta$. Even when the ratios agree, we must compare them with a positive coefficient obtained independently from the microscopic entropy.

## 2. When does the cancellation follow from a conservation law?

In the [connected strip](../../../manuscripts/geometry-of-relationships/source/sections/s6_statistics.tex) of note 06, assembling a triangular cell adds an area $a=\sqrt{3}\,\xi^2$ measured from its three sides. The same operation transfers one unit of a conserved quantity from the matter sector to the geometric sector. At a common conjugate potential $\lambda$, we therefore have

$$
\begin{aligned}
\delta A &= a\,\delta\langle N_{\mathrm G}\rangle,\\
\delta S_{\mathrm G} &= \lambda\,\delta\langle N_{\mathrm G}\rangle,\\
\delta S_{\mathrm M} &= \lambda\,\delta\langle N_{\mathrm M}\rangle
                    =-\lambda\,\delta\langle N_{\mathrm G}\rangle.
\end{aligned}
$$

The cancellation follows because the number of cells determines the area and enters the exchange law. For a subregion we must also account for transfers through its boundary, since conservation of the total count allows one part of the strip to gain cells at the expense of another.

The [strip construction](../../physical-realizations/QRT_common_model_compatibility_matrix.md) gives $\eta=\lambda/a$ for the allowed exchanges. It leaves us without a three-dimensional interior whose volume we can hold fixed while its boundary changes shape. To test that variation we need a different model.

## 3. A ball whose area changes at constant entropy

In the [centred ball experiment](../../../investigations/gravitation/entropy-balance/docs/centered_ball.md) the state of a quantum bond controls the rate at which matter can pass between neighbouring stations. Varying the rates changes the distances measured by transmission costs. In the isotropic continuum limit take

$$
J_\epsilon(r)=q(\epsilon)+\epsilon r^2,\qquad
h_{ij}=J_\epsilon^{-2}\delta_{ij},\qquad q(0)=1.
$$

Keep the same stations inside the coordinate sphere $r=L$. Its proper radius can change. To preserve the enclosed proper volume we choose $q$ so that

$$
4\pi\int_0^L\frac{r^2\,dr}{[q(\epsilon)+\epsilon r^2]^3}
=\frac{4\pi L^3}{3}.
$$

Differentiating at $\epsilon=0$ gives

$$
0=-12\pi\left(\frac{L^3}{3}q'(0)+\frac{L^5}{5}\right),
\qquad q'(0)=-\frac{3L^2}{5}.
$$

The proper area of the sphere and its derivative are therefore

$$
A(\epsilon)=\frac{4\pi L^2}{[q(\epsilon)+\epsilon L^2]^2},
\qquad A'(0)=-\frac{16\pi}{5}L^4.
$$

We can check this result against the curvature calculation of note 04. The spatial scalar curvature is $R^{(3)}=24q(\epsilon)\epsilon$, so the weighted curvature formula gives

$$
-\frac12\int_{B_L}\frac{L^2-r^2}{2L}\,(R^{(3)})'(0)\,d^3x
=-\frac12\,24\,\frac{4\pi L^4}{15}
=-\frac{16\pi}{5}L^4.
$$

Now consider how the bonds were prepared. We can vary the relative phase of each entangled pair by acting on one endpoint. This changes the transmission rate while preserving the Schmidt probabilities. The initial matter covariance is also held fixed. Since the material boundary encloses the same stations, the preparation factors as $U_B\otimes U_{\bar B}$ and the reduced state satisfies

$$
\rho_B(\epsilon)=U_B(\epsilon)\rho_B(0)U_B^\dagger(\epsilon).
$$

All eigenvalues of $\rho_B$ are unchanged. The bond entropy and the full regional entropy are therefore separately stationary. In the [finite calculation](../../../investigations/gravitation/entropy-balance/results/centered_ball.json) with $L=1$ the same 59 stations give $469.212695$ nats for each of the three preparations, while the area slope reconstructed from transmission prices is approximately $-10.05310$.

For this variation the total entropy is stationary, yet the identification of the bond entropy with $\eta A$ fails for every $\eta>0$. For each radius we have retuned $q$ to keep that ball’s volume fixed. This family therefore tests the area law on individual balls. Its discrepancy is proportional to $L^4$, precisely the order retained in the gravitational equation. A microscopic theory could exclude this variation through an equilibrium constraint, but we would have to derive the constraint from the dynamics independently of the desired area law.

## 4. Do different forms of matter see the same geometry?

Suppose we determine $\eta$ in the vacuum and use $G_{\mathrm{ent}}=1/(4\hbar\eta)$ to predict the field of a localized particle. In the [weak-field experiment](../../../investigations/gravitation/weak-field/README.md), the predicted central curvature exceeds the value measured from the spatial rods by a factor of about $318$. The predicted clock shift exceeds the calculated shift by a factor of about $602$, and a separate propagating matter band suffers no deflection.

The [species comparison](../../../investigations/gravitation/weak-field/docs/source_controls.md) explains why changing the value of $G_{\mathrm{ent}}$ cannot resolve the problem. Two species with identical positive local energy densities couple to the material with opposite signs and produce opposite spatial curvatures. On a time-symmetric slice the equation of note 07 requires

$$
\delta R^{(3)}=16\pi G_{\mathrm{ent}}\,\delta\langle T_{uu}\rangle.
$$

The right-hand side is the same for the two sources. The material responds to a property of the particle that its energy density alone does not specify.

## 5. Can a collective excitation give the required response?

We can test more components of the source by preparing matter pulses of equal energy with different spatial stresses. A beam of probes passing through a pulse measures the change $d$ in the transverse area of a bundle of rays. The statistical measurement is $b=-\delta\langle K\rangle$ for a Rindler wedge. Changing the phase of a pulse can reverse the first moment of the flux, and hence the modular response, while preserving the total energy.

These are optical and wedge measurements. They test the tensor structure and normalization of a proposed coupling. The fixed-volume balls of note 07 require a separate calculation.

In the [massive mediator model](../../../investigations/numerical-experiments/interacting-vacuum/README.md) six rotations of the source span the six spatial stresses, and the optical response has rank six. The measured area has the wrong sign for a positive entropy density. Even allowing a signed coefficient fails to give one value for the trace and shear responses.

We can repeat the comparison in the large-$N$ [scalar model of Carone, Erlich and Vaman](https://arxiv.org/abs/1610.08521). The action assumes general covariance, and the parameters are tuned to admit a flat vacuum. Summing the stress fluctuations of many scalar fields gives a massless collective mode. In the rest frame of a timelike momentum transfer, the leading spatial strain takes the form

$$
h_{ij}(\omega)=
\frac{(\operatorname{tr}T)\delta_{ij}-2T_{ij}}{M_{\mathrm P}^2\omega^2}
+O(\omega^0 T).
$$

Here $M_{\mathrm P}^2$ is determined by the stress response of the vacuum. The pole fixes the low-frequency dependence, while the numerator fixes the relative response to a compression and a shear. We can now ask whether the vacuum entropy predicts the size of the strain. We set $\hbar=1$ in the following comparisons.

### Two measurements of the vacuum coefficient

The [collective vacuum calculation](../../../investigations/numerical-experiments/collective-vacuum/README.md) uses two prescriptions fixed before the pulses are prepared. The source field has mass $m$ and the bath consists of $2^{20}$ scalar species of mass $2m$. With a regulator mass of $512m$, the mutual information between two regions separated by a proper distance $1/m$, divided by twice the transverse area, gives $\eta_{\mathrm{gap}}=131.163\,m^2$. A [replica calculation](../../../investigations/numerical-experiments/collective-vacuum/entropy/README.md) on a cone gives $\eta_{\mathrm{cone}}=9.11112\times10^8\,m^2$.

For one $xz$ shear in the band centred at $\omega=3.2m$ the matter and probe measurements give

$$
b=1.04815\times10^{-3},\qquad
d_{\mathrm{probe}}=1.15033\times10^{-12}\,m^{-2}.
$$

Inserting the same matter response into the two area predictions gives

$$
\begin{aligned}
b/\eta_{\mathrm{gap}}  &=7.99123\times10^{-6}\,m^{-2},\\
b/\eta_{\mathrm{cone}} &=1.15041\times10^{-12}\,m^{-2}.
\end{aligned}
$$

The finite separation prescription overestimates the area change by a factor of about $6.95$ million. The cone prediction agrees closely with the probe. We can repeat this comparison over the [pulse records](../../../investigations/numerical-experiments/collective-vacuum/pulses.json) by counting both phases of every source, screen and probe setting in all three frequency bands. All 1,134 pairs have matching signs. With equal weight for each recorded pair the relative error is

$$
\mathcal E(\eta)=
\sqrt{\frac{\sum_i(\eta d_i-b_i)^2}{\sum_i b_i^2}},
\qquad
\mathcal E(\eta_{\mathrm{cone}})=4.08\times10^{-4},
\qquad
\mathcal E(\eta_{\mathrm{gap}})=0.99999986.
$$

Several readings use the same preparation, so the 1,134 entries include correlated measurements.

The two prescriptions sample different parts of the vacuum correlations. The gap suppresses the contribution of wavelengths much shorter than $1/m$, whereas the cone coefficient and the inverse gravitational coupling depend on the same ultraviolet contribution to the scalar determinant. This explains the infrared agreement. At finite frequency the trace and shear corrections differ.

The cone calculation includes regulator fields with signed weights. We still need to identify a physical quantum state and a regional entropy that give this coefficient. In addition, the modular calculation follows the tagged matter field. The response of the other scalars could contribute to the modular energy of the complete physical wedge. Both identifications matter for using the result in note 07.

## 6. A comparison with holography

In [ABJM theory](https://arxiv.org/abs/0806.1218) at level one and large rank, we can compare two calculations of the coupling using the holographic description. The universal finite term of the boundary vacuum disk entropy is $-F$, and the corresponding bulk hemisphere has renormalized area $-2\pi L_{\mathrm{AdS}}^2$. Their ratio gives

$$
\eta_{\mathrm{vac}}=\frac{F}{2\pi L_{\mathrm{AdS}}^2}.
$$

Independently, flux quantization and dimensional reduction determine $G_4$. At leading order the two calculations give

$$
8\pi G_4\,\eta_{\mathrm{vac}}=2\pi.
$$

In the [six-stress calculation](../../../investigations/gravitation/six-stress-vacuum/README.md) the same coefficient predicts the optical response to six rotated sources in the local, short-wavelength semiclassical limit. This provides an example in which a quantum vacuum supplies the normalization required by the gravitational description.

The calculation uses the holographic identification of a boundary disk with a bulk region and the bulk Einstein dynamics at two derivatives. The vacuum calibration, perturbed bulk matter entropy and communication cost of the probes refer to different observables. To derive gravitation from quantum relations we would have to explain their correspondence and obtain the dynamics used in the comparison.

## 7. What could enforce a common coefficient?

The strip suggests looking for a microscopic restriction on the allowed responses. We would like such a restriction to preserve the freedom to prepare a shear, a compression or a flow of momentum. Reducing every perturbation to the exchange of a single charge would remove the very distinctions needed to test the tensor equation.

One possibility is to study what happens when we physically rearrange the measuring systems and return them to their initial configuration. Let $S_\gamma$ describe how a closed sequence of operations $\gamma$ transports the preparation, and $R_\gamma$ how it transports the readings. If the response is linear with map $H$, applying the preparation before or after transport must give consistent readings at equilibrium,

$$
R_\gamma H=H S_\gamma.
$$

Under the reversible exchange and detailed balance assumptions of the [equilibrium calculation](../../../investigations/statistical-mechanics/relational-mechanics/equilibrium.md), these equations characterize the stationary maps. Suppose both the statistical and the geometric measurements undergo the same transports and the space of solutions is one-dimensional. Then any two nonzero solutions satisfy

$$
H_{\mathrm{stat}}=\alpha H_{\mathrm{area}}.
$$

There is a distinction between the dimension of the space of maps and the rank of a map. For example, the multiples of the $6\times6$ identity form a one-dimensional space, although every nonzero multiple distinguishes all six input directions. One calibration could therefore fix the response to all six stresses. The sign and physical value of $\alpha$ still require a measurement.

In the [oscillator array](../../../investigations/quantum-transport/common-transport/README.md) the same fluctuating bond controls the entanglement spectrum and the transmission rate. A statistical cost of completing the region and the optical area have proportional variations for a family of sources in three null directions. However, the low-energy carrier defines the causal cone, while the oscillator endpoints supply the entropy. Their modular Hamiltonian fails the test against the physical boost energy. We still need to establish common transport for the complete matter observable and the area measured by the probes.

## 8. What remains to be shown?

We can now formulate a test for a candidate Hamiltonian. We first derive the allowed equilibrium perturbations from the dynamics and the preparation constraints, then repeat the centred ball experiment for that ensemble. If the phase variation of Section 3 survives, an entropy depending only on the bond Schmidt probabilities cannot supply the area term. If the dynamics removes that variation, we must check that enough independent matter perturbations remain to test the gravitational response.

For each surviving perturbation we would need to establish, in the same refinement limit,

$$
\begin{aligned}
\delta S_{\mathrm{geom}}-\eta\,\delta A|_V &=o(\ell^4),\\
\delta S_{\mathrm M}
-\frac{2\pi}{\hbar}\int_{B_\ell}w_\ell\,\delta\langle T_{uu}\rangle\,d^3x
&=o(\ell^4),\\
\left.\delta S_{\mathrm{gen}}\right|_V &=o(\ell^4).
\end{aligned}
$$

Here $w_\ell=(\ell^2-r^2)/(2\ell)$ and the microscopic spacing must become small compared with $\ell$ as the ball shrinks. The comparisons must cover a neighbourhood of centres and enough timelike normals to reconstruct the ten components of the field equation, using the same perturbation of the fields throughout. We would then compare $1/(4\hbar\eta)$ with the coupling measured independently from the motion of probes.

With the geometric and causal assumptions of note 07, the [entanglement equilibrium argument](https://arxiv.org/abs/1505.04753) explains why these conditions imply the linearized semiclassical Einstein equation. The unresolved microscopic question is why a change in the state that alters the cost of transmitting a qubit should also alter the geometric entropy of the region by exactly the amount required by its matter modular energy. The centred ball shows that we can change the first quantity while leaving the second fixed. Any proposed realization must explain what prevents this separation in its physical equilibrium states.
