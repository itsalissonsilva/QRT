# WP12H — Canonical gravity and collective limits

28 November 2026. **Finding:** WP12 derives a real collective shape phase space from quantum relational observables. The constructed fixed-area model has no independent extrinsic geometry and does not realize the gravitational deformation algebra. The failure is localized: a nontrivial symplectic structure is obtained, while the needed field content, local gauge generators and continuum closure remain absent. This does not block the independent thermodynamic tests in WP12F.

## H1. Which canonical variables are actually present

The four-spin invariant qubit has the exact pure-state symplectic leaf ℙ¹. The semiclassical tetrahedron has the Kapovich–Millson form

\[
\Omega_v=dD_v\wedge d\varphi_v,
\]

where $D_v$ is the magnitude of a sum of two face normals and φv a relative bending angle. Both specify intrinsic shape at fixed face areas. A canonical coordinate need not be a spatial metric component, and its conjugate need not be extrinsic curvature. Here the classical metric observables reconstructed from the normals depend on both members of this pair. Their brackets need not vanish, unlike six independent configuration coordinates $h_{ab}$ in an unreduced ADM description.

The normalized invariant contraction of two nodes is a linear isometry on their intertwiner spaces. On the product coherent manifold, its Berry form is exactly the sum of the two node forms; numerics find rank four. It introduces no extra area, frame-transport or extrinsic variable. Thus gluing itself does not double an intrinsic configuration space into an ADM phase space.

