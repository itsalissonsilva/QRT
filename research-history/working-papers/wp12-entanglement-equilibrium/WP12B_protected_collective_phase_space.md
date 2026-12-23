# WP12B — Protected collective phase space

28 November 2026. **Result:** a specified collective-noise model and a separately imposed singlet constraint produce an exact physical qubit with a nonzero symplectic form and autonomous exchange dynamics. A semiclassical family produces a two-dimensional tetrahedral shape phase space. Neither the noise kernel nor a closed bracket alone selects spatial geometry or gravitational evolution.

Status labels: **[P]** proved here, generally reproducing standard mathematics; **[N]** new reproducible finite computation; **[L]** imported literature; **[A]** supplied physical input; **[O]** open. Source and baseline scope are recorded in `ledgers/spin_sources.md` and `ledgers/spin_baseline.md`. Numerical units are ħ=1. The area/action conversion κ remains independent of Newton's constant.

## B1. What is selected, and by which assumption

**[A]** The common microscopic system is four angular momenta, initially four spin-1/2 factors, with $C_a=\sum_iJ_i^a$, collective Hermitian noise

\[
\mathcal L^\dagger(O)=-\frac12\sum_a[C_a,[C_a,O]],
\]

and an independently allowed invariant exchange Hamiltonian $H=Q_{12}+0.7Q_{13}$, where $Q_{ij}=\mathbf J_i\cdot\mathbf J_j$. Time, its normalization, the noise representation and the exchange coefficients are inputs. The construction extends WP5/WP11's same protected sector rather than replacing it with an ADM Hamiltonian.

**[P]** With the Hilbert–Schmidt inner product,

\[
-\operatorname{Tr}O^\dagger\mathcal L^\dagger(O)
=\frac12\sum_a\|[C_a,O]\|_2^2.
\]

Thus the kernel is exactly $\{C_a\}'$. Its products and adjoints close because it is a commutant. The trace state is faithful and invariant. The long-time dissipative projection equals Haar averaging by conjugation: both are orthogonal projections onto this commutant. This statement uses Hermitian jumps and the finite-dimensional model; a general channel's fixed operator space need not close under the original product without further hypotheses.

Four spin-1/2 factors decompose as

\[
\mathcal H\simeq V_2\oplus(V_1\otimes\mathbb C^3)
\oplus(V_0\otimes\mathbb C^2),\qquad
\mathcal A_{\rm stable}\simeq\mathbb C\oplus M_3\oplus M_2.
\]

Its dimension is $1+9+4=14$, with three central sectors. The physical singlet projection $P_0$ yields $P_0\mathcal A_{\rm stable}P_0\simeq M_2$. It is obtained by imposing $C_a\psi=0$, **not** by applying the noise to an arbitrary state: collective noise preserves total-spin sector weights. The three-spin control still has a protected multiplicity qubit but no singlet. This immediately disproves any universal identification of protected information with the Dirac physical space or with a tetrahedron.

| Construction | Physical content in this model | Additional condition |
|---|---|---|
| Noise protection | The multiplicity algebra survives collective errors | Restricted noise and permitted observation times |
| Environmental decoherence | A channel suppresses noncommuting information | Environment/dilation, not a gauge declaration |
| Observable Haar twirl | Conditional projection onto the commutant | No physical process implied by the integral alone |
| Vector group average | Projects onto singlets | Stronger sector selection than the observable twirl |
| Gauge interpretation | Rotated descriptions give identical admissible statistics | Entire intervention class, including ancillas/composition, must respect it |
| Physical constraints | $C_a\psi=0$ restricts states | Singlet sector is a physical input or an independently justified low-energy sector |
| Operational equivalence | Equality for all permitted experiments | Equality of a few invariants is insufficient |

For a penalty Λ$\mathbf C^2$, the four-spin singlet lies below the spin-one sector by $2\Lambda\hbar^2$. Invariant exchange preserves it exactly. A generic weak symmetry-breaking perturbation yields a low-energy approximation with leakage governed by perturbation/gap and second-order energy corrections; the penalty does not establish a gauge principle. Logical depolarizing noise destroys exact protection, while collective noise is identically zero within the singlet and supplies no thermal equilibration there.

## B2. The exact projectability criterion

Let $q:M\to Q$ be a smooth surjective submersion on a regular stratum of a microscopic Poisson manifold. **[P]** A Poisson bracket descends to (Q) precisely when the pullbacks of smooth functions on (Q) form a Poisson subalgebra. In local separating coordinates this is

\[
\{q^A,q^B\}_M=J^{AB}(q).
\]

