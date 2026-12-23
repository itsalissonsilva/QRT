# Asymptotic Resource Constraints on Modular Symmetry

## Fixed-party rigidity, covariant underdetermination, and regional calibration

WP-M2 theoretical working manuscript — 28 November 2026. Prepared for internal review; no submission or historical priority claim.

### Abstract

We examine whether an independently defined quantum resource structure can constrain modular transformations before a spacetime interpretation is supplied. For a faithful state on a finite bipartite physical Hilbert space, we prove that preservation of all product preparations by its physical modular unitary group is equivalent to factorization of the reference state. A unital action on the genuine tensor-restriction resource semiring implies this preservation. A correlated two-qubit Gibbs reference gives an explicit spectral-rank witness excluding generic modular times. The theorem distinguishes physical inner implementers from standard-form modular unitaries. Conversely, covariant transport of both parties and free operations by definition imposes no restriction on a prescribed transformation group, and complete spectral data cannot remove transformations in an invisible resource kernel. We also give a compatible regional normalization scheme that repairs the use of bounded finite-party prices on unbounded sections. These results constrain a proposed algebraic emergence programme but do not derive Lorentz symmetry, a physical spacetime manifold or bounded modular localization.

### 1. The question before geometry

Tomita–Takesaki theory assigns modular data to an algebra and a faithful standard reference. A resource theory assigns conversion relations to explicitly accessible preparations and operations. Neither assignment alone says that a modular transformation preserves physical resource conversion. In particular, a global unitary can be an automorphism of the observable algebra while entangling previously independent physical laboratories.

We use a typed operational structure with accessible algebras, one reference representation and an independently specified preparation resource sector. No manifold, wedge, null coordinate, preferred spatial section or Poincare representation is assumed in the rigidity theorem. The relevant resource sector consists of finite bipartite tensors, coherent block sums, grouped tensor products and local linear restriction. It has genuine spectral points; the matrix-rank point alone will be enough for the principal obstruction. The physical implementation of local restrictions may have a nonzero success probability; ordinary restriction deliberately forgets that probability.

