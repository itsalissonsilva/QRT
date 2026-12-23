# Windows build script (tectonic). Run from the paper/ directory.
tectonic -X compile main.tex
Copy-Item main.pdf Quantum_Relational_Theory_Foundations.pdf -Force
tectonic -X compile supplement.tex
Copy-Item supplement.pdf ../supplements/Quantum_Relational_Theory_Foundations_Supplement.pdf -Force
