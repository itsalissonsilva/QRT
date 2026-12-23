# WP14D — Geometric rigidity and its operational limits

## D0. Result and status

The full scalar-curvature-adjoint equation and its boundary normalization select a Euclidean ball from arbitrary bounded connected smooth domains in dimension \(n\ge2\). The proof below includes disconnected boundary components. This is an application of established overdetermined elliptic rigidity, not a new historical rigidity theorem. It distinguishes a geometric compatibility criterion from a microscopic reason for imposing that criterion. WP14 does not derive the criterion from the quantum process.

The principal walk has one spatial dimension. The \(n\ge2\) theorem is supplementary, not an accomplished stage of that walk's gravitational continuum. In one dimension the scalar-curvature adjoint vanishes identically; an interval's modular parabola does not establish a curvature-response theorem.

## D1. Arbitrary-domain response identity

Let \(U\) have smooth compact boundary in a Riemannian \(n\)-manifold, with \(n\ge2\) throughout D1 and its characterization. Use outward normal \(n\), \(II(X,Y)=g(\nabla_Xn,Y)\), and \(H=\operatorname{tr}II\), positive on a Euclidean sphere. For a metric variation \(\gamma\),

\[
DR_g(\gamma)=\nabla^i\nabla^j\gamma_{ij}-\Delta\operatorname{tr}\gamma-\operatorname{Ric}:\gamma,\qquad
DR_g^*w=\nabla^2w-g\Delta w-w\operatorname{Ric}.
\]

Twice integrating by parts gives

\[
\int_UwDR_g(\gamma)=\int_U\gamma:DR_g^*w+
\int_{\partial U}\{w[(\operatorname{div}\gamma)(n)-\partial_n\operatorname{tr}\gamma]
-\gamma(n,\nabla w)+(\partial_nw)\operatorname{tr}\gamma\}. \tag{D1}
\]

No ball is assumed. At fixed boundary, \(2\delta_gV=\int_U\operatorname{tr}\gamma\) and \(2\delta_gA=\int_{\partial U}(\operatorname{tr}\gamma-\gamma_{nn})\). If \(w=0\) on the boundary, its tangential gradient vanishes, so

\[
\delta_gA-\lambda\delta_gV+\tfrac12\int_UwDR_g(\gamma)=
\tfrac12\int_U\gamma:(DR_g^*w-\lambda g)
+\tfrac12\int_{\partial U}(\partial_nw+1)(\operatorname{tr}\gamma-\gamma_{nn}). \tag{D2}
\]

An independent normal boundary displacement \(f\) adds \(\int_{\partial U}(H-\lambda)f\) to the right-hand side. The curvature term means the metric linearization on the reference domain. On a constant-scalar-curvature reference it also equals the first variation of \(\int w(R-R_0)dV\); varying-weight and moving-boundary terms vanish at that reference.

**Proposition D1 (characterization).** For all independent smooth \(\gamma,f\),

\[
\delta A-\lambda\delta V=-\tfrac12\int_UwDR_g(\gamma) \tag{D3}
\]

holds if and only if

\[
DR_g^*w=\lambda g,\quad w|_{\partial U}=0,\quad \partial_nw=-1,\quad H=\lambda. \tag{D4}
\]

Here \(\lambda\) is constant and fixed in the variation. Compactly supported tensor tests give the bulk equation. Independent first normal derivatives of the tangential trace in (D1) force \(w=0\); its independent boundary values force \(\partial_nw=-1\). Independent \(f\) gives \(H=\lambda\). Collar-supported tensors realize these boundary jets. Sufficiency follows from (D1). For a \(C^2\) solution of the first three conditions, the fourth is redundant: tracing the bulk equation at \(w=0\) gives \(\nabla^2w=-\lambda g/(n-1)\). Its tangential part is \((\partial_nw)II=-II\), hence \(II=\lambda g_T/(n-1)\).

This uses the full variation domain. On restricted physical tangents \(T_{\rm phys}\), it only says that the defect functional annihilates \(T_{\rm phys}\). A few moments, volume-preserving tests alone, or a rank-deficient fit cannot imply the pointwise equations. Assuming (D3) to derive (D4) does not derive an entropy law.

