# WP-C, WP-D, and WP-E — The Entropy–Dynamics Bridge, Generalized Volume, and Emergent Equilibrium

---

## Part I (WP-C) — The Entropy–Dynamics Correspondence Theorem and Four Exact Obstructions

Given one microscopic relational system with reference state $\rho_0$ and perturbation operators $\{O_a\}$, **which microscopic information is shared between statistical entropy derivatives and physical dynamical response kernels, and which information is strictly independent?**

### Theorem C1 (Exact Static KMS Entropy–Susceptibility Bridge)
Let $\rho_0 = Z_0^{-1} e^{-\beta_0 H_0}$ be a faithful KMS equilibrium state at inverse temperature $\beta_0$ with respect to the **physical Hamiltonian** $H_0$. Consider the exponential family $\rho(\lambda) = Z(\lambda)^{-1}\exp\big(-\beta_0 H_0 - \sum_a \lambda^a O_a\big)$ of Hermitian deformations $\{O_a\}$ (which need **not** commute with $H_0$ or with each other). Then:
1. The **statistical relative-entropy Hessian** equals the exact Bogoliubov–Kubo–Mori (BKM) Fisher metric:
   $$\mathcal{H}_{ab}^{\mathrm{stat}} := \left.\frac{\partial^2 S_{\mathrm{rel}}\big(\rho(\lambda)\,\|\,\rho_0\big)}{\partial\lambda^a\partial\lambda^b}\right|_{\lambda=0} = \int_0^1 \mathrm{d}s\,\operatorname{Tr}\!\big(\rho_0^s \tilde{O}_a \rho_0^{1-s} \tilde{O}_b\big), \qquad \tilde{O}_a := O_a - \langle O_a\rangle_{\rho_0}.$$
2. The **zero-frequency retarded Kubo susceptibility** $\chi_{ab}^R(\omega=0) = \frac{i}{\hbar}\int_0^\infty \mathrm{d}t\,\langle [O_a(t), O_b(0)]\rangle_{\rho_0}$ obeys the **exact identity**:
   $$\boxed{\chi_{ab}^R(\omega = 0) \;=\; \beta_0 \, \mathcal{H}_{ab}^{\mathrm{stat}}}$$
   (and in the $T \to 0$ ground-state limit for static Hamiltonian deformations $H(\lambda) = H_0 + \lambda^a O_a$, $\chi_{ab}^R(0) = -\partial_{\lambda^a}\partial_{\lambda^b} E_0$, so the static inverse propagator of a dynamical field $J$ coupled linearly to $O$ is $\mathcal{D}^R(0, \mathbf{k}) = K_{\mathrm{bare}}(\mathbf{k}) - \chi^R(0, \mathbf{k})$).

*Proof.* In the eigenbasis $H_0|n\rangle = E_n|n\rangle$ ($p_n = e^{-\beta_0 E_n}/Z_0$), Duhamel's formula gives
$$\int_0^1 \mathrm{d}s\, p_n^s p_m^{1-s} = \frac{p_n - p_m}{\ln p_n - \ln p_m} = \frac{p_m - p_n}{\beta_0(E_n - E_m)}$$
(with limit $p_n$ as $E_n \to E_m$). Multiplying by $\beta_0$ gives $\frac{p_m - p_n}{E_n - E_m}$, which is identically the Lehmann spectral sum for $\chi_{ab}^R(\omega = 0)$. $\square$

