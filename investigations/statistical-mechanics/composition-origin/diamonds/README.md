# A common statistical origin for the modular lapse and an interval-space volume

An endpoint experiment, an energy measurement and a replica entropy can measure three responses of the same one-dimensional quantum medium. In a vacuum conformal family they satisfy
\[
 \delta\langle K_{[a,b]}\rangle
 =2\pi\int_a^b w_{ab}\,\delta e(x)\,dx
 =-\frac{c}{6}\,\delta\log dV_{\cal I}(a,b).
\]
Here \(c\) is the common left and right central charge, in units \(\hbar=v_{\rm light}=1\). \(dV_{\cal I}\) is the volume of a small cell in the Lorentzian space of causal diamonds based on a common spatial slice. The cell specifies a range of left and right endpoints. Its volume follows from endpoint transformations and can be read through the return probability of two physical operations. This realizes spatially varying compensation with no fitted weight, simultaneously on overlapping diamonds. Its geometric meaning differs from the fixed-proper-volume area of the physical ball in the QRT equation.

## Endpoint composition and the independent measurement

Take a parity-symmetric vacuum orbit of a unitary \(1+1\) conformal theory on the line, with the same increasing spatial map \(f\) for the two equal-time endpoint factors. The circle of length \(L\) uses the projective coordinate \(F(x)=\tan[\pi f(x)/L]\), understood in overlapping coordinate patches. On the line \(F=f\). Endpoint differences and infinitesimal endpoint transformations define the projectively invariant function
\[
 D(a,b)=\frac{F(b)-F(a)}{\sqrt{F'(a)F'(b)}} .
\]
Use the oriented positive branch on each interval. On the circle this reads \(D=(L/\pi)\sin[\pi(f(b)-f(a))/L]/\sqrt{f'(a)f'(b)}\). Ordered endpoints give the two null directions on interval space since inclusion can change either endpoint at fixed opposite endpoint. The invariant line element is \(\kappa\,da\,db/D^2\), with an arbitrary constant unit \(\kappa>0\). Its invariance follows directly from the Jacobians of the endpoints and the cancellation of a common projective transformation of \(F\). A coordinate cell therefore has \(dV_{\cal I}\propto D^{-2}da\,db\). The relation holds without a bulk gravity dual. The established interpretation of interval space via inclusion and integral geometry gives additional context. [Integral geometry and holography](https://arxiv.org/abs/1505.05515)

The operational measurement uses a local endpoint field of independently known scaling dimension \(\Delta\). Conformal covariance gives its equal-time two-point amplitude proportional to \(D^{-2\Delta}\). In the spin chain below, applying the Hermitian unitaries \(\sigma^x_a,\sigma^x_b\) and projecting back onto the prepared ground state has probability \(P_{ab}=|\langle\sigma^x_a\sigma^x_b\rangle|^2\). The free-fermion experiment uses a parity-even product of two endpoint Majoranas. In each case the leading continuum dependence is \(P_{ab}\propto D^{-4\Delta}\). Its microscopic normalization cancels from all variations. Probabilities of the all-success event multiply on independently prepared copies, so \(-\log P\) is an independently operational rate per copy. Its monotonicity under the full set of QRT tensor conversions has not been established. At fixed chart endpoints the measured cell-volume response is \(\delta\log dV_{\cal I}=(2\Delta)^{-1}\delta\log P_{ab}\). Choosing a positive-volume element from the causal-inclusion geometry fixes the sign and exponent before measuring modular or replica responses.

The endpoint data also compose as transfer operators. The Schwarzian derivative gives a unit-determinant projective transfer equation,
\[
 D_{bb}+\tfrac12\{F,b\}D=0,\qquad D(a,a)=0,\quad D_b(a,a)=1.
\]
The two columns of the transfer matrix are built from \(-\partial_a D(a,b)\) and \(D(a,b)\) and their \(b\) derivatives. Ordinary matrix multiplication sews adjacent segments:
\[
 D(a,c)=-\partial_1 D(b,c)\,D(a,b)+D(b,c)\,\partial_2 D(a,b).
\]
The transfer matrix is reconstructible from two-point measurements at nearby endpoints. Its composition is projective transport. Additive proper lengths and composition of arbitrary multiparty resources are stronger requirements.

## Why the lapse appears twice

The vacuum-sewing partition function on the \(n\)-sheeted interval cover gives two replica twist insertions of dimension \((c/12)(n-1/n)\). Thus \(\log\operatorname{Tr}\rho_{ab}^n=-(c/6)(n-1/n)\log(D/\epsilon)+\text{constant}_n\). Differentiating at one gives \(S_{ab}=(c/3)\log(D/\epsilon)+\text{constant}\) at fixed physical cutoff. The endpoint return inserts an ordinary field in the same statistical theory. Its scaling dimension and the twist dimension are independently fixed. The reference modular first law gives \(\delta S_{ab}=\delta\langle K_{ab}\rangle\). This proves the interval-volume identity under the stated hypotheses. At finite departure on the conformal orbit, \(\Delta\langle K^{(0)}_{ab}\rangle+(c/6)\Delta\log dV_{\cal I}=D_{\rm rel}(\rho_{ab}\Vert\rho^{(0)}_{ab})\). Constants and the cutoff cancel. [Conformal interval excitations and stress reconstruction](https://arxiv.org/abs/1605.00341) · [Vacuum fermion modular flow](https://arxiv.org/abs/0903.5284)

There is an independent calculation of the spatial weight. Both stress components of the parity-symmetric state give \(e(x)=-c\{F,x\}/(12\pi)\), including the vacuum Casimir term on the circle. Hence \(D_{bb}=(6\pi/c)e(b)D\). Varying this initial-value problem around the vacuum and using its retarded-in-endpoint Green function gives
\[
 \delta\log D(a,b)=\frac{6\pi}{c}
 \int_a^b \frac{D_0(a,x)D_0(x,b)}{D_0(a,b)}\,\delta e(x)\,dx .
\]
In the line vacuum \(D_0=b-a\), so the kernel is \(w=(x-a)(b-x)/(b-a)\). This equals the quadratic diamond lapse \((R^2-(x-x_0)^2)/(2R)\). On the circle the corresponding \(D_0=(L/\pi)\sin[\pi(b-a)/L]\) gives the sine-weighted lapse. No position dependence was inserted in the microscopic endpoint operations. A spatially variable Hamiltonian \(H_s=\int(1+s\,v(x))e(x)\,dx\) gives such vacuum comparisons in the continuum. Its smooth positive velocity is uniformized by \(f'=v_{\rm eff}/(1+s\,v)\), with \(v_{\rm eff}^{-1}=L^{-1}\int dx/(1+s v)\). The ordinary static source can concentrate stress near one part of the system, with either sign in its first-order local response. [Ground-state and diffeomorphism construction](https://arxiv.org/abs/1912.04821)

## Three microscopic measurements and reverse response

The half-filled critical hopping chain has dispersion \(-\cos k\), measured velocity one and one massless Dirac species. Antiperiodic boundaries select a unique finite-volume vacuum. The local source modulates the original bond hopping through \(h_s=h+s\{\operatorname{diag}(v),h\}/2\), with \(v_j=\exp[(\cos(2\pi(j/N-0.46))-1)/0.44^2]\). Diagonalizing or differentiating its occupied projector prepares microscopic ground-state variations. The experiment measures the following quantities separately:

- The restricted covariance determines the genuine regional modular logarithm and its expectation slope.
- The particle-number conserving reference allows the two-endpoint Majorana return to be read as \(P=|2\,{\rm Re}\,C_{ij}|^2\). At half filling we choose odd separation and use the geometric mean of adjacent equally displaced probe pairs to center them on the half-site cut. The leading free endpoint dimension is \(1/2\).
- The nearest-neighbor kinetic energy of the reference Hamiltonian is measured on each bond, then integrated against the circle lapse. This excludes the explicit work done by changing the Hamiltonian.

One common source gives the following derivatives per unit amplitude for \(N=768\). The circle lengths and coefficients are fixed before measuring the slope.

| Interval endpoints | Regional modular cost | Endpoint prediction \(-\delta\log P/6\) | Weighted bond energy |
|---|---:|---:|---:|
| 91.5, 376.5 | 0.0682119 | 0.0682048 | 0.0682120 |
| 268.5, 521.5 | −0.0744462 | −0.0744404 | −0.0744463 |
| 168.5, 575.5 | −0.0502206 | −0.0502200 | −0.0502207 |
| 421.5, 652.5 | 0.0417967 | 0.0417987 | 0.0417968 |

The largest of the four absolute modular-versus-endpoint discrepancies at \(N=96,192,384,768\) is respectively \(5.07\,10^{-4},1.21\,10^{-4},2.79\,10^{-5},7.1\,10^{-6}\). The exact endpoints shift slightly between sizes to retain the permitted probe parity. The archive gives the continuum prediction at the actual endpoints of every run. The source width scales with size and the integrated responses stay finite. At \(N=96\) direct rediagonalization agrees with the full projector derivative within \(2.2\,10^{-10}\) elementwise at source amplitude \(0.0003\). Clipping extreme occupation logarithms at \(10^{-10}\) or \(10^{-13}\) gives the same reported digits. [Implementation](experiment.py) · [Unrounded measurements](results.json)

The same relationships respond in both directions. Write \(V=\partial_s H\) for the local energy source and \(O=c_i^\dagger c_j+c_j^\dagger c_i\) for a physical coherent endpoint hop. The unperturbed and source-perturbed number-conserving states give \(\langle O\rangle=2\,{\rm Re}\,C_{ij}\). A weak reverse source \(tO\) changes the measured local energy \(\langle V\rangle\). Equality of the two mixed derivatives of the nondegenerate ground-state energy gives \(\partial_t\langle V\rangle=\partial_s\langle O\rangle\). Directly rediagonalizing with the endpoint source gives \(+0.0046022680\) and \(-0.0053167006\) for two overlapping intervals, compared to \(+0.0046022688\) and \(-0.0053167007\) from the forward local energy experiment. These are static reciprocal susceptibilities with finite separation and independently specified, experimentally different sources.

## Interacting microscopic check

An interacting spin chain uses \(H=\sum_j(S^x_jS^x_{j+1}+S^y_jS^y_{j+1}+\tfrac12 S^z_jS^z_{j+1})\). The same smooth profile multiplies all terms of each physical bond, evaluated at its midpoint. The known long-distance transverse-spin exponent fixes \(\Delta=(1-\arccos(1/2)/\pi)/2=1/3\), and the critical continuum has \(c=1\). The endpoint is the independently defined product of microscopic spin flips. The continuum prediction is now \(-\delta\log P/(12\Delta)=-\delta\log P/4\). Exact diagonalization in the zero-magnetization sector supplies the ground states at \(s=0,\pm0.00025\); the regional logarithm is taken from an ordinary partial trace of the spin state. The full spin-flip return includes the correct overlap with the original state when the pair of flips also has amplitude outside the magnetization sector. [Critical XXZ spin correlations](https://arxiv.org/abs/hep-th/0206093) · [Critical XXZ effective theory](https://arxiv.org/abs/cond-mat/9712314)

| \(N=20\) endpoints | Regional modular cost | Endpoint prediction | Conformal prediction at those cuts |
|---|---:|---:|---:|
| 1.5, 9.5 | 0.10531 | 0.08354 | 0.09158 |
| 6.5, 13.5 | −0.09314 | −0.08587 | −0.08713 |
| 10.5, 16.5 | 0.06426 | 0.06051 | 0.06467 |

All three signs agree at all tested sizes. The maximum absolute difference between the endpoint and modular readings at 12, 16 and 20 sites was \(0.0663,0.0419,0.0218\). Individual intervals sample different parity effects and cut positions. Halving the source step at 12 sites changes the modular slopes by less than \(4\,10^{-9}\). The finite-size evidence supports a qualitative response in the interacting system; those sizes do not resolve the continuum coefficient precisely. [Interacting solver](xxz.py) · [Finite-size measurements](xxz.json)

## An actual maximum conditional completion in the same medium

A thermal realization supplies a physical extension problem for which the interval-volume response also equals the derivative of the **optimized ordinary conditional entropy**. This is an energy-constrained extension of the tracial theorem. On a finite lattice let \(\omega=\exp(-\beta H)/Z\), \(0<\beta<\infty\), and let \(E_0={\rm Tr}\,\omega H\). For a region \(B\) and its physical complement \(C\), consider
\[
 {\cal S}_{E_0}(C|B;r)
   =\max_{\sigma_B=r,\ {\rm Tr}\,\sigma H=E_0}
      [S(\sigma)-S(r)] .
\]
The admissible completions are all density operators of the original chain with the observed local state and fixed mean physical energy. No entropy, area or endpoint data are used to choose them. The condition has its usual thermodynamic meaning of comparing ensembles of fixed internal energy. The Gibbs state maximizes total entropy at that energy by positivity of relative entropy.

**Thermal completion lemma.** Let \(\omega_s\) be a differentiable admissible full-rank lift through \(\omega\), \(r_s=(\omega_s)_B\). Its actual joint entropy and the Gibbs maximum bracket the optimized joint entropy:
\[
 S(\omega_s)-S(r_s)\ \le {\cal S}_{E_0}(C|B;r_s)
 \le S(\omega)-S(r_s).
\]
The gap between the bounds equals \(D_{\rm rel}(\omega_s\Vert\omega)\) and has zero first variation. For a twice differentiable lift it is \(O(s^2)\). It follows that \(\delta{\cal S}_{E_0}=-\delta\langle K_B\rangle\). More precisely, the difference between the upper bound and the optimum at any feasible \(r\) is \(\min_{\sigma_B=r,\ {\rm Tr}\sigma H=E_0}D_{\rm rel}(\sigma\Vert\omega)\). This construction uses the canonical weight of the actual native Hamiltonian. A maximally mixed microscopic ensemble is unnecessary.

Ordinary smooth local energy sources give exact fixed-energy lifts. Set \(\omega_s\propto e^{-\beta(s)(H+sV)}\), with thermostat temperature chosen only to keep the measured expectation of the *original* \(H\) equal to \(E_0\). Its derivative with respect to inverse temperature at zero source is \(-{\rm Var}_\omega H<0\), so the implicit-function theorem gives a unique nearby lift. No geometric reading enters the temperature adjustment. For a translation-invariant reference and a profile-weighted energy density \(V\) the slope is \(\beta'(0)=-\beta\,\overline v\), which accounts for the uniform perturbation.

On the thermal infinite line the same conformal formulas follow from \(F=\exp(2\pi f/\beta_{\rm eff})\). The unperturbed \(D_0(a,b)=(\beta/\pi)\sinh[\pi(b-a)/\beta]\) fixes the thermal interval lapse independently. For the conformal source family the thermal lemma and the endpoint transformation law give
\[
 \delta{\cal S}_{E_0}(C|B;r_B)=\frac{c}{6}\delta\log dV_{\cal I}
 =-\delta\langle K_B\rangle
\]
in the scaling limit. The global maximization is defined and proved **before** passing to this local continuum limit. In a mixed state \(P=|{\rm Tr}\,\omega_s O_aO_b|^2\) can be read by interferometry or by preparing a purification and testing its return after the two operations on the physical system. It is not the probability of one particular microstate. A finite thermal ring is a torus; the line formula requires thermal lengths and measured intervals short relative to the full circumference.

For rings of 192, 384 and 768 sites we took \(\beta=N/12\), keeping lattice spacing well below the thermal length and the ring twelve thermal lengths long. An independent finite-source test kept energy fixed to \(8\,10^{-15}\) and found the gap between entropy bounds divided by \(s^2\) equal to 0.421, 0.420 and 0.419 for \(s=0.001,0.002,0.004\). At 768 sites the exact finite-system maximum-conditional slopes, from the lemma and the measured regional logarithm, are \(+0.661493,+0.548876,+0.847829\) on three overlapping intervals. The separately measured cell-volume slopes divided by six are \(+0.659756,+0.547504,+0.845441\). The maximum absolute difference shrinks from \(0.04040\) to \(0.00951\) to \(0.00239\) across the three sizes. The hyperbolic lapse integrated against the independently measured local bond-energy response predicts the modular slopes to \(9.3\,10^{-5}\) in the largest run. This is a case where the physical completion problem, operational endpoint statistic and common weight coexist in one medium. [Thermal calculation](thermal.py) · [Fixed-energy measurements](thermal.json)

## What carries over to QRT

1. A distinguished class exists in which the ordinary physical endpoint transformation, regional logarithm, change of energy density, and a geometrically natural volume variation share one spatial lapse. The two physical insertions, together with the replica twist, belong to one microscopic statistical theory. The sign, prefactor and dependence on region are predicted by the transformation laws of its operators. A positive stationary vacuum and local bond-energy sources realize the testing protocol without assigning energy to the endpoints by hand.
2. The thermal construction supplies a maximum-entropy extension with a physical energy constraint and a demonstrated admissible lift, in the same medium in which cell volumes and modular costs are read. The pure vacuum path integral independently supplies ordinary replica and modular responses. Identifying a tracial compatible space for that pure vacuum would require a separate construction.
3. The natural geometric measure counts **nearby intervals of one medium**. All interval-space metrics along this orbit are pullbacks of a constant-curvature metric. Moreover \(D(x,x+dx)=dx+O(dx^3)\) on the line, even when the finite-separation endpoint amplitude changes. Thus the measurement resolves projective transport across a finite interval, while the infinitesimal ruler of the physical slice retains its leading length. It supplies no independently reconstructed proper area of a physical three-ball, no fixed-proper-volume area variation, and no \(3+1\) dimensional curvature susceptibility. Assigning the interval-space volume to that area would introduce a new dictionary. This is the precise step left open by the common statistical construction.

To reproduce the raw measurements, run the three Python files **experiment.py**, **xxz.py** and **thermal.py** under **investigations/statistical-mechanics/composition-origin/diamonds/** with NumPy, SciPy and threadpoolctl installed. Each prints its complete raw JSON; passing **--write** replaces the associated JSON with that run. The interacting calculation reaches 184,756 states in its largest symmetry sector.
