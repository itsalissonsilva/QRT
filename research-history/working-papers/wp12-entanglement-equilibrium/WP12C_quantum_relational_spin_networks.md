# WP12C — Quantum relational spin networks

28 November 2026. **Result:** the WP5/WP11 protected singlet becomes an explicit quantum tetrahedral shape model, with exact observable commutators and nontrivial exchange evolution. Projected coherent intertwiners recover the classical shape symplectic form numerically as spin increases. Two actual quantum tetrahedra can be glued while preserving their symplectic data, even when the corresponding classical face shapes disagree. This constructs relational quantum geometry, not gravitational dynamics.

Conventions and status labels follow WP12B. Source: `code/spin_geometry.py` and `code/coherent_intertwiners.py`; datasets: `data/spin_exact.json`, `data/coherent_intertwiners.json`, `data/coherent_exchange_dynamics.csv`, `data/coherent_glued_network.json`.

## C1. Three interpretations and their inputs

| Interpretation | Supplied | Derived here | Not derived |
|---|---|---|---|
| I: fundamental spin networks | Graph, group, irreducible labels, invariant tensors, microscopic dynamics | Consequences of those postulates | Why these are fundamental |
| II: representation of relational algebras | Quantum angular momenta, SU(2) covariance, invariant controls and singlet sector | Intertwiner representation, invariant shape operators, their brackets and dynamics | Spatial interpretation of every protected block; gravitational normalization |
| III: protected/low-energy sector | Collective noise or a large total-spin penalty; permitted probes | Robust multiplicity information; singlet low-energy sector under the stated gap condition | Universal symmetry selection, emergence of a graph or local spacetime |

We construct II and the limited protection mechanism of III. Choosing four incident representations is encoded valence, not emergent three-dimensional topology. Minkowski reconstruction gives a Euclidean tetrahedral interpretation once closing area normals are established; it does not choose this interpretation from the abstract matrix algebra alone. A globally unitarily conjugated realization has the same algebra and dynamics without identifying four laboratory faces until the controls are specified. Model I remains a possible additional postulate, with no evidence here that it is required.

## C2. Exact quantum tetrahedron

For arbitrary spins, adding the first pair to $k$ and the second pair to the same $k$, then coupling to total spin zero, gives

\[
\dim\operatorname{Inv}\bigotimes_{i=1}^4V_{j_i}
=\#\bigl(\{|j_1-j_2|,\ldots,j_1+j_2\}\cap
\{|j_3-j_4|,\ldots,j_3+j_4\}\bigr).
\]

The sets advance in integer steps with their allowed parities; an incompatible total parity gives no singlet. For equal $j$, the dimension is $2j+1$. With four spin-1/2 factors define

\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=\frac{|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle}{\sqrt3}.
\]

The usual normalized singlet is $(\vert \uparrow\downarrow\rangle-\vert \downarrow\uparrow\rangle)/\sqrt2$. Direct action of $C_a$ annihilates both basis states; the two singlets from $0\otimes0$ and $1\otimes1$ exhaust the possibilities. In this basis

\[
Q_{12}=\hbar^2\begin{pmatrix}-3/4&0\\0&1/4\end{pmatrix},\quad
Q_{13}=\hbar^2\begin{pmatrix}0&-\sqrt3/4\\-\sqrt3/4&-1/2\end{pmatrix},\quad
T=\frac{\sqrt3\hbar^3}{4}\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
\]

Together with the identity they span the entire physical Hermitian algebra. The ambient protected algebra has dimension 14; its physical restriction has dimension four.

**[P] Commutator and sign.** Operators at different sites commute, so

\[
[Q_{12},Q_{13}]=\sum_{a,b}[J_1^a,J_1^b]J_2^aJ_3^b
=i\hbar\sum_{a,b,c}\epsilon_{abc}J_1^cJ_2^aJ_3^b
=i\hbar\,\mathbf J_1\cdot(\mathbf J_2\times\mathbf J_3).
\]

The cyclic index permutation has positive sign. This is checked using the full 16-dimensional triple product independently of its commutator definition, with zero floating-point residual in the saved calculation. The physical triple eigenvalues are ±√3 ħ³/4.

### Area, lengths, angles and the power of volume

Let physical area vectors be $\mathbf E_i=\kappa\mathbf J_i$, where κ has units area/action. This is a conversion to be calibrated; neither a Planck-area normalization nor an Immirzi parameter is derived. If physical face area is the Casimir norm, $\hat A_i=\kappa\hbar\sqrt{j_i(j_i+1)}$. The classical coadjoint orbit used for coherent spins has radius $\hbar j_i$; replacing it by the Casimir radius changes finite-spin corrections and must be stated.