### Theorem C2 (Sharp-Cutoff Dressed-Kubo Theorem)
In the finite-trace cutoff algebra $\widehat{\mathcal{A}}_{B, V} = \Pi_V(M_d(\mathbb{C}) \rtimes_\sigma \mathbb{R})\Pi_V$ with tracial maximum $\hat{\rho}_{\max}(p) = e^{-T_{\max}}\Pi_V(p)$ and canonical relational lift $\mathcal{L}(\sigma_M + \epsilon X)(p) = e^{-T_{\max}}\Pi_V(p)\sigma_M^{-1/2}(\sigma_M + \epsilon X)\sigma_M^{-1/2}\Pi_V(p)$:
1. The **bare matter Kubo susceptibility** (with respect to $K_M = -\log\sigma_M$) equals the bare BKM Fisher metric $F_Q^{\mathrm{BKM}}(X) = \sum_{j,l}|X_{jl}|^2 \frac{\log p_j - \log p_l}{p_j - p_l}$.
2. The **dressed Kubo susceptibility inside $\widehat{\mathcal{A}}_{B, V}$** (linear response $\operatorname{Tr}_{\mathrm{II}}\big(\mathcal{J}_{\hat{\rho}_{\max}}(\hat{A})\hat{A}\big)$ at $\hat{\rho}_{\max}$ to the dressed operator $\hat{A}(p) = \Pi_V(p)\sigma_M^{-1/2} X \sigma_M^{-1/2}\Pi_V(p)$) equals the **exact sharp-cutoff entropy Hessian**:
   $$\boxed{\chi_{\mathrm{dressed}}^R(\omega = 0) \;=\; F_{\mathrm{lift}}(X) \;=\; \sum_{j,l}\frac{|X_{jl}|^2}{\max(p_j, p_l)} \;<\; F_Q^{\mathrm{BKM}}(X) \quad (\text{strict for } [X, \sigma_M] \neq 0).}$$

*Proof.* On each fiber $p$, $\hat{\rho}_{\max}(p) = e^{-T_{\max}}\Pi_V(p)$ is a scalar multiple of the identity, so its Kubo–Mori superoperator acts trivially: $\mathcal{J}_{\hat{\rho}_{\max}}(\hat{A})(p) = e^{-T_{\max}}\hat{A}(p)$. Integrating $\operatorname{Tr}_M(\hat{A}(p)^2)$ against $e^{p - T_{\max}}$ over $p \le T_{\max} - \max(k_j, k_l)$ yields $\sum_{j,l}|X_{jl}|^2 e^{\min(k_j, k_l)} = \sum_{j,l}|X_{jl}|^2/\max(p_j, p_l)$. $\square$

*Numerical Verification (Suite S3):*
- KMS bridge $\chi_{ab}^R(0) = \beta_0 \mathcal{H}_{ab}^{\mathrm{stat}}$ verified on an interacting 2-qubit system with non-commuting $O_1, O_2$ to **`4.65e-10`** (direct `S_rel` 2nd-diff control **`1.89e-6`**).
- Sharp-cutoff Dressed-Kubo Theorem verified on 4-level $\widehat{\mathcal{A}}_{B,V}$: $F_{\mathrm{BKM}} = 7.40319$, $F_{\mathrm{lift}} = 6.394403390462762$, $\chi_{\mathrm{dressed}}^R(0) = 6.394403390462760$ (**error `1.78e-15`**!).

### Theorem C3 (Four Exact Obstructions — What Information Is NOT Shared)
Even when Theorem C1 holds, four independent structural obstructions prevent static regional entanglement entropy from determining microscopic dynamics:

| Obstruction | What Fails | Independent Dynamical Data Missing from Entropy |
| :--- | :--- | :--- |
| **O1: Modular flow $\neq$ physical time** | Regional $\sigma_B = e^{-K_B}$ is KMS w.r.t. $K_B$ (with spatially varying lapse $w_B(x)$), not physical $H_0$. | Relation between $K_B$ and $H_B$ (only closes in Lorentz/conformal vacua or holographic canonical energy). |
| **O2: Static Hessian $\not\Rightarrow$ pole mass** | $\mathcal{D}^R(\omega, \mathbf{k}) = -Z(\mathbf{k})\omega^2 - i\Gamma\omega + \mathcal{H}_{\mathrm{eff}}(\mathbf{k})$ has independent kinetic/inertia normalization $Z(\mathbf{k})$ and symplectic structure. | Kinetic normalization $Z(\mathbf{k})$ (locked to spatial stiffness *only* if relativistic Lorentz covariance fixes $Z = b/c^2$) and bare inertia $M$. |
| **O3: Bare vs. dressed algebra mismatch** | $F_{\mathrm{lift}}(X)$ matches dressed Kubo response inside $\widehat{\mathcal{A}}_{B,V}$, **not** bare matter Kubo response $F_Q^{\mathrm{BKM}}(X)$ (off-diagonal Schur attenuation $\sqrt{\min(p_j,p_l)/\max(p_j,p_l)}$). | Physical selection principle restricting operational perturbations to $\widehat{\mathcal{A}}_{B,V}$ (not yet derived from $u+K$ alone). |
| **O4: Cut entropy $S_{\mathrm{ent}}$ vs. bulk free energy $F$** | Link EOM is governed by bulk energy $E_{\mathrm{sea}} + E_{\mathrm{link}}$; Wald $\beta_{\mathrm{ent}}$ comes from cut entanglement $S_{\mathrm{ent}}$. | Only universal continuum anomalies match (via replica effective action $W_{\mathrm{eff}}[g]$); finite lattice/Wilson terms and bare $(K, M, \kappa)$ do **not** match! |

