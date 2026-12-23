# When do two modular rays carry Lorentzian resource prices?

There is an exact test for the suggested product. Two positive price functions can preserve their product under every reciprocal dilation and still scale with the wrong exponent. Measuring the composition of adjacent intervals determines whether a price measures an affine displacement. This test can precede any comparison with gravity.

## What the modular operators provide

Use the manuscript convention \(\sigma_t^{\mathcal M}=\operatorname{Ad}\Delta_{\mathcal M}^{it}\). With \(\Omega\) cyclic and separating for both \(\mathcal N\subset\mathcal M\), suppose \(\sigma_t^{\mathcal M}(\mathcal N)\subseteq\mathcal N\) for every \(t\leq 0\). The half-sided modular inclusion theorem gives a positive translation generator \(P\), the unitary group \(U(a)=e^{iaP}\), and

\[
 \Delta_{\mathcal M}^{it}U(a)\Delta_{\mathcal M}^{-it}
      =U(e^{-2\pi t}a),\qquad
 \mathcal N=U(1)\mathcal M U(-1).
\]

The relative placement of the two algebras fixes what is meant by translation parameter one. Its physical value in metres or seconds still requires a rod or clock. In a finite faithful standard representation, \(\Delta^{it}\) acts on the algebra as \(\operatorname{Ad}\sigma^{it}\). The proposal uses \(K=-\log\sigma\) and \(\operatorname{Ad}e^{isK}\), which reverses this time convention. Interchanging the labels of the expanding and contracting rays leaves the product test below invariant. [Araki and Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061) · [Manuscript localization theorem](../../../../manuscripts/geometry-of-relationships/source/sections/s4_localization.tex)

To speak of two rays, suppose there are two nontrivial, strongly commuting translation groups \(U_\pm\), with independent displacements and positive generators in a common standard representation. Suppose the **same** modular group \(D_s\) satisfies

\[
D_sU_+(u)D_s^*=U_+(\lambda u),\qquad
D_sU_-(v)D_s^*=U_-(v/\lambda),\qquad \lambda=e^{2\pi s}.
\]

