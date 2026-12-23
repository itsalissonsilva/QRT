# Modular transport of a three-dimensional Wilson–Dirac vacuum

The flat, homogeneous tetrahedral Wilson–Dirac model admits a three-dimensional continuum wedge result. For each fixed smooth spinor preparation in a spatial half-space, the modular unitary of an exhausting sequence of finite lattice regions converges on that preparation. Its limit is the spinorial Lorentz boost preserving the corresponding Dirac wedge. The result concerns strong convergence on fixed probes at finite modular time. A direct calculation for one nonzero transverse-momentum channel is given below. [Lattice implementation](../code/dirac_wedge.py) · [Numerical output](../results/dirac_wedge.json)

## Lattice and continuum vacuum

Take the homogeneous clamped negative-energy sea on one connected BCC lattice, with four directed tetrahedral vectors $d_j=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. Set the infrared speed to one and retain the archived $r_W=1/2$. With a fixed spinor basis convention, the Bloch Hamiltonian is

$$
h_a(p)=\sum_i \alpha_i v_i(p)+\beta w(p),\quad
v(p)=\frac{1}{4a}\sum_j d_j\sin(a d_j\cdot p),\quad
w(p)=\frac{r_W}{4a}\sum_j[1-\cos(a d_j\cdot p)] .
$$

The common positive energy rescaling fixes clock units. Conjugating by $\beta$ flips the sign of all three $\alpha_i$ and leaves the Wilson mass unchanged, relating the common alternative hopping-sign conventions. The positive and negative energies are $\pm e_a=\pm\sqrt{|v|^2+w^2}$ by the Clifford relations. For fixed physical momentum, $v=p+O(a^2|p|^3)$ and $w=r_Wa|p|^2/2+O(a^3|p|^4)$, since $\sum d_jd_j^T=4I$. Vanishing Wilson mass requires all four bond phases to be reciprocal periods; these are the same Bloch point on this Bravais lattice. The gapless point has zero measure. The occupied projector $P_a=(I-h_a/e_a)/2$ converges for almost every fixed $p$ to $P=(I-\boldsymbol\alpha\cdot p/|p|)/2$. These are projectors of norm one. The CAR time evolution also converges mode by mode to that of the massless free Dirac field. [Earlier flat-band specification](three_dimensions.md) · [Native hopping matrices](../../../microscopic-models/relational-qca/code/verify_bottom_up_qrt.py)

**Common Hilbert space.** Embed each site's spinor isometrically as a normalized constant function on its fundamental cell. Denote the embedding by $I_a$. The cell projections converge strongly to the identity. One way to verify strong convergence of $I_aP_aI_a^*$ is to use a second isometry from lattice Fourier space onto functions band-limited to its Brillouin zone. For a continuum function with Fourier transform of compact support, that support eventually lies inside the zone. Its lattice cell averages in Fourier coordinates are its physical Fourier amplitudes multiplied by the normalized Fourier transform of the cell, which tends uniformly to one there. Conversely the cell reconstruction of a band-limited function converges to the original in $L^2$ (the cell factor tends to one on the original zone and the isometry bounds the residual alias norm). Bounded convergence of the projector multipliers then proves convergence on band-limited functions. They are dense, and the operators are contractions, proving strong convergence on the whole Hilbert space. The identical argument for the evolution multipliers gives the continuum Cauchy dynamics. This proof does not give operator-norm convergence over the entire Brillouin zone.

## Faithful cuts and the modular phase

Fix a unit normal $n$ and let $Q$ multiply by the spatial half-space indicator $\mathbf1_{n\cdot x>0}$. On the lattice use the sites in that half-space within a radius $R(a)\to\infty$ in physical units. Their cell-projected access masks converge strongly to $Q$, since the boundary plane has measure zero. Products of these uniformly bounded strongly convergent operators also converge strongly. In particular the cut covariances converge to $C=QPQ$ on $Q\mathcal H$. On a common ambient Hilbert space pad the complement of each represented regional subspace with occupation $1/2$. These padded covariances are positive contractions and converge strongly to $QPQ+(I-Q)/2$.

