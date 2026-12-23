# A stationary Wilson curvature response at fixed physical scale

At fixed ball radius \(R=24a\), a band of degenerate Wilson flavor rotations gives a local rod-gain response that survives increasing the box size. In the finest calculation the centered fixed-volume ball has \(\dot A/A=0.00175518\) and the reconstructed spatial scalar curvature has \(a^2\dot{\mathcal R}(0)=-0.000133861\). Dots denote derivatives with respect to the microscopic rotation angle. A separate estimate below proves the signs in the infinite-volume limit. The magnitudes come from the microscopic momentum sums and the smooth rod metric \(h_{ij}=J^{-2}\delta_{ij}\).

## Stationary preparation and rod readout

Use the same empty-port critical Wilson control, occupied negative band in one flavor, reference unit RMS gain and four rod orientations as in the [single-mode test](standing.py). Set \(a=1\) in the following equations. The spatial generator has matrix element

\[
 B_{k,\bar k}=w(q)P_kP_{\bar k},\quad
 \bar k=(-k_x,k_y,k_z),\quad q=2k_x\bmod 2\pi,
\]

where \(P\) is the negative-band projector. The wave vector in the window is signed. With \(q_0=\pi/(2R)\) and \(\sigma=0.8/R\), choose

\[
 w(q)=\sum_{s=\pm1}\exp[-2\sin^2((q-sq_0)/2)/\sigma^2].
\]

This fixes the length scale and the texture independently of every entropy observable. Each reflected pair has equal energy, \(H_kP_kP_{\bar k}=P_kP_{\bar k}H_{\bar k}\). The flavor generator is \((B+bP)\otimes\sigma_y\), where the number \(b\) is fixed by proper volume below. It commutes with the Wilson operator, and restoring the on-site dressing gives stationary preparations of the native empty-port model. A single longitudinal momentum plane contributes order \(1/L_x\) to the intensive response after the transverse sum. A fixed window contains order \(L_x\) such planes as the system grows.

We evaluated the two-station covariance tangent for the microscopic observable \(J_e=\sqrt{\langle G_e^2\rangle}\). Its uncompensated response at edge midpoint \(x\) is \(\sum_{q>0}A_q\cos(qx)\). The calculation obtains each \(A_q\) from the positive Fourier component of the two-site projector variation and independently sums the complex real-space blocks at five sample positions. The two results differed by less than \(3\times10^{-17}\) on the finest mesh. The four [111]-type rods gave the same tangent in the separate orientation check. The numerical cutoff discards window weights below \(10^{-14}\).

For \(W(t)=3j_1(t)/t\), the compensated gain tangent is

\[
 j(x)=\sum_{q>0}A_q[\cos(qx)-W(qR)].
\]

Its reference ball volume average vanishes. At the finest mesh the required uniform gain tangent is \(-0.00460997\), obtained with \(b=-0.0197000\) times the texture rotation. For a centered isotropic reference ball at fixed proper volume the mean material boundary displacement consequently vanishes at first order. Surface averaging, and linearizing the three-dimensional scalar curvature at the center, give

\[
 \frac{\dot A}{A}
 =-2\sum_q A_q[j_0(qR)-W(qR)]=2\sum_q A_q j_2(qR),
 \qquad
 \dot{\mathcal R}(0)=4\Delta j(0)=-4\sum_q q^2A_q.
\]

These equations use the smooth interpolation of the midpoint gains. For the moving-shell test the angular mean entering a radial displacement is \(\bar j(r)=\sum_q A_q[j_0(qr)-W(qR)]\). The top-level arrays in the [raw results](waveband.json) give \(q\) in inverse material units and \(A_q\) in gain per unit angle, before volume compensation.

## Size and mask checks

| \(L_x/a\) | Transverse momenta per axis | \(\dot A/A\) | \(a^2\dot{\mathcal R}(0)\) |
|---:|---:|---:|---:|
| 192 | 24 | 0.001742898 | −0.0001356345 |
| 384 | 24 | 0.001755429 | −0.0001338798 |
| 768 | 24 | 0.001755429 | −0.0001338798 |
| 1536 | 24 | 0.001755429 | −0.0001338798 |
| 192 | 48 | 0.001742678 | −0.0001356171 |
| 384 | 48 | 0.001755213 | −0.0001338632 |
| 768 | 48 | 0.001755213 | −0.0001338632 |
| 1536 | 48 | 0.001755213 | −0.0001338632 |
| 1536 | 96 | 0.001755179 | −0.0001338608 |

