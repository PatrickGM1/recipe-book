# Technical notes (how the book is built)


A small collection of recipes written in LaTeX and built into two separate PDFs, one in English and one in Romanian.

## Building the PDFs

Requires a LaTeX distribution with `pdflatex`, `latexmk` and the Romanian/English `babel` language packs (e.g. TeX Live), plus `make`.

```bash
make        # builds both PDFs
make clean  # removes build/ and pdf/
```

Output:

- `pdf/book-en.pdf` — English
- `pdf/book-ro.pdf` — Romanian

## Project structure

```
recipe-book/
├── book-en.tex          # English title, header and chapter names
├── book-ro.tex          # Romanian title, header and chapter names
├── common.tex           # shared layout + the list of chapters and recipes
├── Makefile
└── recipes/
    └── <category>/
        └── <recipe>/
            ├── en.tex   # English version
            └── ro.tex   # Romanian version
```

Each recipe lives in its own folder with one file per language, so both versions sit side by side and are easy to edit together.

## Adding a recipe

1. Create a folder: `recipes/<category>/<recipe-name>/`.
2. Add `en.tex` and `ro.tex` inside it. Start each with `\section{Title}` and use these headings so recipes look consistent:

   ```latex
   \subsection*{Description}
   \subsection*{Ingredients}
   \subsubsection*{For the ...:}
   \subsection*{Instructions}
   \subsection*{Tips}
   ```

   In Romanian the headings are `Descriere`, `Ingrediente`, `Mod de preparare` and `Sugestii`.
3. Add one line to `common.tex`, under the right chapter:

   ```latex
   \recipe{<category>}{<recipe-name>}
   ```

4. Run `make`.

To add a new chapter, add a `\chapter{...}` in `common.tex` and define its title in both `book-en.tex` and `book-ro.tex`.

---

# Note tehnice (cum se generează cartea)


O mică colecție de rețete scrisă în LaTeX și compilată în două PDF-uri separate, unul în engleză și unul în română.

## Generarea PDF-urilor

Ai nevoie de o distribuție LaTeX cu `pdflatex`, `latexmk` și pachetele de limbă `babel` pentru română/engleză (de exemplu TeX Live), plus `make`.

```bash
make        # generează ambele PDF-uri
make clean  # șterge directoarele build/ și pdf/
```

Rezultat:

- `pdf/book-en.pdf` — engleză
- `pdf/book-ro.pdf` — română

## Structura proiectului

```
recipe-book/
├── book-en.tex          # titlu, antet și nume de capitole în engleză
├── book-ro.tex          # titlu, antet și nume de capitole în română
├── common.tex           # aspect comun + lista de capitole și rețete
├── Makefile
└── recipes/
    └── <categorie>/
        └── <rețetă>/
            ├── en.tex   # versiunea în engleză
            └── ro.tex   # versiunea în română
```

Fiecare rețetă are propriul folder, cu câte un fișier pentru fiecare limbă, astfel că cele două versiuni stau una lângă alta și se editează ușor împreună.

## Adăugarea unei rețete

1. Creează un folder: `recipes/<categorie>/<nume-rețetă>/`.
2. Adaugă `en.tex` și `ro.tex` în el. Începe fiecare fișier cu `\section{Titlu}` și folosește aceleași titluri de secțiune pentru ca rețetele să arate la fel:

   ```latex
   \subsection*{Descriere}
   \subsection*{Ingrediente}
   \subsubsection*{Pentru ...:}
   \subsection*{Mod de preparare}
   \subsection*{Sugestii}
   ```

   În engleză titlurile sunt `Description`, `Ingredients`, `Instructions` și `Tips`.
3. Adaugă o linie în `common.tex`, sub capitolul potrivit:

   ```latex
   \recipe{<categorie>}{<nume-rețetă>}
   ```

4. Rulează `make`.

Pentru un capitol nou, adaugă un `\chapter{...}` în `common.tex` și definește-i titlul atât în `book-en.tex`, cât și în `book-ro.tex`.
