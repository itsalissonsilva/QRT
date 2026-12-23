# The regional vacuum, its linear response, and probes with separated support

## Constructing the vacuum

We use the massless, four-component, nearest-neighbour Wilson Hamiltonian of the preceding curved lattice experiment. A physical bond carries the hopping at its midpoint, the adjoint bond carries its Hermitian conjugate, and the Wilson onsite term uses the same adjoining strengths. In units of unit Cartesian lattice step and unit signal speed at homogeneous hopping one, the positive-$x$ bond block is $J(i\boldsymbol\alpha\cdot v-r_W\beta)/8$. Here $v$ ranges over the four body diagonals with positive $x$ component and $r_W=1/2$. The stations obey $x=y=z\pmod 2$. The longitudinal boundary condition is antiperiodic and both transverse boundary conditions are periodic. The boundary conditions and spin structure are held fixed in each comparison. [Hamiltonian and implementation](code/vacuum.py) · [Originating lattice model](../../emergent-geometry/curved-geometry/README.md)

For each of the $(T/2)^2$ transverse momenta we diagonalize the Hermitian $4P$-dimensional matrix, filling every negative eigenvector and checking that exactly $2P$ bands are filled. Here the longitudinal box contains one hopping period $P$. Multi-period checks enlarge the longitudinal matrices accordingly. The smallest absolute one-particle eigenvalue is recorded. Transverse inverse Fourier transformation, including the two parity-plane offsets, gives the unmodified vacuum projector between any chosen stations. Restricting both matrix indices to the rod ball gives its full three-dimensional covariance $C_B$. The region contains all transverse momenta. Its one-body modular Hamiltonian is $K_B=\log[(1-C_B)/C_B]$ up to the usual additive constant in Fock space. We specify the occupation cutoff in each numerical record.

Full direct diagonalization on a six-by-six-by-six coordinate torus (54 physical sites) reproduces the mixed-representation projector to a maximum entry error of $3.45\times10^{-15}$. On a 14-site asymmetric subset the generators agree at relative Frobenius error $1.17\times10^{-13}$. Applying the Fermi function to the generator recovers the restricted covariance to $1.12\times10^{-15}$ per entry. [Independent checks](results/vacuum_checks.json)

## First variation at fixed stations

At the flat member of the prescribed family, let $P_-$ be the occupied projector. In the energy basis its exact first variation has only positive–negative blocks, with $(\dot P_-)_{p n}=\dot H_{p n}/(E_n-E_p)$ for $E_p>0>E_n$, together with the Hermitian conjugates. We Fourier-transform and restrict this derivative directly to obtain $\dot C_B$. For occupations $u_i$ the modular derivative in the occupation basis is $\dot K_{ij}=f^{[1]}(u_i,u_j)\dot C_{ij}$ with $f(u)=\log[(1-u)/u]$ and the diagonal divided difference $f'(u)$. This construction uses the microscopic Hamiltonian alone. [Susceptibility code](code/vacuum_checks.py)

For $P=T=32$, $R=4$, the flat rod ball comprises 169 stations. Its occupations lie from $8.216\times10^{-9}$ to $1-8.216\times10^{-9}$, so the $10^{-12}$ regulator affects none of them. The Frobenius norms of $\dot C_B$ and $\dot K_B$ are 0.047802 and 1.45380 per unit profile amplitude. Replacing the analytic derivatives by a central difference at amplitudes $\pm0.01$ changes these two results as matrices by relative errors $2.04\times10^{-6}$ and $1.11\times10^{-5}$. Projection onto the 16 smooth interior spinor probes gives relative derivative error $6.88\times10^{-6}$. [Archive of the matrices, occupations and probes](results/vacuum_linear_response_P32.npz)

On these probes the measured modular derivative has norm 0.271503. The scalar-adjoint trace solution gives 5.47343, and its unit-mean-boundary-slope version gives 1.58862. The corresponding matrix errors divided by the measured norm are 20.1093 and 5.82765. Their Hilbert–Schmidt cosines with the measured derivative are 0.0752 and 0.1090. This checks an infinitesimal change at a specified cutoff and fixed site membership. Digitizing a moving smooth boundary makes the finite mask locally constant at generic radii. Its derivative omits the smooth shape derivative that might survive if the continuum limit were taken first. The reselected finite-amplitude balls in the main comparison address a different order of operations. [Measured and geometric derivatives](results/vacuum_checks.json)

Of the squared Frobenius norm of the full generator derivative, 46.55% connects sites separated by more than one native bond. This weights all spinor and lattice modes, including ultraviolet modes. The compactly supported profiles below test selected separated matrix elements directly.

