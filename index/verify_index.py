"""Read the visible index back by position using Poppler, independently of the typesetter."""
import argparse
from collections import Counter
import re
import subprocess
import unicodedata
from xml.etree import ElementTree

from catalogue import (HERE, ROOT, BOOK, OUTPUT, REV, alphabet, check_questions,
                       load, question_sections, require, review, rows, verify_review)


def imprint():
    require(re.fullmatch('[0-9a-f]{40}', REV), 'index/revision needs a full commit')
    # A shallow checkout or source archive may not contain the book commit.
    if (ROOT/'.git').exists():
        exists = subprocess.run(['git', 'cat-file', '-e', REV + '^{commit}'], cwd=ROOT,
                                stderr=subprocess.DEVNULL).returncode == 0
        if not exists:
            require(subprocess.check_output(['git', 'rev-parse', '--is-shallow-repository'],
                                            cwd=ROOT).strip() == b'true', 'unknown index revision')
            return
        for path in (BOOK, BOOK.with_suffix('.pdf')):
            current = subprocess.check_output(['git', 'show', REV + ':' + str(path.relative_to(ROOT))],
                                              cwd=ROOT)
            require(current == path.read_bytes(), f'index/revision does not match {path.name}')


def book_pages(book):
    """Check the book end of every reference against the typeset edition."""
    pages = subprocess.check_output(['pdftotext', '-layout', BOOK.with_suffix('.pdf'), '-'],
                                    text=True).split('\f')
    if pages and pages[-1] == '':
        pages.pop()
    count = max(p.page for p in book.values())
    require(len(pages) > count and pages[count].lstrip().startswith('Subject index'),
            'expected the subject index immediately after the manuscript')
    special = {'foreword': 'the master’s tools?', 'key': 'I had an answer key',
               'queen': 'What will you find there?', 'notice': '[This Page is Intentionally Left Blank]',
               'riddle': 'A gambler at the end of the universe?', 'blank': '',
               'end': 'Conclusion', 'thanks': 'The Holy Spirit'}
    for key, p in book.items():
        text = pages[p.page-1].strip()
        if key in special:
            ok = text.startswith(special[key]) if key != 'blank' else not text
        else:
            ok = re.search(r'^\s*' + re.escape(key) + r'\.\s', text, re.M)
        require(ok, f'missing {key} on book page {p.page}')
    return len(pages) - count


def printed(pdf, first=1):
    args = ['pdftohtml', '-xml', '-zoom', '1', '-noroundcoord', '-i', '-nomerge',
            '-f', str(first), '-stdout', pdf.name]
    return ElementTree.fromstring(subprocess.check_output(args, cwd=pdf.parent))


def read_back(xml, *, internal=False):
    """Rebuild the columns from visible Latin Modern text, keeping links on the same line."""
    cards, references, headings, letters = [], [], [], []
    last_book_page = len(BOOK.read_text().split('<!-- page break -->'))
    offset = last_book_page if internal else 0
    fonts = {f.get('id'): f for f in xml.iter('fontspec')}
    # Letter paper, .85 inch margins, a two-em gutter and a one-em indent.
    em = 10.9091
    bounds = [(61.2, 306-em), (306+em, 550.8)]
    for n, page in enumerate(xml.findall('page'), 1):
        columns = [[], []]
        require(int(page.get('number')) == n+offset, f'index page {n}, wrong physical page')
        require((page.get('width'), page.get('height')) == ('612', '792'),
                f'index page {n}, check paper size')
        title, folio = [], []
        for item in page.findall('text'):
            x, y, width = (float(item.get(k)) for k in ('left', 'top', 'width'))
            font = fonts[item.get('font')]
            label = unicodedata.normalize('NFKC', ''.join(item.itertext())).replace('’', "'")
            link = item.find('.//a')
            color = '#000000' if link is None else '#0000ff'
            require(font.get('color') == color, f'index page {n}, colour of {label}')
            if y > 734:
                require(abs(x+width/2-306) < .1 and abs(y-751.9) < 1,
                        f'index page {n}, displaced folio {label}')
                folio.append(label)
                continue
            if n == 1 and y < 80:
                require(abs(x-61.2) < .1 and abs(y-62.52) < 1 and item.find('b') is not None,
                        f'index page {n}, check section heading')
                title.append(label)
                continue
            j = int(x >= 306)
            left, end = bounds[j]
            require(left-.1 <= x and x+width <= end+.1 and 60 < y < 723,
                    f'index page {n}, outside column: {label}')
            # XeTeX sets a formula in several pieces. The radical sits above
            # its baseline. Rejoin the actual glyphs before sorting by height.
            if 'LatinModernMath' in font.get('family'):
                top, start, words, url, edge = columns[j][-1]
                gap = x-edge
                require(url is None and link is None and abs(y-top) < em and -.1 <= gap < em,
                        f'index page {n}, stray math: {label}')
                columns[j][-1] = top, start, words + (' ' if gap > 3 else '') + label, url, x+width
                continue
            require('LMRoman' in font.get('family') and font.get('size') in ('11', '12'),
                    f'index page {n}, check text face: {label}')
            columns[j].append((y, x, label, None if link is None else link.get('href'), x+width))
        require(title == (['Subject index'] if n == 1 else []) and folio == [str(last_book_page+n)],
                f'index page {n}, check title or folio: {title} {folio}')
        for (left, end), column in zip(bounds, columns):
            head, last, pending = None, 0, None
            # The same baseline can differ by .001 point between two
            # text runs. Break these ties with the caption first.
            for y, x, label, link, edge in sorted(column, key=lambda r: r[0]+(r[3] is not None)):
                if pending:
                    top, sense, stop = pending
                    require(abs(y-top) < 1 and x > stop+3 and abs(edge-end) < .1
                            and label.isdecimal(), f'index page {n}, missing locator for {head} / {sense}')
                    # Poppler resolves named PDF destinations to physical pages.
                    if internal:
                        target = BOOK.with_suffix('.html').name + '#' + label
                    else:
                        target = ('https://raw.githubusercontent.com/Protonk/Martingale/'
                                  + REV + '/paper/the-masters-tools.pdf#page=' + label)
                    require(link == target,
                            f'index page {n}, wrong link for {head} / {sense} at {label}')
                    cards.append((head, sense, int(label)))
                    pending = None
                    continue
                require(link is None and y-last >= 12, f'index page {n}, collision near {label}')
                last = y
                if abs(x-left) < .1:
                    if len(label) == 1:
                        letters.append((label, n+offset))
                        head = None
                    else:
                        head = label
                        require(letters and alphabet(head)[0].upper() == letters[-1][0],
                                f'wrong letter for {head}')
                        headings.append(head)
                else:
                    require(head and abs(x-left-em) < .1, f'index page {n}, stray line {label}')
                    if label.startswith('See also '):
                        references.append((head, label[9:]))
                    else:
                        pending = (y, label, edge)
            require(not pending and head, f'index page {n}, stranded heading or entry {pending}')
    outline = [(a.text, int(a.get('page'))) for a in xml.iter('item')]
    index_outline = [(s, p) for s, p in outline if p > offset or s == 'Subject index']
    require(index_outline == [('Subject index', 1+offset)] + letters, 'check the index bookmarks')
    require([letter for letter, _ in letters] == sorted({h[0].upper() for h in headings}),
            'duplicate or misplaced letter')
    return cards, references, headings


