# WP-M negative-control ledger (22 controls)

Each control from §4 of the brief gets four entries:
- the **certificate** (proof, inspected source, or finite check);
- **where** it appears;
- what it rules out;
- **why the corresponding assumption cannot be omitted**.

Code checks refer to [code/wpm_checks.py](../code/wpm_checks.py) and [data/wpm_checks.json](../data/wpm_checks.json). All eight checks pass.

| # | Control | Certificate | Where | Rules out / assumption it protects |
|---|---|---|---|---|
| 1 | Entanglement without controllable signalling | B.1: influence is \(T(\mathfrak B_j)\not\subset\mathfrak A_i'\), a property of the **process**, independent of \(\omega\). A maximally entangled input with a product process has zero influence. (The withdrawn maximally-mixed signalling test is not repeated) | B1 | Inferring order from correlations; protects O1/O3 |
| 2 | Nontransitive direct influence | WP14A CNOT–CNOT cancellation (direct links 2/3 and 1, net 0); subsystem example \(i\to j_1\), \(j_2\to k\) | B2 | Treating direct influence as an order; protects O4 (relays) |
| 3 | Coarse-graining inventing spurious paths | B.5(a): a coarse cell containing an entry and an exit event with no internal relay | B.5 | Uncontrolled coarse orders; B.5(b) gives the faithful condition |
| 4 | Arbitrary orders without a manifold interpretation | **B.6** (locally finite ⇒ not a manifold); Malament's optimality example (future-distinguishing, not distinguishing, chronological bijection not a homeomorphism; Minguzzi Fig. 15) | B3–B4 | Inferring manifold emergence from discrete orders; protects O5 |
| 5 | Causal order without metric scale | B.7: \(\Omega^2g\) has the same \(I^\pm,J^\pm\); spectral prices are dimensionless ratios (\(p(V)=1\)) | B4, F3 | Reading lengths/volumes off order; the scale needs a clock or counting measure |
| 6 | Different regions, indistinguishable observable content | Time slice: \(\mathcal A(R)=\mathcal A(D(R))\); WP14 central section versus whole interval; C.3 | C1, C3 | Injectivity of \(R\mapsto\mathcal A(R)\) beyond causally complete regions; protects (Sep) in C.4 |
| 7 | Regional operator systems that are not algebras | C.2: trine measure-and-prepare pullback \(\operatorname{span}\{1,X,Z\}\) (\(XZ=-iY\notin\)) | C1 | Calling channel pullbacks algebras |
| 8 | Nontrivial correlations, trivial modular flow | Maximally entangled vector ⇒ tracial reduced state ⇒ \(\Delta=1\); WP14's parity-erased reference has \(C=I/2\) and trivial flow | D, WP14C C1 | Inferring geometry from correlations alone |
| 9 | Identical propagation, different reference-state modular geometry | Same net, different states: vacuum (dilations) versus thermal; WP14C stationary \(C_\epsilon\) changes the measured modular action by 1.01402 at \(n=64\) | G2, WP14C C7 | Modular geometry is a state property; hsm is not implied by dynamics (M2) |
| 10 | Scalar modular spectra insufficient | Petz family = one scalar spectral measure \(\langle\rho^{1/2},\Delta^{1-\alpha}\rho^{1/2}\rangle\); dimension 2 versus 3 counterexample (WP9/WP10C); WP15B §B6: same \(\Delta=1\), different \(J\) | A3, D6 | Reconstructing modular action from spectra |
| 11 | Exact state-preserving expectations obstruct proper common-standard inclusions | **D.5** (two-line proof) and **D.4** (finite dimension count; code check C8: \(N\) rank 2 < 4) | D4 | Finite-regulator hsm; protects M1 |
| 12 | Bounded finite generators incapable of exact dilation covariance | **D.6** (\(\Vert P\Vert=e^{-2\pi t}\Vert P\Vert\)) | D4 | Finite exact Borchers structure |
| 13 | HSMI with insufficient relative-commutant localization | **D.7** (spectator: \(N'\cap M=(N_0'\cap M_0)\otimes1\), not cyclic); Lechner–Scotford (trivial) | D4 | Treating every hsm as giving bounded regions; protects M3/O15 |
| 14 | One affine modular group without cross-relations | D.1 yields only \(ax+b\); a second null direction needs commuting translations and joint spectrum (Borchers 1995 §6). Example: \(\mathcal A_u\otimes\mathbb C\) has hsm along \(u\) but no \(v\)-translations or boosts | D2 (H1–H3) | Claiming spacetime from one inclusion |
| 15 | Reconstruction theorems that already assume wedge incidence | BDFS Ch. III fixes \((M,g)\); BGL 2002 inputs a Poincaré representation; BW/Hislop–Longo input fields on Minkowski space; KW condition (a) "reflects the underlying wedge geometry"; Summers–White impose group axioms on a "non-operational" \(J\) | D2 table | Circular "derivations" of spacetime |
| 16 | Nongeometric modular flow on bounded regions | Saffary/Trebels: massive double-cone flow is non-local; LMR: disjoint intervals mix | G2 | Assuming \(\zeta_D\) outside conformal phases; protects G2 |
| 17 | Charged-field versus neutral-observable localization | **D.11/D.11′** exact criterion. **D.12**: massive split ⇒ strict inclusion (Müger agrees). **D.13/D.14**: conformal ⇒ equality. Code checks C2 (parity mislocalized after fixed points, coincides on the even sector) and C3 (transporter not neutral-generated: 4 versus 6 dimensions) | D5 | Identifying \((\mathcal F\cap\mathcal F')^G\) with commutants after fixed points; protects O10–O12 |
| 18 | Intersections/commutants not commuting with scaling limits | WP15B §B6 (\(D\cap D_\theta\) dimension jump); D.9 (restriction does not commute with intersection when \(\Omega\) fails to separate the join); D.16's limit does not control conjugations | D6 | Limit–intersection interchange; protects M5 |
| 19 | Graph distances incompatible with Strassen geometry | Crossing square: four-point violation exactly 1, empty fiber (WP-S2C); cut-averaged log-ranks fail \(\oplus\) (WP10.0) | F2 | Using communication metrics as \(h_{\rm spec}\) |
| 20 | Arbitrary tariffs selecting different geometries for one process | WP14B/WP15B; F.2's covariance hypothesis (F-c) isolates the cause; code check C6: inhomogeneous tariff unit steps 1.252 versus 1.020 | F2, F4 | Arbitrary price conventions; protects S3 |
| 21 | Conformal agreement without matching length/volume | \(\Omega^2g\): same causal and conformal-modular data (modular flows are conformal diffeomorphisms), different lengths and volumes; F.3: one section leaves \(\Omega,\partial_n\Omega\) free off \(\Sigma\) | F3, G1 | Inferring metric agreement from conformal agreement |
| 22 | Apparent compatibility by imposing the same geometry | For any \(h\) and any conformal class, \(\Omega^2:=h/\hat g\) "matches" by construction. F.2 forbids this: \(g_{\rm mod}\) comes from modular groups, \(h_{\rm spec}\) from costs, the only link is a common symmetry, and only one constant is allowed | F4 | Fitting; the single-calibration rule |

**Precise impossibility theorems ruling out attractive but insufficient principles**:
- **B.6:** "discrete orders are manifoldlike".
- **D.4:** "finite regional algebras realize hsm".
- **D.7:** "every hsm gives bounded localization".
- **D.12:** "neutral observables are always Haag-dual in 1+1".
- **Lemma F.1 + snowflake:** "Euclidean embeddability forces metric agreement".
