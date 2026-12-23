# When does regional composition force an area response?

The candidate principle concerns **reversible operations on the set of physical exterior completions**. In its finite formulation, it asks whether joining adjacent pieces of an aperture loses statistical information and whether regional preparations that induce the same local strain on spectral rods can be transported into one another. It makes no use of a curvature susceptibility. Below are an exact information identity, a sufficient theorem for an area derivative, and a check that can be performed on the existing BCC data. The theorem specifies additional physical hypotheses about the vacuum.

## 1. The statistical cost of joining patches

Use a finite regulator, natural logarithms and a consistent tensor factorization (or resolve classical common seam labels first). Write \(P_i=M_i E_i\), where \(M_i\) is the actual matter receiver and \(E_i\) is the assigned piece of its exterior. Retain a prescribed, possibly entangled joint matter state \(r_{12}\). Let the feasible completions of the union be \(\mathcal F_{12}(r_{12})\). The nonempty compact local sets \(\mathcal F_i(r_i)\) contain its restrictions. All budgets and the assignment of registers are selected physically before measuring entropy. In particular, dividing a global energy budget into two independently adjustable regional budgets requires justification. Let \(C_i=\max_{\mathcal F_i} S(E_i|M_i)\) and \(C_{12}=\max_{\mathcal F_{12}} S(E_1E_2|M_1M_2)\).

For any feasible \(\sigma\) the exact identity
\[
 \sum_i S_\sigma(E_i|M_i)-S_\sigma(E_1E_2|M_1M_2)
 =I_\sigma(P_1:P_2)-I_r(M_1:M_2)=L(\sigma)\ge0
\]
follows by expanding the entropies and applying data processing to the two local traces. Consequently
\[
 C_1+C_2-C_{12}
 =\min_{\sigma\in\mathcal F_{12}}
 \Big[\sum_i\big(C_i-S_{\sigma_i}(E_i|M_i)\big)+L(\sigma)\Big]\ge0 .
\]
Each term has an operationally distinct origin. A local optimum may be unavailable in the joint preparation. Even when both local optima occur, independently discarding their exteriors may erase correlations across the seam.

