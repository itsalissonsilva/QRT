# WP16I — Substrate-independent realizations

## Two primary realizations, two different conclusions

The new physical tests use two small realizations. They are chosen to isolate the bridge under investigation, rather than to propose a fundamental ontology.

1. A controlled quantum communication interface with a matter reservoir gives variable genuine spectral triangle area and independent finite-temperature entropy compensation. Its geometric-control entropy fails the area certificate.
2. An ordered collection of physical interface patches gives actual independent microstate counts and a controlled statistical entropy–area asymptotic. It does not give the same local matter compensation or a connected gravitational geometry.

The existing WP15 spin model, the singlet-count benchmark and the replica examples remain diagnostic comparisons. They are not additional primary realizations or larger replacement simulations.

## I1. Common controller–matter hub

### Physical structure and operational geometry

Three terminals communicate through a hub. The i-th arm has a physical controller qubit C_i. A fixed controller-conditioned Stinespring interaction gives a heralded erasure channel after the controller is discarded; at controller excitation probability p_i its transmission probability is
\[
\epsilon_i=1-\frac{p_i}{2}.
\]
The two controller programs therefore have distinct observable transmission behavior, without changing the attempt-use unit. B verifies the instrument on a tomographically complete set of signal states, including coherent controllers before tracing. The reported channel is the marginal channel; accessing controller/environment side information would define another operational resource.

Reliable, asymptotically vanishing-error service has cost
\[
r_i=\epsilon_i^{-1},\qquad R=\sum_i r_i.
\]
For shared labels on terminals S of size at least two, the relevant service prices are
\[
p(S)=\frac{\sum_{i\in S}r_i}{R},\quad
p(\{1,2,3\})=1,\quad p(\{i\})=0.
\]
B constructs a compatible genuine ordinary tensor-spectral functional whose shared-label values are \(F(\Delta_S(q))=q^{p(S)}\). It does not claim that a free-postselection tensor preorder itself remembers the channel probabilities. The physical reliable-service model selects the compatible functional and fixes scale; the genuine ordinary spectral sector supplies its full algebraic completion.

With the same fixed physical calibration, the triangle lengths are
\[
\ell_{ij}=r_i+r_j,\qquad
A_{\rm spec}=\sqrt{Rr_1r_2r_3}. \tag{I1}
\]
Every triangle inequality is strict for positive r. The equality \(V_1=\frac12\text{perimeter}=R\) makes the shared-label exponents match the Euclidean first intrinsic-volume ratios for all subsets of these three terminals.

At p=(0,0,0), the sides are (2,2,2) and area is √3. At p=(1,0,0), the sides are (3,3,2) and area is √8. Both shape ratios and area change. This is a physical capability change, not a relabeling, a common change of units, a tariff chosen after the experiment, or a unitary frame transformation.

The triangle is a two-dimensional operational interface. No three-dimensional volume is reconstructed. In particular, fixed R means fixed perimeter 2R, not fixed gravitational volume.

### Independent statistical structure

Use three controller energy gaps
\[
E=(0.6,1.1,1.7),\qquad \beta=0.8,
\]
and three matching matter partner qubits. An additional matter spectator gives dimensions \(\dim\mathcal H_G=8\) and \(\dim\mathcal H_M=16\), so equality of subsystem dimensions is unnecessary. At the product Gibbs reference of the bare additive Hamiltonian H_0,
\[
K_G+K_M=\beta H_0+cI.
\]
Thus the sum of marginal entropy derivatives vanishes on the full space of normalized variations preserving the independently specified mean energy. The independently conserved pair charges
\[
Q_i=n_{C_i}+n_{M_i},\qquad Q_4=n_{\rm spectator}
\]
provide a more local physical constraint family. The spectator gap is 0.9. Resonant exchange within each pair commutes with all four Q_i and with H_0. It gives actual controller–matter interaction and a stationary product reference.

That reference is a Gibbs state for H_0 and a stationary generalized equilibrium for the exchange generator. It is explicitly not asserted to be a Gibbs state for H_0 plus the exchange interaction. E also computes a true interacting-Gibbs control, including detuning, where the unconstrained correlation/mean-force residual survives.

