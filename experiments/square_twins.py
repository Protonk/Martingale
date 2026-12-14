"""Named arc-placement counts and the four observations of §§12i.10–12i.17."""

from collections import Counter
from itertools import combinations, permutations, product

if __package__:
    from .exceptional_vertices import rook_value
    from .undisturbed import complete_covers, cycle_count, spanning_count
else:
    from exceptional_vertices import rook_value
    from undisturbed import complete_covers, cycle_count, spanning_count


def square_twin_graph(short, inner, outer, reverse):
    return core_with_paths(((4, 6, short), (5, 7, short), (8, 10, inner),
                            (9, 11, inner), (12, 14, outer), (13, 15, outer)), reverse)


def core_with_paths(paths, reverse):
    rows = [[] for _ in range(16)]
    for square in ((4, 0, 5, 1), (0, 8, 1, 9), (10, 11, 12, 13)):
        step = -1 if reverse else 1
        for i, v in enumerate(square):
            rows[v].append(square[(i + step) % 4])
    for path in ((2, 6, 3), (2, 7, 3), (3, 2), (3, 14, 15, 2)):
        for u, v in zip(path, path[1:]):
            rows[u].append(v)
    for start, end, length in paths:
        tail = start
        for _ in range(length - 1):
            new = len(rows)
            rows[tail].append(new)
            rows.append([tail])
            tail = new
        rows[tail].append(end)
        rows[end].append(tail)
    return tuple(tuple(sorted(row)) for row in rows)


def incidence_words(out):
    """Read vertex names in cyclic order on each row-column component."""
    n = len(out)
    neighbours = [[] for _ in range(2 * n)]
    for u, row in enumerate(out):
        for v in row:
            neighbours[u].append(n + v)
            neighbours[n + v].append(u)
    assert all(len(pair) == 2 for pair in neighbours)
    seen = set()
    words = []
    for start in range(2 * n):
        if start in seen:
            continue
        previous, current = -1, start
        word = []
        while current not in seen:
            seen.add(current)
            word.append(current % n)
            a, b = neighbours[current]
            previous, current = current, b if a == previous else a
        assert current == start
        words.append(tuple(word))
    return words


def gap_multiplicities(words, removed):
    counts = Counter()
    for word in words:
        h = len(word)
        marks = [i for i, v in enumerate(word) if v in removed]
        if marks:
            following = marks[1:] + [marks[0] + h]
            counts.update(j - i for i, j in zip(marks, following))
        else:
            counts[h] -= 1
            counts[2 * h] += 1
    return counts


def first_difference(words, other_words, removed):
    difference = gap_multiplicities(words, removed)
    difference.subtract(gap_multiplicities(other_words, removed))
    degree = min((j for j, count in difference.items() if count), default=None)
    if degree is None:
        return None, 0
    return degree, (-1)**(degree + 1) * difference[degree]