On faithful supports equality holds exactly when a jointly feasible extension attains both local maxima and has \(L=0\). The latter condition has a constructive test. Given candidate local optima \(\sigma_i\), form their individual Petz maps
\[
 \mathcal R_i(X)=\sigma_i^{1/2}
 \big[(r_i^{-1/2}X r_i^{-1/2})\otimes 1_{E_i}\big]\sigma_i^{1/2}
\]
in the order \(M_i,E_i\). Form \(\widehat\sigma=(\mathcal R_1\otimes\mathcal R_2)(r_{12})\). Check its global feasibility, including the prescribed joint marginal. If it passes, data processing in both directions forces equality. Conversely every saturating joint extension is obtained this way from its own marginals. The proof uses equality in monotonicity for relative entropy with reference \(\sigma_1\otimes\sigma_2\). Matter correlations may be present from the outset. A recovery **channel** as a matrix identity is distinct from a recovery **operation** implementable by the native apparatus; physical reversibility requires the latter. [Petz's equality theorem](https://arxiv.org/abs/quant-ph/0209053)

For \(n\) patches replace mutual information by total correlation \(\sum_i S(P_i)-S(P_1\cdots P_n)\) and similarly for matter. The same result follows, including the product of the local recovery maps. Saturating separately chosen pair tests does not certify one globally feasible extension. At a reference that saturates the joint bound, its nonnegative deficit has zero first derivative on a two-sided differentiable admissible path. This yields additivity of **first variations** even when exact recoverability at finite displacement fails. At a cusp, or for a one-sided change of support, this conclusion requires its own estimate. Exact saturation is sufficient. A nonzero reference deficit may also have zero slope on a specified orbit.

A check on overstrong recovery axioms is immediate. If a single channel \(\mathcal R:M\to ME\) recovers the matter input unchanged after tracing \(E\) for every density operator of a full matrix factor, then \(\mathcal R(X)=X\otimes\tau_E\) for a fixed \(\tau_E\). Indeed, its normalized Choi state has the pure maximally entangled identity-channel Choi marginal. Every positive extension of that pure state factors. This forbids recording arbitrary quantum matter states without disturbance. The reference-state test above asks much less.

## 2. From additivity to the area element

Here is one sufficient local version of regional composition. It gives a constitutive statement that could fail in a vacuum with a material cut density. It is stated at first order so that a constant vacuum seam entropy need not vanish.

1. **Joining.** The difference of the matter-conditioned exterior capacities has zero first derivative under subdivision of a physical boundary patch. One sufficient certificate is a shared feasible optimizer and recovery at the reference as above. Any preparation registers omitted from the patches must have a separately established zero first variation, for example a bulk contribution proved to depend only on the fixed volume. Edges, corners and central seam records are accounted for once.
2. **Transport.** Translated small planar patches in a proper orthonormal frame have equivalent preparation and completion operations. A uniform intrinsic strain \(u_{ab}=\delta\gamma_{ab}\) of their independently measured two-metric defines a differentiable transport of their matter receivers and feasible extensions. Realizations of the same local strain are interconvertible to first order by reversible physical operations respecting those receivers, budgets and their conditional entropy. Native rotations in the plane are implemented this way as well. Equivalence can be certified by channels and their inverses on the prescribed state families, including their action on the matter record. Matching two measured entropy numbers, or matching the two matter velocities, does not certify it.
3. **Local limit.** For a constant planar strain the response is a locally finite, regular signed patch measure once subdivided. Smooth strain fields are limits of such patchwise-constant strains with a vanishing total first-variation error. For a curved cut this includes any residual dependence on hinges, ambient curvature, cut motion and on the state at fixed intrinsic first metric. For different spatial normals and observers the planar calibration has a common value only if their independently normalized operations intertwine the same preparation and completion problem.

The second hypothesis has physical content independent of the area equation. A preparation can change conditional weights, a seam charge, or the allowed exterior extensions with every rod fixed. The required reversible transport would fail. The third is a scale and regularity hypothesis. On a discrete fixed lattice it generally requires a specified continuum or coarse-graining limit. A proof at fixed triangulation, followed only by pointwise convergence of its unvaried areas, is insufficient.

**Proposition.** Under these hypotheses, in two spatial boundary dimensions, the matter-conditioned exterior response at fixed proper bulk volume is
\[
 DC_M[B]=\eta\, DA_B|_V,\qquad
 DA_B=\frac12\int_{\partial B}\gamma^{ab}\delta\gamma_{ab}\,dA
\]
in transported coordinates. Here \(\eta\) is fixed by one flat infinitesimal aperture strain with the **matter receiver** and at the same proper resolution. Existence of an invariant scalar measure does not determine its sign, magnitude, or nonvanishing.

**Proof.** Fix a strain \(u\) constant in proper planar coordinates. By joining, homogeneity and regularity, its response \(\mu_u(P)\) to a patch \(P\) is a translation-invariant, locally finite signed measure. Subdivide a unit square into \(n^2\) congruent squares and tile rectangles with rational side lengths. For such a rectangle \(\mu_u(P)=|P|\mu_u([0,1]^2)\). Continuity and uniqueness of finite signed measures extend this identity to bounded Borel patches in the plane. The coefficient is linear in \(u\) by differentiability. Rotation invariance of a linear functional on symmetric two-tensors in dimension two forces it to be \((\eta/2)\operatorname{tr}u\). Thus a trace-free strain contributes zero and a biaxial dilation fixes \(\eta\) using a rod and an independent entropy reading. Patchwise integration and the stated limit give the displayed formula. Normals with different native calibrations give \(\eta(x,n)\) instead until their transport is proved. A moving boundary must be included in the pulled-back metric and receiver. This argument derives the form of the area derivative without selecting an energy response or specifying a microscopic entropy per bond. \(\square\)

An independent local test distinguishes this proposition from an imposed area law. Measure whether the same local recovery intertwiners work under a subdivision and under **two distinct physical preparations** that give identical first variations of the induced patch metric. Vary joint seam data while holding the one-link rod readings fixed. A calculation of the entropy density on a single stretching protocol cannot substitute for these tests.

Curvature sensitivity is a separate issue. An additive surface term \(\lambda\int_{\partial B}R^{(3)}\,dA\) can vanish in every exactly flat planar calibration while contributing to a curved ball at first order about flat space through \(\int_{\partial B}\delta R^{(3)}\,dA\). Neither ordinary planar isotropy nor additivity forbids it. The local-limit/transport hypothesis has to bound or compute such terms on the relevant scales. No flat calibration is a proof of that bound.

## 3. What the existing vacuum says about local recovery

We calculated the information loss \(L\) for neighboring stations 0 and 1 in the previously studied four-station BCC vacuum. Each \(P_i\) here comprises one retained Wilson spin copy and its station frame. \(M_i\) retains its matter only. These are two adjacent **pieces** of the previous system. They do not exhaust the exterior of a macroscopic ball. The loss tests a necessary condition for reconstructing the given station-pair reference by independent local recovery from its matter state.

| Angular grid | Coupling | \(I(P_0:P_1)-I(M_0:M_1)\), nats | Derivative under the station-0 clock pulse |
|---:|---:|---:|---:|
| 3 | 0 | \(0\) to roundoff | \(0\) to roundoff |
| 3 | 0.25 | 1.086598 | 0.001282 |
| 5 | 0.25 | 1.160753 | 0.007318 |
| 7 | 0.25 | 1.073446 | 0.006554 |
| 9 | 0.25 | 1.072198 | 0.006535 |

We recalculated the three-angle wavefunction and applied the actual product of its two Petz maps. The output has the two correct one-station marginals. Its joint matter marginal is within \(1.67\times10^{-6}\) in trace distance of the prescribed matter state, yet its joint matter-and-frame state is **0.661345** in trace distance from the original. Thus matching the one-station records and nearly matching their matter correlation can miss substantial information across the frame seam. The information loss computed from the regenerated state agrees with the archived entropy combination to \(10^{-12}\). A centered finite clock pulse checks its nonzero derivative. The higher angular grids use the archived entropies and modular slopes, with station reflection at half flux. Two finite-matrix algebra controls check exact recovery and an independent entangled pair of frame registers. [Check and inputs](sewing_check.py) · [Numerical record](sewing_check.json)

If a physically relevant optimizer is this same state on the pair, this particular factorization fails the zero-loss reference test. Discarding additional exterior variables on either side can only decrease the full mutual information, so the observed loss lower-bounds it for any extension of this pair that adds variables locally with the same matter receivers. The number in the table is the information term of the **given** state; minimizing over alternative feasible global extensions can instead select a different state. It is neither the value of that optimization nor a no-go theorem for larger patches or a shared seam record. Conditioning on a seam record changes the receiver and its measure; both must be specified before such a test.

