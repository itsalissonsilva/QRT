# WP16C — Asymptotic resources and independent state counting

28 November 2026. **Result:** even the entire declared geometric resource sector cannot determine physical boundary state counts without additional physical counting data. Ordinary bipartite tensor equivalence also permits maximal variation of entanglement entropy at fixed rank. Probability-sensitive resource theories and typical subspaces repair specific information losses, but do not by themselves identify a geometric area or a universal entropy density. The hub experiment supplies both directions of a concrete independence test: changed area at fixed boundary counts, and changed counts at fixed geometric resources.

P = proof here; L = literature result; A = physical input; N = finite executable illustration; O = unresolved bridge. [Implementation](code/spectral_area_resources.py), [counting data](data/spectral_counting.json), [sources](ledgers/spectral_sources.md), [baseline](ledgers/spectral_baseline.md). The two principal realizations in WP16 are the variable-controller hub and the ordered collection of its independently specified triangle species. Small matrix and probability examples below are controls, not additional gravitational models.

## C1. Four quantities that require different definitions

A tensor rank is a minimum number of coherent simple-tensor summands. A Strassen point is a normalized additive/multiplicative resource monotone. An asymptotic conversion rate is a ratio of attainable copy numbers under a specified error/probability convention. A physical microcanonical count Ω(A,V,E,…) counts distinguishable states in a separately specified physical shell or resolution window. None of these definitions makes them equal.

In an appropriate Strassen semiring, the spectrum characterizes asymptotic rank and subrank through extremal evaluations. This statement concerns convertibility against its integer currency. It does not assert that the integer currency counts a physical boundary's microstates or that every normalized spectral point is a physical density of states. In B, λlog₂F supplies calibrated lengths for selected shared-label generators. Its nonlinear triangle area is not a logarithmic conversion currency.

A proposed S_geom=ηA_spec must therefore specify which states are counted, their distinguishability and measure, physical constraints, boundary algebra, possible gauge quotient, surface/gluing rules and limiting window. Introducing Ω(A)=exp(ηA) as a definition would assume the desired relation. The counting model in D/H instead declares physical species multiplicities independently and derives its growth exponent.

## C2. Underdetermination even with the whole declared geometric sector

**Theorem C.1 — local spectator extension.** Let a physical realization carry a declared geometric resource semiring R and service class. Enlarge it by an independently measurable d-dimensional boundary register B_d localized at one party. Assume:

1. The register does not interact with the geometric transport or controller instrument, and does not provide pre-shared entanglement.
2. Local preparation, local changes of its state and discarding it are free in the declared **geometric** resource theory.
3. The physical counting problem retains its d orthogonal microstates, with independently supplied degeneracy/measure; these states are not identified as a gauge redundancy.

Then adjoining a locally prepared register is geometrically resource-equivalent to forgetting it. All values of every genuine spectral point on R, every inherited polynomial relation and all operational constructor prices in that declared sector can remain unchanged, whereas N distinguishable independent registers multiply the physical boundary count by d^N.

**Proof.** The map T↦T⊗|b⟩ adds a local product factor. Preparation and discarding give free transformations in both directions, so any monotone gives the same value. Local coherent choices of b do not change this conclusion. The geometric object/operation sector after quotienting these free ancillas is the same R, including its full order and compositions. Independently, an orthogonal basis of B_d^{⊗N} contains d^N distinguishable states; with a degenerate physical shell their multiplicity is exactly that number. The transport channel, all generator costs and the selected spectral fiber are untouched by the decoupled register. ∎ **P**

For mixed local registers the physical state/algebra description is larger, but their preparation remains geometrically free under the declared convention; no mixed state is silently inserted as an object of the pure tensor semiring. The proof concerns that semiring's resource sector together with a physically separate counting register. If the added registers share entanglement across parties, enter the charged operations or alter dynamics, the hypotheses fail.

This is **not** equivalence of the two complete enriched physical theories. Their Hilbert-space dimensions, observable statistics, statistical measures and response to counting experiments differ. It is a precise demonstration that a fixed geometric sector does not contain that missing information. Even complete knowledge of all its spectral points cannot recover data deleted by the forgetful description.

In the hub model fix p=(.2,.4,.7), the actual dilation and all service assumptions. Choose independent local boundary registers of dimensions 2 and 5. Their counts for N=4 are 16 and 625, with logarithms 4ln2 and 4ln5, at identical area and identical geometric resource sector. Conversely keep the same d=2 register and physical state-count shell while changing p from (0,0,0) to (1,0,0). B gives areas √3 and √8 with unchanged boundary count. The inequalities are checked in the saved data. **N**

Changing physical area while holding d fixed does not prove that every constrained thermodynamic state count is independent of area. It shows that such dependence is an extra dynamical/statistical relation, not forced by compatible spectral reconstruction.

## C3. Same ordinary tensor class; different quantum entropies

Let

