# Physical deformation boundaries

These short arguments establish limits of proposed ways to add geometry to a fixed relativistic reference theory. They do not rule out dynamical quantum geometry, analogue metrics or constrained gauge systems in general. The flat-ball response theorem is retained from WP-Final; the WP-X analytic ball is not rerun or counted as new physical progress.

## P1. A smooth change of relational coordinates preserves flatness

Let \(U\subset\mathbb R^3\), let \(X_s:U\to\mathbb R^3\) be a smooth family of local diffeomorphisms, and suppose the proposed metric is only
\[
h_s=X_s^*\delta,\qquad (h_s)_{ij}=\partial_iX_s^a\partial_jX_s^b\delta_{ab}.
\]
Then the Riemann tensor of \(h_s\) vanishes for every \(s\), and in particular \(\delta R^{(3)}=0\).

**Proof.** Curvature is natural under pullback: \(\mathrm{Riem}(X_s^*\delta)=X_s^*\mathrm{Riem}(\delta)=0\). Equivalently \(X_s\) is a local isometry to Euclidean space by construction. At the infinitesimal level \(\delta h_{ij}=\partial_i\xi_j+\partial_j\xi_i\), and the flat scalar-curvature linearization is
\[
\delta R=\partial_i\partial_j\delta h_{ij}-\Delta\operatorname{tr}\delta h
=2\Delta\operatorname{div}\xi-2\Delta\operatorname{div}\xi=0.
\]
This proves the assertion. If the domain and boundary are transported with the inverse diffeomorphism, all physical lengths, volume and area are unchanged. If the coordinate domain is held fixed, the image region can change inside the same flat space; that is boundary motion, not bulk curvature. \(\square\)

The theorem applies only when the claimed geometry is exactly this integrable pullback. It does not apply to nonintegrable material defects, an independently varying constitutive metric, a new gravitational field, a singular map outside these hypotheses, or an operator-valued reconstruction for which a different comparison theorem has been proved. A superposition or mixture of coordinate descriptions does not by itself supply that theorem.

## P2. Moving probes in a fixed flat field is not a curvature source

Suppose measured pair lengths are the ordinary distances between changing laboratory positions in one Euclidean slice, and a compatible tetrahedral mesh is an actual nonoverlapping triangulation of that flat slice. At any interior mesh edge, the dihedrals of all incident cells sum to \(2\pi\). Its Regge deficit is zero. Moving vertices while retaining a valid triangulation changes cell shapes but does not change this statement.

**Proof.** Intersect a sufficiently small transverse disk about an interior edge with its incident tetrahedra. Their wedge sectors partition the full disk without gaps or overlap. The sector angles are precisely the corresponding interior dihedrals and sum to the full angle. \(\square\)

Arbitrarily gluing a list of individually Euclidean tetrahedra can instead produce curvature. That is a valid intrinsic construction, but it is not proved to be the propagation geometry of the original flat field merely because its vertices carry quantum registers.

For a round flat ball, pure normal boundary motion \(f\) gives
\[
\delta V=\int_{\partial B}f\,dA,\qquad
\delta A=\frac2\ell\int_{\partial B}f\,dA.
\]
Consequently its first-order area response vanishes at fixed volume. This is the already established shape-variation control, not a new physical realization.

## P3. Arrival cones alone leave a scale ambiguity

Let the principal quadratic form of a scalar wave equation be \(p(x,k)=g^{\mu\nu}(x)k_\mu k_\nu\). Replacing it by \(q(x)p(x,k)\), with smooth \(q>0\), leaves its characteristic zero set unchanged. The corresponding null bicharacteristics on that set are the same curves, with a possible change of parameter.

**Proof.** The zero sets agree. The Hamilton vector field obeys \(H_{qp}=qH_p+pH_q\); on \(p=0\) it is \(qH_p\). \(\square\)

Thus causal fronts and their unparametrized paths do not alone select an area or volume scale. A clock normalization, calibrated action, amplitude response or other independently physical ruler can add information; it must be stated. This is not a claim that the full wave dynamics is insensitive to \(q\).

An explicit normalization control makes the distinction sharper. On a fixed flat spacetime take the classical quadratic action
\[
S[\phi]=\frac12\int q(x)\eta^{\mu\nu}\partial_\mu\phi\partial_\nu\phi\,d^4x,
\quad q=e^{2a}>0.
\]
With \(\chi=e^a\phi\), integration by parts, for compactly supported variations, gives
\[
S[\chi]=\frac12\int\left[(\partial\chi)^2+
\bigl(\Box a+(\partial a)^2\bigr)\chi^2\right]d^4x.
\]
Indeed the cross term \(-2\chi\partial_\mu\chi\partial^\mu a\) integrates to \(\chi^2\Box a\). Hence a common kinetic prefactor can also be represented by a flat kinetic term and a background-dependent potential. The field redefinition also changes physical detector couplings; it cannot be used to erase measurable effects. It demonstrates why assigning a Riemannian metric to an unnormalized coefficient, without a physical ruler and coupling prescription, is insufficient.

This control is a direct algebraic calculation. It does not deny the valid effective metric obtained from a fully specified acoustic action and its physical variables. Nor does it claim that every strain or principal-symbol change is only impedance.

## P4. A missing physical input cannot be supplied by the analytic ball

WP-Final proves, at the appropriate flat reference and on the stated differentiable geometric domain,
\[
\delta A-\frac2\ell\delta V=-\frac12\int_Bw_B\delta R^{(3)}dV,
\qquad w_B=\frac{\ell^2-r^2}{2\ell}.
\]
WP-X independently checked an exactly volume-normalized conformal family. Neither fact constructs an admissible dynamical perturbation of the free-field benchmark. Applying that family as a freely variable background would supply the geometry whose physical origin is under investigation. This is a logical domain restriction, not a failure of the geometric identity.
