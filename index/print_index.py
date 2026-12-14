"""Set the subject index as the next leaves of the book, in a separate PDF."""
from collections import defaultdict
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from catalogue import ROOT, REV, OUTPUT, alphabet, load, require
from verify_index import check

sys.path.insert(0, str(ROOT / 'scripts'))
from edition import fonts
from reading_copy import markdown_document, typeset


def tex(text):
    """Escape catalogue text. The radical is a formula in the book's math font."""
    escapes = {c: '\\' + c for c in '#$%&_{}'}
    escapes.update({'\\': r'\textbackslash{}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'})
    return ''.join(escapes.get(c, c) for c in text).replace('161 + 72√5', r'\(161+72\sqrt{5}\)')


def blocks(book, items, see):
    by_head = defaultdict(list)
    for e in items.values():
        if not e.excluded:
            by_head[e.head].append((book[e.section].page, e.detail))
    previous = ''
    for head in sorted(by_head, key=alphabet):
        letter = alphabet(head)[0].upper()
        lines = []
        new_letter = letter != previous
        if new_letter:
            lines.append(r'\hbox{\strut\large\bfseries\pdfbookmark[2]{' + letter +
                         '}{index-' + letter + '}' + letter + '}')
            previous = letter
        lines.append(r'\hbox{\strut\bfseries ' + tex(head) + '}')
        for p, detail in sorted(by_head[head]):
            url = f'https://raw.githubusercontent.com/Protonk/Martingale/{REV}/paper/the-masters-tools.pdf'
            lines.append(r'\hbox to\hsize{\strut\quad ' + tex(detail) +
                         r'\hskip .5em plus 1fil\href{' + url + r'\#page=' + str(p) + '}{' + str(p) + '}}')
        for ref in sorted(see.get(head, []), key=alphabet):
            lines.append(r'\hbox{\strut\quad\itshape See also ' + tex(ref) + '}')
        # Count ordinary rows, plus a third of a row above each heading
        # and two thirds above a new letter. See column() for the skips.
        yield lines, new_letter, 3*len(lines) + 1 + 2*new_letter


def arrange(groups):
    """Balance whole headings in book order. Measure space in thirds of a baseline."""
    def pack(cap):
        columns = [[]]
        used = 0
        for g in groups:
            cost = g[2]
            # Reserve two lines for the book's opening subsection.
            capacity = cap - (6 if len(columns) <= 2 else 0)
            if used and used+cost > capacity:
                columns.append([])
                used = 0
            columns[-1].append(g)
            used += cost
        return columns

    limit = 49*3
    floor = max(g[2] for g in groups)+6
    require(floor <= limit, 'heading too tall for a column')
    pages = (len(pack(limit))+1)//2
    return next(c for cap in range(floor, limit+1) if len(c := pack(cap)) <= 2*pages)


def column(groups):
    lines = [r'\vtop{\hsize=\dimexpr.5\linewidth-1em\relax']
    for i, (group, new_letter, _) in enumerate(groups):
        if i:
            skip = 2 if new_letter else 1
            lines.append(rf'\vskip\dimexpr\baselineskip*{skip}/3\relax')
        if new_letter:
            lines.append(group[0])
            lines.append(r'\vskip\dimexpr\baselineskip/3\relax')
        lines.extend(group[1:] if new_letter else group)
    lines.append('}')
    return '\n'.join(lines)


def draw(path, book, items, see):
    fonts()
    doc = markdown_document('## Subject index\n')
    columns = arrange(list(blocks(book, items, see)))
    pages = []
    for i in range(0, len(columns), 2):
        pair = [column(c) for c in columns[i:i+2]]
        pages.append(r'\noindent\hbox to\linewidth{' + r'\hskip2em'.join(pair) + r'\hfil}\par')
    doc['blocks'].append({'t': 'RawBlock', 'c': ['latex', '\n\\clearpage\n'.join(pages)]})
    path.write_bytes(typeset(doc, {}, title=f'the master’s tools? | Subject index ({REV[:7]})',
                             first_page=max(p.page for p in book.values())+1))


if __name__ == '__main__':
    folder = ROOT / 'tmp/pdfs'
    folder.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=folder) as temp:
        candidate = Path(temp) / OUTPUT.name
        draw(candidate, *load())
        check(candidate)
        OUTPUT.parent.mkdir(exist_ok=True, parents=True)
        candidate.replace(OUTPUT)
