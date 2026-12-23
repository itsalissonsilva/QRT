# A common frame from exchange through two coherent paths

Four shared material orbitals give six physical transmission amplitudes on an FCC lattice. Destructive interference makes each amplitude the difference of two orbital coherences. This determines how the six *directions* and six strengths change together. In the homogeneous protected band it produces a common first-order metric for all six strains. A released matter preparation generates a signed shear. The dynamical susceptibility of this medium fails the proposed six-stress relation when the source is its low-energy Dirac carrier stress.

## Native Hamiltonian and reference

Each site carries four families of quantum dimers. Each dimer has subsystems of dimension four and two. Write \(n_a=(+++,+--,-+-,--+)/\sqrt3\) for four unit orbital vectors, \(L=\sqrt{8/3}\), \(b_{ab}=(n_a-n_b)/L\) for the six unit FCC displacements, and

\[
|\psi_a\rangle=\sqrt{1-p}|0,0\rangle+\sqrt p\sum_{\mu=1}^3 n_{a\mu}|\mu,1\rangle,\qquad
H_a=\Delta(1-|\psi_a\rangle\langle\psi_a|).
\]

The four equivalent ligand orientations are native orbital geometry, fixed before a source is selected. A material tunnelling operator is \(X_\mu=|0,0\rangle\langle\mu,1|+\mathrm{h.c.}\). Its vector of expectations is \(x_a=s n_a\), \(s=2\sqrt{p(1-p)}\), in the reference. The accessible pure-pair entanglement per copy is \(H(p)\) nats for independent copies and local distillation of that bipartition. For every smooth pure dimer perturbation at \(0<p<1/2\),

\[
\delta Y_a=y'_s\,n_a^T\delta x_a,\qquad
y'_s=\frac{\sqrt{p(1-p)}}{1-2p}\log\frac{1-p}{p}.
\]

Indeed both gradients on the state tangent lie along the real, normalized vector \(-\sqrt p|00\rangle+\sqrt{1-p}|n_a,1\rangle\). Newly occupied eigenvalues of the reduced state are quadratic in amplitude and give zero first derivative. Four scalar entropy measurements cannot recover the transverse components of these four vectors. Coherent access to the pair operators supplies those components. The same \(\{|\psi_a\rangle\}\) can be installed in a lattice with different path couplers. Selection also uses the actual exchange algebra and its parity.

On each FCC link \(ab\) put two microscopic carrier paths. Only path \(a\) couples to \(X_a\cdot\Gamma\); only path \(b\) couples to \(X_b\cdot\Gamma\). Here the Hermitian \(\Gamma_\mu\) obey the Euclidean Clifford algebra on a four-state carrier. Choose the supported incoming and outgoing carrier ports to have even and odd path parity, with a fixed relative factor \(i\) for the directed hop. Then the compressed exchange from one terminal port to the other is proportional to

\[
i\; (1,-1)\begin{pmatrix}X_a\cdot\Gamma&0\\0&X_b\cdot\Gamma\end{pmatrix}
\binom{1}{1}/2=\tfrac i2(X_a-X_b)\cdot\Gamma.
\]

The reverse link is its Hermitian adjoint. An explicit stationary port realization assigns one carrier mode to each incident half-path and penalizes all local combinations orthogonal to a single normalized station mode by energy \(\Lambda\). The station mode has equal absolute overlap with all its incident half-paths and has the two indicated relative phases on each link end. A single cell then has one supported four-component carrier. This avoids assigning a carrier independent terminal states on each incident link. Each outgoing path at a site uses the *same* family operator that every outgoing arm labeled by that family uses there. For translation-invariant preparations the endpoint convention is immaterial. The spin modulation is a pair-assisted carrier hop with its Hermitian conjugate. Assigning different material dimers to every edge, recording the chosen path, or unbalancing the two port projections changes the physical device. A large finite penalty introduces virtual-hop corrections of order \(J^2/\Lambda\) in energy, for native hopping scale \(J\) and fixed coordination. All expressions below refer to the projected block, with its common station-overlap constant \(t>0\).

## Transformation and independent observables

In a homogeneous classical limit of the dimer means the effective Clifford vector is \(q_{ab}=t(x_a-x_b)\). The six differences close on all family triangles for arbitrary \(x_a\). This follows from the two paths sharing the same four material operators. The unique affine interpolant of the four vectors is \(x_a=\bar x+sFn_a\), with \(F=3\sum_a x_a n_a^T/(4s)\). It follows that

\[
q_b=tsL Fb,\qquad g_b=|q_b|,\qquad V=2\sum_bq_b b^T=vF,\qquad v=4tsL.
\]

