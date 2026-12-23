# Adjacent-region completion and the sign of statistical focusing

The choice of retained algebra determines which exterior entropy can balance the matter boost. Transferring the geometry-bearing registers across the retained boundary adds a **conditional entropy with a plus sign**. This follows by optimizing over nested feasible sets. A second result concerns composition over space. Under a null-plane vacuum modular hypothesis, one-ray measurements determine the response on arbitrary unions of independently displaced rays. Together these statements give a positive statistical prediction for how exterior availability varies with a cut. Comparing that prediction with the independently priced transverse area is a separate physical identification.

## 1. Moving a register from the receiver into the completion

Let \(M,R,E\) be finite tensor factors for measured matter, measured geometric registers, and the remaining exterior. They may be coupled in the state and dynamics. Let \(\mathcal P_s\) be the **same** compact set of physically allowed joint states for both comparisons, including preparation and energy restrictions. At given, jointly reachable marginals \(r_M=\operatorname{Tr}_R r_{MR}\), define
\[
 H_X^*(s)=\max_{\omega\in\mathcal P_s,\ \omega_X=r_X} S(\omega),
 \qquad C_X(s)=H_X^*(s)-S(r_X),\quad X=M,MR .
\]
Thus \(C_M\) optimizes \(S(RE|M)\), and \(C_{MR}\) optimizes \(S(E|MR)\). These quantities refer to distinct physical readouts of the same complete preparation. All logarithms use base \(e\).

**Nested completion law.** At finite displacement,
\[
 C_M=C_{MR}+S(R|M)+\Gamma,\qquad
 \Gamma=H_M^*-H_{MR}^*\geq0 .
\]
Indeed, every completion respecting the joint \(MR\) reading respects its \(M\) reading. Subtracting the two maxima leaves exactly the difference of the two retained entropies. Equality of the maxima holds precisely when some maximizing extension for \(M\) also gives the specified \(MR\) reading. Repeating this argument on \(X\subset Y\subset Z\) gives \(\Gamma_{X:Z}=\Gamma_{X:Y}+\Gamma_{Y:Z}\) for consistent marginals and the same global constraints. Conditional entropies telescope as well. These are statements about extrema, including in the presence of entanglement.

