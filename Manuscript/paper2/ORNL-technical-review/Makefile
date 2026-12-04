# ORNL technical-review copy of the combined RT-TDDFT manuscript (ACS achemso class, journal=jctcce).
# Requires a TeX Live installation with achemso (tested: TeX Live 2024, achemso 3.13g).
# Build:  make          -> RTTDDFT_Combined_ORNL_Technical_Review.pdf
# Clean:  make clean    -> removes only the auxiliary files of this master.

MASTER = RTTDDFT_Combined_ORNL_Technical_Review
LATEX  = pdflatex -interaction=nonstopmode -halt-on-error -recorder

all: $(MASTER).pdf

$(MASTER).pdf: $(MASTER).tex *.tex references-pap2.bib Figs/*
	$(LATEX) $(MASTER).tex
	bibtex $(MASTER)
	$(LATEX) $(MASTER).tex
	$(LATEX) $(MASTER).tex
	for i in 1 2 3; do grep -q 'Rerun to get' $(MASTER).log || break; $(LATEX) $(MASTER).tex; done

clean:
	rm -f $(MASTER).aux $(MASTER).bbl $(MASTER).blg $(MASTER).log \
	      $(MASTER).out $(MASTER).fls acs-$(MASTER).bib

.PHONY: all clean
