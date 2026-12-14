"""Independent counts for Fable's two-exception search and §§12i.5–12i.9.

With PRINT=1 fam output files as arguments, check every cover of every MATCH.
"""

from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

if __package__:
    from .undisturbed import complete_covers, spanning_count
else:
    from undisturbed import complete_covers, spanning_count


def graph_pair(line):
    left, right = line.split(" D: ", 1)[1].split(" | D': ")

    def read_rows(text):
        rows = []
        for item in text.split():
            tail, heads = item.split(">")
            assert int(tail) == len(rows)
            rows.append(tuple(map(int, heads.split(","))))
        return tuple(rows)

    return read_rows(left), read_rows(right)


def rook_value(out, removed, base, diagonal=0):
    """Evaluate the placement polynomial with arc weight base and diagonal weight diagonal."""
    rows = []
    for v, row in enumerate(out):
        if v in removed:
            continue
        choices = [(1 << w, base) for w in row if w not in removed]
        if diagonal:
            choices.append((1 << v, diagonal))
        rows.append(choices)
    future = [0] * (len(rows) + 1)
    for i in reversed(range(len(rows))):
        future[i] = future[i + 1] | sum(head for head, _ in rows[i])

    counts = {0: 1}
    for i, heads in enumerate(rows):
        following = Counter()
        for used, weight in counts.items():
            following[used & future[i + 1]] += weight
            for head, factor in heads:
                if not used & head:
                    following[(used | head) & future[i + 1]] += factor * weight
        counts = following
    return counts[0]


def check_family_examples():
    report = Path(__file__).resolve().parents[1] / "references/calculations/twelve/fam/fam_output.txt"
    results = []
    for line in report.read_text().splitlines():
        if "nearest misses with opposite Hamiltonicity" not in line:
            continue
        graphs = graph_pair(line)
        n = len(graphs[0])
        # At most three choices per row, including the empty choice.
        base = 3**n + 1
        unequal = {}
        for size in range(3):
            for removed in combinations(range(n), size):
                left, right = (rook_value(g, removed, base) for g in graphs)
                if left != right:
                    assert size == 2
                    unequal[removed] = (left, right)
        results.append((n, len(unequal), *(spanning_count(g, 0) for g in graphs)))
        if n == 14:
            assert set(unequal) == {tuple(sorted((u, w))) for u in (0, 3, 6) for w in (1, 9, 12)}
            assert [value // base**3 % base for value in unequal[0, 1]] == [866, 864]
    assert results == [(13, 30, 1, 0), (14, 9, 1, 0), (15, 9, 1, 0), (16, 11, 1, 0),
                       (16, 9, 1, 0), (17, 11, 2, 0), (17, 9, 1, 0)]
    print("Hamilton cycles and every named rook polynomial through two deletions checked on seven pairs")


def three_exception_graph(distance, far_distance, reverse):
    z, a, b, c, r, m, s, p, q, ta, tc, v, w = range(13)
    out = [[] for _ in range(13)]
    for square in ((z, a, b, c), (z, r, m, s)):
        step = -1 if reverse else 1
        for i, tail in enumerate(square):
            out[tail].append(square[(i + step) % 4])
    for tail, head in ((p, ta), (ta, q), (p, tc), (tc, q), (q, p), (q, v), (v, w), (w, p)):
        out[tail].append(head)
    for start, end, length in ((a, ta, distance), (c, tc, distance), (b, s, 1),
                               (v, m, far_distance), (r, w, far_distance)):
        last = start
        for _ in range(length - 1):
            new = len(out)
            out.append([last])
            out[last].append(new)
            last = new
        out[last].append(end)
        out[end].append(last)
    return tuple(tuple(sorted(row)) for row in out)


def check_four_cards():
    for d, far_distance in ((1, 2), (1, 3), (2, 3), (2, 4), (3, 5)):
        graphs = [three_exception_graph(d, far_distance, reverse) for reverse in (False, True)]
        assert [spanning_count(graph, 0) for graph in graphs] == [1, 0]
        for graph in graphs:
            exceptional = [u for u, row in enumerate(graph) if all(u not in graph[v] for v in row)]
            assert exceptional == [0, 7, 8]
        n = len(graphs[0])
        base = 3**n + 1
        power = base**(d + 3)
        discrepancy = {}
        for removed in combinations(range(n), 2):
            left, right = (rook_value(graph, removed, base) for graph in graphs)
            assert left % power == right % power
            pair = (left // power % base, right // power % base)
            if pair[0] != pair[1]:
                discrepancy[removed] = pair[0] - pair[1]
            if (d, far_distance, removed) == (1, 3, (4, 7)):
                assert pair == (9490, 9489)
        contrast = sum(sign * discrepancy.get(pair, 0) for pair, sign in
                       (((4, 7), 1), ((4, 8), -1), ((6, 7), -1), ((6, 8), 1)))
        if far_distance == d + 1:
            # The path from m to v contributes (1 - (-1)) * (0 - (-1)).
            assert contrast == 6
        else:
            assert contrast == 4
            assert set(discrepancy) == {(4, 7), (4, 8), (6, 7), (6, 8)}
    print("Three exceptional vertices: opposite Hamiltonicity and the four-card contrasts 4 and 6 checked")


def check_matching_covers(path):
    pairs = covers = 0
    with path.open() as records:
        for line in records:
            if not line.startswith("MATCH "):
                continue
            pairs += 1
            for g in graph_pair(line):
                count = 0
                for successor in complete_covers(g):
                    assert any(successor[w] == v for v, w in enumerate(successor))
                    count += 1
                assert count > 0
                covers += count
    return pairs, covers


if __name__ == "__main__":
    check_family_examples()
    check_four_cards()
    for filename in sys.argv[1:]:
        pairs, covers = check_matching_covers(Path(filename))
        print(f"{filename}: checked {covers} covers on the two sides of {pairs} matching pairs")
