# WP15F — Physical constraints, modular charges and relational equilibrium

28 November 2026. **Local equilibrium transfers from a joint variational principle only when a specified physical extension controls the complement and correlation terms. An exact finite charge-sector extension provides such control and allows nonzero, compensating shape and matter responses. Neither modular kinematics nor global equilibrium alone provides that extension.**

Proofs here are finite-dimensional or ordinary smooth differential statements. Infinite local algebras, moving regions and continuum entropies require additional domain, comparison and renormalization hypotheses. The explicit quantum-shape model and its independent measure are in [WP15D](WP15D_relational_geometry_statistical_mechanics.md); source scope is in [statistical_sources.md](ledgers/statistical_sources.md).

## F1. The annihilator test and its physical meaning

On a regular physical manifold \(\mathcal M\), let \(V,C_a\) be independently defined constraints with constant-rank differential at the reference. If \(\mathcal T=\ker d(V,C_a)\) is the integrable fixed-budget tangent space, then

\[
dS_{\rm gen}|_{\mathcal T}=0
\quad\Longleftrightarrow\quad
dS_{\rm gen}\in\operatorname{span}\{dV,dC_a\}.
\tag{F1}
\]

This follows from the elementary annihilator identity for a finite-rank linear map. It is a criterion, not a constraint-producing principle. Assigning \(C=S_{\rm gen}\), or defining allowed tangents as its kernel, would satisfy (F1) without adding physical information.

For a faithful density on a fixed support \(P\), and affine expectation constraints \(\operatorname{Tr}\rho Q_a=q_a\), (F1) becomes the operator certificate

\[
P(K_\sigma+L)P\in
\operatorname{span}\{P,PQ_aP\},
\qquad K_\sigma=-\log\sigma,
\tag{F2}
\]

for \(S_{\rm gen}=S(\rho)+\operatorname{Tr}\rho L\). Noncommuting \(Q_a\) cause no problem for this expectation-constraint theorem. \(L\) must already have an independent physical interpretation such as an extension's state count. It cannot be inferred from the desired zero residual.

A hard sector is treated by choosing \(P\) first and using the interior state space on \(P\mathcal H\). At a pure state or a boundary expectation such as a unique Hamiltonian ground energy, the tangent cone need not equal the kernel of first derivatives. Formal directions with \(d\langle H\rangle=0\) can fail to integrate to physical states with the same exact energy. This is the WP13 frozen-vacuum qualification.

In D, \(V=3v_0\) and \(Q=1\) are hard constraints from explicit quantum operators. The support has dimension 24 and the uniform reference is faithful there. Fixed mean \(H\) is one further independent affine constraint, yielding 574 real tangent dimensions. Every sufficiently small Hermitian tangent in this space integrates to positive states \(\sigma+tX\). The derived geometry–matter entropy balance therefore holds on a substantial domain; it is not stationary only because all variations were removed.

## F2. An exact local-transfer theorem with its boundary term

Let the physical total system admit a specified finite factorization \(R\bar R\) or a specified algebraic extension with the same entropy identities. Let \(\sigma\) be a global reference. Let \(\mathcal E_R\) be a **fixed, physically defined extension** of a regional preparation family, with

\[
\operatorname{Tr}_{\bar R}\mathcal E_R(\rho_R)=\rho_R,\qquad
\mathcal E_R(\sigma_R)=\sigma.
\]

It is enough to define it on an independently selected physical algebra/domain; it need not extend every state of a larger, inadmissible algebra. Require that its paths preserve the global volume and charges whenever the specified regional budgets are preserved. No comparison map is inferred from a desired entropy result.

For the generalized functionals

\[
F_\Omega(\rho)=S(\rho)+\langle L_\Omega\rangle_\rho,\qquad
F_R(\rho_R)=S(\rho_R)+\langle L_R\rangle_{\rho_R},
\]

the exact chain rule \(S_\Omega=S_R+S_{\bar R}-I(R:\bar R)\) gives, along an admissible extension,