## Separated interior probes

Place two balls of coordinate radius $0.35(1.3R)$ at $\pm0.52(1.3R)$ along one Cartesian axis. In each, use the normalized scalar envelope $(1-r^2)_+^2$ (with $r$ in units of the probe radius) times each of the four spinors. The recorded supports share neither a station nor a native hopping bond. Every scalar-weighted native Dirac Hamiltonian therefore has exactly zero $4\times4$ cross block for these two probes, for every lapse. The modular operator can give a nonzero block. We report Frobenius norms of the measured blocks.

| Period $P=T$, $R=P/8$ | Flat $x$ | Curved $x$ | Flat $y$ | Curved $y$ |
|---:|---:|---:|---:|---:|
| 24 | 0.19864 | 0.19584 | 0.20973 | 0.20901 |
| 32 | 0.26147 | 0.10771 | 0.28848 | 0.13356 |
| 40 | 0.04940 | 0.05045 | 0.05287 | 0.04334 |

These runs use the independently reselected balls at each $A$. At $P=32$, using the exact fixed-mask derivative at $A=0$ gives $\|\dot K_{LR}\|_F=0.029227$ along $x$ and $0.005254$ along $y$. A response is already present in the homogeneous finite-cutoff generator. Finite mask changes at $P=32$ strongly affect the difference between the flat and reselected curved blocks. The figures establish finite-regulator matrix elements beyond the scalar-local ansatz. They do not determine a nonzero continuum bilocal kernel. [P24](results/separated_P24_T24_Nx1.json) · [P32 with analytic derivative](results/separated_P32_T32_Nx1.json) · [P40](results/separated_P40_T40_Nx1.json)

## Identical ball geometry with a different exterior vacuum

Begin with the actual curved profile $J_*(x)=1.3+0.30[\cos(2\pi x/P)-1]$. Independently add $B[\max(0,-\cos(2\pi x/P))]^4$ to the midpoint links, for $B=0,\pm0.30$. This auxiliary test changes the material outside $|x|\le P/4$. Every path leaving the unchanged slab has accumulated proper length at least $P/(4\times1.3)>R$ before it reaches the modified material: throughout the common slab $J_*\le1.3$. The physical ball, its surrounding collar, its original local rod field, all restricted native Hamiltonian entries, and the Dirichlet geometric lapse coincide in the three runs. We reconstruct a fresh filled-band vacuum in each box. Boundary conditions and box size are matched inside each triplet.

For $P=T=32$, increasing $B$ from zero to $0.30$ changes the covariance on the 137-station ball by $\|\Delta C_B\|_F=1.1330\times10^{-4}$. For the smooth 16-component interior probe space the modular block changes by 0.014088 (the original block has norm 24.6531), and the compressed $e^{-0.05iK_B}$ changes by $7.05\times10^{-4}$. The separated $x$ and $y$ generator blocks change by 0.001413 and 0.000794. The exact interband derivative at $B=0$ gives $\|\partial_B C_B\|_F=0.0004200$, $\|\partial_B K_B\|_F=0.07782$, an interior compression of 0.05424 and a separated $x$ compression of 0.005529. These derivatives are per unit exterior amplitude. The generator change cannot be attributed to a change in the ball's local coefficients. [Matched curved specimens](results/exterior_P32_T32_Nx1.json)

At $P=24$, the interior modular block changes by 0.00897 for a $24^3$ coordinate box. Extending the longitudinal box to two periods and increasing the transverse coordinate period to 32 gives 0.00330 for the same material profile and ball. The corresponding covariance changes are $1.19\times10^{-4}$ and $6.12\times10^{-5}$. The effect thus depends appreciably on the size of the surrounding vacuum. The exterior control shows finite-system dependence on the global state even at identical regional geometry. A regulator-independent or infinite-volume conclusion would need larger boxes and finer resolution. [One-period box](results/exterior_P24_T24_Nx1.json) · [Two-period control](results/exterior_P24_T32_Nx2.json)

## Reproduction

Run these commands from this experiment's directory. The first regenerates the dense-torus check and analytic susceptibilities; execute the separated tests after it.

```powershell
python -B code/vacuum_checks.py
python -B code/nonlocal_checks.py separated --P 24
python -B code/nonlocal_checks.py separated --P 32
python -B code/nonlocal_checks.py separated --P 40
python -B code/nonlocal_checks.py exterior --P 24
python -B code/nonlocal_checks.py exterior --P 24 --T 32 --x-periods 2
python -B code/nonlocal_checks.py exterior --P 32 --derivative
```
