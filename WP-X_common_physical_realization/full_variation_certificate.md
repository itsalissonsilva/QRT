# Full variation-domain and compatibility certificate

Scope: the single frozen WP-X v1 architecture, before any model revision. This certificate concerns the supplied nearby state-preparation domain and actual interacting reference. It does not certify a spectral/modular metric identification.

## 1. Objects held in common

| Item | Fixed object and provenance |
|---|---|
| Hilbert space/support | Five controllers and the physical one-matter-particle sector, dimension \(32\times16=512\) |
| Trace | Ordinary trace on that sector; no external edge multiplicity |
| Reference | \(\sigma=e^{-(4/5)H}/Z\), actual coupled Hamiltonian from frozen v1 |
| Geometry/control observables | The same 32-record diagonal \(\widehat A_{\rm wire},\widehat V_{\rm wire},\widehat Q_{\rm wire}\) in every test |
| Primary physical budgets | \(I,H\); total matter number is already a fixed scalar on the sector |
| Additional diagnostic budget | \(\widehat V_{\rm wire}\), independently specified before residuals |
| Common global and regional domain | Hermitian annihilator of \(\mathcal C=\operatorname{span}\{I,H,\widehat V_{\rm wire}\}\) |
| Regions | Exactly R0 and R1 of frozen section 7, both restrictions of the same parent |
| Comparison | Fixed partial traces and the actual local-vacuum/inside-particle restriction |
| Entropy meaning | Global and regional geometric **control-factor** entropy, plus actual matter entropy |
| Numerical coefficient optimization | All-real-\(\eta\) least-squares lower bound only; no selected coupling |
| Domain operational status | Full nearby preparation capability supplied by frozen section 8; density-state integrability proved; native-control synthesis not proved |

**[P/C]** The final row is material. A positive affine density path is not by itself an operational reachability proof. The statistical obstruction holds on the independently declared full nearby preparation capability. Restricting to a smaller actual control orbit requires a new domain analysis; it cannot be done silently after seeing a residual.

## 2. Full tangent, support and positivity

**[D/N]** The three budgets are linearly independent. The real Hermitian tangent has dimension
\[
512^2-3=262141.
\]
A QR/Gram–Schmidt computation orthonormalizes the three budget operators; projection of any tested covector subtracts precisely this span. The implementation does not replace the full tangent by selected coordinate directions. Selected witnesses exhibit failure of a condition already characterized on the entire domain.

**[D]** For each normalized Hermitian witness \(\|X\|_2=1\),
\[
\rho_s=\sigma+sX,\qquad
|s|\le\lambda_{\min}(\sigma)/4
\]
preserves every listed affine budget exactly and satisfies
\(\rho_s\ge3\lambda_{\min}(\sigma)I/4\).
The numerical minimum reference eigenvalue is \(6.1837171945\times10^{-5}\); the evaluated endpoints use \(s=\pm1.5459292986\times10^{-5}\). Actual smallest eigenvalues at both endpoints are independently checked.

The support and trace do not change along these paths. The regional maps also do not change. Consequently there is no omitted moving-algebra or trace derivative in this particular comparison. This does not establish that the same maps describe a continuum moving physical boundary.

## 3. Global and regional covectors

**[D]** The geometry and matter gradients are \(B_G=K_G\otimes I\), \(B_M=I\otimes K_M\). Their sum is \(B=B_G+B_M\).

For a region, the geometry map is controller partial trace. The matter map sends outside one-particle population to a **single local vacuum block** and preserves the unnormalized inside particle matrix. Hence its algebra is \(\mathbb C\oplus M_{10}\), with the physical block trace; its entropy includes the local vacuum probability. The adjoint map copies the vacuum modular scalar onto each outside one-particle mode. No renormalized compression, free multiplicity or extra edge entropy is introduced.

Both \(B_{R0}\) and \(B_{R1}\) are pulled back into the same 512-dimensional parent. The implementation checks duality on a deterministic nontrivial tangent. No local energy, seam population, local entropy or modular expectation is fixed in addition to the common budgets.

