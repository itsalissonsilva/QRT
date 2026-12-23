# What can change the original BCC optical screen?

The curved BCC null-bundle experiment uses a sharp pattern of relative endpoint registers. The matter update reads that pattern. A matter source can alter a filled Dirac sea substantially while leaving the complete subsequent retarded transport of neighboring carriers unchanged. The bounded-below rotor variant has a different answer at finite inertia. Its heavy-rotor **ground states** also admit a useful sharp restriction, derived below.

## Exact result for the Bell-offset clock

Let \(r=(q_e,s_e)_{e}\) be the joint phase and amplitude differences on the native bonds and \(\Pi_r\) its spectral projection. In one tick the physical law applies a Wilson evolution \(V_r\) and shifts every phase by one. For any state, including one with matter–register correlations,
\[
 U^\dagger(\Pi_r\otimes I)U=\Pi_{r-\mathbf 1}\otimes I .
\]
The shift acts on \(q\) alone. Every trace-preserving operation on matter fixes all these projectors in the Heisenberg picture. Thus interleaving matter controls, including local reversible pulses, cannot change the sequence of weights on the branch labels. For a sharp initial branch the statement holds even after conditioning on a nonzero-probability outcome on matter. In a mixture, postselection can update the inferred branch probability. Holding a matter drive on during a probe flight also changes the matter Hamiltonian. The comparison here releases the drive before sending the same probes. [Original clock and preparation](../../../emergent-geometry/common-state-sector/docs/controller.md)

Within a sharp history the remaining Hamiltonian is quadratic. Let \(W_r(t,0)\) be its one-particle propagator, including every intervening tick. The canonical anticommutation relations give an operator identity on the matter Fock space,
\[
 \{c_i(t),c_j^\dagger(0)\}= [W_r(t,0)]_{ij} I .
\]
Given any initial matter covariance \(P_{ij}=\langle c_j^\dagger c_i\rangle\), the addition and removal amplitudes are \(W_r(1-P)\) and \(W_rP\). Adding the complex amplitudes recovers \(W_r\) on every test input. One must retain their relative phase. A particle-counting detector that samples only addition, or adds the two intensities incoherently, can read a matter-dependent change due to occupied modes. This is a physical distinction even for free matter. A retarded measurement can in principle be made by coherent particle and hole response tomography. The calculations implement its two amplitudes separately.

It follows that all arrival distributions inferred from this retarded kernel for fixed input beams are identical on the same branch. The local port tariff also reads the same four coefficients at each station. Consequently both columns of the measured optical Jacobi map, their transverse Gram, the determinant and the receiver clock history are unchanged by the matter preparation. This is exact for the discretized propagator and its fixed probe definition. Identifying its long-wavelength, narrow-beam limit with a Lorentzian Jacobi map uses the original geometric-optics assumptions. The proof applies on curved or flat sharp histories and requires no area coefficient. For branch mixtures the retarded **amplitude** averaged over the branches is fixed by their populations. A mixture of such transports need not define any single Lorentzian geometry.

**Energy qualification.** The full sharp BCC update is Floquet. It supplies no bounded-below conserved continuous laboratory Hamiltonian with a unique ground state for the synchronized Bell clock. In fact, within a sharp difference eigenspace the propagation Hamiltonian acts identically on many different endpoint states. A unique matter ground state of a biased *frozen* Wilson Hamiltonian is certified by its matter record and original frozen energy on that branch. This does not select the Bell preparation from arbitrary global register states. Even a self-adjoint logarithm of the Floquet unitary would require choosing a branch of quasienergy and supplying a physical energy measurement. The mathematical pure-vacuum certificate cannot silently be applied to the moving clock as a whole.

## Optical checks on occupied matter

