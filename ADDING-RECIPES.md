# Adding a recipe

1. Write the recipe in English and Romanian.
2. Add a picture, your own or one you are allowed to use.
3. Build the book and look at the page.

The example below adds `veal-tenderloin` to `random-food`.

## 1. Write the recipe

Make the folder `recipes/random-food/veal-tenderloin/` with two files, `en.tex` and `ro.tex`:

```latex
\begin{recipe}{Title}

\begin{intro}
One or two sentences: what it is and what to eat it with.
\end{intro}

\begin{ingredients}
\ingroup{For the sauce}
\begin{itemize}
  \item 250 g flour
\end{itemize}
\end{ingredients}

\begin{method}
\begin{enumerate}
  \item What to do.
\end{enumerate}
\end{method}

\begin{tips}
Swaps and extras.
\end{tips}

\end{recipe}
```

- Leave out `\ingroup` if there is only one list of ingredients, and the `tips` block if there are none.
- Write `30\%`, not `30%`. A bare `%` hides the rest of the line.
- Write ranges as `2--3` and temperatures as `52\,°C`.
- Keep the same steps and numbers in both languages.

Then add the folder name to its chapter at the bottom of `common.tex`:

```latex
\recipechapter{random-food}{\chrandom}{fajitas, popcorn-chicken, shrimp-pasta, veal-tenderloin}
```

The book builds without a picture too. The recipe gets a plain orange block until you add one.

## 2. Add the picture

Your own photo is always the best choice.

1. Save it as `photo.jpg` in the recipe's folder. It must be a real JPG; iPhone HEIC files have to be exported first.
2. Run the tool. It needs Pillow and numpy (`pip install pillow numpy`).

   ```bash
   python3 tools/twoink.py recipes/random-food/veal-tenderloin/photo.jpg
   ```

3. If the photo is not yours, add its credit (see below).

What works on the page:

- **Shape:** the page shows a wide strip, 210 mm across and usually 70 to 140 mm high, cut from the middle. Put the food in the middle and use a sideways photo.
- **Size:** at least 1000 px wide. More makes no difference, the dots are coarse.
- **Light:** daylight from the side, and clear contrast between food and plate. Dark, flat photos turn to mud.
- **Colour doesn't matter:** everything becomes orange, blue and white. Judge by shape and contrast.
- **Close is better than far:** fill the photo with food, no table settings.

## 3. Finding a photo when you don't have one

Search in this order and stop when something fits.

1. **Wikimedia Commons**, with the tool in this repo:

   ```bash
   python3 tools/find_photos.py "veal tenderloin" "beef tenderloin" "Category:Filet mignon"
   ```

   It writes `build/photos.html`. Open it in a browser to see the photos, their licences and a credit line ready to copy. Categories often give more than words. If it says "failed", wait a few minutes: Commons limits searches.
2. **[Foodiesfeed](https://www.foodiesfeed.com)**. Only photos that name a photographer. Many others say "AI-generated food photography" under the title: skip those.
3. **[StockSnap](https://stocksnap.io)** and **[Burst](https://www.shopify.com/stock-photos)**.
4. **[Unsplash](https://unsplash.com)**, by hand in a browser. It blocks scripts. Skip Unsplash+ and generated pictures.
5. **[Openverse](https://openverse.org)**, which also searches Flickr. Filter by CC0, public domain and CC BY.

How to pick the words:

- Start with the dish, then the cut or shape, then similar dishes. Stay close: for veal, look for beef, not pork. "Veal tenderloin" gave almost nothing, "beef fillet steak" gave a seared fillet with rosemary.
- Try other languages and the local name: `Kalbsfilet`, `pancit`, `pad see ew`.
- Search for the finished dish, not raw ingredients.

Before you use a photo, check all of these on its own page:

- **Licence:** CC0, public domain, CC BY, or the free licence of Unsplash, StockSnap, Burst or Foodiesfeed. Not SA, NC or ND, and nothing from Google Images or recipe blogs.
- **It is real:** it has a named photographer and a date before 2022, or camera data in the file.
- **It is the same dish:** no ingredient in plain sight that the recipe doesn't have.
- **It works in two inks:** make a few candidates with `tools/twoink.py` and compare them before choosing.

### Credit

Add a line to `pictures/credits.tex` for every photo that isn't yours. The tool gives you the line. For other sites:

```latex
\item Photographer, \href{https://link-to-the-photo}{Title of the photo}, Unsplash
```

CC BY photos may only be used with credit. When you replace a photo with your own, delete its line.

### Better photos for the recipes already in the book

| Recipe | Photo now | To replace it, search for |
|--------|-----------|---------------------------|
| Fajitas | Good match | `chicken fajitas`, `Category:Fajitas` |
| Popcorn chicken | Good, no sesame seeds | `karaage`, `popcorn chicken`, `Category:Karaage` |
| Shrimp pasta | Good match | `shrimp fettuccine`, `prawn linguine` |
| Veal tenderloin | Beef fillet with rosemary | `veal tenderloin`, `Category:Veal dishes` |
| Chow mein | Filipino noodles, a few small shrimp | `chow mein`, `lo mein`, `Category:Chow mein` |
| Fried rice | Fried egg on top, no peas | `egg fried rice`, `yangzhou fried rice`, `Category:Fried rice` |
| General Tso | Good match, with broccoli | `General Tso chicken`, `orange chicken` |
| Cheesecake | Good match | `raspberry cheesecake`, `Category:Cheesecakes` |
| Lime cheesecake | Key lime pie | `lime cheesecake`, `no bake cheesecake lime` |
| Sesame bars | Good, no nuts | `sesame brittle`, `pasteli`, `gozinaki`, `Category:Sesame candy` |

## 4. Build and check

```bash
make
```

Look at the new page in both `pdf/book-en.pdf` and `pdf/book-ro.pdf`:

- The text fits on one page. If the picture gets thinner than 40 mm, the build log warns "too long for a page with a picture": shorten the steps.
- The food is not cut off. If it is, crop `photo.jpg` so the food is in the middle and run the tool again.
- The recipe is in the contents and its photo is in the credits.

## Adding a chapter

1. Make the folder `recipes/<category>/` with an upright `chapter.jpg`, at least 1600 px wide and with a calm area at the top for the title. Run `python3 tools/twoink.py recipes/<category>/chapter.jpg`.
2. Add `\newcommand{\chname}{Soups}` to `book-en.tex` and the same with the Romanian name to `book-ro.tex`.
3. Add `\recipechapter{<category>}{\chname}{<recipe>, <recipe>}` to `common.tex`.
