# Equilibration of a family of regional responses

## Which preparations survive?

Fix the resolution, permitted controls, phase references, physical observer algebras and preparation budgets. In a finite accessible algebra \(\mathcal B\), let \(U\) be the real span of two-sided infinitesimal changes actually attainable at the reference \(\Omega\). The pairing of a state variation \(X\) with an observable \(B\) is \(X(B)\). A history-dependent experiment can use the accessible process space instead, provided its controls induce the stated linear maps. Normalization and superselection are built into \(U\). With independently specified budget differentials \(b_j\), define \(U_0=\{X\in U:b_j(X)=0\ \forall j\}\). This notation assumes local free variation on the budget surface. At a singular reference use the span of the actual budget-preserving tangent curves, which may be smaller. Moving measurements require their instrument derivative or a matched moving-reference subtraction.

Let \(\Phi_j\) be the *actual redistribution* operations in the Heisenberg picture. For this theorem they are unital completely positive maps sharing a faithful invariant state \(\Omega\). A selected physical release attempts each at probability \(p_j>0\) per step. Preparation drives generally fall outside this set. Coherent alternatives must first be composed as coherent operations; the probabilistic mixture here describes the release attempt. A retained outcome or external controller belongs in the specification of the accessible system.

**The equilibrium projection is independent of positive attempt frequencies under these hypotheses.** For \(\Phi=\sum_jp_j\Phi_j\), the long-time step average \(\Pi=\lim_{n\to\infty}n^{-1}\sum_{r=0}^{n-1}\Phi^r\) is the \(\Omega\)-preserving conditional expectation onto the algebra

\[
\mathcal F=\bigcap_j\mathrm{Fix}(\Phi_j).
\]

