# Operational modular reconstruction and curvature-lapse certification

**Focused research draft, 28 November 2026.** No submission or historical-priority claim. Companion proofs, access assumptions and reproducible data are in WP13C and WP13E. This note isolates the explicit reconstruction and certification results; it does not propose a completed theory of emergent gravity.

## Abstract

Scalar relative modular moments do not determine modular operators in a physical observable frame. We give a finite experimental access model that does: coherent contraction instruments applied to one fixed state pair produce an informationally complete family of quadratic forms of its relative modular operator. Controlled copy permutations and a finite characteristic-polynomial inverse remove the need for prior denominator eigenvectors. Known left and right algebra actions then determine the conditional physical states, their modular flows and relative cocycle; central probabilities require separate counts. We also give an independent certification criterion for using an inferred modular lapse to weight a spatial curvature measure. Its defect is exactly a bulk scalar-curvature-adjoint error plus boundary errors. Synthetic finite experiments recover a chain's low-energy lapse but exhibit a rank-deficient three-dimensional response fit with nearly zero validation error and an order-one defect for its nonunique least-norm representative. The results identify concrete operational additions to scalar spectral data and prevent response fitting from being mistaken for gravitational equilibrium.

## 1. Problem and prior ingredients

For faithful densities on \(M_d\), let \(\Delta_{\sigma|\rho}=L_\sigma R_{\rho^{-1}}\). The scalar Petz family is its spectral measure in one vector \(\rho^{1/2}\). If \(\rho=\sigma\), every member of that scalar family equals one, while the physical modular operator can have nontrivial eigenvalue ratios. Thus even complete scalar data cannot recover the labelled operator.

