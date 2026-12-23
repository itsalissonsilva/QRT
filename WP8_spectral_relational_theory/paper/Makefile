all:
	tectonic -X compile main.tex && cp main.pdf Spectral_Foundations_of_Quantum_Relational_Theory.pdf
figure:
	cd ../code && python plot_results.py && cp figures/wp8_summary.pdf ../paper/figures/
latexmk:
	latexmk -pdf main.tex
