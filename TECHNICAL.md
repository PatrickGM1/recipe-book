# Technical notes

The book is LaTeX, built with XeLaTeX into two PDFs (English and Romanian). To add a recipe or a picture, see [ADDING-RECIPES.md](ADDING-RECIPES.md).

## Building

Needs `xelatex`, `latexmk`, `make`, the `romanian` and `english` babel languages (TeX Live) installed. All fonts are bundled in `fonts/` (Open Font License, texts next to them).

```bash
make        # builds build/ and copies the PDFs to pdf/
make clean  # removes build/ and pdf/
```

Output: `pdf/book-en.pdf` and `pdf/book-ro.pdf`.

## Layout of the repo

```
book-en.tex / book-ro.tex   language, title, chapter names
common.tex                  shared pieces, and the list of chapters and recipes
style.tex                   the look: fonts, colours, page layouts
pictures/                   cover picture and picture credits
recipes/<category>/         chapter picture
recipes/<category>/<name>/  one recipe: en.tex, ro.tex, photo.jpg, photo-twoink.png
tools/twoink.py             turns photos into the orange and blue dots the book prints
tools/find_photos.py        searches for photos the book may use
fonts/                      bundled fonts
```

The book prints only the `-twoink.png` files. The `.jpg` next to each one is the photo it was made from.

## Changing the look

Everything is in `style.tex`. The two ink colours are there and also at the top of `tools/twoink.py`; change both, then run the tool again.
