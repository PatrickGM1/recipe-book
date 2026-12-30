#!/usr/bin/env python3
"""Search Wikimedia Commons for photos the book is allowed to print.

    python3 tools/find_photos.py "veal tenderloin" "beef tenderloin" "Category:Filet mignon"

Writes build/photos.html with every match, its licence and a credit line to
paste into pictures/credits.tex. Keeps only CC0, public domain and CC BY photos
that are at least 1000 px wide and dated before 2022 (before AI pictures).
Needs only Python.
"""
import html, json, re, sys, time
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


def search(words):
    """All files for a search, or in a category. Returns raw page records."""
    if words.startswith("Category:"):
        how = dict(generator="categorymembers", gcmtitle=words, gcmtype="file", gcmlimit=200)
    else:
        how = dict(generator="search", gsrsearch=words + " filetype:bitmap", gsrnamespace=6, gsrlimit=50)
    ask = dict(how, action="query", format="json", prop="imageinfo", iiprop="url|size|extmetadata",
               iiurlwidth=420, iiextmetadatafilter="LicenseShortName|Artist|DateTimeOriginal")
    req = Request("https://commons.wikimedia.org/w/api.php?" + urlencode(ask), headers={"User-Agent": "picture-search/1.0"})
    with urlopen(req, timeout=30) as r:
        answer = json.load(r)
    if "error" in answer:  # a busy server still answers with status 200
        raise OSError(answer["error"]["info"])
    return answer.get("query", {}).get("pages", {}).values()


def usable(licence, date, width):
    years = [int(y) for y in re.findall(r"\b(?:19|20)\d\d\b", date)]
    return bool(re.match(r"CC0|Public domain|CC BY \d", licence)) and bool(years) and max(years) < 2022 and width >= 1000


def credit(title, author, licence, page):
    tex = lambda s: re.sub(r"([%#&_$])", r"\\\1", s)
    link = re.sub(r"([%#])", r"\\\1", page)
    by = re.match(r"CC BY (\d\.\d)", licence)
    if by and by[1] == "2.0":
        how = r"\ccby, \lblcropped"
    elif by:
        how = r"\href{https://creativecommons.org/licenses/by/" + by[1] + "/}{" + licence + r"}, \lblcropped"
    else:
        how = tex(licence)
    return r"\item " + tex(author) + r", \href{" + link + "}{" + tex(title) + "}, " + how


def main(queries):
    found = {}
    for i, words in enumerate(queries):
        if i:
            time.sleep(5)  # Commons blocks fast searches for a while
        try:
            pages = search(words)
        except OSError as err:
            print(f"{words}: failed, try again in a few minutes ({err})")
            continue
        kept = 0
        for p in pages:
            info = p.get("imageinfo", [{}])[0]
            meta = {k: html.unescape(re.sub("<[^>]+>", "", v["value"])).strip() for k, v in info.get("extmetadata", {}).items()}
            licence, date = meta.get("LicenseShortName", ""), meta.get("DateTimeOriginal", "")
            if usable(licence, date, info.get("width", 0)):
                kept += 1
                title = re.sub(r"^File:|\.\w+$", "", p["title"])
                found[p["title"]] = (info, title, licence, date, credit(title, meta.get("Artist", "?"), licence, info["descriptionurl"]))
        print(f"{words}: {len(pages)} found, {kept} usable")
    out = Path(__file__).resolve().parent.parent / "build" / "photos.html"
    out.parent.mkdir(exist_ok=True)
    e = html.escape
    out.write_text("<!doctype html><meta charset=utf-8><title>Photos</title><style>body{font:14px sans-serif;display:grid;"
                   "grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:24px}img{width:100%}code{font-size:11px;word-break:break-all}</style>"
                   + "".join(f'<div><a href="{e(i["descriptionurl"])}"><img loading=lazy src="{e(i.get("thumburl", i["url"]))}"></a>'
                             f'<p>{e(t)}<br>{i["width"]} x {i["height"]}, {e(l)}, {e(d[:10])}</p><code>{e(c)}</code></div>'
                             for i, t, l, d, c in found.values()), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    assert usable("CC BY 2.0", "2007-10-23", 2816) and usable("CC0", "12 May 2015", 1000)
    assert not usable("CC BY-SA 4.0", "2015", 3000) and not usable("CC BY 2.0", "2023-01-01", 3000) and not usable("CC0", "", 3000)
    main(sys.argv[1:]) if sys.argv[1:] else print(__doc__)