For a connected closed graph with $V$ nodes and (E) edges, a regular spinor-network calibration starts from (8E) real spinor variables. (E) independent area-matching constraints and their U(1) quotients leave (6E); (3V) regular Gauss constraints and their SU(2) quotients leave (6E-6V). Fixing each edge area and reducing its conjugate twist leaves (4E-6V), the sum of the node shape dimensions. For a four-valent closed graph, $E=2V$, hence $2V$ real fixed-area shape dimensions. Boundary degrees, dependent constraints and stabilizers change these counts; they are not universal formulas for singular graphs. The spinor/cotangent construction is imported as a comparison, not implemented as microscopic dynamics. [Freidel–Speziale](https://arxiv.org/pdf/1006.0199).

In particular, $\bigoplus_{\{j_e\}}\bigotimes_v\operatorname{Inv}\bigotimes_{e\ni v}V_{j_e}$ provides a possible enlarged Hilbert space. Merely writing this sum does not authorize phase-coherent transitions between its sectors: the operational superselection rule, allowed intertwiners between sectors, edge transport and microscopic Hamiltonian must be specified. Different choices can give different collective phase spaces and matter couplings.

The continuum target is

\[
\Omega_{\rm grav}=\int_\Sigma d^3x\,\delta h_{ab}\wedge\delta\pi^{ab},
\]

with fixed boundary conditions or a corresponding boundary symplectic term. Establishing it requires a collective map whose pullback agrees with the quantum/reduced form, including normalization, rank, null directions and physical variation domain. No such map from the fixed-area two-dimensional node leaves is constructed here. Darboux's theorem alone cannot supply it: it provides local canonical coordinates, not a metric interpretation, locality or a field-theory limit. Equivalent covariant/reduced descriptions remain possible but require the same independent physical evidence.

## H2. The limits that must not be conflated

| Limit | What is varied | What it controls | Status here |
|---|---|---|---|
| Semiclassical large spin | $j\to\infty$, shape labels fixed | Natural-scale quantum fluctuations and Berry form | Exact finite sweep through $j=8$; no uniform global error bound |
| Refinement | Cell size relative to a geometric variation scale | Discrete curvature and geometry | Root Regge experiments use supplied triangulations; not produced by this spin network |
| Large network | Number/connectivity of nodes | Collective modes, possible propagation and coarse graining | Two-node construction only |
| Tensor-copy asymptotics | Independent resource copies $n\to\infty$ | Conversion rates and genuine spectral points | Resource-theoretic operation in WP12A/D, not spatial refinement |
| Collective equilibration | Time versus relaxation/mixing scales | Local equilibrium, entropy response | Collective noise freezes the code's dissipative dynamics; no derived geometric equilibration |
| Continuum gravity | Joint geometry/matter/constraint limit | Local Einstein dynamics and universal coupling | Not established |

Large $j$ increases physical area if κ and ħ are held fixed. A refinement limit with decreasing physical face area and $j\gg1$ requires a coordinated scale hierarchy, e.g. area quantum much smaller than cell area, itself much smaller than curvature radius squared. Sending ħ or the area conversion to zero is a formal semiclassical scaling, not a prediction that a physical constant changes. Nothing in tensor-copy asymptotics enforces this hierarchy.

WP2's modular/collective-velocity observations motivate low-energy constitutive tests, but were not complete Lorentz-symmetry proofs. WP3/WP4's corrections to rewriting hyperbolicity, confluence and dimension claims remain in force. In the present exchange model, total spin, fixed representation labels and energy are conserved. These are genuine microscopic conservation laws; they do not select continuum momentum density, stress tensor or constitutive relations. To pursue a hydrodynamic limit one must specify an extensive local network Hamiltonian, preparation sector, mixing or kinetic regime, coarse observables and errors over a time window. Those ingredients cannot be inferred from a single-node Berry form.

The WP11 fluid control is particularly decisive. A regular positive displacement kinetic Hessian has rank three even with volume-preserving internal relabelings. The transverse modes can lack gradient energy while retaining time derivatives. Such a symmetry does not create lapse/shift multipliers or four local first-class gravitational constraints. Similarly, an invertible quantum susceptibility or the Lie–Poisson Casimirs of a reduced state space do not by themselves yield gravitational gauge invariance.

## H3. Test the actual constraints before invoking reconstruction

The implemented unreduced internal constraints satisfy

\[
\{C_v^a,C_w^b\}=\delta_{vw}\epsilon^{ab}{}_{c}C_v^c,
\qquad [\hat C_v^a,\hat C_w^b]=i\hbar\delta_{vw}\epsilon^{ab}{}_{c}\hat C_v^c.
\]

Their coefficients are structure constants of internal rotations. On the regular classical closure surface they are first class, and the three gauge directions per node are explicitly removed. Quantum singlet projection implements the corresponding invariant sector. No spacetime hypersurface is being deformed.

In contrast, the gravitational target is

\[
\begin{aligned}
\{D[N],D[M]\}&=D[[N,M]],\\
\{D[N],H[M]\}&=H[\mathcal L_N M],\\
\{H[N],H[M]\}&=D[h^{ab}(N\partial_bM-M\partial_bN)].
\end{aligned}
\]

The metric in the last line must be a variable in the same physical collective phase space. The constructed node exchange Hamiltonian is a physical energy generating external-time evolution, not a constraint annihilating all physical states. Declaring it zero would change the allowed sector and generally freeze its nontrivial dynamics.

An explicit control on independent nodes is $H[N]=\sum_vN_vH_v$, where each $H_v$ acts only on its own intertwiner space. Then

\[
\{H[N],H[M]\}=0
\]

for all smearings: different nodes Poisson commute and each self-bracket is zero. Shape observables can evolve nontrivially, and every internal Gauss constraint closes, yet there is no normal-normal deformation bracket. Adding products of invariant observables from neighboring nodes creates interactions but does not automatically create first-class normal/tangential generators or their metric coefficient. This is a precise failure of the implemented candidate class, not a theorem excluding all possible enlarged spin-network dynamics.

Shape-matching conditions, if imposed, are separate constraints on adjacent intrinsic geometry. They generally involve noncommuting shape variables; their class and rank require the actual Poisson matrix and may include second-class pairs. One must then use the appropriate Dirac bracket or solve them before counting degrees of freedom. We do not declare them all first class. Our constructed mismatched pair deliberately leaves them unsatisfied, so no Regge geometry or Regge gravitational constraint algebra is claimed for it. The established comparison of connection-based and Regge phase spaces already distinguishes these issues. [Dittrich–Ryan](https://arxiv.org/pdf/0807.2806).

## H4. Precise use of HKT and closure frameworks

**[L]** Hojman–Kuchař–Teitelboim begin with the intrinsic metric and its conjugate momentum as the sole gravitational canonical fields, a representation of hypersurface deformations, the appropriate locality condition on normal deformations, and a time-reversible regular momentum expansion in the presented Hamiltonian proof. They recover the ADM generator, up to the stated canonical freedom and constants. This is a reconstruction theorem within those premises; it cannot derive the existence of the canonical metric pair from a protected qubit. The publisher endpoint was inaccessible; the primary paper's reproduced text, especially Sections 4, 6–8 and its representation postulate, was inspected. [Primary-text reproduction](https://www.academia.edu/21803228/Geometrodynamics_regained), [publication DOI](https://doi.org/10.1016/0003-4916(76)90112-3).

Thus none of the following substitutions is valid: internal SU(2) closure for hypersurface-deformation closure; a dynamical optical speed for six canonical metric fields; a single reparametrization constraint for local gravitational constraints; or the fixed-background matter energy-density bracket for the full gravitational bracket. The corrected WP11 audit explicitly makes these distinctions.

If an enlarged model supplies the required canonical variables and generator action, the gravitational branch to compare against is

\[
\mathcal H_\perp=\frac{16\pi G}{\sqrt h}
\left(\pi^{ab}\pi_{ab}-\frac12\pi^2\right)
-\frac{\sqrt h}{16\pi G}({}^{(3)}R-2\Lambda)+\mathcal H_m,
\quad
\mathcal H_a=-2h_{ab}D_c\pi^{bc}+\mathcal H_{m,a}.
\]

This displayed benchmark assumes minimally coupled remaining matter; retained nonminimal fields require the coupled canonical analysis. It is not the Hamiltonian used to generate WP12 data. A potential depending only on metric configurations has zero self-bracket and cannot replace its momentum-dependent term.

Gravitational closure approaches similarly require a specified matter principal polynomial, locality/hyperbolicity assumptions and a canonical geometric interpretation. No universally coupled continuum matter operator is derived from the fixed-area exchange model. Applying those frameworks is currently conditional; no finite matrix fit to an expected structure coefficient is reported as their completion.

For any future discretization, a meaningful closure test must specify regularity of smearings, the norm and sector of the residual, convergence with refinement, all bracket sectors, and whether both the structure coefficient and its conjugate geometry are varied dynamically. Errors only on fixed-metric matter states are insufficient. Boundary charges and quantum anomalies must be tracked separately from classical bulk closure.

## H5. Relationship to WP11 and the thermodynamic branch

WP10's unconstrained coupling medium remains a valid negative control: it has dynamical couplings and a reconstructed propagation metric but lacks gauge constraints and produces extra/non-gravitational modes. Its positive adiabatic kinetic metric does not exclude a constrained gravitational theory; it excludes the claimed direct unconstrained identification. WP11's corrected covariant determinant does reproduce the Einstein–Hilbert spatial/temporal combination on supplied geometry, but does not enlarge the metric integration domain.

Our new shape symplectic form partly addresses that missing-domain problem: a physical, finite-dimensional family of geometric observables and allowed variations now exists. It remains too restricted to identify with $\Omega_{\rm EH}$, to vary independent intrinsic/extrinsic fields or to fix a Newton normalization. It must not be equated to the induced action's form merely by matching one scale. WP12I keeps the action, entropy and response couplings separate until independently measured.

The present finite model has no four local first-class gravitational constraints and therefore no justified $12-2\times4=4$ gravitational phase-dimension count. That count belongs to the supplied ADM benchmark, not to the two-dimensional tetrahedral leaf. Gates 8–9 are unresolved for the extended physical theory; a fixed-area intrinsic-shape version of Gate 8 is achieved, explicitly weaker than its requested gravitational form. Gate 7 and the Regge–Jacobson route proceed on their own stated assumptions in WP12F. Failure to derive the full deformation algebra does not refute their conditional geometric/thermodynamic identities.