\[
|\psi_p\rangle=\sum_{j=1}^{D}\sqrt{p_j}|jj\rangle,
\qquad p_j>0,\quad\sum_jp_j=1. \tag{C1}
\]

All these states have Schmidt rank D. Invertible local linear transformations relate them, so they are the same ordinary bipartite tensor-restriction class. The entire ordinary bipartite asymptotic spectrum is rank, and every evaluation agrees. Nevertheless their entanglement entropy H(p)=−Σp_jlnp_j varies from arbitrarily near zero to lnD. This is a full ordinary spectral-data control, not merely equal selected cut profiles. **P**

A physically allowed single-party filtering Kraus operator

\[
M=\operatorname{diag}\sqrt{p_{\min}/p_j}
\tag{C2}
\]

has norm at most one and converts the state to a maximally entangled D-label state on its successful branch. Its success probability is Dp_min. As p_min tends to zero, this branch becomes rare. Ordinary restriction forgets that probability, whereas an operational theory of reliable extraction cannot. The executable checks the contraction, output spectrum and success probability for D=2,8,128 and three nonuniform distributions.

This control rules out identifying a physical state's entropy with an arbitrary ordinary spectral logarithm. It does not rule out entropy formulas in a richer probability-sensitive resource theory, nor does it refute a conditional state-counting theorem with an independently justified ensemble.

## C4. Probability-sensitive LOCC: precise domains and limits

Jensen and Vrana study unnormalized multipartite pure states modulo local unitaries, with a probability-retaining LOCC preorder. Its bipartite spectral functions are

\[
f_\alpha(\phi)=\operatorname{Tr}[(\operatorname{Tr}_2|\phi\rangle\langle\phi|)^\alpha],
\qquad 0\le\alpha\le1,\qquad
f_\alpha(\sqrt u\,\phi)=u^\alpha f_\alpha(\phi).
\tag{C3}
\]

At α=0 the power counts support, and at α=1 it is squared norm. For normalized Schmidt distributions P,Q and success exponent r, their exact conversion-rate formula is

\[
E^*(r;P,Q)=\inf_{0\le\alpha<1}
\frac{r\alpha+\log_2\sum_jP_j^\alpha}{\log_2\sum_jQ_j^\alpha}.
\tag{C4}
\]

