# The stationary information in the native bond gains

We computed the first nonzero weak-coupling contribution to the mutual information between two complete sets of **commuting bond-gain measurements** in the stationary, half-filled, three-dimensional BCC Wilson–rotor system. Gapless matter induces a positive correlation between distant geometry-bearing registers. The coefficient of their planar information decreases much more rapidly with separation than \(u^{-2}\). Only the physical gain records are measured in this experiment. The joint quantum state of matter and controllers has further observables.

## State, geometry and readout

In material lattice units \(a=1\), take the original connected BCC component with four undirected links per station, Wilson coefficient \(1/2\), and \(P_e=p_{eL}+p_{eR}=0\) on every link. The rotor pair has basis \(|-k,k\rangle\), zero-coupling ground state \(k=0\), and excitation gap \(\Delta=1/(2I)=1/8\). Fix the signed amplitude registers to one uniform label \(s\). Within the sector the native Hamiltonian is

\[
 H=\sum_e \Delta k_e^2+ H_{\rm sea}(m)
       +t\sum_e c_e h_e,\qquad c_e=\cos(\theta_{eR}-\theta_{eL}),\quad t=gs.
\]

Here \(t\) denotes coupling, \(g\) is the native gain prefactor, \(h_e\) includes the hopping and both endpoint Wilson counterterms, and \(m\) is an unmodulated rest mass. We use the negative-energy filled band at \(t=0\) and its ground-state perturbation at fixed half filling. Twisted finite tori remove zero-mode ambiguity. The coefficients are exact derivatives at zero coupling at finite size, followed by numerical volume comparisons. The calculation neither assumes analyticity uniform in volume nor bounds the truncation error at \(g=1/4,\ s=1\). [Microscopic edge matrix](../../QRT_common_state_sector/code/controller.py) · [Rotor kinetic energy](../../QRT_relational_entropy_balance/code/rotor_entropy.py)

Take slabs of contiguous \(x\) layers separated by \(u\) omitted layers, infinite transversely after the thermodynamic limit. Only bonds with **both** ends inside the same observed slab enter its angle array. Conditional entropies of hidden endpoints are never assigned to a measured record. On every retained complete bond, its two endpoints can be interrogated to measure the relative angle modulo cosine. These observables commute across bonds. For \(t\ne0\) they are equivalently the full array of hopping gains \(1+t c_e\); a physical implementation needs joint access to those relative-variable observables. A single expectation of the mean gain supplies less data.

## Ground-state coefficient

At \(t=0\), each relative angle is uniform and independent. Its time-ordered imaginary-time autocorrelation is \(D(\tau)=e^{-\Delta|\tau|}/2\). For distinct bonds \(e,f\), the linked second-order expansion gives

\[
\langle c_ec_f\rangle_c=t^2 Q_{ef}+O(t^4),\qquad
Q_{ef}=\frac12\int_0^\infty (z+\Delta^{-1})e^{-\Delta z}
            \operatorname{Re}\langle h_e(z) h_f(0)\rangle_{0,c}\,dz.
\]

The two different bond insertions cancel the factorial in the expansion. Contracting the rotors gives \(D(\tau)D(\sigma)\); subtracting the two one-point responses leaves the connected sea contraction. The time kernel follows by integrating over the common time shift at fixed \(z=\tau-\sigma\). The source of an extended correlation is the actual native particle–hole propagator. No distribution of long links is included.

The connection to regional statistical information can be obtained without a pair-state approximation. On a finite lattice let \(p_{AB}\) be the density of all measured relative angles. The cross-region term through order \(t^2\) in \(p_{AB}/(p_Ap_B)-1\) is \(4t^2\sum_{e\subset A,f\subset B}Q_{ef}c_ec_f\). Each of the two imaginary-time insertions changes the momentum of at most one register by one. Terms supported wholly on one side cancel against the marginals, and independent angle reversal forbids a sine on either bond. The coefficient follows by integrating against \(c_e c_f\), whose squared norm is \(1/4\) under the uniform-angle measure. The functions are orthogonal for different labelled pairs. Expansion of relative entropy therefore gives the **actual classical half-mutual information** of the measured gain arrays,

\[
\frac{I(c_A:c_B)}{2A_{\rm mat}}
   = t^4\,K(u)+O(t^6),\qquad
K(u)=\frac{1}{A_{\rm mat}}\sum_{e\subset A,f\subset B} Q_{ef}^2.
\]