---

## Part II (WP-D) — Microscopic Origin of Generalized Volume $W$ and the $\alpha \neq 3\beta$ Obstruction

### Theorem D1 (Exact Generalized-Volume Selection & $\alpha \neq 3\beta$ Scaling Obstruction)
In $d$ spacetime dimensions on a flat reference $(d-1)$-ball $B_\ell$ of radius $\ell$ with modular lapse $w_B(r) = \frac{\ell^2 - r^2}{2\ell}$ ($\nabla^2 w_B = -\frac{d-1}{\ell}$, $\frac{\mathrm{d}A}{\mathrm{d}V} = \frac{d-2}{\ell}$), let $S_{\mathrm{Wald}} = \eta\int_{\partial B_\ell}(1 + 2\beta R^{(d)})\,\mathrm{d}A$ and hold fixed the generalized volume
$$W_\alpha := \int_{B_\ell}\big(1 + \alpha R^{(d)}\big)\,\mathrm{d}V.$$
Then the constrained variation is **identically**:
$$\left.\delta S_{\mathrm{Wald}}\right|_{W_\alpha} = -\eta\int_{B_\ell} w_B\Big(\delta G_{uu} - 2\beta\nabla^2\delta R^{(d)}\Big)\mathrm{d}V \;+\; \eta\,\frac{2(d-1)\beta - (d-2)\alpha}{\ell}\int_{B_\ell} \delta R^{(d)}\,\mathrm{d}V.$$
Consequently:
1. **Unique Modular-Lapse Selection:** The unmatched bulk term vanishes identically **if and only if**
   $$\alpha = \frac{2(d-1)}{d-2}\,\beta \qquad \xrightarrow{d=4} \qquad \alpha = 3\beta,$$
   which in continuum diffeomorphism-invariant $f(R)$ gravity is the **exact Iyer–Wald Killing-energy / symplectic volume Noether charge** conjugate to the causal-diamond conformal Killing flow $\zeta_B$ (Bueno–Min–Speranza–Visser 2017, `arXiv:1612.04374`, Eq. B6).
2. **Exact Obstruction for Bare Volume ($\alpha = 0$) or Any $\alpha \neq 3\beta$:** Because $\int_{B_\ell} w_B (\cdots)\,\mathrm{d}V = O(\ell^4)$ whereas $\frac{1}{\ell}\int_{B_\ell}\delta R^{(4)}\,\mathrm{d}V = O(\ell^2)$, imposing $\delta S_{\mathrm{Wald}}|_{W_\alpha} + \delta\langle K_B\rangle = 0$ for all small balls $\ell \to 0$ with $\alpha \neq 3\beta$ forces the $O(\ell^2)$ term to vanish first:
   $$\delta R^{(4)} = 0 \quad \text{identically!}$$
   Thus holding bare 3-volume fixed ($\alpha = 0$, which is what bare lattice site-count / fermion-number conservation fixes on our BCC lattice!) **freezes out the Starobinsky scalaron completely** and reduces equilibrium to scalar-flat ($\delta R^{(4)} = 0$) geometry!

