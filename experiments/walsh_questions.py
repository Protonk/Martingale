"""Exact checks of the Walsh weights, continuation lists and parity questions in §§32j–32m."""

from functools import cache
from itertools import product


def sign(x, v):
    return 1 - 2 * ((x & v).bit_count() % 2)


def walsh(row):
    """Unnormalized character sums, in binary order."""
    result = list(row)
    width = 1
    while width < len(result):
        for i in range(0, len(result), 2 * width):
            for j in range(i, i + width):
                x, y = result[j], result[j + width]
                result[j], result[j + width] = x + y, x - y
        width *= 2
    return result


def check_weights():
    # Reuse the early and late probes of the nine-pair calculation, with one of each.
    size = 512
    low = 15
    shifts = [u for u in range(size) if u.bit_count() <= 1]
    late = [v for v in range(size) if (v & ~low).bit_count() <= 1]
    total = [0] * size
    for state, t in product((0, 1), range(size)):
        row = [0] * size
        for v in late:
            row[v] = (-1)**state * sign(t, v & ~low)
        for x, a in enumerate(walsh(row)):
            total[x] += a * a
    # Clear the denominators: mu has denominator M * V_p * size^3.
    mass = [sum(total[x ^ d] for d in shifts) for x in range(size)]
    assert sum(mass) == 2 * len(shifts) * size**2 * len(late)
    for u in range(size):
        early = u & low
        q = int(early.bit_count() <= 1)
        beta = q * sum(sign(u, v) * sign(early, v) * sign(u, v & ~low) for v in late)
        assert beta * beta * size <= q * len(shifts) * mass[u]

    # All subcubes of the six-bit example, comparing the two orders of squaring.
    k = 3
    words = range(1 << (2 * k))
    row = [cycle_sign(v, k) for v in words]
    spectrum = walsh(row)
    assert sum(a * a for a in spectrum) == len(words)**2
    for block in words:
        inside = [v for v in words if v & ~block == 0]
        outside = [v for v in words if v & block == 0]
        for z in inside:
            weight = sum(spectrum[z | b]**2 for b in outside)
            shared = sum(sum(sign(z, a) * row[a | b] for a in inside)**2 for b in outside)
            assert weight == len(outside) * shared
    print("Walsh weights checked on nine-bit histories and all six-bit blocks")


@cache
def masks(length, bound):
    """Powering construction. Keep distinct masks, since only the span is needed."""
    from sage.all import GF

    if length == 1:
        return (0, 1)
    order = 1 << (bound * (length - 1)).bit_length()
    field = GF(order, 'z')
    result = set()
    for a in field:
        powers = [int((a**i).to_integer()) for i in range(length)]
        for linear in range(order):
            result.add(sum(((linear & x).bit_count() % 2) << i for i, x in enumerate(powers)))
    return tuple(sorted(result))


def continuation_list(n, continuation):
    """Recover possible histories using only the continuation with a single further read."""
    from sage.all import matrix, QQ, vector

    blocks = {}

    def prepare(first, length):
        block_masks = masks(length, n + 1)
        rows = [[continuation(t, v << first) for v in block_masks]
                for t in [0] + [1 << i for i in range(n)]]
        blocks[first, length] = block_masks, matrix(QQ, rows).row_space()
        if length > 1:
            half = length // 2
            prepare(first, half)
            prepare(first + half, length - half)

    def join(first, length):
        if length == 1:
            candidates = [0, 1]
        else:
            half = length // 2
            left = join(first, half)
            right = join(first + half, length - half)
            candidates = [a | (b << half) for a in left for b in right]
        block_masks, space = blocks[first, length]
        kept = [z for z in candidates if vector(QQ, [sign(z, v) for v in block_masks]) in space]
        assert len(kept) <= n + 1
        return kept

    prepare(0, n)
    return set(join(0, n))


def check_continuations():
    for n in range(1, 9):
        k = (n + 1).bit_length() - 1
        rows = list(range(1, 1 << k)) + [0] * (n - (1 << k) + 1)
        image = [sum(((b & row).bit_count() % 2) << i for i, row in enumerate(rows))
                 for b in range(1 << k)]
        marks = {u: min(u ^ delta for delta in image) for u in range(1 << n)}
        assert len(set(marks.values())) == 1 << (n - k)
        reads = []
        for v in range(1 << n):
            which = 0
            for i, row in enumerate(rows):
                if v & (1 << i):
                    which ^= row
            reads.append(0 if not which else 1 << rows.index(which))

        def reply(c, t, v):
            return sign(c, v) * sign(t ^ c, reads[v])

        assert all(reply(c, u, v) == sign(u, v)
                   for u, c in marks.items() for v in range(1 << n))
        if n in (6, 7):
            c = max(marks.values())
            recovered = continuation_list(n, lambda t, v: reply(c, t, v))
            assert recovered == {u for u in marks if marks[u] == c}
    print("One-read marks through eight bits; recovered whole cosets at six and seven")


def cycle_sign(mask, k):
    t = sum(((mask >> (2 * i)) & 1) << i for i in range(k))
    return reduced_sign(t, k)


def reduced_sign(t, k):
    adjacent = t & ((t << 1) | (t >> (k - 1)))
    return -1 if t.bit_count() == 1 or (t.bit_count() == 2 and adjacent) else 1


def check_questions():
    # The three accepting endings at six copies. Their XOR gives the false ending.
    assert all(sign(0, p) in {sign(x, p) for x in (1, 2, 3)} for p in range(4))
    for gate in product((0, 1), repeat=4):
        legal = {a | (b << 1) | (gate[2 * a + b] << 2) for a, b in product((0, 1), repeat=2)}
        for x in range(8):
            matches = [{y for y in legal if sign(x, p) == sign(y, p)} for p in range(8)]
            assert all(u & v for u, v in product(matches, repeat=2)) == (x in legal)

    for k in range(3, 9):
        words = range(1 << (2 * k))
        spectrum = walsh(cycle_sign(p, k) for p in words)
        solutions = [x for x in words if all(x & (3 << (2 * i)) for i in range(k))]
        assert len(solutions) == 3**k
        assert all(spectrum[x] == 0 for x in solutions)
        assert spectrum[0] == len(words) - 4 * k * (1 << k)
        if k == 3:
            assert {x: a for x, a in enumerate(spectrum) if a} == {0: -32, 5: 32, 17: 32, 20: 32}
            support = [{x for x in solutions if sign(x, p) == cycle_sign(p, k)} for p in words]
            assert min(len(a & b) for a, b in product(support, repeat=2)) == 3
            assert sum(not (support[p] & support[q] & support[p ^ q])
                       for p, q in product(words, repeat=2)) == 1536

    for k in range(3, 11):
        # Each retained first-bit mask has exactly 2^k preimages.
        answers = [reduced_sign(t, k) for t in range(1 << k)]
        changes = sum(a * b != answers[p ^ q]
                      for p, a in enumerate(answers) for q, b in enumerate(answers))
        assert changes == 6 * k * (1 << k) - 24 * k * (k - 1) + 24 * (k == 3)
        assert all(answers[1 << i] * answers[1 << ((i + 1) % k)] !=
                   answers[(1 << i) ^ (1 << ((i + 1) % k))] for i in range(k))
    print("Every two of the 64 questions have a witness; 1536 of 4096 triples disagree")


CHECKS = (
    ("32j", check_weights),
    ("32k", check_continuations),
    ("32l 32m", check_questions),
)


def check_walsh_questions():
    for _, check in CHECKS:
        check()


if __name__ == "__main__":
    check_walsh_questions()
