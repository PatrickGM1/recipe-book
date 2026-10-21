BOOKS = book-ro book-en

all: $(BOOKS:%=pdf/%.pdf)

pdf/%.pdf: build/%.pdf
	mkdir -p pdf
	cp $< $@

build/%.pdf: %.tex common.tex $(wildcard recipes/*/*/*.tex)
	latexmk -pdf -interaction=nonstopmode -outdir=build $<

clean:
	rm -rf build pdf

.PHONY: all clean
