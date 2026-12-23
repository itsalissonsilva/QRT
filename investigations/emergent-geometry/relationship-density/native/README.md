# What the existing relationships can transmit

The Wilson probe reads the relative state of the two ends of a bond. A laboratory that can interrogate the endpoint registers directly has access to other records as well. The two experiments have different information contents even after the geometry-carrying registers can recoil. All entropies below are in nats.

## Sharp clocks and the proper-area density

In the inherited discrete clock write a basis vector as \(|x,x+n\rangle\), with \(x,n\in G=\mathbb Z_d\times\mathbb Z_L\). Here \(L\) is the number of amplitude levels. In coordinates \((x,n)\) the complete native tick acts as

\[
|x,n\rangle|m\rangle\longmapsto |x,n+(1,0)\rangle U_n|m\rangle .
\]

The same factorization holds jointly for overlapping bonds because the Wilson generator depends on all the differences and on none of the base labels \(x\). An arbitrary sequence of matter preparations, gates, clocked transfers and measurements, including adaptive ones with quantum memories, therefore acts identically on all base labels at prescribed sharp differences. Postprocessing transfer records to form rod prices or restricting the bandwidth of a detector preserves this equality. A random label encoded in the base multiplicity of that sharp branch has exactly zero Holevo information in those outputs. This concerns information *about the encoding*. The probe output may itself have entropy, and each cut Bell half has entropy \(\log |G|\). [Inherited microscopic tick and price readout](../../common-state-sector/docs/controller.md)

For example, the three sharp states \(\sum_x\sqrt{p_x}|x,x+n\rangle\) with uniform, nonuniform and point-mass distributions have cut entropies \(\log 8\), \(1.0296530\), and zero for the tested eight-level phase register. After three native ticks their matter outputs agree within \(4.7\times10^{-16}\) in trace distance. Direct interrogation of a crossing endpoint can distinguish these distributions. The original maximally entangled specimen uses the uniform distribution. Its available full entropy at a fixed material cut is \(N_\partial\log|G|\), with \(I(C:M)=0\) for independently prepared matter. Any fixed channel acting only on these crossing halves and a fixed independent ancilla receives the *same density matrix* for all sharp offsets. To produce a dependence on \(J\), a detector must also interact with something sensitive to the local gain or to the changing material cut, or its dynamics must change with the preparation through an existing coupling.

In particular, with a smooth isotropic gain \(h=J^{-2}\delta\), the leading density of these full cut entropies per proper area on a patch of fixed material normal \(\nu\) is \(\rho^{\rm mat}(\nu)J^2\log|G|\). A vanishing resolution of the base label in matter outputs and a finite endpoint entropy are both compatible with the same material-area law. Repeating the native comparison or composing arbitrarily many sharply prepared bonds preserves the lack of access to the base records. The original fixed-material-ball, fixed-proper-volume tangent gives a direct comparison with the shared-lapse integral. [Material cut density](../../../gravitation/entropy-balance/docs/cut_density.md) · [Fixed-volume benchmark](../../../gravitation/entropy-balance/docs/centered_ball.md)

## A finite-inertia check with identical single-bond states

For the native autonomous rotor, each edge carries the conserved momentum \(P_e=p_{eL}+p_{eR}\). The Wilson interaction reads \(\cos(\theta_{eR}-\theta_{eL})\), including when its matter edge operators on neighboring bonds fail to commute. On a finite graph let \(B_e(s)\) add the integer \(s\) to *both* endpoint momenta. The two kinetic energies give the exact operator identity

\[
B_e(s)^\dagger H B_e(s)=H+\frac{s}{2I}P_e+\frac{s^2}{2I}.
\]

For a seed with \(P_e=0\) on every chosen edge, a boost therefore gives the same time evolution of the relative degrees of freedom and matter, up to the endpoint boosts and a constant phase. This remains true through interventions on the matter or on the relative angles and relative momenta. These interventions preserve \(P_e\) and commute with \(B_e(s)\). A joint measurement of absolute endpoint momenta has different information. The original recoil \(\Delta\langle p_R\rangle\) is insensitive to a common constant boost within a branch. [Rotor Hamiltonian](../../common-state-sector/docs/autonomous_rotor.md) · [Regional recoil and conditional entropy](../../../gravitation/entropy-balance/docs/statistical_principle.md)

