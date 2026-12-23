# How physical redistribution can select a common regional response

There are two distinct equilibrations to identify. Redistribution within a preparation selects which state variations survive. Redistribution among physically interchangeable implementations of a receiver can select which *maps out of those variations* survive. A six-dimensional signal space can support only one such map up to normalization. This distinction supplies a way to derive an area law without putting an entropy–area defect in the dynamics. The construction below is sufficient. Its physical hypotheses have to be established for the receiver in question.

## Equilibration under physical reassembly

Consider a connected graph of actual ways to prepare and receive a relationship at fixed budgets and resolution. At site \(i\) let \(V_i\) be the balanced collective tangent space retained after native equilibration, and \(W_i\) the real vector space of the receiver panel. A panel can consist of several screens or several clock bins. Its linear response is a map \(H_i:V_i\to W_i\). Use norms fixed by the costs of physical preparations and by receiver resolution. Take a finite graph and finite-dimensional spaces first.

An elementary reversible change \(j\to i\) transports an input by \(S_{ij}:V_j\to V_i\) and the receiver by \(R_{ij}:W_j\to W_i\). In this theorem these are isometries with independently realizable reverse transports. Thus an implementation at \(j\), brought to \(i\), has response

\[
\mathsf U_{ij}H_j=R_{ij}H_j S_{ij}^{-1}.
\]

Both transports have to be characterized without using the proposed entropy–area ratio. For the statistical task one can reversibly transfer the full matter record, prove equivalence of the feasible extension families and check the accounted resource costs and sufficient flags. For the geometric task one can transport calibrated rods, tagged rays and clocks and check the actual cut and its external seams. A basis change on paper does not transfer these operations. Anisotropic gain followed by loss generally lacks the physical inverse needed for this theorem.

Suppose native exchange actually samples neighboring implementations at rates \(k_{ij}\) (backward-generator convention) with independently specified stationary distribution \(\pi_i\) and detailed balance \(\pi_i k_{ij}=\pi_j k_{ji}\). For the measured first variation, assume that histories average linearly with these rates and the above transports. This follows for flagged classical alternatives with preparation-independent probabilities when both the full and marginal records include the flag, branch constraints allow the optima together, and recorded areas are compared in the same reference frame. In particular the classical entropy of the flag cancels from the conditional entropy. If probabilities vary, the terms from their derivatives must be retained. An unresolved coherent sum of amplitudes has a different composition law. A fluctuating ensemble of mutually incompatible intrinsic metrics also needs a separate geometric analysis.

Under these conditions conditioning on the first exchange during \(dt\) gives

\[
(\mathcal LH)_i=\sum_j k_{ij}(\mathsf U_{ij}H_j-H_i).
\]

**Theorem.** Equip the sections \(H=(H_i)_i\) with the \(\pi\)-weighted Hilbert–Schmidt inner product. Native release projects in the long-time limit onto the maps transported consistently along every edge. At a base implementation \(o\) they are exactly

\[
\left\{H_o: R_\gamma H_o=H_o S_\gamma
              \quad\text{for every closed sequence }\gamma:o\to o\right\}.
\]

Indeed detailed balance and reversibility give

\[
-\langle H,\mathcal LH\rangle_\pi
=\tfrac12\sum_{ij}\pi_i k_{ij}\|H_i-\mathsf U_{ij}H_j\|_{\rm HS}^2 .
\]

Zero requires every positive-rate edge difference to vanish. A consistent base map extends to all sites by transport along any path precisely when all the closed paths preserve it. Self-adjointness then gives convergence to the orthogonal projection onto this space. On a connected tree with invertible transports *every* base map extends. Connectivity can mix implementations thoroughly and still leave the regional response undetermined. Physical loops with distinct actions on the input or output supply additional tests. Testing fundamental cycles relative to a spanning tree suffices on a finite graph.

If the loop equations have one independent solution \(H_*\), all stationary response sections are of the form \(\beta_H H_*\). For two tasks with \(\beta_A\ne0\),

\[
\Pi L=\eta\,\Pi A,\qquad \eta=\beta_L/\beta_A .
\]

Here \(\Pi\) acts on the measured response sections; the state-space projection has already been included in \(V_i\). The nonzero singular values of \(H_*\) decide how many preparations remain distinguishable. The sign and value of \(\eta\) still require independent reference metrology. It is possible for an instrument's coefficient to vanish. The hypotheses require a full-rank nonzero limit where six independent stresses are accessible. If there are \(d>1\) stationary maps, one reference scalar fixes at most one combination, leaving \(d-1\) possible gains under these tests. A further physical law may eliminate them. Thus uniqueness is minimal for identification by *these linear transport and calibration data*, not necessary for an accidental equality in a particular system.

