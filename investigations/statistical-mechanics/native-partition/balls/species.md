# Two physical carrier species sharing one geometry

To test whether physical energy specifies a unique rod response, put two fermionic orbital flavors on each native latch pair. Both can be occupied; the four Fock states have occupations \((0,0),(0,1),(1,0),(1,1)\). The onsite Hamiltonian is
\[
 H=H_{\rm latch}+\sum_{f=1,2}e_f,\qquad e_f=(1+0.30 n_b)(\Delta_f+0.40n_a)m_f .
\]
The spatial and temporal gains, mixing amplitudes, open qubit frame, pooled spatial rod, bath temperature \(\beta=1\), and both chemical potentials \(\mu_f=0\) are fixed. In the subspace with the second species absent this Hamiltonian reduces exactly to the original 18-state cell for every \(\Delta_2\). All measurements here are at \(t=0\); the native coupling of both matter occupations to the same coherent latches remains active.

Couple an ordinary local source to the species energy, \(+s\sum_i f_i e_{\alpha,i}\), with \(\sum_i f_i=0\) over the periodic ensemble. At the translation-invariant reference this produces zero linear change in the global mean energy or total occupation. Compare the response of the spatial rod \(j=-\delta p_a/(2-p_a)\) to the change in the **total** retained matter energy \(e=e_1+e_2\), measured even when only one flavor is sourced. In units of the common flat reference cell within each comparison, the latter is the background-subtracted density. We also evaluated the un-subtracted density per proper volume, whose derivative includes \(3\langle e\rangle\,j\). This second prescription keeps the volume response of an existing thermal energy density. Both maintain the species comparison at a common reference.

| Gaps | Source | \(\delta j\) | \(\delta\langle e_1+e_2\rangle\) | \(\delta j/\delta\rho_{\rm sub}\) | \(\delta j/\delta\rho_{\rm raw}\) |
|---|---|---:|---:|---:|---:|
| 0.70, 0.70 | Flavor 1 | +0.0035272 | −0.1503766 | −0.0234559 | −0.0243004 |
| 0.70, 0.70 | Flavor 2 | +0.0035272 | −0.1503766 | −0.0234559 | −0.0243004 |
| 0.70, 0.70 | Equal coherent superposition | +0.0035272 | −0.1503766 | −0.0234559 | −0.0243004 |
| 0.70, 1.40 | Flavor 1 | +0.0036444 | −0.1508943 | −0.0241518 | −0.0250843 |
| 0.70, 1.40 | Flavor 2 | −0.0026619 | −0.3470002 | +0.0076711 | +0.0075816 |

For equal gaps the thermal Hamiltonian has exact SU(2) flavor symmetry, so the identical response persists for arbitrary flavor orientations. For unequal gaps both species are present in the *same* state, with mean occupations \(0.30237\) and \(0.17253\). The microscopic coupling to both latches is unchanged. Increasing the local coefficient of the energy of either species lowers the measured total matter energy, but closes the rod more often for the second flavor and less often for the first. The sign change is already present in the native energy–closure covariance. Neither the port's entropy calibration nor a fit entered this calculation.

The derivative is the Kubo thermal derivative of the full \(36\times36\) cell. Independently applying a source \(+s n_a\) to the closure and measuring \(e_\alpha\) gave the same mixed susceptibility as sourcing \(e_\alpha\) and measuring \(n_a\), to \(1.4\times10^{-17}\). Separate finite differences reproduced the full density-matrix tangents to \(3.7\times10^{-11}\). In the onsite limit these local response ratios hold for every nonzero Fourier wavevector. Their inferred \(1/k^2\) residues tend to zero; the sign comparison concerns the finite static response. This test exhibits flavor universality when there is a physical internal symmetry and its failure for thermodynamically distinct carriers. [Implementation](species.py) · [Raw measurements](species.json)