Take four bonds crossing the same cut. Start each in the pure state \(\sum_{|k|\le W} f_k|-k,k\rangle\), initially independent of matter. The four wavefunctions may use different phases. Take \(q>W\), a positive integer, and form the pure superposition of branch boosts \(q(a,-a,b,-b)\) with amplitudes \(\sqrt{p_{ab}}\), where \(a,b=\pm1\) and

\[
p_{++}=p_{--}=t/2,\qquad p_{+-}=p_{-+}=(1-t)/2,\qquad 0<t<1.
\]

Every branch has zero total momentum and the same energy shift \(4q^2/(2I)\). The *entire energy distribution* is independent of \(t\) because \(H\) preserves every \(P_e\) sector and the sectors have identical shifted spectral measures. Each edge sign is uniform for all \(t\), and each branch differs from every other on at least two edges. Tracing the other three bonds kills all the branch coherences. The reduced state of any single complete bond, and therefore of every individual endpoint, is independent of \(t\). The full joint matter process, its relative-variable correlations, its response to interventions and any price bills computed from that process are likewise identical for all \(t\). This argument covers a connected graph with the original Wilson interactions.

At preparation, the disjoint intervals \(\pm q+[-W,W]\) allow either side of each crossing to distinguish its sign. Each side of the cut has orthogonal records of \((a,b)\). The Schmidt probabilities are consequently \(p_{ab}\prod_e|f_{k_e}|^2\). The full conditional entropy of the selected controller halves given independent regional matter is

\[
 S(C|M)=\sum_{e=1}^4 H(|f^{(e)}|^2)+\log 2+h_2(t),
\qquad \left.\partial_t S(C|M)\right|_{1/4}=\log 3 .
\]

Other initially independent crossing factors add constants. Here \(t\) is a preparation probability, and the entropy derivative is evaluated on the initial slice. All later matter observations remain equal across preparations, even in a regime of nonzero recoil. For any metric reconstructed from those observations, this variation has \(\partial_t A=\partial_t V=\partial_t R^{(3)}=0\). Thus the full microscopic conditional entropy varies at fixed measured geometry, fixed total momentum and fixed energy distribution. In particular, supplementing a sum of local crossing entropies with all many-bond correlations can introduce a new geometry-invisible term. Geometry alone also supplies no rule for omitting this term. A direct joint endpoint momentum readout distinguishes the sign correlations. Their inclusion in any operational entropy requires specifying the experiment.

The comparison uses preparations in several conserved *individual* bond momentum sectors. The native autonomous Hamiltonian cannot prepare their superposition from a seed with all \(P_e=0\). A superselection rule fixing each charge, or restricting the tested state family to the earlier product packets, excludes this variation. The earlier constant-entropy geometry variation at the preparation slice is available within that product family. The new four-bond statement concerns the enlarged physical state class and establishes no curved continuum limit for arbitrary finite packets.

## Reproduction

Run `python -B investigations/emergent-geometry/relationship-density/native/check_access.py` from the project root. The script applies the inherited eight-dimensional Wilson edge to three explicit sharp preparations, verifies all 2,500 nonzero four-bond Schmidt weights for \(W=2,q=5\) at each of three probabilities, and assembles the rotor kinetic term from the two shifted physical momenta independently in each evolution. A centered finite difference gives 1.0986122891 for the analytic slope \(\log 3\). With \(I=4\) and evolution time \(\pi/2\), the mean relative momentum \((p_R-p_L)/2\) changes by 0.01995110. At cutoff \(|k|\le16\) the boosted and unboosted matter outputs differ by less than \(1.6\times10^{-15}\) in trace distance. Widening from 12 to 16 changes the unboosted recoil by less than \(10^{-14}\). The four-bond entropy check is at the preparation slice. The time evolution check uses one eight-mode Wilson edge. [Code](check_access.py) · [Results](access_results.json)