The finite cut of the pure sea is faithful. A zero or unit eigenvalue would give a nonzero finitely supported spinor lying entirely in one global energy band. Its Fourier components would be Laurent polynomials. On the real torus they obey $(h_a F)_j^2=e_a^2 F_j^2$ for every component. Fix small transverse momentum with $ak_y=b\ne0$, $k_z=0$ and complexify $q=ak_x$. Near $q=b z$ the analytic expression $a^2e_a^2(bz,b,0)/b^2$ equals $z^2+1+O(b^2)$ analytically on bounded $z$ sets. The two simple complex zeros near $z=\pm i$ persist, including on an open set of nearby real transverse momenta. The identity also holds as a Laurent-polynomial identity in $e^{iq}$. The left is a square, whereas multiplying $F_j^2$ by a function with a simple zero produces an odd zero unless $F_j$ vanishes identically in $q$. Vanishing on the open transverse set forces the original trigonometric polynomial to vanish identically. This proof works for every finite site subset, independent of plane orientation.

The continuum cut has no eigenvectors at occupation 0 or 1 either. For example $\langle f,Cf\rangle=0$ with $Qf=f$ implies $P f=0$, and $\langle f,(1-C)f\rangle=0$ implies $P f=f$. For a fixed transverse momentum $p_\perp$, Fourier transforming a half-space-supported spinor in its normal coordinate gives a vector Hardy function $F(z)$ on the lower half-plane for the $e^{-ipx}$ convention. Either band condition implies the boundary identity

$$
[(\alpha_n z+\boldsymbol\alpha_\perp\cdot p_\perp)F(z)]_j^2
=(z^2+|p_\perp|^2)F_j(z)^2 .
$$

Divide by $(z-i)^2$. Both sides are Hardy $H^1$ functions because $F\in H^2$ and the rational linear multipliers are bounded in the lower half-plane. Equality propagates inside by boundary uniqueness. For $p_\perp\ne0$ the root at $z=-i|p_\perp|$ has odd multiplicity on the right and even multiplicity on the left unless $F_j$ is identically zero. This holds for each component and almost every transverse momentum. The exceptional transverse slice has zero measure in the three-dimensional Hilbert space. The spectrum may still accumulate at 0 and 1.

For modular time $s$, the particle-amplitude convention uses the bounded phase

$$
f_s(\lambda)=\exp[-is\log((1-\lambda)/\lambda)],\qquad 0<\lambda<1.
$$

For interior spectral values it is continuous and has unit modulus. On $[\delta,1-\delta]$ use a continuous extension to $[0,1]$. Polynomial approximation and strong convergence of the covariances give strong convergence of the extended function. On a fixed probe the omitted endpoint contribution is bounded by twice the square root of its spectral weight there. One may choose the cutoff boundaries at continuity points of its limiting spectral measure. Strong convergence of the positive contractions gives convergence of these weights and the absence of endpoint atoms sends them to zero as $\delta\downarrow0$. Hence the true modular phases of the finite faithful cut converge strongly to $f_s(C)$ on fixed regional spinors. The same reasoning is uniform on compact $s$ intervals by uniform continuity on the retained spectral interval. No convergence of the unbounded logarithm in operator norm is claimed.