For a tetrahedron with edges $a,b,c$ from a vertex, the three adjacent (consistently inward or outward) area vectors are, up to the common orientation choice, $b\times c/2,c\times a/2,a\times b/2$. Taking their triple product yields

\[
|\mathbf E_1\cdot(\mathbf E_2\times\mathbf E_3)|
=\frac{|\det(a,b,c)|^2}{8}=\frac92V^2,
\quad \boxed{V^2=\frac29\kappa^3|T|.}
\]

Thus the signed triple is an **oriented volume-squared quantity**, not volume. Its sign tracks orientation of the labeled face normals. For the edge common to faces $i,j$,

\[
l_{ij}=\frac{2|\mathbf E_i\times\mathbf E_j|}{3V},\qquad
\cos\theta_{ij}^{\rm internal}=-\frac{\mathbf E_i\cdot\mathbf E_j}{A_iA_j}.
\]

These formulas independently reconstruct all six edge lengths and dihedral angles from the area-normal Gram matrix. The code additionally reconstructs vertex coordinates and remeasures their four triangular areas and determinant volume. Quantum expectation values should be compared with these nonlinear formulas only in a controlled semiclassical regime; substituting means into a nonlinear volume operator is not exact.

One explicit quantization of this classical tetrahedral volume is

\[
\hat V=\sqrt{\frac29\kappa^3|\hat T|}.
\]

This specifies the ordering and positive spectral absolute value; it is not a claim that every LQG volume prescription on every valence has this normalization. In the spin-1/2 singlet sector,

\[
\hat V=\kappa^{3/2}\hbar^{3/2}\sqrt{\frac{\sqrt3}{18}},I_2.
\]

All states have the same positive volume, about 0.31020162 in numerical units, although their oriented triple expectation, dihedral correlators and shape dynamics vary. The fixed-volume condition is therefore vacuous in this minimal sector. It is an exact finite quantum control, not evidence that a classical continuum tetrahedron has state-independent volume.

## C3. Classical symplectic reduction and reconstruction

For four fixed coadjoint radii $L_i=\hbar j_i$, use

\[
\mathcal P=\prod_i S^2_{L_i},\qquad
\Omega_i=L_i\sin\theta_i\,d\theta_i\wedge d\phi_i,
\qquad \{J_i^a,J_k^b\}=\delta_{ik}\epsilon_{abc}J_i^c.
\]

The diagonal SO(3) action has moment map $\mathbf C=\sum_i\mathbf J_i$. At a regular zero with trivial rotational stabilizer, three moment-map conditions and three quotient directions reduce dimension $8-3-3=2$. If the vectors are collinear, stabilizers and rank change; this is a stratified reduction and the regular dimension count cannot simply be applied there. Closure is feasible only when the largest radius is at most the sum of the other three. Strict nondegenerate configurations require further exclusion of coplanar-normal/zero-volume cases.

