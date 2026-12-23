# Positive polar response of the Dirac vacuum to a pair excitation

For a smooth weak fermion particle–hole excitation we obtain a transfer kernel from the physical pair amplitude to the **whole operator** \(\delta |(1-E)PE|\). Its weighted diagonal predicts the entropy response on each cut. Independently, the same prepared state gives a local stress by point splitting. In the null-plane vacuum the equality of these measurements holds pair by pair, before choosing a source shape. The result supplies a spectral calculation that can be applied to a specified microscopic source. Its kernel has no adjustable entropy coefficient.

## Physical state and cut

Use the freely propagating light-front spin components of a \(3+1\)-dimensional Minkowski Dirac field, with finite-energy smooth data and no separate zero-mode algebra. At any transverse position \(y\) both flux-normalized spin components have the negative-Fourier-momentum reference projector on the full affine line. An affine Fourier mode is \(e^{ikv}/\sqrt{2\pi}\). Our one-particle sign convention assigns positive null translation energy to \(k>0\) and fills \(k<0\); complex conjugation of light-front mode functions converts from a conjugate covariance convention. Set \(\hbar=1\). Transverse profiles can have arbitrary smooth transverse momenta and spin. These are characteristic data of the four-dimensional field. For a massive field choose the positive and negative momentum profiles to vanish sufficiently quickly near zero that the complementary null momentum and the energy are finite.

A unitary transfer from an occupied wavepacket \(|h\rangle\) to an empty packet \(|p\rangle\) gives the tangent \(\dot P=\xi|p\rangle\langle h|+\bar\xi|h\rangle\langle p|\). The generator of the one-particle unitary is \(\xi|p\rangle\langle h|-\bar\xi|h\rangle\langle p|\). Its finite-rank implementation is a pure, neutral Fock excitation. A generic spacetime-local quadratic drive has many such amplitudes. In first-order scattering they are the positive–negative energy block of the native interaction in the free interaction picture. The result below applies by superposition. Implementing one prescribed rank-one rotation alone requires a mode-selective drive. Local preparation should instead supply the matrix element of its actual time-dependent Hamiltonian.

