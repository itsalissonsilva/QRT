# WP6D — Modular and alternative spacetime reconstruction

28 November 2026. **Outcome:** no independently selected WP6 algebra family yields a proper common-standard modular inclusion. A separate local quantum walk has a controlled $1+1$ Dirac causal continuum, including evolution, vacuum-correlation and held-out boost checks. Its spatial interfaces and shifts remain inputs. This is a useful nonmodular reconstruction result, not background-independent emergence.

Labels follow WP6A. New numerical work: [dirac_continuum.py](../06-information-flow/dirac_continuum.py) and [data](../06-information-flow/results/dirac_continuum.json). WP4–WP5 affine-generator fits and scalar heat traces are not repeated.

## D1. Common standardness is the first gate

| Candidate | What is actually available | Gate outcome |
|---|---|---|
| WP5 collective-noise algebra | Protected quantum factor, records, faithful state | Proper algebra not cyclic in ambient GNS; expectation obstruction applies |
| Collision output windows | Exact nested/overlapping algebras, faithful correlated state | No preserving expectation, but cyclic ranks $4,16,64<256$ |
| One-sided product-state shift | Proper infinite endomorphism and invariant state | Tail orbit excludes past excitations |
| CCR flow in vacuum Fock representation | Continuous proper endomorphisms | Product vacuum is not cyclic for the future range or separating for the full type-I algebra |
| Rotated recovery composition | Reference state preserved, controlled state-family recovery | Not a projection, and no selected local net |
| Relativistic free-field calibration | Common local/wedge standardness | Holds under supplied QFT assumptions; geometry already encoded |

These failures are structural, not inaccurate numerical modular matrices. For finite faithful $M_d$, $\Omega=\sqrt\rho$ gives a standard representation on a $d^2$-dimensional Hilbert space. Proper subalgebras have smaller cyclic spans. Their intrinsic modular logarithms are not operators on a common standard space and are never subtracted or padded here.

The expectation obstruction still applies in infinite dimension whenever its hypotheses survive. Proper ranges, irreversibility and recovery do not imply modular half-sidedness.

## D2. Analytical free-field calibration and its input audit

For a sharply controlled **modular calibration**, retain a standard positive-energy massive free scalar field in $1+1$ dimensions. This is an analytical source/theorem calibration, not another heat-kernel calculation or numerical fit.

