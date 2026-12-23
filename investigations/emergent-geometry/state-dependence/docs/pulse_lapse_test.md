# Can a scalar lapse reproduce the oscillator modular response?

At \(t=1\) and \(t=\pi/2\), the two pulse preparations produce different regional modular couplings between sites two lattice spacings apart. A scalar weighting of the oscillator's native energy density has identically zero couplings there for every lapse. At \(t=\pi/2\) both preparations have the same flat spatial rod metric.

## Test

Use the 27-site region in the periodic \(24^3\) lattice and the Gaussian kernels extracted independently for the two preparations \(q=\pm0.45\). In the archived oscillator units, \(z=(X_1,\dots,X_{27},P_1,\dots,P_{27})\) and the centered regional modular Hamiltonian is \(K=\tfrac12(z-\bar z)^T G(z-\bar z)+c\). The diagnostic compares \(\Delta G=G_+-G_-\) at the same time. The additive normalization and common displacement do not enter the quadratic Hessian.

The native energy contains onsite \(P_i^2,X_i^2\) and nearest-neighbour springs \((X_i-X_j)^2\). Multiplying these terms by arbitrary scalar weights retains only \(XX\) onsite or on a bond and \(PP\) onsite. Let \(F\) be a set of entries forbidden to every such scalar weighting, and let \(\Pi_F\) retain just those entries. For the Hessian \(W\) of any candidate difference of two scalar-weighted Hamiltonians,

\[
\frac{\|\Delta G-W\|_F}{\|\Delta G\|_F}
\ \geq\ \frac{\|\Pi_F\Delta G\|_F}{\|\Delta G\|_F}.
\]

No optimization over lapses is needed. The weaker spatial test allows *any* quadratic blocks onsite and on nearest-neighbour bonds, including mixed position–momentum terms. Its forbidden set consists of all pairs at lattice graph distance greater than one.

## Measured fractions

Each percentage uses the Frobenius norm of the full \(54\times54\) response matrix in its denominator. Both transposed entries occur in the sum of squares. The percentages give amplitudes and their squares give fractions of squared norm. Some rows overlap.

| Coefficients of \(\Delta G\) retained | \(t=1\) | \(t=\pi/2\) |
|---|---:|---:|
| All blocks at graph distance greater than one | 5.603% | 12.855% |
| Only \(XX,PP\) at distance greater than one | 4.843% | 10.356% |
| Only \(XP,PX\) at distance greater than one | 2.818% | 7.616% |
| All \(XP,PX\), irrespective of distance | 19.330% | 83.611% |
| All entries outside the support of the native scalar-weighted energy | **19.948%** | **86.797%** |

The absolute response norms are \(1.32391423\) and \(0.99152187\), respectively. For the individual kernels \(G_+,G_-\), the separated-site fractions are \(3.011\%,3.017\%\) at \(t=1\) and \(8.214\%,8.305\%\) at \(t=\pi/2\), each relative to its own norm. Thus the two preparations differ in coefficients that already occur in their individual modular Hamiltonians.

The fixed witness uses the pulse origin and the site two steps inward along the pulse axis, at \((-2,0,0)\). For this same pair the \(XX\) response is \(+0.00716543\) at \(t=1\) and \(+0.00838511\) at \(t=\pi/2\). The witness does not require a search over entries or any \(XP\) response.

These are finite differences of two nonequilibrium states on one lattice, at one spacing, on one microscopic region. The norm is tied to the stated canonical units and contains all regional modes. The site support test establishes an exact mismatch with the native scalar-lapse ansatz at the level of the archived finite-lattice Hessian, up to numerical precision. Establishing continuum nonlocality or a discrepancy in a low-energy sector would require additional scaling or projected-mode tests.

The [calculation](../code/pulse_lapse_test.py) reads the [archived covariance and Gibbs matrices](../results/pulse_fields.npz). The [numerical output](../results/pulse_lapse_test.json) includes both signs, the response, and the four quadratic coefficients at the fixed pair.
