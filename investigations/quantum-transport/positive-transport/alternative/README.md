# A common differential response in a relativistic Goldstino vacuum

In the low-energy Volkov–Akulov theory, composing two broken fermionic symmetries generates a translation. The resulting coframe is built from the same Weyl fermion whose exterior correlations a null receiver reads. Standard scalar probes measure that coframe through propagation and massive rest phases. This gives a concrete test with a nonzero optical response in a Lorentz-invariant vacuum. The comparison gives a differential law with a definite coefficient and sign. Its infrared behavior differs from gravitational focusing.

## What fixes the optical meter

Use signature \((-+++)\), natural units and a massless left-handed Goldstino with \(\bar\sigma^\mu=(1,-\boldsymbol\sigma)\). Write
\[
 j_\mu{}^a=\frac i2\,:\!\psi^\dagger\bar\sigma^a
             \overleftrightarrow{\partial_\mu}\psi\!:,\qquad
 E_\mu{}^a=\delta_\mu{}^a-\frac{2}{F^2}j_\mu{}^a,\qquad
 {\cal L}_{\rm VA}=-\frac{F^2}{2}\det E .
\]
Normal ordering here specifies the leading vacuum-subtracted matrix element. The constant \(F\) is defined by the inhomogeneous supercurrent transformation or the flat Goldstino scattering amplitude. Expanding the determinant gives the canonically normalized free Weyl action. In the standard minimal realization the probe kinetic term is built from \(E^{-1}\partial\) with measure \(\det E\). Thus the eikonal and a minimally coupled massive clock read \(g_{\mu\nu}=E_\mu{}^a E_\nu{}^b\eta_{ab}\). There is no independently propagated metric in this construction. Nonlinear supersymmetry permits additional invariant probe couplings. The calculation specifies the minimal probe action; universality across other probes and equality with a QRT resource-price meter would both require independent tests. [Clark and Love, construction and normalization](https://arxiv.org/abs/hep-ph/9608243) · [Clark et al., vierbein and matter derivatives](https://arxiv.org/abs/hep-ph/9712353)

At leading order in the derivative expansion the symmetric physical Weyl stress is \(T_{\mu\nu}=-j_{(\mu\nu)}\) on shell. For a positive-energy plane wave \(j_0{}^0>0\), fixing the sign with the stated signature. Denote first state derivatives by \(\delta\) and subtract the constant vacuum energy. The probe sees the one-insertion forward amplitude of the coframe interaction. Its leading metric perturbation is
\[
 h_{\mu\nu}=\alpha\,\delta T_{\mu\nu},\qquad \alpha=4/F^2 .
\]
This follows by multiplying the two coframes; no relation between curvature and stress has been imposed. Inelastic probe scattering and self-energy corrections lie beyond this order. The controlled hierarchy has the state frequencies below the probe carrier frequency, itself below the EFT cutoff of order \(\sqrt F\). This is a local Lorentz-invariant effective theory on a Minkowski reference, with spontaneously broken global supersymmetry and unbroken spacetime Poincaré symmetry. A microscopic derivation of the QRT operations from a UV completion is open.

## Direct readout of the positive polar factor

Take a Weyl particle and a hole with opposite physical spatial momenta. In their center-of-momentum frame they are a coherence between the positive and negative eigenvectors of the same \(H(\mathbf p)=-\boldsymbol\sigma\cdot\mathbf p\). This is an ordinary, infinitesimal one-body rotation of the filled band. On a null pencil \(k=(1,\mathbf n)\) the two positive affine frequencies are \(p=|\mathbf p|-\mathbf p\cdot\mathbf n\) and \(q=|\mathbf p|+\mathbf p\cdot\mathbf n\). Their sum is \(\Omega=2|\mathbf p|\). Exclude the measure-zero zero-mode endpoints. Choose the CAR convention in which negative affine Fourier modes are filled. The projected source coefficient \(A\) includes the Weyl flux contraction \(u_+^\dagger(1+\boldsymbol\sigma\cdot\mathbf n)u_-\), the occupation coherence and the \(2\pi\) normalization of the affine modes. There are two continuous transverse momentum labels. Only the one *good* spin component per Weyl species propagates on the null sheet.

At cut \(v\), write \(u,w>0\) for the two distances from the cut. In conventions where the reference partner is \(i\) times reflection, the change in the cross-covariance kernel on the diagonal transverse support of the plane-wave pair is
\[
 2\pi\,\delta X(u,w)=A e^{i\Omega v}e^{-ipu+iqw}
                + A^*e^{-i\Omega v}e^{iqu-ipw}.
\]
Here the pencil contraction is evaluated at the chosen transverse location; an individual transverse plane-wave mode is spread over the transverse plane, and it also has off-diagonal transverse matrix elements. The flat modular trace samples the transverse diagonal. Let \(H=(X^\dagger X)^{1/2}\). In the reference boost basis the diagonal \(\delta H_{\sigma\sigma}\) equals \(\operatorname{Re} (W^\dagger\delta X)_{\sigma\sigma}\). Sandwich the two exponentials between \(u^{-1/2+i\sigma}/\sqrt{2\pi}\) modes on the two half-lines. The gamma integrals with Abel damping give
\[
 \delta H_{\sigma\sigma}=
 -\frac{\tanh(\pi\sigma)}{2\pi\sqrt{pq}}
 \operatorname{Im}\!\left[Ae^{i\Omega v}e^{i\sigma\log(p/q)}\right].
\]
This is actual state-dependent spectral data, including channels with opposite signs. The prescribed modular weight \(L(\sigma)=2\pi\sigma/\sinh(\pi\sigma)\) and the Fourier transform of \(\operatorname{sech}(\pi\sigma)\) give the completion density
\[
 c=-\int L\,\delta H_{\sigma\sigma}\,d\sigma
 =\frac{p-q}{(p+q)^2}\operatorname{Re}(Ae^{i\Omega v}).
\]
Independently, the native point-split kinetic stress yields
\(\delta T_{kk}=(p-q)\operatorname{Re}(Ae^{i\Omega v})/(2\pi)\).
Hence \(c''=-2\pi\,\delta T_{kk}\). This comparison uses the leading Gaussian vacuum and a vacuum-subtracted state variation. The modular weight comes from the null vacuum. It was not obtained by matching the optical result. The null modular stress formula has an independent field-theoretic basis. [Casini, Testé and Torroba](https://arxiv.org/abs/1703.10656)

## Comparing proper optical area and the same spectral response

In the pair rest frame \(\delta T_{0\mu}=0\), \(\delta T_{ii}=0\), and the spatial stress varies homogeneously in time. Transverse translations of an initially parallel bundle are orthogonal Jacobi fields. With screen normal \(\mathbf n\), the actual change \(d=\delta a/a_0\) is one half of the transverse metric trace, giving \(d=-\alpha\delta T_{kk}/2\). The code measures the determinant of the two transported translation lengths with the nonsymmetric coframe before using this simplification. Changes of affine sampling time multiply a constant background area and completion. Isolated harmonic modes are distributional Fourier kernels. Vanishing launch variation and expansion apply to decaying superpositions; they cannot both be prescribed at a finite launch time for an eternal harmonic mode.

For a general leading free pair coherence, conservation and tracelessness give the independent linearized null Ricci \(\delta R_{kk}=-(\alpha/2)\Box\,\delta T_{kk}\), where \(\Box=-\partial_t^2+\nabla^2\). Thus the native transfer found in the same theory, for parallel translated pencils of fixed \(k\), is
\[
 \boxed{\displaystyle d=-\frac{\alpha\hbar}{4\pi}\Box c .}
\]
Here \(\hbar\) is displayed in the modular kernel, and \(\alpha\) is the coframe response per unit physical stress in the same units. The formula requires matching affine anchors on the family of translated cuts or working first on modes with nonzero \(k\cdot P\) and then on smooth decaying packets. Every pair of noncollinear positive-energy massless momenta has a timelike sum \(P\) and admits the rest frame used above. The relation extends by linear superposition and Lorentz transformation. For the full local positive factor beyond its weighted trace more data are needed; the angular and boost-frequency dependence is explicit in the preceding formula for each pair.

On an isolated invariant frequency \(s=-P^2>0\), the resulting scalar ratio is \(c/d=-4\pi/(\alpha\hbar s)\). In particular it has the wrong sign for a positive gravitational density, and its magnitude varies with \(s\). In a general single transverse-traceless channel write \(h^{\rm TT}(P)=b_2(s)\delta T^{\rm TT}(P)\) where this proportionality is justified for the actual metric and sources. Then an all-source positive constant \(\eta\) on a spectral interval would require
\[
 b_2(s)=-\frac{4\pi}{\hbar\eta\,s}
\]
throughout that interval. The minimal local Goldstino coframe supplies the constant \(4/F^2\). A common mode of statistical and optical transport is therefore present, but the particular transform generated by this symmetry supplies two extra derivatives. Extending the channel statement to multiple independent tensor form factors requires the corresponding operator equality on each excited channel. No massless graviton or physical microscopic inverse operator has been derived here.

## Which spectral information the optical measurements retain

Even full knowledge of the leading metric throughout spacetime does not reconstruct each boost-resolved change of the positive factor. For an explicit example, put the particle–hole pairs at the same rest frequency, uniformly distributed in azimuth on a cone of polar cosine \(m\), and pump with \((\mathbf p\cdot\hat z)\sigma_z\). The projected coherence is real before free evolution, proportional to \(\Omega m(1-m^2)\) times the pump strength. The axial pressure is proportional to \(-\Omega^2 m^2(1-m^2)\) times that strength. Axial symmetry and tracelessness fix all other stress components from this pressure. Choose two cone loads from the *ordinary stress quadrupole*, so that the entire physical stress and leading metric agree as functions of time. The null spectral diagonal still contains the independent phase \(\exp[i\sigma\log((1-m)/(1+m))]\). Cones \(m=1/3\) and \(2/3\) give different boost-resolved readings although their fixed-weight integrals agree. The ideal cones are angular spectral kernels that can be replaced by narrow smooth normalized angular bands. This shows why reconstructing the entire positive operator from a ray measurement is stronger than deriving the weighted trace entering the relational equation.

## Numerical checks and receiver scope

The calculation diagonalizes the native two-band Weyl Hamiltonian, integrates the positive-factor response over boost frequencies, and independently computes the stress from the three ordinary current matrix elements. A separate finite difference reads the optical screen determinant. Two invariant frequencies, two different launches and seventeen cuts give 68 mode comparisons. Doubling the invariant frequency gives four times the predicted area at a fixed completion amplitude. Carrying even the *signed* first frequency normalization to the second produces a relative profile defect of 3. The statistical and geometric derivative predictions use no fitted parameters.

The additional smooth matter pump couples to \((\mathbf p\cdot\mathbf d)(\mathbf s\cdot\boldsymbol\sigma)\) during preparation, with independently fixed axes, a smooth compact positive-frequency envelope, and the conjugate negative-frequency envelope for a Hermitian source. Its pulse is asymptotic in time; the reported free state is the prepared outgoing state. The response integrates the full angular sphere and the physical \(d^3p/(2\pi)^3\) radial measure over \(0.21<\Omega<0.75\). All derivatives decay at early and late times, fixing the affine anchors in this example. The homogeneous response is a density per reference area, obtained as a large-volume limit. [Numerical implementation](goldstino.py) · [Spectral comparisons, area readings and packet](goldstino.json)

The comparison uses the leading vacuum-subtracted change on a physically aligned null receiver. For a spatially translated packet, include the change of bank in pulling it back to the original reference. At fixed finite resolution its contribution to the *state* response from the metric-induced motion enters at higher order in \(\alpha\) once the same moving receiver's vacuum reading is subtracted. A raw entropy with a changing number of ultraviolet modes also has an instrument-dependent vacuum-area response. The material-state derivative has its completion interpretation wherever the original energy/matter completion hypotheses give \(\delta C_M=-\delta S_M\). One may first take the state derivative with antiperiodic infrared boundary conditions, finite ultraviolet resolution and a finite box, where a first-order pure biased state costs second-order energy, and then form the vacuum-subtracted smooth-packet limit. This argument gives no independently normalized raw continuum entropy with a moving cutoff. The leading covariance calculation does not identify an exact positive polar factor for the interacting non-Gaussian vacuum at finite \(F\).
