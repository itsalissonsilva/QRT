# WP16J — Spectral–modular gravitational integration

## Outcome

WP16 obtains general statistical compensation theorems, an explicit variable genuine spectral triangle area, independent interface counting laws and exact tests of their compatibility. It does not derive local gravitational entanglement equilibrium in a single complete relativistic theory. The common finite controller–matter model has entropy compensation and variable area, but fails the required area-gradient identity. The independent ordered-interface construction has a controlled statistical area asymptotic, but lacks the same matter exchange, volume, local relativistic net and gravitational coupling. These successes cannot be combined into one realization.

The following theorem states exactly what would close the gap and preserves the normalization and variation qualifications established in WP15G.

## 1. Common physical data required

For each sufficiently small physical ball B, all of the following must refer to the same state family, same comparison maps, same physical tangent space T_B and same geometric perturbation:

1. A physical regional algebra and faithful reference, or a justified regulated/relative formulation with a controlled limit.
2. A statistical decomposition \(S_{\rm geom,B}+S_{M,B}\), including its interface, center and renormalization conventions.
3. A statistical stationarity theorem
   \(dS_{\rm geom,B}+dS_{M,B}=0\)
   on independently motivated local constraints.
4. Independently reconstructed spectral area and volume and a fixed density η such that
   \(dS_{\rm geom,B}=\eta\,dA_{\rm spec,B}\)
   on those same tangents.
5. A genuine spectral curvature realization with first-variation convergence to the weighted geometric identity.
6. The actual matter regional modular first law and the appropriate physical vacuum modular response.
7. A region-independent calibration of η, identified with the same renormalized gravitational coupling if Einstein normalization is claimed.

These are compatibility requirements, not seven assumptions newly declared to be true. A–I establish some of them separately and test several simultaneous ones. WP-M must supply the localization and reference-state part of this list.

## 2. Conditional integration theorem

Let B be a three-dimensional spatial ball of radius ℓ about a point in a flat, time-symmetric reference slice, with

\[
w_B(r)=\frac{\ell^2-r^2}{2\ell}.
\]

Let \(\mathcal S_{\rm spec}[w_B]\) be the independently realized signed spectral curvature functional with the normalization retained from WP15:

\[
dA_{\rm spec}-\frac{2}{\ell}dV_{\rm spec}
=-2\pi\,d\mathcal S_{\rm spec}[w_B]. \tag{J1}
\]

**Theorem J1 (composition on a common tangent domain).** Suppose the statistical stationarity, spectral entropy correspondence and matter first law all hold on T_B:

\[
dS_{\rm geom}+dS_M=0,\qquad
dS_{\rm geom}=\eta\,dA_{\rm spec},\qquad
dS_M=d\langle K_B\rangle.
\]

Then for every \(X\in T_B\cap\ker dV_{\rm spec}\),

\[
\boxed{d\langle K_B\rangle(X)
=2\pi\eta\,d\mathcal S_{\rm spec}[w_B](X).} \tag{J2}
\]

**Proof.** Statistical stationarity and the matter first law give
\(d\langle K_B\rangle=-dS_{\rm geom}=-\eta\,dA_{\rm spec}\).
At fixed independently specified volume, (J1) gives
\(dA_{\rm spec}=-2\pi\,d\mathcal S_{\rm spec}[w_B]\).
Substitution proves (J2). Every equality acts on the same X. □

The proof is short because its physical content is in the simultaneous premises. An entropy-designed volume constraint would invalidate the intended physical interpretation even if the algebra remained correct.

### 2.1 Approximate version and the necessary error scale

Write the four defects, as covectors on T_B, as
\[
e_{\rm stat}=dS_{\rm geom}+dS_M,\quad
e_{\rm area}=dS_{\rm geom}-\eta dA,\quad
e_{\rm mod}=dS_M-d\langle K_B\rangle,
\]
\[
e_{\rm curv}=dA-\frac2\ell dV+2\pi\,d\mathcal S_{\rm spec}.
\]

At dV=0, direct substitution gives the exact residual identity

\[
d\langle K_B\rangle-2\pi\eta d\mathcal S_{\rm spec}
=e_{\rm stat}-e_{\rm area}-e_{\rm mod}-\eta e_{\rm curv}. \tag{J3}
\]

Hence its norm is bounded by the sum of the four corresponding norms, with |η| multiplying the last. For a three-dimensional small-ball stress/curvature inference, these errors must be \(o(\ell^4)\) uniformly over the relevant normalized perturbations and timelike normals. An \(o(\ell^2)\) area-law error or a small relative error in the entropy itself is not enough. This follows from the weight mass
\[
\int_Bw_B\,d^3x=\frac{4\pi}{15}\ell^4.
\]

The derivative and local-transfer controls in D, E and G are therefore necessary preparatory results. Their finite-system or thermodynamic estimates have not yet been promoted to this continuum scale.

## 3. Conditional Einstein normalization and preserved qualifications

The matter input required for the usual ball inference is

\[
d\langle K_B\rangle
=\frac{2\pi}{\hbar}\int_B w_B\,\delta T_{uu}\,d^3x
+o(\ell^4). \tag{J4}
\]

