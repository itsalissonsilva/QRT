# WP16D — Boundary statistical area laws

28 November 2026. **An independently specified additive boundary spectrum and a physical counting rule can imply an area law. They do not determine one another.** This report proves the exact ordered-word theorem, a smoothed first-variation consequence, and explicit changes under particle statistics and gauge projection. D1a is the second primary realization, a disjoint ordered-patch ensemble using B's actual calibrated protocol. The other counting controls are analytic benchmarks, not further primary models. Natural logarithms and dimensionless entropy are used.

## D1. Physical inputs before counting

Let a boundary constituent have type α, independently measured positive area a_α and an actual internal state space of dimension d_α∈N. Additivity means A(α₁,…,α_N)=Σ_i a_{α_i}. It requires a physical boundary decomposition and compatible gluing; it does not follow from tensor composition of resources. In particular, a word of triangle types need not be a shape-matched surface bounding a three-dimensional region.

The following must be supplied separately: the allowed types; whether positions/ports are distinguishable; whether N fluctuates; the trace on physical states; local constraints/interactions; gauge reduction or edge extension; the selected ensemble; and area resolution. The a_α must be reconstructed without using d_α or the desired entropy. B's operationally calibrated triangles offer independent area data. They do not by themselves prove the statistical factorization assumed here.

For genuine ordered slots, a word carries ∏d_{α_i} states. Let ν=Σ_αd_αδ_{a_α} and define the locally finite counting measure

\[
\Omega=\sum_{N\ge0}\nu^{*N},\qquad
Q(s)=\sum_\alpha d_\alpha e^{-sa_\alpha},\qquad
\int e^{-sA}\Omega(dA)=\frac1{1-Q(s)}\quad[Q(s)<1]. \tag{D.1}
\]

Removing the empty word changes this to Q/(1−Q). Neither expression is the partition function for indistinguishable punctures by definition. The variable s is an area-counting Laplace parameter; interpreting it as inverse temperature requires an independently supplied energy–area relation.

Assume a_α≥a_min>0 and Q(s₀)<∞ for some real s₀. These conditions imply finitely many types below any finite area and a finite number of words below any finite bound. A zero-area constituent instead permits infinitely many insertions at the same area. Infinite label families must obey convergence, not merely a formal pole equation.

### D1a. Second realization: independently calibrated disjoint patch species

Use the three-terminal protocol of [WP16B](WP16B_genuine_spectral_area.md) separately on every patch, with the same attempted-qubit-use calibration ξ=1. A type-0 patch has reliable link rates (1,1,1), costs r=(1,1,1), sides (2,2,2), and area a₀=√3. A type-1 patch has rates (1/2,1,1), r=(2,1,1), sides (3,3,2), and area a₁=√8. Each area follows from independently measured conversion data and the valid three-singleton-cut completion before counting. For this subsection only, the type index 0/1 is distinct from the lattice unit a₀ in D2.

Declare an ordered collection of physical ports with a movable end marker N. Port ordering is accessible and permutations are different states. Each occupied port carries one of these two independently specified controller programs and an inert internal register of dimension d₀=1 or d₁=2. Transport acts identically on the internal register states. A fixed pure preparation of the service hardware is used in each sector; accessible hardware/environment excitations are not silently counted as extra boundary states. The counted boundary space and trace are

\[
\mathcal H_\partial=\bigoplus_{N\ge0}\bigoplus_{\alpha_1,\ldots,\alpha_N\in\{0,1\}}
\bigotimes_{i=1}^N\mathbb C^{d_{\alpha_i}},\qquad
\widehat A|_{\boldsymbol\alpha}=\Big(\sum_i a_{\alpha_i}\Big)I,
\quad \tau=\operatorname{Tr}_{\mathcal H_\partial}. \tag{D.1a}
\]

Number and type-changing preparations are allowed; their available physical preparation costs do not define area. This is a specified boundary statistical subsystem, with independently justified distinguishability and integer multiplicities. No equilibrium dynamics is inferred solely from its Hilbert space. Fixed shells have finite rank. Uniform area-window states have entropy log Ω(window), exactly. Smooth shell preparation is specified in D3a.