The controller probabilities are genuine physical state variables in both descriptions: they determine the actual channel instrument and the actual reduced entropy. The controller and matter state counts are fixed independently of the triangle area. No area-dependent degeneracy or gravitational coefficient is inserted.

### Full tangent test and nontrivial responses

E/F tests the full Hermitian tangent space after the stated independent constraints. The compressed marginal-entropy sum lies in the budget span to numerical precision (reported Frobenius residual about \(2.0\times10^{-12}\)). This is supported by the analytic Gibbs identity above, not inferred from the numerical residual alone.

The area differential is computed from (I1), including its dependence on all controller probabilities. At the reference, and retaining the independently measured perimeter, the best scalar proportionality leaves a relative quotient residual of about 9.59%. A diagnostic least-squares coefficient is not promoted to an entropy density.

Two exact positive paths that preserve the designated pair charges, the interacting energy expectation and the perimeter have:

| Path | dS_G | dA_spec | Result |
|---|---:|---:|---|
| 1 | −1.564726 | −0.1060820 | Nonzero area and geometric entropy response |
| 2 | −0.9110054 | −0.05300024 | A different dS_G/dA_spec ratio |

In each case dS_M=−dS_G at the reference. These values are generated by the code, with the path normalization specified there; rescaling a path rescales both entries and leaves its ratio unchanged.

The failure is decisive for this candidate entropy and this physical tangent domain. The two paths are a readable witness; the full operator/differential quotient test guards against accidental agreement on one selected path. The changing controller entropy is not independently established to be spatial boundary entropy, so the result is not a universal no-go theorem for gravitational entropy.

### Locality obtained and locality missing

Every union of complete controller–matter pairs inherits zero pair-charge flux and the corresponding local compensation at the product reference. The same conserved charges are chosen before choosing regions. This avoids designing a separate entropy-canceling constraint for each region.

This finite pair structure has no claim to arbitrary overlapping causal diamonds, Lorentz symmetry or continuum local vacuum entanglement. Adding a geometry-dependent regional partition would require the corresponding extension-map derivative. G records the exact complement/correlation terms that would have to be controlled.

**Score:** a qualified **S2** common resource-statistical model, with nontrivial coupled responses and finite local conservation. It fails S3 for its controller entropy, and has neither the independent volume nor the local vacuum needed for S4/S5.

## I2. Ordered physical interface patches

### Physical count and independent geometry

Each patch is one of the two fixed programs just described, with measured intrinsic area
\[
a_0=\sqrt3,\qquad a_1=\sqrt8.
\]
Their accessible internal register dimensions are independently specified as d_0=1 and d_1=2. Transport is insensitive to the internal register state. Ordered physical ports and a movable end marker make both the order and number N physical; permutations are not identified.

The boundary subsystem is
\[
\mathcal H_\partial=
\bigoplus_{N\ge0}\bigoplus_{\alpha_1,\ldots,\alpha_N}
\bigotimes_{i=1}^N\mathbb C^{d_{\alpha_i}},
\qquad
\widehat A|_{\boldsymbol\alpha}=\sum_i a_{\alpha_i}.
\]
The area is the ordinary additive measure of the intrinsic disjoint union of patches, using recorded species and their conditional spectral geometries. This is B's branch-area prescription, not the geometry of a pooled unrecorded controller channel. It is not the value of one nonlinear area function on a global tensor product spectrum. A word does not specify a connected gluing or an enclosing three-volume.

The actual counting measure is
\[
\Omega=\sum_{N\ge0}\left(\sum_\alpha d_\alpha\delta_{a_\alpha}\right)^{*N}.
\]
Both the set of states and the trace are explicit. The physical constants a and d are specified first; η is the output of
\[
e^{-\eta\sqrt3}+2e^{-\eta\sqrt8}=1,
\qquad \eta=0.4579677846\ldots.
\]

This demonstrates one noncircular conditional route to statistical area scaling: independent positive geometric increments, physical distinguishability, variable number and additive counts imply an exponential growth rate. It also shows exactly why the rate need not be universal.

### Actual entropy and its derivative

