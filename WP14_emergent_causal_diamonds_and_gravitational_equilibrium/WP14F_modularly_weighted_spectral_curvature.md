# WP14F — Nested curvature measures and modular weights

## F1. Conditional geometric object

On an independently established three-dimensional spectral/Regge geometry, let \(Q\) be its interior signed curvature measure. With \(dQ=R^{(3)}dV/2\),
\[
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ
=\frac1{4\pi}\int wR^{(3)}dV. \tag{F1}
\]
For a piecewise flat three-manifold,
\[
Q=\sum_{e\ {\rm interior}}\varepsilon_e\mathcal H^1|_e,\qquad
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\sum_e\varepsilon_e\int_e w\,ds. \tag{F2}
\]
Lengths and deficits must come from the spectral geometry, not from the entropy balance. Boundary bending is not an interior curvature atom. WP12's boundary subtraction is retained: cutting an edge or tetrahedron creates no new interior deficit. This fixes the factor of two between scalar curvature and Regge deficits.

The principal walk has one spatial dimension and does not realize this three-dimensional measure. The next result is an exact integration theorem for a future geometric realization.

## F2. Signed layer-cake identity

**Theorem F1.** Let \(r:X\to[0,\infty)\) be measurable and \(Q\) a signed Radon measure of finite total variation on \(\{r<\ell\}\). For \(w_\ell=(\ell^2-r^2)_+/(2\ell)\),
\[
\int w_\ell\,dQ=\frac1\ell\int_0^\ell sQ(\{r<s\})\,ds. \tag{F3}
\]
**Proof.** Pointwise \(w_\ell(x)=\ell^{-1}\int_0^\ell s1_{r(x)<s}\,ds\). Its integral against \(|Q|\) is bounded by \(\ell|Q|(\{r<\ell\})/2\). Fubini applies to each Jordan part. Replacing \(<\) with \(\le\) changes a Lebesgue-null set of \(s\)'s for each \(x\), so radial atoms cause no ambiguity. □

Writing \(\mathcal S_{\rm spec}^{\rm int}(B_s)=Q(B_s)/(2\pi)\) gives
\[
\boxed{\mathcal S_{\rm spec}[w_\ell]=\frac1\ell\int_0^\ell
s\,\mathcal S_{\rm spec}^{\rm int}(B_s)\,ds.} \tag{F4}
\]
On an edge, the integrand is its signed deficit times \(\operatorname{length}(e\cap B_s)\), including partial edges. Recomputing a boundary-inclusive action on each cut region is a different quantity. Midpoint-only inclusion is also a different finite-resolution approximation. The code compares these rules with analytic segment intersections and direct weighted line integration.

For any absolutely continuous decreasing radial weight with \(w(\ell)=0\), replace \(s/\ell\) by \(-w'(s)\). The layer-cake operation itself therefore does not select the modular parabola.

## F3. Nesting does not calibrate radius

Suppose only a strictly nested family \(\mathcal A_s\subset\mathcal A_t\) for \(s<t\) is known. Every increasing bijection \(\phi:[0,\ell]\to[0,\ell]\) gives the same ordered family under \(\mathcal B_s=\mathcal A_{\phi(s)}\), preserving all inclusion and intersection relations. But the right side of F4 with unchanged numerical weight generally changes. For \(Q(B_r)=r\), \(\ell=1\), it is \(1/3\); after \(\phi(s)=s^2\), it is \(1/4\).

Thus an algebraic nest alone cannot recover \(s\,ds/\ell\). Modular action can supply additional projective information; spectral measurements and a physical clock can supply length. Agreement requires proof. In the principal model these data select an interval weight, but there is no three-dimensional \(Q\). Nested modular algebras may select regions; they do not alone establish their curvature measure.

## F4. Independent area/volume and first variations

At a flat three-dimensional reference, D1 with the D2 lapse gives
\[
\delta A-\frac2\ell\delta V=-\tfrac12\int_{B_\ell}w_\ell\delta R^{(3)}dV
=-2\pi\delta\mathcal S_{\rm spec}[w_\ell]. \tag{F5}
\]
The weight is held at its reference value. Its first variation multiplies zero reference curvature. At a constant-curvature reference use \((R-R_0)dV/2\), the curved lapse and the corresponding \(\lambda\).

Area and volume in F5 are independently defined metric measures: boundary triangle areas and tetrahedron volumes in a realized mesh. Neither is defined by fitting the entropy balance. No such three-dimensional metric realization is supplied by the principal walk.

Weak convergence \(Q_a\to Q\) with bounded total variation controls a fixed continuous weight. It does not control first variations: one also needs \(\dot Q_a\to\dot Q\), varying regions and weights, consistent boundary subtraction, and errors small after dividing by the shrinking-ball signal \(\ell^4\). For example \(F_a(t)=a\sin(t/a^2)\) tends uniformly to zero while \(F_a'(0)=1/a\) diverges.

## F5. Reproducible scope

The script uses fixed signed line-segment measures, including negative deficits and partial edges crossing the outer sphere. It verifies F3 at several refinements, retains raw segment data, tests midpoint/artificial-boundary errors and radius relabeling, and illustrates the derivative-limit obstruction. These synthetic measures are not claimed to be deficits of a realizable tetrahedral metric. This is not a larger rerun of WP12's ball simulation.

The addition is the restriction-measure prescription, the distinction between nesting and radial calibration, and the derivative convergence requirement. The layer-cake formula is elementary and carries no historical novelty claim.