The geometry is the **intrinsic disjoint union** of these patches, using the accessible recorded-species/conditional-branch prescription of B5. Â measures that branch geometry; the shell state is diagonal in the orthogonal program sectors. We do not pool controller channels across different words and call the inferred pooled-channel area ⟨Â⟩. These nonlinear constructions differ. The branch area is additive by geometric measure, independently of entropy. We do not identify it with one connected surface reconstructed from a single global multipartite spectrum, a three-dimensional enclosing volume, or an emergent local vacuum. Although the two triangles share a base edge of length two, arbitrary words carry no gluing instruction. Its density solves e^{−η√3}+2e^{−η√8}=1, giving η≈0.4579677846 in the fixed area units. This restricted statistical area law is the scope of its model-level success.

## D2. Exact lattice theorem

**Theorem D.1.** Suppose there are finitely many types, a_α=a₀m_α with m_α positive integers, gcd{m_α}=1, and Σd_α>1. Let r∈(0,1) be the unique solution

\[
Q_z(r):=\sum_\alpha d_\alpha r^{m_\alpha}=1,\quad
\eta=-\log r/a_0,\quad \mu_m=\sum_\alpha m_\alpha d_\alpha r^{m_\alpha}.
\]

Then for some θ<1 the exact number Ω_n at area a₀n satisfies

\[
\Omega_n=\frac{r^{-n}}{\mu_m}[1+O(\theta^n)],\qquad
\log\Omega_n=\eta a_0n-\log\mu_m+O(\theta^n),
\quad\frac{\log\Omega_{n+1}-\log\Omega_n}{a_0}=\eta+O(\theta^n). \tag{D.2}
\]

*Proof.* The generating function is (1−Q_z(z))⁻¹. Positivity and monotonicity give r. If Q_z(z)=1 with |z|≤r, equality in the triangle inequality requires |z|=r and (z/r)^{m_α}=1 for every α. The gcd condition forces z=r. Also Q'_z(r)>0, and the principal part is [rQ'_z(r)]⁻¹(1−z/r)⁻¹. All other poles have modulus strictly larger than r. Cauchy's coefficient estimate for the analytic remainder on an intermediate circle proves D.2. Positivity for all sufficiently large n and the logarithmic estimates follow. ∎

Thus the logarithmic correction is **zero** for this counting prescription. A universal −1/2 or −3/2 correction cannot be appended. If the gcd is h>1, counts vanish outside hN and the theorem applies on the actual span ha₀. A single type with d=1 has only one word at each allowed multiple and no positive entropy density. For countably many types, a root at a convergence boundary or infinite tilted mean need not have the simple-pole asymptotics; D.2 is not asserted there.

## D3. Nonarithmetic windows and controlled first variations

Assume instead an interior η>0 such that Q(η)=1 and

\[
p_\alpha=d_\alpha e^{-\eta a_\alpha},\qquad
\mu=\sum_\alpha p_\alpha a_\alpha<\infty. \tag{D.3}
\]