Indeed, Schwarz's inequality and stationarity make each map contractive in \(\|B\|_\Omega^2=\Omega(B^\dagger B)\). If \(\Phi B=B\), then
\(\sum_jp_j\|\Phi_jB-B\|_\Omega^2\leq0\).
Faithfulness implies \(\Phi_jB=B\) for every \(j\). For a fixed \(B\), the positive Schwarz defect \(\Phi(B^\dagger B)-B^\dagger B\) has zero faithful expectation, and the same holds for \(BB^\dagger\). The multiplicative-domain identities imply that \(\mathcal F\) is an algebra and that the limiting map is an \(\mathcal F\)-bimodule map. Finite-dimensional mean ergodicity gives the limit. For \(F\in\mathcal F\), \(\Omega(F^\dagger\Pi B)=\Omega(F^\dagger B)\), so \(\Pi\) is the unique orthogonal projection in this inner product. Changing \(p_j\) can change every transient time and leave this projection fixed. This invariance supplies an experimental check before a geometric comparison. Vanishing attempt rates can enlarge the invariant algebra. [Fixed-point theorem for quantum operations](https://cs.du.edu/~mathfiles/preprints/nsm-math-preprint-0311.pdf)

A sufficient statistic for a specified *family of states* involves recoverability of that family from the retained records. A conditional expectation onto a release algebra establishes which observables survive the release. Testing sufficiency demands additional information, for example preservation of the appropriate relative entropies for a faithful statistical family. Recovery of the complete preparation state is stronger than retaining a particular linear-response functional. [Petz's sufficiency theorem](https://math.bme.hu/~petz/pdf/29suff.pdf)

The accessible collective tangent is \(V=\Pi_* U_0\), with \((\Pi_*X)(B)=X(\Pi B)\). An equivalent definition is \(V\simeq U_0/\ker(\Pi_*|_{U_0})\). This quotient can contain variations of noncommuting matrix blocks as well as distributions of conserved quantities. Neither the abstract dimension of \(\mathcal F\) nor a count of formal conservation laws determines which directions the actual controls can excite. Release must preserve any budget claimed to be fixed throughout the experiment. Coherent nondecaying oscillations that survive a phase-sensitive readout require their own reversible sector. A Cesàro measurement and an instantaneous late-time measurement can differ.

A pure global vacuum is generally nonfaithful on the full matrix algebra. Passing to a reference support is justified only if it retains the perturbations and physical gates in question. A faithful restriction to a regional algebra offers a different route. In the von Neumann algebra setting, for a faithful normal state, a proposed retained subalgebra admits a state-preserving normal conditional expectation precisely when it is invariant under the modular automorphism group. This is an independent test on a candidate family of quantum records. It neither identifies an aperture functional nor proves dynamical convergence onto that subalgebra. [Takesaki's conditional-expectation theorem](https://doi.org/10.1016/0022-1236%2872%2990004-3)

## The family projection theorem

Let \(Y\) be the real space of labeled readout variations, including the chosen screens, cuts and apertures, with their physical units specified. Use finite tomographic panels first. Incompatible readouts can act on identically prepared copies; a linear response vector needs no simultaneous joint measurement of the underlying operators. At the reference the regional completion problem and area measurement give independent linear maps \(L,A:V\to Y\). Components are the differentials of the actual constrained completion frontier and of the priced or clocked aperture. Smoothness of the frontier on the allowed tangents is needed. Kinks require separate directional branches. Variations with different optimizers can lack a single linear statistical covector.

For a specified \(\eta\), the following statements are equivalent.

1. Every allowed equilibrated preparation obeys \(L=\eta A\) on the entire regional panel.
2. For each receiver \(i\), \(\Pi(L_i-\eta A_i)\) annihilates \(U_0\), where the components denote any observable representatives of the pre-release differential. For the regular budget surface this means equality modulo \(U^\perp+\mathrm{span}\{b_j\}\), interpreting the \(b_j\) as extended covectors.
3. \(\ker A\subseteq\ker L\), and the unique induced map \(C:\mathrm{im}\,A\to Y\) given by \(C(AX)=LX\) acts there by multiplication by \(\eta\).

Pairing with the dual release yields the first equivalence. Well-definedness on the quotient by \(\ker A\) yields the second. An area-invisible preparation with a statistical response falsifies proportionality even if calibration along every orientation used so far succeeds. If \(A\) is surjective onto the observed panel, a right inverse probes the transfer \(C\), while preparations in \(\ker A\) test whether such a transfer actually exists. Spanning a list of measured outputs does not exhaust the latter test. This theorem characterizes equality. A physical mechanism capable of selecting it requires a further argument.

## Selection by the composition of readouts

Independently identify native transformations \(S_j:V\to V\) of the balanced preparation tangents. For a map defined before equilibration, the induced \(S_j\) exists if physically indistinguishable collective preparations remain indistinguishable after it. Identify the receiver transformations \(R_j:Y\to Y\) by transport, patch reassembly or equivalent operational instruments. Directed transformations may instead join different spaces; the following linear equations apply to a family of maps indexed by source and target. Control response and receiver transformation must be established on physical alternatives, with the success record included for conditional transformations.

There is a constructive sufficient condition. The resource theorem or independent capacity calibrations, including any seam terms, must give \(LS_j=R_jL\). Geometry, its transport, and the measured joining law must separately give \(AS_j=R_j A\). These are consistency statements for each instrument taken on its own. Using \(L\) or \(A\) to assign a new action on \(Y\) after inspecting their mutual agreement invalidates the argument.

Form the real linear map on candidate input/output maps,
\[
 \mathcal K(H)=(R_jH-HS_j)_j .
\]
Its kernel consists of the response maps compatible with every independently specified composition. **If \(\dim_{\mathbb R}\ker\mathcal K=1\) and \(A\ne0\), then \(L=\eta A\) on all of \(V\).** Both responses lie on the same line in the space of *maps*. A nonzero map on that line can have rank six or higher, preserve angular polarization and distinguish arrival histories. The theorem places no rank-one restriction on the surviving states. The sign, finiteness in a continuum limit and physical value of the scalar require an additional reference resource calibration.

This gives a necessity statement for identifiability *from these linear composition tests alone*. If \(d=\dim\ker\mathcal K>1\), one scalar reference reading can eliminate at most one dimension. There is then a nonzero equivariant change in a candidate map that leaves that scalar reading unchanged. An independent probe, a further native transformation or a constitutive theorem is needed to exclude it. A particular microscopic instrument can select a unique answer for reasons beyond those tests. When the system distinguishes a scalar and a traceless sector with separate transport and no operation connects them, two gains are permitted. Degenerate copies of a transported representation may allow whole matrices of gains. This accounts for the persistence of independent susceptibilities even under exact stationarity and observer covariance. Change-of-coordinates identities alone supply no physical interconversion of sectors.

## Finite-time and finite-precision predictions

Choose response norms before testing. In finite dimension one may use an operational cost ellipsoid on source directions (for example the relative-entropy Hessian at a faithful reference) and the calibrated resolution on the receiver panel. These determine Hilbert–Schmidt norms of maps and the singular values of \(\mathcal K\). Use the same conventions for all settings. Repeated readouts or arbitrary rescaling of shear sources would otherwise change the apparent accuracy.

Suppose the exact comparison superoperator of the physical tests has a one-dimensional kernel, with unit generator \(H_0\), and its least nonzero singular value is \(\gamma>0\). Write \(\epsilon_H=\|\mathcal K(H)\|\). Fix a reference calibration functional \(f\) with \(f(H_0)\ne0\). If the independently predicted \(\eta\) has reference uncertainty \(|f(L-\eta A)|\leq\delta\), then
\[
\|L-\eta A\|\ \leq\
\left(1+\frac{\|f\|}{|f(H_0)|}\right)
 \frac{\epsilon_L+|\eta|\epsilon_A}{\gamma}
 +\frac{\delta}{|f(H_0)|}.
\]
To prove it, write \(D=L-\eta A=tH_0+D_\perp\). Singular-value decomposition bounds \(\|D_\perp\|\) by the displayed residual divided by \(\gamma\). The reference bound controls \(|t|\). If the action tomography has uncertainty \(\|\widehat{\mathcal K}-\mathcal K\|\le e\), use \(\|\widehat{\mathcal K}(H)\|+e\|H\|\) for a residual bound and a lower bound for the true \(\gamma\). The mathematical zero mode needs independent justification when finite errors do not establish its exact existence. This is a prediction on held-out preparations from composition tests and a separate reference, with a conditioning factor. Small \(\gamma\) or a nearly blind reference makes that extrapolation unreliable.

For actual release time \(t\), the additional defect for a pre-release score \(D_{\rm pre}\) is \(X[(\Phi_t-\Pi)D_{\rm pre}]\). A compatible induced-norm estimate \(\|(\Phi_t-\Pi)\|\le r(t)\) bounds its magnitude by \(r(t)\|X\|_*\|D_{\rm pre}\|\). For a self-adjoint physical release generator with dissipative gap \(g\) off the fixed algebra in the specified norm, \(r(t)\le e^{-gt}\) in the associated Hilbert operator norm. Phase-coherent probes of a closed finite system can retain oscillations indefinitely. The time average in the fixed-algebra theorem gives no decay estimate for them.

## An infrared law with surviving tensor channels

For each physical scale or size \(b\), specify the normalized receiver, allowed source cost, observation time and temporal band. Identify a slow block from independent relaxation, equilibrium susceptibility, or coarse-graining data. For a reversible release, a spectral window with rate at most \(g_s\) separated from rates at least \(g_f\) gives a metastable projection when \(g_f^{-1}\ll t\ll g_s^{-1}\). In that window the slow-sector drift is at most \(g_s t\) in Hilbert operator norm, while the fast remainder is at most \(e^{-g_f t}\). An isolated finite-system slow subspace need not be an algebra. Without detailed balance one must bound the actual transfer norm, including transient growth.

Suppose independently measured operator expansions in fixed physical units give maps \(L_b=\lambda_L(b)H_b+E_L(b)\), \(A_b=\lambda_A(b)H_b+E_A(b)\). The common family may arise as a multiplicity-one transport component of the dominant scaling operators. Then
\[
\|L_b-\eta A_b\|\le
|\lambda_L(b)-\eta\lambda_A(b)|\,\|H_b\|
+\|E_L(b)\|+|\eta|\,\|E_A(b)\|.
\]
For a linear block transformation with leading semisimple common eigenvalue \(\lambda_*\) and subleading \(|\lambda_r|<|\lambda_*|\), \(j\) iterations give relative corrections of order \(j^{p-1}|\lambda_r/\lambda_*|^j\), where \(p\) bounds the subleading Jordan-block size, provided the leading projection is visible. At length magnification \(s^j\) the exponent is \(-\log|\lambda_r/\lambda_*|/\log s\). Comparable slow sectors require a matrix calculation of operator mixing. Their relative amplitudes survive the scaling limit unless a further measured intertwining condition ties them. Even the ratio of two leading overlaps generally depends on the instruments and microscopic reference. A universal *absolute* amplitude needs a fixed unit and a normalization principle.

For a gravitational interpretation require a held-out subspace \(W_b\) of independently attainable stresses and histories on which the smallest singular value of \(A_b|_{W_b}\) stays bounded below in the physical measurement units and source budget. Distinguish its shear, trace and temporal moments. A large leading susceptibility or a ratio of two vanishing readouts does not certify this. Outside \(W_b\), state an absolute bound on the full accessible space, including \(\ker A_b\). These tests distinguish a uniform family law from a correlation driven by one well-resolved mode. Infinite receiver families require bounds uniform on growing finite panels in a specified topology and bandwidth. Neither the finite-dimensional ergodic argument nor a single successful panel establishes that limit.
