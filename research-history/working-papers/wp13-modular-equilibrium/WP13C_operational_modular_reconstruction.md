# WP13C — Operational reconstruction of relative and physical modular data

28 November 2026. **Result:** coherent, physically implementable Kraus probes reconstruct one fixed finite-dimensional relative modular operator. A finite copy-moment protocol needs no prior eigenbasis calibration. In a known standard bimodule, partial supertraces then recover the physical modular flows of both states and their Connes cocycle. Gauge restrictions reduce the reconstructible algebra, central probabilities require separate attention, and the protocol becomes ill-conditioned near nonfaithfulness. None of this reconstructs unspecified regional algebra embeddings or a continuum modular inclusion.

Status labels are those of B. The [executable](code/spectral_modular_tomography.py) passes 126 checks and writes [full data](data/spectral_modular_results.json) and [validation](data/spectral_validation.json). These are simulated measurement records, not laboratory observations. The elementary factorization and tomography arguments below are proved here; historical novelty is not asserted. Generalized operator-probe quasi-entropies already occur in [Petz's original work, §1](https://math.bme.hu/~petz/pdf/32quasi.pdf), and cyclic-copy measurements have established precedents.

## C1. Exact correspondence and its limited range of meanings

Let A=M_d with the ordinary trace and known Hilbert–Schmidt standard representation. For faithful normalized densities ρ,σ,

\[
\Delta_{\sigma|\rho}X=\sigma X\rho^{-1},\qquad
\langle X,Y\rangle=\operatorname{Tr}X^\dagger Y.
\]

Left and right multiplication commute and are positive. If ρe_j=r_je_j and σf_i=s_if_i, then |f_i><e_j| is an orthonormal eigenbasis of Δ with eigenvalues s_i/r_j. Consequently, for every real α in the faithful finite setting,

\[
Q_\alpha^{\rm P}(\rho\|\sigma)=\operatorname{Tr}\rho^\alpha\sigma^{1-\alpha}
=\langle\rho^{1/2},\Delta^{1-\alpha}\rho^{1/2}\rangle
=\sum_{ij}r_j|\langle f_i,e_j\rangle|^2(s_i/r_j)^{1-\alpha}.
\]

Thus the scalar measure has masses r_j|<f_i,e_j>|² at s_i/r_j, with coincident atoms combined. In finite dimension its complete moment family determines this finite measure. It is generally not the operator's spectral measure on all vectors.

For a square unitary process of total input/output dimension d, choose input subset I of dimension d_I and output subset J of dimension e_J. Let J_ch be the normalized Choi reduction on the full reference and outputs J, τ=Tr_(R_I)J_ch, and σ_er=I_(R_I)/d_I⊗τ, with factors ordered consistently. Unitarity implies

\[
J_{\rm ch}=(e_J/d)\Pi,\qquad
\operatorname{Tr}J_{\rm ch}^\alpha\sigma_{\rm er}^{1-\alpha}
=(d_Ie_J/d)^{\alpha-1}\operatorname{Tr}\tau^{2-\alpha}.
\]

The second identity follows directly by using flatness and tracing over R_I. Hence

\[
\overline D_\alpha=\log(d_Ie_J/d)+S_{2-\alpha}(\tau).
\]

All logarithms here are natural; tensor prices in B use log base two. The Schmidt cut is (R_(I-complement),K_J)|(R_I,K_(J-complement)). For nonfaithful Choi states, zero powers mean support projectors, inverses mean inverses on supports, and supp J_ch⊆supp σ_er. The algebraic identity extends to real powers with these conventions. For negative α it is an algebraic continuation, not an asserted operational Rényi divergence with data processing. For ordinary Petz divergence the data-processing range is 0≤α≤2; α=1 is the continuous relative-entropy limit. The conditional-entropy antecedent is [Tomamichel–Berta–Hayashi, Theorem 3, equation (42)](https://arxiv.org/html/1311.3887).

The parameter β=2−α belongs to the complete bipartite [Jensen–Vrana family](https://arxiv.org/html/1807.05130) precisely for 1≤α≤2. At α=2, Tr τ^0 is a genuine flattening-rank spectral point. At α=1 the Q-value is normalized to one and the divergence limit retains the entropy derivative. For 0≤α<1 the corresponding Schmidt moments have order above one and are not that LOCC spectral family.

Petz quantities are not the [Perry–Vrana–Werner relative-submajorization spectrum, Theorem 4.4](https://arxiv.org/html/2004.10587). That theorem gives sandwiched Q_α for α≥1, together with the trace-of-second-state point. Petz Q fails the required first-argument order monotonicity in general. The WP9 correspondence joins a particular operational Petz family to genuine preparation spectral points; it identifies neither every Strassen point nor the whole dichotomy spectrum with modular moments.

**N controls.** Independent two-party unitary arrays with local dimensions (2,2) and (2,3) verify the flatness and moment formula at seven α values, including support endpoints. For a nonflat replacer channel J_ch=I/2⊗diag(0.8,0.2), erasure leaves J_ch unchanged, so Q_2=1; the square-unitary substitution would incorrectly give 4. General channels require their actual pair. The WP9 verbal output-set monotonicity slip is not inherited: adding accessible output cannot decrease influence in the applicable data-processing range.

## C2. Scalar measures cannot identify labelled modular transformations

The WP10 counterexample compares commuting pairs

\[
r_A=(1/2,1/2),\ s_A=(1/4,3/4),\qquad
r_B=(1/4,1/4,1/2),\ s_B=(1/8,1/8,3/4).
\]

Both scalar measures are (δ_(1/2)+δ_(3/2))/2; their full relative modular spectra differ. A still simpler same-dimension example is any equal pair ρ=σ: every Q_α=1 and the scalar measure is δ_1, while Δ_(ρ|ρ) has all eigenvalue ratios of ρ. The qubit states I/2 and diag(0.2,0.8) therefore give different physical modular operators with identical scalar measures.

The executable also fixes the denominator ρ=diag(0.65,0.35), and compares

\[
\sigma_1=\begin{pmatrix}.5&.2\\.2&.5\end{pmatrix},\quad
\sigma_2=U\sigma_1U^\dagger,\quad U=\operatorname{diag}(1,i).
\]

Since U commutes with ρ, their complete scalar Petz families agree. Their operators differ by Frobenius norm 1.29800642 in the **fixed labelled** observable representation; coherent probes distinguish them. They are abstractly unitarily equivalent, which is precisely why the observable frame must be specified when discussing a physical flow. Real-only probes would miss imaginary off-diagonal entries; populations alone miss more.

## C3. Physically accessible probes of one unchanged operator

**A: access model.** Repeated preparations of the same two states ρ and σ are available. The laboratory knows its finite algebra and a labelled Hilbert–Schmidt basis. It can implement the specified finite set of contractions and neutral binary instrument flags. A calibrated denominator measurement, or controlled permutations of independent copies, is available. These controls are physical inputs and are not implied by abstract spectral existence.

Let V be any known matrix with ||V||_HS=1. Then ||V||_op≤1, so

\[
K_V=V^\dagger,\qquad K_{V,f}=(I-VV^\dagger)^{1/2}
\]

are the two Kraus operators of an actual instrument. On a fresh copy of σ the unnormalized successful preparation is

\[
\tau_V=V^\dagger\sigma V,\qquad p_V=\operatorname{Tr}\tau_V.
\]

The failure probability is retained; conditioning and discarding p_V would change the measured quadratic form. If ρ has been independently calibrated, measure ρ^−1 on the successful output and assign zero to failure. Its expectation is

\[
\boxed{q(V)=\operatorname{Tr}(V^\dagger\sigma V\rho^{-1})
=\langle V,\Delta_{\sigma|\rho}V\rangle.}\tag{C.1}
\]

These are Kraus-encoded Hilbert–Schmidt probes: no claim is made that an arbitrary operator is itself a density matrix. The actual prepared state is τ_V/p_V. Every probe in (C.1) refers to the **same** ρ,σ and Δ. Computing the relative operator of (τ_V/p_V,ρ) instead would be a different experiment and is not the reconstruction protocol.

For an orthonormal operator basis E_1,…,E_n, use n² probes

\[
E_a,\quad (E_a+E_b)/\sqrt2,\quad(E_a+iE_b)/\sqrt2\quad(a<b).
\]

Write q_a,q_ab^+,q_ab^i for their moments. The matrix M_ab=<E_a,ΔE_b> is

\[
M_{aa}=q_a,\quad
\operatorname{Re}M_{ab}=q_{ab}^+-(q_a+q_b)/2,\quad
\operatorname{Im}M_{ab}=(q_a+q_b)/2-q_{ab}^i.
\tag{C.2}
\]

**P C.1.** These admissible instruments identify the full fixed relative modular operator on the accessible operator space. Formula (C.1) proves accessibility and (C.2) proves informational completeness. Exact expectations identify it exactly; finite sampling yields an estimate with the error bounds below. A finite number of setting types does not mean infinite precision from finitely many trials. ∎

Generalized Petz quasi-entropies already allow operator-labelled probe vectors. The added content here is the explicit unchanged-target instrument, charge audit, finite copy implementation and reconstruction of the physical standard-form data; polarization alone is not presented as new mathematics.

## C4. A finite copy protocol without prior eigenvectors

For faithful d-dimensional ρ, measure t_k=Trρ^k, k=2,…,d; t_1=1 is known. Newton identities give the elementary coefficients

\[
e_0=1,\quad
e_j=\frac1j\sum_{k=1}^j(-1)^{k-1}e_{j-k}t_k.
\]

Cayley–Hamilton, multiplied by ρ^−1, yields the exact finite polynomial

\[
\boxed{\rho^{-1}=\sum_{k=0}^{d-1}a_k\rho^k,\qquad
a_k=(-1)^k\frac{e_{d-1-k}}{e_d},\quad e_d=\det\rho>0.}\tag{C.3}
\]

Let C_(k+1) be the cyclic register permutation, so

\[
\operatorname{Tr}[C_{k+1}(\tau_V\otimes\rho^{\otimes k})]
=\operatorname{Tr}(\tau_V\rho^k)=:M_{V,k}.
\]

A neutral-control Hadamard experiment measures the real part of this trace. Conditional on filter success, use τ_V/p_V and k untouched ρ copies; multiply operationally by the success flag, assigning zero on failure. The per-trial outcome is in [−1,1]. For k=0 only the success frequency is required. Controlled cycles on ρ copies also measure t_k. This uses the established [controlled-SWAP/shift construction of Ekert et al., equations (1–4)](https://arxiv.org/html/quant-ph/0203016).

Now q(V)=Σ_(k=0)^(d−1)a_kM_(V,k). Combining (C.2–C.3) proves:

**P C.2 — finite fixed-pair copy reconstruction.** At most (d−1)+dn² scalar setting types, using at most d state copies in any one trial, identify Δ on an n-dimensional accessible operator space. No prior eigenvectors, inverse-state preparation, antiunitary transposition, or measurement of an unknown Δ is assumed. Faithfulness, the labelled controls and the independently reproducible pair are required. ∎

The tensor product here is between independently controllable registers. In a fermionic realization, the controlled register permutation must include the appropriate parity bookkeeping; it must not be silently replaced by an uncorrected mode-swap circuit. Logical register permutations preserving total charge realize the stated operation. A hardware restriction forbidding those coherent controls invalidates this access hypothesis.

For comparison, the Neumann inverse polynomial Σ_(j=0)^N(I−ρ)^j has tail at most (1−m)^(N+1)/m when ρ≥mI, but its expansion in powers of ρ has coefficient sum 2^(N+1)−1. The code records this poor alternative rather than hiding it. The finite characteristic-polynomial construction avoids an unbounded degree, but can still amplify measurement noise substantially.

## C5. Gauge constraints and what physical modular data follow

For a finite gauge-invariant algebra

\[
A=\bigoplus_q M_{d_q},\quad
\rho=\bigoplus_qp_q\widehat\rho_q,\quad
\sigma=\bigoplus_qs_q\widehat\sigma_q,
\]

use the direct-sum trace, faithful p_q,s_q>0 and faithful conditional blocks. Its Hilbert–Schmidt dimension is n=Σ_qd_q², not the square of the extended-Hilbert dimension. Choose every V in A. Then K_V and its failure completion commute with the charge, and the instrument is implementable by a charge-preserving Stinespring unitary with a neutral flag. A coherent sum of two allowed contractions is implemented as that contraction, not as a classical mixture of two instruments. Sector-restricted flags and known phases are genuine control requirements.

In this representation,

\[
\Delta_q=\frac{s_q}{p_q}L_{\widehat\sigma_q}R_{\widehat\rho_q^{-1}}.
\]

Missing cross-charge Hilbert–Schmidt directions are not silently inferred. For two occupation modes with strict U(1)-invariant observables the physical algebra is M_1⊕M_2⊕M_1; full M_4 reconstruction would require an additional charge reference or a different physical observable algebra.

**P C.3 — one relative operator determines physical flows in a known standard bimodule.** In row-vectorized matrix units,

\[
M_{(i,j),(k,l)}=\sigma_{ik}(\rho^{-1})_{lj}.
\]

For one factor, partial supertraces give

\[
A_{jl}=\sum_iM_{(i,j),(i,l)}=(\rho^{-1})_{lj},\quad
B_{ik}=\sum_jM_{(i,j),(k,j)}=\sigma_{ik}\operatorname{Tr}\rho^{-1}.
\]

Thus ρ=(A^T)^−1 and σ=B/TrB. For a direct-sum block define R_q=(A_q^T)^−1. Then

\[
\widehat\rho_q=R_q/\operatorname{Tr}R_q,\quad
\widehat\sigma_q=B_q/\operatorname{Tr}B_q,\quad
\frac{s_q}{p_q}=\frac1{\operatorname{Tr}R_q}.
\tag{C.4}
\]

These formulas use the known left/right matrix-unit identification, not the unordered eigenvalues of Δ. They determine

\[
\Delta_{\rho|\rho}=L_\rho R_{\rho^{-1}},\quad
\sigma_t^\rho(a)=\rho^{it}a\rho^{-it},\quad
u_t=(D\sigma:D\rho)_t=\sigma^{it}\rho^{-it}.
\]

On block q the cocycle includes (s_q/p_q)^(it), which (C.4) retains. It satisfies u_(s+t)=u_s σ_s^ρ(u_t). Central probabilities cancel from intrinsic physical modular automorphisms; the relative ratios remain in the cocycle. Absolute p_q,s_q are not generally determined by Δ alone. Sector counting restores them when state probabilities or entropy are wanted. The executable changes central weights without changing Δ_(ρ|ρ), while the algebraic entropy changes. ∎

This is an explicit bridge from a reconstructed **operational pair** to the physical modular data of its two actual regional states. It is not an identification of Δ_(σ|ρ) with Δ_(ρ|ρ); they differ substantially in the test. In the standard representation Ω_ρ=ρ^(1/2), JX=X^† and Δ_(ρ|ρ) give the physical modular structure. An externally specified vacuum algebra/state must still be shown to be this operational region and this ρ.

The factorization premise is testable: substitute the recovered blocks and central ratios into M_q X=(s_q/p_q) σhat_q X ρhat_q^−1 and compare with the reconstructed matrix. Positivity of a generic Hilbert–Schmidt operator alone does not imply this left/right product structure. Here the actual fixed-pair instrument proves the premise; with experimental estimates the factorization residual is an additional model-consistency diagnostic.

The relative positions of two regional algebras are additional information. Separate reconstructions in independently rotated laboratory frames do not determine their overlap embeddings, commutants or modular intersections. A common ambient representation and shared calibrated probes are required. No common-standard half-sided inclusion or spacetime symmetry follows from this finite theorem.

## C6. Precision, spectral gaps and finite trials

Suppose each quadratic estimate in (C.2) has absolute error at most ε. Its diagonal errors are at most ε and each real/imaginary off-diagonal error at most 2ε. Therefore

\[
\|\widehat M-M\|_{op}\le\|\widehat M-M\|_F
\le\sqrt{8n^2-7n}\,\varepsilon.\tag{C.5}
\]

In the calibrated-inverse implementation ρ≥mI bounds every trial outcome between 0 and 1/m. Hoeffding and a union bound over n² settings show that N trials per probe give ε accuracy with probability at least 1−ζ if

\[
N\ge\frac{\log(2n^2/\zeta)}{2m^2\varepsilon^2}.
\]

A denominator calibration error ||δρ||≤δ<m contributes at most ||σ||δ/[m(m−δ)] to the operator error. It cannot be ignored because the numerator experiment has small sampling noise.

The partial-supertrace recovery is also quantitatively controlled. On a d_q-dimensional block, an operator error η gives ||δA_q||,||δB_q||≤d_qη. If a_q=λ_min(A_q)>d_qη, then R_q=(A_q^T)^−1 has error at most ε_R=d_qη/[a_q(a_q−d_qη)]. For any positive matrix X of trace t, a perturbation of norm ε with d_qε<t changes its trace-normalized version by at most ε(1+d_q||X/t||)/(t−d_qε). Apply this once to R_q and once to B_q; the ratio 1/TrR_q changes by at most d_qε_R/[TrR_q(TrR_q−d_qε_R)]. These bounds, followed by the logarithm bound below on each faithful conditional density, propagate measured Δ error into physical flows and the cocycle. They explicitly degrade for small central weights/ratios or conditional eigenvalues. They do not supply missing absolute central probabilities.

For the copy-only protocol, let the measured power traces have errors δ_k, δ_1=0. Set b_0=0 and recursively

\[
b_j=\frac1j\sum_{k=1}^j\left[b_{j-k}+|\widehat e_{j-k}|\delta_k\right].
\]

Because |Trρ^k|≤1, induction gives |δe_j|≤b_j. If e_min=hat e_d−b_d>0, then

\[
|\widehat a_k-a_k|\le
\frac{b_{d-1-k}}{e_{\min}}
+\frac{|\widehat e_{d-1-k}|b_d}{e_{\min}|\widehat e_d|}.
\]

Moment errors |δM_(V,k)|≤δ_M therefore give

\[
|\widehat q(V)-q(V)|\le
\|\widehat a\|_1\delta_M+\sum_k|\widehat a_k-a_k|.
\tag{C.6}
\]

For bounded cycle outcomes, N≥2δ^−2 log(2R/ζ) controls R scalar settings simultaneously. These formulas provide finite confidence bounds whenever the determinant is certified away from zero. A positive plug-in determinant alone is not that certificate. Failure to certify it calls for more data or an explicit supported/regularized target; changing the target must be disclosed.

Eigenvalues obey Weyl's error bound. Individual eigenvectors inside degenerate eigenspaces are not identifiable; spectral **cluster projectors** are. For an isolated cluster with separation g and error smaller than g/2, standard perturbation bounds control its projector by order ||δM||/g; the code checks the isolated largest eigenspace. Matrix logs require positivity: if M≥aI and ||δM||<a, then ||log(M+δM)−logM||≤||δM||/(a−||δM||). The density version gives finite-time flow bounds, for example 2|t| ||δlogρ|| ||a_obs|| for conjugation. These resolvent/Duhamel estimates do not imply uniform stability as m→0 or arbitrarily long modular time.

No logarithm of an indefinite raw estimate is used. The lowest-sample linear estimate can be indefinite; positivity projection or regularization would be an additional estimator choice. The exact and high-sample results must not be conflated with that invalid low-sample modular generator.

## C7. Common finite experiment and negative controls

The principal finite region consists of two adjacent modes of the infinite half-filled critical number-conserving chain. With c=1/π and p=1/4−c², in occupation basis 00,01,10,11,

\[
\rho=\begin{pmatrix}
p&0&0&0\\0&1/4+c^2&c&0\\0&c&1/4+c^2&0\\0&0&0&p
\end{pmatrix}.
\]

This follows from the independently specified sine-kernel covariance and Wick's rule. The source state is a supplied critical-chain vacuum reduction, not a discovered relativistic vacuum. Its eigenvalues are approximately (0.03301130,0.14867882,0.14867882,0.66963107), so it is faithful on the declared algebra.

Use U=diag(1,e^(0.61i),e^(−0.23i),1) and

\[
\sigma=.82\,U\rho U^\dagger+.18\,\mathcal E_\phi(\rho),
\]

where E_φ(ρ)=(ρ+Z_φρZ_φ)/2 with Z_φ=diag(1,1,−1,1). This number-preserving random phase twirl removes the 01/10 coherence; it is not averaging over the total U(1) charge, which would leave that coherence invariant. Both branches preserve the charge probabilities. This is an actual admissible random-unitary intervention, not an imposed modular Hamiltonian. Independent charge-allowed projector tomography checks both densities against the reconstruction from Δ.

| Test | Result |
|---|---|
| Physical algebra and operator-space dimension | M1⊕M2⊕M1; n=6 |
| Coherent Kraus settings | 36; charge commutators and instrument completeness verified |
| Exact fixed Δ reconstruction | Frobenius error 6.88×10^−15 |
| ||Δ_(σ|ρ)||_F and ||Δ_(σ|ρ)−Δ_(ρ|ρ)||_F | 18.82587 and 10.37776 |
| Calibrated-inverse simulation: 2,000 / 20,000 / 200,000 trials per setting | Frobenius errors 2.1975 / 0.5389 / 0.1554; last relative error about 0.825% |
| Exact copy-only protocol | 147 scalar setting types, at most four copies per trial; reconstruction passes |
| Inverse-polynomial coefficient sum | 4656.21656 |
| Copy-only simulation: 2 million / 200 million trials per scalar setting | Relative errors 148.7% / 11.90%; a clear conditioning limitation |
| Densities/flows/cocycle from one reconstructed Δ | Conditional blocks and ratios agree to roundoff; cocycle identity verified |
| Gauge-inaccessible coherence | Adding 00/11 coherence changes full M4 modular data, leaves every declared gauge-algebra observation unchanged |
| Same scalar moments, different labelled operator | Fixed-denominator phase pair, operator gap 1.29800642 |

The copy-only trial counts are simulated multinomial draws, not a claim that billions of physical trials were performed. They show that exact finite identifiability does not guarantee an economical experiment. The main calibrated-inverse table conditions on exact denominator calibration; its additional uncertainty is covered analytically, not concealed as zero-cost experimental knowledge.

**Gate 2:** achieved for a faithful finite operational algebra under explicit coherent-control and copy-access hypotheses. This goes beyond one scalar relative measure and yields physical regional modular data in the known representation. Recovering unspecified regional embeddings, a common continuum standard form, modular translations/boosts, or a three-dimensional vacuum remains outside this theorem.