The first expression is measured by the actual spin transfer, \(g_b\) by its singular value, and \(V\) by the derivative of the carrier pole at the chosen Dirac point. Neither pole information nor fitted source data enter the definition of \(g_b\). Single-link evolution with frozen, invertible \(q_b\) is locally equivalent to the reference hopping operator under carrier spin control and time rescaling. An operational entanglement-generation rate with additive charged link time and freely available local rotations is therefore \(B_*g_b\), with the *same* positive, once-calibrated \(B_*\) for every direction. The corresponding normalized nearest-edge cost is \(s t L/g_b\). For additive activation accounting and freely buffered intermediate stations, the sustainable path-price interpretation uses the cut converse and repeater achievability from [the preceding transport study](../../resource-acquisition/transport/contact.py). Near the uniform crystal a direct nearest-neighbour link is strictly cheaper than any two-link detour. No unrestricted full-Hilbert-space optimal tariff is inferred here.

Let \(E=\delta F\) and \(h\) denote the first-order covariant spatial metric in isotropic units. The price is read by squaring the six calibrated lengths \(b^TG_{\rm price}b=(stL/g_b)^2\), which determine a symmetric tensor. The dispersion is \(H(k)=2\sum_b\sin(k\cdot b)q_b\cdot\Gamma+m\Gamma_0\), giving \(G_{\rm pole}=(F^TF)^{-1}\) at low momentum. Independently differentiating yields

\[
h_{\rm price}=h_{\rm pole}=-(E+E^T),\qquad
\delta d_b=(I-bb^T)Eb .
\]

The rotation in \(E\) is a common internal frame choice. A massive clock with its own rest-gap calibration has phase advance \((\mathcal E-k\cdot \nabla_k\mathcal E)/m\) along its wave packet. Its infrared limit is \(\sqrt{1-\dot x^TG_{\rm pole}\dot x/v^2}\) in a frozen background. On the six independent strains generated below plus a pure shear, two massive bands gave a maximum absolute finite-wave-number difference in clock-minus-price slope \(8.4\times10^{-9}\) in the chosen units. This tests snapshots. Clocks transported over an evolving geometry also require an adiabatic window between source evolution, carrier frequencies and the lattice cutoff.

At finite amplitude, put \(D=F^TF>0\). Cauchy–Schwarz gives \(b^TD^{-1}b\geq 1/(b^TDb)\) for every unit \(b\), with equality exactly on eigenvectors. Equality on the six FCC directions requires \(D\) scalar, because those directions span space and their nonorthogonality graph is connected. A generic strain of amplitude \(0.01,0.02,0.04,0.08\) produces maximum squared-length discrepancies \(4.94\,10^{-5},1.96\,10^{-4},7.75\,10^{-4},3.02\,10^{-3}\). The common tangent metric thus has a definite finite-strain boundary, independently of lattice dispersion corrections.

## Autonomous carrier response in the dilute large-bank limit

Use \(K\) dimers per family per cell and let each path use the sample mean \(\widehat X_a=K^{-1}\sum_r X_{ar}\). Take \(N_c\) carrier copies with density ratio \(r=N_c/K\ll1\). The bare homogeneous negative-energy Dirac sea supplies the carrier reference. Its static force shifts the material reference by order \(r\). Tetrahedral symmetry permits a common radial shift. Subtract a reference with the same vacuum filling before calculating the change. At the first order in \(r\) the unperturbed material susceptibility and band suffice. At fixed finite time, bounded finite-volume Hamiltonians admit the corresponding first variation; replacing material means by their expectations suppresses their incoming fluctuations as \(K^{-1/2}\). The calculation is leading dilute response about the protected product reference. A microscopic dressed Lorentz-invariant many-body ground state, the infinite-time finite-bank limit and a nonperturbative stable phase are open.

Prepare particle-hole coherences at zero transferred spatial momentum on an energy shell of the native carrier, using a weak carrier-only pulse with matrix element \(v(k\cdot u)\Gamma(u)\); release the pulse. Take \(u=x,y,z,(x+y)/\sqrt2,(x+z)/\sqrt2,(y+z)/\sqrt2\). The isolated oscillating component at \(\omega=2\mathcal E\) is physically available in a narrow-shell wave packet. A retarded switching convention separates it from the material's homogeneous transient at \(\Delta\). The Dirac kinetic stress is calculated from the independently specified translation current \(v k_{(i}\Gamma_{j)}\). The material force is separately calculated by differentiating the *actual link generator* with respect to \(x_a\). For these pulses the shell-averaged kinetic tensor is symmetric. Using \(\sum_{b\ne a}(n_a-n_b)=4n_a\), the two calculations give

\[
f_a=\frac{3}{4s}T n_a,\quad
\delta x_a=r A_\omega[(1-p)(I-P_a)+(1-s^2)P_a] f_a,\quad
P_a=n_an_a^T,\quad A_\omega=\frac{2\Delta}{(\omega+i0)^2-\Delta^2}.
\]