“Nonarithmetic” means that the support is not contained in hZ for any h>0. Set U=Σ_{N≥0}p^{*N}; then Ω(dx)=e^{ηx}U(dx). Blackwell's renewal theorem gives U((A,A+Δ])→Δ/μ for every fixed Δ>0. The original result is [Blackwell (1948)](https://doi.org/10.1215/S0012-7094-48-01517-8); its exact statement was also checked in the author's hosted text [Durrett, Theorem 3.13](https://sites.math.duke.edu/~rtd/EOSP/EOSP_beta.pdf). Verification depth is recorded in the source ledger. We import this classical probability theorem, not a new quantum-gravity result.

**Theorem D.2, window count.** Under D.3,

\[
e^{-\eta A}\Omega((A,A+\Delta])\longrightarrow
\frac{e^{\eta\Delta}-1}{\eta\mu},\qquad
\log\Omega((A,A+\Delta])=\eta A+c_\Delta+o(1). \tag{D.4}
\]

*Proof.* Renewal convergence for translated intervals implies vague convergence U(A+dy)→dy/μ and convergence against bounded compactly supported Riemann-integrable functions. Apply it to e^{ηy}1_{(0,Δ]}(y). ∎

Exact atomic counts at individual nonarithmetic areas can vanish. D.4 is a window result; differentiating its staircase is invalid. It gives no universal convergence rate.

**Theorem D.3, a genuine C¹ consequence with declared resolution.** Let ψ∈C_c¹(R), ψ≥0, ψ≢0 be a fixed area-resolution kernel. Define the resolved count W_ψ(A)=∫ψ(x−A)Ω(dx), and S_ψ=log W_ψ wherever positive. Then

\[
e^{-\eta A}W_\psi(A)\to C_\psi=\frac1\mu\int\psi(y)e^{\eta y}dy>0,
\qquad S_\psi(A)=\eta A+\log C_\psi+o(1),
\qquad S'_\psi(A)\to\eta. \tag{D.5}
\]

*Proof.* Local finiteness permits differentiation under the compactly supported sum. Apply the same translated renewal theorem to ψ(y)e^{ηy} and −ψ'(y)e^{ηy}. Integration by parts gives ∫−ψ'e^{ηy}=η∫ψe^{ηy}. Therefore e^{−ηA}W'_ψ→ηC_ψ; division by the positive denominator proves the derivative claim. ∎

This is a controlled macroscopic area derivative at **fixed microscopic spectrum, multiplicities and resolution**. S_ψ is a stated coarse count, not automatically the entropy of an exact integer-dimensional microcanonical shell or a physical density matrix. Its equality to a chosen statistical entropy needs the corresponding ensemble. The lattice alternative has the exact finite-difference control D.2; a smooth fixed-width lattice kernel can retain periodic modulation, so D.5 must not be copied to that case.

### D3a. Actual shell-state entropy in the disjoint-patch model

Assume in addition g=ψlogψ, extended by zero at ψ=0, lies in C_c¹. The chosen cubic bump ψ(y)=[1−(y/4)²]³ for |y|<4 satisfies this. On the fixed space D.1a define the actual finite-rank state ρ_A=ψ(Â−A)/W_ψ(A), on its support. This is a declared smooth shell ensemble, not an entropy-designed area or a freely chosen modular charge. Set V(A)=Tr g(Â−A). Its ordinary von Neumann entropy is exactly

\[
S(\rho_A)=\log W_\psi(A)-\frac{V(A)}{W_\psi(A)}. \tag{D.5a}
\]

**Corollary D.4.** For D.1a and these kernel assumptions, S(ρ_A)=ηA+c+o(1) and dS(ρ_A)/dA→η. Also \(\overline A(A)=\operatorname{Tr}(\rho_A\widehat A)=A+c_A+o(1)\) and \(d\overline A/dA\to1\); hence \(dS/d\overline A\to\eta\).

*Proof.* Apply the argument of D.3 to ψ and g separately. Their scaled traces and derivatives tend to C_ψ,C_g and ηC_ψ,ηC_g, so (V/W)'→0. Repeat with yψ(y) to show that the mean area offset and its derivative tend to a constant and zero. On any bounded interval of shell centers only finitely many eigenvalues enter the support. The C¹ extension of ψlogψ ensures differentiability even when an eigenvalue enters or leaves the support. ∎

This is an actual statistical entropy–area relation for a physical trace and measured additive disjoint geometry. The state need not be faithful on the full infinite space; support changes are handled by the displayed finite trace formula, not an unjustified global bounded modular Hamiltonian. On its support, its modular Hamiltonian is K_A=log W−log ψ(Â−A), generally nonlinear in Â. Thus even this positive one-parameter entropy law does not establish K_A=ηÂ modulo independently fixed constraints on all physical tangents. It neither supplies an open joint geometry–matter tangent certificate nor equates its entropy with the reduced controller entropy of the first realization.

For a physical family q↦(A_L(q),ρ_L(q)) outside this fixed-spectrum shell construction, the needed estimate is stronger. If

\[
S_L(q)=\eta A_L(q)+\gamma\log A_L(q)+c_L(q)+r_L(q),
\quad
dS_L-\eta dA_L=\gamma\frac{dA_L}{A_L}+dc_L+dr_L, \tag{D.6}
\]

then the last two derivatives must be controlled uniformly on the actual tangent domain. If η varies, A_Ldη is an additional leading term. A uniform scalar bound r_L=o(A_L) gives no such result: r_L(q)=sin(L²q), A_L(q)=L(2+q) near q=0 has |r_L|/A_L→0 but r'_L(0)=L². This is a logical counterexample to differentiating an asymptotic, not a proposed microscopic ensemble. A shrinking-ball gravity theorem additionally requires its specified error relative to the small-ball scale, with a controlled cutoff/region double limit.

## D4. Fixed number, indistinguishability and interactions

For fixed N and composition n_α=Np_α over r active types, actual labeled sites give

\[
\Omega(\boldsymbol n)=\frac{N!}{\prod n_\alpha!}\prod d_\alpha^{n_\alpha},\qquad
\log\Omega=N\big[H(p)+\sum p_\alpha\log d_\alpha\big]
-\frac{r-1}{2}\log N-\frac{r-1}{2}\log(2\pi)-\frac12\sum\log p_\alpha+O(N^{-1}). \tag{D.7}
\]

This follows directly from Stirling's formula for p bounded away from zero. With A=NΣp_αa_α, the coefficient per area depends on composition. A fixed-N sum over compositions at a specified area has the exact identity Ω_N(A)=Q(λ)^N e^{λA}Pr_λ(Σa_i=A), with p_λ(α)=d_αe^{−λa_α}/Q(λ). A nondegenerate interior lattice local central limit theorem gives a −1/2 log N term for one independent area constraint; rank-r constraints require their own r-dimensional theorem. Endpoint compositions, dependent constraints and arithmetic obstructions invalidate that conclusion.

For finitely many **bosonic** modes, d_α is the number of distinct modes at area a₀m_α. Occupation counting gives

\[
Z_{\rm B}(z)=\prod_\alpha(1-z^{m_\alpha})^{-d_\alpha}.
\]

Writing M=Σd_α and assuming gcd{m_α}=1, the pole at z=1 has highest order M, so Ω_n∼n^{M−1}/[(M−1)!∏m_α^{d_α}]. Entropy grows only logarithmically, not with positive area density. Finite fermionic modes instead have finite capacity. Infinite bosonic families need convergence of Σ_α−d_αlog(1−e^{−λa_α}); the chemical-potential endpoint divergence identified in WP15H remains a real limitation. Dividing a distinguishable count by N! without deriving a quotient is not a statistics prescription.

Gauge conditions and local interactions alter allowed configurations. For a physically derived finite transfer matrix M(s), a primitive positive eigenvalue reaching ρ(M(η))=1 can replace the scalar equation Q(η)=1; boundary vectors and forbidden transitions also enter. This is a possible finite-state construction, not proof that a quantum boundary has that matrix. If a physical restriction changes log Ω only by o(A), it preserves the leading scalar rate but still need not preserve its derivative. Long-range correlations or exponentially restrictive gluing can change even that rate.

## D5. Exact SU(2) benchmark and edge extensions

Take 2n distinguishable spin-1/2 punctures with independently supplied one-puncture area a_{1/2}=κ√3/2. κ is an area calibration; its equality to any gravitational Planck normalization is not assumed. The unconstrained space has dimension 4^n. Its J_z=0 subspace has dimension binom(2n,n). The SU(2)-invariant subspace has

\[
D_n=\dim\operatorname{Inv}[(\mathbb C^2)^{\otimes2n}]
=\binom{2n}{n}-\binom{2n}{n+1}
=\frac1{n+1}\binom{2n}{n}. \tag{D.8}
\]

*Proof.* Every integer-spin irrep contributes one weight-zero vector; every spin≥1 also contributes one weight-one vector. Their difference counts only spin zero. The two weight dimensions are the displayed binomials. ∎

Thus at A=2na_{1/2},

\[
\log D_n=\frac{\log2}{a_{1/2}}A-\frac32\log n-\frac12\log\pi+O(n^{-1}). \tag{D.9}
\]

The U(1) condition gives −1/2 log n; no projection gives no logarithmic correction. The exact ratio D_{n+1}/D_n=2(2n+1)/(n+2) controls the pairwise first difference and its limit (log2)/a_{1/2}. This independent elementary derivation matches the specific benchmark in [Livine–Terno, II.1 and equations II.2–II.5](https://arxiv.org/pdf/gr-qc/0508085). Their model also makes the assumed mixed state explicit. We do not adopt a universal −3/2 correction outside these hypotheses.

A boundary extension with a magnetic edge factor of dimension two per puncture can contribute 2n log2 under its own reduced state and trace. It is not log D_n: the extension includes states excluded by the global singlet projection. A gauge-invariant global Hilbert dimension, algebraic regional entropy and entropy of an extended regional tensor factor answer distinct questions. A physical prescription must say which is being computed and avoid adding the same magnetic factor twice. This conditional gauge benchmark is not a new primary model and does not identify its supplied spin area with B's genuine spectral area.

## D6. Independence and nonuniversality certificates

Within D.1, increasing actual d_α at fixed a_α increases the root η. For example areas (1,2) with multiplicities (1,1) give η=log[(1+√5)/2]=0.4812118251; multiplicities (2,1) give η=log(1+√2)=0.8813735870. These are different physical internal registers. Conversely, scaling actual geometric lengths by c at fixed counted states changes areas by c² and the density by η/c². A mere change of units is not this countermodel: the lengths must physically change in fixed operational calibration units.

B/C supplies a stronger shape control: changing reliable link rates from (1,1,1) to (1/2,1,1), at the same attempted-use unit, changes the calibrated triangle area from √3 to √8 while internal boundary dimensions can remain fixed. Their relative sides also change. Attaching independent registers on which the declared transport acts identically changes counts with the declared resource preorder/fiber unchanged. This preserves that operational service, not the entire enriched physical theory. It refutes determination by those spectral data alone.

For a differentiable family of positive statistical weights and areas, differentiation of Q(η)=1 gives

\[
d\eta=\frac{\sum p_\alpha\,d\log d_\alpha-\eta\sum p_\alpha\,da_\alpha}{\mu}. \tag{D.10}
\]

Literal dimensions are integers, so dlog d in D.10 refers only to an independently justified continuous weight family; actual dimension changes use finite comparisons. Nothing sets its numerator to zero across shape, matter species, orientation or coarse-graining. A universal density needs a physical symmetry/phase/renormalization mechanism enforcing those comparisons. A counting fit cannot provide it.

Finally, even an ideal sector law log d_z≈ηA_z controls only a **count term**. For σ=⊕_z p_zI_{d_z}/d_z,

\[
K_z=-\log p_z+\log d_z. \tag{D.11}
\]

Uniform physical microstate counting gives p_z=d_z/Σd, hence K is scalar: the count-area dependence cancels exactly against sector population. Fixing p_z, selecting equal sector weights, or varying them produces different modular derivatives. E/F treats the full operator modulo independently supplied constraints. D.2–D.5 alone do not establish that certificate.

## D7. Literature comparison without importing an area density

The [ABCK construction](https://arxiv.org/pdf/gr-qc/9710007) starts with a gravitational isolated-horizon phase space, a Chern–Simons boundary sector, an area spectrum and a selected area window. Its leading coefficient depends on the area normalization. It does not reconstruct our resource geometry. [Domagała–Lewandowski](https://arxiv.org/pdf/gr-qc/0407051) correct an excessive counting restriction; [Meissner](https://arxiv.org/pdf/gr-qc/0407052) computes the resulting growth and projection correction. This is a direct precedent for retaining the counting convention when quoting a coefficient, not for importing one into an arbitrary boundary algebra.

[Ghosh–Perez](https://arxiv.org/pdf/1107.1320) adds horizon thermodynamics and a number/chemical-potential treatment; its corrected energy relation is addressed in the [erratum](https://doi.org/10.1103/PhysRevLett.108.169901). [Bianchi](https://arxiv.org/pdf/1204.5122) uses a supplied near-horizon Rindler interpretation, boost dynamics and detector thermality to obtain a gravitational normalization. Such physical energy/clock/geometry data are precisely additional premises beyond D.1. H separates those successful conditional relations from a microscopic common-model derivation. Source excerpts, inspected sections and limits are logged separately.

## D8. Executable evidence and decision

Run `python research-history/working-papers/wp16-spectral-area/code/boundary_counting.py`. It writes `data/counting_statistics.json`, `data/counting_replica.json` and `data/counting_validation.json`; 25 assertion executions pass. These include exact recurrences, arithmetic zeros, statistics corrections, Catalan multiplicities, smoothed renewal diagnostics, actual smooth shell-state entropy and replica/population controls. With a fixed C² bump of width 4 and areas (√3,√8), multiplicities (1,2), at A=320 the resolved-count relative error is 2.11×10⁻⁶ and the derivative error 2.48×10⁻⁵. The distinct actual shell-state slope \(dS/d\overline A\) is 0.4581183823 against η=0.4579677846. These are finite diagnostic errors, not a proved universal rate.

**Achieved:** conditional boundary-count theorems and an explicit macroscopic first-variation theorem; a restricted disjoint-patch statistical realization; independent countermodels to universal inference. **Open:** a physical connected boundary ensemble whose genuine spectral geometry, actual count, sector populations, rich joint local tangent domain and common gravitational normalization satisfy the correspondence simultaneously. This supplies E1, a conditional E2 contribution and a qualified S3 result for the disjoint smooth-shell model, not E3/E4 or S4/S5.
