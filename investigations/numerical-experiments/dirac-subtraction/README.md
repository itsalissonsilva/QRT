# Dirac subtraction

The [calculation](reports/QRT_BCC_Dirac_subtraction.md) uses the long wavelength data from the [BCC lattice](../bcc-lattice/). To reproduce the [stored result](data/bcc_dirac_subtraction_test.json) with the supplementary entropy measurements, run the following command from the repository root.

~~~powershell
python investigations/numerical-experiments/dirac-subtraction/code/test_bcc_dirac_subtraction.py --extra-entropy archive/computational-checkpoints/bcc_subtraction_extra_modes.json
~~~