Necessity follows by pulling back the target coordinate bracket. For sufficiency, the chain rule defines the bracket of arbitrary pullbacks using $J^{AB}$, independently of the representative in a fiber. Jacobi and Leibniz descend because $q^*$ is injective. Singular quotient images require a Poisson algebra of functions and stratum-by-stratum treatment; a single smooth tensor need not describe their union.

For expectation functions $f_A=\langle A\rangle$,

\[
\{f_A,f_B\}=\langle[A,B]\rangle/(i\hbar).
\]

Therefore a finite real Hermitian space containing the identity and closed under commutators divided by $i\hbar$ gives a sufficient exact expectation-level closure. A product-closed observable algebra supplies such a space. It does **not** follow that an arbitrary small selection of its generators is closed: nonlinear quantum expectation values can require correlations and higher moments.

### An explicit failure inside the physical tetrahedron

In the basis specified in WP12C,

\[
Q_{12}=\hbar^2(-I/4-\sigma_z/2),\quad
Q_{13}=\hbar^2(-I/4+\sigma_z/4-\sqrt3\sigma_x/4),\quad
T=\frac{\sqrt3\hbar^3}{4}\sigma_y.
\]

Take $\psi_\pm=\sqrt{1-p}\vert 0_L\rangle+e^{\pm i\varphi}\sqrt p\vert 1_L\rangle$. Their $\langle Q_{12}\rangle,\langle Q_{13}\rangle$ coincide but their bracket $\langle T\rangle$ has opposite signs. At $p=0.37,\varphi=0.8$, the common pair is ((-0.38,-0.47630756)) and the brackets are ±0.29994150. Consequently these two geometric expectations alone do not carry a global descended Poisson structure. The orientation-sensitive triple product resolves this ambiguity. On a sheet with a fixed nonzero orientation one can work locally; discarding the sheet label is the obstruction.

### Closure does not imply autonomous dynamics

On two logical qubits retain $r_a=\langle\sigma_a\otimes I\rangle$. Their brackets close:

\[
\{r_a,r_b\}=\frac2\hbar\epsilon_{abc}r_c.
\]

For $H=\sigma_z\otimes\sigma_z$, however, ħ$\dot r_x=-2\langle\sigma_y\otimes\sigma_z\rangle$. The states $\vert +y\rangle\otimes\vert 0\rangle$ and $\vert +y\rangle\otimes\vert 1\rangle$ have the same $r=(0,1,0)$, but ħ$\dot r_x=-2,+2$. This is a computed counterexample to dynamical closure. Autonomy needs $\{q^A,H_{\rm micro}\}$ constant on each (q)-fiber, or a controlled approximation with specified state preparation and error bounds. If $H=h(q)$, it follows immediately; generic coupling to discarded variables violates it.

## B3. The physical symplectic leaf

**[P]** For the complete logical Bloch vector $r_a=\langle\sigma_a\rangle$, the bracket is the Lie–Poisson tensor above. Its Casimir is $r^2$. It has rank two away from the origin and rank zero at the maximally mixed point. The fixed-radius spheres are symplectic leaves. The pure-state physical manifold is the unit sphere, equivalently $\mathbb{CP}^1$; mixed states fill the Bloch ball and are not one symplectic manifold.

Write the normalized singlet state as

\[
|\Psi(p,\varphi)\rangle=\sqrt{1-p}|0_L\rangle+
e^{i\varphi}\sqrt p|1_L\rangle.
\]

Direct differentiation gives

\[
\mathcal A=i\hbar\langle\Psi|d\Psi\rangle=-\hbar p\,d\varphi,
\qquad \Omega=2\hbar\operatorname{Im}\langle d\Psi_\perp|d\Psi_\perp\rangle
=\hbar\,dp\wedge d\varphi=-d\mathcal A.
\]

Here Ω's component formula means Ω(∂p,∂φ)=2ħ Im⟨∂pΨ⊥|∂φΨ⊥⟩. This fixes the sign relative to the Berry one-form used in the action; changing the Berry convention changes the apparent sign, not the evolution. With $\iota_{X_H}\Omega=dH$, the action yields

\[
\dot p=\hbar^{-1}\partial_\varphi H,\qquad
\dot\varphi=-\hbar^{-1}\partial_p H.
\]

For $H=Q_{12}$, $H=\hbar^2(p-3/4)$: populations stay fixed and φ evolves at rate −ħ times the exchange coefficient, agreeing with Schrödinger evolution. General exchange rotates the logical Bloch sphere and changes geometric correlators. The coordinate chart degenerates at $p=0,1$; the two-form on the sphere does not.

