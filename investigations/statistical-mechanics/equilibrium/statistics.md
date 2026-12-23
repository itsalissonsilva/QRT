# A vacuum discrimination experiment sufficient for the modular response

The response that has to survive geometric reconstruction is a single linear functional of the state. One can certify its survival for an entire preparation space with **two finite discrimination experiments on reference preparations**. The first uses the native geometric instrument. The second joins two patches and forgets how their total proper area was distributed. Neither experiment uses a gravitational response to fit a coefficient. The result is sufficient; physical applicability of the experiments is a separate issue.

## The receiver and its statistical tangent

Choose a finite operational resolution and a code subspace fixed by the preparation operations, admissible energy sector and apparatus, before using the area or entropy. Let \(\mathcal M\) be restriction to the physical matter receiver and let \(\sigma=\mathcal M(\Omega)\) be its vacuum marginal on its support. A finite direct sum of matrix algebras also works, with a trace convention fixed by the physical state counting. For a pure selected vacuum and the prior completion hypotheses,
\[
 c(X)\equiv\delta_X C_M=-\delta_X S_M
       ={\rm tr}(X L),\qquad L=\mathcal M^\dagger(\log\sigma).
\]
Here \(X\) is a traceless state derivative on the input code, and \(c\) is an extensive patch response in this section. Divide by the *same* flat reference area when passing to densities. For a restricted input space one compresses \(L\) to that space. The formula uses a fixed support or an independent bound on newly opened eigenvalues. If the reference optimum has a first-order change in its maximal global entropy, that term must also be included. A finite original-energy budget within \(O(s^2)\) of a unique gapped ground state with a controlled low-temperature partition function is one justification of the displayed form.

The actual source may change a channel or the receiver. Pull both preparations back using the specified clock and native receiver identification. If some device motion has an additional state-independent expectation derivative, it must be included in the comparison, either by extending the common preparation/record or by measuring that term separately. For the matched state-minus-vacuum difference on the same moving bank, its pure vacuum-motion term cancels. An absolute moving-detector entropy has no such automatic cancellation. A state-dependent control that is supplied two different geometric answers for the two calibration runs is not a fixed measuring instrument.