At nonzero rates, let \(\lambda\) be the first positive eigenvalue of \(-\mathcal L\). When the stationary calibration holds, release alone implies

\[
\|e^{t\mathcal L}(L-\eta A)\|_\pi
\leq e^{-\lambda t}\|(1-\Pi)(L-\eta A)\|_\pi .
\]

The rates, graph and clock determine \(\lambda\) independently of either response. Small imperfections in the separate transports can be tested with the singular-value error bound in the projection theorem. A finite graph needs a nonzero stationary response and sufficient time to equilibrate. Refining the graph changes the gap and may change its invariant maps. [State projection and uncertainty bound](projection.md)

As a finite algebra check, consider six resolved differences between pairs of labeled outcomes. Assign clocks of rate one to a cyclic relabeling and its inverse. Add a clock exchanging the positive and negative labels in one pair. Use the same physical relabeling on inputs and receivers. Cycles alone preserve every circulant response matrix, a six-dimensional space. Their conjugates with the extra flip reverse any individual difference, which forces every invariant matrix to be diagonal. The cycle then makes all its diagonal entries equal. Arbitrary bare maps with nonzero trace equilibrate to \((\mathrm{tr}H/6)I_6\). Direct evolution gives a relaxation gap of 0.126716 when the flip rate is 0.25 and 0.267949 when it is one. At both rates a rank-six response survives. This checks the dynamics of the theorem; it makes no identification of the six differences with physical spacetime stress. [Calculation](transport_check.py) · [Numerical record](transport.json)

## What could tie trace and shear together?

At a common isotropic reference the independently measured area of a screen normal to \(n\) varies as \(n^\mathsf T D n\), where \(D=[(\mathrm{tr}\,h)I-h]/2\). Rotations alone allow a scalar gain on the trace and a different gain on the traceless part. Boosts that simply relabel a timelike momentum and its little group do not establish any physical exchange between these two responses. If the admissible native operations conserve the two records separately, the loop theorem reflects that fact. A putative cycle mixing them must act on nontrivial signed *preparation variations*. The identity operator of a unital channel always remains fixed.

Here is another finite certificate that also applies to irreversible preparation operations. Let \(u_*\in V\) be a physically preparable reference insertion. Its stabilizer fixes one line of output on an oriented panel (for instance, isotropy fixes the scalar matrix). Let \(S_j\) be known active reassemblies of that insertion and \(R_j\) their independently established receiver actions. Suppose the preparations \(S_j u_*\) span *the entire previously specified collective space*. Check this by tomography, including sources prepared without those reassemblies. For both tasks require the separate transfer identities \(HS_j u_*=R_j H u_*\). A reference calibration on the one output line implies \(Lu_*=\eta Au_*\). Applying every transfer identity and taking linear combinations proves \(L=\eta A\) throughout \(V\). No claim of reversibility of each \(S_j\) is needed here. These operations probe or prepare equilibrated records. Averaging lossy operations as the equilibration itself might erase them.

There is a quantitative bound. Form the matrix \(V_{\rm orb}\) of the measured columns \(S_j u_*\) using the physical source norm. Write \(\epsilon_0=\|Lu_*-\eta Au_*\|\) and let \(\epsilon_{H,j}\) bound each instrument's own transfer error at this standard. If the least spanning singular value is \(s_{\min}>0\), then

\[
\|L-\eta A\|_{\rm op}\ \le\
\frac{\left[\sum_j
(\|R_j\|\epsilon_0+\epsilon_{L,j}+|\eta|\epsilon_{A,j})^2\right]^{1/2}}{s_{\min}} .
\]

This follows by multiplying \((L-\eta A)V_{\rm orb}\) by the right inverse of \(V_{\rm orb}\). No statistical–geometric comparisons on shear preparations are used in fixing the common gain. An invisible direction in the full physical tangent invalidates this inference unless the independently characterized tasks both annihilate it.

For example, take a normalized isotropic carrier \(u_*=I/\sqrt3\). Suppose a physical instrument acts on a signed three-port coherency record as \(Q\mapsto G_nQG_n^\mathsf T\), \(G_n=I-(1-r)nn^\mathsf T\). The scalar input acquires a traceless component of Frobenius norm \(\sqrt2\,|1-r^2|/3\). For six equiangular axes of an icosahedron, the orbit columns have one singular value \(\sqrt{2/3}(2+r^2)\) and five singular values \(2|1-r^2|/\sqrt{15}\). This follows from \((n_i^\mathsf Tn_j)^2=1/5\) for distinct axes. As \(r\to1\) the cost of certifying the shear response diverges like \(1/|1-r^2|\), although the scalar calibration can remain excellent. The output congruence is an example of a **measured transport of records**, not a formula for the optical area of a mechanically sheared screen.

