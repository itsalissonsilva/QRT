# A statistical limit that selects a fixed-volume area response

There is a way to obtain an entropy–area derivative without assuming equilibrium under changes of area. It uses a collective fluctuation shared by a quantum memory and its material boundary. The fluctuation must dominate their separate response to preparations with a specified physical budget. The model below makes that statement quantitative. A second flag with its own source gives a way to falsify a stronger interpretation of the result.

## Preparation, accessible system and geometric instrument

Each of \(N\) modules contains a qubit, a qutrit, and two readable routing flags \(s_i,t_i=\pm1\). The first payload goes to the exterior terminal for \(s_i=-1\), the second for \(t_i=+1\). The other payloads remain inside. Both addresses are always available to the matter observer. Addresses are classical sectors of this apparatus. Arbitrary coherent operations on the payloads inside each sector are allowed. Operationally each sector has six payload states, irrespective of where they have been routed. The full matter marginal, including the joint distribution of all readable addresses, is part of the completion task.

Let \(m=N^{-1}\sum s_i,\ r=N^{-1}\sum t_i,\ w=N^{-1}\sum s_it_i\). The native energy is \(E=-JN m^2/2\). One realization is a shared uniform ferromagnetic coupling among the first latches. The second latch has no bias. Heat-bath flips coupled to a thermal reservoir obey detailed balance for this energy; reversible rerouting carries the quantum payload to its new terminal. The reference is the Gibbs ensemble with payloads maximally mixed. On the flags it has weights \(p_z\propto \exp(KN m^2/2)\), \(K=\beta J\). The payload degeneracy \(6^N\) is constant. None of the transition rates refers to entropy, detector size or curvature. The coupling is long range. This model tests collective selection in material assemblies, independently of relativistic locality.

For an arbitrary feasible full matter marginal, the compatible global entropy is maximized by retaining that marginal and using a maximally mixed exterior in each address block. This follows by conditional subadditivity and the dimension bound, both saturated by the same extension. Thus the optimized completion \(C_M=S_{\max}(ME)-S(M)\) is the expectation of the exterior log dimension. In nats per module its record is
\[
 c(z)=c_*+c_s m+c_t r,\qquad c_s=-\tfrac12\ln2,\quad c_t=\tfrac12\ln3 .
\]
The same completion is a signed merging cost under the compound-source assumptions with these records. \(c\) happens to be nonnegative in this mixed memory. The modular observable of the **complete** reference matter receiver, \(K_M=-\log\sigma_M\), acts in block \(z\) as \(-\log p_z+\log d_M(z)\), where \(d_M(z)d_E(z)=6^N\). Hence
\[
 \delta C_M=-\delta\langle K_M\rangle+\beta\,\delta\langle E\rangle .
\]
At fixed original mean energy the statistical equilibrium is exact. In fact \(S(M)+C_M-\beta\langle E\rangle\) loses exactly \(D(\rho_M\Vert\sigma_M)\) relative to its maximum. This holds for feasible correlated flags and noncommuting quantum states within the blocks. Its second derivative is minus the relative-entropy Hessian along normalized variations about the reference. This sign concerns the physically specified information frontier.

The same two flags orient six congruent unit cells. A three-cell bar is assembled along \(x\) when \(s=-1\) and along \(z\) when \(s=+1\). A second identical bar is docked to the first along \(x\) for \(t=+1\) and along \(z\) for \(t=-1\). Each completed rectangular module is one unit high in \(y\). Local rods, right angles, face diagonals and clocks are calibrated on the rigid elementary cells. Edge lengths can be realized by bidirectional, unit-cost quantum relay transitions arranged end to end. A straight run of \(j\) transitions takes \(j\) ticks for a coherent tag. Under the sum of active directed-link uses, \(j\) elementary Bell pairs and swapping attain the end-to-end tariff, and the \(j\) successive cut bounds certify optimality on that line. Use the previously calibrated flat cell for the transverse Gram and measure along the actual assembled axes. The native clocked cell geometry and route switches are inputs of this material instrument; a dynamical Lorentzian metric has not been inferred from the latches.

| Flags \((s,t)\) | Width \(u\) | Depth \(v\) | Exterior payload dimension |
|---|---:|---:|---:|
| \((-,-)\) | 3 | 2 | 2 |
| \((-,+)\) | 6 | 1 | 6 |
| \((+,-)\) | 1 | 6 | 1 |
| \((+,+)\) | 2 | 3 | 3 |

The independently reconstructed volume is \(u v=6\) in all four cases. The allowed docking operations preserve a filled inventory of rigid cells without voids or overlaps. This gives fixed physical volume on the entire preparation space. It is contingent on rigidity and admissible docking. A different example derives fixed volume from saturation of a memory capacity bound. [Bulk resource optimization](volume/README.md)

