# Build the RMG RT-TDDFT reference manual.
#   make        -> manual.pdf
#   make clean  -> remove auxiliary files
MAIN = manual

all: $(MAIN).pdf

$(MAIN).pdf: $(wildcard *.tex) manual.bib
	latexmk -pdf -interaction=nonstopmode -halt-on-error $(MAIN).tex

clean:
	latexmk -C $(MAIN).tex
	rm -f *.bbl *.run.xml

.PHONY: all clean
