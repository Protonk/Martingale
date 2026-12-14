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
    return f"https://github.com/Protonk/Martingale/blob/{REV}/{path}{fragment}"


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


def main():
    sys.path.insert(0, str(ROOT / "index"))
    from catalogue import HERE, load
    from print_index import index_text
    fonts()
    text = LINK.sub(lambda m: "](" + published(m[1]) + ")", PAPER.read_text(encoding="utf-8"))
    # Preserve the author's last leaf. Index addresses count the manuscript alone.
    text += "\n\n" + PAGE_BREAK + "\n\n" + index_text(*load(), internal=True)
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / PAPER.name
        source.write_text(prepare_pages(text), encoding="utf-8")
        data = render_paper(source)
    PDF.write_bytes(data)
    files = [PAPER, PDF, ROOT / "references/edition", ROOT / "scripts/reading_copy.py",
             Path(__file__).resolve(), HERE / "print_index.py", HERE / "catalogue.py",
             HERE / "links.psv", *sorted((HERE / "cells").glob("*.psv"))]
    PAPER.with_name("edition.sha256").write_text("".join(
        f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(ROOT)}\n" for f in files
    ), encoding="utf-8")
    print(f"Wrote {PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
