# WP14C — Operational localization from actual microscopic modular data

28 November 2026. **Result:** the specified shift QCA, with an explicit checkerboard-product quasifree reference, has a controlled chiral CAR scaling limit. Its actual finite-interval modular automorphisms converge on every fixed smeared field, uniformly for bounded modular time. The operational interval algebra in the limiting vacuum representation equals the interval algebra reconstructed using twisted commutants of limiting half-line field algebras. This is a microscopic field-net result, not the regulator of a continuum generator used in WP13D. The reference state, microscopic causal wiring, clock and charge-access convention remain inputs.

The ordinary-commutant formula for the **whole globally U(1)-neutral two-chirality net** is not asserted. Its operational algebra is identified exactly as the fixed point of the constructed field-localization algebra, represented on its vacuum charge-zero space. This qualification is essential: neutral cross-chiral bilinears are physically allowed, and the algebra is larger than a tensor product of separately neutral chiral current algebras.

Labels: P = derivation here; L = imported theorem with inspected primary source; N = numerical evidence; A = model input; O = unproved extension. Proofs here do not certify historical priority. See [source ledger](ledgers/modular_sources.md), [baseline ledger](ledgers/modular_baseline.md), [implementation](code/microscopic_modular_scaling.py), and [WP14E](WP14E_emergent_causal_diamond_generators.md).

## C1. One model and the parity obstruction

At each integer site there are four complex modes, R1,R2,L1,L2. The background QCA shifts R right and L left by one site per tick. Allowed local, charge-preserving mixing interventions give the reachability relation proved in WP14A,

\[
\Delta t\ge |\Delta j|,\qquad \Delta t-\Delta j\in2\mathbb Z.
\tag{C.1}
\]

We retain the connected event component \(j+t\) even. With physical site length \(a\), tick \(\tau=a/c\), its equal-time wire spacing is \(h=2a\). A two-tick background translation shifts a coarse wire by one cell. The two internal flavors are independent copies required by the fixed-charge dual-rail service; they are not the two chiralities. All one-chiral-flavor calculations below are duplicated four times for a diamond.

For tips \((0,0),(0,2L)\), write \(u_0=(t+j)/2\), \(v_0=(t-j)/2\), with \(0\le u_0,v_0\le L\). Free pullback of an event mode has initial R wire label \(-2v_0\) or L wire label \(2u_0\). The union of these modes is exactly the CAR window of the central section \(t=L\). Earlier rank levels are maximal antichains but contain fewer modes. This central-window time-slice statement follows from actual QCA characteristics, not from the word “antichain.” End cells can be assigned half-open cells; endpoint shifts of order \(h\) disappear in the specified scaling. **P/A**

**Decisive failed reference.** On the original full spatial chain the tempting half-band vacuum has, per R flavor,

\[
C^{\rm old}_{j\ell}=\tfrac12\delta_{j\ell}
-\frac{i[1-(-1)^{j-\ell}]}{2\pi(j-\ell)}\quad(j\ne\ell).
\]

Every off-diagonal entry between even sites vanishes. Its restriction to the actual reachable section therefore has \(C=I/2\), \(\rho=I/2^n\) and trivial modular automorphisms, at every spacing. Taking all adjacent original sites would erase a real reachability restriction. No continuum limit repairs this reference on this operational component. **P**

We instead **supply** a product of pure quasifree half-band states on the two checkerboard wire chains. On each coarse spatial R chain occupy negative momenta; on L occupy positive momenta. On original sites the R symbol is \(1_{\sin(2k)<0}\), its L complement is \(1_{\sin(2k)>0}\), and odd-separation covariances vanish. Both checkerboard components and both flavors are independent. The state is invariant under the exact QCA and original one-site translations. The dynamics does not select it uniquely.

Use future-oriented physical null coordinates \(u=ct-x\), \(v=ct+x\). Reversing the R wire orientation makes **both** chiral covariances in these coordinates the positive-momentum projector. Our convention is

\[
C_{mn}=\omega(c_n^\dagger c_m),\qquad
C_{mm}=\tfrac12,\qquad
C_{mn}=\frac{i[1-(-1)^{m-n}]}{2\pi(m-n)}\quad(m\ne n).
\tag{C.2}
\]

This is computed from \((2\pi)^{-1}\int_0^\pi e^{ik(m-n)}dk\). The Fermi edge at \(k=\pi\) is microscopic high momentum. The common smear maps below suppress that edge; the edge at zero survives. Choosing the state and the surviving smooth sector is an explicit physical input, not an emergent vacuum-selection theorem.