The symmetry \(t\mapsto-t,\ \theta_e\mapsto\theta_e+\pi\) makes the information even in \(t\). Measuring the cosines is sufficient for this coefficient. The sum of squares comes from orthogonality on the independent reference state; finite-coupling many-body gain information does not generally have this expression.

## Bulk computation

For a positive time \(z\), the Wick contraction is \(\operatorname{tr}[h_e G_+^{ef}(z)h_f G_-^{fe}(z)]\). The kernels are the spatial Fourier transforms of \(P_\pm(k)e^{-E_k z}\) with \(P_\pm=(1\pm H(k)/E_k)/2\). We use primitive translations \((1,1,1),(0,2,0),(0,0,2)\) with counts \((L,L/2,L/2)\), encompassing \(L^3/4\) native BCC stations. These periods generate a cubic material torus of side \(L\). The code resolves the whole native Wilson band with antiperiodic boundary phases, normalizes Fourier kernels per physical station, retains both endpoint terms on every bond, and integrates the imaginary time. The transverse plane has one candidate bond origin per four area units per orientation. The \([100]\) slab symmetry reduces the 16 ordered pairs of orientations to classes with multiplicities \(4,8,4\). The summation includes every transverse displacement, including the direction-dependent correlations between different orientations.

| Equal slab width and gap \(u\) | \(K(u)\), all four ports, \(L=128\) | \(u^2K(u)\) |
|---:|---:|---:|
| 4  | \(3.68093\times10^{-10}\) | \(5.88949\times10^{-9}\) |
| 8  | \(2.23431\times10^{-13}\) | \(1.42996\times10^{-11}\) |
| 12 | \(7.19360\times10^{-16}\) | \(1.03588\times10^{-13}\) |
| 16 | \(1.56148\times10^{-17}\) | \(3.99739\times10^{-15}\) |
| 20 | \(1.56018\times10^{-18}\) | \(6.24073\times10^{-16}\) |
| 24 | \(2.64168\times10^{-19}\) | \(1.52161\times10^{-16}\) |

The tabulated numbers are Taylor coefficients in nats per material area divided by \(t^4\). They are not direct entropies at the nominal coupling. From \(u=4\) to \(8\), the inverse-square test quantity \(u^2K\) falls by a factor of roughly 412. Increasing \(L\) from 96 to 128 changes \(K(8)\) by 0.038% and \(K(16)\) by 4.5% relative to the larger value. The mass control \(m=0.4\) gives \(K(8)=8.4953\times10^{-18}\) on \(L=72\). [All orientations, \(L=128\)](all128.json) · [Volume control](all96.json) · [Massive control](all_massive72.json)

We repeated the test on a cube of side 160 with **1,024,000 native stations**, placing two deep slabs on a ring with a collar of equal thickness at either interface. Each slab contains \(80-u\) material layers, and the information is divided by the combined area of the two equivalent interfaces. At gaps \(4,8,16\) the corresponding per-interface coefficients are \(3.70730\times10^{-10}\), \(2.23475\times10^{-13}\) and \(1.55423\times10^{-17}\). They differ from the corresponding equal-width-and-gap results at that volume by at most 0.72%. From gap 4 to 8 the broad-slab \(u^2K\) falls by a factor of about 415. The result at these distances survives extending both readout regions well beyond the separation. [Deep-slab data and extent controls](all160.json)

At low momentum the constant part of the native Wilson edge vertex cancels against its endpoint counterterms. The surviving massless-sea vertex is a fermion bilinear with one spatial derivative. Its engineering dimension in \(3+1\) dimensions is four. Rescaling the two fermion propagators and two derivatives gives a continuum \(R^{-8}\) connected equal-time edge-energy correlator, up to angular tensor factors. With fixed positive \(\Delta\), the time convolution preserves that leading power at \(R\gg1/\Delta\) for directions where the coefficient is nonzero. Squaring and integrating over two longitudinal coordinates and two transverse relative coordinates then predicts \(u^{4-16}=u^{-12}\) for \(K\) in the scale-separated continuum asymptotics. Corrections include the finite separation of a link's endpoints, the rotor time window, lattice anisotropy and periodic images. The numerical slopes depend on the window. We do not identify a measured universal exponent from these sizes. The free-field scaling argument is consistent with standard stress-tensor correlation dimensions. [Osborn and Petkou](https://arxiv.org/abs/hep-th/9307010)

