"""The indexer's decisions. No PDF dependencies and no inference of synonyms."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
from typing import NamedTuple
import unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BOOK = ROOT / 'paper/the-masters-tools.md'
CONTENTS = '<!-- contents -->'
OUTPUT = ROOT / 'output/pdf/the-masters-tools-index.pdf'
REV = (HERE / 'revision').read_text().strip()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path, size):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if line and not line.startswith('#'):
            fields = line.split('|', size - 1)
            require(len(fields) == size and all(x.strip() == x and x for x in fields),
                    f'{path.name}:{n} expected {size} nonempty fields')
            yield fields


class Passage(NamedTuple):
    page: int
    text: str


def sections(source):
    result = {}
    special = {'## For~~e~~word': 'foreword', 'I had an answer key': 'key',
               '## What will you find there?': 'queen',
               '[This Page is Intentionally Left Blank]': 'notice',
               '## A gambler at the end of the universe?': 'riddle',
               '<!-- blank page -->': 'blank', '## Conclusion': 'end',
               '## The Holy Spirit': 'thanks'}
    for page, leaf in enumerate(source.split('<!-- page break -->'), 1):
        if leaf.strip() == CONTENTS:
            continue  # Generated page. Count its folio without indexing it.
        parts = re.split(r'(?=^## \d)', leaf.strip(), flags=re.M)
        for part in filter(None, parts):
            m = re.match(r'## (\d\S*)\. ', part)
            if m:
                key = m[1]
            else:
                key, = (k for label, k in special.items() if label in part)
            require(key not in result, f'duplicate section {key}')
            result[key] = Passage(page, part.strip())
    return result


class Entry(NamedTuple):
    id: str
    section: str
    head: str
    detail: str
    anchor: str

    @property
    def excluded(self):
        return self.id.startswith('!')


def records():
    result = {}
    for path in sorted((HERE / 'cells').glob('*.psv')):
        for fields in rows(path, 5):
            r = Entry(*fields)
            require(r.id not in result, f'duplicate ID {r.id}')
            result[r.id] = r
    return result


def check_records(items, book):
    failures = []
    visible = set()
    excluded = {(e.section, e.head) for e in items.values() if e.excluded}
    for e in items.values():
        if e.section not in book:
            failures.append(f'{e.id}: missing §{e.section}')
            continue
        n = book[e.section].text.count(e.anchor)
        if n != 1:
            failures.append(f'{e.id}: §{e.section}, {n} matches for {e.anchor!r}')
        if not e.excluded:
            if (e.section, e.head) in excluded:
                failures.append(f'{e.id}: excluded heading {e.head} in §{e.section}')
            key = (e.head, e.detail)
            if key in visible:
                failures.append(f'{e.id}: ambiguous printed sense {key}')
            visible.add(key)
    # The pilot has an exhaustive concordance as well as editorial entries.
    # Some words are idioms. Other sections use the idea without the word.
    addressed = {e.section for e in items.values() if e.head == 'Receipt'}
    for key, passage in book.items():
        if key not in addressed and re.search(r'\breceipts?\b', passage.text, re.I):
            failures.append(f'§{key}: classify the occurrence of receipt')
    require(not failures, '\n'.join(failures))


def connections(items, links):
    see = defaultdict(list)
    edges = set()
    for a, kind, b, publish, note in links:
        require(a in items and b in items and a != b, f'broken link {a} -> {b}')
        require(kind in ('uses', 'comparison', 'contrast', 'extends', 'source'),
                f'unknown relation {kind}')
        require((a, b) not in edges and publish in ('yes', 'no'), f'check link {a} -> {b}')
        edges.add((a, b))
        if publish == 'yes':
            left, right = items[a], items[b]
            require(not (left.excluded or right.excluded or left.head == right.head
                         or right.head in see[left.head]), f'bad see also {a} -> {b}')
            see[left.head].append(right.head)
    return see


def question_sections(question):
    """The answer followed by every competing passage for this question."""
    return [question[2], *question[3].split(',')]


def review(book, items):
    """A move to another leaf changes the folio, not the editorial decision."""
    groups = defaultdict(list)
    contacts = defaultdict(set)
    for e in items.values():
        groups[e.section].append(e)
    for edge in rows(HERE/'links.psv', 5):
        for name in [edge[0], edge[2]]:
            if name in items:
                contacts[items[name].section].add('link|' + '|'.join(edge))
    for question in rows(HERE/'questions.psv', 5):
        for key in question_sections(question):
            contacts[key].add('question|' + '|'.join(question))
    def digest(s):
        return sha256(s.encode()).hexdigest()[:24]

    for key, passage in book.items():
        local = sorted(groups[key])
        names = ','.join(e.id for e in local)
        if not names:
            names = {'blank': 'empty-leaf', 'notice': 'blank-notice'}.get(key, 'unexamined')
        decisions = ['|'.join(e) for e in local] + sorted(contacts[key])
        yield [key, digest(passage.text), digest('\n'.join(decisions)), names]


def verify_review(book, items, signed):
    remaining = {line[0]: line for line in signed}
    require(len(remaining) == len(signed), 'duplicate review')
    issues = []
    for row in review(book, items):
        s, body, decisions, names = row
        old = remaining.pop(s, None)
        if names == 'unexamined' or old is None:
            issues.append(f'§{s} has no review')
        elif old != row:
            where = 'passage' if body != old[1] else 'records'
            issues.append(f'§{s} {where} changed. Was {old[3]}, now {names}')
    require(not issues and not remaining, '\n'.join(issues + [
        f'removed §{s}' for s in remaining]))


def check_questions(book, cards, questions):
    """Test a visible label and its destination together. IDs never enter the key."""
    require(questions and len({q[1] for q in questions}) == len(questions),
            'empty or duplicate questions')
    for entry in questions:
        cue, question, yes, no, words = entry
        sections = question_sections(entry)
        require(len(set(sections)) == len(sections) and set(sections) <= book.keys(),
                f'{question} check section names {sections}')
        hits = [p for head, sub, p in cards if head == cue and words.casefold() in sub.casefold()]
        require(hits == [book[yes].page] and all(book[s].page not in hits for s in sections[1:]),
                f'{cue} / {words}: {question} expected §{yes}, excluded §{no}, got pages {hits}')


def alphabet(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.casefold()) if c.isalnum())


def load():
    book = sections(BOOK.read_text())
    items = records()
    check_records(items, book)
    see = connections(items, list(rows(HERE / 'links.psv', 5)))
    return book, items, see
