"""Fault injection. Mutate copies, including the printer's actual output."""
from collections import Counter
import unittest

from catalogue import (HERE, BOOK, check_questions, check_records, connections,
                       load, review, rows, sections, verify_review)
from verify_index import book_pages, compare, printed, read_back


class Damage(unittest.TestCase):
    def setUp(self):
        self.book, self.items, self.see = load()
        self.signed = list(review(self.book, self.items))

    def index_xml(self):
        first = 1 + max(p.page for p in self.book.values())
        return printed(BOOK.with_suffix('.pdf'), first)

    def test_omitted_and_changed_section(self):
        changed = BOOK.read_text().replace('Ties leave it in place.', 'Change it on ties.')
        # The original anchor has disappeared.
        with self.assertRaisesRegex(ValueError, 'r-tie'):
            check_records(self.items, sections(changed))
        # A change elsewhere on the leaf needs a new reading too.
        moved = sections(BOOK.read_text().replace('This is our rule.', 'This rule has changed.'))
        check_records(self.items, moved)
        with self.assertRaisesRegex(ValueError, '31d.4 passage'):
            verify_review(moved, self.items, self.signed)
        with self.assertRaisesRegex(ValueError, '12c has no review'):
            verify_review(self.book, self.items, [a for a in self.signed if a[0] != '12c'])

    def test_lost_record_and_broken_link(self):
        del self.items['r-now']
        with self.assertRaisesRegex(ValueError, '31d.6 records'):
            verify_review(self.book, self.items, self.signed)
        with self.assertRaisesRegex(ValueError, 'broken link r-now'):
            connections(self.items, list(rows(HERE/'links.psv', 5)))

    def test_pagination(self):
        # A leaf inserted before 12c changes its printed address explicitly.
        source = BOOK.read_text().replace('## 12c.', '## 12b.1. Another test\n\n'
                                         '<!-- page break -->\n\n## 12c.')
        moved = sections(source)
        self.assertEqual(moved['12c'].page, self.book['12c'].page+1)
        with self.assertRaisesRegex(ValueError, '12b.1 has no review'):
            verify_review(moved, self.items, self.signed)
        with self.assertRaisesRegex(ValueError, 'missing 12c'):
            self.book['12c'] = self.book['12c']._replace(page=self.book['20'].page)
            book_pages(self.book)

    def test_false_friend(self):
        self.items['erroneous'] = self.items['!r-idiom']._replace(id='erroneous')
        with self.assertRaisesRegex(ValueError, 'excluded heading'):
            check_records(self.items, self.book)
        del self.items['erroneous'], self.items['!r-idiom']
        with self.assertRaisesRegex(ValueError, '22n: classify'):
            check_records(self.items, self.book)

    def test_missing_cross_reference(self):
        result = read_back(self.index_xml())
        result[1].pop()
        with self.assertRaisesRegex(ValueError, 'printed cross-references'):
            compare(self.book, self.items, self.see, result)

    def test_wrong_classification_with_intact_anchors(self):
        # Both passages really do define R. Switching only the captions
        # survives a text search and gives the wrong answer to both questions.
        a, b = self.items['theory-r'], self.items['theory-sign']
        self.items[a.id] = a._replace(detail=b.detail)
        self.items[b.id] = b._replace(detail=a.detail)
        check_records(self.items, self.book)
        cards = [(r.head, r.detail, self.book[r.section].page)
                 for r in self.items.values() if not r.excluded]
        questions = [q for q in rows(HERE/'questions.psv', 5) if q[0] == 'R, two theories']
        self.assertGreaterEqual(len(questions), 2)
        for question in questions:
            with self.assertRaisesRegex(ValueError, 'R, two theories'):
                check_questions(self.book, cards, [question])

    def test_wrong_page_even_with_right_counts(self):
        xml = self.index_xml()
        cards = read_back(xml)[0]
        # Exchange the numerals and their links. Both pages still say 'receipt'.
        def folio(sub):
            for page in xml.findall('page'):
                words = page.findall('text')
                for line, following in zip(words, words[1:]):
                    if ''.join(line.itertext()) == sub:
                        return following
            self.fail(sub)
        a = folio(self.items['r-stage'].detail)
        b = folio(self.items['r-bell'].detail)
        ends = [float(t.get('left')) + float(t.get('width')) for t in (a, b)]
        a.attrib['width'], b.attrib['width'] = b.attrib['width'], a.attrib['width']
        for t, end in zip((a, b), ends):
            t.set('left', str(end-float(t.get('width'))))
        a[0], b[0] = b[0], a[0]
        broken = read_back(xml)
        for k in range(3):
            self.assertEqual(Counter(v[k] for v in broken[0]), Counter(v[k] for v in cards))
        with self.assertRaisesRegex(ValueError, 'r-stage'):
            compare(self.book, self.items, self.see, broken)
        with self.assertRaisesRegex(ValueError, 'receipt'):
            check_questions(self.book, broken[0], list(rows(HERE/'questions.psv', 5)))

    def test_link_only(self):
        xml = self.index_xml()
        xml.find('.//a').set('href', 'wrong')
        with self.assertRaisesRegex(ValueError, 'wrong link'):
            read_back(xml)

    def test_internal_link_to_a_competing_page(self):
        # Keep the correct printed number. Send the reader who clicks it to
        # the page all three readers considered for the membership question.
        xml = self.index_xml()
        read_back(xml)
        words = list(xml.iter('text'))
        i = next(i for i, t in enumerate(words)
                 if ''.join(t.itertext()) == self.items['bet-member'].detail)
        link = words[i+1].find('.//a')
        self.assertEqual(link.text, str(self.book['36'].page))
        link.set('href', link.get('href').split('#')[0] + '#' + str(self.book['32k'].page))
        with self.assertRaisesRegex(ValueError, 'wrong link for Membership queries'):
            read_back(xml)

    def test_second_alternative(self):
        # A reader offered the read bound instead of the one-way calculation.
        questions = list(rows(HERE/'questions.psv', 5))
        q = next(q for q in questions if q[0] == 'Communication' and q[2] == '12c')
        same_page = dict(self.book)
        same_page['32a'] = same_page['12c']
        cards = [(q[0], self.items['close-message'].detail, self.book['12c'].page)]
        with self.assertRaisesRegex(ValueError, 'Communication'):
            check_questions(same_page, cards, [q])

    def test_folio_and_bookmark(self):
        xml = self.index_xml()
        xml.find('page').findall('text')[-1].text = '1'
        with self.assertRaisesRegex(ValueError, 'folio'):
            read_back(xml)
        xml = self.index_xml()
        next(t for t in xml.iter('item') if t.text == 'Subject index').set('page', '2')
        with self.assertRaisesRegex(ValueError, 'bookmarks'):
            read_back(xml)

    def test_lost_and_doubled_lines(self):
        for duplicate in (False, True):
            result = read_back(self.index_xml())
            card = result[0].pop()
            if duplicate:
                result[0].extend([card, card])
            with self.assertRaisesRegex(ValueError, 'printed decisions'):
                compare(self.book, self.items, self.see, result)

    def test_split_and_rejoin(self):
        # Subdivide the heading without changing the evidence or IDs. The old
        # PDF and answer key must disagree until the editorial change is resolved.
        old = dict(self.items)
        self.items['r-challenge'] = old['r-challenge']._replace(head='Strict replies')
        check_records(self.items, self.book)
        with self.assertRaisesRegex(ValueError, 'records changed'):
            verify_review(self.book, self.items, self.signed)
        split = [(e.head, e.detail, self.book[e.section].page)
                 for e in self.items.values() if not e.excluded]
        with self.assertRaisesRegex(ValueError, 'standing formula'):
            check_questions(self.book, split, list(rows(HERE/'questions.psv', 5)))
        self.items.update(old)
        verify_review(self.book, self.items, self.signed)


if __name__ == '__main__':
    unittest.main()
