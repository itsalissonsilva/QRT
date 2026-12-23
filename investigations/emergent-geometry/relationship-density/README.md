# Which quantum relationships have a density per proper area?

**2 December 2026.** In the same static BCC specimen, the vacuum information shared across two slabs approaches a common value per proper area, while the geometry-carrying registers contribute exactly zero once the gap exceeds their reach. At smaller separations those registers do contribute, but their response on a curved, fixed-volume ball depends on the resolution and disagrees with the flat-calibrated area prediction. Matter-mediated evolution creates correlations between initially independent, separated bonds. Whether those correlations supply the missing proper-area density in a stationary three-dimensional state remains open.

The [previous entropy experiment](../../gravitation/entropy-balance/README.md) gives the direct fixed-region and moving-region benchmarks. The earlier [WP6G synthesis](../../../research-history/experiments/reports/WP6G_foundational_synthesis.md) explains why the admissible probes, their costs and the observations one can jointly retain must be specified. Its operational criteria motivate the tests below. The rotor entropy and curved fixed-volume benchmarks come from the former package.

![Static plane and curved ball density tests](density_tests.png)

*Left.* Each observable is normalized to its own value at unit gain. Squares are independently counted matter channels. The dashed curve illustrates a collar whose slope at unit gain accidentally vanishes. *Right.* The actual entropy slopes and their flat-calibrated predictions use the same normalization, the unbuffered flat area prediction. Each point uses the same proper collar width before and after changing curvature. The zeroes beyond the link range correspond to a zero flat coefficient.

## The native curvature test