At the finest grid 41 positive wave numbers enter. Its largest weighted microscopic commutator component is \(2.8\times10^{-16}\). Doubling the final transverse resolution changes each geometric slope by less than two parts in \(10^5\).

The on-site sign flip of the initially empty flavor relates the two exact Slater projectors at opposite angles, including the uniform compensation. It factorizes across any material cut. The spectrum of every fixed regional covariance and the entropy of every fixed mask are therefore even in the angle. For a finite mask, eigenvalues reaching 0 or 1 can give terms of order \(\theta^2|\log\theta|\), still with zero first derivative. An independent finite calculation exponentiates the band and uniform terms on a \(12\times6^2\) momentum mesh with \(R=2a\). A 15-site mask returns 15.7668520967 nats at both angles \(\pm0.04\) and the two covariances coincide after the on-site sign flip. Restoring an on-site dressing preserves the complete regional spectra.

## Why both geometric slopes stay nonzero

The momentum sums for the reference covariance and for the gain Fourier density converge to their Brillouin-zone integrals. Their bounded integrands are smooth away from the isolated zero of the native Dirac band and the choice of zone coordinates.

For a positive \(q\), let \(D\) be the two-site block from one incident momentum before weighting and division by the total mode count. Include the phase that centers the edge at its midpoint. The two rows of site phase factors give \(\|D\|\le2\), and

\[
 \Re\operatorname{tr}D=2\cos(q/2)\operatorname{tr}(P_kP_{\bar k}),\qquad
 \operatorname{tr}(P_kP_{\bar k})=2(1-\hat d_x^2)
\]

for the normalized four-component Wilson symbol \(\hat d\). Of the two \(k_x\) preimages at fixed \(q\), one satisfies \(\cos k_x\le0\). On that branch the Wilson mass is at least \(1/2\), \(|d_x|\le1\), and \(\operatorname{tr}(P_kP_{\bar k})\ge0.4\). The other branch also has nonnegative overlap.

Write \(P_e\) for the reference two-site compression, \(T=\operatorname{tr}P_e=4\), \(\ell=(1-1/16)/8\) and \(\gamma=1/4\). The polarization \(z\) fixed by unit RMS gain obeys \(-0.05<z<0\), directly by evaluating the RMS at the two endpoints with \(0\le P_e\le1\). Apart from a positive \(q\)-independent factor, the unweighted cosine gain density is the branch and transverse average of

\[
 K=(1+\gamma\ell zT)\Re\operatorname{tr}D
      -\gamma\ell z\Re\operatorname{tr}(P_eD).
\]

Since \(|\operatorname{tr}(P_eD)|\le16\), the averaged \(K>0.25\) for \(0<q\le\pi/2\), and \(|K|<4.1\) throughout. The area integral has integrand proportional to \(w(q)Kj_2(qR)\). For \(t=qR\) between 1 and 2, \(w>0.77\) and \(j_2(t)>0.045\), the latter from the first two terms of its alternating series. The contribution from this interval alone exceeds 0.0086 in the common positive normalization with measure \(dt\). The kernel \(j_2(t)\) stays positive through \(t=5.5\). Indeed the derivative of \(t^3j_2(t)\) is \(t(\sin t-t\cos t)\), which changes sign at most once from positive to negative up to that endpoint, where \(t^3j_2(t)>7.5\). For \(t\ge5.5\), using \(|j_2|\le1\) and the larger Gaussian lobe to bound both terms, the absolute tail is at most

\[
 4.1(\pi R-5.5)\,2\exp[-2R^2\sin^2((5.5-\pi/2)/(2R))/0.8^2]<0.0035 .
\]

Thus \(\dot A/A>0\). For \(-\dot{\mathcal R}(0)\) the kernel is \(t^2\), positive on the same main interval. A negative contribution could only start at \(q>\pi/2\), where \(w<10^{-250}\). The central scalar curvature slope is strictly negative. These estimates refer to \(R=24a\) and the specified window.

## Physical scope

The texture varies normal to a plane and extends across its entire transverse area. In the infinite box the nonuniform variation decays away from the plane, since its longitudinal Fourier density is integrable. Fixed-volume compensation adds a constant gain offset. Reflection mixing requires a nonlocal preparation within degenerate flavor bands. This supplies a thermodynamic stationary rod-curvature tangent in a prepared empty-port sector. Selection of this texture by local relaxation, a bulk equilibrium phase, agreement with occupied matter clocks or propagation, and gravitational response all require separate evidence. Fixed proper volume here is a first-order condition.

Run the [Python implementation](waveband.py) in this directory to regenerate the [measurements and spectra](waveband.json).
