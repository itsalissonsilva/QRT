# Two vacuum calibrations for the collective scalar saddle

All numbers use \(\hbar=c=m_{\rm light}=1\). The heavy scalar mass is \(M=2\), there are \(N=2^{20}\) heavy species and the common Pauli–Villars mass is \(\Lambda=512\). The tagged probe belongs to the existing heavy multiplet. Three confluent regulator fields fix the primary convention. A fourth regulator tests the dependence on that convention. Neither the plane entropy nor the pole calculation takes a pulse or optical aperture as input.

| Vacuum quantity | Per heavy species | Leading total \(N\) |
|---|---:|---:|
| \(I(L:R)/(2A)\) at separation \(1/m_{\rm light}\) | \(0.0001250865\) | \(131.163\) |
| Conical determinant density \(\eta_{\rm cone}\) | \(868.9040\) | \(911111896.3\) |
| Stress bubble pole scale \(M_{\rm P}^2\) | \(138.2904\) | \(145007962.0\) |

The fixed-collar statistical observable supplies \(1.43959\times10^{-7}\) times the coefficient required by the low-frequency pole. The regulated conical determinant instead gives \(\eta_{\rm cone}=2\pi M_{\rm P}^2\) at the scalar saddle. These calculations answer different operational questions. [Numerical data](vacuum.json)

## Fixed positive separation

Let \(L\) and \(R\) be parallel half-spaces with a proper gap \(\epsilon=1/m_{\rm light}\). We use the same \(I(L:R)/(2A)\) protocol as in the preceding pulse test. Fourier transforming a Gaussian scalar of mass \(\mu\) in the two transverse directions yields

\[
\frac{I(L:R)}{2A}=\frac{1}{4\pi\epsilon^2}
\int_{\mu\epsilon}^{\infty}t\,I_{1D}(t)\,dt,\qquad
I_{1D}=2S_{\rm half}-S_{\rm gap}.
\]

The vacuum covariance of a longitudinal oscillator chain gives the gap entropy from its symplectic eigenvalues. The half-chain oscillator spectrum gives its half-line entropy independently. The code refines the longitudinal cell count through \(32,64,128,256\) and extrapolates at fixed proper width. For a heavy species the last two extrapolations differ by \(2.5\times10^{-13}\). Joining the large-distance Bessel tail at \(t=7\) instead of \(8\) shifts the 128-cell result by \(2.1\times10^{-11}\). The mass-one calculation reproduces \(0.0007132952\) per light field. [Scalar entropic function and transverse reduction](https://arxiv.org/abs/cond-mat/0511014) · [Half-chain spectrum](https://arxiv.org/abs/cond-mat/9906224)

In the flat, gauge-fixed large-\(N\) saddle the leading \(O(N)\) matter determinant consists of the \(N\) heavy scalar determinants. We assume a smooth replica continuation and the fixed-saddle matter subregions in making this comparison. Adding the known single light Gaussian contribution gives \(131.16342\). Collective fluctuations, constraints at a relational boundary and interactions can also contribute at subleading order. The full finite-\(N\) operational algebra and its entropy have yet to be constructed. A finite positive-width observable suppresses the short-distance modes on which the pole normalization depends.

## Conical determinant and shear pole from independent variations

Write \(a=\mu^2\), \(b=\Lambda^2\). For \(p=3\) repeated regulator masses (or \(p=4\) in the cross-check) the regulated heat factor and its relevant integral are

\[
W_p(t)=e^{-at}-e^{-bt}\sum_{j=0}^{p-1}\frac{[(b-a)t]^j}{j!},
\qquad I_p=\int_0^\infty \frac{W_p(t)}{t^2}\,dt .
\]

This follows by taking the equal-mass limit of the Pauli–Villars interpolation weights that cancel the first \(p\) mass moments. Numerically \(W_p=e^{-at}\,P(p,(b-a)t)\), using the regularized lower incomplete gamma function to avoid cancellation at \(t=0\). Integration, or subtraction of the Taylor polynomial of \(a\log a\) about \(b\), gives \(I_3=b/2+a\log(a/b)-a^2/(2b)\) and \(I_4=I_3+(a-b)^3/(6b^2)\). [Li and Vaman, §§II.1–II.3](https://arxiv.org/html/2512.06132v1)

The flat half-space replica is a two-dimensional cone times a plane. Its heat-trace excess has coefficient \((1/n-n)/12\), with transverse factor \(A/(4\pi t)\). For a minimally coupled real scalar, \((\log Z_n-n\log Z_1)/A=(1/n-n)I_p/(96\pi)\). Differentiating at \(n=1\) gives the cone area density \(I_p/(48\pi)\). The code evaluates the excess at four replica indices and checks this derivative numerically. No gravitational field equation or area coefficient is used here. [Hertzberg and Wilczek](https://arxiv.org/abs/1007.0993)

In the unperturbed flat theory, choose a Euclidean source of momentum \(Q\) along direction four and insert \(T_{12}\) twice. Wick contraction gives

\[
\Pi_{12,12}(Q^2)=\frac{1}{32\pi^2}\int_0^1 dx\int_0^\infty
\frac{W_p(t)}{t^3}e^{-t x(1-x)Q^2}\,dt .
\]

The numerator of the loop is \(2k_1^2k_2^2\); its Gaussian momentum integral and the ordinary Feynman denominator give the coefficient above. At the tuned zero-momentum saddle the constant inverse susceptibility cancels. With the scalar probe coupling \(\tfrac12 h_{\mu\nu}T^{\mu\nu}\), the off-diagonal Hessian has coefficient \(M_{\rm P}^2/2\). Consequently \(M_{\rm P}^2=-2\Pi'_{12,12}(0)=I_p/(96\pi^2)\) per species. This is the normalization of the conserved-source scattering pole. The code integrates the finite-momentum bubble difference at four positive \(Q^2\) and extrapolates the slope. At \(p=3\) the cone derivative and the independently extrapolated slope obey \(\eta/(2\pi M_{\rm P}^2)=1\) to \(10^{-11}\) relative accuracy. The leading large-regulator limit reproduces the published scattering normalizations \(N\Lambda^2/(192\pi^2)\) for \(p=3\) and \(N\Lambda^2/(288\pi^2)\) for \(p=4\). [Li and Vaman, Eqs. 48–50 and 62–63](https://arxiv.org/html/2512.06132v1)

Both responses are derivatives of the same minimal determinant with the same regulator. This accounts for their equality and its persistence under the change to four regulator fields. In that convention the per-species cone value changes from \(868.9040\) to \(579.1845\). Pauli–Villars subtraction uses signed determinants. A transverse area term defined by that prescription has no independently established interpretation as a positive state entropy of the complete relational theory. A fixed proper collar, an explicit positive microscopic cutoff or a physically defined coarse-graining would each require its own statistical comparison. The vanishing of the clock-coordinate gauge at the tuned pole further complicates an intrinsic definition of the wedge. [Li and Vaman, Appendix A](https://arxiv.org/html/2512.06132v1)

The strict \(O(N)\) numbers use the heavy multiplet on both sides. The JSON also reports both totals with the free light determinant added to show sensitivity to this single-species choice. Those are partial subleading estimates. Run the [solver](vacuum.py) to recompute the [complete record](vacuum.json).
