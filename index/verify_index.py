"""Read the visible index back by position using Poppler, independently of ReportLab."""
import argparse
from collections import Counter
import re
import subprocess
from xml.etree import ElementTree

from catalogue import (HERE, ROOT, BOOK, OUTPUT, REV, alphabet, check_questions,
                       load, require, review, rows, verify_review)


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
    require(len(pages) == max(p.page for p in book.values()), 'book page count changed')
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


def printed(pdf):
    args = ['pdftohtml', '-xml', '-zoom', '1', '-noroundcoord', '-i', '-nomerge', '-stdout', pdf]
    return ElementTree.fromstring(subprocess.check_output(args))


def read_back(xml):
    cards, references, headings, letters = [], [], [], []
    for n, page in enumerate(xml.findall('page'), 1):
        columns = [[], []]
        header = []
        for item in page.findall('text'):
            x, y, width = (float(item.get(k)) for k in ('left', 'top', 'width'))
            label = ''.join(item.itertext())
            if y < 96 or y > 735:
                header.append(label)
                continue
            j = int(x >= 310)
            end = (291, 559)[j]
            require(end-238.1 <= x and x+width <= end+.1 and y < 720,
                    f'index page {n}, outside column: {label}')
            link = item.find('.//a')
            columns[j].append((y, x, label, None if link is None else link.get('href'), width))
        before = len(headings)
        for j, column in enumerate(columns):
            left = (53, 321)[j]
            head, last, pending = None, 0, None
            for y, x, label, link, width in sorted(column):
                if pending:
                    top, sense, edge = pending
                    require(abs(y-top) < 1 and x > edge+3 and abs(x+width-left-238) < .1
                            and label.isdecimal(), f'index page {n}, missing locator for {head} / {sense}')
                    require(link == 'https://raw.githubusercontent.com/Protonk/Martingale/'
                            + REV + '/paper/the-masters-tools.pdf#page=' + label,
                            f'index page {n}, wrong link for {head} / {sense} at {label}')
                    cards.append((head, sense, int(label)))
                    pending = None
                    continue
                require(link is None and y-last >= 10, f'index page {n}, collision near {label}')
                last = y
                if abs(x-left) < .1:
                    if len(label) == 1:
                        letters.append(label)
                        head = None
                    else:
                        head = label
                        require(letters and alphabet(head)[0].upper() == letters[-1],
                                f'wrong letter for {head}')
                        headings.append(head)
                else:
                    require(head and abs(x-left-11) < .1, f'index page {n}, stray line {label}')
                    if label.startswith('See also '):
                        references.append((head, label[9:]))
                    else:
                        pending = (y, label, x+width)
            require(not pending, f'index page {n}, stranded entry {pending}')
        require(len(headings) > before and header == [
            "the master's tools?", 'SUBJECT INDEX', headings[before]+'   /   '+headings[-1],
            'Numbers refer to pages in the book.', 'Martingale   /   '+REV[:7], 'Index   '+str(n)],
            f'index page {n}, check running heads and footer: {header}')
    require(letters == sorted(set(letters)), 'duplicate or misplaced letter')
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
    book, items, see, questions = draft()
    verify_review(book, items, list(rows(HERE/'reviewed.psv', 4)))
    imprint()
    book_pages(book)
    recovered = read_back(printed(pdf))
    compare(book, items, see, recovered)
    check_questions(book, recovered[0], questions)
    print(f'Checked {len(book)} passages, {len(recovered[2])} headings, '
          f'{len(recovered[0])} locators, {len(recovered[1])} cross-references, '
          f'{len(questions)} questions.')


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
                if not keys.intersection(fields[2:4]):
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
