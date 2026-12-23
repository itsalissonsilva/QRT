# Spectral Regge Curvature and Quantum Entanglement Equilibrium

## A conditional weighted bridge and explicit quantum-relational obstructions

Research manuscript draft, 28 November 2026. Prepared for researcher review; not submitted. Historical novelty of the synthesis is not established. Computational artifacts accompany the WP12 reports.

### Abstract

We investigate a common constrained quantum-relational model using four-spin invariant sectors, coherent intertwiners, tensor resource invariants and regional entropy. The model has a nontrivial quantum symplectic structure and exchange-driven shape dynamics. Ordinary tensor resource equivalence can nevertheless erase symplectic data, and fixed-area intertwiner families maximize every singleton quantum functional independently of shape. An explicit four-qubit example also shows that a genuine tensor spectral point need not factor through semistable geometric invariant theory equivalence. Separately, we derive a weighted curvature representation of fixed-volume boundary-area response. For a smooth perturbation of a flat three-ball, delta A|V=−(1/2)integral w delta R with w=(ell²−r²)/(2ell). Conditional on local compatible spectral realization and curvature-measure convergence, this becomes delta A|V=−2pi delta S_spec[w]. The familiar coefficient −2pi ell/5 is its slowly varying-curvature specialization. Reproducible supplied-geometry triangulations through 81,920 tetrahedra validate the weighted response while exposing the slower convergence of unweighted interior curvature. A gauge-preserving finite quantum quench changes regional entropy at strictly fixed quantum volume, demonstrating that protection, geometric phase space and a volume constraint alone do not derive entanglement equilibrium. The result is a conditional bridge with explicit microscopic requirements, not a derivation of gravitational dynamics.

### 1. Setting and the logical separation

The asymptotic tensor spectrum consists of monotone semiring evaluations for local linear restriction. It constrains resource conversion and, in a recent placed-tensor construction, admits compatible Euclidean shared-label prices equal to the first intrinsic volume. The projective Hilbert space simultaneously carries the symplectic form Omega(X,Y)=2hbar Im<X|Y>. These structures share a complex quantum model but implement different identifications. Resource filtering is generally not a symplectic transformation.

The geometric dictionary supplies a useful exact relation: for a shape-matched piecewise-flat spatial manifold, the alternating sum of simplex V1 equals Regge curvature including its boundary term. Establishing this identity does not establish that the geometry is independently measurable from a physical spectral task. Nor does a gravitational effective action on a supplied background provide the microscopic metric variation domain.

Our construction therefore keeps three questions separate: which collective variations exist, what their resource invariants detect, and whether the dynamics selects an entropy equilibrium. The canonical and thermodynamic branches can be investigated independently.

### 2. A common finite quantum model

Take four spins with imposed collective constraint sum_i J_i=0. Their spin-one-half invariant Hilbert space is two-dimensional. Collective Hermitian noise protects the commutant; choosing its singlet block is a further physical-sector assumption. In a recoupling basis,

\[
Q_{12}=\begin{pmatrix}-3/4&0\\0&1/4\end{pmatrix},\qquad
Q_{13}=\begin{pmatrix}0&-\sqrt3/4\\-\sqrt3/4&-1/2\end{pmatrix},
\]

in hbar=1 units. The exact commutator is [Q12,Q13]=iT, T=(sqrt(3)/4)sigma_y. The full physical algebra is M2 and its pure states form a symplectic sphere. Exchange H=Q12+0.7Q13 gives nonconstant shape observables while preserving the constraint.

For classical outward area normals E_i=kappa J_i, closure and spanning normals reconstruct a convex tetrahedron. The normalization is V²=(2/9)|E1 dot(E2 cross E3)|. kappa converts angular momentum into area and is not identified with a Planck-area factor. At fixed nondegenerate face areas, symplectic reduction of four angular-momentum spheres by rotations has dimension two. It provides one intrinsic shape pair, not independent ADM metric and extrinsic-momentum fields.

Exact invariant projection of spin-coherent products produces semiclassical intertwiners. Across j=1/2,1,2,4,8, geometric errors and relative fluctuations decrease and Berry curvature approaches the classical reduced form. The coherent surface is not exactly invariant under the tested exchange Hamiltonian at finite j; that variational error is retained. Contracting two invariant nodes along one fixed shared representation yields a six-leg boundary tensor. The normalized contraction is an isometry of the node intertwiner product, while its node-cut magnetic Schmidt spectrum is flat. Thus the gluing retains node shape symplectic data that one-edge entanglement cannot determine. This edge-entropy fact has established prior art.

