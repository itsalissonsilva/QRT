# One matter algebra for the thermal and projected-vacuum preparations

The onsite vacuum-band embedding sends \(|m\rangle\) to \(|u_m\rangle_{\rm latch}|m\rangle\). To fix its inverse as an instrument also on thermally populated states outside the vacuum band, take the real onsite cloud eigenvectors with \(\langle u_0|u_1\rangle>0\). Put \(v=(u_1-u_0)/\|u_1-u_0\|\) and \(D_1=I-2vv^\dagger\), with \(D_0=I\). The physical decoder is \(D=\sum_mD_m\otimes|m\rangle\langle m|\) at every retained site. The reported subsystem is the matter register after this unitary and the trace over the latch ports. When the two clouds coincide take both unitaries to be the identity. This fixes the otherwise unspecified action on excitations of the latch cloud. It is an apparatus choice, declared before any comparison with the area or the source.

The measured overlap is 0.98109519. The decoder maps the two conditional clouds into the same latch state to \(1.1\times10^{-15}\), commutes with matter number, and preserves both local dark-frame records to \(4.0\times10^{-14}\). In the projected band it exactly realizes the matter algebra used for the [vacuum calculation](../response/README.md). The same operation can be applied to every thermal state without changing the preparation, source, energy, rods, or flat entropy calibration. Its adjoint sends the usual bare matter algebra to the corresponding dressed algebra of physical observables. For a moving survey the reference is read with exactly the same apparatus and window.

At zero hopping the thermal state and its scalar-source response are block diagonal in each site's occupation. A conditional change of frame before tracing leaves their regional matter states identical. The two onsite calculations agreed to \(1.2\times10^{-16}\). At weak hopping, both endpoints of each bond are decoded in the full 324-state density matrix before taking the appropriate restricted trace. A decoder outside a retained region cancels under that trace. With the positive hopping convention, the isolated bond's modular hopping entry divided by \(t\) at \(t=0.02\) changes from \(-1.154468\) to \(-0.803196\). The detector distinction is measurable in the same thermal state.

The linked calculation uses the exact finite-volume coefficient through \(t^2\) described in the [regional calculation](README.md). The same coefficient applies at this order with real bond signs implementing \(\pi\) flux, since each contributing bond amplitude occurs twice. In scaled balls \(L=12\) at \(t=0.05\), the decoded central modular response was \(-0.141912311\), compared with \(-0.1414001\) for the bare matter register. The unchanged rod calibration predicts \(+0.000356119\) in \(\eta_{\rm port}\delta A|_V\). The completion derivative at fixed mean native energy is the negative of the decoded modular response, by the thermal optimization bound. With this single decoder used for all regions, the nine signed area-balance defects to second order are
\[
 \begin{pmatrix}
 -0.141556 & -0.065363 & -0.063451\\
 -0.128557 & -0.106518 & -0.014677\\
 -0.127759 & -0.009275 & -0.133797
 \end{pmatrix}.
\]
Halving the hopping finite-difference steps changes the extracted Taylor coefficients by less than \(1.5\times10^{-8}\). Omitted terms start at order \(t^4\) on the finite even lattice; a uniform remainder bound at fixed \(t\) and diverging volume has not been established. The exact \(t=0\) limiting absolute defect remains valid with this fixed decoder. [Matched readout implementation](matched.py) · [All numerical records](matched.json)

