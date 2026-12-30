BOOKS = book-ro book-en

all: $(BOOKS:%=pdf/%.pdf)

pdf/%.pdf: build/%.pdf
	mkdir -p pdf
	cp $< $@

# xdvipdfmx runs inside build/, so link the folders it reads from there
build/%.pdf: %.tex common.tex style.tex $(wildcard pictures/* recipes/*/*.* recipes/*/*/*.*)
	mkdir -p build
	ln -sfn ../fonts ../pictures ../recipes build/
	latexmk -xelatex -interaction=nonstopmode -outdir=build $<

clean:
	rm -rf build pdf

.SECONDARY:
.PHONY: all clean