**[T]** [Brunetti–Guido–Longo, Propositions 2.1–2.4 and Theorem 3.4](https://arxiv.org/pdf/math-ph/0203021) constructs standard real wedge subspaces from an input Poincaré representation and wedge boosts/reflections. Positive energy gives wedge isotony. The Bisognano–Wichmann identification is an input to that construction, not a consequence of our collision model.

Explicitly, on the one-particle space take the closed antilinear involution
$s_W=j_W\delta_W^{1/2}$ and its fixed real space $K(W)$. If $f$ lies in its domain,
$$
f=\frac{f+s_Wf}{2}
+i\frac{f-s_Wf}{2i}.
$$
Both real components are fixed by $s_W$; density of its domain gives dense $K(W)+iK(W)$, and $K(W)\cap iK(W)=0$. **[P]** This verifies the standard-subspace criterion without finite eigenvalue clipping. The Weyl/Fock functor gives a cyclic separating vacuum for the corresponding wedge algebra. Local bounded-region standardness and split independence use the additional free-field/QFT hypotheses audited in WP6C.

For the right wedge $W=\{x^+>0,x^-<0\}$, choose a positive null displacement with $x^+$ component $a>0$. Put
$M=\mathcal A(W)$ and $N_a=\mathcal A(W+a e_+)$.
With the convention
$\sigma_t^M=\operatorname{Ad}U(\Lambda(-2\pi t))$,
$$
\sigma_t^M(N_a)=N_{e^{-2\pi t}a}\subset N_a,\qquad t\le0.
$$
The inclusion and its orientation follow from **supplied wedge geometry and covariance**. The vacuum is common cyclic/separating; translations have positive null generators, nonzero and unbounded in this free field. WP6A forbids a preserving expectation onto this proper inclusion.

This calibrates the distinction: a relativistic vacuum inclusion is mathematically viable, while the equilibrium-projection selection route cannot produce it under those same hypotheses. We do not infer relative-commutant cyclicity, a conformal net, or higher-dimensional intersections merely from one common-standard pair.

### Independent reconstruction attempt in the same scalar theory

**[A/P: negative test].** Remove the wedge labels and support restrictions, retaining the scalar field's one-particle positive-energy generator $H_1$ and vacuum Fock representation. As a coordinate-free operational resource prescription, allow Weyl controls $W(f)$ for every $f$ in the complex spectral subspace $V_\Lambda=1_{[m,\Lambda]}(H_1)\mathcal H_1$, for finite $\Lambda>m$. This supplies spectral control and an energy reference frame, but no local-region labels. It is deliberately generous: a cutoff on one-particle modes does not bound the total energy of all products of these controls.

The CCR Fock factorization and irreducibility on a complex subspace give
$$
\mathcal B_\Lambda=\{W(f):f\in V_\Lambda\}''
=B(\Gamma_s(V_\Lambda))\otimes I_{\Gamma_s(V_\Lambda^\perp)}.
$$
The vacuum factorizes across these factors. The orbit $\mathcal B_\Lambda\Omega$ is confined to $\Gamma_s(V_\Lambda)\otimes\Omega_\perp$ and misses all complementary-mode excitations. Also a nonzero projection in the first factor orthogonal to its vacuum annihilates $\Omega$. Hence the selected algebra is neither vacuum cyclic in the ambient space nor vacuum separating. It does not recover a wedge algebra or a common-standard inclusion.

This is an independent failed reconstruction criterion in the calibration theory, not an impossibility result for every operational selector. Increasing $\Lambda$ exhausts the one-particle space but approaches the global type-I algebra, whose vacuum is still not separating. Energy accessibility alone is insufficient. The field's dispersion, mode controls and energy generator remain inputs. Restoring wedge-supported real subspaces would restore geometric information rather than derive it.

The separate numerical reconstruction experiment below uses a **Dirac quantum walk**. It tests causal adjacency from operational ports and does not claim that the scalar calibration and the Dirac walk are one microscopic theory. Successful label-free selection of the scalar wedge family remains unachieved.

## D3. Nonmodular model: a causal quantum walk

**[A]** On $\ell^2(a\mathbb Z)\otimes\mathbb C^2$, supply two components shifted in opposite directions by one cell per time step $a$, followed by an onsite rotation. In momentum space,
$$
U_a(k)=e^{-imaX}e^{-ikaZ},\qquad m>0.
$$
The microscopic evolution is unitary, homogeneous and of finite range. Cells, adjacency, the two components, the ordering of operations and the conversion of steps to physical units are supplied. No boost symmetry is imposed at finite $a$.

Expanding the product independently gives the limiting generator
$$
h(k)=mX+kZ,\qquad
i\partial_t\psi=(-iZ\partial_x+mX)\psi.
$$
**[P]** The Clifford matrices $\gamma^0=X,\gamma^1=-iY$ satisfy
$\{\gamma^\mu,\gamma^\nu\}=2\operatorname{diag}(1,-1)^{\mu\nu}$.
The limit is the massive Dirac equation, not merely a wave with finite speed.

[Arrighi–Forets–Nesme, §§III–VI](https://arxiv.org/pdf/1307.3524) proves related quantum-walk convergence with explicit Sobolev control. The simpler band-limited estimate used here is proved next; we do not claim novelty for this established route.

## D4. A declared representation, domain and error bound

Use the common continuum momentum Hilbert space $L^2(\mathbb R,dk)\otimes\mathbb C^2$. Embed the lattice Fourier space as its Brillouin-zone subspace $|k|<\pi/a$. A fixed compact momentum band $|k|\le K$ lies in every sufficiently fine regulator. Take $t=na$, with integer $n$.

The unitary product estimate gives
$$
\|e^{-ia(mX+kZ)}-e^{-imaX}e^{-ikaZ}\|
\le \frac{a^2}{2}\|[mX,kZ]\|
=a^2|mk|.
$$
**[P]** It follows by a double Duhamel integral; conjugating by the intermediate unitaries does not change the norm. Telescoping $n$ steps yields
$$
\boxed{\|(U_a^n-e^{-ith})1_{|k|\le K}\|\le t\,a\,|m|K.}
$$
This is operator-norm convergence on each fixed band, hence strong convergence on the full one-particle space by density and unitarity. It is not uniform over the growing ultraviolet cutoff. One can extend the embedded evolution by the identity outside the Brillouin zone for the strong-convergence statement; the tail of any fixed $L^2$ vector then vanishes.

The lattice generator on the principal low-energy branch is $h_a=(i/a)\log U_a$. At fixed $m,K$, its branch is unambiguous for sufficiently small $a$; its norm over the full Brillouin zone grows as $1/a$. The continuum Hamiltonian is unbounded. Floquet quasienergy folding and possible high-momentum sectors are not erased by a low-energy fit.

For an infinite lattice there is no spatial-box boundary. The finite causal-support control uses 101 cells and only 18 steps from the centre, so no wraparound can enter it. Finite-grid boundary behavior is not confused with the analytic infinite-lattice limit.

## D5. Held-out covariance, dispersion and vacuum tests

The exact dispersion satisfies
$$
\cos(aE_a(k))=\cos(am)\cos(ak).
$$
At fixed momentum,
$$
E_a(k)^2=m^2+k^2-\frac{a^2m^2k^2}{3}+O(a^4).
$$
This follows by comparing the fourth-order cosine terms. The mass-shell error is second order although the full generator has a first-order $Y$ component from operator splitting.

For $m=0.7,t=2,K=2$:

| $a$ | Evolution error | Vacuum projector error | Held-out spinor boost error | Mass-shell error |
|---:|---:|---:|---:|---:|
| .2 | .119145 | .0668180 | .226307 | .0264495 |
| .1 | .0589709 | .0331277 | .107130 | .00655294 |
| .05 | .0294108 | .0165291 | .0526120 | .00163456 |
| .025 | .0146961 | .00826020 | .0261323 | .000408410 |

**[N]** All evolution errors satisfy the independent bound in D4. Held-out momenta are $-1.7,-0.8,.35,1.4$ and rapidities $.2,.6$; they are not fitted model parameters.

Specifically,
$$
E'=E\cosh\eta-k\sinh\eta,\quad
k'=k\cosh\eta-E\sinh\eta,\quad S_\eta=e^{-\eta Z/2}.
$$
The tested operator is $D_a(E,k)=X(EI-h_a(k))$, comparing
$S_\eta D_a(E,k)S_\eta^{-1}$ with $D_a(E',k')$.
Its continuum equality follows algebraically from the Clifford matrices. Finite defects tend to zero with $a$. The independent boosted-dispersion residual
$2|\cos(aE')-\cos(am)\cos(ak')|/a^2$
falls from $.0456696$ to $.000740596$ across the same sequence. These are tests of a **derived continuum equation**, not the insertion of known Poincaré generators into an unrelated matrix algebra.

Let
$$
P_{-,a}(k)=\frac12(I-h_a(k)/E_a(k)),\qquad
P_-(k)=\frac12(I-h(k)/\sqrt{k^2+m^2}).
$$
The positive mass gap makes the projector convergence uniform on each fixed band. Extend $P_{-,a}$ by zero outside the Brillouin zone. Dominated convergence gives strong convergence of these bounded covariances on fixed $L^2$ test functions. **[P]** Quasifree CAR states with these covariances therefore converge on every finite polynomial of fixed smeared fields, by Wick's determinant formula. The limiting filled negative-energy covariance is the free Dirac vacuum after the usual particle/hole interpretation.

This is a specified vacuum choice and a correlation convergence theorem. It is not norm convergence of ultraviolet entanglement, convergence of modular generators, nuclearity uniform in $a$, or a selected HSMI.

## D6. Causality and the universality negative control

Each discrete step moves support by at most one cell; induction gives exact support within $|x-x_0|\le t$. The direct finite calculation has zero probability outside the allowed cone and total probability $0.9999999999999996$.

For the continuum equation,
$$
\partial_t(\psi^\dagger\psi)+
\partial_x(\psi^\dagger Z\psi)=0,\qquad
|\psi^\dagger Z\psi|\le\psi^\dagger\psi.
$$
**[P]** Integrating the conservation law outside a unit-speed moving boundary proves finite propagation. CAR anticommutators are determined by this propagator; even local field observables commute at spacelike separation. The Clifford form supplies Lorentz covariance in addition to this causal support. These statements concern the full continuum field, not a sharp band projection, which alone destroys exact compact localization.

A second species shifted two cells per step has limiting $h_2=mX+2kZ$. Its own causal speed is two. Applying the first species' boost to its mass shell gives a residual tending to $3.456$, rather than zero. **[N]** Values at $a=.1,.05,.025$ are $3.44697,3.45369,3.45537$.

Thus unitarity, finite propagation and a continuum limit do **not** force a common Lorentzian metric. A symmetry or universality mechanism tying species' velocities together is missing. Rescaling time separately for each species is not a common physical clock.

## D7. Independent removal-of-labels test

On an eleven-cell regulator, retain operational port projectors but erase their ordered labels, randomly permute them, and globally conjugate the unitary and projectors. Infer one-step influence from
$$
w_{ij}=\tfrac12\operatorname{Tr}(P_iUP_jU^*).
$$
This is a transition probability for an input maximally mixed in port $j$, followed by measurement of port $i$. The threshold $10^{-8}$ only separates exact support zeros from floating-point noise.

**[N]** Each port has two neighbours; conjugation changes the weights by less than $9.5\times10^{-16}$. A Haar-unitary control has all eleven possible destinations. This reconstructs the supplied adjacency from intervention data without using a geometric fit.

The port subspaces themselves encode spatial interfaces; they are not selected by the global matrix alone. The one-particle calculation is an influence diagnostic, not a proof that finite port algebras are type-III continuum regions. Removing both labels and the intervention family leaves no unique physical spatial interpretation in this experiment. The scalar wedge-family reconstruction, which would require more than this adjacency test, remains unachieved.

## D8. Modular directions and decision gate

For an actual common-standard half-sided inclusion, the inherited Araki–Zsidó theorem constructs the positive closure
$(\log\Delta_N-\log\Delta_M)/(2\pi)$.
Bounded nonzero generators cannot obey exact dilation covariance, by unitary invariance of norm. WP6's finite outputs supply neither the common domains nor this half-sided inclusion.

Accordingly no new multi-inclusion/Poincaré fit is attempted. Relative-commutant standardness, commuting translations and the exact intersection/conjugation relations remain independent prerequisites. Kähler–Wiesbrock's inaccessible detailed four-dimensional hypothesis check is retained as an open source issue, without spending the package on it.

**M4 assessment:** a controlled **conditional nonmodular causal continuum** is obtained from an explicitly local quantum walk. A continuum selected from structure-free relational dynamics is not obtained; no new selected modular inclusion is obtained. The nonmodular route is sufficiently concrete to retain, but its microscopic locality and common-velocity assumptions must become the next independent research targets.