## C2. Scaling maps, states and the common representation

Work first with one chiral flavor. Let \(\mathfrak h=L^2(\mathbb R,dx)\), \(\mathfrak h_h=\ell^2(\mathbb Z)\), and define the cell isometry

\[
V_he_j=h^{-1/2}1_{[hj,h(j+1))},\quad Q_h=V_hV_h^*,
\qquad (J_hf)_j=(V_h^*f)_j=h^{-1/2}\int_{hj}^{h(j+1)}f(x)dx.
\tag{C.3}
\]

Thus \(Q_h\to1\) strongly and \(\|J_hf\|\to\|f\|\). Cell averages, rather than point values of arbitrary L2 functions, define the map on the full Hilbert space. For compactly supported smooth functions these are the usual \(\sqrt h f\) smears up to a controlled cell error. The comparison does not assume exact state-preserving refinement maps between different lattice spacings.

Let \(P_{\rm lat}\) be the lattice Fourier multiplier \(1_{(0,\pi)}\), and \(P\) the continuum multiplier \(1_{(0,\infty)}\). Embed the actual global covariance as

\[
\widehat C_h=V_hP_{\rm lat}V_h^*.
\]

**Proposition C.1.** \(\widehat C_h\to P\) strongly. Consequently all fixed smeared CAR correlations converge to the gauge-invariant quasifree state of covariance \(P\).

**Proof.** On the dense subspace of functions with compact Fourier support \(|p|<K\), take \(hK<\pi\). Cell integration contributes a sinc factor and a cell-centre phase but sampling has no aliases. Positive and negative Fourier support are therefore separated exactly:
\(P_{\rm lat}J_hf=J_hPf\).
Hence \(\widehat C_hf=Q_hPf\to Pf\). Uniform contraction bounds extend this to all L2 functions. The CAR anticommutators converge because \(Q_h\to1\), and quasifree Wick determinants then give every finite polynomial correlation. The same sampling calculation proves strong convergence of fixed physical translations approximated by integral lattice shifts; rounding displacement changes the limit by a vanishing translation. ∎ **P**

Here is a concrete common-space representation, which supplies more than numerical covariance convergence. In fermionic Fock space over \(\mathfrak h\oplus\overline{\mathfrak h}\), with vacuum \(\Omega\), use the Araki–Wyss realization

\[
\pi_C(c(f))=
a((1-C)^{1/2}f\oplus0)
+a^\dagger(0\oplus\overline{C^{1/2}f}).
\tag{C.4}
\]

We take annihilators antilinear in their argument. The microscopic field corresponding to \(f\) is \(\pi_{\widehat C_h}(c(Q_hf))\); restricting to \(Q_h\mathfrak h\) gives exactly the original lattice state and CAR. Strong convergence of the square roots and \(\|a(f)\|=\|f\|\) imply **operator-norm convergence for each fixed smeared field** to \(\pi_P(c(f))\), and likewise for fixed finite products. This is not norm convergence uniformly over all unit smears.

The physical limiting GNS space is
\(\mathcal H_\infty=\overline{\pi_P(\mathrm{CAR}(\mathfrak h))\Omega}\),
inside this comparison Fock space. Unused doubled modes are not physical particles. In particular \(\Omega\) is not asserted cyclic for the whole auxiliary Fock space. The represented limit algebra and its cyclic space are constructed from the microscopic scaling fields, not introduced by identifying an abstract Hilbert space after the fact. For four copies take the corresponding direct sum of one-particle spaces and graded Fock product. **P**