## 4. Exact obstruction witnesses

**[D/O]** The proof note establishes:

1. Strict nonzero controller coherence in the actual Gibbs marginal, by an even, strictly convex log-partition function.
2. An explicit \(X\) fixing energy, area, volume and recorded curvature, while \(dS_G>0\), excluding every \(\eta\).
3. Strict nonzero matter coherence by a sign gauge and an irreducible positive heat kernel.
4. Failure of global and both regional compensation on the full common domain.

For the coefficient-independent witness,
\[
X_{\rm raw}=D\otimes I_{16}
-\frac{\operatorname{Tr}[H(D\otimes I_{16})]}{\operatorname{Tr}(J^2)}J,
\quad D=\operatorname{offdiag}_ZK_G,\quad J=H-H_G\otimes I.
\]
Its normalized response is
\[
dS_G=2.81405994724,\quad dS_M=-2.77847771458,\quad
d(S_G+S_M)=0.035582232663,
\]
while \(dA=dV=dQ_{\rm wire}=dE=0\).
The first strict inequality is analytic; the numbers are a numerical realization of that exact formula. The full compensation failure is also proved independently of numerical sign.

## 5. Independent recorded area and curvature response

**[N/R]** Projecting area and curvature onto the same tangent yields the Gram matrix
\[
\begin{pmatrix}
820.36590477&-623.26329763\\
-623.26329763&488.76155894
\end{pmatrix},
\]
with eigenvalues \(9.62381317\) and \(1299.50365054\). The recorded differential rank is two.

The normalized area direction has
\[
(dA,dQ_{\rm wire})=(28.64203039,-21.76044398).
\]
The independent curvature direction, chosen orthogonal to the first, has
\[
(dA,dQ_{\rm wire})=(0,3.90443810)
\]
up to roundoff. Both fix mean energy and recorded volume. These are physical density-state variations on the stipulated support; their native-control synthesis is not established.

The rank result is not a sharp-metric claim: controller superpositions and probabilities change recorded expectations. Nor does it turn the failed all-subset service valuation into a genuine Euclidean curvature valuation.

## 6. Full-quotient residuals

**[N/O]** Hilbert–Schmidt norms, with all operators in the common parent and no dimension rescaling:

| Covector | Quotient norm modulo \(I,H,V_{\rm wire}\) |
|---|---:|
| Global \(d(S_G+S_M)\) | 1.55599966544 |
| R0 \(d(S_{G,R0}+S_{M,R0})\) | 26.92507219583 |
| R1 \(d(S_{G,R1}+S_{M,R1})\) | 26.94685463104 |
| Minimum over all real \(\eta\) of \(dS_G-\eta\,dA\) | 2.93758911073 |

Regional norms are not asserted to be dimensionless universal error measures comparable across other models. They are nonzero covectors on this one declared finite domain. The exact proofs make the failure independent of floating thresholds.

## 7. Common-model status and analytic control

**[O/C]** These data do not establish \(h_{\rm spec}=h_{\rm mod}\), a relativistic vacuum, a physical weighted curvature lapse, gravitational boundary entropy or the integrated gravitational equation. They cannot elevate the architecture after an earlier common-geometry failure.

**[D/N]** The requested conformal flat-ball family is a separate analytic normalization control, not a separate physical testbed. Its exact volume normalization, independent constant/\(r^2\) curvature profiles and weighted area response are proved in the flat-ball note. Thirty-three checks verify the formulas and second-order finite differences. They do not supply a physical entropy mechanism.

## 8. Reproduction and records

Run only these new WP-X programs:
~~~text
python code/reproduce_statistics.py
python code/reproduce_flat_ball.py
~~~

The statistical program currently passes **95 distinct named checks**, and the analytic control **33**. Statistical source is import-safe and uses the preserved frozen state/cache and current geometry API. Both JSON records include source hashes. Previous work-package programs were not executed or modified for these tests.

