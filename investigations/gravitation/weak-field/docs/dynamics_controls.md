# Native force response and source-energy calibration

These controls use the reference Hamiltonian on a separate periodic lattice with \(6^3\) sites, spacing \(a=1\), and \(648\) undirected bonds. The pinned particle costs \(\epsilon=1.5\) and adds \(+gX_0\) to the Hamiltonian with \(g=0.18\). The auxiliary dipole experiment uses a different Hamiltonian specified below. All calculations use microscopic parameters. [Frozen specification](specification.md) · [Executable](../code/time_controls.py) · [Full numerical output](../results/time_controls.json)

## One localized source

Let \(B\) be the oriented edge-by-site incidence matrix and \(D=K_a I+\kappa_a B^TB\). An independent real-space calculation built \(B\) from site neighbours and solved \(D x=-g e_0\) by sparse factorization. The largest sitewise difference against the Fourier displacement was \(2.78\times10^{-17}\), and the largest force residual was \(8.33\times10^{-17}\).

At fixed particle position the source translates the oscillator ground state. The covariance and the zero-point energy of the displacement fluctuations equal those in the reference state. The excess energy at site \(i\), sharing each gradient bond equally between its two ends, is

$$
e_i=\tfrac12 K_a x_i^2+
\tfrac14\kappa_a\sum_{j\sim i}(x_i-x_j)^2+
\delta_{i0}(\epsilon+g x_i).
$$

At the energy minimum, \(\sum_i e_i=\epsilon+g x_0/2\). The direct edge sum gave \(1.4930567120379623\), with \(0.0022043073\) on sites away from the origin. The maximum difference from the source-calibration routine was \(2.71\times10^{-19}\) per site. The calibration determines a conditional source energy profile for the later mixture and includes the static displacement induced by an isolated particle. The held-out observable is the geometry of the prepared spatial mixture. [Source-calibration routine](../code/source.py)

## Sudden and adiabatic switching

With \(H_{\rm drive}=-\sum_i F_i(t) X_i\), the mean coordinate obeys \(M_a\ddot x+D x=F\) exactly. Let \(d_k=K_a+4\kappa_a\sum_j\sin^2(k_j a/2)\) and \(\Omega_k^2=d_k/M_a\). The causal Green function is \(\theta(t)\sin(\Omega_k t)/(M_a\Omega_k)\). A step \(F_k\theta(t)\) from the undisplaced ground state therefore gives \(x_k(t)=(F_k/d_k)(1-\cos\Omega_k t)\).

The real-space integrator applied a step at one site and evolved all coordinates and velocities to \(t=25\). On 151 times, the maximum errors against the mode sum were \(3.06\times10^{-12}\) in position and \(5.23\times10^{-12}\) in velocity. The drive left \(0.006943288\) of excitation energy above the displaced ground state. Its largest relative drift was \(8.78\times10^{-11}\). A local observable can dephase while the closed finite system retains this energy.

For a smooth switch the force was proportional to \(\cos(2\pi i_x/L)\), multiplied by \(s(t)=[1-\cos(\pi t/T)]/2\) on \([0,T]\) and by one thereafter. For this mode write \(v=\pi/T\), \(\Omega=\sqrt{1.25}\), and \(F_0=-g\). During the ramp, convolution with the causal Green function gives

$$
x(t)=\frac{F_0}{2M_a}\left[
\frac{1-\cos\Omega t}{\Omega^2}-
\frac{\cos vt-\cos\Omega t}{\Omega^2-v^2}\right].
$$

After the ramp, the motion is harmonic around \(x_{\rm eq}=F_0/d_k\). If \(T\) spans \(n\) complete natural periods, the residual amplitude divided by \(|x_{\rm eq}|\) is \(1/(4n^2-1)\). The full real-space integration recovered \(1/3\), \(1/15\) and \(1/63\) for \(n=1,2,4\), with maximum absolute error \(7.11\times10^{-13}\) over the next two periods. For general long switching times the residual fraction is bounded by \(v^2/|\Omega^2-v^2|\). Every mode in the reference system has a nonzero gap. A slow preparation thus approaches the static displaced state. A finite switch leaves an oscillating component whose magnitude depends on the protocol.

## Local polarization

Each auxiliary oscillator has \(M_y=1\), \(K_y=4\) and interaction \(+hX_i Y_i\). Write \(z=\omega+i0^+\). Eliminating the \(Y\) coordinate gives the exact retarded response to \(F_X\),

$$
\chi^R_{XX}(k,z)=\left[d_k-M_a z^2-
\frac{h^2}{K_y-M_y z^2}\right]^{-1}.
$$

Allowing \(Y\) to adjust lowers the static stiffness by \(h^2/K_y\). Clamping it at zero restores the bare stiffness. The quadratic minimum is stable for \(d_k K_y>h^2\), satisfied for every \(k\) here. With \(h=0\) the dipole mode has zero \(X\)-weight. At \(h=0.6\) the computed frequencies and oscillator strengths are

| Fourier index | \(d_k\) | Relaxed static stiffness | Frequencies \((\Omega_-,\Omega_+)\) | \(X\)-strengths \((A_-,A_+)\) |
|---|---:|---:|---:|---:|
| \((0,0,0)\) | 1.00 | 0.91 | (0.940452, 2.028682) | (0.964238, 0.035762) |
| \((1,0,0)\) | 1.25 | 1.16 | (1.060562, 2.031061) | (0.958270, 0.041730) |

In the expansion \(\chi_{XX}^R=\sum_{\sigma=\pm} A_\sigma/(\Omega_\sigma^2-z^2)\), the signed residues at positive frequency are \(-A_\sigma/(2\Omega_\sigma)\). The strengths sum to \(1/M_a\). The independent mass-weighted normal-mode decomposition, direct two-by-two inversion and eliminated kernel agreed within \(5.56\times10^{-16}\) at the sampled frequencies in the upper half plane. This example generates a frequency-dependent self-energy with two sharp normal modes. The reference entropy calibration belongs to the Hamiltonian with \(h=0\). Attributing either shifted frequency to curvature entropy would require a separate entropy measurement and a relation identifying that response with the dynamical kernel.
