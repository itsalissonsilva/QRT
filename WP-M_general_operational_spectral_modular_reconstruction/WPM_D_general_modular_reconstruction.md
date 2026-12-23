# WPM-D — Model-independent modular reconstruction

28 November 2026. **Result (principal mathematical investigation, ≈30%).** Five results.

1. A primary-source-checked classification of modular reconstruction theorems. For each it records what is input (pairs or triples of algebras, translation groups, Poincaré representations, spacetime-indexed nets), whether geometry is supplied, and which kind of object it applies to.
2. A hierarchy of algebraic configurations sufficient for each relativistic symmetry, with the needed cross-relations.
3. Structural theorems on the modular-conjugation group (D.3).
4. Impossibility and insufficiency certificates for bounded localization: a finite-dimensional no-go (D.4), the expectation obstruction (D.5), the bounded-generator obstruction (D.6), and a proper hsm inclusion with non-standard relative commutant (D.7).
5. **A general gauge-reduction localization theorem (D.8–D.14).** It gives an exact criterion for when the ordinary relative commutant of separately neutral algebras equals the operational neutral algebra. It fails strictly in split (massive) 1+1 theories. It holds in conformal 1+1 nets under a transporter-at-infinity condition. Applied to WP14's limiting net, it removes WP14's stated observable-only qualification, modulo flagged standard facts.

No originality is claimed for any imported reconstruction theorem. Proofs are in [WPM_proofs.md](WPM_proofs.md), Part D. Sources and inspection depth are in the [literature ledger](ledgers/literature_verification_ledger.md).

## D1. The half-sided modular theorem, its hypotheses, and its operational meaning

**Theorem D.1 (Wiesbrock 1993; complete proof Araki–Zsidó 2005, Thm 2.1).** Let \(N\subset M\) be von Neumann algebras with a common cyclic and separating vector \(\Omega\), and let
\[
\Delta_M^{it}N\Delta_M^{-it}\subset N\qquad(t\le0).
\]
Then there is a unique strongly continuous \(U(a)=e^{iaP}\) such that:
- \(P\ge0\) and \(U(a)\Omega=\Omega\);
- \(\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a)\) and \(J_MU(a)J_M=U(-a)\);
- \(U(a)MU(-a)\subset M\) for \(a\ge0\), and \(N=U(1)MU(-1)\);
- \(\Delta_M^{-it}\Delta_N^{it}=U(e^{2\pi t}-1)\) and \(J_NJ_M=U(2)\).

Moreover
\[
P=\frac1{2\pi}\,\overline{\log\Delta_N-\log\Delta_M}\ \ge0,
\]
where \(\log\Delta_N-\log\Delta_M\) is defined on the intersection of the domains, is essentially self-adjoint there, and has closure \(2\pi P\). Hence \(\Delta_M^{it}P\Delta_M^{-it}=e^{-2\pi t}P\). Wiesbrock's original proof had a gap, closed by Araki–Zsidó; WP13 inspected AZ Thm 2.1 including the domain/closure statement and the \(t\le0\) sign. For **standard** inclusions (\(\Omega\) also cyclic for \(N'\cap M\)), \(N\) and \(M\) are direct integrals of type III\(_1\) factors or trivial (GLW Cor. 1.8, inspected).