## Statistical receiver with physically generated mixing

A finite check implements that filter without changing the reference. A three-mode fermionic receiver accepts arbitrary input density operators. Native randomization of the common number phase leaves the full number-block algebra, of dimension \(1^2+3^2+3^2+1^2=20\). A real directional port \(v\) reads occupation \(f\), with excess probability \(v^\mathsf T Qv\), \(Q_{ij}=\operatorname{Re}\delta\langle c_i^\dagger c_j\rangle\). This specific family of readouts depends on six real records. Other invariant operators remain available to other observers. The equilibrium reference has equal occupancy \(p=5/7\) in each mode.

An auxiliary mode at the same occupancy and a number-conserving beam splitter attenuate amplitude by \(r=\cos\theta\) along the chosen axis. Discarding the auxiliary port with its stated resource account gives
\[
\gamma'\ =G_n\gamma G_n^\mathsf T+p(I-G_n^2),\qquad Q'=G_n QG_n^\mathsf T .
\]
The reference stays fixed. The full unitary conserves particle number; the three-port receiver can exchange particles with the auxiliary port. If a budget fixes the three-port number itself, the isotropic tangent is unavailable and the six-direction certificate cannot be used there. Compensating an insertion in a larger reservoir would require that reservoir to be accessible under the declared budgets.

For the statistical check the physical matter record is the measured binary flag. Its compatible exterior spaces have dimensions \(d_0=2,d_1=5\). At flag probability \(p'\), maximizing the conditional entropy makes each exterior block uniform, giving \(C=(1-p')\log 2+p'\log5\). At the reference the complete maximizer is uniform across all seven labels. Its matter marginal obeys \(\delta C=-\delta\langle K_M\rangle\). The independently calibrated marginal bill is \(\log(5/2)=0.916291\) nats per unit flag probability. Direct Fock-space evolution and calculation of the optimal entropy reproduce the response for a rotated, correlated input. At \(r=1/2\) the six spanning singular values are 1.83712 and 0.38730 (fivefold). At \(r=1\) the orbit has rank one. The physical statistical receiver passes its own transfer test. The experiment contains no optical geometry. Its unresolved counterpart in QRT is the independent verification of the area transport on the same admissible preparations. [Fock-space calculation](receiver_check.py) · [Numerical record](receiver.json)

## How one calibration could work on physical histories

On a finite panel, a translation by one clock bin can be tested as another native operation. Translations alone generally permit arbitrary frequency-dependent gains. A static isotropic reference cannot calibrate an arbitrary frequency or phase response. The angular proof at a single time must therefore be supplemented by either a spanning set of physically transported *histories* of the reference insertion, or an independently verified operation connecting time scales. Fourier components lost by all the calibrated histories remain untested.

One sufficient continuous-time result is particularly restrictive. Suppose the physical area histories give a stable, causal reconstruction of the collective input on the observable panel. Suppose spatial transport has already selected a single input/output tensor map. Time-translation covariance and a bounded convolution response between the two readouts leave a scalar finite signed impulse measure \(\mu\) in the clock variable. For example this representation follows from a bounded translation-invariant operator on \(C_0(\mathbb R)\) in the uniform norm, with the finite measure obtained by evaluation at one time. Causality fixes the corresponding half-line of support. If an *active* clock comparison at one dilation \(b>1\) acts identically on both readouts after the known physical transformation weights are removed, then \(\mu(bE)=\mu(E)\). Every shell \([b^j,b^{j+1})\) has the same total variation. Finiteness forces that variation to vanish, so \(\mu=\eta\delta_0\). This proves a common instantaneous conversion between the two *already affine-integrated* records. It does not imply an instantaneous relation between area and incident energy.

This causality premise concerns transport *between recorded histories* in an operational clock. The half-horizon integral as a function of its cut label samples events to the future of that cut. It does not by itself define a real-time causal filter, and measurements at several cuts may require identically prepared copies. In finite bandwidth the exact dilation argument cannot be applied over infinitely many shells. If a measured relative kernel has first absolute moment \(\tau_1=\int |t|\,|d\mu(t)|<\infty\), then \(|\widehat\mu(\omega)-\widehat\mu(0)|\le |\omega|\tau_1\). A finite static coefficient alone does not bound \(\tau_1\). Receiver coordinates changed on paper implement neither active dilation nor a bound on this memory. The physically selected affine moment of a null receiver requires its own transport and locality conditions. [Affine composition and operational normalization](affine.md)