*Numerical Verification (Suite S4, $d=4, \beta=0.16$, radii $\ell \in \{1, 0.5, 0.25, 0.125, 0.0625\}$):*
- At $\alpha = 3\beta$: unmatched term $\le 4.44 \times 10^{-15}$ at all radii (exact!).
- At $\alpha = 0$ (bare 3-volume): unmatched term shrinks by ratio `4.020` on $\ell = 0.125 \to 0.0625$ (exact $O(\ell^2)$ scaling!), reaching **$965\times$** the $O(\ell^4)$ Starobinsky term at $\ell = 0.0625$!
- **Microscopic Status of $W$:** On a lattice without exact continuum diffeomorphism invariance, bare site count fixes $\alpha = 0$, NOT $\alpha = 3\beta$. Obtaining $W = \int_B(1 + 3\beta R^{(4)})\,\mathrm{d}V$ microscopically requires the microscopic theory to realize the **diffeomorphism-invariant Iyer–Wald symplectic charge** (not mere particle/site counting).

---

## Part III (WP-E) — Gravitational Equilibrium as an Emergent Dynamical Regime

1. **What configurations are stationary in the coupled BCC model?**
   Stationary configurations satisfy **free-energy / Hamiltonian energy stationarity** $\frac{\partial E_{\mathrm{tot}}}{\partial J_e} = K(J_e - 1) + \kappa \mathcal{L}_{ee'} J_{e'} + \langle O_e\rangle = 0$, **not** bipartite cut-entropy stationarity $\delta S_{\mathrm{gen}}|_W = 0$.
2. **Exact Equilibrium Equivalence Condition (When Does $\delta S_{\mathrm{gen}}|_W = 0$ Emerge Dynamically?):**
   Microscopic energy/action stationarity $\delta I_{\mathrm{eff}}/\delta g^{\mu\nu} = 0$ coincides with regional generalized-entropy stationarity $\delta S_{\mathrm{gen}}|_W = 0$ **if and only if** both stem from a single **diffeomorphism-invariant, replica-consistent effective action** $I_{\mathrm{eff}}[g] = -\ln Z[g]$ (so that $S_{\mathrm{Wald}} = (1 - n\partial_n)\ln Z_n|_{n=1}$ and the off-shell Iyer–Wald identity locks $\delta H_\zeta = \frac{\kappa}{2\pi}\delta S_{\mathrm{Wald}} - \frac{k}{2\pi}\delta W$ to the equations of motion!).
3. **Reduced GENERIC Dynamics & Emergent Relaxation Without Ad Hoc Bath:**
   In our coupled BCC model, the true reduced dynamics of $\lambda^a = \delta J_e$ is **Hamiltonian + SK memory kernel** (NOT a pure entropy-gradient flow $\dot{\lambda}^a = L^{ab}\mathcal{R}_b$):
   $$M\ddot{\lambda}_q + \big(K + 4\kappa\hat{q}^2\big)\lambda_q + \int_0^t \mathrm{d}t'\,\Pi^R_{\mathrm{ferm}}(t - t', q)\,\lambda_q(t') = \xi_q(t),$$
   where:
   - The **reversible** part is driven by the total mechanical+sea Hamiltonian (symplectic $\Omega^{ab}$), NOT entropy alone;
   - The **irreversible** part ($\operatorname{Im}\Pi^R_{\mathrm{ferm}} < 0$ for $\omega > c|q|$) arises genuinely in the thermodynamic limit from unitary fermion pair radiation ($\Gamma_{\mathrm{SK}} \simeq 5.72\times 10^{-4}$ at $L=32$, mode 2), while $q = 0$ uniform oscillations remain strictly conserved/undamped ($\Pi^R(\omega, 0) \equiv 0$).
   - **Verdict for WP-E:** Gravitational equilibrium $\delta S_{\mathrm{gen}}|_W = 0$ is **NOT** a generic attractor of bare lattice spring dynamics; it emerges only as the diffeomorphism-invariant, replica-consistent IR phase where all microscopic couplings descend from one covariant generating functional $Z[g]$.
