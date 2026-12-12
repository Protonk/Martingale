"""Check local links, immutable evidence, page breaks and the PDF annotations."""
from functools import cache
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from edition import LINK, PAPER, PDF, REV, ROOT, published
from sources import MANIFEST


@cache
def headings(path):
    titles = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
    return {re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-") for title in titles}


def links():
    docs = list(ROOT.glob("*.md"))
    for folder in ["editorial", "paper", "notes", "references"]:
        docs.extend((ROOT / folder).rglob("*.md"))
    count = 0
    for path in docs:
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            url = urlsplit(target)
            if url.scheme in ("http", "https"):
                continue
            file = (path.parent / unquote(url.path)).resolve() if url.path else path
            if url.scheme or url.netloc or not file.is_relative_to(ROOT) or not file.exists():
                raise ValueError(f"{path.name}: unresolved local target {target}")
            if file.suffix == ".md" and url.fragment and unquote(url.fragment) not in headings(file):
                raise ValueError(f"{path.name}: missing section {target}")
            count += 1
    print(f"Resolved {count} local links in {len(docs)} Markdown files.")


def evidence(targets):
    sources = {item.get("source") for item in json.loads(MANIFEST.read_text())}
    for link in targets:
        url = urlsplit(link)
        if url.netloc == "github.com":
            if not re.search(r"/(blob|tree)/[0-9a-f]{40}(/|$)", url.path):
                raise ValueError(f"Floating citation {link}")
            raw = "https://raw.githubusercontent.com" + url.path.replace("/blob/", "/")
            if "/blob/" in url.path and raw not in sources:
                raise ValueError(f"Missing source pin for {link}")
    # A source archive can still be checked without Git history.
    if not (ROOT / ".git").exists():
        return
    if subprocess.run(["git", "cat-file", "-e", REV + "^{commit}"], cwd=ROOT,
                      stderr=subprocess.DEVNULL).returncode:
        if subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT).strip() == b"true":
            print("Shallow clone. Fetch the history to compare against the PDF edition.")
            return
        raise ValueError(f"Missing edition commit {REV}")
    files = set()
    for folder in ("experiments", "references/calculations", "references/papers"):
        files.update(subprocess.check_output(["git", "ls-files", "-z", folder], cwd=ROOT)
                     .decode().strip("\0").split("\0"))
    for link in targets:
        url = urlsplit(link)
        if not url.scheme:
            files.add((PAPER.parent / unquote(url.path)).resolve().relative_to(ROOT).as_posix())
    for file in sorted(files):
        data = subprocess.check_output(["git", "show", REV + ":" + file], cwd=ROOT)
        if data != (ROOT / file).read_bytes():
            raise ValueError(f"{file} differs from the PDF edition. See SOURCES.md.")
    print(f"Matched {len(files)} evidence files to {REV[:12]}.")


def edition():
    for line in PAPER.with_name("edition.sha256").read_text().splitlines():
        digest, file = line.split("  ", 1)
        if hashlib.sha256((ROOT / file).read_bytes()).hexdigest() != digest:
            raise ValueError(f"{file} changed. Rebuild the paper.")
    source = PAPER.read_text(encoding="utf-8")
    targets = set(LINK.findall(source))
    evidence(targets)
    expected = {published(link) for link in targets}
    rows = subprocess.check_output(["pdfinfo", "-url", PDF], text=True).splitlines()[1:]
    actual = {line.split(None, 2)[2] for line in rows if line.strip()}
    if actual != expected:
        raise ValueError(f"PDF annotations differ from the manuscript: {actual ^ expected}")
    pages = subprocess.check_output(["pdftotext", "-layout", PDF, "-"], text=True).split("\f")
    if not pages[-1].strip():
        pages.pop()
    sections = re.findall(r"^## (\d\S*) ", source, re.M)
    if len(pages) != source.count("<!-- page break -->") + 1:
        raise ValueError("Unexpected page count. Check for a section extending onto a second page.")
    # Sections 0 and 1 share page 4. Each subsequent section starts a new page.
    for index, section in enumerate(sections):
        number = 4 + max(0, index - 1)
        if not re.search(r"^\s*" + re.escape(section) + r"\s", pages[number-1], re.M):
            raise ValueError(f"Missing section {section} on page {number}")
    doc = ET.fromstring(subprocess.check_output(["pdftotext", "-bbox", PDF, "-"]))
    for n, page in enumerate(doc.findall(".//{*}page"), 1):
        for word in page.findall(".//{*}word"):
            if float(word.get("xMin")) < 52 or float(word.get("xMax")) > float(page.get("width")) - 52:
                raise ValueError(f"Check the margin on page {n} near {word.text!r}")
    print(f"Verified {len(pages)} pages, {len(sections)} numbered sections and {len(actual)} PDF targets.")


if __name__ == "__main__":
    links()
    edition()