## D2. Flat classification, including holes

**Theorem D2.** Let \(U\subset\mathbb R^n\), \(n\ge2\), be nonempty, bounded, connected, with smooth compact boundary, initially possibly disconnected. If \(w\in C^2(\overline U)\) and constant \(\lambda\) satisfy the first three equations of (D4), then

\[
U=B_\ell(x_0),\qquad \lambda=(n-1)/\ell>0,\qquad
w(x)=\frac{\ell^2-|x-x_0|^2}{2\ell}. \tag{D5}
\]

**Proof.** Taking a trace and then integrating gives

\[
\Delta w=-\frac{n\lambda}{n-1},\qquad
-A=\int_{\partial U}\partial_nw=-\frac{n\lambda}{n-1}V.
\]

Therefore \(\lambda=(n-1)A/(nV)>0\). In particular neither \(\lambda=0\) nor negative \(\lambda\) is possible. The untraced equation gives \(\nabla^2w=-\lambda I/(n-1)\). A zero-Hessian function on a connected Euclidean open set is affine, since its gradient is locally constant. Completing the square yields \(w=c-\lambda|x-x_0|^2/[2(n-1)]\). Its nonempty regular zero set is a sphere of radius \(\ell>0\).

Each boundary component is a compact embedded \((n-1)\)-manifold in that sphere. Its inclusion is locally open because the tangent dimensions agree; it is closed by compactness. The sphere is connected for \(n\ge2\), so every nonempty component is the whole sphere. There can be only one component. Boundedness and connectedness then make \(U\) the interior ball, not the unbounded exterior or a proper subset with an additional boundary. Finally \(\partial_nw=-\lambda\ell/(n-1)=-1\). Positivity of \(w\) inside follows; it was not assumed. The converse is direct differentiation. □

Thus holes are excluded by the equations. For \(n=1\), \(DR^*w=w''-w''=0\): the system forces \(\lambda=0\) and allows infinitely many functions on an interval with the specified endpoint data. D2 cannot be used for the principal \(1+1\) model.

