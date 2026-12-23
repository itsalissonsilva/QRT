# WP-A — Microscopic Origin of the Geometric Entropy Functional and Separation of Curvature Invariants

## 1. Central Question and Scope

Can a curvature-sensitive geometric entropy functional
$$S_{\mathrm{geom}}[\mathfrak{Q}] = \eta \int_{\partial B} \rho_S[\mathfrak{Q}]\,\mathrm{d}A, \qquad \rho_S = 1 + 2\beta_R R^{(4)} + 2\gamma_C C_{abab} + 2\gamma_\Sigma R_\Sigma + \cdots$$
arise directly from the statistics of physical quantum relationships—without inserting a gravitational action—and **which geometric invariants actually control the microscopic curvature response**?

A single curvature probe (such as the planar lapse modulation $N(x) = 1 + \epsilon\cos(qx)$ used in `investigations/numerical-experiments/bcc-lattice/reports/QRT_BCC_long_wavelength.md`) is **structurally insufficient** to identify the invariant: on the Euclidean metric $N(x)^2\mathrm{d}\tau^2 + \mathrm{d}x^2 + \mathrm{d}y^2 + \mathrm{d}z^2$, the intrinsic 2D cut curvature vanishes ($R_\Sigma = 0$), the extrinsic curvature vanishes at lapse maxima ($K_{ij} = 0$), and the normal Weyl contraction is algebraically locked to the 4D Ricci scalar:
$$C_{abab} = 2 C_{\tau x \tau x} = \frac{1}{3} R^{(4)}.$$
Consequently, any single planar lapse measurement can only determine the linear combination $2\eta\big(\beta_R + \frac{1}{3}\gamma_C\big)$.

---

## 2. Exact Two-Parameter Geometric Probe on the Connected BCC Dirac Lattice

Consider the static four-dimensional metric family with **two independent smooth functions** $(N(x), \Omega(x))$:
$$\mathrm{d}s_E^2 = N(x)^2\,\mathrm{d}\tau^2 + \mathrm{d}x^2 + \Omega(x)^2(\mathrm{d}y^2 + \mathrm{d}z^2),$$
perturbed around flat space by $N(x) = 1 + \epsilon_N \cos(qx)$, $\Omega(x) = 1 + \epsilon_\Omega \cos(qx)$, and cut along planar slab faces at maxima $\cos(qx_0) = 1$ (where $N' = \Omega' = 0 \implies K_{ij} = 0$ and $R_\Sigma = 0$ identically).

### Exact Linearized Curvature Table (Independent Invariants)
At the slab cut faces ($\cos(q x_0) = 1$, $N'' = -\epsilon_N q^2$, $\Omega'' = -\epsilon_\Omega q^2$):
- $R_{\tau x \tau x} = -N'' = +\epsilon_N q^2$, $R_{xyxy} = R_{xzxz} = -\Omega'' = +\epsilon_\Omega q^2$, all other independent Riemann components vanish.
- Ricci components: $R_{\tau\tau} = \epsilon_N q^2$, $R_{xx} = (\epsilon_N + 2\epsilon_\Omega)q^2$, $R_{yy} = R_{zz} = \epsilon_\Omega q^2$.
- **4D Spacetime Ricci scalar:**
  $$R^{(4)} = \big(2\epsilon_N + 4\epsilon_\Omega\big) q^2, \qquad R^{(3)} = 4\epsilon_\Omega q^2.$$
- **Normal Weyl contraction** ($C_{abab} = 2 C_{\tau x \tau x} = 2[R_{\tau x\tau x} - \frac{1}{2}(R_{\tau\tau} + R_{xx}) + \frac{1}{6} R^{(4)}]$):
  $$C_{abab} = \left(\frac{2}{3}\epsilon_N - \frac{2}{3}\epsilon_\Omega\right) q^2.$$