For a gauge-invariant quasifree CAR state this is the one-particle phase entering modular transport of regional generators. Strong spinor convergence implies norm convergence for bounded polynomials in fixed smeared CAR generators after the specified identification. The quasi-free CAR modular formula follows from the finite-mode occupation factors and extends by spectral approximation. In the continuum, finite propagation and the Cauchy data for the free Dirac equation identify the chosen half-space at time zero with its causal completion, a wedge. The vacuum free Dirac field obeys the Bisognano–Wichmann theorem, including fermionic grading. Thus the limiting modular action on local fields is the corresponding boost of rapidity $2\pi s$ up to the Heisenberg orientation. Applying the argument to different normals gives the boosts of a **single continuum Dirac representation**, with the associated spin rotations. No geometric modular action at strictly finite cutoff was used. This step imports the established continuum theorem after identifying the limiting field, vacuum and localization. [Bisognano and Wichmann, general fields](https://doi.org/10.1063/1.522898)

## Direct axial modular-phase test

Use the actual negative-energy band, set $k_y=0.23$, $k_z=0$ in inverse physical length units, and integrate the complete normal Bloch zone $q=ak_x\in[-\pi,\pi)$. With $b=ak_y$, a two-component invariant block of the four-spinor symbol has coefficients

$$
 a h(q)=\sin q\cos b\,\sigma_z+\cos q\sin b\,\sigma_x+
 r_W(1-\cos q\cos b)\,\sigma_y .
$$

The other block amounts to the other Clifford orientation. The experiment uses the displayed block. The BCC planes advance in steps of $a$, with alternating transverse offsets absorbed by the plane-wave basis. An inverse Fourier transform of the full $2\times2$ occupied projector gives every correlation matrix element in the axial lattice slice. Compress to $0<x<40$ using cell centres $x=(j+1/2)a$, diagonalize the compressed covariance and apply its phase at $s=0.07$. Only the numerical logarithm near exact machine zero or one is clipped. Neither the generator's matrix elements nor a boost rate are fitted. The finite slice also has a remote entangling boundary, whose effect is checked by changing its width.

The continuum test spinor is specified in $u=\ln x$ with the norm-preserving rescaling $g=\sqrt{x}f(x)$. It has a Gaussian envelope centred at $\ln 3$ of width 0.42, with components $e^{0.4iu}$ and $(0.2+0.35i)e^{-0.6iu}$. The independently evolved continuum reference uses the Hermitian one-particle boost generator divided by $2\pi$,

$$
B=\tfrac12\{x,-i\sigma_z\partial_x+k_y\sigma_x\}
\quad\longleftrightarrow\quad
-i\sigma_z\partial_u + e^u k_y\sigma_x .
$$

The anticommutator supplies the spinor half-density term before the change of variable. The nonzero transverse momentum couples both chiralities. A split-step Fourier evolution treats the derivative as two opposite shifts on the logarithmic grid and the physical coupling as a local spin rotation. The comparison is the absolute $L^2$ difference of two complex spinors with unit-normalized input. It retains phase information. Only this axial orientation and this one transverse channel were evolved numerically. Arbitrary orientations enter the strong-limit argument above. [Numerical output, including cutoffs, apertures and full symbol checks](../results/dirac_wedge.json)

| Physical spacing $a$ | Difference from continuum spinor at occupation cutoff $10^{-12}$ | Size of actual lattice motion | Largest full-band-projector error on six fixed three-momenta |
|---:|---:|---:|---:|
| 1 | 0.1205861 | 0.6038712 | 0.1239091 |
| 1/2 | 0.0582495 | 0.6218904 | 0.0556905 |
| 1/4 | 0.0265398 | 0.6265442 | 0.0271193 |
| 1/8 | 0.0132148 | 0.6273777 | 0.0134706 |
| 1/16 | 0.0073487 | 0.6273556 | 0.0067243 |

At $a=1/16$ the continuum comparison itself moves the seed by 0.6271077 in $L^2$. Tightening the occupation cutoff to $10^{-14}$ gives an error of 0.0064245. Widening it to $10^{-9}$ gives 0.0219261. The clipped seed weights are tabulated for each cutoff. At $a=1/8$ and cutoff $10^{-12}$, aperture widths 20, 40, 60 and 80 give errors 0.0290995, 0.0132148, 0.0131970 and 0.0131969. Changing the normal momentum quadrature from 32,768 to 8,192 nodes changes the error at $a=1/4$ by $2.4\times10^{-8}$. Halving both the continuum time step and logarithmic grid spacing changes the continuum spinor in relative $L^2$ by $3.03\times10^{-7}$. The precision study is relevant because the logarithm is ill-conditioned near 0 and 1. The measured nonzero spinor motion and the direct complex phase comparisons support the analytic scaling result with these finite-resolution limitations.
