# Modular evolution of an actual tetrahedral edge price

In the frozen QRT tetrahedral model, two states can have **the same probability for every classical price record** and give different prices after modular evolution. The difference persists arbitrarily close to the interacting equilibrium state at its exact energy. The full quantum state contains information required to propagate the price. The equilibrium price distribution itself is stationary, as modular invariance requires. [Computed data](../results/tetrahedral_prices.json) · [Reproduction script](../code/tetrahedral_prices.py)

## Which price and which regional algebra?

The earlier hardware connects five terminal laboratories to three hubs by controller-dependent hopping on two matter rails. For a measured controller record $z_v=\pm1$, the success probability of one native isolated arm attempt is $p_v(z_v)=\sin^2(\pi/4+z_v/20)$. The scoped reliable service charges each attempted transfer. On a shared binary label between terminals 0 and 1, its independently calibrated branch price is

$$
q_{01}(z)=r(z_0)+r(z_1),\qquad r(z)=1/p_v(z).
$$

These branch prices agree with $c_T(z)\log_2 F_{T,z}(D_{01}(2))$ for a genuine spectral point of each measured cell with its calibrated weights. The physical apparatus therefore measures the observable $Q_{01}=r(Z_0)+r(Z_1)$. Its three distinct possible readings are 3.63691441, 4.04026819 and 4.44362196. Its expectation averages the recorded costs; pooling all outcomes before taking the reciprocal gives a different experiment. Here the resource label $D_{01}(2)$ stays fixed and the distribution over the instruments' controller records can change. Evaluating a fixed $F$ on a modularly evolved preparation tensor requires a separate action on that tensor and on its allowable transformations. [Frozen physical service](../../../../research-history/working-papers/wp-x-common-realization/FROZEN_MODEL_v1.md) · [Genuine spectral completion and calibration](../../../../research-history/working-papers/wp-x-common-realization/WPX_02_common_spectral_modular_geometry.md)

The parent is the faithful interacting Gibbs state $\sigma=e^{-0.8H}/Z$ on the 512-dimensional one-particle sector. Both regions $R_0$ and $R_1$ contain terminals 0 and 1, and they share the same physical edge. Each has four controller qubits, five matter ports and a local vacuum sector from a particle outside the region. The algebra is $M_{16}\oplus M_{160}$, comprising all controllers in each matter-charge block. We restricted the full state to this algebra, retaining the vacuum probability, and computed $K_R=-\log \sigma_R$. Throughout this report $Q_R(s)=e^{isK_R}Q_{01}e^{-isK_R}$ follows the sign convention in the question. Reversing the modular convention reverses $s$. The spectrum of an observable in this Heisenberg evolution stays fixed. Also, for **any** reference-state price projector $P$,

$$
\operatorname{Tr}\big[\sigma_R e^{isK_R}P e^{-isK_R}\big]
=\operatorname{Tr}(\sigma_R P).
$$

Consequently the reference state's entire price distribution is constant even when the observable moves appreciably. Measuring only equilibrium prices would miss that motion. [Regional algebra and earlier single-port transport test](../../../../research-history/working-papers/wp-x-common-realization/proofs/modular_and_propagation.md)

## What changes on a coherent preparation?

Prepare controller 0 along $+Y$ or $-Y$, controller 1 in $Z=+1$, the other three controllers maximally mixed, and a particle at terminal 0 on rail 0. These are accessible one-particle states. They have the same energy, 0.13, and the same distribution of **all five** $Z$ records. Measuring any cost, area, or curvature computed from those records initially yields the same distribution. Coherent preparation precedes evolution and the first price readout. An intervening $Z$ measurement would discard the coherence being tested.

| Initial preparation | Initial mean | $R_0$ mean at $s=0.5$ | Initial $R_0$ slope |
|---|---:|---:|---:|
| Equilibrium | 4.0712026224 | 4.0712026224 | 0 exactly |
| $+Y$ witness | 3.8385912971 | 3.8276328280 | −0.022576505 |
| $-Y$ witness | 3.8385912971 | 3.8501814632 | +0.022576505 |

The reference means drifted by at most $4.5\times10^{-15}$ across both regions and eight sampled times. The witness slopes equal $i\operatorname{Tr}\rho_R[K_R,Q_{01}]$. Its nonzero matrix elements connect distinct initial price records. At $s=0.5$, the Hilbert–Schmidt distance of $Q_{R_0}(s)$ to the algebra of functions of **all** regional $Z$ records is 0.0559442 times the Hilbert–Schmidt norm of $Q_{01}$ with its scalar part subtracted. Even allowing arbitrary nondiagonal controller operations leaves a residual fraction 0.00080447 outside the controller-only algebra. These distances use ordinary sector trace and the orthogonal projection onto each stated algebra. They are operator diagnostics, independent of the two chosen witness states.

### Check at the reference energy and volume

Write $\Delta=\rho_{+Y}-\rho_{-Y}$ on the parent. It has zero trace, zero diagonal in the physical controller and matter basis, and $\operatorname{Tr}(H\Delta)=0$. Hence $\sigma_\pm=\sigma\pm\epsilon\Delta$ preserve the reference energy and the full distribution of controller outcomes, including all record-defined geometric quantities. For $0<\epsilon<\lambda_{\min}(\sigma)/\|\Delta\|_{\rm op}$ they are physical. We used $0.4$ times this upper bound, giving $\epsilon=0.000197878950224$. Both preparations have minimum eigenvalue $6.1172\times10^{-5}$ and energy $-1.5084305596$. In $R_0$ their mean prices at $s=0.5$ are **4.0711981605** and **4.0712070843**, from an identical initial 4.0712026224. Smaller nonzero $\epsilon$ gives a difference proportional to $\epsilon$. Any state-independent classical rule taking initial record probabilities to later price probabilities gives the same output for both preparations and fails this test.

