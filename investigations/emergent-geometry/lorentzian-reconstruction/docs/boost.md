# A half-line modular boost measured with positions and bond currents

For a half-filled free hopping chain the regional state fixes an exact one-particle modular operator. Two positive observables of that chain, each measurable using adjacent-mode interference and a distance to a marked endpoint, scale with the reciprocal weights $e^{\pm2\pi s}$. Their sum measures position. Their difference measures a position-weighted particle current. A clock interpretation of the latter can be tested with independently evolved counterpropagating markers. This construction also distinguishes an exact lattice identity for the two observables from the low-energy Lorentzian motion of ordinary positions. [Implementation](../code/halfline_boost.py) · [Measurements](../results/halfline_boost.json)

## Fixing the operator from the state

Use the infinite, uniform hopping Hamiltonian with site spacing $a$, hopping $-1/(2a)$ and $\hbar=1$. The maximum group speed is one in these units. The half-filled translation-invariant ground state has its right-half-line covariance

$$
C_{mn}=\frac{\sin[\pi(m-n)/2]}{\pi(m-n)},\quad C_{mm}=\frac12,\quad m,n\ge1 .
$$

The half-line starts between sites 0 and 1. Eisler diagonalizes the discrete half-line sine kernel. For the Jacobi operator $T_{m,m+1}=T_{m+1,m}=-m/2$ with zero diagonal, its generalized eigenfunction of eigenvalue $\lambda$ has covariance eigenvalue $(1+e^{2\pi\lambda})^{-1}$. Thus the one-particle modular Hamiltonian $h_{\rm mod}=\log[(1-C)/C]$ equals $2\pi T$. Commutation of $T$ and $C$ alone would leave the scalar function relating them undetermined. The stated eigenvalue correspondence fixes it. We use the Heisenberg convention $A(s)=e^{i2\pi sT}A e^{-i2\pi sT}$. The pure Gaussian state on the full chain and the physical half-chain access algebra are inputs. The result requires no flat-spacetime boost postulate. [Eisler, equations 28–31 and 44](https://arxiv.org/abs/2410.16433)

As a reverse numerical check, truncate $T$ after $L$ sites, calculate $(1+e^{2\pi T_L})^{-1}$, and compare its first eight occupied-site rows and columns to the known covariance. The maximum entry errors at $L=128,256,512,1024$ are 0.0024844, 0.0012419, 0.0006212, and 0.0003107. The object used in propagation is a truncated *half-line* generator. A physical interval with two entangling cuts has a different modular Hamiltonian.

## Two observables with exact reciprocal weights

Measure $X_{mm}=a(m-1/2)$ from the cut. Define $J=i[T,X]$, so $J_{m,m+1}=-iam/2$. It has a direct measurement below. In the commutator $i[T,J]$ the terms two sites apart cancel. The remaining diagonal is $a[m^2-(m-1)^2]/2=X_{mm}$, including $m=1$. These identities hold on finite-support vectors. The Jacobi coefficients grow only linearly, and those vectors are analytic for sufficiently small parameter for the generators, which allows integration on their common core and extension on the finite-moment domain. With $\eta=2\pi s$,

$$
X(s)=X\cosh\eta+J\sinh\eta,\qquad
J(s)=J\cosh\eta+X\sinh\eta,\qquad
(X\pm J)(s)=e^{\pm\eta}(X\pm J).
$$

The same one-parameter group acts on both readouts. Its two boost weights have the prescribed normalization from the covariance. At a finite right truncation the second commutator has an extra $-a L^2|L\rangle\langle L|/2$. This gives a sensitive diagnostic for a packet reaching the computational wall.

The quadratic form on the differences of *first moments* of these two readouts is $\Delta\langle X\rangle^2-\Delta\langle J\rangle^2$. Any invariant symmetric bilinear form in this real two-dimensional representation is proportional to this form, as follows by differentiating boost invariance at $\eta=0$. Its spacetime interpretation additionally requires a spatial/temporal identification. Both components of a readout must be measured in the same preparation convention when comparing events.

## Positive bond measurements and an endpoint price

Let $b_m^\pm=(|m\rangle\pm i|m+1\rangle)/\sqrt2$. On the one-particle space there is an exact positive decomposition

$$
X\pm J=\sum_{m\ge1}a m\,|b_m^\pm\rangle\langle b_m^\pm|.
$$

Choose one of the two disjoint bond matchings with equal probability. Use a phase shift and a balanced beam splitter to distinguish the two modes of each selected bond. Record the bond and the sign. Suppose it costs $\kappa\,a m$ in an independently specified homogeneous path service to reach station $m$ from its origin. Perform that service on the recorded sign and bond. Twice its expected cost, divided by $\kappa$, is exactly $\langle X\pm J\rangle$ for a single occupied marker. The factor of two compensates the independent matching probability. The distance-dependent weight must come from the declared, separately measured endpoint service or path-cost theorem. Multiplying an index by a chosen number on a plot would not establish its meaning as a price. These statistics are operational costs across an ensemble. They do not endow a fixed finite payload tensor with an unbounded spectral weight. Choosing only a position detector gives $\langle X\rangle$, which generally mixes both weights.

There is a preparation that uses the filled state itself. Swap a localized orbital $f$ with an external fermionic mode, once prepared filled and once empty. Use the same swap in both runs. The regional covariances after the two preparations differ by $|f\rangle\langle f|$: the complementary block is the same and both sets of cross correlations with $f$ have been erased by the swap. After regional modular transport their difference is $|e^{-i2\pi sT}f\rangle\langle e^{-i2\pi sT}f|$. The difference of occupation readouts in the measured bond mode gives the positive squared projection onto that transported marker. This follows from the number-conserving Gaussian evolution and two-point tomography. Subtract the two finite-aperture charge totals before taking a larger-aperture limit. This construction avoids assigning a finite total cost to an infinite background sea. Localized, finite-support approximants suffice for the prepared wave packets. Physical actuation of the modular unitary requires time-dependent inhomogeneous hopping controls, or an indirect reconstruction of its action from the state.

A 12-mode finite-aperture check built the joint 13-mode covariances with a physical ancilla, applied the actual swap matrix in each experiment, and transported both resulting backgrounds. Their covariance difference agreed with the independent single-marker expression to $6.7\times10^{-16}$ in Frobenius norm. The two *unrescaled* excess path costs were 6.23319932 and 3.29690951. Direct integration of the corresponding marker overlaps agreed within $2.7\times10^{-15}$. This check validates the readout protocol for a finite-aperture transport unitary; its purpose is independent of the infinite half-line generator identity.

## Direct test on independently displaced endpoints

Use the same $T$ and two independent pairs of Gaussian markers. Positive Fermi momentum $+\pi/2$ has packet centres 32 and 53 with width 3.5. Negative Fermi momentum $-\pi/2$ has centres 39 and 72 with width 4.5. Widths and centres are in fixed physical units. The detector assigns each site its measured affine position $a(m-1/2)$. Propagate all four preparations separately with $e^{-i2\pi sT}$ and take the difference of the centroids for each pair. No interval cross ratio or fitted rapidity enters. At $s=0.12$ the target dilation factors are 2.12544722 and 0.47048922.

| $a$ | Expanding separation ratio | Contracting separation ratio | Product | Balanced physical clock rate |
|---:|---:|---:|---:|---:|
| 1 | 2.11704649 | 0.47558138 | 1.00682789 | 0.98461662 |
| 1/2 | 2.12333899 | 0.47176521 | 1.00171746 | 0.99610897 |
| 1/4 | 2.12491966 | 0.47080840 | 1.00043002 | 0.99902439 |

These centroids alone exhibit a cutoff error. For smooth equal-width Gaussians away from the cut, the initial difference in weighted current equals the position separation times $\sin k_0\,e^{-a^2/(8w^2)}$, up to endpoint and sampling tails. Consequently the separation factor is $\cosh\eta+\sin k_0\,e^{-a^2/(8w^2)}\sinh\eta$. The unwanted admixture goes to zero with $a/w$ for $k_0=\pm\pi/2$. In contrast, the positive phase-resolved costs satisfy their exact transformation for arbitrary packets. At five modular times from $-0.12$ through $+0.12$ and all spacings, the worst absolute error of either $(X,J)$ prediction was $5.3\times10^{-13}$ in the box of physical side 256. The relative phase-service error normalized by initial position stayed below $2.9\times10^{-14}$. Both readouts were formed directly from the detector overlaps. The largest probability in the last eight cells was $7.7\times10^{-19}$. Shortening the box to 192 at $a=1/2$ increased the largest coordinate error to 0.00980 and the far-edge probability to 0.000137.

A negative control at lattice momentum 0.35 gives an ordinary-position scale of 1.58153 at $a=1/4$, far from either pure chiral dilation. Its packet-local velocity is $\sin(0.35)$. Its two positive phase-cost channels still have the exact weights. Thus the existence of the operator representation extends to states whose physical motion is nonrelativistic.

## Which component serves as a clock?

In the uniform *full-line* hopping hardware $V=i[H,X]$ has symbol $\sin k$, and the bulk continuation of $J$ equals $\{X,V\}/2$. Since $[H,V]=0$, $i[H,J]=V^2$. The derivation uses the native Hamiltonian with the hopping strength and time independently calibrated. For an equal mixture of two equal-width counterpropagating packets centred at $x_0$, initially $\langle J\rangle=0$, $\langle V\rangle=0$. The measured pair obeys

$$
\langle X(t)\rangle=x_0,\qquad
\langle J(t)\rangle=t\langle V^2\rangle,\qquad
\langle V^2\rangle\longrightarrow1
$$

as the packet bandwidth tends to zero at the two Fermi points. The last column above comes from uniform-chain evolution and direct current measurements for packets of physical width 4 centered at 58. The individual centroid speeds at the finest spacing are $\pm0.99951184$. The measured current-clock readings at physical times 0, 4, 9 and 15 agree with the independently evaluated $t\langle V^2\rangle$ to $2\times10^{-10}$. The packets stay inside the right wedge. A general packet has a state-dependent initial current and clock rate. The balanced preparation and its physical bandwidth are part of the clock calibration, and this is a clock made from two extended signals.

The separate chiral-shift architecture uses a native, exactly ballistic shift, with chirality and coarse lattice spacing supplied by its physical registers and schedule. At equal time its half-line sine covariance in each branch is related to the present one by the diagonal gauge phases $D_\pm(m)=e^{\mp i\pi m/2}$ in the relevant conventions. Hence its half-line modular generator on the two branches is a *single direct sum* of the conjugated copies, while its native clock is the number of shift steps. A slowly varying packet on a shift rail is the Fermi-momentum packet in the gauge used here. The hopping-clock numbers in the table are specific to the hopping experiment. The shift-based event and price tests in the package use their own physical evolution. [Package report](../README.md)
