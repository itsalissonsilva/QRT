# Independent geometric lapse on the rod ball

Let \(\ell\) be the proper ball radius and \(\mathcal R\) the scalar curvature. The smooth limit of the local rod tensor is \(h=J^{-2}\delta\), with \(J(x)=1.3+A[\cos(2\pi x/P)-1]\). The ball is centred at \(x=y=z=0\). Throughout, the kinetic clock, \(J(0)\), \(\ell\), and \(P\) are held fixed as \(A\) varies. The lapse calculation uses only this spatial geometry. The separate rod and Regge calculation determines the lattice stations admitted to the regional covariance. The routines here evaluate proper distance and lapse at any of those signed station coordinates.

## Exact compatibility condition

With the Laplacian \(\Delta=\nabla^i\nabla_i\), the formal adjoint is
\[
L_h^*w=\nabla_i\nabla_j w-(\Delta_h w)h_{ij}-w\,\mathrm{Ric}_{ij}.
\]
Commuting one covariant derivative of the Hessian gives \(\nabla^i\nabla_i\nabla_jw=\nabla_j\Delta w+\mathrm{Ric}_{jk}\nabla^kw\). The contracted Bianchi identity then gives \(\nabla^i(L_h^*w)_{ij}=-(w/2)\partial_j\mathcal R\). Therefore an equation \(L_h^*w=\lambda h\) with **constant** \(\lambda\ne0\) requires \(w\,d\mathcal R=0\). For this profile \(\mathcal R=4JJ''-6(J')^2\) is analytic and nonconstant at every nonzero tested \(A\). Its derivative is nonzero on an open dense set of the ball, which would force \(w\) to vanish everywhere. Thus there is **no exact scalar lapse solving the tensor equation on these curved balls**, even though \(d\mathcal R\) vanishes at their centre. This conclusion also holds when the overall normalization of \(w,\lambda\) is changed together. Related volume-critical metrics with prescribed boundary metrics are studied by [Miao and Tam](https://arxiv.org/abs/0807.2693).

The canonical scalar candidate used for a comparison with the modular kernel solves **the trace** of that equation:
\[
-2\Delta_h w-\mathcal R\, w=3\lambda,\qquad
w|_{\partial B}=0,\qquad \lambda=2/\ell .
\]
These data give \(w_0=(\ell^2-r^2)/(2\ell)\) on a flat ball. Writing \(X=x/[J(0)\ell]\), \(U=\sqrt{y^2+z^2}/[J(0)\ell]\), and \(j=J/J(0)\), the normalized ball lies within the Euclidean ball of radius \(j_{\max}\). The Dirichlet energy in these units has numerator \(\int j^{-1}|\nabla f|^2\) and denominator \(\int j^{-3}f^2\). Consequently the first eigenvalue of \(-2\ell^2\Delta_h\) is bounded below by \(2\pi^2 j_{\min}^3/j_{\max}^3\). With \(q=2\pi J(0)\ell/P\), \(\eta=A/J(0)\), the positive part of \(\ell^2\mathcal R\) is at most \(4j_{\max}|\eta|q^2\). The lower bound exceeds the upper bound for all tabulated \(A\) and \(\ell/P\le1/8\), so this Dirichlet trace solution is unique. A second normalization divides \(w\) and \(\lambda\) by the area-weighted mean of \(|\nabla w|\) on the boundary. This reproduces the unit mean boundary slope of the flat lapse using only geometric data.

For \(A\ge0\) use the global extrema \(j_{\min}\ge7/13,\ j_{\max}=1\). For \(A\le0\) use \(j_{\min}=1,\ j_{\max}\le19/13\). At the largest tested \(\ell/P\), these bounds give dimensionless spectral gaps greater than 2.10 and 4.9 respectively for the entire Dirichlet trace operator. This excludes a near-zero mode independently of the numerical collocation. A positive first Dirichlet eigenvalue gives the maximum principle for this scalar operator, hence the solution with positive source is positive inside. Its outward derivative is strictly negative by the boundary point lemma. The area-average normalization is well-defined; the measured divisor ranges from 0.95186 to 1.05042 across all tabulated cases.

## Computing the geodesic ball and tensor residual

Use meridian coordinates \(X,U\), a proper radial parameter \(s=r/\ell\), and a launch angle \(\theta\) with the \(X\) axis in an orthonormal frame. The geodesic Hamiltonian is \(j^2(p_X^2+p_U^2)/2=1/2\), with initial momentum \((\cos\theta,\sin\theta)\) and conserved \(p_U\). Integrating Hamilton's equations supplies the boundary at \(s=1\). The axis and the equatorial plane are reflection surfaces. The ray chart is inverted by Newton iteration to obtain the proper distance to a station. The geodesic ball is three-dimensional, with a two-dimensional meridian calculation and azimuthal symmetry.

For \(w=\ell f\), the dimensionless PDE implemented is
\[
-2j^2 [f_{XX}+f_{UU}+f_U/U-(j'/j)f_X]
 -(4jj''-6j'^2)f=6.
\]
The expansion uses even Cartesian Chebyshev polynomials \(T_{2i}(X)T_{2k}(U)\) with \(i+k\le d\). Interior collocation points lie on proper-radius rays. The basis enforces regularity on both axes, and the boundary block imposes the measured geodesic shape. A separate quadrature grid evaluates the residual components in an orthonormal frame and integrates their squared norm using proper volume. The normalized shear is \(\sqrt{\langle|(L_h^* w)^{\rm TF}|^2\rangle}/(\sqrt3\,|\lambda|)\). It is invariant under joint rescaling of \(w,\lambda\). Surface slopes are integrated with the actual meridian area element \(j^{-2}U\sqrt{X_\theta^2+U_\theta^2}\,d\theta\,d\phi\), including the reflected half of the sphere.

At \(\ell/P=1/8\) the degree-seven solver gives:

| \(A\) | \(w(0)/\ell\) | Mean boundary slope | Polar slope | Equatorial slope | Relative RMS shear |
|---:|---:|---:|---:|---:|---:|
| −0.30 | 0.533435 | 1.050417 | 1.049637 | 1.050586 | 1.389% |
| 0 | 0.500000 | 1.000000 | 1.000000 | 1.000000 | below \(4\times10^{-14}\) |
| +0.30 | 0.469302 | 0.951860 | 0.948836 | 0.953979 | 1.211% |

For \(A=+0.30\), increasing \(d\) from 4 to 8 moves the relative shear from 0.0121127844 to 0.0121127860. The maximum sampled trace residual relative to the source falls from \(6.5\times10^{-6}\) to \(7.0\times10^{-13}\). The degree-seven maximum boundary error is \(2.5\times10^{-12}\) in \(w/\ell\). The shear survives polynomial refinement. At \(\ell/P=1/16\), the \(A=+0.30\) shear falls to 0.344%. [Geometry solver](../code/geometry.py) · [All radius, sign, and polynomial checks](../results/geometry.json)

## Leading curvature dependence

In orthonormal geodesic polar coordinates at the centre let \(\hat n\) be the launch direction, \(S=\ell^2\mathcal R(0)\), \(T(\hat n)=\ell^2\mathrm{Ric}^{\rm TF}(\hat n,\hat n)|_0\). Applying the radial Laplacian to \(w_0\) uses \(\Delta_h r=2/r-r\,\mathrm{Ric}(\hat n,\hat n)/3+\cdots\). Separating the trace source into monopole and quadrupole terms, solving the flat radial Poisson equations, and setting both corrections to zero on \(s=1\) gives
\[
\frac{w}{\ell}=\frac{1-s^2}{2}
+S\frac{5-6s^2+s^4}{144}
+T(\hat n)\frac{s^2-s^4}{42}+\cdots .
\]
Thus both the site and direction enter the leading correction. In particular \(w(0)/\ell=1/2+5S/144+\cdots\), and the outgoing slope magnitude is \(1+S/18+T(\hat n)/21+\cdots\). The omitted terms begin with \(\ell^3\nabla\mathrm{Ric}\) on a general background. Reflection symmetry at this centre removes these terms, leaving \(\ell^4\nabla^2\mathrm{Ric}\) and \(\ell^4\mathrm{Ric}^2\). For positive amplitude 0.30, the RMS error of the displayed lapse in units of \(\ell\) is \(1.32\times10^{-3}\) at \(\ell/P=1/8\), \(8.82\times10^{-5}\) at \(1/16\), and \(1.76\times10^{-5}\) at \(1/24\). [Small-geodesic-ball expansion](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6254-11511_2006_Article_BF02395060.pdf)

The central tensor residual already appears at this order. In geodesic normal coordinates the quadratic part of the anisotropic correction gives \((\nabla^2 w)^{\rm TF}(0)=\ell\,\mathrm{Ric}^{\rm TF}(0)/21+\cdots\). The adjoint also contains \(-w(0)\mathrm{Ric}^{\rm TF}\). Together these give \((L_h^*w)^{\rm TF}(0)=-(19/42)\ell\,\mathrm{Ric}^{\rm TF}(0)+\cdots\). Thus the relative defect is of order \(\ell^2|\mathrm{Ric}^{\rm TF}|\) in this example. The volume-integrated RMS result above is a numerical measurement with order-refinement controls, whereas the central coefficient follows from the local expansion.

There is a complementary small-amplitude calculation holding \(\ell/P\) fixed. At a fixed Cartesian site on the flat unit ball set \(f=f_0+\eta f_1+\cdots\), \(b(X)=\cos(qX)-1\), \(\mu=X/s\) at \(\eta=0\). To first order the Euclidean boundary radius changes by \(\eta D(\mu)\), where \(D(\mu)=\int_0^1 b(t\mu)\,dt\). This follows by varying the length of each radial geodesic with its end direction fixed. The Dirichlet trace equation reduces to
\[
\Delta_0 f_1=6b-Xb'-2b''f_0,\qquad f_1(1,\mu)=D(\mu).
\]
The code solves this problem independently in even Legendre harmonics with radial Dirichlet Green functions. It gives the first variation at fixed Cartesian station coordinates, including the boundary-shape term. This derivative at fixed \(\ell/P\) and the preceding expansion at small \(\ell/P\) are distinct tests. [Derivative output, including a signed finite-difference check](../results/geometry.json)

At \(\ell/P=1/8\), the derivative of \(w(0)/\ell\) with respect to \(A\) is \(-0.1067607012\). The mean boundary slope changes at \(-0.1642916670\) per unit \(A\). Dividing by that independently measured slope gives a derivative of \(-0.0246148676\) for the normalized central lapse. Against the symmetric \(A=\pm0.001\) solutions, the Green-function derivative of \(w\) differs by less than \(1.35\times10^{-8}\) at every flat-ball station for \(P=32,\ell=4\).

## Positive control with exact shared geometric scalar

In a three-dimensional space form of sectional curvature \(K\), let \(\kappa=K\ell^2,\ c_\kappa(s)=\cos(\sqrt\kappa s)\) for positive \(\kappa\), with the hyperbolic cosine for negative \(\kappa\). Then
\[
\frac{w}{\ell}=\frac{c_\kappa(s)/c_\kappa(1)-1}{\kappa}
\]
solves all components of the adjoint equation with the same Dirichlet and fixed-\(\lambda\) conditions. Its first central correction is \(5\kappa/24=5S/144\). An independent radial boundary-value calculation at \(\kappa=\pm0.12\) checks the potential, the full shear, and the predicted constant boundary slope. This benchmark concerns the geometric equation alone. [Space-form controls](../results/geometry.json)
