# A stress variation invisible to isotropic docking rods

Use the half-filled signed cubic hopping model, with lattice spacing and projected hopping set to one. The source strengthens the native hopping along \(x\) and weakens it along \(y\), with envelope \(f(z)\). The associated local operator \(D=h_x-h_y\) tends to the shear \(T_{xx}-T_{yy}\) at its Dirac nodes, up to the common sign convention for applied strain. It probes an existing directional transformation. The earlier scalar rod price, inferred from the onsite docking probability, is held fixed as a measurement prescription. [Native Hamiltonian and rod](../native-partition/README.md)

### A symmetry result at arbitrary hopping

Interchanging \(x\) and \(y\) reverses \(D\). A gauge change of link signs may accompany the interchange in the cubic \(\pi\)-flux representation. It has no effect on gauge-invariant readings. Planar preparations and magnetic translations in each plane make the response of an onsite scalar a function of \(z\) alone. Thus its expectation at \(+s\) equals its expectation at \(-s\) for a source \(+s f(z) D\). The local clock rate, occupation, scalar rod price, and equally weighted local energy all have zero first derivative. This selection rule holds in a symmetric differentiable preparation with equal transverse twists. It holds also for the interacting bright/docked sector if those symmetries are preserved. A directional readout odd under the interchange can respond at first order. The magnitude of that response below is calculated only in the projected band.

### Direct vacuum calculation

In a Clifford representation let \(h={\bf h}\cdot\boldsymbol\alpha\) with \({\bf h}=2(\cos p_x,\cos p_y,\cos p_z)\). Set \(e=|{\bf h}|\), \({\bf n}={\bf h}/e\), and use primes for \(p+k\hat z\). The vector of the vertex \(D\) is \({\bf d}=(h_x,-h_y,0)\). In these last expressions \(h_i\) denotes a vector component. With positive static susceptibility defined by \(\delta\langle D\rangle=-s\chi_{DD}f\), the per-site response is
\[
 \chi_{DD}(k)=\left\langle
 \frac{(1+{\bf n}\cdot{\bf n}'){\bf d}^2/2
 -({\bf n}\cdot{\bf d})({\bf n}'\cdot{\bf d})}{e+e'}
 \right\rangle_p .
\]
This follows by tracing the occupied and unoccupied projectors with the two hopping vertices. The real mixed energy–shear kernel is odd under \(p_x\leftrightarrow p_y\). For each cubic box we evaluated every longitudinal momentum, applied a compact smooth source of radius \(R\), and averaged the result on a disjoint receiver of the same radius at separation \(3R\). Periods and radii below are in lattice units; the receiver weights sum to one. The measured response given is minus the slope under the positive source.

| Period | Radius | Distant shear susceptibility | \(R^4\) times susceptibility | Upper bound from the tested contact controls |
|---:|---:|---:|---:|---:|
| 64 | 4 | \(5.077\,10^{-6}\) | 0.001300 | \(7.7\,10^{-18}\) |
| 96 | 6 | \(9.522\,10^{-7}\) | 0.001234 | \(1.6\,10^{-17}\) |
| 128 | 8 | \(2.964\,10^{-7}\) | 0.001214 | \(8.0\,10^{-18}\) |
| 160 | 10 | \(1.208\,10^{-7}\) | 0.001208 | \(4.5\,10^{-18}\) |

The last column is the largest absolute signal obtained by replacing the susceptibility by \(1,\widehat k^2,\widehat k^4\); it is a check for leakage of those specific local terms. The largest absolute mixed energy–shear susceptibility over the tested modes is \(1.2\,10^{-19}\) or smaller. The rescaling tests the form expected for a stationary conformal stress response integrated over two infinite transverse directions, with a source width scaling as \(R\). No exponent or amplitude has been fitted. At fixed radius 6, the \(128^3\) and \(160^3\) susceptibilities are \(9.201\,10^{-7}\) and \(9.107\,10^{-7}\).

A separate implementation filled the negative-energy states of the full \(8^3\) real-space matrix at two opposite small source strengths. For the first cosine mode it gave \(\chi_{DD}=0.600597143262\), compared with 0.600597143278 from the projector trace. We also calculated the actual nearest-neighbor reduced covariances along \(x\) and \(y\). In the flat vacuum a signed pair coherence is \(b=\langle e\rangle/12\), and the pair entropy is \(2h_2(1/2+b)\) in nats. Half filling is preserved by the bipartite symmetry. Since the hopping expectation in direction \(x\) is \(-2b_x\), differentiation gives
\[
 \partial_s(S_x-S_y)=-\log\!\left(\frac{1/2+b}{1/2-b}\right)(\chi_{DD} f)(z).
\]
Direct covariance diagonalization gives \(-0.506476997836\) for the cosine at its maximum; the formula gives \(-0.506476997914\). With the finite-box original-energy completion protocol the **maximum conditional** entropy difference has the opposite slope. For the distant receiver at period 160 and radius 10 this predicts \(+1.018\,10^{-7}\). The two oriented links are physical regional receivers. Neither is the tilted conformal ball.

### What a tilted ball would measure

In the continuum with the cone speed set to one, reflection and time reversal allow a static response \(\delta T_{xx}=-\delta T_{yy}=d\), with \(\delta T_{00}=0\) and no energy flux. For unit normals \(u_x,u_y\) boosted at the same speed \(v\) in the two directions, the pointwise energy responses differ by \(2\gamma^2v^2d\). The conformal-ball modular formula therefore predicts a nonzero difference for sufficiently small smooth probe balls contained in a source-free neighborhood with nonzero \(d\). A scalar ansatz reconstructing only \(g_{00}=-N^2\) and \(h_{ij}=J^{-2}\delta_{ij}\) from the onsite scalars has no first-order response anywhere to this source. It cannot reproduce both boosted predictions if this shear belongs to its admissible perturbations and the metric is completely specified by these readouts. We did not construct boosted lattice regions or measure their modular generators. Tensor-sensitive relational prices, additional shift or shear variables, broken symmetry, and a phase with a different allowed family of states fall outside that conclusion.

There is a corresponding continuum selection rule. In a Poincaré-invariant vacuum the noncontact, symmetric two-point kernel of a local Lorentz scalar with a conserved stress tensor can depend only on \(\eta_{\mu\nu}\) and \(p_\mu p_\nu\). Transversality makes it proportional to \(p_\mu p_\nu-p^2\eta_{\mu\nu}\). Tracelessness forces the coefficient to vanish at spacelike \(p\ne0\). This argument does not apply to a tensor component, an operator carrying a specified normal, contact terms or light-cone distributions. It explains why replacing the material clock by a critical Lorentz scalar would leave a problem with conformal stress. A universal gravitational response requires operational access to an appropriate tensor channel. The calculation here does not establish a propagating graviton. [Conformal stress-tensor correlators](https://arxiv.org/abs/hep-th/9307010)

Run \(\texttt{python -B investigations/statistical-mechanics/completion-area/shear.py --write}\) from the workspace root. [Solver](shear.py) · [Complete measurements](shear.json)