Use a readout slice with \(h=J^{-2}\delta\). Keep all endpoint observables on the interior of a ball \(A\) and all endpoint observables in an exterior \(B\), leaving an intervening layer of proper thickness \(\epsilon\). Displace each interface by \(\epsilon/2\) from the central surface in radial proper distance using the reconstructed rods. If the background is static during flight, radial light travel time gives the same distance in these units. There is no bond-by-bond rule conditioned on its entropy. This prescription requires joint statistical access to the retained registers over repeated preparations. A laboratory restricted to matter propagation has a different observable algebra. A mutual-information regulator using separated regions also has a field-theory precedent. [Casini, Huerta, Myers and Yale](https://arxiv.org/abs/1506.06195)

For the two observed regions define the excess shared information, in nats, by

\[
E_\epsilon=\tfrac12\big[I(C_A M_A:C_B M_B)-I(M_A:M_B)\big].
\]

It is nonnegative by data processing. For the actual product of pure bond pairs and independent matter, \(E_\epsilon=s_e N_{A\leftrightarrow B}\) when all pairs have the same one-end entropy \(s_e\). A pair purified across the two retained regions contributes \(2s_e\) to mutual information. A pair with a partner in the intervening layer contributes zero. The matter state cancels exactly, including a matter sea that itself has correlations across the layer. At zero width this reproduces the full \(S(C|M)\) of this product preparation on the bipartition. At finite width, or in an interacting state, \(E_\epsilon\) measures a different statistic. In particular \(S(C|M)\) can be negative.

For a [100] plane and constant \(J\), translation averaging gives the exact expression

\[
\frac{E_\epsilon}{A_{\rm proper}}
  =\frac{s_e}{a^2}J^2(1-J\epsilon/a)_+ .
\]

Here \(a\) is the Cartesian lattice step, each of the four BCC bond directions has normal projection \(a\), and the station density is \(1/(4a^3)\). Crossing both planes leaves a range \((a-J\epsilon)_+\) of possible starting positions along the normal. A single unaveraged finite cut changes in steps. Even choosing \(\epsilon=2a/3\) to cancel the slope at \(J=1\) gives densities 0.896 and 0.864 times the flat result at \(J=0.8\) and \(1.2\). Thus one can reproduce a tangent by choosing a resolution. Other gains detect the difference.

For a curved sphere take the previously established family \(J=A(c)+cr^2\), keep the material radius \(L=1\), and solve \(4\pi\int_0^1 r^2J^{-3}\,dr=4\pi/3\) for \(A(c)\). The bounding material radii \(r_-\) and \(r_+\) of the collar follow from \(dr/ds=J(r)\). For \(d=\sqrt3\,a\), let \(V_{\rm lens}\) be the intersection volume of two material balls of radii \(r_-,r_+\) displaced by \(d\). Uniform translation over a BCC cell gives exactly

\[
\overline{N}_{A\leftrightarrow B}=\frac{2}{a^3}
\left[\frac{4\pi r_-^3}{3}-V_{\rm lens}\right].
\]

For each width we fix \(\eta_\epsilon\) independently from the difference in entropy of two *flat* spheres of radii 1 and 1.25 divided by their area difference. At flat reference the shared lapse is \(w_0=(1-r^2)/2\) and \((R^{(3)})'=24\), with prime denoting \(d/dc\). The area term predicts \(E_\epsilon'=\eta_\epsilon\mathcal A'=-(16\pi/5)\eta_\epsilon\). Neither \(c\ne0\) data nor any aperture rank enters the calibration. [Derivation of curvature and lapse](../../gravitation/entropy-balance/docs/centered_ball.md)

| Proper collar width (\(a=0.08\)) | Measured \(E_\epsilon'/s_e\) from the exact mean count | Flat prediction \( \eta_\epsilon\mathcal A'/s_e\) | Ratio |
|---:|---:|---:|---:|
| 0 | 0.00 | −1360.35 | 0 |
| 0.025 | −200.65 | −913.76 | 0.220 |
| 0.050 | −312.50 | −555.73 | 0.562 |
| 0.080 | −330.50 | −243.00 | 1.360 |
| 0.120 | −157.43 | −24.42 | 6.448 |
| 0.160 | 0.00 | 0.00 | undefined |

These derivatives are central differences of the analytic registration mean. Halving the step changed each slope by less than \(10^{-5}\) in the table's units. We also counted every spanning link at 512 lattice registrations for each of four controls, including both signs of curvature. At \(c=0.08,\ \epsilon=0.05\), the exact mean was 667.292 bonds and the directly enumerated mean was 666.980. Keeping that proper width and curved ball fixed and refining \(a=0.08,\ 0.04,\ 0.02\) produced exact means of 667.29, 440.37 and zero. Once the material gap exceeds every bond length the result is zero at every registration. This rules out a nonzero continuum coefficient for this protocol on the independent-pair state. [Counts, gains and fixed-volume comparisons](collar.json) · [Calculation](collar.py)

## Which density the propagating matter supplies

In a uniform static patch, the native Wilson band has low-energy relation \(\omega=J|\mathbf p|\) in material momentum. Fix a laboratory frequency \(\omega\) and count positive-energy modes with group velocity through a plane in one direction. The allowed transverse disk has radius \(\omega/J\). Its state density with the two spin polarizations gives

\[
\frac{N_{\rightarrow}(\omega)}{A_{\rm mat}}
   \longrightarrow\frac{\omega^2}{2\pi J^2},
\qquad
\frac{N_{\rightarrow}(\omega)}{A_{\rm proper}}
   \longrightarrow\frac{\omega^2}{2\pi}.
\]

The leading coefficient follows from the drive frequency and the band. The count on the full Wilson energy surface used three surface normals, four held-out gains and an independent periodic transverse-mode enumeration. The worst change from the orientation-matched flat proper density falls from 0.504% at \(a\omega=0.12\) to 0.00765% at \(a\omega=0.015\). This is a kinematic count at one energy. It does not specify the preparation of those modes, the duration of an information transfer or the accessible controller state. For example, every positive-energy mode in the negative-energy vacuum is empty. In a uniformly oscillating specimen a phase measurement integrated over a complete drive period also loses the dependence on the instantaneous gain. The static observation protocol is consequential. [Dispersion calculation, numerical controls and temporal limitation](bands/README.md)

## A positive control using the actual vacuum entropy

Use the same separated-region prescription on the negative-energy matter sea alone. Take two parallel slabs and the intervening collar, all of unit proper width. Reconstruct their station masks using the rods at \(J=0.8,1,1.2\). For each transverse momentum restrict the negative-energy covariance \(P_-\) to each slab and their union, calculate their von Neumann entropies, and integrate over the surface Brillouin zone. Here the observable is \(I(M_A:M_B)/2\) per proper transverse area. It involves populated and empty sectors through the restriction to local stations.

| Material spacing \(a\) | \(J=0.8\) | \(J=1\) | \(J=1.2\) |
|---:|---:|---:|---:|
| 0.050 | 0.00629138 | 0.00632215 | 0.00633915 |
| 0.025 | 0.00635624 | 0.00636421 | 0.00636856 |

At the finest spacing the largest held-out difference relative to the flat density is 0.1253%. At fixed material slab masks the covariance and the entropy combination are exactly independent of uniform positive \(J\), which multiplies the whole massless Hamiltonian. The proper density for those masks would therefore grow as \(J^2\). Changing the masks according to proper resolution gives the observed compensation. The result is for homogeneous backgrounds, a specified ratio of widths, and the separated-slab matter statistic. Changing the proper gap alone at \(a=0.05,\ J=1\) from 0.5 to 2 changes the density from 0.03402 to 0.000902 nats per proper area. It cannot serve as an extra geometric contribution once this same matter sector is accounted for. [Covariance calculation and convergence controls](bands/vacuum/README.md) · [Data](bands/vacuum/results.json)

Every gap in this slab comparison contains at least four intervening layers. No native register has an endpoint in each observed slab. With the sharp controllers and independent sea, the tabulated matter value is therefore also exactly half the *complete-system* mutual information per proper area. Subtracting the measured matter value gives zero. This provides a same-specimen comparison in which the full readout displays the scaling while the geometric excess vanishes.

## Correlations generated by the existing interaction

To test whether independent nearest-neighbour bonds are a necessary limitation of the dynamics, we evolved two- and three-edge straight paths obtained by detaching the other BCC ports. Consecutive links share a four-component matter station. We used the inherited Wilson matrix on each bond, separate endpoint rotors, kinetic inertia 4, coupling \(1/4\), rest mass 0.95 and one initially localized fermion. Each bond starts in the same \(P_e=0\) pure packet with relative-momentum amplitudes \((1,2,1)e^{-ik\pi/3}/\sqrt6\), \(k=-1,0,1\). The two outer stations are the observed regions. We trace the intervening stations and their rotor halves. The table reports a finite-time, one-particle preparation on open paths.

| Number of edges | \(I(C_A:C_B)\) at \(t=4\) | \(E_\epsilon\) at \(t=4\) | \(E_\epsilon\) with gain–rotor coupling off |
|---:|---:|---:|---:|
| 2 | \(6.07\times10^{-7}\) | \(1.48412\times10^{-3}\) | within \(10^{-15}\) of zero |
| 3 | \(4.73\times10^{-8}\) | \(1.14092\times10^{-4}\) | within \(10^{-15}\) of zero |

Both observables start at zero. Increasing the momentum cutoff from \(|k|\le4\) to 6 changes the displayed excesses by less than \(2\times10^{-13}\) nats at \(t=4\). Matter still hops in the coupling-off control. The direct controller mutual information measures correlations of the two observed rotor momenta. Their joint reduced rotor state here is diagonal, so those correlations are classical. The larger excess also includes information shared between rotors and matter at opposite endpoints. Specifically, \(2E_\epsilon\) is the sum of \(I(C_A:M_B|M_A)\), \(I(M_A:C_B|M_B)\) and \(I(C_A:C_B|M_AM_B)\). This establishes a native mechanism to create correlations across several edges. Two lengths in an excited path cannot determine a three-dimensional vacuum density or a distance exponent. [Hamiltonian, partial traces and controls](rotor_path.py) · [Numerical results](rotor_path.json)

## What the readout can identify

The sharp hopping and clock operations see the difference \(n\) of endpoint labels in \(|x,x+n\rangle\). All matter outputs from these operations are independent of the absolute label \(x\) at fixed \(n\), even for repeated and adaptive experiments. Full endpoint readout sees the entanglement of those registers. The finite-inertia model supplies a stronger check for an enlarged preparation family. Correlating four individually conserved bond-momentum signs leaves the entire energy distribution, all one-bond marginals and the measured matter dynamics fixed. The full regional conditional entropy changes with slope \(\ln3\). This example uses support in several individual momentum sectors. [Exact operational equivalence and recoil check](native/README.md)

One can explicitly couple an existing Bell bit on each crossing bond to mobile carriers. With coherent endpoint swaps and conjugate transverse mode sorters, \(r\) open logical packets recover \(r\) actual Bell pairs for independent matter. This is an added receiver with specified coherent control, matched leads and side information. Those operations do not follow from the Wilson gain interaction. A control records every original material bit into a distinguishable matter state. The parity array then has zero conditional entropy given the record, and the two receiver arrays are separable after tracing it. Yet as the accepted fraction \(r/N\) goes to zero the conditional entropy of one receiver still approaches \(r\ln2\) to leading order. Consequently even a correctly scaled detector entropy by itself cannot establish how much relationship entanglement survives. A measurement of the joint receiver state distinguishes the preparations. [Proof, six-site density matrices and larger-sheet bounds](readout/README.md)

## A measurable condition on the statistical organization

Let \(F_J(u)\) denote the excess shared information per unit *material* area across parallel planes a material distance \(u\) apart in a homogeneous state of measured gain \(J\), with the same allowed readouts for all preparations. At fixed proper width \(\epsilon\) the observed density is \(J^2 F_J(J\epsilon)\). For it to be a function of proper resolution alone on an open interval of gains and separations requires

\[
\left(2+J\partial_J+u\partial_u\right)F_J(u)=0.
\]

The \(J\) derivative at fixed \(u\) tests actual reorganization of the state. The \(u\) derivative can be measured by moving the two readout surfaces in the same state. This condition can be tested without fitting a gravitational coefficient. If the material statistics are gain-independent, it reduces to \(F(u)\propto u^{-2}\) over the tested interval. It is a planar, homogeneous necessary test for the proposed compensation. Finite curvature, directional dependence, finite resolution and stationarity require separate tests.

For independent pairs there is a more specific diagnostic. Let \(g(\ell)\,d\ell\) be the entropy-weighted number of pairs per unit material volume with absolute projected displacement in \(d\ell\). Translation averaging gives \(F(u)=\int_u^\infty(\ell-u)g(\ell)\,d\ell\). Consequently \(F''(u)=g(u)\) as a measure. On a scaling interval \(F=K/u^2\) requires \(g=6K/u^4\) there, together with matching contributions from its upper tail. An independent pair distribution supported on the BCC step cannot have this property. A general interacting state need not decompose into pairs; for that case the directly observable quantity is \(F_J\) itself.

The full regional identity \(S(C|M)=S(CM)-S(M)\) remains exact. A specified coarse-graining instead produces a channel output \(D\). Even at fixed output algebra and support, its entropy response can include the change of the readout. For an effective channel \(\Phi_c\) and state \(\rho_c\), the ordinary first law pairs \(K_{D,0}\) with \(\Phi_0(\dot\rho)+\dot\Phi(\rho_0)\). A joint microscopic representation can implement this with fixed hardware sensitive to the gain. Connecting such an output to gravitational entropy requires identifying which complete-system statistical observable it measures and which joint variations are equilibria. The microscopic calculations above support a test of this identification in a stationary, connected three-dimensional rotor–matter state. They supply neither a value of \(\eta\) for that state nor a derivation of backreaction. [Fixed-volume entanglement-equilibrium hypothesis](https://arxiv.org/abs/1505.04753)

## Reproduction

From the workspace root, run the following with NumPy, SciPy, Matplotlib and threadpoolctl installed. Keep the earlier BCC packages alongside this one. The saved JSONs contain the raw comparisons that enter the tables. The previous entropy package's verification script also passed, and its inertia-4 single-bond calculation was repeated independently of the new path code.

~~~powershell
python -B investigations/emergent-geometry/relationship-density/collar.py
python -B investigations/emergent-geometry/relationship-density/rotor_path.py
python -B investigations/emergent-geometry/relationship-density/bands/channels.py
python -B investigations/emergent-geometry/relationship-density/bands/vacuum/slabs.py
python -B investigations/emergent-geometry/relationship-density/native/check_access.py
python -B investigations/emergent-geometry/relationship-density/readout/verify.py
python -B investigations/emergent-geometry/relationship-density/plot_density.py
~~~
