# What a null ray transports about its entanglement partner

There is an explicit common transformation of physical rays and the *polar part* of the exterior correlation. Its positive part supplies a second, measurable piece of data. This distinction can be made before using an equation of motion for curvature.

## Reflection on a real null sheet

Use the propagating spin components of a free Dirac vacuum on a complete affine null plane in \(3+1\) dimensions. Normalize on the one-particle flux Hilbert space \(L^2(dv\,d^2y)\) including spin. Here \(y\) labels the two transverse generator coordinates. Fourier restriction of the vacuum to the sheet fills the negative longitudinal frequencies, independently of transverse momentum. The flux projection removes the momentum prefactor in the anticommutator. After Fourier transformation the kernel of the occupied projector \(P\) is
\[
 \delta^{(2)}(y-y')\left[\tfrac12\delta(v-v')-\tfrac{i}{2\pi}{\rm PV}\frac1{v-v'}\right]\mathbf1_{\rm spin}.
\]
This representation concerns the complete light-front characteristic data in this free-field sector and excludes a separate zero-mode algebra. Physical transverse momenta have not been frozen. The independent affine cuts \(\gamma(y)\) can vary across a transverse surface. [Null quantization and cut modular flow](https://arxiv.org/abs/1703.10656)

For the region \(v>\gamma(y)\), let \(E\) be its projection and \(X=(1-E)PE\). In positive half-line coordinates \(u=\gamma-v,\ w=v'-\gamma\), the cross kernel is \(+i/[2\pi(u+w)]\). The real kernel \(1/(u+w)\) is positive since it is \(\int_0^\infty e^{-b u}e^{-b w}db\). The unitary Mellin transform diagonalizes it with eigenvalues \(\pi/\cosh(\pi s)\), obtained by integrating \(t^{-1/2+is}/(1+t)\). It has trivial kernel and dense range. Consequently the polar partner isometry \(W=X(X^\dagger X)^{-1/2}\), defined by closure, is precisely **\(i\) times affine reflection about the cut on the same ray and spin**. This uses no area coefficient. The inverse of \(X^\dagger X\) is unbounded on the full spectrum; bounded polar decomposition suffices. The two full-line geometric reflections for adjacent cuts compose to the native translation by \(2[\gamma_2(y)-\gamma_1(y)]\), after extending the half-line identifications and removing the constant phase. [Mellin analysis of the Carleman kernel](https://arxiv.org/abs/1511.04683)

## Relation to the optical Jacobi map

Suppose actual lossless high-frequency propagation carries launch labels into a caustic-free cross-section with area \(dA_v={\cal J}(v,y)dA_0\). The independently measured transverse metric and Jacobi map determine \({\cal J}\). Conservation of the fermion flux fixes the map from launch-normalized to physical-area-normalized null data to \(Uf={\cal J}^{-1/2}S f\) at the transported label, with \(S\) the spin transport. The affine coordinate is transported with its clock; any extra reparametrization also requires its longitudinal half-density. If the selected covariance on the sheet is the carried vacuum \(UPU^\dagger\) and the algebra is transported with it, polar decomposition gives \(W_{\rm phys}=UWU^\dagger\). In particular a partner amplitude at \(\gamma-b\) is the reflected amplitude at \(\gamma+b\) times
\[
 i\left[\frac{{\cal J}(\gamma+b,y)}{{\cal J}(\gamma-b,y)}\right]^{1/2}
 S(\gamma-b,y)S(\gamma+b,y)^\dagger .
\]
This is an intertwining identity between the optical and partner maps. The half-density follows from an independent flux law. For a pure pushforward the entire reduced spectrum on the transported receiver is unchanged. Concentrating wave amplitude by this Jacobian alone therefore gives zero first *state* response on that comoving algebra. A physical preparation can also change the occupied projector relative to the transported modes.

## Exactly which change produces entropy

Work first at finite resolution with mixed eigenvalues \(0<\lambda_i<1\) and matched exterior partner modes. Pull a selected pure Gaussian covariance \(P_s\) and the physical receiver back to their reference frame by \(U_s\). Then \(\dot Q=\dot P-[\dot U U^\dagger,P]\) at \(U_0=1\). Use \(C=EPE,\ H=[C(1-C)]^{1/2},\ X=WH\). For the transported cross derivative \(Z=W^\dagger(1-E)\dot Q E\), the part of \(W^\dagger\dot W\) inside the partner range obeys
\[
 H(W^\dagger\dot W)+(W^\dagger\dot W)H=Z-Z^\dagger .
\]
Additional exterior modes allow motion orthogonal to the old range. In the \(C\) eigenbasis, \(\mathrm{Re}\, Z_{ii}=\dot H_{ii}=(1-2\lambda_i)\dot C_{ii}/[2\sqrt{\lambda_i(1-\lambda_i)}]\). Under the pure completion hypotheses \(\dot C_M=-\dot S_M\). Thus
\[
 \dot C_M=-\sum_i
 \frac{2\sqrt{\lambda_i(1-\lambda_i)}}{1-2\lambda_i}
 \log\frac{1-\lambda_i}{\lambda_i}\ \mathrm{Re}\,Z_{ii}.
\]
The continuous coefficient at \(\lambda_i=1/2\) is 2 and the corresponding diagonal \(\dot H_{ii}\) vanishes. Pure edge modes can be treated separately when their weights open only quadratically in a smooth pure variation. This identity concerns a *state* derivative on the pulled-back receiver, including its basis motion. A protocol changing the number of retained modes also has a receiver-change term; a different subtraction must be specified if it is used.

On the vacuum sheet \(\lambda(s)=1/(1+e^{2\pi s})\) and \(H(s)=1/[2\cosh(\pi s)]\). The weight in the last identity is
\[
 \boxed{L(s)=\frac{2\pi s}{\sinh(\pi s)}} .
\]
It is finite at zero. In a finite wavepacket resolution one takes the corresponding spectral trace; a continuum version requires an integrable *vacuum-subtracted* diagonal, not an absolute entropy of a local algebra. The formula specifies an interference measurement between the modes of the cut and their reflected partners. Pure changes of basis and physical changes of cross-cut occupation can be distinguished without fitting entropy to any determinant.

For orthogonal disjoint transverse patches the reference restricted covariance is block diagonal. The first entropy derivative of their join is the sum of their individual derivatives even when \(\dot Q\) has cross-patch entries. At a full-rank reference these entries can contribute to the second derivative. The null-plane valuation and additivity of geometric area then extend an independently established local density identity. In a finite instrument with nonorthogonal output modes one must first form the joint CAR Gram. The same linear formula evaluated on the actual join retains that distinction.

## Independent finite-matrix check

We integrated the cross-cut Carleman kernel in log-affine coordinates and constructed the pure reference on four transverse bins, two spin components and five boost frequencies per component. Off-diagonal Gaussian perturbations and simultaneous rotations of both detector banks test the polar derivative and the weighted trace against centered differences of exact reduced entropies. This is a check of the identities, not a simulation of an interacting gravitational vacuum. [Code](weights.py) · [Data](weights.json)

The narrow extra operator input for a vacuum of this type is that the real weighted change of the cross correlations, including any physical change of receiver, is generated by the same operation that dilates a proper transverse ray bundle. The exact reflection law fixes the phase and location of each partner. It leaves the real spectral weight in this last measurement to the microscopic dynamics. The exchange example in this package fixes such a weight by a Gaussian identity on an explicit physical source class. [Exchange example](../partner/README.md)