def compare(book, items, see, recovered):
    cards, references, headings = recovered
    expected = {(e.head, e.detail, book[e.section].page):e.id
                for e in items.values() if not e.excluded}
    ordered = sorted({head for head, _, _ in expected}, key=alphabet)
    require(headings == ordered, f'heading order or count changed: '
            f'missing {Counter(ordered)-Counter(headings)}, extra {Counter(headings)-Counter(ordered)}')
    wanted = Counter(expected.keys())
    got = Counter(cards)
    if got != wanted:
        missing = [(expected[k], k) for k in wanted-got]
        raise ValueError(f'missing printed decisions {missing}, unexpected {got-wanted}')
    require(cards == sorted(cards, key=lambda a: (alphabet(a[0]), a[2], a[1])),
            'entries out of book order')
    refs = Counter((a, b) for a in see for b in see[a])
    actual = Counter(references)
    require(actual == refs, f'printed cross-references: missing {refs-actual}, extra {actual-refs}')


def draft():
    """Test decisions before moving to a new edition or recording a review."""
    book, items, see = load()
    questions = list(rows(HERE/'questions.psv', 5))
    cards = [(r.head, r.detail, book[r.section].page) for r in items.values() if not r.excluded]
    check_questions(book, cards, questions)
    return book, items, see, questions


def check(pdf=OUTPUT):
    """Pass None during the book build, before its separate download is pinned."""
    book, items, see, questions = draft()
    verify_review(book, items, list(rows(HERE/'reviewed.psv', 4)))
    size = book_pages(book)
    first = 1 + max(p.page for p in book.values())
    copies = [('Book', printed(BOOK.with_suffix('.pdf'), first), True)]
    if pdf is not None:
        imprint()
        copies.append(('Separate index', printed(pdf), False))
    for name, xml, internal in copies:
        require(len(xml.findall('page')) == size, f'{name} index length changed')
        recovered = read_back(xml, internal=internal)
        compare(book, items, see, recovered)
        check_questions(book, recovered[0], questions)
        print(f'{name} checked against {len(book)} passages, {len(recovered[2])} headings, '
              f'{len(recovered[0])} locators, {len(recovered[1])} cross-references, '
              f'{len(questions)} questions.')
    return size


def trace(cue):
    # Still useful when an anchor is broken and a full check cannot finish.
    from catalogue import records, sections
    book, items = sections(BOOK.read_text()), records()
    pages = {k for k, p in book.items() if cue == f'p.{p.page}'}
    ids = {e.id for e in items.values() if e.section in pages or
           cue.casefold() in (e.head.casefold(), e.id.casefold(), e.section.casefold())}
    require(ids, 'no matching records')
    keys = {items[i].section for i in ids}
    for path in sorted((HERE / 'cells').glob('*.psv')) + [HERE/'links.psv', HERE/'questions.psv']:
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if not line or line.startswith('#'):
                continue
            fields = line.split('|', 4)
            prefix = ''
            if path.name == 'links.psv':
                if not ids.intersection([fields[0], fields[2]]):
                    continue
            elif path == HERE/'questions.psv':
                if not keys.intersection(question_sections(fields)):
                    continue
            elif fields[0] in ids:
                passage = book.get(fields[1])
                prefix = f'p. {passage.page} ' if passage else 'missing section '
            else:
                continue
            print(f'{path.relative_to(HERE)}:{n}  {prefix}{line}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--draft', action='store_true', help='test anchors, links and questions before printing')
    group.add_argument('--review', nargs='+', help='show proposed review lines for named sections')
    group.add_argument('--trace', help='show records by heading, ID, section or page (e.g. p.109)')
    args = parser.parse_args()
    if args.draft:
        book, items, _, questions = draft()
        print(f'Draft only. Checked {len(items)} records and {len(questions)} questions.')
    elif args.review:
        book, items, _, _ = draft()
        require(set(args.review) <= set(book), 'unknown section')
        for line in review(book, items):
            if line[0] in args.review:
                print('|'.join(line))
    elif args.trace:
        trace(args.trace)
    else:
        check()
