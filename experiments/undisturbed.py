"""Exact checks for the mirrored graphs and the remaining cycles in §§12h–12j."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, factorial

if __package__:
    from .port_tables import Piece, placements
else:
    from port_tables import Piece, placements


CORE = ((1, 2), (2, 3), (3, 6), (1, 4), (0,), (4, 6), (0,))
ENTRANCE, FIRST, SECOND = 5, 4, 6


def joined_copies(crossed, identify):
    n = len(CORE)
    mirror = []
    out = [list(row) for row in CORE]
    for v in range(n):
        if identify and v == ENTRANCE:
            mirror.append(ENTRANCE)
        else:
            mirror.append(len(out))
            out.append([])
    for tail, row in enumerate(CORE):
        for head in row:
            out[mirror[head]].append(mirror[tail])
    ports = (FIRST, SECOND)
    for tail, head in zip(ports, reversed(ports) if crossed else ports):
        out[tail].append(mirror[head])
    if not identify:
        out[mirror[ENTRANCE]].append(ENTRANCE)
    return tuple(tuple(sorted(row)) for row in out), tuple(mirror)


def spanning_count(out, start, end=None):
    @cache
    def walk(v, seen):
        if seen.bit_count() == len(out):
            return int(start in out[v]) if end is None else int(v == end)
        return sum(walk(u, seen | (1 << u)) for u in out[v] if not (seen >> u) & 1)

    return walk(start, 1 << start)


def induced(out, deleted):
    keep = [i for i in range(len(out)) if i not in deleted]
    index = {v: i for i, v in enumerate(keep)}
    return tuple(tuple(index[u] for u in out[v] if u in index) for v in keep)


def encoded_permanent(out):
    """Encode all coefficients of per(A + sI + tJ) by summing over permutations."""
    n = len(out)
    # Each permutation contributes at most 2**n terms on a loopless graph.
    t = 2**n * factorial(n) + 1
    s = t**(n + 1)
    weights = [[t + int(j in row) + (s if i == j else 0) for j in range(n)]
               for i, row in enumerate(out)]
    totals = [0] * (1 << n)
    totals[0] = 1
    for mask in range((1 << n) - 1):
        row = weights[mask.bit_count()]
        remaining = ((1 << n) - 1) ^ mask
        while remaining:
            bit = remaining & -remaining
            totals[mask | bit] += totals[mask] * row[bit.bit_length() - 1]
            remaining -= bit
    return totals[-1]


def encoded_table(piece, deleted=None):
    n = len(piece.out)
    # At most four choices per row and no more than n arcs in a placement.
    y = 4**n + 1
    x = y**(n + 1)
    return tuple(placements(piece.out, x, y, deleted, row, col)
                 for col in (None, piece.entrance) for row in (None, piece.exit))


def check_mirrored_graphs():
    assert [spanning_count(CORE, ENTRANCE, v) for v in (FIRST, SECOND)] == [1, 0]
    inner = induced(CORE, (ENTRANCE, FIRST, SECOND))
    y = 4**4 + 1
    x = y**5
    p = (1 + x)**3 + y * (1 + x) * (2*x + 5) + 3 * y**2 * (x + 2) + y**3
    assert all(placements(inner, x, y, reserved_row=v) == p for v in (2, 3))
    open_graphs = []
    closed_graphs = []
    for crossed in (False, True):
        out, mirror = joined_copies(crossed, identify=False)
        piece = Piece(out, ENTRANCE, mirror[ENTRANCE])
        assert len(out) == 14
        assert all(len(row) == 2 - (v == piece.exit) for v, row in enumerate(out))
        assert all(sum(v in row for row in out) == 2 - (v == piece.entrance) for v in range(14))
        assert spanning_count(out, piece.entrance, piece.exit) == int(not crossed)
        open_graphs.append(piece)

        out, mirror = joined_copies(crossed, identify=True)
        assert len(out) == 13
        assert all(len(set(row)) == len(row) == 2 and v not in row for v, row in enumerate(out))
        assert all(sum(v in row for row in out) == 2 for v in range(13))
        assert spanning_count(out, ENTRANCE) == int(not crossed)
        closed_graphs.append(out)

    left, right = open_graphs
    for v in (None, *range(14)):
        assert encoded_table(left, v) == encoded_table(right, v)
    g, h = closed_graphs
    for removed in ((), *((v,) for v in range(13))):
        assert encoded_permanent(induced(g, removed)) == encoded_permanent(induced(h, removed))

    joint = [induced(out, (1, mirror[1])) for out in closed_graphs]
    assert [placements(out, 1, 1) for out in joint] == [157144, 157136]
    y = 4**11 + 1
    x = y**12
    first, second = (placements(out, x, y) for out in joint)
    assert first - second == y * (1 + x) * (x * y**2 * (1 + y))**2
    double_decks = []
    for out in closed_graphs:
        double_decks.append(Counter(placements(induced(out, pair), x, y)
                                    for pair in combinations(range(13), 2)))
    assert sum((double_decks[0] & double_decks[1]).values()) == 42


def complete_covers(out):
    successor = [0] * len(out)

    def visit(row, used):
        if row == len(out):
            yield tuple(successor)
            return
        for head in out[row]:
            if not (used >> head) & 1:
                successor[row] = head
                yield from visit(row + 1, used | (1 << head))

    yield from visit(0, 0)


def cycle_count(successor):
    unseen = set(range(len(successor)))
    count = 0
    while unseen:
        v = next(iter(unseen))
        while v in unseen:
            unseen.remove(v)
            v = successor[v]
        count += 1
    return count


def joined_triangles(lengths, upper_step):
    """Join corresponding vertices by bidirected paths of the given lengths."""
    out = [[(i + upper_step) % 3] for i in range(3)]
    out.extend([3 + (i + 1) % 3] for i in range(3))
    for i, length in enumerate(lengths):
        start = i
        for _ in range(length - 1):
            new = len(out)
            out[start].append(new)
            out.append([start])
            start = new
        end = 3 + i
        out[start].append(end)
        out[end].append(start)
    return tuple(tuple(row) for row in out)


def check_cycle_reversals():
    def triangle_sign(i, j):
        return int((i + 1) % 3 == j) - int((j + 1) % 3 == i)

    for lengths in ((1, 1, 1), (1, 2, 3), (2, 2, 2), (2, 3, 3), (3, 3, 3)):
        parallel, opposed = (joined_triangles(lengths, step) for step in (1, -1))
        if lengths == (1, 1, 1):
            assert [sum(1 for _ in complete_covers(g)) for g in (parallel, opposed)] == [2, 8]
            assert [spanning_count(g, 0) for g in (parallel, opposed)] == [0, 3]
        n = len(parallel)
        # At most three choices per row, including the empty choice.
        base = 3**n + 1
        distance = min(lengths)
        power = base**(distance + 2)
        shortest = [i for i, length in enumerate(lengths) if length == distance]
        difference = {}
        for size in range(3):
            for removed in combinations(range(n), size):
                left, right = (placements(induced(g, removed), 0, base)
                               for g in (parallel, opposed))
                assert (left - right) % power == 0
                counts = (left // power % base, right // power % base)
                if lengths == (1, 1, 1) and removed == (0, 3):
                    assert counts == (6, 8)
                difference[removed] = counts[0] - counts[1]
                if size < 2:
                    assert difference[removed] == 0
        for u in range(3):
            for w in range(3):
                expected = sum(triangle_sign(u, i) * triangle_sign(i, w) for i in shortest)
                assert difference[u, 3 + w] == expected
        assert any(difference.values())


def check_square_reversal():
    # The two opposite square vertices exchange their bidirected paths as well.
    out = ((1, 4), (2, 6), (3, 7), (4, 2), (5, 0),
           (6, 8), (7, 5), (0, 9), (9, 3), (8, 1))
    cycle = (3, 4, 5, 8)
    reversed_out = [set(row) for row in out]
    for i, v in enumerate(cycle):
        reversed_out[v].remove(cycle[(i + 1) % 4])
        reversed_out[v].add(cycle[i - 1])
    reflection = (0, 1, 6, 5, 4, 3, 2, 7, 8, 9)
    assert all({reflection[w] for w in row} == reversed_out[reflection[v]]
               for v, row in enumerate(out))
    assert [v for v, row in enumerate(out) if all(v not in out[w] for w in row)] == [1, 7]
    assert spanning_count(out, 0) == spanning_count(reversed_out, 0) == 0
    for size in range(3):
        for removed in combinations(range(len(out)), size):
            before = encoded_permanent(induced(out, removed))
            assert before == encoded_permanent(induced(reversed_out, removed))


def check_cycle_counts():
    rows = [list(row) for row in CORE]
    a, b, c = ENTRANCE, FIRST, SECOND
    rows[b].append(a)
    rows[c].append(a)
    reflection = list(range(len(rows)))
    for k in range(7):
        m = k + 2
        counts = {b: Counter(), c: Counter()}
        for successor in complete_covers(rows):
            tail = successor.index(a)
            counts[tail][cycle_count(successor) - 1] += 1
        for parity, tail in enumerate((b, c)):
            assert counts[tail] == {i: comb(m, i) for i in range(parity, m + 1, 2)}

        pieces = []
        for tail in (b, c):
            out = [tuple(row) for row in rows]
            out[tail] = tuple(u for u in out[tail] if u != a)
            pieces.append(Piece(tuple(out), a, tail))
        left, right = pieces
        for v in range(len(CORE), len(rows)):
            assert {reflection[u] for u in left.out[v] if u >= len(CORE)} == {
                u for u in right.out[reflection[v]] if u >= len(CORE)}
        if k <= 2:
            assert encoded_table(left) == encoded_table(right)
            for v in range(len(CORE), len(rows)):
                assert encoded_table(left, v) == encoded_table(right, reflection[v])

        p, q, r = range(len(rows), len(rows) + 3)
        rows[b][rows[b].index(a)] = p
        rows[c][rows[c].index(a)] = r
        rows.extend(([q, a], [p, r], [q, a]))
        reflection.extend((r, q, p))
        a, b, c = q, p, r


def check_four_orientations():
    cycles = ((0, 1, 2), (0, 3, 4), (5, 6, 7), (8, 9, 10))
    joins = ((1, 5), (2, 8), (3, 6), (4, 9), (7, 10))
    base = 3**11 + 1
    reports = {}
    for mask in range(16):
        out = [[] for _ in range(11)]
        for bit, cycle in enumerate(cycles):
            step = -1 if (mask >> bit) & 1 else 1
            for i, v in enumerate(cycle):
                out[v].append(cycle[(i + step) % 3])
        for u, w in joins:
            out[u].append(w)
            out[w].append(u)
        # Coefficients through degree three, in the same vertex order for every mask.
        report = tuple(placements(induced(out, pair), 0, base) % base**4
                       for pair in combinations(range(11), 2))
        first_mask = reports.setdefault(report, mask)
        assert first_mask in (mask, mask ^ 15)
    assert len(reports) == 8


CHECKS = (
    ("12h 12i", check_mirrored_graphs),
    ("12i.1 12i.3", check_cycle_reversals),
    ("12i.4", check_square_reversal),
    ("12i.4", check_four_orientations),
    ("12j", check_cycle_counts),
)


def check_undisturbed():
    for _, check in CHECKS:
        check()
    print("Mirrored graphs, cycle reversals, shortest joining paths and cycle moments checked")


if __name__ == "__main__":
    check_undisturbed()