### 3. Two exact information-loss certificates

For psi(p,phi)=sqrt(1−p)|000>+exp(i phi)sqrt(p)|111>, every p in (0,1) is invertibly restriction-equivalent to Delta3(2). All ordinary tensor spectral points equal two. Nevertheless i hbar<psi|dpsi>=−hbar p dphi, so Omega=hbar dp wedge dphi. No two-form on the constant spectral-profile quotient can recover this form. A trivial Poisson quotient still exists; the obstruction concerns recovery of the original physical information.

A second distinction concerns GIT. Let s=(|01>−|10>)/sqrt(2), T0=s12 tensor s34, and Tc=T0+c|0000>, c≠0. The SL(2)^4 subgroup with every local matrix diag(t,t^-1) sends Tc to T0 as t tends to zero. T0 has all singleton marginals maximally mixed; the invariant bilinear contraction T^T epsilon^tensor4 T is one for both tensors. Thus Tc is semistable and shares the closed GIT representative T0. Yet the genuine 12|34 flattening-rank spectral point equals two on Tc and one on T0. Spectral evaluations can descend setwise on the zero-moment-map compact quotient while failing to agree with their pullback from the GIT representative on the full semistable locus.

For fixed-label invariant tensors at any spin, Schur's lemma makes every singleton marginal I/(2j_i+1). All singleton quantum functionals therefore already attain their maximum value product_i(2j_i+1)^theta_i on every shape. This does not prove constancy of the full multipartite asymptotic spectrum. Pair-sector probabilities, commutators and coherent phases restore some of the lost physical information, but are additional observables and require an operational resource theory.

### 4. Weighted area response from scalar curvature

Let B_ell be a flat three-ball and h_ij a smooth metric variation. Put w=(ell²−r²)/(2ell). The linearized scalar curvature is DR[h]=partial_i partial_j h_ij−Delta tr h. Twice integrating by parts gives

\[
\int_BwDR[h]=\int_{\partial B}(h_{nn}-\operatorname{tr}h)
+\frac2\ell\int_B\operatorname{tr}h
=-2\delta A+\frac4\ell\delta V.
\]

The boundary term uses w=0 and partial_n w=−1. A first-order normal displacement of the sphere changes delta A and (2/ell)delta V equally. Therefore

\[
\boxed{\delta A|_V=-\frac12\int_Bw\,\delta R\,dV.}
\]

This proof uses no gravitational field equation. The geometric identity is closely related to known causal-diamond first laws; the present step is its conditional resource-curvature interpretation.

In a compatible piecewise-flat spatial manifold, define dQ as the interior Regge curvature measure, equal to epsilon_e ds on each interior edge. Under controlled smooth approximation, dQ converges weakly to R dV/2. If local simplex geometry has an independently justified compatible shared-label spectral realization, define S_spec[w]=(2pi)^−1 integral w dQ. With uniform first-variation convergence,

\[
\boxed{\delta A|_V=-2\pi\delta S_{\rm spec}[w].}
\]

The lapse, centre and radius are extra physical calibration data. S_spec[w] is a weighted curvature observable, not a new multiplicative tensor spectral point. For approximately constant delta R, integral_B w/V=ell/5 gives the unweighted bridge delta A|V=−(2pi ell/5)delta S_spec^int.

The boundary term in the full alternating V1 identity must be subtracted. A nonconstant-curvature counterexample fixes the approximation's scope. For g_ij=delta_ij−epsilon(r²delta_ij−x_ix_j)(1+br²)/3, direct differentiation yields partial_epsilon R=6+(50/3)br². At fixed volume,

\[
\partial_\epsilon A=-4\pi\ell^4/5-20\pi b\ell^6/21,
\quad\partial_\epsilon Q=4\pi\ell^3+20\pi b\ell^5/3.
\]

The unweighted residual is 8pi b ell^6/21. The weighted residual vanishes exactly to first order. No normalization can remove this physical gradient correction for all radii.

### 5. Numerical validation and precision limits

The ball tests use conforming combinatorial refinement of an icosahedral tetrahedral ball, with boundary projection and positive Gram-matrix checks. Space-form lengths are exact; weak anisotropic/nonconstant tests use chord quadrature only for their correct first variation. A root solve fixes total tetrahedral volume. Boundary areas are computed independently using Heron's formula.

