"""Prepare a portable PDF with links to the exact evidence used in the paper."""
import hashlib
import importlib.util
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from urllib.parse import quote, unquote, urlsplit

from reading_copy import render_paper

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper/the-masters-tools.md"
PDF = PAPER.with_suffix(".pdf")
PAGE_BREAK = "<!-- page break -->"
BLANK_NOTICE = "[This Page is Intentionally Left Blank]"
BLANK_PAGE = "<!-- blank page -->"
LINK = re.compile(r"\]\(([^()\s]+)\)")
REPOSITORY = (ROOT / "references/repository").read_text().strip()
if not re.fullmatch(r"[A-Za-z0-9-]+/(?!\.{1,2}$)[A-Za-z0-9._-]+", REPOSITORY):
    raise ValueError("Expected a GitHub owner/repository in references/repository.")
REV = (ROOT / "references/edition").read_text().strip()
if not re.fullmatch("[0-9a-f]{40}", REV):
    raise ValueError("Expected a full commit for the accompanying calculations.")


def published(target):
    url = urlsplit(target)
    if url.scheme in {"https", "http"}:
        return target
    if url.scheme or url.netloc or url.query or not url.path:
        raise ValueError(f"Unexpected manuscript link {target}")
    file = (PAPER.parent / unquote(url.path)).resolve(strict=True)
    path = quote(file.relative_to(ROOT).as_posix())
    fragment = "#" + url.fragment if url.fragment else ""
    return f"https://github.com/{REPOSITORY}/blob/{REV}/{path}{fragment}"


def fonts():
    # The typesetter requests four TrueType faces by file name.
    dirs = [Path("/usr/share/fonts/truetype/dejavu"), Path("/Library/Fonts")]
    package = importlib.util.find_spec("matplotlib")
    if package and package.origin:
        dirs.insert(0, Path(package.origin).parent / "mpl-data/fonts/ttf")
    for directory in dirs:
        if all((directory / f"DejaVuSansMono{face}.ttf").is_file()
               for face in ["", "-Bold", "-Oblique", "-BoldOblique"]):
            for key in ("TTFONTS", "OPENTYPEFONTS"):
                os.environ[key] = str(directory) + os.pathsep + os.environ.get(key, "")
            break


def prepare_pages(text):
    """Keep a blank leaf through TeX's page break and suppress its folio."""
    pages = text.split(PAGE_BREAK)
    for i, page in enumerate(pages):
        content = page.strip()
        if content not in (BLANK_NOTICE, BLANK_PAGE):
            continue
        layout = r"\thispagestyle{empty}\null"
        if content == BLANK_NOTICE:
            layout += r"\vfill\centerline{" + content + r"}\vfill\null"
        pages[i] = "\n\n~~~{=latex}\n" + layout + "\n~~~\n\n"
    return PAGE_BREAK.join(pages)


def contents(book, index_length):
    """Group lettered descendants with their numbered section, in reading order."""
    from print_index import tex

    def entry(key, last):
        part = book[key]
        title = re.search(r"^## (?:\d+\. )?(.+)$", part.text, re.M)[1]
        title = "".join(r"\st{" + tex(s) + "}" if i % 2 else tex(s)
                        for i, s in enumerate(title.split("~~")))
        title = "~".join(title.rsplit(" ", 1))
        number = key if key.isdigit() else ""
        return line(number, title, part.page, last)

    def line(number, title, start, last):
        extent = str(start) if start == last else f"{start}--{last}"
        return rf"\entry{{{number}}}{{{title}}}{{\hyperlink{{page.{start}}}{{{extent}}}}}"

    def column(rows):
        return r"\vtop{\hsize=\dimexpr.5\linewidth-1em\relax" + "\n" + "\n".join(rows) + "}"

    left = [entry("foreword", book["key"].page), entry("queen", book["queen"].page)]
    right = []
    for key in book:
        if key.isdigit():
            last = max(p.page for label, p in book.items() if re.match(key + r"(?!\d)", label))
            (left if int(key) <= 25 else right).append(entry(key, last))
    right.extend(entry(k, book[k].page) for k in ("end", "thanks"))
    last = book["thanks"].page
    right.append(line("", "Subject index", last+1, last+index_length))
    layout = r"""
\begingroup
\newcommand{\entry}[3]{\hbox to\hsize{\setbox0=\hbox{#3}%
  \makebox[1.5em][r]{#1}\hskip.7em%
  \vtop{\hsize=\dimexpr\hsize-3em-\wd0\relax\parindent=0pt\raggedright
        \hyphenpenalty=10000\strut #2\strut\par}\hfil\box0}\vskip .27\baselineskip}
\noindent\hbox to\linewidth{"""
    layout += column(left) + r"\hfil" + column(right) + r"}\par\endgroup"
    return "## Contents\n\n~~~{=latex}\n" + layout + "\n~~~"


def main():
    sys.path.insert(0, str(ROOT / "index"))
    from catalogue import CONTENTS, HERE, load
    from print_index import index_pages, index_text
    fonts()
    text = LINK.sub(lambda m: "](" + published(m[1]) + ")", PAPER.read_text(encoding="utf-8"))
    book, items, see = load()
    pages = index_pages(book, items, see)
    text = text.replace(CONTENTS, contents(book, len(pages)))
    text += "\n\n" + PAGE_BREAK + "\n\n" + index_text(pages)
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / PAPER.name
        source.write_text(prepare_pages(text), encoding="utf-8")
        data = render_paper(source)
    PDF.write_bytes(data)
    files = [PAPER, PDF, ROOT / "references/repository", ROOT / "references/edition",
             ROOT / "scripts/reading_copy.py",
             Path(__file__).resolve(), HERE / "print_index.py", HERE / "catalogue.py",
             HERE / "links.psv", *sorted((HERE / "cells").glob("*.psv"))]
    PAPER.with_name("edition.sha256").write_text("".join(
        f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(ROOT)}\n" for f in files
    ), encoding="utf-8")
    print(f"Wrote {PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