The trace and constant normal derivative already fall within Serrin's classical setting; the stronger tensor equation makes this proof elementary. Miao–Tam's volume-critical equation is the same adjoint equation after normalization, in a different variation domain with fixed boundary metric and scalar curvature. See [Miao–Tam, Theorems 2.1 and 3.1](https://arxiv.org/html/0807.2693) and [Serrin's original article](https://doi.org/10.1007/BF00250468). The original Serrin full text was not inspected; this proof does not require it.

## D3. A quantitative estimate under explicit strong hypotheses

**Proposition D3.** Let \(U\subset\mathbb R^n\) be bounded, convex and \(C^2\), with exact \(w|_{\partial U}=0\). Suppose

\[
\|\nabla^2w+cI\|_{L^\infty,op}\le\epsilon<c,\quad c>0,\qquad
\|\partial_nw+1\|_{L^\infty(\partial U)}\le\nu<1. \tag{D6}
\]

Then \(w\) has a unique interior maximum \(x_*\), and

\[
B_{(1-\nu)/(c+\epsilon)}(x_*)\subseteq U\subseteq
B_{(1+\nu)/(c-\epsilon)}(x_*),\qquad
c\,d_H(\partial U,\partial B_{1/c}(x_*))
\le\frac{\nu+\epsilon/c}{1-\epsilon/c}. \tag{D7}
\]

**Proof.** The Hessian is negative definite. Convexity and zero boundary data give \(w>0\) inside, a unique maximum, and \(\nabla w(x_*)=0\). Integrating along segments gives \(|\nabla w(x)+c(x-x_*)|\le\epsilon|x-x_*|\). At a boundary point \(\nabla w=(\partial_nw)n\), with norm between \(1-\nu\) and \(1+\nu\). The triangle inequality gives the radius bounds. Every ray from \(x_*\) meets the convex boundary once, proving the ball inclusions and the Hausdorff bound. □

For \(R=DR^*w-\lambda I\), \(c=\lambda/(n-1)>0\), exactly
\[
\nabla^2w+cI=R-\frac{\operatorname{tr}R}{n-1}I.
\]
Thus \(\epsilon\le[1+n/(n-1)]\|R\|_{L^\infty,op}\) suffices. Useful dimensionless defects are \(L\|R\|\), \(\|w\|_{\partial U}/L\), \(\|\partial_nw+1\|\), and \(L\|H-\lambda\|\). Norms and the independently chosen scale \(L\) must be stated.

D3 assumes exact Dirichlet data, convexity, and uniform Hessian control. Small boundary values without derivative control cannot be inserted into the proof. RMS residuals or selected moments do not supply these assumptions. Known quantitative Serrin estimates have explicit domain-regularity and radius constants; [Magnanini–Poggesi, Theorem 2.8](https://arxiv.org/html/1903.04823) is a useful comparison. D7 is not advertised as an optimal or historically new stability theorem.

The accompanying code evaluates ellipsoids of fixed volume with semiaxes \((e^s,e^{-s/2},e^{-s/2})\) and \(w=(1-\sum_i x_i^2/a_i^2)/2\). Hessian, normal, and mean-curvature defects are independently measured. The bulk best-fit constant \(\lambda\) is reported, not treated as a satisfied boundary condition. Where \(\epsilon<c\), the rigorous bound is checked against the actual radial deviation. These are analytic shape checks, not a PDE solver or universal stability evidence.

## D4. Curved references and failure of general ball rigidity

On a space form with sectional curvature \(\kappa\),
\[
\nabla^2w=-(\kappa w+\lambda/(n-1))g.
\]
For a geodesic ball within its normal-coordinate range, let \(s_\kappa''+\kappa s_\kappa=0\), \(s_\kappa(0)=0,s_\kappa'(0)=1\), \(c_\kappa=s_\kappa'\). Then
\[
w_{\kappa,\ell}(r)=\frac{c_\kappa(r)-c_\kappa(\ell)}{\kappa s_\kappa(\ell)},\qquad
\lambda=(n-1)c_\kappa(\ell)/s_\kappa(\ell). \tag{D8}
\]
Its flat limit is D5. The derivative \(w'=-s_\kappa(r)/s_\kappa(\ell)\) verifies both Hessian components and the boundary normalization. A spherical hemisphere has \(\lambda=0\); larger spherical caps can have negative \(\lambda\). Miao–Tam's classification uses its stated spherical volume/eigenvalue hypotheses. No extension to arbitrary quotients or domains crossing cut loci is asserted.

**Counterexample D4.** For \(n\ge3\), set
\[
U=(0,\pi/k)\times S^{n-1}(r_0),\quad g=dt^2+r_0^2g_{S^{n-1}},\quad
k^2=(n-2)/r_0^2,\quad w(t)=\sin(kt)/k.
\]
Here \(\operatorname{Ric}_{tt}=0\), \(\operatorname{Ric}_T=k^2g_T\), and \(w''=-k^2w\). Hence \(DR^*w=0\), \(w=0\) on both boundary components, and its outward derivative equals \(-1\) on both. Both boundaries are totally geodesic, so \(H=\lambda=0\). All of (D4) holds, but the region is a cylinder with two boundaries. This is the familiar static/Nariai construction, situated in the existing literature by [Baltazar–Ribeiro, §1 and Theorem 1.3](https://msp.org/pjm/2018/297-1/pjm-v297-n1-p02-s.pdf). The computation verifies the normalization used here.

The flat theorem consequently does not generalize to arbitrary curved metrics. Curvature, topology, and reference assumptions matter.

## D5. What the microscopic result licenses

C/E obtain an actual interval modular flow and its central-section parabola after calibrating the walk. They do not supply \(n\ge2\) arbitrary-domain modular flows or a scalar-curvature variational principle. D4 is a testable bridge requirement for a future higher-dimensional model, not a constraint inserted into the walk to manufacture gravity.

Controls include the WP13 moment-null lapse (selected moments agree but boundary data fail), a bulk-correct quadratic shifted by a constant (wrong Dirichlet data), a rescaled lapse (wrong Neumann data), ellipsoids (anisotropic Hessian), and the exact curved cylinder. Nongeometric modular action on a nonspherical or disconnected physical region is a valid result, not grounds for excluding the region.