The mathematical background of product-preserver classification is classical; [Gesmundo–Han–Lovitz](https://arxiv.org/html/2407.16767v2), Proposition 2.2 and Theorem 8.2, provide explicit modern formulations. We give a direct infinitesimal proof of exactly what is needed. The new contribution claimed here is a precise application and obstruction within this research programme; its historical originality has not been established.

### 2. A local-generator criterion

**Lemma 1.** Let A,B be finite complex Hilbert spaces of dimensions at least two and H self-adjoint on A tensor B. The following conditions are equivalent:

1. exp(itH) preserves every product vector for every real t.
2. H=H_A tensor 1+1 tensor H_B for self-adjoint H_A,H_B.
3. For every unit a,b, the projection of H(a tensor b) onto a-perp tensor b-perp vanishes.

**Proof.** The tangent space to nonzero product tensors at a tensor b is A tensor b+a tensor B. Differentiating condition 1 gives condition 3. Choose orthonormal bases e_i,f_j. For k different from i, apply condition 3 to e_i tensor b with arbitrary b. The off-diagonal block H_ki on B sends every b to a scalar multiple of b, so it is a scalar multiple of the identity. The same argument with A and B exchanged gives scalar off-diagonal B blocks. Hermiticity makes these coefficients compatible with self-adjoint local matrices.

Subtract these local off-diagonal matrices. The remaining H is diagonal with real entries h_ij. Condition 3 on (e_i+e_k) tensor(f_j+f_l), paired with (e_i-e_k) tensor(f_j-f_l), gives h_ij-h_il-h_kj+h_kl=0. Therefore h_ij=h_i1+h_1j-h_11, a sum of a row term and a column term. This proves condition 2. Its two summands commute, and their exponential factorizes, proving condition 1. QED.

The lemma requires no resource theory and no modular theorem. It is finite-dimensional linear algebra on an independently fixed physical factorization.

### 3. Modular-resource rigidity

Let rho be a strictly positive trace-one density matrix on A tensor B. Its modular automorphism of the physical full matrix algebra is

\[
\sigma_t(X)=\rho^{it}X\rho^{-it}.
\]

**Theorem 2.** Suppose the physical unitary lift rho^(it), up to scalar phase, preserves all product preparations for every real t. Then rho=rho_A tensor rho_B. Conversely a product reference has local modular lifts. In particular, any action of these physical lifts on the full fixed-party tensor resource sector that preserves the unit and both directions of conversion forces this factorization.

**Proof.** Apply Lemma 1 to H=log rho. The resulting local-sum form exponentiates to exp(H_A) tensor exp(H_B). Trace normalization gives the product density matrices. Conversely functional calculus on a product gives rho^(it)=rho_A^(it) tensor rho_B^(it).

For the resource assertion, every nonzero product preparation is mutually restrictable with the unit. A unital order automorphism preserves this equivalence. In a bipartite tensor format, mutual restriction with the unit is exactly rank one: rank cannot increase under local linear maps, and every rank-one tensor is a product. Thus the resource action implies the first premise. QED.

A fixed finite tensor format is not itself a semiring. The claimed action must extend consistently to coherent sums, tensor powers and the relevant dimensions. The proof only uses its necessary unit-preservation consequence; it never fabricates an action on variable formats from one unitary matrix.

In the standard Hilbert–Schmidt representation, Omega=rho^(1/2) and Delta^(it)(X)=rho^(it)Xrho^(-it). Delta fixes Omega. The physical preparation vector psi in A tensor B belongs to a different Hilbert space than this standard vector. The theorem concerns a specified physical lift of the algebra automorphism. Confusing the two representations would invalidate the physical claim.

**Assumption accounting.** Q: finite quantum tensor mathematics, faithful density and modular functional calculus. P: the accessible bipartition, preparation class, local restriction convention and physical inner lift. D: the hypothesized genuine resource action. G: none. U: no hidden premise in the implication, but whether a candidate phase has the required action is an independent physical test. The conclusion is restricted to the stated finite fixed-party setting.

### 4. A genuine spectral exclusion

Set rho=exp(beta Z tensor Z)/(4 cosh beta), beta nonzero. This can be independently prepared as a Gibbs reference for the specified two-qubit interaction. It is faithful, has maximally mixed local marginals and nonzero correlation tanh beta. The physical modular lift maps |++>, up to phase, to a vector with coefficient matrix

\[
\frac12\begin{pmatrix}e^{i\theta}&e^{-i\theta}\\e^{-i\theta}&e^{i\theta}\end{pmatrix},
\qquad\theta=\beta t.
\]

Its determinant is (i/2)sin(2 theta). The input's flattening rank is one, while the output's rank is two unless theta belongs to (pi/2)Z. Matrix rank is a normalized additive and multiplicative restriction monotone on the bipartite tensor semiring, so this is a genuine spectral witness. At the exceptional times the lift is proportional to 1 or Z tensor Z, hence local. The resource-compatible times are exactly a discrete subgroup for this example.

No spacetime geometry enters this exclusion. Nor does it construct a proper common-standard finite inclusion: such inclusions are impossible by a separate dimension argument. The example is a test of compatibility, not an incomplete lattice spacetime being relabeled as a success.

For approximate tests define

\[
\epsilon(H)=\sup_{\|a\|=\|b\|=1}
\|((1-aa^*)\otimes(1-bb^*))H(a\otimes b)\|.
\]

Lemma 1 identifies its kernel with local-sum generators. Finite-dimensional norm equivalence therefore gives a dimension-dependent bound dist(H,local sums)<=c epsilon(H). This controls infinitesimal transverse amplitude. It does not control exact tensor rank continuously; the determinant example shows the discontinuity at arbitrarily small times.

### 5. Covariance and its limits

Define a compatible symmetry as a triple consisting of a unitary/antiunitary implementation, an automorphism of the independently specified operational structure and an order-semiring automorphism phi, with commuting realization diagrams. Restrict the implementation to the modularly generated group. This replaces an intersection of groups acting on unrelated spaces by a common action.

Every such phi induces a homeomorphism of the genuine spectrum, F -> F composed with phi^(-1). If shared labels are relabeled, the fibers transform covariantly. This follows directly from the semiring/order axioms and pointwise topology. Strassen duality identifies the kernel invisible to all points with transformations that preserve every resource's asymptotic equivalence class. It does not remove operationally distinguishable internal actions.

**Proposition 3.** Covariant resource transport alone does not select a symmetry group if both accessible parties and free processes are defined by transport.

**Proof.** For any prescribed unitary group K and initial presentation P, introduce presentations P_g=gP. Declare preparations g psi, constructors transported by g, and free maps g L g^(-1) whenever L is free in P. The map P_g -> P_(hg) induced by h then preserves all these data by substitution. Use the action groupoid or quotient only by the full presentation stabilizer to avoid ambiguity. Every K satisfies the resulting covariance. QED.

The proposition is a precise circularity test. It does not say independently measured moving-region resource covariance is vacuous. To become selective, accessibility and comparison maps must be obtained before imposing the target group. Local unitaries also remain invisible in ordinary tensor restriction, so complete spectral data alone do not distinguish all internal transformations from spacetime transformations.

### 6. Regional normalization

Finite normalized prices satisfy 0<=log_2 F_V(D_S(2))<=1. Thus one fixed finite scale cannot describe unbounded distances. For U subset V use

\[
e_{UV}=\log_2F_V(D_U(2)),\quad
F_U(T)=F_V(\iota T)^{1/e_{UV}},\quad
\lambda_U=\lambda_Ve_{UV},
\]

with e_UV>0. Padding preserves products and restrictions but not direct sums across different party sets. The normalized restriction is additive nonetheless: expand the nth tensor power of a U-block sum by binomial type, bound its padded value between the largest type value and n+1 times that value, and take 1/(ne_UV) powers. This recovers the normalized restriction argument of the [Euclidean-spectrum paper, §2.2](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), without assuming padding is a semiring inclusion.

On a directed cover of finite sites with compatible full evaluations, the calibrated prices are independent of the containing region. Local wire metrics then glue to one metric; unbounded distance requires unbounded regional scales. Scale transitions must have trivial product around every overlap cycle. Cauchy completion gives a complete metric; approximate midpoints additionally give a length space. Neither conclusion establishes manifold dimension or causal structure. Complete proofs are supplied in the accompanying WP-M2 atlas supplement.

The familiar Euclidean-invariant length rigidity result survives this normalization repair. It is explicitly a theorem after Euclidean symmetry and topology have been supplied, not a derivation of that symmetry from resources.

### 7. Consequences for algebraic spacetime emergence

The resource constraint is substantive: it excludes a broad finite class of correlated modular dynamics before geometric interpretation. Its surviving local symmetry need not be relativistic. On the modular side, independent half-sided systems can produce an orthant positivity cone; common standardness alone can permit a modular closure containing an infinite product of circles. A translation spectrum also does not identify operational reachability without localization and dynamical input.

The remaining constructive problem is to produce one infinite physical phase with independently selected standard algebras, positive compression, nontrivial bounded access and a genuine regional resource action. Cross-relations must then select a Lorentz cone and an actual implemented symmetry group. A physically distinguished event stabilizer and a localization theorem must still identify the spacetime quotient. The current results do not close these gaps and should not be described as a general emergence principle.

### Reproducibility and status

The companion [implementation](../code/run_checks.py) records 20 deterministic finite checks, with analytic witnesses, versions, tolerances and a script hash in [the output](../data/check_results.json). Independent reviews checked the resource and atlas proofs. The [source ledger](../ledgers/primary_source_verification_ledger.md) distinguishes complete local proofs from partially inspected imported chains. No empirical data, universal physical mechanism, priority claim, manuscript submission or external contact is asserted.
