# What a translated receiver can retain

Consider copies of an oriented receiver, labeled by the reading \(v\) of an independently calibrated clock along its path. First hold the transverse launch labels fixed. A different physical receiver, its joint algebra with another aperture, and a different choice of observer clock each require a specified experimental transformation. The following result concerns the statistics of transported translation charge. Its premises can be tested before comparing a single geometric area.

## A uniqueness and composition result

Let \(d\mu_X(u)\) be the signed first variation of the translation charge delivered near clock reading \(u\), for a physical preparation tangent \(X\). A localized event of charge \(p\) has units conjugate to those of the clock coordinate, so that \(p\,du\) has units of action. Impulses are idealizations of calibrated narrow pulses. Assume the following properties for a candidate linear receiver record.

1. Translation of pulse and cut together preserves the reading. The receiver accepts events on the future side of its cut. The reading of a localized event is linear in its signed charge after fixing all other physical budgets.
2. Contributions of resolved disjoint events add. The record on general admissible profiles is recovered from their finite-bin sums. For clarity, assume finite total variation and finite absolute first moment. The convergence required here is convergence against continuous test functions of at most linear growth, with uniformly controlled moment tails. This avoids assuming that a smooth pulse is close in total-variation norm to a sum of point masses.
3. There is a physical dilation symmetry of the reference receiver on the resolved range. Under an active dilation about the cut by \(\lambda>0\), separations become \(\lambda r\), localized translation charges become \(p/\lambda\), and the scalar record is invariant. Other detector scales must either transform as stipulated by the experiment or be absent on this range. A change of units alone cannot establish this symmetry.

**Proposition.** On a charge-sufficient family satisfying these hypotheses, the record is proportional to

\[
B_v[X]=\int_{[v,\infty)}(u-v)\,d\mu_X(u).
\]

Indeed, a single accepted impulse reads \(p\,f(u-v)\) by linearity and covariance under translations. Dilation gives \(f(\lambda r)=\lambda f(r)\), hence \(f(r)=r f(1)\) for \(r>0\) and \(f(0)=0\) for a finite response right at the cut. Additivity and convergence of the bins extend this result to the stated profile class. For vector-valued charge the same argument leaves a covector on its internal components. Independent probes must identify which combination generates the measured translations. The hypothesis of charge sufficiency has content: preparations with the same entire measured charge profile must give the same reading. Internal polarization, endpoint degrees of freedom or unresolved coherence can violate this condition. If only some impulses are preparable, uniqueness applies on their attainable linear span. With a fixed active resolution \(\epsilon\), dimensional covariance alone permits \(f_\epsilon(r)=\epsilon F(r/\epsilon)\) in suitable common units.

For an interval \(I=[a,b)\), define \(p_I=\int_I d\mu\) and \(b_I=\int_I(u-a)d\mu\). If \(I\) and \(J\) are adjacent, specify a record by its length, charge and first moment. Concatenation acts by

\[
(r,p,b)\circ(s,q,c)=(r+s,\ p+q,\ b+c+rq).
\]

The cross term comes from transporting the origin of the second receiver. Associativity can be checked on three consecutive intervals, where the contribution of the third charge is its value times the sum of the preceding lengths. The moment difference on exchanging two physically reorderable pieces is \(rq-sp\). This is an order-sensitive statistical prediction at the same total length and charge. For example, a piece of length \(r\) with zero perturbed charge inserted before a pulse of charge \(q\) shifts its moment by \(rq\); insertion after the pulse gives zero shift. This uses the ordinary affine transformation group of the receiver and has no area parameter. Time-ordering of physical quantum operations can also alter the prepared charge profiles. The test calls for checking the profiles and controlling for that independent effect.

