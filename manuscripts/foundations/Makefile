# Build the manuscript and supplement.  Default engine: tectonic (self-contained).
# Alternative: `make latexmk` with a TeX Live / MiKTeX installation.
all: Quantum_Relational_Theory_Foundations.pdf ../supplements/Quantum_Relational_Theory_Foundations_Supplement.pdf

Quantum_Relational_Theory_Foundations.pdf: main.tex preamble.tex references.bib sections/*.tex appendices/*.tex figures/wp7_summary.pdf
	tectonic -X compile main.tex
	cp main.pdf $@

../supplements/Quantum_Relational_Theory_Foundations_Supplement.pdf: supplement.tex supplement_tables.tex preamble.tex
	tectonic -X compile supplement.tex
	cp supplement.pdf $@

tables:
	python ../../research-history/experiments/07-continuum/make_supplement_tables.py

figures:
	python ../../research-history/experiments/07-continuum/plot_results.py && cp ../../research-history/experiments/07-continuum/figures/wp7_summary.pdf figures/

latexmk:
	latexmk -pdf main.tex && latexmk -pdf supplement.tex

clean:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc *.fls *.fdb_latexmk *.xdv