def check_twenty():
    graphs = [square_twin_graph(1, 1, 3, reverse) for reverse in (False, True)]
    words = [incidence_words(g) for g in graphs]
    assert [sorted(map(len, w)) for w in words] == [[10, 30], [8, 32]]
    for graph, hamilton in zip(graphs, (0, 1)):
        covers = list(complete_covers(graph))
        assert len(covers) == 4
        assert sum(cycle_count(cover) == 1 for cover in covers) == hamilton
    base = 3**20 + 1
    differing = set()
    for size in range(3):
        for removed in combinations(range(20), size):
            degree, delta = first_difference(*words, removed)
            if not removed:
                assert (degree, delta) == (8, -1)
            a, b = (rook_value(g, removed, base) for g in graphs)
            if degree is None:
                assert a == b
                continue
            power = base**degree
            assert a % power == b % power
            assert a // power % base - b // power % base == delta
            assert degree >= 5
            if size == 2 and degree == 5:
                assert abs(delta) == 1
                differing.add(removed)
            if removed == (2, 10):
                assert (a // power % base, b // power % base) == (106225, 106226)
    assert differing == {(2, 10), (2, 12), (3, 11), (3, 13), (10, 14), (11, 15),
                         (12, 14), (13, 15)}


def check_subdivisions():
    trials = [(d, 1, d + 2, d + 4) for d in range(1, 6)]
    trials += [(1, length, length, length + 2) for length in (3, 4, 5, 6, 8, 12)]
    for short, inner, outer, degree in trials:
        graphs = [square_twin_graph(short, inner, outer, rev) for rev in (False, True)]
        assert [spanning_count(g, 0) for g in graphs] == [0, 1]
        n = len(graphs[0])
        words = [incidence_words(g) for g in graphs]
        assert first_difference(*words, (2, 10)) == (degree, -1)
        assert first_difference(*words, (0, 2, 4)) == (short + 2, -1)
        for size in range(3):
            for removed in combinations(range(n), size):
                first, _ = first_difference(*words, removed)
                assert first is None or first >= degree
        if inner == outer and inner <= 5:
            # There are at most four choices per row (empty, diagonal or two arcs).
            # Separate every diagonal coefficient within each arc coefficient.
            x = 2 * 4**n + 1
            base = (3 + x)**n + 1
            a, b = (rook_value(g, (2, 10), base, diagonal=x) for g in graphs)
            power = base**degree
            assert a % power == b % power
            assert a // power % base - b // power % base == -(1 + x)**(n - inner - 5)
            a, b = (rook_value(g, (0, 2, 4), base, diagonal=x) for g in graphs)
            assert a % base**3 == b % base**3
            assert a // base**3 % base - b // base**3 % base == -(1 + x)**(n - 7)


def check_shared_vertex():
    # At 0 the arcs to 1 and from 2 reverse; those to 3 and from 4 stay fixed.
    cross_pairs = tuple(product((1, 2), (3, 4)))
    for choices in product(range(6), repeat=4):
        graphs = [{(0, 1), (2, 0), (0, 3), (4, 0)}, {(1, 0), (0, 2), (0, 3), (4, 0)}]
        for (u, w), choice in zip(cross_pairs, choices):
            if choice == 1:
                for graph in graphs:
                    graph.update(((u, w), (w, u)))
            elif choice >= 2:
                arc = (u, w) if choice % 2 == 0 else (w, u)
                graphs[0].add(arc)
                graphs[1].add(arc if choice < 4 else arc[::-1])
        degrees = [Counter(arc[side] for arc in g) for g in graphs for side in (0, 1)]
        if any(max(counts.values()) > 2 for counts in degrees):
            continue
        for u, w in cross_pairs:
            paths = [sum((a, b) in g and (b, c) in g
                         for a, b, c in permutations((u, 0, w))) for g in graphs]
            if paths[0] != paths[1]:
                break
        else:
            raise AssertionError("Every cross triple at this shared vertex agreed")


def check_six_vertices():
    a0, a1, b0, b1, c0, c1 = range(6)
    square = (a0, c0, a1, c1)
    graphs = []
    for step in (1, -1):
        rows = [[] for _ in range(6)]
        for i, v in enumerate(square):
            rows[v].append(square[(i + step) % 4])
        for u, v in ((a0, c0), (a1, c1)):
            rows[b1].append(u)
            rows[u].append(b0)
            rows[b0].append(v)
            rows[v].append(b1)
        graphs.append(tuple(tuple(row) for row in rows))
    x = 4**6 + 1
    base = (3 + x)**6 + 1
    assert [spanning_count(g, 0) for g in graphs] == [4, 4]
    for size in range(3):
        for removed in combinations(range(6), size):
            a, b = (rook_value(g, removed, base, diagonal=x) for g in graphs)
            assert a == b
    assert [rook_value(g, (a0, b0, c0), base) // base**2 % base for g in graphs] == [3, 1]


def pairings(ends):
    if not ends:
        yield ()
        return
    for i in range(1, len(ends)):
        for rest in pairings(ends[1:i] + ends[i+1:]):
            yield ((ends[0], ends[i]),) + rest


def orientations(pairs, lengths):
    if len(pairs) != 4 or sorted(v for pair in pairs for v in pair) != list(range(8, 16)):
        raise ValueError("Pair the eight names 8 through 15 exactly once")
    if len(lengths) != 4 or any(d < 1 for d in lengths):
        raise ValueError("Give a positive path length for each of the four pairs")
    paths = [(4, 6, 1), (5, 7, 1)] + [(u, v, d) for (u, v), d in zip(pairs, lengths)]
    return tuple(core_with_paths(paths, reverse) for reverse in (False, True))


def odd_sums(out):
    words = incidence_words(out)
    totals = []
    for card in product((0, 4), (11, 13)):
        counts = gap_multiplicities(words, card)
        total = sum(g * mult for g, mult in counts.items() if g % 2)
        assert total % 2 == 0
        totals.append(total)
    return tuple(totals)


def odd_sum_difference(pairs, lengths):
    """O(D) − O(E) for the four named cards of §12i.15, in printed order."""
    left, right = map(odd_sums, orientations(pairs, lengths))
    return tuple(a - b for a, b in zip(left, right))


def check_pairings():
    """Bound Hamiltonicity at the two extreme subdivisions. Test each affine difference on a basis."""
    def winners(pairs, length):
        return tuple(bool(spanning_count(g, 0)) for g in orientations(pairs, (length,) * 4))

    counts = Counter()
    changes = Counter()
    for pairs in pairings(tuple(range(8, 16))):
        # Contraction may give parallel arcs. Only existence of a spanning cycle is used here.
        winner = winners(pairs, 1)
        assert winner == winners(pairs, 2)
        counts[winner] += 1
        if winner[0] == winner[1]:
            continue
        for lengths in product((2, 3), repeat=4):
            diff = odd_sum_difference(pairs, lengths)
            for i in range(4):
                longer = tuple(d + 2 * (j == i) for j, d in enumerate(lengths))
                assert odd_sum_difference(pairs, longer) == diff
            active = tuple(i for i, d in enumerate(diff) if d)
            assert {abs(diff[i]) for i in active} == {2}
            assert len({diff[i] for i in active}) == 1
            assert len(active) == 1 or (len(active) == 2 and active[0] % 2 != active[1] % 2)
            changes[sum(diff)] += 1
    assert counts == {(False, False): 57, (False, True): 24, (True, False): 24}
    assert changes == {-4: 64, -2: 320, 2: 320, 4: 64}
    print("All 105 pairings and the four odd gap sums for 48 opposite pairs at 16 parities checked")


def check_late_questions():
    a = ((8, 10), (9, 11), (12, 14), (13, 15))
    b = ((8, 10), (9, 13), (11, 14), (12, 15))
    c = ((8, 10), (9, 14), (11, 15), (12, 13))
    d = ((8, 10), (9, 15), (11, 12), (13, 14))

    def reports(pairs, lengths, n):
        graphs = orientations(pairs, lengths)
        assert all(len(g) == n and all(len(set(row)) == 2 for row in g) for g in graphs)
        assert [bool(spanning_count(g, 0)) for g in graphs] == [False, True]
        return tuple(map(odd_sums, graphs))

    triangle = [(b, (2, 1, 2, 3)), (a, (1, 2, 2, 3)), (b, (1, 3, 2, 2))]
    totals = [tuple(map(sum, reports(p, lengths, 20))) for p, lengths in triangle]
    assert totals == [(76, 74), (76, 78), (78, 74)]
    tetrahedron = [
        (c, (2, 2, 2, 5), (40, 24), (40, 22)),
        (d, (2, 2, 5, 2), (24, 40), (22, 40)),
        (a, (2, 1, 2, 6), (36, 24), (34, 22)),
        (a, (2, 3, 2, 4), (38, 24), (36, 22)),
        (d, (2, 2, 3, 4), (24, 42), (22, 42)),
        (c, (2, 2, 4, 3), (42, 24), (42, 22)),
    ]
    pairs = []
    for p, lengths, left, right in tetrahedron:
        values = reports(p, lengths, 23)
        assert values == ((0, 0, *left), (0, 0, *right))
        pairs.append(tuple((x // 2 % 2, y // 2 % 2) for _, _, x, y in values))
        assert len({sum(row) in (56, 62, 66) for row in values}) == 2
    assert {tuple(sorted(edge)) for edge in pairs} == set(combinations(product((0, 1), repeat=2), 2))
    print("The three total-score questions at order 20 and six parity questions at order 23 checked")


def check_one_bit():
    """Evaluate the private strategies exactly and count collisions for every shared partition."""
    from sage.all import AA

    for m in (3, 4):
        pairs = list(combinations(range(m), 2))
        partitions = list(product((0, 1), repeat=m))
        collisions = [sum(bits[i] == bits[j] for i, j in pairs) for bits in partitions]
        assert 3 * min(collisions) == len(pairs)
        balanced = [bits for bits in partitions if sum(bits) == m // 2]
        assert all(3 * sum(bits[i] == bits[j] for bits in balanced) == len(balanced)
                   for i, j in pairs)

        error = AA(1) / 3 if m == 3 else (3 - AA(5).sqrt()) / 2
        p = [0, AA(1) / 2, 1] if m == 3 else [0, error, 1 - error, 1]
        errors = []
        for i, j in pairs:
            # Probability of naming i after 0 or 1. On the middle pair the bit decides.
            after_zero = 1 - error if i == 0 and j < m - 1 else 1
            after_one = error if i > 0 and j == m - 1 else 0
            errors.extend((1 - (1 - p[i]) * after_zero - p[i] * after_one,
                           (1 - p[j]) * after_zero + p[j] * after_one))
        assert max(errors) == error
    print("Private one-bit strategies and all shared partitions checked for three and four reports")


CHECKS = (
    ("12i.10 12i.14", check_twenty),
    ("12i.11 12i.13", check_subdivisions),
    ("12i.12", check_shared_vertex),
    ("12i.13", check_six_vertices),
    ("12i.15", check_pairings),
    ("12i.16", check_late_questions),
    ("12i.17", check_one_bit),
)


def check_square_twins():
    for _, check in CHECKS:
        check()
    print("Square and twins: named cards, sharp subdivision degrees, and shared-vertex triples checked")


if __name__ == "__main__":
    check_square_twins()
