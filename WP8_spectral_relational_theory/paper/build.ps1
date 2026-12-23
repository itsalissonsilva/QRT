# Build with tectonic (self-contained). Run from this directory.
tectonic -X compile main.tex
Copy-Item main.pdf Spectral_Foundations_of_Quantum_Relational_Theory.pdf -Force