Align the faces with outward normal \(+z\) at \(z=0\), let the occupied depth extend toward \(-z\), and keep the thickness along \(y\) equal to one. Concatenate modules in \(x\) and identify the ends periodically in the material chart. This gives a closed compact boundary made of the top, bottom, two side walls and exposed step walls. The modular task specified above retains all inside records and addresses, with no access to the exterior payloads. In this instrument which payloads are accessible is set by the routed terminals. The distinction between its marked upper aperture and its whole external boundary can be measured:
\[
 a_{\rm top}=\frac1N\sum_i u_i=3-\tfrac32m+r-\tfrac12w,\quad
 a_{\rm ext}=12+\frac1N\sum_i [u_i+u_{i+1}+|v_i-v_{i+1}|] .
\]
The absolute value counts the exposed walls after gluing; buried faces contribute zero. Both areas are per module in squared calibrated length units. Direct enumeration of the exposed faces of every four-module configuration verified this formula and volume 24 in all 256 assemblies. The upper aperture and closed surface are two distinct geometric questions to ask of this device. A material compact strip with this boundary is also distinct from a spacetime ball.

## Choosing the slope without testing entropy against deformation

At fixed \(m\) the equiprobable \(s\) flags are a sample without replacement. Each \(t\) is independently unbiased. Two distinct \(s\)'s have conditional mean product \((Nm^2-1)/(N-1)\). The conditional mean of any neighboring-pair observable at fixed \(m\) is consequently a polynomial of degree at most two. For the closed area its coefficient of \(m\) is
\[
 a_1=2\mathbb E_0[u s]+\mathbb E_0[|v-v'|(s+s')]=-3+\tfrac12=-\tfrac52 .
\]
Here \(\mathbb E_0\) averages the four possible hardware settings or two independent copies of that table. This step only uses the geometry of the switches. The memory supplies its own \(c_s\) by counting exterior dimensions. It predicts
\[
 \eta_{\rm ext}=c_s/a_1=\ln2/5,\qquad
 \eta_{\rm top}=c_s/(-3/2)=\ln2/3 .
\]
No deformation data are fitted. The positive values and their difference are predictions for these two instruments. For a small uniform *odd* field conjugate to \(m\) the ratios are exact at every finite \(N\) at the symmetric reference. This single perturbation alone would be a poor test; it cannot tell an ordinary disordered ensemble from the critical regime.

## A held-out test over the entire accessible preparation space

Use \(p_\epsilon=p(1+\epsilon B)+O(\epsilon^2)\) on the flags. Normalize a two-sided tangent by its total preparation cost \(D(p_\epsilon\Vert p)=\epsilon^2\langle B^2\rangle/2+O(\epsilon^3)\). Impose only the independent physical condition \(\delta\langle E\rangle=0\), i.e. \(\mathrm{Cov}(B,m^2)=0\). The observable gradients are central, so arbitrarily changing the quantum payloads at fixed flags adds no first-order signal. Pinching onto flags cannot increase quantum relative entropy. Thus the worst-case norm of the differential of any real record \(O\) is exactly
\[
 \sup_{\langle B\rangle=0,\ \langle B^2\rangle\le1,\ \delta E=0}
 |\partial_\epsilon\langle O\rangle|
 =\left[\mathrm{Var}(O)-\frac{\mathrm{Cov}(O,m^2)^2}{\mathrm{Var}(m^2)}\right]^{1/2}.
\]
Equality is attained by the normalized projected score if a preparation apparatus can read and bias the joint address pattern before docking. This is a relative-entropy budget. Reversible isothermal work realizes its usual free-energy interpretation under full control. Time, postselection and the memory needed to implement a general bias can cost extra. With limited controls the displayed supremum remains an upper bound, and the independently available simple flag biases remain physical tests. The mathematical test allows every address tangent and every within-block quantum tangent.

For the top aperture the centered residual \(D=c-\eta_{\rm top}a_{\rm top}-\mathrm{const}\) is \(d_t r+d_w w\), where \(d_t=(\ln3)/2-\eta_{\rm top}\), \(d_w=\eta_{\rm top}/2\). Since the \(t\)'s are independent, its exact norm at the symmetric reference is \(\sqrt{d_t^2+d_w^2}/\sqrt N\). This bound even has a finite-cost version. Conditional on all \(s\)'s, \(D=N^{-1}\sum_i(d_t+d_ws_i)t_i\). Bounding its moment generating function by the sub-Gaussian bound for a sum of independent symmetric signs gives
\[
 |\mathbb E_{p'} D|\le (|d_t|+|d_w|)\sqrt{2D(p'\Vert p)/N}.
\]
For the closed boundary, the residual has a conditional mean that is a constant plus a multiple of \(m^2\); the energy projection removes both. At fixed \(m\), a transposition of two \(s\)'s or a flip of one \(t\) changes only a bounded number of edge terms. The bounded-differences variance for independent signs and a random permutation is therefore \(O(1/N)\) for the intensive area. For reproducibility the solver computes the **exact** projected variance from all coinciding, adjacent and disjoint bond pairs and the first four distinct-spin moments.