This elementary cell construction is distinct from the more general lattice-Dirac/wavelet OAR construction of [Osborne–Stottmeister](https://link.springer.com/article/10.1007/s00220-022-04521-8). Their main theorems establish convergence of Koo–Saleur conformal generators and their correlation functions. They are useful prior constructive results; those statements alone do not prove convergence of the actual regional density-matrix modular groups used here. **L**

## C3. Actual regional modular unitaries: the endpoint argument

Let \(I=(a,b)\) be bounded. Initially choose a cell-aligned sequence of grids, and regard \(Q_{h,I}\) as the cell projection on \(\mathfrak h_I=L^2(I)\). For arbitrary endpoints one can use inner cell windows whose endpoints converge to \(a,b\); multiplication by their indicators converges strongly. All conclusions for smears in \(C_c^\infty(I)\), and hence by density, are unchanged.

The actual finite covariance is the compression

\[
C_{h,I}=Q_{h,I}\widehat C_hQ_{h,I}|_{Q_{h,I}\mathfrak h_I}.
\]

It has eigenvalues strictly between zero and one. A zero eigenvector would give a finite Fourier polynomial vanishing on an open occupied arc; a unit eigenvector would vanish on the complementary open arc. Either polynomial is zero. The reduced density is faithful and has the genuine Gaussian modular matrix

\[
k_{h,I}=\log[(1-C_{h,I})/C_{h,I}],\qquad
\rho_{h,I}=Z_h^{-1}\exp[-c^\dagger k_{h,I}c].
\tag{C.5}
\]

For \(\sigma_s(A)=\rho_{h,I}^{is}A\rho_{h,I}^{-is}\), antilinear annihilator smears transform by \(\exp(-is k_{h,I})\). No local lapse, continuum modular operator or logarithm of another subsystem is inserted in (C.5).

For comparison on the fixed Hilbert space \(\mathfrak h_I\), set

\[
B_h=C_{h,I}\oplus\tfrac12(1-Q_{h,I}),\qquad
B=1_IP1_I|_{\mathfrak h_I}.
\tag{C.6}
\]

The half-occupied auxiliary complement only defines a bounded comparison operator; it does not alter any physical finite-mode covariance. It could equivalently be represented by independent auxiliary faithful modes in standard form. Proposition C.1 gives \(B_h\to B\) strongly.

**Endpoint absence.** \(\ker B=\ker(1-B)=0\). Indeed, \(\langle f,Bf\rangle=\|Pf\|^2\) for the zero extension of \(f\). A kernel vector has compact support and Fourier transform vanishing on a half-line. Compact support makes that Fourier transform entire; the identity theorem forces \(f=0\). The same reasoning applies to \(1-P\). This does **not** give a uniform gap from zero or one; neither such gap is assumed nor true in the limit.

**Proposition C.2 — Strong actual modular-flow limit.** For every \(f\in L^2(I)\) and finite \(T\),

\[
\sup_{|s|\le T}
\left\|e^{-is k_{h,I}}Q_{h,I}f
-\exp\!\left[-is\log\frac{1-B}{B}\right]f\right\|\longrightarrow0.
\tag{C.7}
\]

**Proof.** On \(0<z<1\) put \(F_s(z)=e^{-is\log[(1-z)/z]}\). Its modulus is one. Away from the endpoints it is jointly continuous in \((s,z)\), and strong continuous functional calculus gives convergence uniformly for compact \(s\) intervals. For any fixed vector, cut off small neighbourhoods of zero and one using continuous spectral cutoffs. Strong convergence of these cutoffs controls the approximating spectral mass; their limiting mass tends to zero because \(B\) has no endpoint eigenvectors. The omitted pieces have norm bounded by their spectral-tail norms, uniformly in \(s\), because \(|F_s|=1\). Combining these estimates proves convergence for \(F_s(B_h)f\). The replacement of \(f\) by \(Q_{h,I}f\) costs at most \(\|(1-Q_{h,I})f\|\). On that subspace \(F_s(B_h)\) is exactly the physical finite modular unitary. ∎ **P**

This is strong convergence, not operator-norm convergence on all modes; the shrinking covariance gaps prohibit using a uniform logarithm Lipschitz constant. The proof is on all fixed one-particle vectors, with \(C_c^\infty(I)\) a convenient common dense test domain. It does not exchange a derivative at \(s=0\) with the limit. Equivalently, Stone's theorem gives strong-resolvent convergence of the self-adjoint one-particle generators on this comparison space; pointwise graph convergence of unbounded generators is not inferred. The numerical code computes logarithms at high precision before float conversion and never clips covariance eigenvalues.

**Why the limiting flow is the actual modular flow.** Put \(k=\log[(1-B)/B]\). The quasifree state of covariance B has the CAR automorphism \(\alpha_s(c(f))=c(e^{-isk}f)\). On spectral-cutoff smears \(1_{[\delta,1-\delta]}(B)f\), imaginary-time expressions are bounded and \(e^kB=1-B\) gives the Tomita KMS boundary relation. With our \(\sigma_s=\rho^{is}(\cdot)\rho^{-is}\) convention, \(F(z)=\omega(A\alpha_z(B_0))\) has boundary \(F(t-i)=\omega(\alpha_t(B_0)A)\); \(B_0\) is an algebra element here, not the covariance. Wick's rule extends this to analytic CAR polynomials, and spectral cutoffs exhaust the one-particle space. The quasifree KMS theorem and modular uniqueness identify \(\alpha_s\) with the represented regional state's modular automorphism; local standardness can independently be taken from C5. Real-time convergence alone is therefore not the modular-identification argument. The primary quasifree result is [Araki, §6, Theorem 3](https://content.ems.press/assets/public/full-texts/serials/prims/6/3/2511/online/10.2977-prims-1195193913.pdf), with the temperature/sign translated to the displayed convention. **P/L**

Combining (C.7) with (C.4) proves norm convergence of the actual automorphism applied to each fixed scaling field and fixed finite polynomial, uniformly on compact modular-time sets. For neutral bilinears the useful estimate is

\[
\|c^\dagger(f_h)c(g_h)-c^\dagger(f)c(g)\|
\le\|f_h-f\|\,\|g_h\|+\|f\|\,\|g_h-g\|,
\tag{C.8}
\]

after the common representation has been included. Thus the result covers bounded physical neutral observables, not only charged test vectors.

## C4. Regional GNS modular implementers and what is not compared

Let \(\mathcal H_{h,I}=\overline{\pi_{\widehat C_h}(\mathrm{CAR}(Q_{h,I}\mathfrak h))\Omega}\). This is the actual finite regional GNS representation, not the original finite Fock space with a generally noncyclic purification vector. Faithfulness makes its vacuum cyclic and separating for that represented regional algebra. Its modular unitary satisfies

\[
\Delta_{h,I}^{is}\pi_h(A_h)\Omega
=\pi_h(\sigma_{h,I,s}(A_h))\Omega.
\tag{C.9}
\]

Extend this unitary by the identity on \(\mathcal H_{h,I}^{\perp}\) in the common comparison Fock space. For each scaling polynomial \(A_h\), both sides of (C.9) converge by C2–C3. The limiting local polynomial vectors are dense in \(\mathcal H_\infty\) by the local vacuum cyclicity established in C5. Unitarity and approximation by these moving polynomial vectors therefore give

\[
\sup_{|s|\le T}\|\widetilde\Delta_{h,I}^{is}\psi-
\Delta_I^{is}\psi\|\to0,
\qquad\psi\in\mathcal H_\infty.
\tag{C.10}
\]

The statement is on the physical limiting cyclic subspace inside a declared common space; no strong limit on every unused auxiliary vector is claimed. It does not make the different finite regional pairs jointly standard on their larger common ambient space. In particular it does not produce a proper finite-dimensional half-sided modular inclusion or override the WP4/WP6 expectation obstruction. We do not assert convergence of all Tomita polar factors, modular conjugations, relative commutants or their intersections from (C.10). Localization of intersections is proved directly in the already constructed limiting net below. **P**

## C5. Limiting net and actual localization equality

Define, in \(\mathcal H_\infty\),

\[
\mathcal F(I)=\{\pi_P(c(f)),\pi_P(c(f))^*:f\in L^2(I)\}^{\prime\prime}.
\tag{C.11}
\]

The operational scaling algebra is the von Neumann algebra generated by the limits of the fields with microscopic support in the characteristic window. Equations (C.3)–(C.4), the central-window identity and density of compact smooth smears show that it is exactly (C.11). Thus operational provenance fixes its generators and inclusions.

For completeness, the hypotheses of the imported conformal-net theorem are checked, rather than assumed of an unidentified limit. The covariance \(P\) is the Hardy projection. The spinor half-density representation of the double cover of the orientation-preserving Möbius group preserves its Hardy polarization and transforms interval supports. Its second quantization in the particle–hole Fock vacuum gives a covariant representation. After the Cayley map, the Neveu–Schwarz circle modes have half-integer frequencies: particles and holes have positive excitation weights \(r>0\). Their Fock sums give positive rotation energy and a unique zero-energy vacuum. The global CAR representation is irreducible on its physical cyclic space. Disjoint smear supports obey CAR graded locality. These statements verify the Möbius Fermi-net assumptions for (C.11), including its finite independent flavor copies.

We then import only the following standard consequences: \(\Omega\) is cyclic/separating for each proper interval, its modular group is the interval Möbius group with parameter \(-2\pi s\), and it obeys twisted Haag duality. These are Theorems 1, 2 and 5 of [Carpi–Kawahigashi–Longo](https://arxiv.org/pdf/0705.3609), §2.2. In the convention used there,

\[
Z=\frac{1-i\Gamma}{1-i},\qquad
\mathcal F(I')=Z\mathcal F(I)'Z^*,\qquad
\Delta_I^{is}=U(\Lambda_I(-2\pi s)).
\tag{C.12}
\]

Here \(I'\) is the complementary circle interval and \(\Gamma\) is fermion parity. On the line, removing a single point from a support changes no L2 subspace, so the free-field net is strongly additive at that point. In particular the complementary circle interval cut at infinity is generated by its two real half-lines. **P/L**

Let \(\mathcal M_a=\mathcal F((a,\infty))\). Then the actual limiting localization identity is

\[
\boxed{\mathcal F_{\rm op}((a,b))
=\mathcal M_a\cap Z\mathcal M_b'Z^*
=\mathcal F((a,b)).}
\tag{C.13}
\]

**Proof of the second equality.** Twisted duality identifies the twisted commutants of the two half-lines. Taking the twisted commutant of the intersection turns it into the join of \(\mathcal F(( -\infty,a))\) and \(\mathcal F((b,\infty))\). By the preceding support additivity this is \(\mathcal F((a,b)')\). A second application of twisted duality gives \(\mathcal F((a,b))\). Twisting twice acts by parity, which leaves these algebras invariant. The first equality was proved from the actual scaling generators. ∎

No assertion of the form \(\lim(M_h\cap N_h')=(\lim M_h)\cap(\lim N_h)'\) is used. Formula (C.13) is evaluated after the limiting net and its duality have been identified. For a diamond \(D=I_u\times I_v\), the full field algebra is the graded tensor product of the two chiral interval algebras, each with two flavors. Applying (C.13) in both characteristic coordinates identifies its operational and modular field-localization descriptions in the same physical representation. **P/L**

## C6. Observable access, centers and proper inclusion scope

At finite cutoff the full window CAR algebra is a matrix algebra. Its even fixed point is a direct sum of even/odd parity matrix blocks. Its U(1)-neutral fixed point is \(\bigoplus_q B(\wedge^q\mathbb C^m)\), with central local-number projections; \(m\) counts all four species in the window. The reference commutes with total number. Its density is block diagonal and faithful, so restricting its modular automorphism to these subalgebras gives the actual block modular automorphisms. Sector normalization constants change entropy accounting but not intra-block automorphisms. Central probabilities are separate data, as in WP13C.

The operational convention used here is collective charge-preserving access to the whole characteristic window, including bounded neutral bilinears and number-sector unitaries. The algebra generated only by independent onsite number measurements would be smaller. Charge-preserving R/L mixing and two-flavor dual-rail operations are allowed; charged single-field smears serve as the graded field extension and mathematical generators, not as stand-alone observable operations.

In the continuum define

\[
\mathcal H_0=\overline{\mathcal F(\mathbb R^{1,1})^{U(1)}\Omega},\qquad
\mathcal A_{\rm op}(D)=\mathcal F(D)^{U(1)}|_{\mathcal H_0}.
\tag{C.14}
\]

Gauge averaging the norm-convergent polynomial scaling fields identifies the operational neutral limits with (C.14); bounded averaging is compatible with this convergence. Because the vacuum and field modular group are gauge invariant, the latter restricts to the modular group of the fixed-point algebra in its vacuum cyclic representation. Averaging \(\mathcal F(D)\Omega\) also proves its local cyclicity on \(\mathcal H_0\), and separation follows from the field property. Consequently an exact, observable-compatible version of (C.13) is

\[
\boxed{\mathcal A_{\rm op}(D)=
\left[\mathcal F_{\rm mod}^{\rm twisted}(D)\right]^{U(1)}
\big|_{\mathcal H_0}.}
\tag{C.15}
\]

The order in (C.15) matters. It does not assert equality to the ordinary relative commutant of separately fixed-point half-line algebras. A neutral product may carry opposite nonzero charges in different chirality or spatial components. Even for one complex chiral fermion, [Longo–Martinetti–Rehren, §3.3](https://arxiv.org/pdf/0912.1106) explicitly distinguish the componentwise current algebra, the full multi-interval neutral algebra and its dual extension. Two flavors and two chiralities require at least as much care. A single U(1) current net is therefore not substituted for this physical observable algebra. **P/L/O**

Each individual chiral even or U(1)-neutral subnet, **on its own vacuum cyclic subspace**, is an ordinary local Möbius net. The inherited modular covariance and locality give ordinary interval Haag duality by the same modular-invariance/cyclicity argument as in (C.12). Nested intervals sharing an endpoint give proper half-sided inclusions there. A disjoint smaller interval in the relative commutant has a cyclic vacuum on that subnet, so these are standard inclusions in the stronger relative-commutant sense. This does not make the full globally neutral two-chirality algebra the tensor product of those subnets.

On the full field net, \(\Omega\) is common cyclic/separating for \(N=\mathcal F((d,b))\subset M=\mathcal F((a,b))\). The modular flow below gives \(\Delta_M^{is}N\Delta_M^{-is}\subset N\) for \(s\le0\), and properness follows from the nonempty removed interval. The ordinary relative commutant and the graded relative localization must still be distinguished; cyclicity of the former on the full charged Hilbert space is not asserted. The common-standard half-sided theorem has the sign

\[
P_{N,M}=\frac1{2\pi}\overline{\log\Delta_N-\log\Delta_M}\ge0,
\quad\Delta_M^{is}P_{N,M}\Delta_M^{-is}=e^{-2\pi s}P_{N,M},
\tag{C.16}
\]

with the common-domain, closure and group conclusions specified in [Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061), as audited in WP13D. Common-standardness of M,N is not an excuse to claim the extra cyclicity of \(N'\cap M\). Equation (C.16) concerns **limiting Tomita operators in the same representation**, never the subtraction of two independently represented finite reduced-state logarithms.

A state-preserving conditional expectation from M onto a proper globally modular-invariant N would contradict common cyclicity. We introduce no such expectation. Gauge averaging above is a different operation: it passes to a proper vacuum charge sector and does not assert common cyclicity of the fixed-point subnet on the full charged Hilbert space. Finite unitary norm invariance also forbids nonzero bounded P with exact dilation for all modular time. These WP4/WP6 obstructions remain intact.

## C7. Evidence, decision and reproducibility

The code computes the actual infinite-lattice covariance restricted to 16,24,32,48,64 consecutive coarse cells, diagonalizes it with 90 or more decimal digits, and forms its logarithm before conversion to double precision. Three compact smooth wave packets, four positive/negative modular times, bounded neutral bilinears and one-sided support leakage are tested. These are tests of complete modular actions; they are not one-commutator or lapse fits. Exact theorems C.1–C.2 supply the limit, while the finite data check conventions and implementation. The coarsest packet errors are substantial and are retained in the data.

| Coarse cells | Maximum relative field-flow error | Neutral bilinear kernel error | Maximum forbidden-side leakage for s<0 | Gaussian covariance error |
|---:|---:|---:|---:|---:|
| 16 | 0.611861 | 0.307509 | 0.075494 | 0.00392133 |
| 24 | 0.436711 | 0.231910 | 0.049192 | 0.00174572 |
| 32 | 0.291705 | 0.170137 | 0.032056 | 0.000982542 |
| 48 | 0.198934 | 0.110845 | 0.013411 | 0.000436868 |
| 64 | 0.150373 | 0.078715 | 0.008060 | 0.000245774 |

The comparison subinterval is N=(0.4,1), within M=(0,1). At n=64 the opposite half-side yields leakage 0.911772 for the tested positive time, while all allowed negative-time leakage is below 0.008061. This diagnostic is on the actual M modular flow of an N-supported field. It is approximate at finite cutoff, exact in the limiting net, and has no claim of a finite HSMI.

The original parity-erased reference has a 1.16982 relative discrepancy from the nontrivial target at the chosen test time. A stationary \(C_\epsilon=(1-\epsilon)C+\epsilon I/2\), \(\epsilon=0.15\), keeps the same QCA and regions but changes the measured modular action by 1.01402 at n=64. WP14G uses this independent state family to test entropy stationarity. No claim that these changed states retain the vacuum Möbius law is made.

The achievement is a **restricted microscopic 1+1 field-net localization theorem with actual modular-flow convergence**, and the corresponding fixed-point observable identification (C.15). If “Level IV” requires the literal ordinary-commutant reconstruction of the full globally neutral operational net, that stronger level is not certified here. If graded localization with a declared gauge fixed-point operation is the accepted observable formulation, C1–C6 provide its explicit hypotheses and proof. Neither formulation supplies dynamical geometry, a 3+1 net, entropy equilibrium, or gravitational normalization.

Reproduce from the workspace root:

~~~powershell
python -X utf8 WP14_emergent_causal_diamonds_and_gravitational_equilibrium/code/microscopic_modular_scaling.py
~~~

The script uses NumPy, SciPy and mpmath, writes only its three `data/modular_*.json` files, and passes 10 implementation checks. Thermal and disconnected-region controls are explained in WP14E. No earlier work-package implementation is executed or modified.