At a shared optimizer \(\Gamma(0)=0\), two-sided differentiability gives \(\Gamma'(0)=0\). A finite-gap pure vacuum supplies an alternative hypothesis independent of differentiating an optimum. If its gap on the admissible sector is \(\Delta>0\) and all competitors have excess energy at most \(O(s^2)\), their total excited weight is bounded by \(\varepsilon=O(s^2)/\Delta\). In total dimension \(D\), dephasing the vacuum versus its complement and maximizing on the complement gives \(S(\omega)\le h_2(\varepsilon)+\varepsilon\log(D-1)=o(|s|)\) for sufficiently small \(s\). Feasibility of both marginal readings then bounds each \(H_X^*(s)\), hence \(\Gamma(s)\), by this same small quantity. This argument is at fixed cutoff. A continuum application needs control of its limits. A faithful tracial shell gives another way to obtain the completion first law via relative entropy. [Prior single-marginal completion theorem](../QRT_completion_foundation/operator/README.md)

On first-law tangents with suitable fixed supports,
\[
 \dot C_M=\dot C_{MR}+\dot S(R|M)
          =\dot C_{MR}+\dot{\langle K_R\rangle}-\dot I(M:R).
\]
If the physical completion hypothesis gives \(\dot C_{MR}=-\dot{\langle K_{MR}\rangle}\), the modular first law gives \(\dot C_M=-\dot{\langle K_M\rangle}\). Here every \(K\) is fixed at the reference and \(K_{\mathrm{corr}}=K_{MR}-K_M-K_R\) contributes \(-\dot I\). No stationarity of \(K_{MR}\) is required. On the previously established BCC orbit, the full completion has leading slope \(+\eta\dot A|_V\), the frame entropy has slope \(-\eta\dot A|_V\), and the matter and mutual-information slopes vanish at that order. Their sum for \(C_M\) consequently vanishes. The correct oriented target for a matter-sourced relation is
\[
 \dot C_{MR}+\dot S(R|M)\ \overset{?}{=}\ \eta\dot A|_V ,
\]
when \(\dot\Gamma=0\). Assigning the \(MR\)-receiver coefficient directly to \(C_M\) on the old squeeze would count the response of the released registers twice. [Original charge measurements](../QRT_shared_frame_charges/modular/README.md)

### A prediction for geometric records before reading them

There is more information in the second derivative of the same optimization. Take a finite-dimensional, **faithful** reference \(\sigma\) maximizing entropy on a physically specified affine slice. Work on its trace-zero tangent space \(V\), keeping the slice constraints fixed, and consider straight, feasible paths of retained records. Assume the reference is in the relative interior on its support. Let \(\mathcal L_X\) be the actual linear readout on \(V\). Use the entropy Hessian metric
\[
 g_\sigma(u,v)=\operatorname{Tr}\{u\,D\log_\sigma[v]\},\qquad
 D\log_\sigma[v]=\int_0^\infty(\sigma+t)^{-1}v(\sigma+t)^{-1}\,dt .
\]
For either record define \(u_X\) as the unique least-norm lift of \(\dot r_X\) in this metric. At the reference the entropy gradient annihilates \(V\). Its next term is \(-g_\sigma(u,u)/2\). Strict positivity on \(V\) and interiority give smooth local constrained maximizers after dependent constraints are removed. Equivalently their linearized stationarity equations set \(g_\sigma(u_X,z)=0\) for every \(z\) in the readout kernel. Hence \(H_X^{*\,\prime\prime}=-g_\sigma(u_X,u_X)\). Since \(u_{MR}-u_M\in\ker\mathcal L_M\),
\[
 \boxed{\ \Gamma''(0)=g_\sigma(u_{MR}-u_M,u_{MR}-u_M)\ } .
\]

The matter reading, the reference, and the physical constraints give a **parameter-free prediction** \(\mathcal L_{MR} u_M\) for the extra geometric records of the entropy-optimal preparation. The slack has zero curvature precisely when this prediction reproduces the observed joint tangent. For an observable \(O\) determined by those records, the discrepancy from the inferred expectation slope is bounded by \(\|O\|_{g_\sigma,*}\sqrt{\Gamma''(0)}\), where the dual norm is on \(V\). For a differentiable rod reconstruction one may use its derivative at the reference in place of \(O\). Whether the physical preparations select these optimal lifts, and whether the *predicted* rods carry the correct area response, remain testable physical statements. This Hessian theorem concerns faithful references. A pure vacuum with an energy budget \(O(s^2)\) can have \(s^2\log(1/|s|)\) corrections.

The signed area equation on **every** matter-optimal lift has a concise test. Within the physical tangent space, further restricted to the specified fixed-volume protocol, take \(g_\sigma\)-gradient representatives \(a\) for the rod-area covector and \(k\) for \(u\mapsto\operatorname{Tr}(K_M\,\mathcal L_Mu)\). The latter annihilates \(\ker\mathcal L_M\). Let \(P_M\) project onto the orthogonal complement of that kernel. The complete set of optimal lifts spans \(\operatorname{ran}P_M\) on reachable matter directions. Therefore the necessary and sufficient condition at the reference is \(\eta P_M a=-k\). This test needs the independently measured price derivative, the physical affine constraints, the matter state, and the calibrated coefficient. It does not impose a relation between a source and a gravitational field in advance. If the fixed-volume protocol involves moving the readout, its explicit derivative must also be included in the covectors.

The verification uses a four-level diagonal Gibbs reference at a fixed mean energy. Only one matter occupation slope is supplied to the optimum. The inferred outside-one slope is \(-0.181887\); an independently specified joint readout has slope \(-0.229321\). The metric predicts \(\Gamma''=0.105841859\). Maximizing both entropies directly at positive and negative finite displacement gives \(0.105841852\). This is an algebraic check of the projection formula. [Calculation](verify_markov.py) · [Numerical certificate](markov_checks.json)

## 2. What two adjacent marginals can determine

Take three touching regulated pieces \(A,B,C\). Fix reachable marginals \(r_{AB},r_{BC}\) with the same \(r_B\). Over a specified nonempty compact set of physical extensions, let \(I_*=\min I(A:C|B)\). For fixed marginals the entropies \(S(AB),S(BC),S(B)\) are constants. Therefore
\[
 \max S(ABC)=S(AB)+S(BC)-S(B)-I_* ,
 \qquad \max S(C|AB)=S(C|B)-I_* .
\]
Reorienting the addition gives \(\max S(A|BC)=S(A|B)-I_*\). The same nonnegative defect appears at either orientation. \(I_*=0\) exactly when the compatible extensions include a quantum Markov extension. Marginal consistency alone does not guarantee this. Further physical constraints can raise \(I_*\). At a differentiable two-sided point attaining zero its first derivative vanishes, so the correction can first enter at higher order.

For a faithful Markov **reference** \(\sigma\), its regulated modular operators on the common tensor product obey
\[
 K_{ABC}-K_{AB}=K_{BC}-K_B .
\]
One proof uses the direct-sum decomposition of \(B\) into left and right factors in each Markov block. There \(\sigma_{ABC}\) is \(p_j\,\sigma_{A B_L^j}\otimes\sigma_{B_R^j C}\), and the logarithms subtract directly. The identity is stronger than equality of one expectation. On nonfaithful algebras support embeddings require care. This argument distinguishes a Markov extension permitted by a choice of marginals from a vacuum independently shown to be that extension. It yields a boundary increment with an orientation set by adjoining or removing a region. It does not identify that increment with a physical rotation of the frames or fix the probability weight of the boundary sectors. [Hayden, Jozsa, Petz and Winter](https://arxiv.org/abs/quant-ph/0304007)

**Independent optimum and sign check.** Take the pair marginals of three qubits in \(|W\rangle=(|100\rangle+|010\rangle+|001\rangle)/\sqrt3\). Each pair has support on \(|00\rangle, (|01\rangle+|10\rangle)/\sqrt2\). Intersecting the two allowed pair supports in the global space leaves only \(|000\rangle,|W\rangle\). The fixed one-qubit marginals give mean total occupation one, which selects \(|W\rangle\langle W|\) uniquely on this subspace. Thus \(I_*=h_2(1/3)=0.63651417\) nats and the optimized \(S(C|AB)=-h_2(1/3)\) while \(S(C|B)=0\). If the common preparation constraint fixes \(BC\), retaining \(B\) alone permits an unbiased independent \(A\). Then \(C_B=\log2\), \(C_{AB}=-h_2(1/3)\), and \(\Gamma=\log2+h_2(1/3)\). In a separate faithful Markov example the log-sewing residual was \(3.45\,10^{-14}\) despite embedded marginal modular operators with commutator norm \(3.01\). These are finite linear-algebra certificates of the optimization and orientation. [Verification script](verify_markov.py) · [Results](markov_checks.json)

## 3. How many independent null-cut measurements are needed?

Discretize a family of cuts of a common null sheet into \(m\) transverse pencils with independently chosen affine thresholds \(f_i\) from finite chains. Baseline \(0\) denotes their lowest values. Assume the reference modular variations on these cuts obey the inclusion–exclusion relation for pointwise maxima and minima. The continuum vacuum on eligible cuts of a null plane provides a setting for this hypothesis. Each finite regulator must justify its implementation. For a common smooth null congruence before caustics, the intrinsic screen area of a cut is the sum or transverse integral of its local screen density at its affine threshold. The null generator is in the kernel of the sheet metric, so transverse gradients of the threshold do not enter the area. For a state variation, transport all cuts with the same generator labeling and affine calibration. [Null vacuum modular theorem](https://arxiv.org/abs/1703.10656) · [Earlier QRT overlap analysis](../QRT_completion_foundation/exterior/README.md)

A scalar or vector quantity \(L\) on this product of chains satisfies
\[
 L(f)+L(g)=L(f\vee g)+L(f\wedge g)
\]
if and only if
\[
 L(f)=L(0)+\sum_{i=1}^m \big[L(e_i f_i)-L(0)\big].
\]
Here \(e_i x\) advances only pencil \(i\). To prove necessity join the nonzero single-pencil cuts in succession. Each intersection with the already joined pencils is the baseline. Sufficiency follows by reordering the two local thresholds independently in every summand. Consequently a baseline and all single-pencil readings suffice for arbitrary multi-pencil cuts, and sewing leaves their profiles free. If each of the joins in this proof has absolute defect at most \(\epsilon\), the reconstruction error is bounded by \((k-1)\epsilon\) for a cut moving \(k\ge1\) pencils. A small reference conditional mutual information alone gives no such bound on the first-law response without supplementary estimates.

For four three-position pencils, the baseline and eight displaced single-pencil readings reconstruct all 81 cuts. The verification script checks all 6,561 ordered-pair identities using exact integer arithmetic.

Apply this result to \(L(f)=\dot{\langle K_M(f)\rangle}+\eta\dot A(f)\) if the modular and geometric inputs both have the stated valuation. It propagates tests on the elementary cuts to their unions. It cannot determine \(\eta\) or the single-pencil discrepancies. This strengthens the earlier overlap observation by giving a sufficient elementary measurement set and a quantitative composition error.

## 4. A positive prediction from exterior availability

Suppose the chosen vacuum and the common-family regulator give both the matter-receiver completion first law and the vacuum null-plane modular generator. The latter gives, with the same affine clock \(v\), flat reference screen measure \(dA_0\), and fixed state tangent,
\[
 \dot C_M[f]=-\frac{2\pi}{\hbar}\int dA_0(y)
       \int_{f(y)}^\infty (v-f(y))\,\dot T_{kk}(v,y)\,dv .
\]
Use finite vacuum-subtracted slopes. The modular formula requires its local-algebra and stress-tensor hypotheses. The completion derivative must hold for the same observables, preparations and cuts, with shape regularity sufficient for the following differentiations. These two premises have separate proofs in their respective settings. Their simultaneous validity for arbitrary inhomogeneous interacting BCC vacua remains conditional. [Casini, Testé and Torroba](https://arxiv.org/abs/1703.10656)

For a pencil of reference area \(a_0\), let \(c(v)\) be its contribution to \(\dot C_M\) at threshold \(v\), per unit reference area. For a finite pencil interpret the stress on the right as its transverse average. Two derivatives with respect to the threshold give
\[
 c''(v)=-\frac{2\pi}{\hbar}\dot T_{kk}(v).
\]
This is a statistical focusing equation for the **capacity of exterior completions**. The two integrations implicit in reconstructing a profile require anchors. For compactly supported flux the modular formula gives \(c=c'=0\) to the future of the pulse. The result also holds in the distributional sense with suitable decay. It follows from state variation and displacement of the cut without prescribing any geometric action.

On a flat, nonexpanding, shear-free reference congruence, linearized Raychaudhuri independently gives \(a''(v)/a_0=-\dot R_{kk}(v)\), with \(a(v)\) the **variation** of screen area. Thus the residual in the proposed identification has local source
\[
 \big[c(v)-\eta\,a(v)/a_0\big]''
 =-\frac{2\pi}{\hbar}\dot T_{kk}(v)+\eta\dot R_{kk}(v).
\]
With matching value and expansion anchors the equality of the two profiles is equivalent to equality of the two sources. Statistical focusing therefore specifies what a reconstructed screen must physically do, including sign and affine dependence. Neither a geometric Ricci response nor a transverse area coefficient has been inserted into the statistical prediction. Showing that actual rods follow it is the outstanding input. A finite causal-diamond waist also has a spacetime trace contribution; an arbitrary null-plane cut is not interchangeable with a fixed-proper-volume ball. [Finite characteristic-to-waist identity](../QRT_null_focusing/README.md)

