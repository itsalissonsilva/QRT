# What a path interferometer can reconstruct

At a fixed input, terminal system and reference state, a sustainable Bell-pair rate can depend only on the strength of a reversible spin-transport link when the end stations have cost-free spin controls. Composing several links lets one observe information erased by that optimization. The minimum measurement depends on the observable to be reconstructed, on the supported modes, and on whether two paths actually interfere.

## Physical experimental record

Let two routings from the same source to the same detector have physical isometries \(V_p,V_q\) into a shared terminal system and environment. Prepare a path qubit in a superposition, run the controlled routing without recording the branch irreversibly, and read its two quadratures, optionally jointly with output effects. The off-diagonal block is

\[
\mathcal J_{pq}(\rho)=\operatorname{Tr}_E V_p\rho V_q^\dagger.
\]

Spanning input states and output effects reconstruct this complex linear map. The diagonal blocks are ordinary channels. Even two identity channels can have any complex visibility in the unit disk when their implementations attach arm-dependent environment states with that overlap. Independent channel tomography cannot recover this datum. For several arms the off-diagonal blocks belong to one joint positive, physically realizable controlled process. Branch phases refer to the physical phase standard of the interferometer. On instruments the record includes outcomes, their probabilities, costs, and blocks for histories that the actual apparatus can recombine. An external which-path record suppresses the associated fringe. Shared environmental memory calls for interventions on the whole multi-time implementation. These are operational conditions on an available device. [Åberg, *Gluing of completely positive maps*](https://arxiv.org/abs/quant-ph/0302182) and [Oi, *Interference of Quantum Channels*](https://arxiv.org/abs/quant-ph/0303178).

For a connected supported multigraph of full \(d\)-dimensional lossless transports, a choice of local bases transforms each link as \(U_{vu}\mapsto G_vU_{vu}G_u^\dagger\). Choose a spanning tree, transport the root basis along it and compare each non-tree edge to the corresponding tree path with a common source and detector. An informationally complete root interferometer recovers the chord matrices with phases. The tree is now the identity in the transported convention, and all path amplitudes follow by multiplication. The residual freedom is common root conjugacy. Parallel links give independent chords. This proof uses available coherent inverses or an equivalent shared reference path. The number of chords is \(E-V+1\). On the generic orbit stratum the number of continuous parameters after root conjugacy is \(d^2(E-V+1)-d^2+\dim\mathrm{Stab}\), where the stabilizer is the joint unitary commutant. This is a dimension count, without a promise that that many simple trace experiments separate all orbits.

For restricted support or lossy transmission, a tree edge cannot in general carry an entire basis back to the root. Backtracking now measures a positive overlap on its input support. Measure each available transmission on spanning states, and use the cross maps between accessible histories to determine relative coherent actions. If an arm is orthogonal to every physically available reference there is no experiment of this type that recovers its relative phase. Hidden memory can make two equal one-use instruments differ under sequential operation. No size-independent count of loop readings covers that class. Rates, queue and inventory rules also have to be measured in their own physical accounting.

## Complete local answer for the uniform FCC Clifford reference

Use the six unit directions in the order (xy+, xy−, xz+, xz−, yz+, yz−) \(b_i\) in [the solver](tomography.py). The full link is \(g_i i\Gamma(d_i)\). Prices first determine \(g_i\). At fixed uniform gain, write \(x_i=\delta d_i\perp b_i\). The oriented part of the derivative of \((V/4g)^T(V/4g)\) is

\[
H=\tfrac12\sum_i(x_i b_i^T+b_i x_i^T).
\]

Its image is the five-dimensional traceless symmetric space. The response of a scalar elementary rhombus trace is \(4(b_i\cdot b_j)(x_i\cdot b_j+b_i\cdot x_j)\). Three right-angle pairs have zero slope. Of the 792 seven-element subsets of the remaining twelve rhombi, exact integer elimination finds that each leaves at least one component of \(H\) undetermined. The eight rhombi with \(i=0,1\) and \(j=2,3,4,5\) suffice. Their eight raw slopes can be combined into five independent real means, which is minimal by the Jacobian rank for differentiable scalar readouts. For counted elementary settings the minimum is eight. The reconstruction weights for the six displayed tensor entries, with one trace dependence, are in [the numerical record](tomography.json). Eighteen independent normalized held-out direction variations gave maximum absolute derivative error \(1.06\times10^{-9}\). A known nonuniform gain derivative is added separately when working about this uniform reference.

The full signed relative Gram tangent has dimension nine. The elementary rhombi together have rank eight. Their common nongauge invisible flex is proportional, modulo common rotations, to \((b_1,b_0,-b_3,-b_2,b_5,b_4)\). The six-link word \((-0,+2,+5,-1,-4,+2)\) is closed and has trace slope \(-1\) on this flex. Thus eight independent elementary rhombi and this ninth fringe separate all relative tangents locally. At finite amplitude, reversing \(d_0\) leaves every elementary rhombus trace invariant. At the same marked momentum the normalized speeds change from \((1,1,1)\) to \((1,1,0)\). The closed four-link word \((+0,-2,+1,-3)\) changes from \(+1/2\) to \(-1/2\). Global momentum labels and detector frames have to be transported consistently under a site-dependent basis change. Full rooted comparisons or other calibrated path combinations distinguish branches that a particular set of scalar traces misses.

## Physical selection

A fringe readout identifies a response already present. The [parity exchange construction](parity.md) uses the *amplitude* from a destructive two-route experiment as the actual hopping matrix of a carrier. This gives a physical reason for several incident links to obey a common transformation law.
