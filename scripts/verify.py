"""Check local links, immutable evidence, page breaks and the PDF annotations."""
from functools import cache
import hashlib
import inspect
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from edition import BLANK_NOTICE, BLANK_PAGE, LINK, PAGE_BREAK, PAPER, PDF, REV, ROOT, published
from proofs import locations, statements
from sources import MANIFEST


@cache
def headings(path):
    text = path.read_text(encoding="utf-8")
    titles = re.findall(r"^#+ (.+)$", text, re.M)
    anchors = set(re.findall(r'^<a name="([\w-]+)"></a>$', text, re.M))
    return anchors | {re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-") for title in titles}


def links():
    docs = list(ROOT.glob("*.md"))
    for folder in ["editorial", "index", "paper", "notes", "references"]:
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


def section_checks(sections, source):
    """Check the section labels and coverage without running Sage or Lean."""
    sys.path.insert(0, str(ROOT))
    from experiments.turnpike import suite
    checks = suite()
    targets = {}
    if len({check for _, check in checks}) != len(checks):
        raise ValueError("Repeated calculation in the suite")
    for ids, check in checks:
        if not ids or set(ids.split()) - sections:
            raise ValueError(f"Unknown section in {ids!r} for {check.__name__}")
        inspect.signature(check).bind()
        code = check.__code__
        file = Path(code.co_filename).relative_to(ROOT)
        targets[f"../{file}#L{code.co_firstlineno}"] = ids.split()

    expected = dict(locations())
    seen = set()
    for labels, name, _ in statements():
        for label in labels:
            if label.startswith("notes/") and (ROOT / label).is_file():
                continue
            if not label.startswith("§") or label[1:] not in sections:
                raise ValueError(f"Unknown heading {label} for {name}")
        if name not in expected or name in seen:
            raise ValueError(f"Unknown or duplicate entry in Statements.lean: {name}")
        seen.add(name)
        targets[f"../formal/Communication.lean#L{expected[name]}"] = [s[1:] for s in labels]
    if seen != expected.keys():
        raise ValueError(f"Missing public theorems: {expected.keys() - seen}")
    # The PDF points into an immutable revision. Check the line and the section
    # before freezing a new one, even if the filename still resolves.
    section = None
    for line in source.splitlines():
        title = re.match(r"## (\d\S*)\. ", line)
        if title:
            section = title[1]
        for target in LINK.findall(line):
            if re.match(r"\.\./(experiments/\w+\.py|formal/Communication\.lean)#L", target):
                if section not in targets.get(target, []):
                    raise ValueError(f"Wrong evidence location in §{section}: {target}")
    print(f"Matched {len(checks)} calculation entries and {len(seen)} Lean theorems.")


def check_contents(leaves, length):
    """Check the printed entries against manuscript boundaries, including shared pages."""
    from catalogue import CONTENTS
    page, = (n for n, leaf in enumerate(leaves, 1) if leaf.strip() == CONTENTS)
    roots = []
    for n, leaf in enumerate(leaves, 1):
        for title in re.findall(r"^## (.+)$", leaf, re.M):
            if re.match(r"^\d+\. ", title) or title in (
                    "For~~e~~word", "What will you find there?", "Conclusion", "The Holy Spirit"):
                roots.append((n, re.sub(r"^(\d+)\. ", r"\1 ", title.replace("~~", ""))))
    roots.append((len(leaves)+1, "Subject index"))
    expected = []
    for i, (start, title) in enumerate(roots):
        end = max(start, roots[i+1][0]-1) if i+1 < len(roots) else length
        if end == page:
            end -= 1
        extent = str(start) if start == end else f"{start}–{end}"
        expected.append((title, extent, f"{PDF.stem}.html#{start}"))

    xml = ET.fromstring(subprocess.check_output([
        "pdftohtml", "-xml", "-zoom", "1", "-i", "-nomerge", "-f", str(page),
        "-l", str(page), "-stdout", PDF.name], cwd=PDF.parent))
    if [e.get("page") for e in xml.iter("item") if e.text == "Contents"] != [str(page)]:
        raise ValueError("Missing or misplaced Contents bookmark")
    actual, words = [], []
    for t in xml.find("page").findall("text"):
        if float(t.get("top")) > 734:
            continue
        text = unicodedata.normalize("NFKC", "".join(t.itertext())).strip()
        link = t.find(".//a")
        if link is not None:
            actual.append((" ".join(" ".join(words).split()), text, link.get("href")))
            words = []
        elif text != "Contents":
            words.append(text)
    if actual != expected or words:
        raise ValueError(f"Check contents titles, ranges and links. Missing {set(expected)-set(actual)}, "
                         f"unexpected {set(actual)-set(expected)}")
    if f"{PDF.name}#page={page})" not in (ROOT / "README.md").read_text():
        raise ValueError("Update the Contents link in README.md")
    print(f"Verified {len(actual)} contents entries on page {page}.")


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
    leaves = source.split(PAGE_BREAK)
    sys.path.insert(0, str(ROOT / "index"))
    from verify_index import check as check_index
    index_pages = check_index()
    check_contents(leaves, len(pages))
    if len(pages) != len(leaves) + index_pages:
        raise ValueError("Unexpected page count. Check for a section extending onto a second page.")
    for path in (ROOT / "README.md", ROOT / "index/README.md"):
        if f"{PDF.name}#page={len(leaves)+1})" not in path.read_text():
            raise ValueError(f"Update the subject index link in {path.relative_to(ROOT)}.")
    sections = []
    for number, (leaf, page) in enumerate(zip(leaves, pages), 1):
        titles = re.findall(r"^## (\d\S*) ", leaf, re.M)
        if len(titles) > 1 and titles != ["0.", "1."]:
            raise ValueError(f"Multiple numbered sections on page {number}")
        for section in titles:
            if section in sections:
                raise ValueError(f"Repeated section {section} on page {number}")
            if not re.search(r"^\s*" + re.escape(section) + r"\s", page, re.M):
                raise ValueError(f"Missing section {section} on page {number}")
        sections.extend(titles)
    section_checks({s.removesuffix(".") for s in sections}, source)
    i, = (j for j, leaf in enumerate(leaves) if "## A gambler at the end of the universe?" in leaf)
    if (leaves[i-1].strip() != BLANK_NOTICE or pages[i-1].strip() != BLANK_NOTICE
            or "When does he get up?" not in pages[i]
            or leaves[i+1].strip() != BLANK_PAGE or pages[i+1].strip()
            or "Which dollar?" not in pages[i+2]):
        raise ValueError("Check the pages around the gambler's riddle.")
    doc = ET.fromstring(subprocess.check_output(["pdftotext", "-bbox", PDF, "-"]))
    for n, page in enumerate(doc.findall(".//{*}page"), 1):
        for word in page.findall(".//{*}word"):
            if float(word.get("xMin")) < 52 or float(word.get("xMax")) > float(page.get("width")) - 52:
                raise ValueError(f"Check the margin on page {n} near {word.text!r}")
    print(f"Verified {len(pages)} pages, {len(sections)} numbered sections and {len(actual)} PDF targets.")


if __name__ == "__main__":
    links()
    edition()