The cut record is indexed by the entire family \((k,v,\Sigma)\), with direction \(k\) and aperture \(\Sigma\). For \(u'=\lambda u+\beta\), \(d\mu'(u')=d\mu(u)/\lambda\) under matched transport, so \(B'_{v'}=B_v\). In the relativistic sector \(k'=dx/du'=k/\lambda\) yields the corresponding \(T_{k'k'}=T_{kk}/\lambda^2\). Changes of transverse coordinates require pushing forward the aperture measure as well. Additive flux records can be summed over disjoint apertures, and rotation maps the record to that of the transformed source and screen if the reference operations implement the rotation. An untransported physical source can give different values on different orientations. Applying one rotationally invariant calibration leaves the relative response of inequivalent internal sectors an independent question. Joining entropies requires the joint completion and correlation terms.

## When does the record equal modular energy?

In a standard wedge pair \((\mathcal M,\Omega)\), suppose a strongly continuous, positive-energy translation \(U(a)\) fixes \(\Omega\) and satisfies \(U(a)\mathcal M U(a)^*\subseteq\mathcal M\) for \(a\geq0\). In one modular-time convention the Borchers relation reads \(\Delta^{it}U(a)\Delta^{-it}=U(e^{-2\pi t}a)\). This fixes the magnitude \(2\pi\) of the dilation speed in dimensionless modular time. For nearby cuts in the free characteristic-data sector previously analyzed in QRT, the polar isometries of the cross-cut correlations act as affine reflections on matched exterior and receiver modes. After extension, two such reflections compose to a translation with displacement twice the cut separation. This is a concrete way to calibrate the shift. A generic polar isometry, by itself, supplies neither a faithful modular inclusion nor the positive spectrum of its translation generator. [Borchers, modular translations](https://www.numdam.org/article/AIHPA_1995__63_4_331_0.pdf) · [QRT partner and positive-weight calculation](../../quantum-transport/common-transport/null/README.md)

To identify the *one-sided* physical modular charge requires further information. The accepted translation-charge density must be the physical stress flux, including the interaction contributions of the specified algebra. The local Ward identity must implement a displacement \(\delta u(u)\) by that stress density with action normalization \(1/\hbar\). The geometric modular flow about \(v\) then displaces an event by \(2\pi(u-v)\) per unit modular time, with the orientation chosen so the wedge modular energy has the positive boost convention. When the physical wedge localization, boundary prescription and vacuum subtraction give this local generator, one obtains

\[
\delta\langle K_v\rangle=\frac{2\pi}{\hbar}
\int_\Sigma dA_0\int_v^\infty(u-v)\delta T_{kk}(u,y)\,du .
\]

The *full* modular generator of a standard pair can include the complementary charge with opposite sign. Its transformation of translations does not alone recover a one-sided reduced charge, a complete stress density, an edge contribution or a finite-region modular Hamiltonian. Outside a valid null algebra, the uniqueness proposition constrains only the charge-sufficient scalar part of the response. In the QRT completion domain one additionally needs the first-order completion balance \(\delta C_M=-\delta\langle K_M\rangle\) on the chosen budget-preserving preparations. These conditions establish the statistical side independently of any optical area measurement. [Null-plane modular generators and their domain](https://arxiv.org/abs/1703.10656) · [Previous chiral receiver calculations](../phase-transitions/observer/README.md)

The polar decomposition \(X_R=W_RH_R\) separates two experimental questions. Composition of \(W_R\) may register where a mode is transported. Its conditional occupations or the singular values carried by \(H_R\) can still change. Simultaneously transporting the state and the regional algebra by a unitary preserves the reduced spectrum. Attributing a change of available information to the translation therefore requires a state variation relative to the transported receiver, or a specified change of the degrees of freedom it accepts. A reproducible test compares a partner shift, a conditional occupation and an independent translation charge on identically prepared copies.

For nested receivers with reference state restrictions \(\Omega_v\), relative entropy \(D(\rho_v\Vert\Omega_v)\) decreases under restriction to a smaller receiver. Under the sufficiency hypotheses of the recovery theorem, equality means that the discarded receiver data can be statistically recovered for that pair. At a differentiable faithful reference, the first variation of \(D(\rho_v\Vert\Omega_v)\) in the prepared state vanishes. Its second variation measures distinguishability of the perturbation. The signed *linear* moment instead enters the modular first law. This distinction allows a separate test of which receiver changes lose information, even when the first-order modular energies agree. [Petz, sufficiency of quantum subalgebras](https://math.bme.hu/~petz/pdf/29suff.pdf)

## What is actually conserved?

Write the measured flux as \(d\mu(u)=j(u)\,du\) per reference aperture, with \(P_v=\int_v^\infty j(u)\,du\). Under the finite-moment condition,

\[
\partial_vB_v=-P_v,\qquad \partial_v^2B_v=j(v)
\]

in distributions. The localized source and future anchor \(B_\infty=P_\infty=0\) select the solution. Finite observing windows require two measured terminal quantities, \(B_b\) and \(P_b\), since \(B_a=b_{[a,b)}+B_b+(b-a)P_b\). Failure to measure these adds an undetermined affine function when one infers a record from its second derivative.

Let \(t\) be laboratory evolution, distinct from the cut coordinate \(v\). If native redistribution obeys \(\partial_t j=-\partial_u F+\sigma\), where \(F\) is transported charge current and \(\sigma\) is local production or exchange with unresolved channels, then, for a moving cut and sufficient decay at future infinity,

\[
\frac{dB_{v(t)}}{dt}
=-\dot v\,P_v+\int_v^\infty F\,du+\int_v^\infty(u-v)\sigma\,du .
\]

An outward transverse current must also be included for a bounded aperture. A pulse retaining its charge while translating rigidly by \(a\) within the accepted region changes the moment by \(aP_v\). Modular evolution at a fixed cut preserves its own modular generator, and statistical equilibration can preserve other particular moments under the displayed balance condition. In general, if an equilibration channel preserves \(B_v\) on the physical tangent family for *every* cut, it preserves the whole resolved flux distribution on that family by taking two distributional derivatives. Thus treating every modular record as individually conserved would also freeze the very longitudinal redistribution one wants to study. Transport covariance and a continuity law allow a richer family of records to evolve.

Three equally spaced cuts measure a resolution-dependent average of the source without fitting a lapse or a coupling:

\[
\frac{B_{v-h}-2B_v+B_{v+h}}{h^2}
=\int_{-h}^{h}\frac{h-|z|}{h^2}\,j(v+z)\,dz .
\]

For twice differentiable \(j\) the difference from \(j(v)\) is bounded by \(h^2\sup_{|z|\le h}|j''(v+z)|/12\). This statistic cancels both affine-anchor ambiguities. It compares the directly measured translation flux with the modular response of neighboring cuts. It can also test whether a proposed coarse-graining commutes with moving the receiver, provided the clocks and the physical resolution transform together.

There is a directional prediction for transport with positive charge weights. Let a physically measured stochastic redistribution kernel \(K(u,dw)\) preserve the centroid of *each* event, \(\int wK(u,dw)=u\). For a positive input charge measure \(\mu\), the output measure \(\nu=\mu K\) has the same total charge and global first moment. Yet for every cut

\[
B_v[\nu]-B_v[\mu]=\int d\mu(u)
\left[\int (w-v)_+K(u,dw)-(u-v)_+\right]\ \geq\ 0 .
\]

This is Jensen's inequality for the convex cut response. The inequality is strict when a set of input events of positive weight spreads across both sides of that cut. For example, a native redistribution that shifts an event to \(u-h\) or \(u+h\) with equal probability changes the moment by exactly half the three-cut second difference above. Local clock jitter with measured transition probabilities can therefore alter the receiver record even while the two global budgets remain fixed. Positivity of the input measure is essential for the inequality. Arbitrary vacuum-subtracted quantum stresses remain signed and obey the composition and tomography identities without this ordering.

The remaining optical test is independent. At the same labelled cuts a transverse strain gives \(d_n=\tfrac12(\operatorname{tr}h-n^\mathsf Thn)\) when the rods, ray bundle and clocks define a common geometry. A successful statistical sector must transfer the resource record to those spacings with one independently calibrated conversion on all allowed orientations and histories. Translation composition determines the longitudinal moment and how to test it. It leaves that transverse conversion and its absolute entropy normalization to separate physical evidence.