\[
\boxed{dF_R=dF_\Omega-dS_{\bar R}+dI(R:\bar R)
+d\langle L_R\rangle-d\langle L_\Omega\rangle.}
\tag{F3}
\]

**Theorem F.1 (local transfer).** If \(dF_\Omega=0\) on the extended physical paths and the final three terms in (F3) vanish on the regional budget tangent space, then \(dF_R=0\) on that space. The boundary/correlation condition is necessary as well as sufficient for this extension. **[P]**

The equivalent fixed-reference operator condition is

\[
B_R=\mathcal E_R^*(K_\sigma+L_\Omega)-(K_{\sigma_R}+L_R),
\qquad
B_R\in\operatorname{span}\{I,Q_{R,a}\},
\tag{F4}
\]

where the adjoint is taken on the actual regional algebra and \(Q_{R,a}\) are its independent affine budgets. For nonlinear extensions use their derivative and its adjoint at the reference. Formula (F4) is useful as an audit of an independently derived extension. Assuming it without deriving the extension or coefficients is only the balance criterion in a new notation.

Two structural cases explain when this criterion has content.

1. **Fixed product reservoir.** If \(\mathcal E_R(\rho_R)=\rho_R\otimes\tau_{\bar R}\), the complement entropy is constant and the mutual information is identically zero. If the global additive charges restrict to the regional ones and \(L_\Omega=L_R\otimes I+I\otimes L_{\bar R}\), local transfer follows. The product/reservoir structure is strong supplied physics; it is not obtained from overlap consistency.
2. **Charge-sector reservoir.** A complement can depend on a regional charge sector through independently counted states. Then \(B_R\) need not vanish, but it can be a known function of a conserved charge. Fixing that charge controls the term. F3 constructs this mechanism explicitly from the charge-one shell without an entropy-designed constraint.

A weaker conditional-entropy conclusion needs less. At fixed complement state and \(L_\Omega-L_R\) fixed in expectation, global stationarity implies \(dS(R|\bar R)+d\langle L_R\rangle=0\). Ordinary regional entropy differs by \(I(R:\bar R)\); its derivative must still be accounted for. Markov saturation controls a conditional combination, not every individual regional entropy. Exact recovery alone likewise does not fix \(B_R\).

## F3. A physical charge-sector extension and a family of bounded regions

Use the six-site fixed-occupancy model shared with WP15E. Geometry shape qubits occupy sites \(0,2,4\), matter qubits sites \(1,3,5\). Total volume is \(3v_0\), total excitation is \(Q=1\), and the physical Hamiltonian on this shell is the nearest-neighbor ring matrix

\[
h_{ij}=\omega\delta_{ij}+J\,\mathbf1_{\{i,j\}\text{ ring neighbors}},
\quad \omega=1,\quad J=0.37.
\]

The reference is \(\sigma=I_6/6\), defined by the same physical trace as in D. The ring is a fixed-occupancy submodel with a specified different exchange pattern, not an identification of the vacancy Hamiltonian with a ring matrix.

Let \(R\) contain \(r\) sites, with \(c=6-r>0\) exterior sites. The charge-neutral regional algebra on the accessible support is

\[
\mathcal A_R=\mathbb C P_{R,0}\oplus M_r.
\]

A density has vacuum weight \(p_0=1-q_R\) and unnormalized one-excitation block \(\rho_{R,1}\). The actual local operations preserve this charge-block algebra. Choose the complement one-excitation reservoir to be the ordinary uniform trace \(\tau_{\bar R,1}=I_c/c\). Define

\[
\mathcal E_R(\rho_R)=
\rho_{R,1}\otimes|0_{\bar R}\rangle\langle0_{\bar R}|
+p_0|0_R\rangle\langle0_R|\otimes\tau_{\bar R,1}.
\tag{F5}
\]

This is a linear, completely positive, trace-preserving map on the direct-sum physical algebra: it embeds the positive one-excitation block and prepares a fixed complementary state from the scalar block. Tracing out the complement returns \(\rho_R\), and \(\mathcal E_R(\sigma_R)=I_6/6\). The total charge is sharply one for every output. At fixed \(q_R\) its complementary state is fixed, and the same spin/volume sector is preserved.

