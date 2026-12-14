"""Two-column print companion. Only this step requires ReportLab and STIX."""
import os
from pathlib import Path
from collections import defaultdict
from tempfile import TemporaryDirectory

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont

from catalogue import ROOT, REV, OUTPUT, alphabet, load, require
from verify_index import check

INK = '#1D2128'
ACCENT = '#77412E'
MUTED = '#4C535B'
LEFT = (53, 321)
WIDTH = 238
TOP = 109
LIMIT = 723


def setup():
    path = os.environ.get('STIX_DIR')
    if path:
        directory = Path(path)
    else:
        from matplotlib import get_data_path
        directory = Path(get_data_path()) / 'fonts/ttf'
    for name, suffix in [('Roman', ''), ('Bold', 'Bol'), ('Italic', 'Italic')]:
        fonts.registerFont(TTFont(name, str(directory / f'STIXGeneral{suffix}.ttf')))


def blocks(book, items, see):
    by_head = defaultdict(list)
    for e in items.values():
        if not e.excluded:
            by_head[e.head].append((book[e.section].page, e.detail))
    letter = ''
    for head in sorted(by_head, key=alphabet):
        entries = sorted(by_head[head])
        refs = sorted(see.get(head, []), key=alphabet)
        group = alphabet(head)[0].upper()
        height = 20 + 13 * (len(entries) + len(refs))
        yield head, entries, refs, group if group != letter else '', height
        letter = group


def arrange(groups):
    # Keep the first head and letter together. Minimize the tallest column
    # without reordering a heading or breaking it across a turn.
    def pack(cap):
        columns, used = [[]], 0
        for block in groups:
            cost = block[-1] + (24 if block[3] else 0)
            require(cost <= LIMIT-TOP, f'oversize heading {block[0]}')
            if used and used+cost > cap:
                columns.append([])
                used = 0
            columns[-1].append(block)
            used += cost
        return columns
    limit = LIMIT - TOP
    n = (len(pack(limit)) + 1) // 2
    floor = max(g[-1] + (24 if g[3] else 0) for g in groups)
    return next(c for size in range(floor, limit+1) if len(c := pack(size)) <= 2*n)


def draw(path, book, items, see):
    setup()
    pdf = canvas.Canvas(str(path), pagesize=(612, 792), invariant=1, pageCompression=1)
    pdf.setTitle("the master's tools? | Subject index")
    pdf.setAuthor('Martingale')
    pdf.setCreator('Martingale / index/print_index.py')
    pdf.setSubject('Subject index to the book at revision ' + REV)
    columns = arrange(list(blocks(book, items, see)))

    def text(x, y, value, font, size, color=INK, right=False, width=500):
        measure = fonts.stringWidth(value, font, size)
        require(measure <= width, f'{value!r} needs {measure:.1f} pt, allowed {width}')
        pdf.setFillColor(color)
        pdf.setFont(font, size)
        pdf.drawString(x-measure if right else x, 792-y, value)

    def rule(y):
        pdf.setStrokeColor('#B5A99F')
        pdf.setLineWidth(.5)
        pdf.line(53, 792-y, 559, 792-y)

    for number, start in enumerate(range(0, len(columns), 2), 1):
        spread = columns[start:start+2]
        first, last = spread[0][0][0], spread[-1][-1][0]
        text(53, 47, "the master's tools?", 'Italic', 13)
        text(559, 47, 'SUBJECT INDEX', 'Helvetica-Bold', 8.5, ACCENT, True)
        rule(57)
        text(53, 84, first + '   /   ' + last, 'Roman', 17, width=330)
        text(559, 83, 'Numbers refer to pages in the book.', 'Italic', 10.7, MUTED, True)
        for x, column in zip(LEFT, spread):
            y = TOP
            for head, entries, refs, letter, height in column:
                if letter:
                    pdf.bookmarkHorizontalAbsolute(letter, 792-y+6)
                    pdf.addOutlineEntry(letter, letter)
                    text(x, y+12, letter, 'Italic', 19, ACCENT)
                    y += 24
                text(x, y+9, head, 'Bold', 11.7, width=WIDTH)
                for i, (p, detail) in enumerate(entries):
                    base = y+23+i*13
                    text(x+11, base, detail, 'Roman', 10.7, width=WIDTH-38)
                    text(x+WIDTH, base, str(p), 'Roman', 10.7, ACCENT, True)
                    url = f'https://raw.githubusercontent.com/Protonk/Martingale/{REV}/paper/the-masters-tools.pdf#page={p}'
                    pdf.linkURL(url, (x+WIDTH-22, 792-base-2, x+WIDTH, 792-base+9), thickness=0)
                for i, ref in enumerate(refs, len(entries)):
                    text(x+11, y+23+i*13, 'See also ' + ref, 'Italic', 10.7, MUTED, width=WIDTH-11)
                y += height
        rule(742)
        text(53, 760, f'Martingale   /   {REV[:7]}', 'Roman', 10, MUTED)
        text(559, 760, 'Index   ' + str(number), 'Roman', 10, MUTED, True)
        pdf.showPage()
    pdf.save()


if __name__ == '__main__':
    folder = ROOT / 'tmp/pdfs'
    folder.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=folder) as temp:
        candidate = Path(temp) / OUTPUT.name
        draw(candidate, *load())
        check(candidate)
        OUTPUT.parent.mkdir(exist_ok=True, parents=True)
        candidate.replace(OUTPUT)
