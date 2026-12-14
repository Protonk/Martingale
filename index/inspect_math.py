"""Small independent inspections suggested by entries that can be confused.

Run with sage -python. The calculations use integers and exact fractions.
The transcriptions checked here are a selection, not a parser for the proofs.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import re

from catalogue import BOOK, ROOT, require, sections


def has(text, *phrases):
    for phrase in phrases:
        require(phrase in text, 'check transcription of ' + phrase)


def tickets(book):
    # Read seats directly from the rule. Independently check BOTH marginals.
    has(book['31d.1'].text, 'S=(t-m+1)/N', 'Q=(t-m)/N',
        r'S_i=\frac{t-i+1}{N}', r'Q_i=\frac{t-i}{N}', r'S_i-S=Q_i-Q=\frac{m-i}{N}')
    cases, blind = 0, 0
    for n in (1, 2, 4, 8, 16):
        for t in range(1, n+1):
            for m in range(1, t+1):
                seated = set(range(1, n+1))
                seated.difference_update(range(t+1, n+1))
                history = []
                for i in range(1, m+1):
                    before = len(seated)
                    seated.remove(i)
                    history.append((before, len(seated)))
                s, q = history[-1]
                require(s == t-m+1 and q == t-m, f'last payment {n,t,m}')
                for i, (a, b) in enumerate(history, 1):
                    require(a == t-i+1 and b == t-i, f'ticket counts {n,t,m,i}')
                    require(a-s == b-q == m-i and a-b == 1, 'common error')
                    if i < m:
                        require(a != s and b != q and a-b == s-q, 'premature measurement')
                        blind += 1
                    cases += 1
    print(f'§31d.1   {cases} pairs of head counts, {blind} premature differences already right')


def forced(book):
    has(book['39'].text, 'exactly one is wrong', 'zero or two', 'both answers are wrong')
    tests = Counter()
    for bit, first, second in product(range(2), repeat=3):
        errors = (first != bit) + (second != (bit ^ 1))
        relative = first != second
        tests[relative, errors] += 1
        require(errors == (1 if not relative else 2 * (first != bit)), 'forced variable')
    require(tests == {(False, 1): 4, (True, 0): 2, (True, 2): 2}, 'relative answer table')
    print('§39      2 of the 4 passing relative reports have both bits wrong')


def heads(book):
    has(book['12c'].text, 'K_1-K_0=(-1)^m', 'appended integers are 3 and 5')

    def compositions(s):
        if not s:
            yield ()
        for digit in range(1, s+1):
            for tail in compositions(s-digit):
                yield (digit,) + tail

    def value(h, x):
        for digit in reversed(h):
            x = (2-x) / (2**digit)
        return x * (2**(sum(h)+1))

    for s in range(1, 9):
        table = {}
        for h in compositions(s):
            a, b = value(h, F(0)), value(h, F(1, 2))
            require(a.denominator == b.denominator == 1, f'nonintegral reading {h}')
            require(b-a == (-1)**len(h), f'sign of the step {h}')
            table[h] = a, b
        if s == 2:
            require(table == {(2,): (4, 3), (1, 1): (4, 5)}, 'order at digit sum two')
        require(Counter(b//4 for a, b in table.values()) == Counter(range(2**(s-1))),
                f'prefix multiplicities at {s}')
    print('§§12c,35 255 continued-fraction heads, including final digits of 1')


def receipts(book):
    text = book['31d.4'].text
    has(text, 'Ties leave it in place.', 'Start with $A$ standing', 'Only in the first')
    lines = re.findall(r'^\| (I+) \| \$(.)\$ \| \$(.)\$ \| \$(.)\$ \|$', text, re.M)
    require([line[0] for line in lines] == ['I', 'II'], 'performance table')
    # Use the premise that B strictly improves A. This is not a SAT existence test.
    roles = ('builder', 'verifier', 'builder')
    public, answers = [], []
    for name, *moves in lines:
        standing = 'A'
        corrections, states = [], []
        for role, move in zip(roles, moves):
            if (standing, move) == ('A', 'B'):
                corrections.append(role)
                standing = move
            states.append(standing)
        public.append((Counter(zip(roles, moves)), standing, len(corrections)))
        answers.append((standing, corrections[-1]))
        expected = (['A', 'B', 'B'], ['verifier']) if name == 'I' else (['B']*3, ['builder'])
        require((states, corrections) == expected, f'performance {name}')
    require(public[0] == public[1] and len({a[0] for a in answers}) == 1
            and len(set(answers)) == 2, 'authorship after erasure')
    # Compare the two definitions on sparse as well as consecutive lists.
    # u is the least successful exponent. A listed k is missed iff k < u.
    scores = range(6)
    for mask in product(range(2), repeat=5):
        labels = {i for i, take in enumerate(mask) if take}
        missed = [{k for k in labels if k < u} for u in scores]
        replies = [{v for v in scores if missed[u] < missed[v]} for u in scores]
        for u, v in product(scores, repeat=2):
            beats = v in replies[u]
            require(beats == any(u <= k < v for k in labels), f'listed test {labels,u,v}')
            if beats:
                require(replies[v] < replies[u], f'lost challenge {labels,u,v}')
        if labels == {0, 3}:
            require(missed[1] == missed[3] == {0} and 3 not in replies[1], 'gap')
    print('§31d.4   2 performances, 1 continuation row, 2 authorship rows, 32 lists')


def labouchere(book):
    has(book['36'].text, '31 finishes on bet nine and 83 on bet ten',
        'One requires 6 units of initial capital, the other 57')
    note = (ROOT/'notes/getting-up.md').read_text()
    has(note, r'\frac{1263}{3125}', r'\frac{40109}{3125}', '95/8=11.875')
    # Independent finite enumeration with one state per surviving list length.
    # Each path carries both its multiplicity and its integer probability weight.
    counts, weights = Counter({5: 1}), Counter({5: 1})
    lower = F(0)
    for j in range(1, 36):
        lower += F(sum(weights.values()), 19**(j-1))
        next_counts, next_weights, done = Counter(), Counter(), Counter()
        for size in counts:
            for change, numerator in ((-2, 9), (1, 10)):
                k = size + change
                if k <= 0:
                    done[k] += counts[size]
                else:
                    next_counts[k] += counts[size]
                    next_weights[k] += numerator * weights[size]
        counts, weights = next_counts, next_weights
        if j == 9:
            require(done == {-1: 31} and counts[2] == 83, 'Figure 3, bet 9')
        if j == 10:
            require(done == {0: 83}, 'Figure 3, bet 10')
    require(lower > F(95, 8), 'finite refutation of the published expectation')
    # Algebra in the separate note. Its limiting argument still needs a reader.
    z = F(-3, 5)
    require(9*z**-2 + 10*z == 19, 'choice of root')
    a = (z**5-1)/(1/z-1)
    require(a == F(1263, 3125) and lower < (5+a)*F(19, 8) == F(40109, 3125),
            'terminal overshoot')
    # The two orders on p. 272. Inspect the entire ledger before and after each bet.
    for word, capital in [('WWLLWLLWLW', 6), ('WLWLLLLWWW', 57)]:
        entries = [1, 2, 3, 4, 5]
        cash, required = 0, 0
        for outcome in word:
            stake = entries[0] + (entries[-1] if len(entries) > 1 else 0)
            required = max(required, stake-cash)
            if outcome == 'W':
                entries = entries[1:-1]
                cash += stake
            else:
                entries.append(stake)
                cash -= stake
            require(cash + sum(entries) == 15, f'ledger {word}')
        require(not entries and required == capital and cash == 15, f'initial capital {word}')
    print(f'§36      31, 83 finishes. Capital 6, 57. E[min(D,35)] = {float(lower):.6f} > 95/8')


def brocot(book):
    has(book['49'].text, '1802:217', '1993:240', '1883:240', '-2531')
    p, q = 83, 10
    for j in range(11):
        require(23*p-191*q == -1, f'signed error on addition {j}')
        if j == 9:
            require((p, q) == (1802, 217), 'preceding row')
        if j == 10:
            require((p, q) == (1993, 240), 'corrected row')
        p, q = p+191, q+23
    require(23*1883-191*240 == -2531, 'printed row')
    print('§49      Table 8, signed errors −1 and −2531')


if __name__ == '__main__':
    book = sections(BOOK.read_text())
    for inspection in (tickets, forced, heads, receipts, labouchere, brocot):
        inspection(book)