Independently, the physical reference selects the collective mode. Its magnetization probability is
\[
 p_N(m)\ \propto\ {N\choose N(1+m)/2}\exp(KNm^2/2).
\]
Stirling expansion gives rate \((1-K)m^2/2+m^4/12+O(m^6)\) near zero. At \(K=1\), \(N^{1/4}m\) converges with its moments to the distribution proportional to \(\exp(-x^4/12)\). In particular \(\sqrt{N}\,\mathrm{Var}(m)\to\sqrt{12}\,\Gamma(3/4)/\Gamma(1/4)\). At any fixed \(K<1\) away from criticality, \(\mathrm{Var}(m)\sim[N(1-K)]^{-1}\). At \(K>1\) the symmetric finite-volume Gibbs state becomes a mixture of two oppositely ordered phases. A mixture-weight shift can give macroscopic agreement even there. Conditioning on a single ordered phase removes this contribution to the fluctuations. [Mean-field Ising equilibrium and dynamics](https://arxiv.org/abs/0712.0790)

**Selection result.** At criticality, for either independently specified surface the worst-case slope of \(c\) at unit preparation cost is of order \(N^{-1/4}\). The worst-case slope of \(c-\eta a\) is of order \(N^{-1/2}\) or smaller. In the fluctuation units \(N^{1/4}\) the first quantity has a nonzero limit and the second vanishes. The relative worst-case error goes to zero as \(N^{-1/4}\). This is a statement about two norms over **all** bounded-cost tangents. It gives an absolute bound at that resolution for each tangent; it does not give a small fractional error on a tangent whose leading signal vanishes.

| \(K\) | Modules | Worst completion slope | Worst residual / worst completion, top | Same ratio, closed boundary |
|---|---:|---:|---:|---:|
| 0.65 | 32 | – | 0.4361 | 0.6162 |
| 0.65 | 32,768 | – | 0.4216 | 0.6058 |
| 1.00 | 32 | 0.18262 | 0.3277 | 0.4466 |
| 1.00 | 32,768 | 0.02802 | 0.0668 | 0.0957 |

The quantitative separation of scales is specific to this ensemble. At criticality and fixed \(\langle E\rangle\), it yields \(\delta\langle K_M\rangle=-\eta_{\rm ext}\delta A_{\rm ext}\) to leading order per module in the stated fluctuation units. It does not hold at every resolution. Applying the independently available tilt \(\exp(h\sum_i t_i)\) leaves the original energy unchanged, even at finite \(h\). At \(h=0\) it gives \(\partial_h c=(\ln3)/2=0.54931\), while \(\eta_{\rm top}\partial_h a_{\rm top}=\ln2/3=0.23105\). On the closed boundary the same source also disagrees. A fixed-intensity bias costs order \(Nh^2\), and a unit-cost spectator bias produces a signal on the ordinary \(N^{-1/2}\) fluctuation scale. The absolute discrepancy in *total* nats can grow with \(N\). The critical result must therefore keep its stated normalization when applied to a physical aperture.

## Predicting the relaxation of the statistical excess

Let each \(s\) be refreshed at rate one from its conditional Gibbs law and each \(t\) independently at rate \(\nu\). This is a physical stochastic implementation; a record of the switches is lost to the bath. For \(k\) positive first latches and \(m=2k/N-1\), the forward and backward rates for \(k\) are
\[
 W_+=N(1-m)[1+\tanh K(m+1/N)]/4,\qquad
 W_-=N(1+m)[1-\tanh K(m-1/N)]/4.
\]
These rates follow from the energy change of a single flip. The magnetization relaxation gap at \(N=4096\) is \(0.35035\) for \(K=0.65\) and \(0.01224\) for \(K=1\) in per-latch clock units. The critical gap times \(\sqrt N\) rises from 0.746 at \(N=64\) to 0.784 at \(4096\). The gap reported is that of the exact lumped magnetization process. The collective time scale also follows by setting \(m=N^{-1/4}x\) and \(t=N^{1/2}u\) in its generator, giving \(\partial_x^2-(x^3/3)\partial_x\) at criticality.

In contrast, the excess on the top aperture obeys an exact stationary two-time law at *all* sizes:
\[
 \langle D(t)D(0)\rangle=\frac{e^{-\nu t}}N
 \left[d_t^2+d_w^2\langle s_i(t)s_i(0)\rangle\right].
\]
Only equal-site contractions of the independent second latches survive. A short preparation bias on \(D\), followed by release, measures this correlation as a linear response; biases of \(r\) and \(w\) separately implement the test. This identifies the lifetime of the discrepancy from independently observable switching and spin histories. Exact evolution of all 256 flag configurations at \(N=4\) and four delays checks it against the direct detector signals. This is a causal material prediction. Neither its time constant nor that of the critical collective mode is a cosmological parameter. [Solver](selection.py) · [All static and time-domain measurements](selection.json)