Listing the eigenvalues of the two orthogonal blocks proves

\[
S(\mathcal E_R(\rho_R))=S(\rho_R)+(1-q_R)\log c.
\tag{F6}
\]

The extension defect is therefore \(B_R=\log c\,P_{R,0}\), a physical count-derived charge function. It is annihilated by the independent budget \(dq_R=0\). This is the concrete mechanism behind (F4), rather than a postulate that the entropies balance. For the full region \(r=6\), the complement is absent and the extension is the identity; the \(p_0\log c\) expression is not used.

Mean energy is also controlled. Every output of (F5) has no coherence between an excitation in \(R\) and one in \(\bar R\), so the hopping boundary terms have zero expectation. The complement hopping expectation is zero in its chosen trace. Thus fixing the regional internal hopping expectation, together with \(q_R\), preserves the full mean-energy budget. All diagonal branch-transfer paths used below already satisfy this condition. This controls an **expectation budget**, not a sharp energy eigenspace.

This extension is physically realizable as a charge-respecting regional preparation plus the specified reservoir. It is not generally a unitary operation on the closed six-site system, and the ring Hamiltonian does not conserve every \(Q_R\): charge can cross its boundary. The local budget is an additional independent preparation/isolation condition. Global charge conservation does not impose it.

Now take \(R\) to contain \(k\) geometry and \(k\) matter sites, \(k=1,2,3\), for example the first \(k\) adjacent geometry/matter pairs. These are actual bounded tensor-factor algebras; no conformal or spacetime modular localization is claimed. At the reference, the geometry subregion has vacuum eigenvalue \(1-k/6\) and \(k\) excitation eigenvalues \(1/6\). The matter subregion has the same eigenvalues. Consequently, on their physical supports,

\[
K_{G_R}=a_kI+\log(6-k)N_{G_R},\qquad
K_{M_R}=a_kI+\log(6-k)N_{M_R},
\quad a_k=-\log(1-k/6).
\tag{F7}
\]

Compressing their sum to the regional charge-zero/one space gives

\[
P_R(K_{G_R}+K_{M_R})P_R
=2a_kP_R+\log(6-k)Q_R.
\tag{F8}
\]

**Corollary F.2.** For every supported regional tangent with fixed \(q_R\), the geometry–matter marginal entropy sum is stationary. This includes nonzero geometry and matter changes and every allowed coherence within the one-excitation block. The physical mean-energy constraint may be imposed in addition. **[P]**

For an explicit two-sided global path, raise each of the \(k\) geometry-site probabilities by \(t/k\) and lower each of the \(k\) matter-site probabilities by \(t/k\); keep exterior probabilities unchanged. Positivity holds for \(|t|<k/6\). Its extension is exactly (F5); global and regional charge and mean energy are fixed, and

\[
dS_{G_R}=\log(6-k)\,dt,\qquad
dS_{M_R}=-\log(6-k)\,dt.
\tag{F9}
\]

| \(k\) | Geometry entropy slope | Matter entropy slope | Joint regional slope | Complement slope |
|---:|---:|---:|---:|---:|
| 1 | 1.60943791 | −1.60943791 | 0 | 0 |
| 2 | 1.38629436 | −1.38629436 | 0 | 0 |
| 3 | 1.09861229 | −1.09861229 | 0 | 0 |

The entropy extension identity is checked below \(10^{-13}\); finite differences agree with (F9) below \(10^{-8}\). The corresponding \(\sum_{c\in G_R}Q_{12,c}\) derivative is one and total volume is fixed. Equal local mode counts lead to equal modular charge coefficients. They are a calculable condition, not a universal area coefficient.

This family is not limited to these three displayed regions: the calculation applies to any subset with equal geometry and matter counts. Each region has its own physically specified preparation budget and extension, all preserving the same reference. It does not prove that arbitrary simultaneous choices of regional perturbations glue into a single global perturbation, nor that a refinement limit produces causal diamonds. Those are further consistency and continuum questions.