The areas are nonarithmetic. A fixed nonnegative smooth shell-resolution function ψ defines
\[
\rho_x=\frac{\psi(\widehat A-x)}
{\operatorname{Tr}\psi(\widehat A-x)}.
\]
Each such state has finite support. D proves, for ψ and ψ log ψ in the specified compactly supported C¹ class,
\[
S(\rho_x)=\eta x+c+o(1),\quad
\frac{dS}{dx}\to\eta,\quad
\bar A(x)=\operatorname{Tr}(\rho_x\widehat A)=x+c_A+o(1),\quad
\frac{d\bar A}{dx}\to1.
\]
Consequently \(dS/d\bar A\to\eta\). This proves an actual entropy derivative, rather than merely differentiating a staircase count or renaming log of a smoothed count as von Neumann entropy.

At x=320 the computed \(dS/d\bar A\) is about 0.45811838, compared with the limiting coefficient 0.45796778. This finite error illustrates convergence; it is not a proved uniform convergence rate.

### Exact scope of this success

The varying physical parameter is the center of a specified shell preparation. The microscopic spectrum, register multiplicities, port ordering and resolution are fixed. The result does not establish \(dS=\eta dA\) on every state variation in this Hilbert space. Variations of sector probabilities or conditional register states can change entropy at fixed mean area and violate such a broader assertion.

Changing the microscopic species data changes η. Changing statistics or gauge constraints changes the count. No common gravitational matter reservoir, connected region, volume or physical vacuum has been supplied.

**Score:** a qualified **S3 statistical area-law realization on its declared asymptotic shell family**. This is not full-domain S3 in the stronger modular-gradient sense and does not imply S4/S5. Its S3 result is kept separate from the first model's compensation.

## I3. What alternative substrates contribute

| Substrate | Useful independently defined structure | Main remaining audit |
|---|---|---|
| Spin networks/intertwiners | Gauge-invariant state spaces, representation constraints, shape operators and concrete gluing | A supplied Casimir area is not genuine resource reconstruction; edge dimensions and invariant multiplicities differ |
| Group field theory | Variable occupations, statistical ensembles, interacting kernels and candidate gluing amplitudes | Trace class, chemical-potential endpoints, physical region, bulk-volume versus boundary-area distinction, and whether the gravitational kernel was input |
| Tensor networks/quantum codes | Explicit extension maps, conditional boundary states and central entropy operators | Actual physical interfaces versus auxiliary bond factors; independent spectral area, actual state weights and a physical equilibrium mechanism |
| General operational interfaces | Direct capability measurements, genuine compatible spectra, transparent count/geometry independence | Connected spatial geometry, physical regional algebra, universal density and continuum dynamics |

None fixes the ontology of QRT. Each can realize or test part of an operational/statistical structure.

The WP15 spin model remains valuable evidence for internal geometric dynamics and finite statistical compensation, but fixed face areas fail its first proposed entropy–area test. Enlarging its spin labels before identifying a physical boundary measure would not resolve that conceptual gap.

The WP15 group-field benchmark has a strict bosonic trace-class condition: for finite independent modes at positive inverse temperature, the chemical potential must be strictly below the smallest one-particle weight; equality diverges. Infinite families require a convergent log partition sum as well. A bulk volume ensemble does not become a boundary area count by changing its name.

A tensor bond of dimension D bounds its entropy by log D, with equality only for the relevant maximally mixed reduced state. A network cut can organize a counting proof, but its cut size is not independently reconstructed spectral area. The physically meaningful question is whether the same protocol, trace, state and region produce both quantities.

## I4. Practical next mathematical target

The most informative continuation is a connected physical interface with:

* independently measured genuine spectral geometry and shape-matched gluing;
* a physically derived boundary algebra, trace and constrained count;
* an exchange reference fixed by actual conservation or detailed balance;
* a rich joint tangent domain on which the complete entropy gradient passes F;
* local compatibility and derivative bounds strong enough for J.

This target is narrower and more falsifiable than adding microscopic complexity. In particular, the fiber test A2 can reject insufficient spectral data before expensive counting, and the quotient test F can reject a count-inspired area interpretation before attempting a continuum gravity limit.