For $H=Q_{12}+0.7Q_{13}$, the exact 121-time-point trajectory in `data/spin_shape_dynamics.csv` has $Q_{12}$ range 0.4753713 and $Q_{13}$ range 0.6791019. Energy drift is below $3\times10^{-15}$. This is autonomous physical dynamics because the complete constrained Hilbert space is retained. It is not an emergent gravitational equation.

### Classical shape variables and a second closure mechanism

For closing classical vectors of fixed lengths $L_i$, set $x=\mathbf J_1\cdot\mathbf J_2$, $y=\mathbf J_1\cdot\mathbf J_3$, $t=\mathbf J_1\cdot(\mathbf J_2\times\mathbf J_3)$. Closure fixes $z=\mathbf J_2\cdot\mathbf J_3=c-x-y$, $c=(L_4^2-L_1^2-L_2^2-L_3^2)/2$. Define

\[
P(x,y)=\det\begin{pmatrix}L_1^2&x&y\\x&L_2^2&c-x-y\\y&c-x-y&L_3^2\end{pmatrix}.
\]

The vector Lie–Poisson bracket gives {x,y}=t. Using $t^2=P$, on a regular sheet and then by polynomial continuation,

\[
\{x,t\}=\tfrac12P_y,\qquad \{y,t\}=-\tfrac12P_x.
\]

Thus $t^2-P(x,y)$ is a Casimir of this three-coordinate presentation. The physical surface includes Gram positivity inequalities; not every solution of the polynomial is a tetrahedron. Its regular rank is two. At $t=0$, rank can remain two if the gradient of (P) is nonzero; zero oriented volume alone is not identical to a singular Poisson stratum. This classical closure must not be substituted into quantum expectations: $\langle\hat t^2\rangle\ne\langle\hat t\rangle^2$, and higher-spin operators require quantum corrections/higher moments.

## B4. Variational state families, null directions and admissible variations

For any normalized family Ψ(q), retain the same Ω convention and define $E(q)=\langle H\rangle_q$. The variational equation is $\iota_{\dot q}\Omega=dE$. A null vector (v) imposes $dE(v)=0$ for consistency. It is a gauge redundancy only if it acts trivially on the entire admissible observable family and is compatible with the constraints and dynamics. A redundant parameter certainly supplies a null vector; a poorly chosen or overly real variational ansatz can instead lose physical conjugate information. For example a real meridian of the logical Bloch sphere has zero pulled-back two-form despite containing physically distinct states.

The full singlet ℙ¹ has no physical null direction; a global phase before projectivization is redundant. In the classical four-sphere product, imposing closure gives three rotational null directions, removed by SO(3) quotient on the regular stratum. These are genuine internal frame redundancies once rotationally invariant interventions are stipulated.

The larger-spin family in WP12C is chosen by minimum-uncertainty spin preparation followed by invariant projection. Its two-form is computed from derivatives of the actual projected states. Rank is two at every reported test point. Exact exchange Schrödinger evolution generally leaves this family; the normal residual is recorded, rather than treating TDVP as exact. Conservation of a chosen variational energy does not prove that omitted modes are stable or equilibrated.

**Physical variation domain supplied by the finite model:** normalized rays in $\mathcal H_{\rm phys}$, and unitary tangent directions generated by allowed invariant Hermitian controls. All face-spin labels are fixed. For spin 1/2 the chosen positive volume operator is also scalar, so fixed volume imposes no additional tangent restriction. For larger spins, fixing $\langle\hat V\rangle$ defines a level set where its differential is nonzero. This level set is a usable finite quantum constraint, but its identification with the operational volume of a continuum spatial ball is not yet derived. It cannot be silently used as Jacobson's geometric volume constraint.

## B5. Reproduction and decision

Run `python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/spin_geometry.py`. The script independently forms all 16-dimensional spin operators, the noise superoperator, the invariant basis, the triple product and the exact trajectory. Assertions check singlet invariance, protected-algebra dimension, the full commutator, physical-algebra span, volume degeneracy, nonprojectability, dynamical nonautonomy and intrinsic face mismatch. Data are `spin_exact.json` and `spin_shape_dynamics.csv`.

Gate 2 passes for an explicitly selected finite collective phase space, with input dynamics and admissible operations disclosed. It does not pass for a continuum gravitational metric phase space. Q3 and Q5 have constructive positive answers in this restricted sense. Q11 has a finite level-set definition but lacks the operational continuum-volume identification. Thermal or gravitational equilibrium is not a consequence of the protection mechanism.