For k=0.01 and ell=1, refinement from 20 to 81,920 tetrahedra decreases interior-curvature relative error from 47.14% to 7.42%. The unweighted bridge residual decreases from 79.42% to 7.91%; the weighted residual relative to the area response decreases from 9.80% to 0.0943%. Linearized weighted residuals at the finest mesh are 0.123% in the isotropic test and 0.157% for the nonconstant ell=1 example. The valuation identity agrees to 1.21e−11 and volume to 2.05e−14. Minimum quality exceeds 0.2506.

The slow unweighted convergence is retained as a limitation. Curvature measure in the boundary layer is poorly represented by interior hinges on coarse meshes; a lapse vanishing at the boundary suppresses this effect. The geometry is supplied, so these experiments are not independent spin/spectral reconstruction. Finite mesh quality does not prove an infinite-sequence convergence theorem. Half/double perturbation steps and independent directional V1 quadrature provide separate numerical controls.

### 6. Equilibrium is additional physics

For a conformal vacuum and dimensionless modular generator K_B=(2pi/hbar)integral w T00, assume delta S_gen=eta delta A+delta<K_B>=0 on a physically justified joint state–geometry tangent domain. The weighted bridge gives

\[
-2\pi\eta\delta S_{\rm spec}[w]+\delta\langle K_B\rangle=0.
\]

For slowly varying perturbations, eta=1/(4hbar G), and a reference slice with K_ab=0, the Gauss constraint gives delta R^(3)=2delta G_uu and hence delta G_uu=8pi G delta T_uu. Recovering the tensor equation requires all points and normals, common relativistic calibration and stress conservation. None of these physical requirements follows from a finite singlet algebra.

The common finite model makes this gap concrete. Couple its logical geometry to two matter qubits through specified invariant observables. The region consisting of faces 1,2 and one matter qubit has algebra M2 direct-sum M2 with a spin-sector centre. A faithful state subjected to a gauge-preserving quench has regional entropy slope −0.02697893522. The positive tetrahedral volume sqrt((2/9)|T|) is a scalar in the spin-one-half invariant block, so this evolution holds volume and all face areas exactly fixed. It is a counterexample to deriving entropy stationarity from those properties alone, not a counterexample to the small-ball vacuum hypothesis.

Indeed, for a faithful regional state, dS=Tr(K delta rho). If every independent traceless matter tangent at fixed geometry/volume is allowed, stationarity forces K to be scalar on each accessible block, with further constraints when centre weights vary. A nontrivial local modular generator needs correlated or restricted variations selected by microscopic physics.

### 7. Interpretation and next decisive experiment

The construction supplies quantum shape phase spaces and precise spectral information-loss statements, and the geometric calculation supplies a conditional weighted bridge with controlled finite-size evidence. It does not derive a universal entropy area density, a three-dimensional conformal matter vacuum on the quantum network, gravitational deformation constraints, or independent equality of four Newton couplings. WP11's corrected covariant determinant remains a supplied-background benchmark, with action and generalized cone entropy consistently matched in one measure.

The next decisive experiment must specify gauge-preserving local resource tasks and a dynamical ensemble that correlates matter and geometry variations. It must reconstruct a shape-matched curved region from operations rather than from supplied lengths, measure the weighted curvature and modular response independently, and test equilibrium on the actual accessible tangent domain. Full canonical gravity is a parallel target, not a prerequisite for that test.

### Selected primary references and artifacts

- [Euclidean tensor-price preprint](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf); [Christandl–Vrana–Zuiddam](https://arxiv.org/abs/1709.07851).
- [Ashtekar–Schilling](https://arxiv.org/abs/gr-qc/9706069); [Livine, intertwiner entanglement](https://arxiv.org/abs/1709.08511).
- [Cheeger–Müller–Schrader](https://www.cs.jhu.edu/~misha/Fall09/Cheeger84.pdf); [Jacobson 2016](https://arxiv.org/abs/1505.04753); [Jacobson–Visser](https://arxiv.org/abs/1812.01596).
- Full derivations, hypotheses, literature-access limits, exact quantum models, data and reproducible commands: WP12A–I, WP12_theorem_dependency_ledger.md, ledgers/, and code/run_all.py.