On the selected null half-sheet \(v>\gamma(y)\), pull back to flat reference flux coordinates. For a fixed physical cut in this section \(E\) is the projector on the retained half-line, \(X=(1-E)PE\), \(C=EPE\), \(H=|X|\). The vacuum has \(H_s=[2\cosh(\pi s)]^{-1}\) and \(C_s=(1+e^{2\pi s})^{-1}\) in the Mellin modes \(w^{-1/2+is}/\sqrt{2\pi}\). The polar isometry \(W\) is \(i\) times reflection about the cut, since the reflected positive half-line kernel is \(1/[2\pi(u+w)]\). Here \(u=\gamma-v_{\rm left}\), \(w=v_{\rm right}-\gamma\). These facts can be derived by Fourier inversion and the Mellin integral. The independent continuum modular normalization of a relativistic null cut is the boost weight \(2\pi\). [Casini, Testé and Torroba](https://arxiv.org/abs/1703.10656)

## Full positive factor

Write \(p_\pm(s,y)\) for the Mellin transform of \(p(\gamma(y)\pm w,y)\) on \(w>0\). The two signs now label banks. The spin components and transverse labels on the two legs can differ. In matrix notation the actual wavepacket amplitudes determine
\[
 Z=-i(\xi p_- h_+^\dagger+\bar\xi h_-p_+^\dagger).
\]
Since \(X=WH\) at the reference, differentiating \(X^\dagger X\) gives the full kernel, including its off-diagonal boost and transverse entries,
\[
 \boxed{\displaystyle
 \dot H_{ij}=\frac{H_i Z_{ij}+H_j \overline{Z_{ji}}}{H_i+H_j}.}
\]
The real diagonal is \(\operatorname{Re}Z_{ii}\). This calculation uses only matrix elements of a prepared state at a cut. A second route uses \(\dot C=\xi p_+h_+^\dagger+\bar\xi h_+p_+^\dagger\), then \((H_i+H_j)\dot H_{ij}=(1-C_i-C_j)\dot C_{ij}\). Both kernels agree in the numerical calculation, including pairs of modes with different boost frequency. The assertions are on finite spectral windows, or in a wavepacket domain where the formulas and traces exist. The inverse of \(H\) is unbounded on the full line.

## Momentum-resolved statistical weight and physical stress

Consider one term between affine momenta \(k>0\) and \(-l<0\). Absorb the two transverse wavefunction amplitudes and their spin contraction in \(A_\gamma\), along with the physical pair transfer and the phase \(e^{i(k+l)\gamma}\). Keep the factor \(1/(2\pi)\) from the longitudinal Fourier modes explicit. For \(z=1/2-is\), the positive- and negative-bank Mellin amplitudes follow from \(\int_0^\infty w^{z-1}e^{\pm ikw}dw=\Gamma(z)(\mp ik+0)^{-z}\). Consequently, with \(x=\log(k/l)\) and \(|\Gamma(1/2+is)|^2=\pi/\cosh(\pi s)\),
\[
 \boxed{\dot H_{ss}
 =-\frac{\tanh(\pi s)}{2\pi\sqrt{kl}}
       \operatorname{Im}\!\left[A_\gamma e^{isx}\right].}
\]
A plane wave in this formula is an integral kernel, to be smeared into a finite-energy state. A nonzero spectral response can change sign across boost frequencies.

The physical completion hypothesis for a pure first state variation gives \(c=-\delta S_M\) per reference transverse area. Equivalently use this result directly for the negative ordinary entropy variation and verify the completion hypothesis in the chosen preparation. Its fixed modular weight is \(L(s)=2\pi s/\sinh(\pi s)\). Since \(\int e^{isx}/\cosh(\pi s)\,ds=\mathrm{sech}(x/2)\), differentiating that Fourier transform gives
\[
 c=-\int L(s)\dot H_{ss}\,ds
   =\frac{k-l}{(k+l)^2}\operatorname{Re} A_\gamma.
\]
In contrast to a computation using the boost to infer the entropy, this is the weighted positive polar trace computed from the cross correlations alone. For the same state the normal-ordered canonical null stress is the symmetric affine derivative of its two-point kernel. The particle generator acts on the left with \(k\), on the hole with \(-l\). Symmetrizing and adding the conjugate term gives the independent reading
\[
 \delta T_{kk}(\gamma)=\frac{k-l}{2\pi}\operatorname{Re} A_\gamma .
\]
Here \(T_{kk}\) denotes contraction with the null tangent; the \(k\) in \(k-l\) denotes positive affine momentum. Thus \(c''=-2\pi\,\delta T_{kk}\) for each transfer and for their smooth superpositions. Restoring physical units gives \(-2\pi\,\delta T_{kk}/\hbar\). For localized packets \(c,c'\) vanish at the far affine endpoint. The derivation also applies ray by ray to deformed cuts \(\gamma(y)\), with a local derivative of the cut at the chosen transverse label. Outside the quasifree limit connected changes of the higher correlation functions can affect the modular receiver.

## Independent wavepacket test

The two packets have unit-norm affine factors proportional to \([d-i\sigma(v-v_0)]^{-m}\), with \((\sigma,m,d,v_0)=(+,3,0.93,-0.42)\) and \((-,2,1.32,0.29)\). The transverse factors are displaced two-dimensional Gaussians, with different widths, spinors and transverse momenta. The positive support in the respective momentum magnitudes enforces exact particle–hole orthogonality. Their Mellin transforms follow by an elementary beta integral. No light-front spin projection, transverse momentum or mass parameter is adjusted to improve agreement.

At each cut the program evaluates the positive cross correlation in boost frequency. It separately forms the local affine derivatives of both native packets, point-splits the stress, and integrates that stress against the half-line boost. A third calculation integrates the explicit pair kernel in the two momentum magnitudes. It repeats the calculation for 17 cuts at three transverse coordinates and source phases. The full \(\dot H(s,s')\) on sample modes is archived as real and imaginary entries. The numbers are deterministic convergence and consistency checks of the analytic identities. [Solver](spectral_transfer.py) · [All profiles and numerical controls](spectral_transfer.json)

Across the 51 cuts the largest absolute discrepancy between the weighted positive-factor trace and the separately integrated stress was \(7.61\times10^{-13}\). The largest discrepancy in the twice-differentiated focusing equation was \(1.28\times10^{-10}\), for a peak \(2\pi|\delta T_{kk}|=1.83\). Changing the boost quadrature and its window changed the completion by at most \(2.70\times10^{-10}\). Independent double momentum quadrature gave a largest completion difference of \(5.85\times10^{-8}\). These errors characterize numerical evaluation of the free-field calculation.

## What an optical operation can recover

Let \(A\) denote the complete vacuum-to-pair amplitude of an independently specified microscopic source. The positive kernel is now an explicit linear operator applied to \(A\). If an optical experiment in the same phase determines \(A\) on a source-selected subspace, this kernel reconstructs the **full** polar response there. For example, a scalar bilinear drive of a free Dirac field has \(A(p,r)=F(p+r)\bar u(p)v(r)\) up to fixed physical leg factors and phase convention. Measuring its real scalar response throughout spacetime distinguishes the complex positive-energy amplitudes from the negative-energy conjugates. The scalar spectral density is strictly positive above the two-particle threshold. A spacetime optical record proportional to that independently measured scalar on this subspace can therefore recover \(F(q)\) by spectral division wherever the relevant density stays bounded away from zero. All frequencies and transverse records must cover the chosen source band. A single ray does not provide that information.

On unrestricted preparations even a complete singlet geometry will in general lose information about \(\dot H\). For example, in an unbroken flavor-symmetric vacuum, apply the same particle–hole transfer with opposite infinitesimal amplitudes to two identical flavors. Every flavor-singlet metric and stress has zero first expectation variation by symmetry. The two flavor-resolved positive polar kernels are opposite and generically nonzero. Their weighted traces cancel. This distinguishes reconstructing the entire positive factor from reconstructing the particular spectral moment entering the focusing law. The Dirac calculation here supplies the first, statistical side for a known source. The optical scale and the optical source tomography require an independent physical readout.