We used the same BCC Wilson ports and midpoint gains as the original beam test. In a transverse strip at fixed axial momentum, the native initial propagation step \(h\) defines its filled negative-energy block. A local internal rotation \(D=\exp(i\alpha f(x)\beta)\), with \(f\) of compact support, gives a second occupied projector \(DPD^\dagger\). Equivalently this is the ground projector of \(h-B=D hD^\dagger\); the matter-only source \(B\) has support on the driven sites and their incident edges. These are preparations at the frozen Wilson step. This source tests blocking and wavefront transport and was chosen without measuring entropy.

At 256 transverse sites the normalized change of the addition amplitude was 0.554205. The original and altered matter preparations nevertheless gave price-weighted transverse separation ratios 0.994115218505847 and 0.994115218505851 through four clock ticks. Bare Wilson propagation gave 0.994115218505847. The maximum per-amplitude residual in the recorded history was below \(3\times10^{-15}\). This coarse first calculation tests the exact algebra of occupied matter. Its packet width and band dispersion leave a substantial geometrical-optics error.

In separate higher-resolution controls the actual beam separation changes when the prepared **clock texture** changes. At 1,536 transverse sites the positive and negative curvature preparations gave price-weighted ratios 0.957114 and 1.016294; their geometric limits at the selected duration were 0.950830 and 1.018814. The flat run at 768 sites returned one within \(2\times10^{-15}\). These are independent reruns of the unprojected native packet equations for one transverse direction. [Source and recorded beams](branch_optics.py) · [Numerical record](branch_optics.json) · [Original optical construction](../../../gravitation/null-focusing/optical/null_geometry.md)

### A two-dimensional transverse pencil in occupied matter

We also launched four packets with transverse centers \((\pm0.035,0),(0,\pm 2a)\) and both spin polarizations. The native spinor Hamiltonian retains all eight forward and reverse BCC hops. We evolved 17 coherent \(k_y\) harmonics separately, exactly using translation symmetry, and recombined them to read both transverse centroids. The \(y\) position comes from the phase of \(\langle e^{2\pi i y/L_y}\rangle\); the magnitude of this first moment exceeded 0.93 for the final direct packets. The \(y\) separation is also checked against the native discrete translation by \(4a\) between the two translated launch centers. We read the arrival-patch area from the measured \(y\) span times the integral of \(\sqrt{\det h_{\rm screen}}\) between the measured \(x\) centroids. Here \(h_{\rm screen}\) is the quotient of each independent tetrahedral price Gram by longitudinal displacement. The medium is translation-invariant along \(y\), so this measures the parallelogram between the two \(x\) edges, even with a common \(y\) shift. We use a fixed \(p_z=32\) Bloch component and a finite-difference pencil. This does not supply the affine transport of a localized photon at arbitrary wavelength. The code uses the smooth amplitude-register resolution limit of the original optical runs. Rounding each amplitude to an allowed sharp record also leaves the retarded identity exact at every finite resolution.

There are 256 transverse \(x\) sites at spacing \(a=6/256\). On the 50-position phase clock the first midpoint phase is exactly \(\pi/2\). The first frozen Wilson Hamiltonian is consequently the flat one for each texture. The original occupied sea has no weight in the positive-band launch. After the local spin rotation, 30.63% of the total launch norm squared projects into occupied modes. The rotated state is the vacuum of the matter-only biased first propagation step on the fixed register branch. A generic axial boundary twist accommodating the chosen \(p_z\) excludes zero modes when completing the full frozen torus. Fixed \(k_z\) here is a probe label, not a restriction on the definition of the matter preparation.

| Clock curvature parameter | Original retarded area ratio | Biased retarded area ratio | Biased addition-only ratio |
|---:|---:|---:|---:|
| \(0\) | 1.000000000 | 1.000000000 | 0.998322886 |
| \(+0.37\) | 1.005820036 | 1.005820036 | 1.004201510 |
| \(-0.14\) | 0.997778161 | 0.997778161 | 0.996075066 |