**[L]** Kapovich–Millson introduced the reduced polygon shape space and bending coordinates; Bianchi–Donà–Speziale state the corresponding polyhedral interpretation. For positive areas and normals spanning three-dimensional space, the closing condition gives a unique bounded convex polyhedron up to translation; simultaneous rotation changes only its frame. Four generic normals give a tetrahedron. [Kapovich–Millson](https://www.math.ucdavis.edu/~kapovich/EPR/KM_96.pdf), [Bianchi–Donà–Speziale, §2](https://arxiv.org/pdf/1009.3402).

To fix conventions concretely for equal $j$, write $D=\vert \mathbf J_1+\mathbf J_2\vert =\hbar j d$, $a=\sqrt{1-d^2/4}$, $z=d/2$, and

\[
\begin{aligned}
n_1&=(a,0,z),&n_2&=(-a,0,z),\\
n_3&=(a\cos\varphi,a\sin\varphi,-z),&
n_4&=(-a\cos\varphi,-a\sin\varphi,-z).
\end{aligned}
\]

The normals close and each has unit norm. In this chart (0<d<2); nonzero tetrahedral volume also requires φ away from 0 and π. Pull back the four sphere forms. The first two azimuths are constant; each of the last two contributes ħj $dd\wedge d\varphi/2$. Therefore

\[
\boxed{\Omega_{\rm shape}=dD\wedge d\varphi
=\hbar j\,dd\wedge d\varphi,\qquad \{D,\varphi\}=1.}
\]

The bending Hamiltonian $D$ rotates the first pair about its sum. In the gauge keeping the first pair's plane fixed, the relative angle decreases: ẋφ=−1, consistently with this sign. For unequal radii, $D$ lies in the intersection of the two pairwise triangle-inequality intervals; the angle chart collapses at endpoints. The local two-form is canonical but does not imply a globally nonsingular cylinder.

These are two **intrinsic shape** variables at fixed face areas. Calling one conjugate to the other does not make it extrinsic curvature or a time derivative of a spatial metric. There are no independent area/twist pairs in this reduced model.

## C4. Actual coherent intertwiners and semiclassical errors

We use a minimum-uncertainty spin coherent state with components

\[
\langle j,m|j,n(\theta,\phi)\rangle=
\sqrt{\binom{2j}{j-m}}\cos(\theta/2)^{j+m}
\sin(\theta/2)^{j-m}e^{i(j-m)\phi},
\]

then project the four-spin product to the invariant space and normalize. This convention gives $\langle\mathbf J\rangle=\hbar j n$. The projected construction is the established coherent-intertwiner calibration. [Livine–Speziale, §3 and Eq. (14)](https://arxiv.org/pdf/0705.0674).

Our implementation evaluates it **exactly in a finite recoupling basis**, rather than approximating a group integral:

\[
|I_k\rangle=\frac1{\sqrt{2k+1}}\sum_{m=-k}^k(-1)^{k-m}
|(jj)km\rangle_{12}|(jj)k,-m\rangle_{34},
\quad
c_k=\langle I_k|\bigotimes_i|j,n_i\rangle.
\]

The Clebsch–Gordan coefficients are exact symbolic numbers converted to floating-point; the complete invariant basis is explicitly built and orthonormality checked. $Q_{12}$ is diagonal with eigenvalues ħ²([k(k+1)-2j(j+1)]/2). A literal permutation of tensor legs constructs the (13|24) basis and hence $Q_{13}$, without fitting any classical geometric value.

For Ψ=c/‖c‖, numerical horizontal derivatives give

\[
\Omega_{d\varphi}=2\hbar\operatorname{Im}
\langle\partial_d\Psi_\perp|\partial_\varphi\Psi_\perp\rangle.
\]

Two finite-difference steps $2\times10^{-5}$ and $10^{-5}$ test derivative error. At the independently specified shape $d=1.17,\varphi=0.91$, the classical targets are $n_1\cdot n_2=-0.31555$, $n_1\cdot n_3=0.06148161$, and $V/(\kappa\hbar j)^{3/2}=0.36745355$.

| $j$ | $\vert \langle Q_{12}\rangle/j^2-n_1\cdot n_2\vert $ | $\operatorname{sd}(Q_{12})/j^2$ | Ωdφ/j | $\langle V\rangle/j^{3/2}$ |
|---:|---:|---:|---:|---:|
| 1/2 | 0.519160 | 1.993158 | 1.615071 | 0.877383 |
| 1 | 0.311337 | 1.092831 | 1.494812 | 0.504338 |
| 2 | 0.164578 | 0.612085 | 1.263559 | 0.436028 |
| 4 | 0.080982 | 0.380060 | 1.109317 | 0.397939 |
| 8 | 0.040333 | 0.252431 | 1.050066 | 0.382003 |

**[N]** The Berry matrix has rank two at each tested point. The largest difference between the two derivative-step results is $8.1\times10^{-7}$ in Ω, much smaller than the finite-spin deviation. The scaled triple expectation approaches the classical −0.60759951, reaching −0.66779845 at $j=8$. These data support the expected trend, not a uniform convergence theorem. Even at $j=8$, fluctuations remain substantial; σ(Q12)/|⟨Q12⟩| is about 0.71. Dividing by $j^2$ measures the natural classical scale, not relative precision for a nearly zero observable. $Q_{13}$ errors are not monotone throughout the sweep.

The expected orders can be understood by expanding the group-projector norm. For $g=\exp(i x\cdot\sigma/2)$,

\[
\log\prod_i\langle j,n_i|g|j,n_i\rangle
=ij\sum_i n_i\cdot x-\frac j4\sum_i
\bigl(|x|^2-(n_i\cdot x)^2\bigr)+O(j|x|^3).
\]

Closure cancels the linear term. For noncollinear normals the quadratic form is positive definite, giving a width $j^{-1/2}$ and norm scaling $j^{-3/2}$. Insertions of rescaled smooth observables then have classical leading symbols and $O(j^{-1})$ expectation corrections, with natural-scale fluctuations $O(j^{-1/2})$; the Berry form has leading term $j\Omega_0$. Making these orders uniform requires staying away from singular configurations and controlling the stationary-phase remainders, including the two central SU(2) saddles. The finite sweep does not supply such uniform bounds or cover zero-volume shapes.

The full ray space is $\mathbb{CP}^{2j}$, of real dimension (4j). Its coherent shape surface has real dimension two. They coincide locally only in the smallest $j=1/2$ case. A generic higher-spin state contains additional fluctuations and correlations that a single classical tetrahedron does not specify.

### Exchange shape evolution and TDVP

Take $H=(Q_{12}+0.7Q_{13})/j$, with ħ=1. The division by $j$ keeps the leading classical precession timescale comparable across spins. Its classical expectation is $j f(d,\varphi)$, where

\[
f=d^2/2-1+0.7\left[(1-d^2/4)\cos\varphi-d^2/4\right].
\]

Using Ω=j $dd\wedge d\varphi$ gives

\[
\dot d=-0.7(1-d^2/4)\sin\varphi,\qquad
\dot\varphi=-d+0.35d(1+\cos\varphi).
\]

The code independently compares exact matrix-exponential Schrödinger trajectories with this classical ODE for $0\le t\le0.3$. Maximum $Q_{12}/j^2$ discrepancy decreases from 0.834 at $j=1/2$ to 0.0514 at $j=8$, with exact energy drift below $2\times10^{-15}$. It also computes the finite-spin TDVP velocity using the actual Berry form and expectation gradient. At $j=8$ that velocity is ((-0.37464,-0.52438)), versus the classical ((-0.36352,-0.50917)).

The relative normal residual of Schrödinger velocity outside the coherent tangent space is 0.220 at $j=8$. It is exactly negligible for $j=1/2$, whose coherent manifold spans the full ray space, but nonzero at larger spins. Therefore the coherent family is a variational approximation, not an exactly autonomous submanifold. No Einstein equation or gravitational stability functional was inserted.

## C5. Actual quantum gluing, and what it fails to glue

Take two normalized four-valent intertwiners (A,B), each with a distinguished leg carrying the same irreducible $V_j$, and contract these two legs using

\[
\langle S_j|=\frac1{\sqrt{d_j}}\sum_{m=-j}^j(-1)^{j-m}
\langle j,m|\otimes\langle j,-m|,\qquad d_j=2j+1.
\]

The result is a genuine six-leg boundary tensor. Both nodes satisfy closure exactly and the pairing is invariant under a common frame rotation. This fixed pairing specifies how representation indices are compared; it supplies no variable holonomy. With independent node frames, a transporter would have to transform with both frames. Choosing its identity representative is a calibration, not a derivation of transport.

**[P] Flat-edge-spectrum certificate.** Each selected leg of an invariant normalized node has density $I_{d_j}/d_j$, by Schur's lemma. Therefore

\[
|A\rangle=d_j^{-1/2}\sum_m|a_m\rangle|m\rangle,
\quad |B\rangle=d_j^{-1/2}\sum_m|b_m\rangle|m\rangle,
\]

where the $a_m,b_m$ are orthonormal. Their contraction has squared norm $d_j^{-2}$, and after normalization has exactly $d_j$ equal Schmidt weights $1/d_j$ across the two sets of three boundary legs. Its boundary entropy is ℓn $d_j$, independently of either node shape. This is the known magnetic-index contribution, not physical intertwiner entanglement. For a product of the node intertwiner states, intertwiner entanglement is zero. [Livine, *Intertwiner Entanglement on Spin Networks*](https://arxiv.org/pdf/1709.08511).

**[P] Symplectic retention.** The same argument applied to transition matrices gives

\[
\operatorname{Tr}_{\rm other\ legs}|A'\rangle\langle A|
=\frac{\langle A|A'\rangle}{d_j}I_{d_j}.
\]

If (L) denotes the linear contraction map on the two intertwiner spaces, then $L^\dagger L=I/d_j^2$. Thus $d_jL$ is a linear isometry. Its projectivization preserves the full Fubini–Study metric and symplectic form on that encoded space. Restricted to a product of two coherent shape surfaces, the pullback is ΩA+ΩB, with no mixed blocks. The flat edge spectrum therefore discards physical information that the boundary tensor and its Berry data retain.

**[N]** We implemented both tensors and the contraction for $j=1/2,1,2$, with shapes $(d,\varphi)=(1.1,0.8)$ and ((1.7,0.3)). The normalized-map isometry error is below $2.5\times10^{-15}$; all nonzero Schmidt weights equal $1/d_j$ within $10^{-15}$; local $Q_{12}$ expectation is unchanged by contraction. The induced four-dimensional shape Berry matrix has rank four, and differs from the direct sum of independently computed node Berry forms by less than $1.8\times10^{-11}$. This is symplectic information transport through an invariant encoding, not a gravitational connection or causal propagation experiment.

### Intrinsic face-mismatch control

The corresponding classical area-normal configurations have **all four face areas equal to one** at each node. Their shared-face edge triples, in the same area units, are

\[
(1.17252313,1.87389504,1.75123305),\qquad
(0.59448173,3.36818708,3.39192208).
\]

Even after sorting to remove label permutations, their Euclidean discrepancy is 2.29195949. Their areas match but the triangles are noncongruent. Both tetrahedra are nondegenerate, with volumes 0.34972734 and 0.17601241. Explicit reconstructed vertices independently verify all areas. At fixed spin, the quantum face Casimir areas likewise match exactly; the normals are the classical target labels, with finite-spin errors quantified separately.

Consequently representation matching, invariant tensor contraction and the entire interface Schmidt spectrum do not enforce a Regge metric. Local shape correlators and oriented data can distinguish the nodes, while a single shared area/entropy cannot. Agreement of complete overlapping physical operations would be a much stronger requirement than this experiment tests. The implemented shape-matched positive control changes the first chart angle from 0.8 to −0.8: its oriented triple reverses sign while the three shared-face edge lengths agree exactly. Its independently reconstructed face areas and volume also agree; no intrinsic compatibility obstruction occurs there.

The established twisted-geometry construction includes areas, relative normals and an additional twist/extrinsic variable; additional shape matching is needed for a consistent intrinsic Regge metric. [Freidel–Speziale](https://arxiv.org/abs/1001.2748), [Dittrich–Ryan](https://arxiv.org/pdf/0807.2806). Entanglement correlated across intertwiner degrees can impose stronger conditions: Bell-network work obtains vector geometries, which must still be distinguished from general full shape matching. That existing programme is a direct predecessor, not a novelty of WP12. [Baytaş–Bianchi–Yokomizo](https://arxiv.org/pdf/1805.05856); the later [dipole analysis](https://arxiv.org/abs/2408.16878) is identified at abstract level in this audit.

## C6. What extending the phase space would require

**[L]** Starting with two nonzero spinors per edge with their canonical brackets, imposing equal norms and reducing by the corresponding U(1) gives a six-dimensional cotangent-bundle description, with appropriate zero-section/global identifications. It retains an area and a conjugate twist as well as normal directions. This is a precise mathematical calibration. [Freidel–Speziale, Propositions 1–2](https://arxiv.org/pdf/1006.0199).

Our model does not start with those spinor phases or a dynamical edge norm: fixed $j$ has already discarded this area/twist pair. Appending $T^*SU(2)$ variables would change the microscopic model. To justify them physically one needs allowed coherent transitions between representation sectors, calibrated frame transport and an interaction sensitive to the missing phases. Gauge-invariant exchange among fixed intertwiners supplies none of these automatically. Nontrivial internal Gauss constraints also do not supply local normal/tangential spacetime deformation constraints.

## C7. Decision gates and reproduction

Stages 1–2 are constructed as finite quantum models with genuine shape observables, a controlled representation-theoretic limit, measured finite-spin errors and exchange dynamics. Stage 3 is constructed as a two-node invariant quantum contraction with a decisive shape-mismatch control and exact symplectic retention; an extended gravitational network with independent holonomy/extrinsic variables is not constructed. The scale and spatial interpretation remain additional hypotheses. These limits keep Gate 3 conditional and Gate 4 subject to the independent resource-theory audit in WP12D.

Run `python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/spin_geometry.py`, then `python -X utf8 research-history/working-papers/wp12-entanglement-equilibrium/code/coherent_intertwiners.py`. The second script defaults to twice-spins `1 2 4 8 16`; use `--twice-spins 1 2 4` for a shorter diagnostic. The default uses NumPy, SciPy and SymPy and also regenerates the gluing data. All classical shape targets are specified before quantum projection, and no spectral reconstruction is claimed from those supplied targets.