There are two distinct entropy splits. Formula (F6) transfers the entropy of the **joint regional algebra** from global equilibrium. Formula (F8) then proves stationarity of the **sum of the geometry and matter marginal entropies**. The second statement additionally controls their mutual-information derivative. Conflating the two steps would repeat the earlier global-to-local error.

## F4. Required local negative controls

**Omit the local budget.** In the same ring, let \(R=\{0,1\}\) and move population \(t\) from exterior matter site 3 to geometry site 0. Global normalization, \(Q=1\), volume and mean \(H\) remain exactly fixed. The regional charge changes, and

\[
\frac{dS_R}{dt}=\log4\ne0.
\tag{F10}
\]

The full uniform reference is still the joint entropy maximum. Its global entropy derivative is zero. Equation (F6)'s exterior count explains precisely how the regional derivative survives. This failure occurs in a quantum-geometry model, not merely on a fixed fermionic background.

**Unequal geometry and matter counts.** D's \(g=3,m=2,4\) models retain volume, gauge invariance, physical exchange and nontrivial geometry responses, but (D7) is not scalar. The explicit conserved-budget path has marginal-sum derivative \(\log(m/3)\). Hence global statistical equilibrium and a physical geometry variable together still need an independently checked local/modular coefficient relation.

**Unrestricted conditional charge weights.** Gauge charge matching can preserve a direct-sum regional embedding while leaving the probabilities of its sectors free. Intrinsic modular automorphisms do not see a central \(-\log p_z\) shift. An independent reservoir, state count or physical charge equation must govern those weights. D's full-shell branches are mixed by physical exchange; their counting was obtained in the actual Hilbert trace, not from a fictitious superselection center.

**Arbitrary multiplicity as area.** Appending a physical \(d_z\)-dimensional boundary factor in state \(I/d_z\) adds \(\sum_zp_z\log d_z\) to an extended entropy. This is true state counting once that extension is specified. It does not make \(\log d_z=\eta A_z\). The face Casimir areas in D remain fixed while \(S_G\) changes. No spectral-area equality is inferred.

**Unitary relabeling.** A common conjugation of state, observables, constraints and embeddings preserves every measured prediction and is a change of presentation. D varies the density with respect to fixed physical \(Q_{12},Q_{13},V,H\). Their expectation changes and \([H,N_G]\ne0\) distinguish this response from a common-unitary relabeling.

**Frozen reference.** D's state is full rank on a 24-dimensional physical shell and its demonstrated paths have open positivity intervals. A unique ground-state energy constraint would instead force a pure state and remove such paths; that is not the tested mechanism.

## F5. Which modular quantities can be physical charges?

The following objects have different definitions and transformation properties.

| Object | Definition | What it supplies |
|---|---|---|
| Regional modular Hamiltonian | \(K_R=-\log\sigma_R\) on the declared support/algebra | The entropy first-law gradient and intrinsic modular automorphisms |
| Central entropy term | A scalar on each regional superselection block, e.g. \(-\log p_z+\log d_z\) | An entropy derivative when sector weights vary; no nontrivial automorphism inside a block |
| Full standard-form modular generator | \(-\log\Delta_R\), represented for a pure bipartition by \(K_R-K_{\bar R}\) | Relative action of algebra and commutant; annihilation of the reference is kinematic |
| Physical conserved charge | A separately specified observable commuting with the dynamics | A measurable conservation law and admissible expectation/spectral constraints |
| Gauge generator | A specified redundancy with physical invariant observables or constrained states | Gauge reduction; internal Gauss closure alone is not spacetime deformation symmetry |
| Effective geometric charge | A derived collective generator with a tested geometric response | Potential link to area/curvature, requiring an independent reconstruction and normalization |

The regional first law uses the fixed reference operator \(K_R\):

\[
dS_R=\operatorname{Tr}(d\rho_R K_R).
\]

