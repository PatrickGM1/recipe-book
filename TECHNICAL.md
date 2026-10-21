# Technical notes

The book is LaTeX, built with XeLaTeX into two PDFs (English and Romanian).

## Building

Needs `xelatex`, `latexmk`, `make`, the `romanian` and `english` babel languages (TeX Live) and the Lato font installed. EB Garamond is bundled in `fonts/`.

```bash
make        # builds build/ and copies the PDFs to pdf/
make clean  # removes build/ and pdf/
```

Output: `pdf/book-en.pdf` and `pdf/book-ro.pdf`.

## Layout of the repo

```
book-en.tex / book-ro.tex   language, title, header, chapter names, recipe labels
common.tex                  design, and the list of chapters and recipes
fonts/                      EB Garamond
recipes/<category>/<recipe>/en.tex, ro.tex
```

## Adding a recipe

1. Create `recipes/<category>/<name>/` with `en.tex` and `ro.tex`.
2. Write each file like this (the ingredients block must come before the method block, tips are optional):

   ```latex
   \begin{recipe}{Title}

   \begin{intro}
   One or two sentences.
   \end{intro}

   \begin{ingredients}
   \ingroup{For the base}
   \begin{itemize}
     \item 250 g flour
   \end{itemize}
   \end{ingredients}

   \begin{method}
   \begin{enumerate}
     \item \textbf{Step name:} What to do.
   \end{enumerate}
   \end{method}

   \begin{tips}
   Optional notes.
   \end{tips}

   \end{recipe}
   ```

3. Add `\includerecipe{<category>}{<name>}` to `common.tex` under the right chapter.
4. Run `make`.

Each recipe starts on a new page. If one runs past a page it flows onto the next, so check the PDF.

New chapter: add a `\chapter{\chname}` in `common.tex` and define `\chname` in both `book-en.tex` and `book-ro.tex`.

The recipe headings (Ingredients, Instructions, Tips) come from `\lblingredients`, `\lblmethod` and `\lbltips` in the two `book-*.tex` files, so the recipe files don't repeat them.
