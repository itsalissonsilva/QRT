# Verification after the directory changes

I checked the reorganized files against the [original import](https://github.com/itsalissonsilva/QRT/commit/4d3e8827c3d090ee2280f2032eec3d854c1b6c20). The original research data, PDFs and packaged submissions retain their contents. I ran the calculations in separate copies because some of the scripts replace their own output files.

## Repeating the checks

Run these commands from the repository root. The first checks local file links, Python syntax, JSON parsing and ZIP integrity. The remaining commands repeat the selected calculations and validate the theory documents.

~~~powershell
python research-history/audits/check_repository.py
python theory/code/reproduce_spectral_geometry.py
python theory/code/reproduce_statistical.py
python theory/code/reproduce_gravity_normalization.py
python theory/code/validate_package.py
~~~

The ten pytest suites passed all 206 tests. The three theory calculations passed 184 assertions. I also ran the study verification scripts, rebuilt the six theory PDFs and compiled the two submission editions of the [revised manuscript](../../manuscripts/geometry-of-relationships/). The submission check compared the text on all 40 pages and verified the embedded fonts and source ZIP.

## Historical integrity checks

The preservation audits read the [historical inputs](../../archive/verification-records/historical-inputs.zip) under their original names. The original work packages refer to files by their paths and byte digests, so moving a link in a document changes its digest even when the calculation is unchanged. The historical audits check the archived inputs. The live calculations use the reorganized files.

The [WP-S2 audit](../working-papers/wp-s2-asymptotic-spectra/code/audit_package.py) reports four differences from its [recorded fingerprints](../working-papers/wp-s2-asymptotic-spectra/sources/BASELINE_MANIFEST.json). I found the same differences in the original import. They concern the WP11 [overview](../working-papers/wp11-constrained-gravity/README.md), [research log](../working-papers/wp11-constrained-gravity/RESEARCH_LOG.md), [gauge equivalence](../working-papers/wp11-constrained-gravity/WP11B_operational_gauge_equivalence.md) and [spectral geometry](../working-papers/wp11-constrained-gravity/WP11E_spectral_modular_geometry.md). The earlier versions were absent from the available packages. I kept the recorded hashes, so this audit still exits with a failure.