These relations hold, with suitable labels, for two opposite half-lines in a product of suitable chiral vacuum nets. The chiral input supplies both nets, their vacuum and a locality structure. For reconstruction one must establish the two relations, the joint translation spectrum and the identification of the bounded operational regions. Common cyclicity for the relative commutant enters standard-inclusion reconstruction of a chiral net. Two unrelated inclusion pairs can have different modular groups and need not define one boost. [Guido, Longo and Wiesbrock, Corollary 1.7](https://arxiv.org/abs/hep-th/9703129) · [Prior two-ray construction](../../../../research-history/experiments/reports/WP4B_emergent_locality_time_spacetime.md)

The prior WP6 controls found proper local algebras whose orbit on the reference vector was too small to satisfy common cyclicity. The free-field wedge calibration and Dirac walk retained externally specified localization or ports. The later operational-interval results identify conditions under which genuine modular localization can be reconstructed, while the path service shows when counted channel crossings determine a spatial price. They leave the price of a specified moving null service to be measured. [WP6 common-standardness tests](../../../../research-history/experiments/reports/WP6D_modular_and_alternative_spacetime_reconstruction.md) · [Operational interval theorem](../../../../manuscripts/geometry-of-relationships/source/sections/s4_localization.tex) · [Path-service result](../../../../research-history/working-papers/wp15-variational-principles/WP15B_universal_spectral_modular_geometry.md)

## The price test and its converse

Suppose physical endpoint interventions specify services \(\mathcal T_\pm(a)\) for positive translated separations \(a\), and the price is translation invariant along each ray. Write \(p_\pm(a)>0\) for their measured log spectral prices, or controlled intensive limits of such prices. Fix the reference state, allowed operations, units, error and success convention before the displacements. To connect the theorem to this experiment one must verify that the transformation carries the endpoint operations to those defining the transformed separation. The same vacuum being invariant under the modular group says nothing about the costs charged by a fixed detector. Transporting the reference, operations, units and evaluating spectral point jointly can instead preserve the price of the whole transported task.

**Product test.** Suppose for every \(u,v,\lambda>0\),

\[
p_+(\lambda u)p_-(v/\lambda)=p_+(u)p_-(v).
\]

Then \(p_+(\lambda u)/p_+(u)=p_-(v)/p_-(v/\lambda)=h(\lambda)>0\) is independent of \(u,v\). Applying two dilations proves \(h(\lambda\mu)=h(\lambda)h(\mu)\). If either price is measurable or monotone, the measurable or monotone Cauchy equation applied to \(\log h(e^x)\) gives \(h(\lambda)=\lambda^q\). Thus \(p_\pm(a)=\kappa_\pm a^q\) with the **same exponent**. Any common \(q\) gives a constant product along every boost orbit, including the uninformative case \(q=0\). A single orbit or a single initial pair gives still less information.

**Serial composition test.** A sufficient extra physical relation is that serving adjacent segments of displacements \(a,b\) costs the tensor sum of the independent tasks at those lengths, in the sense of equal log price,

\[
p_\pm(a+b)=p_\pm(a)+p_\pm(b).
\]

An asymptotic resource equivalence of the joined service and the tensor product of the two services suffices, including any interface, heralding, retry and correlation costs. Tensor multiplicativity of \(F\) only prices genuine tensor products. It makes no assertion about physical concatenation. Under the all-displacements product law, even the doubling check \(p_+(2a)=2p_+(a)\) at one nonzero \(a\) fixes \(q=1\). Alternatively, without assuming product invariance, positivity and exact additivity on each ray imply monotonicity and hence \(p_\pm(a)=\kappa_\pm a\) by rational approximation. In this case the modular dilation of endpoints predicts both reciprocal *linear* scalings and their invariant product. Dimensionalized slopes require independent calibration.

**Elementary counterexamples with genuine spectral evaluations.** For each ray use a bipartite Bell tensor \(E(2)\) and the flattening-rank spectral point, for which \(C(E(2)^{\otimes m})=m\). Put \(\lfloor N f(a)\rfloor\) such pairs in a task and divide its measured log rank by \(N\). The intensive price differs from \(f(a)\) by less than \(1/N\). If \(f(a)=a\), the endpoint law and the extensive price agree. If \(f(a)=a^2\) on both rays, the product is still invariant in the limit but the two weights are \(e^{\pm4\pi s}\), and the cost of doubling a segment quadruples. Even \(f(a)=\sqrt a\) defines a translation-invariant metric on each line and passes the product test, with the wrong scaling and failure of serial additivity. Different exponents in the two sectors can already break the product. The register-counting schedules in this example are declared inputs. They test the inference from product invariance and qualify what a positive benchmark can show. A microscopic algebra whose modular unitary itself prepares or transports these Bell batches has not been supplied. [Exact finite-register check](../code/null_price_controls.py) · [Computed records](../results/null_price_controls.json)

## From unsigned prices to a spacetime interval

Prices of resources are nonnegative. Prescribe the orientation of each displacement operationally, for instance by emission, arrival or order of the marked endpoints. If the linear scaling test passes, write \(X^\pm=b_\pm\operatorname{sgn}(\Delta u_\pm)p_\pm(|\Delta u_\pm|)\), with \(X^\pm=0\) at zero displacement. Then \(-X^+X^-\) is invariant. It acquires the meaning of a signed spacetime squared interval only after the null axes, common origin, clock and spatial distance have been identified in the same system. With \(X^\pm=c\,\Delta t\pm\Delta x\), it is \(-c^2\Delta t^2+\Delta x^2\). A spatial rod can fix the product of units, while an independently synchronized inertial frame fixes the residual reciprocal rescaling of those units. A laboratory clock tests the rate of the resulting time coordinate. The dimensionless modular parameter itself describes rapidity in this representation. To identify a distance at equal time one must compare \(-X^+X^-\) there with the independently reconstructed squared spatial distance over held-out pairs.

This experiment concerns one space and one time direction. Extending the conclusion would require compatible boosts in different spatial directions and the correct mixed commutators, cone and spatial metric. A finite diamond also deserves a separate test. On a conformal interval \((a,b)\) the manuscript's modular convention gives \(\dot x=-2\pi(x-a)(b-x)/(b-a)\). Therefore \(z(x)=(x-a)/(b-x)\) obeys \(z(x_t)=e^{-2\pi t}z(x_0)\). The coordinate difference of two interior endpoints generally has a different evolution. Any experiment that prices a diamond must specify which endpoint observable its service measures. [Conformal flow and higher-dimensional conditions](../../../../manuscripts/geometry-of-relationships/source/sections/s4_localization.tex)

## What an independent experiment would measure

Select nested access algebras, a state and laboratory endpoint controls first. Verify common standardness in a scaling description and establish the action on two displacements by moving localized observables or by independent causal-arrival tests. Mark the translated endpoints before assigning any price. Specify the task payload, admissible transformations, classical flags and probability budget separately. In a continuum field a split collar, preparation energy and split-factor choice can affect how physical tensor registers are accessed. A type III local algebra has no intrinsic tensor factorization into detector registers. [Field and detector audit](../../../../research-history/working-papers/wp-x2-common-principle/WPX2_03_common_relativistic_modular_geometry.md)

Measure prices as functions of each independently marked separation and test the two slopes individually at several modular times and starting points. Test serial composition with equal and unequal segments and compare a joined task with parallel fresh copies. Pricing both rays through their product alone cannot resolve the exponent. A meaningful positive result would also survive changing the payload or the independently implemented detector, with the source, units and reference state unchanged. Establishing the modular transformation on accessible observables is separate from implementing it as a laboratory dynamical operation on a state. The proposed experiment can test the former by reconstructing correlations even when physical actuation of the latter remains open.