General operator-labelled quasi-entropies already appear in [Petz](https://math.bme.hu/~petz/pdf/32quasi.pdf); controlled copy shifts are established measurement primitives in [Ekert et al.](https://arxiv.org/html/quant-ph/0203016). The instrument construction and reconstruction below combine those ingredients with explicit success accounting, gauge access and standard-bimodule factorization. They are not asserted to be historically unprecedented tomography mathematics.

The connection to tensor resource geometry is deliberately limited. For the appropriate square-unitary Choi/erasure pair, \(\overline D_\alpha=\log(d_Ie_J/d)+S_{2-\alpha}(\tau)\); at \(\alpha=2\) the entropy term is the logarithm of a genuine flattening-rank point. Enriching the operational data beyond this scalar correspondence is the purpose of the construction. No claim is made that every Strassen point is a modular moment or that the new probe measurements are themselves ordinary Strassen homomorphisms.

## 2. Fixed-target operational reconstruction

Assume reproducible copies of faithful \(\rho,\sigma\), a known finite observable algebra with labelled operator basis, specified coherent contractions and recorded binary flags. For a Hilbert–Schmidt normalized operator V, use Kraus operators

\[
K_s=V^\dagger,\qquad K_f=(I-VV^\dagger)^{1/2}.
\]

Their completeness follows from \(\|V\|_{op}\le1\). The unnormalized success state is \(\tau_V=V^\dagger\sigma V\). Assign zero to failed trials and measure \(\rho^{-1}\) on successful trials when that observable has been independently calibrated. The unconditional expectation is

\[
q(V)=\operatorname{Tr}\tau_V\rho^{-1}=\langle V,\Delta_{\sigma|\rho}V\rangle.\tag{1}
\]

The physical preparation is \(\tau_V/\operatorname{Tr}\tau_V\); V is not claimed to be a density matrix. Every form in (1) has the same target operator. Changing the target to the relative modular operator of the postselected state would invalidate this reconstruction.

For an orthonormal operator basis \(E_a\), use \(E_a\), \((E_a+E_b)/\sqrt2\), and \((E_a+iE_b)/\sqrt2\). There are n² probes for accessible operator dimension n. With \(M_{ab}=\langle E_a,\Delta E_b\rangle\),

\[
M_{aa}=q_a,\quad\Re M_{ab}=q_{ab}^{+}-(q_a+q_b)/2,
\quad\Im M_{ab}=(q_a+q_b)/2-q_{ab}^{i}.\tag{2}
\]

Equations (1–2) prove physical accessibility and informational completeness under the access model. Classical randomization of two filters does not replace their coherent combination. Under a superselection rule, every V must belong to the allowed algebra; forbidden cross-sector directions remain unreconstructed.

### Copy-only implementation

Measure \(t_k=\operatorname{Tr}\rho^k\) for \(2\le k\le d\). Newton identities determine characteristic coefficients \(e_j\). Faithfulness gives \(e_d=\det\rho>0\), and Cayley–Hamilton gives

\[
\rho^{-1}=\sum_{k=0}^{d-1}(-1)^k\frac{e_{d-1-k}}{e_d}\rho^k.\tag{3}
\]

A controlled cyclic permutation on the successful register and k untouched copies of \(\rho\) measures \(\operatorname{Tr}(\tau_V\rho^k)\), with failure scored zero. Each outcome is bounded; its real expectation suffices. Consequently (3) implements every q(V) using at most d copies in a trial and at most \((d-1)+dn^2\) scalar setting types. Controlled fermionic register permutations must retain the correct parity bookkeeping; their availability is an explicit control hypothesis.

This proves an exact finite-setting theorem at the level of expectation values. Arbitrary accuracy can require arbitrarily many trials. In particular, the determinant denominator and the inverse-polynomial coefficients expose poor conditioning instead of concealing it in an assumed measurement of an unknown modular operator.

### Extraction of physical modular data

In labelled row-vectorized matrix units,

\[
M_{(i,j),(k,l)}=\sigma_{ik}(\rho^{-1})_{lj}.
\]

Thus \(A_{jl}=\sum_iM_{(i,j),(i,l)}=(\rho^{-1})_{lj}\), while \(B_{ik}=\sum_jM_{(i,j),(k,j)}=\sigma_{ik}\operatorname{Tr}\rho^{-1}\). Therefore

\[
\rho=(A^T)^{-1},\qquad\sigma=B/\operatorname{Tr}B.\tag{4}
\]

For \(\bigoplus_q M_{d_q}\), write block states \(p_q\widehat\rho_q\), \(s_q\widehat\sigma_q\). Formula (4) applied blockwise gives normalized conditional states and \(s_q/p_q\), not in general the absolute probabilities. These determine the block physical flows \(a\mapsto\rho^{it}a\rho^{-it}\) and cocycle \(\sigma^{it}\rho^{-it}\). Sector counting supplies absolute entropy weights when needed. The standard algebra actions and their labels are necessary; an unordered operator spectrum does not supply the partial supertraces. Relative positions of different regional algebras still require calibrated common embeddings.

If each quadratic form in (2) has error at most \(\varepsilon\), then \(\|\widehat M-M\|_F\le\sqrt{8n^2-7n}\,\varepsilon\). If \(\rho\ge mI\), the calibrated-inverse trial range is \([0,1/m]\); Hoeffding bounds show the expected \(m^{-2}\) sampling dependence. The copy-only protocol also propagates determinant/coefficient uncertainty. Spectral projectors require separated clusters, and logarithms/flows require certified positive estimates. Low-sample indefinite estimates cannot be used as physical modular generators.

## 3. Independent curvature-lapse certification

Let a fixed physical-energy convention yield response operators \(E[f_j]\), and let independent preparations measure modular responses y and energy-response design M. Full column rank identifies coefficients within the chosen ansatz or its least-squares projection. It does not identify a unique physical lapse in the presence of an arbitrary unknown nonlocal remainder. Held-out responses only validate the measured response sector.

Suppose independently reconstructed spatial data give a Euclidean three-ball B of radius \(\ell\). For a smooth metric variation \(\gamma\),

\[
DR[\gamma]=\partial_i\partial_j\gamma_{ij}-\Delta\operatorname{tr}\gamma,
\qquad DR^*w=\operatorname{Hess}w-g\Delta w.
\]

The lapse \(w_\ell=(\ell^2-r^2)/(2\ell)\) is uniquely fixed by \(DR^*w=2g/\ell\), \(w|_\partial=0\), \(\partial_nw=-1\). Trace the adjoint equation to find \(\operatorname{Hess}w=-g/\ell\); integrating and imposing spherical boundary data proves uniqueness. Its geometric and conformal roles are established in [Casini–Huerta–Myers](https://arxiv.org/pdf/1102.0440) and [Jacobson–Visser](https://arxiv.org/html/1812.01596v3), and are not new claims here.

For any independently estimated Dirichlet lapse w, integration by parts yields

\[
\begin{split}
\delta A-\frac2\ell\delta V+\frac12\int_BwDR[\gamma]
={}&\frac12\int_B\gamma:(DR^*w-2g/\ell)\\
&+\frac12\int_{\partial B}(\partial_nw+1)(\operatorname{tr}\gamma-\gamma_{nn}).
\end{split}\tag{5}
\]

The full Green identity adds boundary derivative terms if w is not Dirichlet. Equation (5) gives an error bound by Cauchy–Schwarz and shows why interior response agreement does not certify the area coefficient. Testing all compactly supported perturbations is sensitive to the bulk defect; arbitrary boundary traces test the boundary normalization.

Even matching two curvature profiles leaves a lapse ambiguity. The nonzero polynomial \(v(s)=5/21-(10/9)s^2+s^4\) integrates to zero against radial volume moments 1 and r². It can evade those two response tests while failing the boundary and adjoint requirements. This is an explicit finite-probe obstruction.

If independent shared-label resource prices determine compatible Euclidean simplices and their curvature measure, a certified lapse selects

\[
\mathcal S_{{\rm spec},a}[w]=\frac1{2\pi}\sum_{e\,\mathrm{int}}\epsilon_e\int_e w\,ds.
\]

With controlled first-variation convergence, (5) yields the conditional weighted area identity. A whole spectral fiber suffices when its required shared-label values agree. The weighting is a curvature-measure observable, not a new spectral point, and the physical price-selection antecedent cannot be replaced by a Euclidean existence theorem.

## 4. Reproducible finite evidence and failure tests

The adjacent two-site region of the half-filled chain has physical neutral algebra \(M_1\oplus M_2\oplus M_1\), hence n=6. A number-preserving phase intervention plus twirl supplies the second state. Thirty-six ideal Kraus probes reconstruct the unchanged relative modular operator with Frobenius error \(6.9\times10^{-15}\). With 200,000 simulated trials per calibrated probe the relative error is about 0.825%. The 147-setting copy-only construction is far less efficient: a simulated 200 million trials per setting still gives about 11.9% error in this example. All are synthetic records with supplied controls, not laboratory observations.

Using the same free-fermion family, physical hopping is calibrated without state/modular data. Regional covariance determines k independently. A free three-coefficient radial fit approaches the chain's parabolic lapse on low-energy response spaces; at 32 sites its held-out relative error is 0.138%, while the full-matrix error is 5.21%. A thermal state of the identical H has a different lapse.

A coarse three-dimensional Wilson–Dirac region with 123 sites provides a stronger caution. Restricting to twelve physical-H modes gives held-out response error near \(10^{-10}\), but the response design has rank two for three coefficients. The lapse is not identifiable; a least-norm representative has curvature-adjoint RMS defect approximately one. The full-rank 24- and 36-mode windows also fail geometric certification. These results distinguish successful prediction of held-out responses, parameter identifiability, and physical geometric interpretation. They do not falsify the continuum conformal-ball theorem, whose hypotheses are not realized by these coarse local fits.

The package additionally proves that a central entropy decomposition and exact relative-entropy recovery do not force fixed-volume stationarity. A constrained Gibbs maximum is obtained under independently fixed charges and actual edge multiplicities, but no mechanism makes the tested vacuum obey gravitational generalized-entropy stationarity. No gravitational coupling is fitted to these failures.

## 5. Conclusion and scope

Enriched operational measurements can recover finite physical modular data that scalar spectral moments lose. Independently estimated modular weights can be subjected to an exact curvature-adjoint and boundary test. Neither result supplies regional algebra positions, a common-standard microscopic continuum limit, vacuum-selected three-dimensional spectral prices, or a nontrivial coupled geometry–matter equilibrium domain. Those remain required physical constructions. The accompanying package contains complete derivations, source-access records, raw synthetic measurements, negative controls and offline reproduction instructions.