The latter formula is the retarded spectral sum of the eight-state dimer; its covariance entries are \(\langle X_i X_j\rangle-x_ix_j=(1-p)\delta_{ij}+(p-s^2)n_{ai}n_{aj}\). Both results are checked from matrices by the solver. The force calculation uses the infrared derivative of the microscopic hopping, with relative corrections of order \(|k|^2\) at nonzero crystal momentum. Numerical records use one unit of pair-shell weight and report derivatives per unit \(r\). The thermodynamic density of modes and source envelopes enter the absolute response of a specified pulse. They multiply its measured stress and force consistently.

Decompose \(T\) into trace, diagonal traceless and off-diagonal parts relative to the crystal. Write \(C_\parallel=1-s^2\) and \(C_\perp=1-p\). The three eigenvalues of \(T\mapsto E\), divided by \(3rA_\omega/(4s^2)\), are

\[
\left(C_\parallel,\ C_\perp,\ (2C_\parallel+C_\perp)/3\right).
\]

This follows by interpolating the four calculated responses and using \(\tfrac34\sum_a(n_a^TTn_a)P_a=(\operatorname{tr}T)I/3+2T_{\rm off}/3\). At \(p=.20,\Delta=.35,m=.02,t=1\) all six stresses and all six price responses are accessible. Independently differencing the six prices, diagonalizing the carrier dispersion and measuring clock phases gives the following values.

| Carrier pair frequency | Rank of prepared stresses | Signed pure \(xz\) price slope | Largest relative price/pole tensor discrepancy |
|---:|---:|---:|---:|
| .08 | 6 | .00200474 | \(1.75\,10^{-10}\) |
| .12 | 6 | .00528591 | \(2.85\,10^{-10}\) |
| .18 | 6 | .01467557 | \(1.90\,10^{-9}\) |

The signed shear pulse combines the \((x+z)/\sqrt2\) preparation with minus one-half of each axial preparation and acts solely on the carriers. For the middle frequency the eigenvalues of \(E/r\) per carrier stress are \((-2.73185,-6.07077,-3.84482)\). The proposed rest-frame response would require opposite signs for the trace and traceless sectors and equal coefficients for both traceless sectors. This model fails both tests. No scalar normalization can remedy the signs, including a normalization derived from its material bank.

The finite-wavelength check solves \(\mathcal E(k)=\omega/2\) on each angular ray using the complete sine dispersion. It prepares the symmetrized carrier crystal-momentum flux \(k_{(i}\partial_{j)}H\), evaluates that flux by its independent translation matrix elements, and obtains the dimer force using the full \(\sin(k\cdot b)\) link derivative. All three shell tests retain rank six. The fractional discrepancies of the material forces from the continuum formula using the measured crystal flux are \(2.54\,10^{-6},4.32\,10^{-6},8.83\,10^{-6}\), respectively. At the middle frequency the three regulated frame responses are \((-2.73191,-6.07075,-3.84484)\). These numerics isolate lattice-dispersion errors within the projected dilute model.

## The available material bank and its domain

One material protocol counts each dimer family once per native tetrahedron, yielding \(Y=K\sum_a H(p_a)\) with \(H(p_a)\) the reduced entropy near the unperturbed pure state. Use the total area of the four independent, congruent faces in the isotropic reference, \(4A_0\). At the reference,

\[
\delta Y=\tfrac43 K y'_s s\,\operatorname{tr}E,\qquad
\delta A_{\rm total}=-\tfrac83 A_0\operatorname{tr}E .
\]

Consequently the closed material bank fixes \(-\delta Y/\delta A_{\rm total}=K y'_s s/(2A_0)\) on any trace-changing direction; both variations vanish on traceless strains. This is a differential vacuum calibration of a particular symmetric material assembly. It does not assign this bank to the exterior of a moving matter receiver. \(K\to\infty\) scales both its inventory and this normalization; per-copy comparisons must divide them both by \(K\). The independently derived previous renewable material construction retains its own protocol and normalization.

A sustainable Bell rate here applies to the same protected band, native charged interaction time, removable local orientation, repeatable local buffer operations and a stationary medium. The large-bank limit or a reversible supply of identical medium states allows repeated weak probes at a given background. An instantaneous generator inferred by repeated matched preparations of an oscillating medium is a frozen-background response. The unlimited-horizon Bell rate of a finite dynamical medium across many source periods has not been computed. Finite extractable stocks cannot be counted as sustainable generation.

The signed stress test refers to the Dirac carriers at leading order around their matched material background. In an inventory including all mechanical degrees of freedom, induced material and interaction stresses can be of the same extensive order as the carrier excitation. No full-system Lorentz Ward identity or null receiver modular identity has been derived for this material. A spatially homogeneous timelike test does not establish static inverse-square propagation, general curved optics or the relational equation. The constructive result is the shared response of the transmission amplitudes and a genuine matter-induced shear in the controlled limit. Selecting the required *retarded stress susceptibility* and identifying the yield of the physical null receiver remain separate problems.

Run `python investigations/statistical-mechanics/coherent-composition/interferometry/parity.py` from the workspace root to reproduce [the numerical record](parity.json). The implementation uses NumPy and SciPy and reads no fitted parameters or data from another model.