## Regional agreement and physical implementation

At $s=0$ the trace-adjoint physical lifts of the two regional price observables agree exactly on the parent. At $s=0.5$ their difference has relative Hilbert–Schmidt norm $0.000701148$, using the centered parent price as denominator. The simplest proposed gluing rule, evolve the same clock parameter in each region and identify the result as a single transported edge, fails here. This comparison uses the actual overlap inclusions fixed by the hardware. Transport by another independently justified region map would be a distinct proposal.

For the **whole** hardware, $K_\Omega=0.8 H+\log Z$. Ordinary evolution of the state for physical time $t=0.8s$ followed by the original heralded instrument implements the parent Heisenberg readout. At $s=0.5$, direct Hamiltonian evolution and spectral modular conjugation agree to $9.6\times10^{-13}$ relative to the centered price. The initial slope on the $+Y$ witness also follows directly from the measured interaction parameters. Write $r(Z)=r_{\rm av}+r_Z Z$. The hopping terms commute with $Q_{01}$ and the controller transverse field is $\Omega=0.07$, so $i[K_\Omega,Q_{01}]=2(0.8)\Omega r_Z(Y_0+Y_1)$ and the slope is $-0.02258781152$. This identity is specific to a global Gibbs reference.

The two **regional** evolutions were computed by diagonalizing the actual restricted states. The model has no established pulse realizing either regional generator at zero resource cost and no demonstrated action of those generators on the fixed-party resource preorder. Its ordinary global evolution includes hopping between resource parties. Access to this physical evolution therefore does not imply it is free in the declared heralded service. The measured price interval, the oscillatory finite-dimensional unitary flow, and the regional overlap test supply no pair of null coordinates undergoing reciprocal boost dilation. They establish a concrete diagnostic for the proposed interface between resource geometry and modular structure.

## A physical observable predicts the initial change in price

The whole-system derivative identifies a measurable variable that supplements the classical price records. The reference hardware gives

$$
T_{\rm hw}=2\beta\Omega\,r_Z(Y_0+Y_1)=-0.0225878115202 (Y_0+Y_1).
$$

Both Pauli observables are local controller measurements. This coefficient comes solely from the pulse parameters, the transverse field and the Gibbs inverse temperature. We applied it unchanged to both regions and tested the **entire operator**, including matter degrees of freedom, against $T_R=i[K_R,Q_{01}]$. For $R_0$, the relative Hilbert–Schmidt error $\|T_R-T_{\rm hw}\|_2/\|T_R\|_2$ is **0.00493681**. For $R_1$ it is **0.00493916**. For the parent it is $4.65\times10^{-13}$, consistent with the exact Hamiltonian identity. The component of $T_{R_0}$ outside the algebra of all controller operators tensored with the matter identity already has relative norm 0.00493500. The small remainder thus has a measurable algebraic origin. The two controller coherences predict the initial price response accurately while leaving a genuine dependence on the regional matter sector. [Code](../code/tetrahedral_tangent.py) · [Tangent and finite-time measurements](../results/tetrahedral_tangent.json)

For finite $s$ we tested three approximations to $Q_{R_0}(s)$. The first uses $Q+sT_{\rm hw}$, the second uses $Q+sT_R$, and the third adds $-\tfrac12s^2[K_R,[K_R,Q]]$ to the second. These are fixed predictions of their respective Taylor coefficients. The table reports Hilbert–Schmidt error divided by $\|Q_{R_0}(s)-Q\|_2$, i.e. relative to the **actual change**. Simply keeping the original price would have error 1 at every time listed.

| Modular time | Hardware first order | Regional first order | Regional second order |
|---:|---:|---:|---:|
| 0.05 | 0.0073152 | 0.0053872 | 0.00003582 |
| 0.10 | 0.0118713 | 0.0107742 | 0.00014323 |
| 0.25 | 0.0274344 | 0.0269320 | 0.00089356 |
| 0.50 | 0.0541719 | 0.0538394 | 0.00355125 |

The data also give errors relative to the fixed centered-price norm $\|Q-\operatorname{Tr}(Q)I/d\|_2$. With that normalization at $s=0.5$, the three errors are 0.00303179, 0.00301318 and 0.00019875. At short times the hardware estimate has a nonzero relative-error limit of 0.00493681 on the changing part. The regional first- and second-order errors relative to the price change vanish as $O(s)$ and $O(s^2)$, respectively. Those two approximations require the full regional state. The hardware comparison supplies the independent predictive test. This calculation identifies two accessible observables for short-time transport; exact closure under subsequent evolution and a transformation on spectral resources are stronger requirements.

To reproduce from the workspace root, run these commands. They check the frozen model hash and write the outputs only inside this package.

~~~powershell
python -B investigations/modular-theory/resource-prices/code/tetrahedral_prices.py
python -B investigations/modular-theory/resource-prices/code/tetrahedral_tangent.py
~~~
