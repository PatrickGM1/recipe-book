BOOKS = book-ro book-en

all: $(BOOKS:%=pdf/%.pdf)

pdf/%.pdf: build/%.pdf
	mkdir -p pdf
	cp $< $@

# build/fonts links back to fonts/ because xdvipdfmx runs inside build/
build/%.pdf: %.tex common.tex $(wildcard recipes/*/*/*.tex)
	mkdir -p build
	ln -sfn ../fonts build/fonts
	latexmk -xelatex -interaction=nonstopmode -outdir=build $<

clean:
	rm -rf build pdf

.SECONDARY:
.PHONY: all clean