The ratio compares the aperture after eight ticks to its own launch aperture. The clock advances into negative cosine in this run, explaining the reversed focusing signs relative to the zero-phase experiments. Across the three textures, the relative norm difference between the independently propagated sum of addition and removal amplitudes and direct propagation was below \(6.2\times10^{-15}\). The differing addition-only ratios show how occupation-dependent detection could imitate matter-dependent lensing. In this comparison the geometrical aperture is built from neighboring beam positions and rods; entropy has no role in its definition. [Four-packet solver](pencil.py) · [Centroids, channels and apertures](pencil.json)

## Bounded-below rotors at vacuum energy

The finite-inertia variant gives each edge two endpoint momenta. Its relative phase obeys \(C_e=\cos(\theta_R-\theta_L)\), and the amplitude \(u_e\) can be specified by a conserved register. In a fixed amplitude and total-rotor-momentum-zero sector on a finite graph, the native Hamiltonian is
\[
 H_I=K_I+H_0+\sum_{e}g u_e C_e h_e,\qquad
 K_I=\sum_e (p_{R,e}^2+p_{L,e}^2)/(4I).
\]
Here \(H_0\) includes every ordinary Wilson link, including links with \(u_e=0\). Fix the particle-number sector. All statements in this section allow an arbitrary bounded matter-only source \(B\). At finite \(I\) the \(C_e\) do not commute with \(K_I\); exact invariance of the optical response under changing the matter state no longer follows. [Original autonomous rotor](../../../emergent-geometry/common-state-sector/docs/autonomous_rotor.md)

**The heavy-rotor ground-state limit.** Write
\[
 E_B(c)=\lambda_{\min}\big(H_0-B+\sum_e g u_e c_e h_e\big),\quad
 E_*=\min_{v_e=\pm1}E_B(v).
\]
Since \(E_B\) is an infimum of affine functions it is concave. Each \(c\) in the cube is the mean of its vertices with weights \(w_v(c)=\prod_e(1+v_e c_e)/2\). Hence \(E_B(c)\ge\sum_v w_v(c) E_B(v)\ge E_*\). In the relative-angle representation this bounds the full operator \(H_I-B\) below by \(K_I+E_*\). For an upper bound use a matter ground vector at a winning vertex and product packets concentrated at the corresponding relative angles. A normalized packet proportional to \(\exp(\kappa v_e\cos\theta_e)\) has \(\langle C_e\rangle=v_e r\), \(\langle k_e^2\rangle=\kappa r/2\), with \(r=I_1(2\kappa)/I_0(2\kappa)\); \(I_n\) here denotes the modified Bessel function. Its relative kinetic energy is \(\kappa r/(4I)\). Set \(\kappa=\sqrt I\). On a fixed graph the excess above \(E_*\) in this trial is \(O(I^{-1/2})\). Thus the exact ground energies converge to \(E_*\). This is a variational statement about the native Hamiltonian.

If the winning vertex is unique and has energy margin \(d>0\) to the other vertices, the same pointwise bound gives \(E_B(c)\ge E_*+d[1-w_*(c)]\). Each active edge then satisfies the ground-state estimate
\[
 0\le\langle 1-v_e C_e\rangle\le
 \frac{2[\inf\operatorname{spec}(H_I-B)-E_*]}{d}=O(I^{-1/2}).
\]
Indeed \((1-v_ec_e)/2\le1-w_*(c)\). Perturbing \(B\) by any operator of norm \(<d/2\) preserves the minimizing vertex by the variational principle. Consequently the limiting optimal gain is locally constant under **finite** weak matter sources on such a branch. Equal-energy vertices, thermodynamic limits, finite-inertia linear susceptibilities, or limits in which the number of active bonds increases require their own analysis. This argument takes the ground-state limit at fixed graph and bias; it gives no license to interchange bias derivatives and inertia limits.