**What the inclusion means when \(N,M\) are operational.** Let \(M=\mathcal A_{\rm op}(H)\) and \(N=\mathcal A_{\rm op}(H_1)\) be algebras of operational half-regions \(H_1\subset H\).
- Inclusion is operational (isotony).
- The **hsm condition is a property of the state**: the modular flow of the larger region compresses the smaller algebra in one direction. Inclusion does not imply it.
- **Proposition D.2:** hsm is equivalent to the existence of a positive-energy one-parameter group fixing \(\Omega\) and compressing \(M\) onto \(N\) (Borchers ⇔ Wiesbrock).
- If the operational structure is homogeneous (a unitary implementation \(T\) of an order translation, with \(T(a)\Omega=\Omega\)) and \(T\) has positive generator, then hsm *follows* (Borchers' theorem), and the modular translation group equals \(T\) (proved in D.2).
- **Positivity is essential.** Without it the implementation is ambiguous up to internal symmetries, and Borchers' relation fails.

## D2. Which reconstruction theorems assume geometry?

| Theorem (source, inspection) | Input | Geometric data supplied? | Applies to | QRT status of hypotheses |
|---|---|---|---|---|
| Tomita–Takesaki | \((M,\Omega)\) standard | None | Any vN algebra | Standardness must be shown (finite regulators: faithful states suffice for single algebras) |
| Borchers (Ann. IHP 63 (1995) Thm 4.1; CMP 143 (1992) via BGL93) | \((M,\Omega,U)\), \(U\) positive, half-sided | A positive one-parameter group (abstract translation), no manifold | vN algebras | Requires operational homogeneity + spectrum condition (E2–E3) |
| Wiesbrock / Araki–Zsidó (D.1) | Pair \(N\subset M\), \(\Omega\), hsm | **None** | vN algebras | hsm is a state property; exact only in infinite dimensions (D.4) |
| GLW (CMP 192 (1998), Thm 1.2, Lemma 1.3, Cor. 1.7–1.9, inspected) | +hsm factorization (3 algebras) *or* standard hsm inclusion | **None** (circle, intervals, Möbius group reconstructed) | vN algebras; also standard subspaces (§2) | Standardness = cyclic relative commutant (a bounded-localization hypothesis) |
| Wiesbrock modular intersections (LMP 39 (1997); CMP 193 (1998)) | Two or four algebras in modular-intersection position | **None formally**; the configuration encodes wedges with a common light ray | vN algebras | Abstract-level inspection only (Springer access failed); consequences (43)–(47) inspected in Schroer–Wiesbrock §4 |
| Kähler–Wiesbrock (JMP 42 (2001); statement in Schroer–Wiesbrock §5 Thm 3, inspected) | Ten algebras \(M_{ij}\) (\(0\le i<j\le4\)), \(M_{ij}'=M_{ji}\), modular intersections, symmetry relations, closure "in some finite-dimensional Lie group" | **Formally none**, but the authors state condition (a) "reflects the underlying wedge geometry"; (c) presupposes Lie closure | vN algebras | Published JMP text not inspected; no finite-algebra checklist is applied here |
| BDFS (RMP 12 (2000), §II–III, Thm 5.1.2, inspected) | Net indexed by wedges of a **fixed** spacetime; CGMA; modular stability | **Yes**: "some target space-time \((M,g)\) has already been fixed" (Ch. III) | Observable nets | Gives Poincaré from \(J\)'s; future or past spectrum |
| Summers–White (CMP 237 (2003), Thms 3.1–3.2, Cor. 3.1, inspected) | State + algebras indexed by "laboratories", CGMA; absolute-geometry axioms A.1–A.6 imposed on the group \(J\) | No spacetime index; **group axioms are a non-operational hypothesis** (their words) | Observable algebras | Isotony requires an order-preserving bijection, left open by the authors |
| Brunetti–Guido–Longo 2002 (inspected intro/§2) | Positive-energy Poincaré representation | **Yes** (representation + wedges) | Standard subspaces → nets | Not a derivation of geometry |
| Bisognano–Wichmann 1975/76 | Wightman fields on Minkowski space | **Yes** | Field/observable algebras | Not applicable to arbitrary substrates |
| BGL93 (CMP 156, Lemma 2.1, Thm 2.3, §3, inspected) | Conformally covariant pre-cosheaf; or Poincaré net + geometric wedge modular action + distal split | **Yes** | Observable/field nets | Gives BW for double cones (conformal) |
| Mund 2001 (inspected) | Massive particle theory: isolated masses, no accidental degeneracy, asymptotic completeness, cone-localizable charges, \(d=4\) | **Yes** | Field nets with compact gauge group | Physical hypotheses not available in QRT |
| Morinelli 2018 (inspected) | Poincaré-covariant nets of standard subspaces | **Yes** | Standard subspaces | Gives a sufficient "modularity condition"; massive modular-covariant counterexamples to BW |

**Answer to "which begin with purely algebraic relationships":** Tomita–Takesaki, Wiesbrock/Araki–Zsidó, GLW, Wiesbrock's modular intersections, and Kähler–Wiesbrock (with geometry-encoding hypotheses). Summers–White start algebraically but impose absolute-geometry axioms on the modular group. Borchers needs a positive translation group but no manifold. BDFS, BGL 2002, Bisognano–Wichmann, Hislop–Longo, BGL93 and Mund assume a spacetime index set or a Poincaré representation.

### Sufficient configurations for relativistic symmetries (hierarchy H0–H6)

| Level | Algebraic configuration | Reconstructed | Additional cross-relations / spectrum conditions |
|---|---|---|---|
| H0 | \((M,\Omega)\) standard | Modular flow only | — |
| H1 | One hsm pair | Positive lightlike translations + dilations (affine \(ax+b\)) | Built in |
| H2 | Standard hsm pair, or +hsm factorization of three algebras | \(\widetilde{PSL}(2,\mathbb R)\), chiral Möbius net on \(S^1\) | Standardness (cyclic \(N'\cap M\)) |
| H3 | Two chiral H2 structures with commuting translations; or a 2D Borchers triple \((M,T(x),\Omega)\) with joint spectrum in \(\overline V_+\) | 1+1 Poincaré (boost = \(\Delta_M^{it}\)); 1+1 conformal if both chiral factors are H2 | \([U_+(a),U_-(b)]=0\); Borchers relations in both null directions; \(P_0\ge|P_1|\) (Borchers 1995 §6 compatibility, inspected in WP13) |
| H4 | Four algebras in modular-intersection position | 2+1 Poincaré net (Wiesbrock 1998) | Abstract-level only |
| H5 | Ten algebras in KW position (+ hsm and \(J\)-relations) | \(SL(2,\mathbb C)\), then 3+1 Poincaré with spectrum condition | Statement-level only; Lie-closure hypothesis |
| H6 | Any of the above plus nontrivial bounded intersections | Bounded localization | Independent hypothesis (D.7; Lechner–Scotford) |

**One hsm inclusion yields only the affine group.** A second independent null direction needs a second hsm structure whose translations commute with the first. Juxtaposing two inclusions does not give that (control 14). Lorentz boosts come from wedge modular groups. Rotations come only as products of boosts once the boost generators close into a Lorentz algebra; that closure is **modular covariance**, which is not automatic (E.4). Spacetime translations need spanning null directions plus commutativity plus the joint spectrum condition. Conformal transformations need dilation covariance, which is reconstructed in the chiral case (GLW) but not in massive theories. **No finite-algebra criterion for 3+1 is invented here.** KW is reported only at statement level, with its stated hypotheses.

## D3. Modular conjugations and the modular symmetry group

**Theorem D.3.** For a family \(\{M_r\}\) with common cyclic separating \(\Omega\) and \(G_{\rm mod}=\langle J_r,\Delta_r^{it}\rangle\):
1. Every element fixes \(\Omega\), and \(\operatorname{Ad}g\) preserves inclusions, intersections, joins and commutants.
2. Under the abstract condition of geometric modular action (the family is \(G_{\rm mod}\)-invariant), \(G_{\rm mod}\) acts by ortho-lattice automorphisms. Incidence preservation is automatic; invariance is the real condition.
3. The kernel \(K\) of the action is normal, and its unitary part is central. This is Summers–White's "central extension" structure; the kernel is the internal-symmetry/gauge redundancy.
4. Continuity, transitivity and homogeneous-space structure are not implied. In the explicit product-state family of D.3(4), \(G_{\rm mod}/K\cong\mathbb Z_2\) acts only by complementation.

**Events from algebraic regions.**
- *Intersections:* impossible. \(\bigcap_{O\ni x}\mathcal A(O)=\mathbb C1\), so all points give the same algebra.
- *Equivalence classes / filters of regions:* possible, but they need an order on regions that is already manifoldlike.
- *Fixed points of involutions:* this is Summers–White's route. Points of absolute geometry are realized by involutions in \(J\), and Minkowski space is obtained from axioms A.1–A.6. In 3+1 Minkowski space, under the Bisognano–Wichmann property (\(J_W\) acting geometrically as the wedge reflection, up to internal charge conjugation), the point reflection about \(x\) is implemented by \(J_{W_1}J_{W_2}J_{W_3}\) for three mutually orthogonal wedges with edges through \(x\). Each \(J_{W_k}\) reflects \(t\) and \(x^k\), so the product reflects all four coordinates. Products of two point reflections are translations by twice the difference.
- **No transitivity or stabilizer is assumed here.** Reconstructing \(G_{\rm mod}\cong\mathcal P_+\) does not by itself give a spacetime. One must also choose the homogeneous space (e.g. \(\mathcal P_+/\mathcal L_+\) versus the space of wedges), i.e. identify which subgroup stabilizes a point.

## D4. Bounded localization

In the chiral standard setting, \(M_a=U(a)MU(-a)\) gives \(M_a\cap M_b'\) (\(a<b\)) as the candidate interval algebra. It is nontrivial (cyclic) iff the inclusion is standard. Certificates of what can go wrong:
- **D.4 (finite no-go).** In finite dimensions, a common cyclic separating vector forces \(N=M\). Proper common-standard inclusions, and hence exact hsm, exist only in infinite dimensions (controls 11–12).
- **D.5 (expectation obstruction).** An \(\omega\)-preserving conditional expectation onto an \(\Omega\)-cyclic subalgebra forces equality. The proof is two lines and needs no Takesaki theorem.
- **D.6.** No bounded nonzero \(P\) satisfies exact dilation covariance.
- **D.7 (spectator inclusion).** Tensoring a standard hsm inclusion with any factor \(R\), \(\dim\mathcal K>1\), gives a proper common-standard hsm inclusion with \(N'\cap M=(N_0'\cap M_0)\otimes1\), which is **not cyclic**. Every modular-translation property survives; bounded localization of the spectator factor does not. Lechner–Scotford's deformations give even \(N'\cap M=\mathbb C\) (inspected in WP13). **Not every proper hsm inclusion has a standard relative commutant** (control 13).

**Beyond chiral theories.** In 1+1, \(\mathcal A_{\rm mod}(D)=T(x)MT(-x)\cap(T(y)MT(-y))'\) for a 2D Borchers triple (E.3). In higher dimensions, \(\bigcap_{W\supset D}\mathcal A(W)\). In both cases nontriviality is an *independent* hypothesis (modular nuclearity is a known sufficient criterion in 2D; not re-inspected here). Standard-subspace constructions (BGL 2002) start from a Poincaré representation and are a conditional benchmark only. Causal-complement duality enters through D5.

## D5. Field algebras versus physical observable algebras

The distinctions WP14 kept are preserved and made into theorems:
- charged field extension;
- graded locality;
- twisted Haag duality;
- observable fixed-point algebras;
- ordinary Haag duality;
- vacuum cyclic subrepresentations.

**Lemma D.8 (vacuum-sector restriction).** For a \(G\)-invariant \(\mathcal M\) with \(\Omega\) cyclic and separating:
- \(\overline{\mathcal M^G\Omega}=\mathcal H_0\);
- restriction to \(\mathcal H_0\) is an injective normal *-homomorphism on \(\mathcal M^G\);
- modular objects restrict;
- \((\mathcal M^G|_{\mathcal H_0})'=(\mathcal M')^G|_{\mathcal H_0}\).

**Commutants commute with gauge reduction after restriction to the vacuum sector**, but not on the full charged space, where \((\mathcal M^G)'\supset U(G)\). Code check C1 confirms the finite-dimensional case exactly (commutant dimension 9 on \(\mathcal H_0\) versus 75 on \(\mathcal H\)).

**Proposition D.9.** Gauge fixed points commute with intersections. Restriction to \(\mathcal H_0\) commutes with intersections whenever \(\Omega\) separates the join. When the join is everything (half-lines on the chiral line), it can fail: this is precisely the dual-net phenomenon.

**Theorem D.10 (twisted ⇒ ordinary).** With \(\gamma\in G\) central, twisted duality of the fields gives \(\mathcal A(R)'=\mathcal A(R')\) on \(\mathcal H_0\), where \(\mathcal A(R')=\mathcal F(R')^G|_{\mathcal H_0}\) is the *neutral part of the complement's field algebra*. This is the classical DHR/DR mechanism, here with a two-line modular proof.

**Theorem D.11 (exact criterion).** For \(D=W_1\cap W_2'\) with complement \(D'=W_1'\cup W_2\):
\[
\underbrace{\mathcal F(D)^G|_{\mathcal H_0}}_{\text{operational (WP14 C.15)}}\ \subset\ \underbrace{\mathcal A(W_1)\cap\mathcal A(W_2)'}_{\text{ordinary modular, separately neutral}},
\]
with equality iff the neutral part of \(\mathcal F(W_1')\vee\mathcal F(W_2)\) is generated by the separately neutral parts (N-gen). **Theorem D.11′:** for abelian \(G\), (N-gen) holds iff one neutral-generated charge transporter \(V_lV_r^*\) exists per charge sector between the two complement components.

| Situation | (N-gen)? | Consequence | Source |
|---|---|---|---|
| \(\ge2+1\), connected \(D'\), DHR transportable charges | Yes | Ordinary Haag duality of the observable net | DHR/DR (original not inspected; Müger §1 states it verbatim) |
| 1+1 massive, split wedges, nontrivial charges | **No** (D.12) | \(\mathcal A_{\rm op}(D)\subsetneq\mathcal A^{\rm ord}_{\rm mod}(D)\); the extra elements are disorder operators | D.12 here; Müger RMP 10 §6, inspected |
| 1+1 conformal, complement components touch at \(\infty\) in each chirality, transporter condition (T\(\infty\)) | **Yes** (D.13) | Ordinary-commutant observable localization holds | D.13 here |
| **WP14's limiting net** | **Yes** (D.14), modulo flagged \(L^*\) facts | \(\mathcal A_{\rm op}(D)=\mathcal A(W_1)\cap\mathcal A(W_2)'\), \(\mathcal A(W)'=\mathcal A(W')\) | D.14 here |

Code checks C2 and C3 certify the finite mechanisms:
- the local parity is mislocalized by the "ordinary commutant after fixed points" on the full space, but coincides with the complementary parity on the even sector;
- with a split (product) structure, the transporter \(c_lc_r^\dagger\) is not generated by separately neutral operators (4 versus 6 dimensions).

**Answer to D5's question.** The general QRT localization theorem should be formulated *for field algebras with a declared gauge reduction*: twisted-field localization, then fixed points, then restriction to \(\mathcal H_0\). The physical observable formulation with ordinary commutants is then a **theorem** under (N-gen), and is **false** without it. \((\mathcal A\cap\mathcal B')^G\) can be identified with intersections and commutants formed after taking fixed points exactly when:
- for intersections, \(\Omega\) separates the join (D.9);
- for commutants, one works on \(\mathcal H_0\) (D.8);
- for relative commutants of anchors, (N-gen) holds (D.11).

Gauge reduction does not commute with localization operations in general.

## D6. Modular scaling beyond WP14

**Imported general theorem (WP15B B.1, abstracted from WP14C C.2).** For positive contractions \(C_a\to C\) strongly with \(\ker C=\ker(1-C)=0\):
- \(F_s(C_a)\to F_s(C)\) strongly, uniformly on compact \(s\)-sets, with \(F_s(z)=e^{-is\log((1-z)/z)}\);
- arbitrary bounded endpoint conventions are allowed in the cutoffs, and no uniform spectral gap is needed;
- the proof is a spectral-tail estimate using \(|F_s|=1\).

**New here.**
- **D.15:** the endpoint-atom hypothesis cannot be dropped. \(C_a=1/a\to0\), yet \(F_s(C_a)\) oscillates without a limit.
- **D.16:** if the modular groups of hsm pairs converge strongly, their translation groups converge, and the limit has positive generator. This does not make finite regulators hsm (D.4) and says nothing about conjugations or relative commutants.

**General functional calculus versus physical identification.**
- The B.1 statement is functional analysis.
- Identifying \(\log((1-C)/C)\) with a *physical* modular generator is a quasifree theorem: Araki's KMS identification for CAR, inspected in WP14, or Araki–Woods/Dereziński for regular CCR (WP15B B.2).
- For non-Gaussian states the sufficient route is:
  1. a common representation with convergent local algebras;
  2. strong-resolvent convergence of the actual \(\log\Delta_a\) on the physical cyclic space (equivalently, by Trotter–Kato **[L*]**, strong convergence of \(\Delta_a^{is}\) uniformly on compacts), e.g. via the Mosco-form criterion of WP15B B5;
  3. a KMS identification of the limit flow;
  4. **localization proved in the limit**, never by interchanging limits with intersections.
- No general non-Gaussian existence theorem is proved. **Convergence of modular flows does not imply convergence of conjugations, relative commutants or intersections** (WP15B §B6 counterexamples; D.7; D.9).

## D7. Status

M2 (conditional modular reconstruction hierarchy) is reached. It rests on the credited theorems, organized by their geometric input, and on new insufficiency certificates (D.4–D.7) and the gauge-reduction theorem (D.8–D.14). Controls 8–18 are certified in the [negative-control ledger](ledgers/negative_control_ledger.md).