For exact target states with success tending to one, the bipartite rate is min_{0≤α≤1}H_α(P)/H_α(Q), with endpoint limits understood and a nonproduct target. These are the scope and formulas of [Jensen–Vrana, Theorems 2.16, 4.1 and 5.4](https://arxiv.org/html/1807.05130). They do not classify the full multipartite probability-sensitive spectrum. **L**

Exact targets on a heralded branch and approximate targets with vanishing error are different tasks. In the standard asymptotically faithful bipartite pure-state concentration/dilution setting, entropy determines the asymptotic entanglement rate; the singlet concentration result is [Bennett, Bernstein, Popescu and Schumacher](https://arxiv.org/abs/quant-ph/9511030). This is not a license to replace every exact-conversion formula by H(P)/H(Q). **L**

The hub uses reliable channel-assisted preparation, with charged channel attempts and free classical messages. Its erasure flags are classical physical outputs. It is neither the ordinary tensor restriction preorder nor the Jensen–Vrana pure-state-only task without communication costs. Their results identify why success matters; they do not prove an entropy–area law for the hub. Nor does a logarithmic probability exponent become a length or area without independent calibration.

## C5. What typical subspaces actually count

For an independently specified iid density operator ρ with eigenvalues p_j, define the δ-typical eigenstrings by

\[
T_{N,\delta}=\{j^N:| -N^{-1}\log p_{j^N}-S(\rho)|\le\delta\},
\qquad p_{j^N}=\prod_{k=1}^Np_{j_k}.
\tag{C5}
\]

The law of large numbers gives their total probability m_N→1. Every typical eigenvalue lies between e^{-N(S+δ)} and e^{-N(S−δ)}, hence

\[
m_Ne^{N(S-\delta)}\le |T_{N,\delta}|\le e^{N(S+\delta)}.
\tag{C6}
\]

This is an elementary state-dependent typical-subspace count. The entropy rate follows by taking N→∞ and then δ↓0; at fixed nonzero δ the rank exponent need not equal S exactly. The underlying weights and iid repetition are necessary. Atypical subspaces remain physically present but negligible for this measure. In a fixed type with Np_j integers, the exact multiplicity is N!/∏_j(Np_j)!, whose logarithm is NH(p)+O(logN) for fixed full support. These are genuine counts of specified sequences, not a number of geometric states inferred from lengths. **P**

The fully quantum AEP extends the connection to smooth conditional entropies with quantum side information under its own hypotheses; see [Tomamichel, Colbeck and Renner](https://arxiv.org/abs/0811.1221). This imported result is not needed for the elementary proof (C6), and is not asserted for arbitrary non-iid boundary ensembles. **L**

The code computes the exact binomial typical mass and log-rank for p=.2, δ=.15, N=50,200,1000, and checks both inequalities (C6). The resulting entropy is selected by the physical eigenvalue distribution. There is no geometric scale ξ in that calculation, so AEP alone cannot yield S=ηA or select η. Adding a local spectator changes those eigenvalue/counting data while preserving B's geometric service.

## C6. Sharp entropy capacity and parametrically loose bounds

If a reduced state is supported on a D-dimensional declared subspace,

\[
S(\rho)\le\ln D,\qquad
\ln D-S(\rho)=D(\rho\|I_D/D).
\tag{C7}
\]

The identity follows by expanding relative entropy. Equality holds exactly for the maximally mixed state on that subspace. If the support dimension is itself the Schmidt rank of a pure state, this is the corresponding entanglement-capacity bound. A larger ambient dimension gives a valid but potentially weaker bound. A boundary bond rank only bounds entropy after the claimed cut factorization/rank bound has actually been proved. **P**

For p=(1−ε, ε/(D−1),…,ε/(D−1)),

\[
S=h(\varepsilon)+\varepsilon\ln(D-1),\qquad\operatorname{rank}\rho=D.
\tag{C8}
\]

At fixed D, S tends to zero as ε tends to zero while the rank remains D. Taking ε=(lnD)^{-2} for large D even gives S/lnD→0. Thus equal full ordinary tensor data can coexist with a parametrically loose entropy-capacity estimate. Conversely exact uniform weights saturate the bound. The numerical examples save both regimes and the exact relative-entropy deficit.

Near saturation has a quantitative meaning: Pinsker's inequality in natural units gives ||ρ−I_D/D||₁≤√[2(lnD−S)]. This constrains the state once its entropy deficit is independently known. Rank alone supplies no such flatness. Turning lnD into ηA further requires a physical relation between available Hilbert-space capacity and reconstructed area, plus a mechanism selecting near-uniform weights. Neither step is obtained by calling a rank bound an area law.

## C7. Independent triangle species and state-counting growth

The second WP16 realization in D/H uses actual triangle species from B with an independently declared physical multiplicity d_α. For example r=(1,1,1) gives a_0=ξ²√3 and r=(2,1,1) gives a_1=ξ²√8 at the same ξ and the same attempted-use convention. The source service realizes these calibrated areas; d_α is a separately measurable boundary degeneracy, not e^{ηa_α} by definition.

For an ordered collection of distinguishable patches, disjoint union gives additive intrinsic area Σa_α. The counting theorem in D/H derives a growth exponent from the species data and the chosen statistical ensemble. Different d_α change that exponent without changing the triangles. The exponent consequently has inverse-area units and rescales when the area unit changes. It is not a universal Newton coefficient.

A disjoint collection of patches is not automatically a connected shape-matched closed surface, and its additive area is not the logarithm of a global spectral point. These two triangle species share the edge of length 2ξ, so one selected pair can be glued along that edge; arbitrary words require an explicit incidence/gluing rule if they are to represent a surface. Restrictions on gluing, statistics or indistinguishability alter the count. No three-dimensional volume or local gravitational equation is supplied by the ordered-word model. **A/P, interface to D/H**

## C8. Leading entropy rates do not control first variations

Suppose a limiting count yields S_N(q)=Nηa(q)+r_N(q), with r_N/N→0 uniformly on a macroscopic parameter region. This gives a leading entropy density, but the first-variation conclusion requires the stronger bound

\[
\sup_{\delta q\in\mathcal T,\ \|\delta q\|\le1}
|dr_N(q)[\delta q]|/N\longrightarrow0. \tag{C9}
\]

Uniform function convergence does not imply derivative convergence: r_N(q)=sin(N²q) is uniformly O(1), whereas r'_N/N=Ncos(N²q). This is a mathematical convergence control, not a newly proposed physical counting law. Exact integer counts also have threshold jumps, so a derivative requires a specified smoothing window or ensemble before a remainder bound can be stated. **P**

A physical first law additionally fixes the allowed tangent space, charges, boundary sectors and reference state. Entropy changes along directions invisible to the selected geometry obstruct an area-only law; root A develops that criterion, and E/F/G test the full quotient in the common hub model. No leading-copy theorem, AEP statement or extremal spectral formula removes these conditions.

## C9. Achieved bridge and remaining input

The positive conclusions are calibrated genuine spectral area in B; exact probability-aware communication costs; rigorous physical-count underdetermination; and state-dependent AEP/capacity statements with explicit equality and failure regimes. The independently specified species ensemble can support a restricted statistical area density, as proved in D/H. The missing stronger implication is a universal physical rule tying boundary multiplicities and weights to the same dynamical geometric resource sector, with controlled first derivatives and the correct conserved quantities. Without that additional mechanism, neither a full tensor spectrum nor a physical transport calibration determines an entropy-area coefficient.