### Exact Curved-Space Lattice Dirac Mapping (No Missing Spin Connection!)
In $\mathrm{d}s^2 = -N(x)^2\mathrm{d}t^2 + \mathrm{d}x^2 + \Omega(x)^2(\mathrm{d}y^2 + \mathrm{d}z^2)$, redefining the canonical flat-measure spinor $\tilde{\psi}(x) := \Omega(x)\psi(x)$ (which preserves the flat equal-time anticommutator $\{\tilde{\psi}(x), \tilde{\psi}^\dagger(x')\} = \delta(x - x')$) **identically cancels** the transverse spin-connection term $\Omega'/\Omega$:
$$H_{\mathrm{Dirac}} = \frac{1}{2}\big\{N(x), -i\alpha_x \partial_x\big\} + \frac{N(x)}{\Omega(x)}\big(\alpha_y k_y + \alpha_z k_z\big).$$
On our connected BCC Wilson–Dirac lattice (where each transverse momentum $(k_y, k_z)$ block-diagonalizes into two identical $2\times 2$ blocks $h = x\sigma_1 + y\sigma_2 + z\sigma_3$ with $x$ purely transverse and $y$ purely axial), the perturbation $\epsilon_\Omega$ multiplies **exclusively** the transverse hopping $x(k_x)\sigma_1$ by $\Omega^{-1}(x) = 1 - \epsilon_\Omega\cos(q(x+1))$. Subtracting the uniform $q=0$ derivative $\partial_{\epsilon_\Omega} S|_{q=0}$ removes the $O(q^0)$ UV lattice-anisotropy shift identically, isolating the pure $O(\hat{q}^2)$ curvature responses:
$$c_N := \frac{\partial_{\epsilon_N} S}{4\hat{q}^2 S_0} = \beta_R + \frac{1}{3}\gamma_C(L), \qquad c_\Omega := \frac{\partial_{\epsilon_\Omega} S(q) - \partial_{\epsilon_\Omega} S(0)}{4\hat{q}^2 S_0} = 2\beta_R - \frac{1}{3}\gamma_C(L).$$

### Theorem A1 (Exact Linear Inversion of Pure Ricci vs. Pure Weyl Entropy Coefficients)
From the two orthogonal microscopic perturbations $(N, \Omega)$ on the same BCC fermion vacuum:
1. **Weyl-free combination ($\epsilon_N = \epsilon_\Omega = \epsilon$):** $C_{abab} = 0$ identically while $R^{(4)} = +6\epsilon\hat{q}^2$, isolating the **pure 4D Ricci scalar coefficient**:
   $$\beta_R(L) = \frac{c_N(L) + c_\Omega(L)}{3}.$$
2. **Ricci-free combination ($\epsilon_N = -2\epsilon, \epsilon_\Omega = \epsilon$):** $R^{(4)} = 0$ identically while $C_{abab} = -2\epsilon\hat{q}^2$, isolating the **pure normal Weyl coefficient**:
   $$\gamma_C(L) = 2 c_N(L) - c_\Omega(L).$$

---

## 3. Numerical Verification on the Connected BCC Dirac Lattice (Suite S1)

Verified in [`code/verify_microscopic_entropy_dynamics.py`](code/verify_microscopic_entropy_dynamics.py) (`suite_s1_wpA_curvature_separation`, single-threaded BLAS, cross-checked against independent $4\times 4$ dense diagonalization at $L = 16$ to `4.08e-10` in $c_N$ and `4.35e-10` in $c_\Omega$):

| Box $L$ | $\eta_L$ | Lapse $c_N$ | Transverse $c_\Omega$ | **Pure Ricci $\beta_R$** | **Pure Weyl $\gamma_C$** | Doubling $\Delta\beta_R$ | Doubling $\Delta\gamma_C$ | Continuum Weyl Pred. $\frac{\ln 2}{80\pi\eta}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `32` | `0.257525` | `+0.059644` | `-0.018165` | **`+0.013826`** | **`+0.137453`** | — | — | `+0.010712` |
| `64` | `0.257485` | `+0.063399` | `-0.021175` | **`+0.014075`** | **`+0.147973`** | `+2.48e-4` | `+0.010521` | `+0.010712` |
| `128` | `0.257474` | `+0.066997` | `-0.024553` | **`+0.014148`** | **`+0.158548`** | `+7.32e-5` | `+0.010575` | `+0.010712` |
| `256` | `0.257471` | `+0.070567` | `-0.028062` | **`+0.014168`** | **`+0.169197`** | **`+2.04e-5`** | **`+0.010649`** | `+0.010712` (`0.59%` err) |

### Four Decisive Conclusions for WP-A

1. **100% of the universal continuum logarithm is Weyl curvature $C_{abab}$, NOT Starobinsky $R^{(4)}$:**
   On the Ricci-free probe ($R^{(4)} = 0$), $\gamma_C(L)$ grows logarithmically with doubling increment `+0.010649` at $128\to 256$, matching the parameter-free Solodukhin–Huerta 4D Dirac trace-anomaly prediction $\frac{c_D \ln 2}{4\pi \eta} = \frac{\ln 2}{80\pi\eta} = +0.010712$ ($c_D = 1/20$) to **0.59%**.
2. **The pure 4D Ricci scalar coefficient $\beta_R$ has ZERO logarithmic running:**
   On the Weyl-free probe ($C_{abab} = 0, R^{(4)} = +6\epsilon\hat{q}^2$), the doubling increment $\Delta\beta_R$ decays by a factor $\approx 3.5\times$ per doubling (`2.48e-4 -> 7.32e-5 -> 2.04e-5`), i.e. pure $O(1/L^2)$ lattice-discretization convergence to a UV-finite, non-universal lattice/Wilson constant:
   $$\beta_R^\infty \simeq \mathbf{0.014175}\,a^2 \qquad \big(\text{predicting } m_{s,R}\,a = 1/\sqrt{6\beta_R} \simeq \mathbf{3.430}\big).$$
3. **Why a local expansion $\rho_S = 1 + 2\beta R^{(4)}$ fails for gapless quantum matter:**
   Because $\gamma_C(L) \sim \frac{c_D}{4\pi\eta}\ln(L/a)$ diverges logarithmically in the infrared, a **local** curvature expansion is valid **only** for UV-finite gapped degrees of freedom (scale separation $m_{\mathrm{gap}} \ell \gg 1$); gapless relativistic matter *inevitably* injects a nonlocal $\ln(\ell/a)$ Weyl term (and on a curved cut $S^2$, an additional $a$-anomaly Euler term $-4 a_D \ln(R/a)$ with $a_D = 11/360$, Solodukhin 2008).
4. **Evaluation of the 7 Candidate Microscopic Mechanisms (WP-A Section 4):**
   - **Boundary correlations & heat-kernel/replica response (mechanisms 1 & 4):** Directly generate the area term $\eta A$, the universal nonlocal Weyl/Euler logs ($c_D, a_D$), and non-universal UV lattice/Wilson finite terms ($\beta_R$).
   - **Null-cut CMI / non-Markovianity (mechanism 2):** Regulated lattice null-cut CMI is $O(10^{-4})$ nats and regulator-dependent (`9.75e-5` vs `8.93e-5` nats across orthogonalizations in `QRT_BCC_Starobinsky_test.md`), with curvature variation smaller than cut-algebra ambiguity — **no causal derivation linking null-cut CMI to $\beta_R$ exists**.
   - **Classical link fluctuations (mechanism 5):** Classical Ehrenfest links contribute zero quantum cut entropy; quantized link fluctuations would contribute a spin-0/spin-2 heat-kernel piece proportional to their own $c$- and $a$-anomalies.
   - **Boundary edge modes (mechanism 6):** Gauge/diffeomorphism edge centers (as in $SU(N)$ Gauss law or crossed-product dressing) shift the area-law coefficient $\eta$ and evade Theorem 6.3, but do not by themselves fix $\beta_R$.