Here K_B is the reference regional modular observable transported by the fixed comparison: d⟨K_B⟩ is its first-law pairing with the state variation, not an unconstrained variation of both the state and its own modular operator. It applies to the appropriate vacuum regional generator, not an arbitrary modular operator or a generic thermal controller. Conformal ball modular flow is a specific physical result; nonconformal corrections require independent control. Jacobson's entanglement-equilibrium argument explicitly uses a local-vacuum hypothesis and distinguishes the conformal and nonconformal cases. [Jacobson, 2016](https://arxiv.org/abs/1505.04753).

With \(\eta=1/(4\hbar G_{\rm eff})\), the retained spectral curvature realization and (J2) imply the same weighted linearized Einstein constraint as WP15G:

\[
\int_Bw_B[\delta G_{uu}-8\pi G_{\rm eff}\delta T_{uu}]\,d^3x
=o(\ell^4). \tag{J5}
\]

The following restrictions survive intact:

* Use a fixed physical comparison and an explicitly reference-subtracted stress tensor with \(T^{(0)}=0\) for the quoted flat-reference formula. Otherwise varying the normal produces terms such as \(2T^{(0)}_{ab}u^a\delta u^b\).
* The same perturbation pair \((\delta g,\delta T)\) must be admissible for an open set of timelike normals. Testing unrelated perturbations for different normals does not determine a tensor.
* Take shrinking balls, with regulator scale divided by ℓ tending to zero and uniform first-variation control. A single fixed radius has spatial Fourier blind spots and cannot establish the local equation.
* Require continuity or the appropriate distributional regularity of the response when passing from weighted averages to the pointwise tensor statement.
* A first-order theorem around one reference is not a nonlinear field equation valid for arbitrary states.
* A cosmological-constant freedom must follow from the chosen reference/trace-free formulation and conservation law; it cannot be added arbitrarily after every full flat-reference contraction has already been set to zero.
* For continuum type-III algebras, use the specified subtraction or relative entropy construction. Finite-dimensional entropy formulas do not automatically survive the limit.

The conformal vacuum-to-thermal mapping for a spherical region supplies an example of the required modular structure in a supplied CFT setting. It is not a derivation of that setting from the finite interface model. [Casini, Huerta and Myers, 2011](https://arxiv.org/abs/1102.0440).

## 4. What the two realizations actually establish

**Controller–matter hub.** Operational link changes yield nonconstant genuine spectral area in one fixed attempt-use convention. Physical charges and a common-temperature reference yield entropy compensation on the full allowed finite tangent space. Two exact perimeter-preserving response directions have different ratios dS_G/dA. The stronger full quotient test also fails. Thus the model supplies Gates 2, 5 and a finite version of 6, but not Gate 4 for S_G. Its geometry is a triangle interface, with no independently constructed three-volume.

**Ordered physical interface patches.** Independently specified species areas and multiplicities yield an exponential counting rate. A nonarithmetic smooth-resolution version also yields the macroscopic area derivative. The root defining η is computed from microscopic data rather than installed through a degeneracy of the form exp(ηA). Nevertheless ordered independence, the species spectrum, additive patch area and the resolution/ensemble are real assumptions. The construction has no demonstrated gravitational matter compensation on the same local domain.

The first model's failure does not negate the second model's counting theorem. The second model's success does not repair the first model's modular-gradient defect. This is the central common-model compatibility result.

## 5. Minimal versus strong QRT after WP16

Minimal QRT can still use generalized-entropy equilibrium as a physical postulate and obtain the conditional spectral–modular gravitational consequences once its localization and normalization hypotheses are supplied. Strong QRT requires the equilibrium premise to follow from independently defined quantum relational statistics.

WP16 narrows that task to a precise conjunction:

\[
\begin{array}{c}
\text{physical local count/measure and reference}\\
\Downarrow\\
\text{statistical compensation on independently constrained tangents}\\
\text{and}\\
\text{entropy constant along every spectrally invisible tangent}\\
\text{and}\\
\text{remaining entropy gradient aligned with spectral area}\\
\Downarrow\\
\text{one local, overlap-compatible area coefficient with C^1 control}.
\end{array}
\]

The operator certificate in F and the local transfer criterion in G provide exact tests. A scalar leading count, a global entropy maximum, a QEC entropy operator, a normalized modular flow, or a saddle of an ordinary effective action each leaves at least one of these tests unresolved.

The strongest established foundational level is **E2, conditional**: a genuine independent counting correspondence is proved under explicit interface and resolution hypotheses, together with general E1 statistical theorems. **E3 and E4 are not established.** Realization levels must be read separately in the common-model audit. No complete S4 or S5 model has been obtained.

## Sources and inherited results

The weighted geometry and Einstein implication are preserved from WP15G, where their proofs and primary-source audit remain available. WP16 does not claim them as new. In this pass, the Jacobson and Casini–Huerta–Myers abstracts and stated scopes were inspected; their detailed equations are inherited through the WP15 verification, not represented as newly rechecked full-text proofs. The new integration work is the common-domain compatibility audit and the explicit residual identity (J3).