If \(K_R(\rho_R)=-\log\rho_R\) is varied simultaneously, the extra expectation of its derivative has to be treated; one must not silently switch between a fixed reference charge and a state-dependent operator family.

In D's balanced full shell, the **compression** of \(K_G+K_M\) is a scalar. In F's balanced local regions it is affine in \(Q_R\). These statements are derived physical-subspace identities and explain the allowed entropy balances. They do not say that the uncompressed modular sum is a gauge constraint, or that a generic modular Hamiltonian commutes with the microscopic Hamiltonian. In fact the local \(Q_R\) need not be conserved by the full ring dynamics across its boundary.

For a pure reference, the standard relation

\[
(K_R-K_{\bar R})|\Omega\rangle=0
\]

follows term by term in a Schmidt basis. It does not identify \(K_{\bar R}\) with minus a geometric modular charge. Along changing Schmidt weights, the two regional entropies can have equal nonzero derivatives. The signs therefore cannot be repurposed to derive geometry-plus-matter balance. D and F obtain their sum identities from independent counts and charges instead.

To reach the gravitational statement one would still need

\[
\operatorname{Tr}(\delta\rho K_{\rm geom})=\eta\,\delta A_{\rm spec}|_V,
\qquad
\operatorname{Tr}\delta\rho(K_{\rm geom}+K_{\rm matter})=0
\]

on a common physically derived comparison domain. The first identification is absent here. If the established spectral convention is used, it reads
\(\eta\delta A|_V=-2\pi\eta\,\delta\mathcal S_{\rm spec}[w]\), with the sign fixed by the area–volume Green identity. Neither \(\log3\) nor the arbitrary exchange coefficient \(J\) is a Newton coupling.

## F6. What the earlier obstructions did and did not rule out

WP11 distinguished noise protection, internal gauge constraints and physical dynamics; it did not derive hypersurface deformation symmetry from a singlet algebra. Its sign and continuum qualifications remain in force. WP12 constructed the same noncommuting tetrahedral shape algebra used here, and showed that generic fixed-volume quenches change regional entropy. That was an absence of automatic equilibrium, not an impossibility of choosing an independent physical ensemble.

WP13 showed that QEC relative-entropy identities, compatible overlapping marginals and global Gibbs equilibrium do not determine the regional stationarity domain. WP14 strengthened the diagnosis using actual modular embedding/translation covariance and center-preserving gluing. Its principal geometry and process budgets were fixed, so it did not test a compensating quantum geometric response. None of these results is a universal no-go for Jacobson's gravitational principle.

WP15's added content is specific: a quantum shape/occupancy sector, an independent shell measure, physical matter exchange, an exact whole-tangent count certificate, and a charge-sector local extension. It makes possible the nonzero responses absent from the old fixed-geometry principal models. Its own unequal-count and omitted-local-charge controls show which extra structure does the work.

A boundary-charge or gravitational gluing law could supply stronger local conditions in another theory, but importing one derived from an existing gravitational action would not derive that theory from bare relational kinematics. The earlier primary audit of [Donnelly–Freidel's boundary phase-space construction](https://arxiv.org/pdf/1601.04744) and [Kabel–Brukner–Wieland's gravitational reference frames](https://arxiv.org/abs/2302.11629) remains conditional on their supplied gauge/gravitational dynamics. The explicit finite mechanism here needs neither an assumed ADM algebra nor an area penalty.

## F7. Result and remaining theorem gate

Theorems F.1 and F.2 give exact local-transfer and local compensation results with a fixed physical extension, explicit charge constraints and nontrivial allowed paths. Their hypotheses are independently checkable, and the finite model calculates rather than assumes the relevant modular coefficients.

The achievement has limited scope. These are finite statistical entropies of quantum shapes and matter in specified algebras. The reference is not a relativistic vacuum, regions are not reconstructed causal diamonds, and \(S_G\) is not a spectral-area entropy. A strong QRT gravitational equilibrium theorem still requires a physical realization of those missing identifications and compatibility across a sufficiently rich continuum family. A rigorous finite statistical mechanism does not close that gap by itself.
