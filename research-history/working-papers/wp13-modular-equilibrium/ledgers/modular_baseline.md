# WP13D inherited baseline and implementation ledger

28 November 2026. All inherited packages were preserved. Full-file reading is distinct from executing code. This workstream continues the same agent's WP12 audit; completed reads are retained rather than falsely described as fresh rereads.

## Retained complete baseline reads

The [WP12 complete ledger](../../wp12-entanglement-equilibrium/ledgers/modular_baseline.md) records full report reads of WP3C; WP4D/E; WP5C–G; all seven WP6 reports; all seven WP7 reports; WP10C/D/F/G/H and final synthesis; WP11E/F/G/H, current SIGN_AUDIT and WP11_0_WP10_corrections. It also records all 56 Python files under research-history/experiments/04-locality/5/6/7 and WP10/code, including helpers, tests and plots, plus the complete corrected WP11 common-measure audit and tests. Those reads remain the baseline; no old script was imported or executed in this WP13 workstream.

| Specifically relevant retained report | Consequence carried into WP13D |
|---|---|
| WP5C, dynamical algebras/modular spacetime | Common-standard expectation obstruction; finite covariance fits do not prove a proper inclusion; standardness requires the actual common representation. |
| WP6A, quantitative equilibrium obstruction | Exact functional-norm coefficient, normalized preparation target, fixed-inclusion positive gap, automatic normality and changing-system convergence hypotheses. |
| WP6C, vacuum correlations/recoverability/locality | Reeh–Schlieder is qualitative; preparation norm/energy and recovery are separate; recovery of a state is not a vacuum-preserving conditional expectation. |
| WP6D, modular and alternative spacetime reconstruction | Continuum domains, multiple algebra positions, supplied ports/time in quantum walks, and limitations of finite fits. |
| WP10C, spectral/modular unification | Propagation and impedance are distinct; optical speed does not determine the covariance/modular kernel; conformal metric, scale and volume must be compared on common data. |
| WP11E, spectral/modular geometry | Spectral physical fiber and supplied chart/operator scope remain explicit; modular agreement is not asserted from speed alone. |
| WP12G, modular geometry/holography (authored and checked in preceding task) | Regional centres and reference state matter; finite first law is not equilibrium; interval fermion calibration is not a \(3+1\) ball theorem; Berry holonomy need not be spatial curvature. |
| WP12I, induced consistency (authored and checked in preceding task) | Shared measure and \(\hbar\) conventions matter; gravitational couplings require independent identifications; the corrected WP11 sign audit is binding. |

## Additional full reads for WP13D

1. The relevant D1–D5 portion of the new user request was read completely after an initial whole-attachment output truncated unrelated middle sections. This ledger does not claim that the initial truncated output was a complete request read.
2. **research-history/audits/WP4B_emergent_locality_time_spacetime.md** was read completely, with the truncated end of one tool output recovered by a bounded tail read. This adds the original modular sign/domain discussion, missing provenance of old lattice-fit JSON, massive rapidity control, stronger cyclicity definition, and explicit four-dimensional access limitation. Its common-core and bounded-generator arguments were independently checked in D.
3. **research-history/audits/WP5C_dynamical_algebras_modular_spacetime.md** was reread completely for this workstream's transition.
4. **research-history/audits/WP6A_quantitative_equilibrium_obstruction.md** was reread completely. D5's normalized target has one power of \(a\), while the unnormalized target bound has \(a(a-d)\); the report preserves this distinction.
5. **WP12.../ledgers/modular_baseline.md** was reread completely to verify exact earlier coverage and avoid counting the 56 implementation reads twice.
6. **WP13.../code/modular_continuum.py**, newly authored here, was read in full and inspected after the first numerical run. A tautological tensor subtraction was replaced with separately applied factor translations on an entangled coefficient matrix before finalizing the test.

Primary-paper inspection depths are recorded separately in [modular_sources.md](modular_sources.md). Accessing a primary PDF does not by itself count as reading its entire text.

## New implementation and executions

**code/modular_continuum.py** independently implements the supplied current-net rapidity regulator, compact generator-core packets, compactly localized current smearings, full finite modular products, derived log-difference generator and its exponential, opposite-chiral covariance, tensor-factor cross-translation check, and product/correlated finite cyclicity controls.

The final run passed **14 assertions** at four resolutions. Data files are **data/modular_continuum.json** and **data/modular_finite_obstruction.json**. There is no eigenvalue clipping, fitted \(2\pi\), postselected favorable generator spectrum, or imported old modular script. Negative global eigenvalues of the regulated generator are retained and reported. The one-particle positivity theorem is not misattributed to its finite matrices.

The physical continuum is supplied rather than reconstructed: the rapidity coordinate, positive-energy current standard pair, interval support, vacuum and tensor product of chiral sectors are explicit inputs. Parent-owned Gaussian lattice tomography is separate and cannot acquire a proven scaling limit from these tests.

## Independent cross-review requested after D completion

WP13E and WP13G were read completely after they were written by the parent workstream. E1–E4 and G3 were independently checked: the two integrations by parts, area/volume factors, adjoint-defect boundary term, radial uniqueness argument, the two vanishing polynomial moments, normalized second moment \(\ell^2/14\), and the Fourier-kernel small-momentum expansion are consistent. The lapse moment null direction deliberately has nonzero boundary value; E2's full-boundary qualification is therefore necessary. Full-column-rank lapse identifiability is conditional on the stated model space and residual control, not an assertion about an arbitrary unknown residual. Findings were reported to the parent without editing its files.
