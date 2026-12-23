# Transporting an encoded qubit with the modular generator of a fermion chain

Two packets move in opposite directions under a regional modular unitary calculated from the microscopic ground state. Their positions follow the expected conformal trajectories. A detector that successfully receives a packet acquires one Bell pair of fixed spectral price. Its probability of receiving that pair changes strongly during the same flow. These are three independently defined observables in one preparation and readout protocol. [Numerical experiment](../code/chiral_delivery.py) · [High-precision calculation](../code/precision_check.py)

## Reference state and physical intervention

Take two independent flavours of a nearest-neighbour hopping chain, each with Hamiltonian $H=-\tfrac12\sum_j(c_j^\dagger c_{j+1}+\mathrm{h.c.})$ on the infinite line. Use a site basis with spacing one, a filled Fermi sea at half filling, and an interval $B$ of $N$ consecutive sites. Both the lattice factorization and the equilibrium state are inputs. The Fermi velocity is one in hopping-time units. The restriction of the ground-state covariance for each flavour is

$$
C_{ij}=\frac{\sin(\pi(i-j)/2)}{\pi(i-j)},\qquad C_{ii}=\frac12 .
$$

The regional state is faithful for finite $N$. A Gaussian state's one-body modular generator is $h=\log[(1-C)/C]$. The many-body $K_B$ is the sum over flavours of $c^\dagger h c$ plus a constant. For the request's Heisenberg convention the active unitary on a preparation is $U_s=e^{-isK_B}$. This calculation uses every matrix element of $h$. The conformal prediction enters only when the trajectories are compared. [Peschel, reduced density matrices from correlations](https://arxiv.org/abs/cond-mat/0212631) · [Eisler, Tonni and Peschel, continuum limit of the interval generator](https://arxiv.org/abs/1902.04474)

To measure its action, prepare an independent probe in the **same regional Hilbert space** with a single particle, encoding a qubit in its two flavours and entangling that qubit with an external reference. The probe has an empty regional background before injection. This intervention is distinct from observing the stationary Fermi sea. Apply the Gaussian modular unitary to both flavours and read out particle presence in the right half of $B$. Physically synthesizing this intervention would require phase and hopping controls to implement the reconstructed single-particle unitary, for instance through successive two-mode rotations. The computation assumes that control for the diagnostic. Ordinary time evolution under the uniform hopping Hamiltonian has a different generator. There was no laboratory implementation.

For each chirality prepare $\psi_j\propto\exp[-(x_j-x_0)^2/(4d^2)]e^{\pm i\pi x_j/2}$, with $x_j=j+1/2$. The right-moving packet starts at $x_0/N=0.40$ with $d/N=0.09$. The left-moving packet starts at 0.55 with width 0.10. Their centres and widths are deliberately different, so reflection symmetry alone cannot enforce a constant product. Each preparation evolves separately. The detector, reference state and modular generator stay fixed throughout.

## What should scale?

For the vacuum conformal interval, the continuum characteristic velocity on each null ray in these units is $dx/ds=\pm2\pi x(N-x)/N$. Integrating gives a translation of $z=\ln[x/(N-x)]$ by $\pm2\pi s$. This is a prediction for an interval **coordinate**. The same translation holds for the mean of $z$ if a packet distribution is carried along those characteristics. Accordingly we measure $Z_\pm(s)=\sum_j|\psi_{\pm,j}(s)|^2z_j$ and compare its displacement to that prediction. The corresponding coordinate scale factor is $\exp[Z_\pm(s)-Z_\pm(0)]$. These coordinates use the supplied site positions. Their product for two prepared packets is a diagnostic of reciprocal transport on an interval. It has not been identified with the squared separation of two physical events.

The detector instead asks whether the encoded particle lies in its fixed right half $D$. Its success probability is $p_\pm=\sum_{j\in D}|\psi_{\pm,j}(s)|^2$. Conditioned on success, the two flavours share the same normalized spatial envelope and the reference–flavour state is exactly a Bell pair. The normalized bipartite tensor spectrum thus prices the delivered pure payload at $\log_2 2=1$ bit. Repeating the specified heralded protocol takes $1/p_\pm$ attempts per success on average. For either chirality, the pure premeasurement state's Schmidt weights across **detector versus its complement and the reference** are $1-p_\pm,p_\pm/2,p_\pm/2$. Its ordinary bipartite log-rank price is $\log_2 3$ whenever $0<p_\pm<1$. This rank counts the ordinary tensor resource on the chosen cut. The instrument uses a number-preserving herald, and the ordinary rank formula by itself makes no assertion about tasks with local particle-number superselection.

## Absolute comparison

The main comparison uses 48 sites and diagonalizes the covariance with 80-decimal-digit arithmetic, retaining every mode. The smallest occupation is $1.03\times10^{-35}$. Transformations and detector expectations after extracting the modular eigenvalues are evaluated in double precision. At $s=0.12$ the continuum trajectory predicts $\Delta Z_\pm=\pm0.75398224$. [High-precision results](../results/precision_check.json)

| Observable | Right-moving preparation | Left-moving preparation |
|---|---:|---:|
| Measured $\Delta Z$ | +0.750855 | −0.751201 |
| Continuum $\Delta Z$ | +0.753982 | −0.753982 |
| Initial probability of delivering the Bell pair | 0.132726 | 0.691781 |
| Final probability of delivering the Bell pair | 0.811820 | 0.096871 |
| Spectral price per successfully delivered pair | 1 bit | 1 bit |

The product of the coordinate scale factors is 0.999654. The product of the two delivery probabilities, divided by its initial value, is 0.856506. At $s=-0.12$ those two normalized products are 1.001294 and 0.009316. The individual coordinate displacements as well as the products were checked across seven modular times. A fixed quantity, an approximately boost-covariant coordinate and an instrument-dependent success probability can be read out in the same calculation. Only the coordinate shows the proposed nontrivial reciprocal scaling here.

## Lattice and precision checks

For $N=48,96,192$ a second implementation diagonalizes the covariance in double precision and clips occupations to $[10^{-12},1-10^{-12}]$ before taking logarithms. The coordinates of the detectors, packet widths and centres are held fixed as fractions of interval size. At $s=0.12$ the resulting right-moving displacements are 0.749681, 0.751830 and 0.752357. The left-moving values are −0.750645, −0.752636 and −0.753128. Changing the clipping threshold to $10^{-9}$ at 192 sites gives +0.742083 and −0.746737. The clipped modes have small but measurable probe weight. The unclipped 48-site calculation supports the qualitative separation of the three observables independently of that numerical prescription. The larger runs are finite-resolution checks and supply no exact continuum extrapolation for the delivery probabilities. [Resolution controls](../results/chiral_delivery.json)

Whether an independently priced **endpoint service** can scale like the measured coordinates is a further physical question. This model tests one fixed detector and one specified payload. The detector does not count a translation-invariant cost per segment. [Conditions for an interval price](null_scaling.md)