The concentration persists over any fixed observation time after release for a bounded source. To see the scale, write \(M=g\sum_e|u_e|\|h_e\|\). The product of zero-momentum rotors and the minimizing matter state of \(H_0-B\) gives \(\langle K_I\rangle_{\rm gs}\le M\) in the biased ground state. Its **original** energy is at most \(\lambda_{\min}(H_0)+\operatorname{osc}(B)\). Conservation after release consequently gives \(\langle K_I(t)\rangle\le M+\operatorname{osc}(B)\). The first moment \(T_e=e^{i(\theta_R-\theta_L)}\) has speed bounded by
\[
 |\partial_t\langle T_e\rangle|
 \le \sqrt{2\langle K_I(t)\rangle/I}+1/(2I).
\]
This follows from the shift of \(p_R-p_L\) by two and Cauchy–Schwarz. Thus the ground-state gain remains within \(O_T(I^{-1/2})\) of the corner. Its fluctuation about the corner has vector norm \(O_T(I^{-1/4})\) since \((C_e-v_e)^2\le2(1-v_e C_e)\). Duhamel comparison with the static-corner matter evolution plus free rotor kinetics gives \(O_T(I^{-1/4})\) joint-state error at fixed finite graph, source and time. A bounded, positive-probability local matter preparation can be included when it keeps the energy estimate finite and the initial concentration. This concerns fixed inputs and bounded observables. It supplies no uniform bound on continuum caustics or on a derivative singular in the limits.

In particular, the synchronized traveling rotor packet used to approximate the preceding Bell clock has relative momentum centered at \(I\) and kinetic energy of order \(I\) per edge. A ground preparation of \(H_I-B\) obeys the \(I\)-independent kinetic bound above. Replacing the sharp clock by heavy rotors therefore preserves the previous moving optical geometry through an energetic **prepared state**. Preparing the actual large-inertia vacuum is a different operation.

## A full three-dimensional check of the ground-state limit

We used connected BCC tori with Cartesian periods 4, 6 and 8, comprising 16, 54 and 128 sites. Each site has four complex Wilson components. The mass is zero, \(r_W=1/2\), \(g=1/4\), the original hopping spacing is one, \(x\) is antiperiodic, and the fermions are half filled. All tetrahedral links are present. Four bonds incident to the origin have sharp amplitude record \(u=1\); all others have \(u=0\). This selects a physically allowed sector in the earlier registered-amplitude variant. For every one of its 16 angular corners we diagonalized the full native three-dimensional one-particle Hamiltonian and summed its occupied energies. None of the tori has a half-filling degeneracy at a tested corner.

| Sites | Winning cosine signs | Energy margin to next corner | Guaranteed range of \(|s|\) for an on-site Dirac mass source |
|---:|:---:|---:|---:|
| 16 | ++++ | 0.190178 | \(<0.047545\) |
| 54 | ++++ | 0.191099 | \(<0.047775\) |
| 128 | ++++ | 0.190798 | \(<0.047699\) |

The range displayed is the computed margin divided by four, with rounded endpoints. The local second-quantized mass has norm 2 in hopping units, so \(\|sB\|=2|s|\). A separate biased diagonalization at \(s=0.02\) retained the winner at all sizes. At 128 sites and zero bias the trial bound on the error of each mean gain is \(0.02888\) at \(I=10^4\) and \(0.002894\) at \(I=10^6\). These are upper bounds from trial states and the measured corner margin. No finite-inertia many-rotor eigenstates were substituted for them. An interior cosine can also minimize the electronic energy when several corners tie. The entire spatial pattern of the original optical wave was prepared through different conserved amplitudes and phases; this four-active-bond test does not derive that pattern as a ground state. [All corners and comparison biases](rotor_corners.json) · [Three-dimensional native solver](rotor_corners.py)

## Reproduction

The scripts use Python, NumPy, SciPy and threadpoolctl. Their imports require the original optical scripts in the adjacent project tree.

~~~powershell
python investigations/quantum-transport/null-congruences/bcc/branch_optics.py
python investigations/quantum-transport/null-congruences/bcc/rotor_corners.py
python investigations/quantum-transport/null-congruences/bcc/pencil.py
~~~
