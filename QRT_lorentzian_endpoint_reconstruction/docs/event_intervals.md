# Reading a signed interval from two independently priced addresses

An event in the one-dimensional chiral shift has two incoming quantum ports. Read their persistent station addresses on a common reference section by tracing the measured direction of each channel back to that section. Label their physical positions $b_R,b_L$. Two different incoming wires meet in a unique event of the connected checkerboard component. This is an event identification from the circuit. A clock counts ticks, and one reference rod plus one flight calibrate $c$. The resulting coordinates satisfy $b_R=x-ct$ and $b_L=x+ct$. The clock, bidirectional shift and the selected reference state are supplied features of this model. [Archived walk and region algebras](../../WP14_emergent_causal_diamonds_and_gravitational_equilibrium/WP14C_operational_modular_localization.md)

For each ray, use the endpoint Bell service between the two reference-section addresses associated with the events. An independently metered crossing costs one unit. Cut rank gives a lower bound of one bit per separating interface, and the native shift transmits that bit along every intervening link. Its minimum price is thus additive for unequal adjacent segments. The ordering of the addresses supplies the sign, which a nonnegative tensor price alone cannot supply. Write $P_R,P_L$ for the resulting signed lengths. If the events share one incoming wire, that service costs zero. The two tasks are performed in separate runs, without treating events at different times as tensor factors. On the homogeneous walk their product is

$$
P_RP_L=(\Delta x-c\Delta t)(\Delta x+c\Delta t)
       =\Delta x^2-c^2\Delta t^2 .
$$

At equal clock time this is the square of the independent spatial rod. On the rest clock it is negative. A native pulse with fixed chirality makes it zero. A separate two-way light experiment reads emission and return ticks to reconstruct each registered event, and agrees on all tested intervals. This radar equality follows from the independently specified equivalences between crossings and flights on this shift. The separate question is whether the actual regional modular evolution preserves this interval. [Physical service and spectral completion](service.md)

## Same regional modular generator for both wires

Take the right spatial half-space on a reference section. On each coarse checkerboard line, the quasifree state fills negative spatial momenta on $R$ and positive ones on $L$. The two restricted covariances are diagonal phase conjugates of the half-filled sine kernel. In the physical site ordering $D_R(m)=e^{-i\pi m/2}$ and $D_L(m)=e^{i\pi m/2}$. The full half-space generator is the direct sum of these conjugates, including both flavours. Smooth physical smears become opposite Fermi-momentum carriers in the real-kernel calculation. Consequently both wire motions come from one regional state and modular group. A flat hopping chain has the same sine-kernel calculation after this change of basis. Its physical hopping clock and the walk's shift clock are distinct experiments. [Half-line derivation](boost.md) · [Eisler's half-line lattice result](https://arxiv.org/abs/2410.16433)

With the chosen sign of modular time, the two resolved centre displacements tend to $e^{2\pi s}\Delta b_R$ and $e^{-2\pi s}\Delta b_L$. This test uses the *affine station coordinate*. The earlier bounded-interval experiment measured the log of a cross ratio. Here actual station addresses are subsequently fed into the resource instrument in its original laboratory convention.

The median-address construction also has a scaling argument. Let $h$ be the coarse spacing and prepare a smooth packet of width $w$ about a fixed $b>0$, with $w\to0$ and $h/w\to0$. In the sine-kernel gauge its carrier phase alternates by $\epsilon\pi/2$ across consecutive sites, with $\epsilon=\pm1$. For the position $X$ and bond current $J$ in the half-line derivation, $\|(X-b)\psi\|=O(w)$ and $\|(J-\epsilon X)\psi\|=O((b+w)h/w+h)$. The second bound follows by factoring the carrier phase from the two weighted nearest-neighbour shifts and applying the one-site translation bound to the smooth envelope. Gaussian tails at the cut vanish in this limit. The exact identity $X(s)=X\cosh(2\pi s)+J\sinh(2\pi s)$ implies concentration of the position distribution about $be^{\epsilon2\pi s}$ at each fixed $s$. Hence a median detector location tends to the same physical address. Differences of such readings transport the two independently priced increments; no rate or length is fitted to a boost. [Operator identity and its finite-aperture controls](boost.md)

## Event-pair calculation

Seven marked events give 21 pairs containing spacelike, timelike and null separations. At five modular times the calculation evolves the two half-space mode functions, reads a hardware station at the median of each output distribution, and advances the corresponding right/left channels until they meet. Integer threshold crossings price the pair and signed radar measurements cross-check the registered events. The marker width was $2.5\sqrt h$ in the physical reference units. Source readouts came from the modular generator before applying a continuum boost formula for comparison. A second marker width is retained in the output. These are simulations of observable readouts. [Code](../code/event_intervals.py) · [Full data](../results/event_intervals.json)

| Coarse spacing $h$ | Largest relative interval error, median stations | Largest relative interval error, interpolated centres |
|---:|---:|---:|
| 1 | 12.50% | 2.685% |
| 1/2 | 21.25% | 1.356% |
| 1/4 | 6.25% | 0.681% |
| 1/8 | 1.270% | 0.342% |

Errors are maxima over the non-null pairs and times. The median always identifies a physical station and its rounding error can increase at an intermediate spacing. The centre estimate uses subcell information in the distribution. No interval sign changed. All common-wire nulls remained zero; they reuse the same detected intercept by construction. At $h=1/8$ and $s=0.12$, for example, a spacelike pair with initial product $+256$ gave $+258.296875$, a rest-clock pair with product $-256$ gave $-259.25$, and a right-moving null pair gave zero. The separately constructed two-mass clock supplies a more demanding check of the magnitude of timelike proper time. [Moving-clock experiment](moving_clock.md)