In the faithful finite algebra, \({\rm tr}X L\) is independent of Hilbert-space coordinatization. It can also be recovered as the difference of two relative entropies against reference states whose log densities differ by a multiple of the modular observable. In a continuum type-III algebra the intrinsic object available for finite-energy changes is the relative modular entropy and, where defined, the vacuum modular-energy expectation. An absolute von Neumann entropy or a bounded regional \(\log\sigma\) generally does not exist there. Our test is stated at finite resolution. A scaling limit requires convergence of the physically matched observables and source responses. [Araki, *Relative Entropy of States of von Neumann Algebras*](https://www.jstage.jst.go.jp/article/kyotoms1969/11/3/11_3_809/_article/-char/en)

## First calibration experiment

Independently construct the actual geometric readout as an instrument \(\mathcal N\) with classical outcome \(a\). Its units must be set by priced transverse separations, null propagation and common clocks. The hypotheses below refer to the probability law of that measured area pointer. If the optical area is reconstructed from several mean readings by a differentiable formula, a fixed reference linearization gives a candidate pointer: randomize the component setting, record its importance-weighted local derivative and bias it by a constant if desired. The mean then has the correct *first derivative*. Preservation of discrimination by that instrument is an experimental condition, and physically summing its readings on two patches must still implement the independently determined pooled area at the chosen resolution.

Let \(\xi\) be a faithful calibration state on the same finite code. Form the following pair, for one fixed nonzero \(t\),
\[
 \xi_0=\xi,\qquad \xi_t=\exp(\log \xi+t L)/Z_t .
\]
This specifies a modular bias of the **receiver only**. The area operator enters neither calibration state. For a maximally mixed calibration code, known modular energy levels with relative populations proportional to \(e^{tL}\) suffice to construct the second state. In general this preparation would require the physical ability to implement or certify the biased ensemble. Mixing calibration states is distinct from identifying the global vacuum as faithful. All operators and both calibration states must belong to the physical code on which the claim is made.

**A calibration by ordinary randomization.** For a finite factor, the native representation gives \(\mathcal M=B(M)\otimes I_E\). The multiplicity label \(E\) is the commutant of the chosen observer's algebra. Suppose randomization of that commutant and the full tracial calibration ensemble are physically accessible in the relevant preparation sector. Choose \(t=1,\ \xi_0=I/(d_Md_E)\). Haar randomization of the commutant of the *actual vacuum* gives \(\xi_1=\sigma_M\otimes I_E/d_E\). Consequently \(\log\xi_1-\log\xi_0=L+(\log d_M)I\). If the meter operates directly on the receiver, the two states are just its uniform reference and its vacuum marginal. Both hypotheses can then be tested by independent copies and physical randomization, without knowing the eigenbasis or synthesizing modular flow. In a finite direct sum of factors with sector dimensions \(d_\alpha\) and unequal multiplicities, use a uniform *regional microstate* baseline with sector weights \(d_\alpha/\sum_\alpha d_\alpha\) and the same randomized multiplicity states in both preparations. Otherwise the relative logarithm contains a known central correction. Physical superselection or a restricted source code can forbid such randomization; one cannot infer its availability from matrix decomposition alone.

Another finite calibration uses the physical composition of purified relationships. Write a normalized purifying link as a contraction matrix \(B\) with \(BB^\dagger=\sigma_M\). If the reversed, conjugated link and a maximally entangled projection on the common multiplicity legs are available, a heralded Bell contraction produces a pure link with coefficient matrix \(BB^\dagger/\sqrt{{\rm tr}\,\sigma_M^2}\). One endpoint then has marginal \(\sigma_M^2/{\rm tr}\,\sigma_M^2\), with heralding probability \({\rm tr}\,\sigma_M^2/d_E\). Relative to the original marginal this supplies the \(t=1\) pair on the receiver itself. It is essential that the two sealed legs are matched by the physical conjugation and that this receiver supports the geometry instrument; arbitrary unrelated purifications do not implement the operation.

Write \(p_i=\mathcal N(\xi_i)\) for the area-record distributions. Compare the optimal asymptotic binary discrimination exponent using all physical code observables with the exponent using the area outcomes alone. With iid preparations, unrestricted code measurements for the first experiment and a fixed type-I error level strictly between zero and one, these are \(D(\xi_t\Vert\xi_0)\) and \(D(p_t\Vert p_0)\). Alternatively both relative entropies can be evaluated from measured density matrices and histograms. [Ogawa and Nagaoka, quantum Stein lemma](https://arxiv.org/abs/quant-ph/9906090)

**Lemma.** If these exponents coincide, put \(r(a)=\log[p_t(a)/p_0(a)]\) on the common outcome support. Then, on the entire code,
\[
    t L-\log Z_t\,I=\mathcal N^\dagger r .
\]
For the proof take \(f(\tau)=D(\tau\Vert\xi)-D(\mathcal N\tau\Vert p_0)\). Data processing gives \(f\ge0\). The faithful \(\xi_t\) is an interior minimizer with value zero. Differentiating in every traceless self-adjoint direction makes \(\log\xi_t-\log\xi-\mathcal N^\dagger r\) a multiple of the identity. Taking its mean in \(\xi_t\) gives the same relative-entropy difference, zero. This yields the identity. The proof uses one discrimination *pair* and gives the modular functional on future preparations, including coherences absent from the calibration states. It does not imply reconstruction of those preparations. Full statistical sufficiency for families of states is a stronger result. [Gao et al., sufficiency and quantum Fisher information](https://arxiv.org/abs/2302.02341)

At this stage the geometry readout determines \(c(X)=t^{-1}\sum_a r(a)\delta_Xp(a)\). The log likelihood \(r\) may be nonlinear in proper area. A change of its higher moments can then contribute even when the mean area is stationary. The second experiment tests exactly that distinction.

There is an exact restriction on applying this sufficient test to many cuts simultaneously. For \(\xi=I/d\), diagonalize \(d\,\xi_t\) with eigenvalues \(x_j\). If the common classical measuring instrument has effects \(E_z\), its output likelihood ratio is \(\sum_j \langle j|E_z|j\rangle x_j/{\rm tr}\,E_z\). The lost relative entropy is the sum of the Jensen gaps of the strictly convex function \(x\log x\) under these conditional distributions, weighted by \({\rm tr}\,E_z/d\). Zero loss forces each nonzero effect to have support on one eigenspace of \(L\). Positivity of \(E_z\) rules out off-diagonals connecting an eigenvector of zero diagonal weight. If a *single classical instrument* loses no exponent for two different modular tilts, all its effects have support on common eigenspaces of the two modular observables. Their sum is the identity, so the two observables commute on the code. Noncommuting modular generators on overlapping null regions rule out such a simultaneous sharp record on a code retaining their commutator. The per-cut discrimination trials above can use distinct settings on independent copies. A joint collection of unsharp mean readings can still determine a family of noncommuting expectation values at first order.

## Second calibration experiment

Use two physically equivalent calibration patches with independent instances of each challenge, common clock and area units. Jointly recording both meter results gives \((a,b)\). Physically pool the readings into their proper area \(a+b\) and discard the allocation. Require no loss of the reference discrimination exponent under this operation. In an actual joined receiver the first-order sewing term and preparation slack must also be tested; its statistics need not be a product merely because the calibration copies can be prepared independently.

Indeed, by the classical chain rule the lost exponent is
\[
 \sum_z p_t^{*2}(z)\,
 D\big(p_t^{\otimes2}(a,b\mid a+b=z)\,\Vert\,
       p_0^{\otimes2}(a,b\mid a+b=z)\big).
\]
Zero loss says the conditional allocations given the total agree for the two finite challenges. Hence \(r(a)+r(b)\) is constant for each sum. Suppose all bins \(a_j=a_0+j\Delta,\ j=0,\ldots,m\), have positive probability, \(m\ge1\). Comparing \((a_j,a_1)\) and \((a_{j+1},a_0)\) gives \(r_{j+1}-r_j=r_1-r_0\). Thus
\[
 r(a)=r(a_0)+\beta(a-a_0),\qquad
 \eta=\frac{\beta}{t}
      =\frac{1}{t\Delta}\log\frac{p_t(a_1)p_0(a_0)}{p_0(a_1)p_t(a_0)} .
\]
The inference is exact on an interval of equally spaced outcomes. For other supports one needs a connected set of physical equal-sum decompositions that enforces affinity, or an independently justified continuous measurable additive limit. A sparse record can preserve allocation information just by uniquely encoding it in a total. With unlike patches on the same spacing, comparisons \((a_{j+1},b_l)\) versus \((a_j,b_{l+1})\) equate their slopes. An interconnected set of such mixed-patch tests is necessary to transfer one calibration across frame, direction, location and scale by this argument. Nothing in positivity of relative entropy forces \(\beta/t>0\); its sign must be independently read from the oriented calibration.

**Conclusion.** For all physical state variations on the code, both exponents together imply
\[
 \delta C_M=\eta\,\delta\mathbb E_{\mathcal N}[a] .
\]
The proof establishes the desired functional identity from losslessness under two independently specified physical operations. It tests a *stronger* feature than linear equality. For example, a symmetric bit-flip error on a binary geometric meter rescales its mean slope by \(1-2e\), so a constant entropy-to-area ratio can survive, while the sufficient discrimination condition fails strictly. Failure of this protocol therefore cannot exclude a weaker physical realization of the relational equation.

## Quantitative and regulator qualifications

Let the single-patch lost exponent be \(\epsilon\) and \(\lambda=\lambda_{\min}(\xi_t)>0\). For any traceless self-adjoint \(X\) and \(u>0\) with \(u\|X\|_{\rm op}\le\lambda/2\),
\[
 \big|{\rm tr}\,X(tL-\mathcal N^\dagger r)\big|
 \ \le\ \epsilon/u+u\|X\|_2^2/\lambda .
\]
To prove it vary \(f\) at \(\xi_t\) in both directions by \(uX\). Its second derivative is bounded above by that of the input relative entropy. Along this segment the logarithmic derivative has Hilbert–Schmidt norm bound \(2/\lambda\), by the resolvent formula. Taylor's upper estimate together with \(f\ge0\) gives the inequality. For sufficiently small \(\epsilon\) this yields \(2\|X\|_2\sqrt{\epsilon/\lambda}\). The factor \(1/|t|\) is required for the estimate on \(c\).

If pooling loses \(\epsilon_2\), the conditional contribution for any total \(z\) has divergence \(\le\epsilon_2/p_t^{*2}(z)\). If conditional probabilities under *both* calibrants exceed \(\alpha>0\) on the particular bins being compared, Pinsker's inequality gives
\[
 |(r_i+r_j)-(r_k+r_l)|
 \le (2/\alpha)\sqrt{\epsilon_2/[2p_t^{*2}(z)]},\qquad
 a_i+a_j=a_k+a_l=z .
\]
Telescoping gives a finite-bin bound on departure from an affine score. Tiny-probability totals and a collapsing input eigenvalue can make both estimates weak. A fixed-accuracy discrimination trial at each UV cutoff is insufficient for a continuum theorem. Uniform source-bounded estimates or a local modular-algebra proof are needed.

## A physical finite example separating the two tests

Take \(m\) equivalent material ports. An occupied port blocks transmission and a vacant port transmits one binary quantum label in the parallel service, under a challenge that uses every available port once. At fixed port density this gives an independently counted transmitting cross-section \(a=m-n\), in units of one port. A nondemolition parallel capacity query records \(a\). Draw the joint material and reservoir occupations uniformly at fixed total charge \(Q\) on \(m+R\) slots, or purify this state with an exterior register. The probability of a particular material configuration with \(n\) occupied slots is
\[
 \sigma_n={\binom{R}{Q-n}}/{\binom{R+m}{Q}}.
\]
The local state-counting law follows from the physical charge budget. The degenerate configurations with the same transmitting area have equal probability even at finite \(R\). Relative to \(\xi=I/2^m\), the first discrimination experiment loses zero exactly, because \(r(a)=t\log\sigma_{m-a}+\mathrm{const}\). Its adjacent slope is \(t\log[(R-Q+m-a)/(Q-m+a+1)]\), which depends on the area bin. The pooled experiment therefore loses information at finite \(R\). At fixed \(m\) and filling \(f=Q/(m+R)\), the reservoir limit yields the faithful Bernoulli marginal \(\sigma_n=f^n(1-f)^{m-n}\), with \(\eta=\log[(1-f)/f]\) per unit transmitting cross-section. For \(0<f<1/2\) the coefficient is positive. Tensor-product equilibrium cells realize the limiting marginal at finite \(m\). One may, for example, purify each cell with a local partner and use a gapped sum of projectors onto the complement of its paired vacuum to supply a finite completion budget. A smooth purification of each tested marginal then has \(O(s^2)\) original excess energy, ensuring the matter-conditioned first variation. This benchmark validates the statistical mechanism for this specific parallel service. Its optical Jacobi geometry and Lorentzian modular stress have not been established.

For four material ports at \(f=1/4\) and \(t=0.7\), the pooled exponent loss is \(0.00257953\) nats at \(R=28\), \(0.00000214423\) at \(R=1020\), and zero analytically for the product marginal. A held-out full-matrix perturbation changes both the occupation weights and coherences between counts. The constant product coefficient \(\log 3\) predicts its completion derivative to \(3.73\times10^{-10}\) in the finite difference. The corresponding finite-reservoir discrepancies are \(0.15995\) and \(0.00413\). Degenerate-sector permutations and many first-order coherences remain invisible to the meter. The supplied bit-flip test separately verifies that exponent loss can occur even when the entire *linear* ratio survives. [Reproducible calculation](discrimination.py) · [Numerical records](discrimination.json)

This supplements the earlier optimal-lift calculation, which certifies a preparation from matter controls and the original energy, and the earlier patch theorem, which derived an area form from reversible transport of all compatible exteriors at equal strain. Here the challenge need preserve only the discrimination exponent of two reference inputs under specific operations. Establishing this property, or a weaker sufficient property, on common relativistic receivers with independent scalar and traceless stresses remains a physical question.