## Varying the physical gain

An additional empty probe flavour coupled to the same bond measures the RMS gain from its short-time transfer onset. Perturbation theory gives

\[
\langle c_e\rangle=-t\langle h_e\rangle_0/\Delta+O(t^3),\qquad
J_{\mathrm{rms}}
=\sqrt{\langle(1+t c_e)^2\rangle}
=1+t^2\big(\tfrac14-\langle h_e\rangle_0/\Delta\big)+O(t^4).
\]

At zero mass \(\langle h_e\rangle_0=-\overline{E_k}/2\), since the two filled bands each have energy \(-E_k\) and four undirected edges share a station. Different small effective contrasts \(t=gs\) give area and material-separation conversions of order \(t^2\). The gain information itself turns on as \(t^4 K(u)\) with \(K(u)>0\). For a smooth registration average, conversions of area and separation first change this leading term at order \(t^6\). A fixed finite mask gives the same conclusion away from a membership threshold. Thus this gain readout cannot acquire a common positive density near its decoupled limit by conversion of units. Comparing two nonzero amplitude sectors in a weak-coupling family avoids relying on a gain measurement of an inactive rotor at \(s=0\). Resolving arbitrarily close \(s\) requires correspondingly fine amplitude registers, and this test does not prove that the interacting quasiparticle velocity equals the probe-defined RMS gain.

The measured free-band sum gives \(J_{\mathrm{rms}}=1+3.40404816\,t^2+O(t^4)\) at \(L=160\). Eliminating \(t\) then predicts \(I(c_A:c_B)/(2A_{\rm mat})=(J_{\rm rms}-1)^2 K(u)/(3.40404816)^2+O((J_{\rm rms}-1)^3)\) for this family. This is a prediction for an absolutely calibrated gain readout with arbitrarily fine precision.

## Statistical scope and verification

The full excess in the proposed test is \([I(C_A M_A:C_B M_B)-I(M_A:M_B)]/(2A_{\rm mat})\). Direct gain information is an observable of the controllers; it cannot in general be subtracted from the full excess or used as a lower bound for their difference. Even the sign of quantum conditional entropy is a different issue. Entire orthogonal rotor observables and joint matter–controller records are omitted by a gain readout. This result isolates one native statistical mechanism without deciding the full scaling equation, the fate of the nominal finite-coupling bulk ground state, a curvature response, or the value of a gravitational entropy coefficient.

The same- and mixed-orientation imaginary-time kernels agree with independent double sums over occupied and empty states on a small three-dimensional torus. A separate exactly diagonalized two-rotor, two-level ground state with known particle–hole gap yields \(I/(2t^4)=0.230391\) at \(t=0.02\), approaching the analytic coefficient 0.230400. Increasing the number of time quadrature nodes per panel from 8 to 14 changes the one-orientation results by less than \(4\times10^{-7}\) fractionally in the comparison. [Checks and local distance slopes](checks.json) · [One-orientation run with 1,769,472 BCC stations](massless192.json)

Run the scripts from this directory. They use NumPy, SciPy and threadpoolctl, and import the inherited one-bond matrix from the workspace. The larger calculations use several hundred MB of memory.

~~~powershell
python -B angle_bulk.py --side 64 --order 8 --widths 3 4 6 8 10 --out massless64.json
python -B angle_bulk.py --side 64 --order 14 --widths 4 6 8 10 --out time64.json
python -B angle_bulk.py --side 128 --order 8 --widths 4 6 8 10 12 16 20 --extra-gaps 8 16 --out massless128.json
python -B angle_bulk.py --side 192 --order 8 --widths 4 8 12 16 20 24 28 32 40 --out massless192.json
python -B angle_bulk.py --side 80 --mass .4 --order 8 --widths 4 6 8 10 12 --out massive80.json
python -B all_ports.py --side 96 --widths 4 6 8 10 12 16 --out all96.json
python -B all_ports.py --side 128 --widths 4 8 12 16 20 24 --out all128.json
python -B all_ports.py --side 160 --widths 4 8 12 16 20 24 28 --out all160.json
python -B all_ports.py --side 72 --mass .4 --widths 4 6 8 10 12 --out all_massive72.json
python -B check_results.py
~~~
