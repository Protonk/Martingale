"""Exact checks of the word and bit samplers in §§32n–32u."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def words(m, table):
    """Zero is distinguished. The final bit gives two tags per accepting input."""
    return [0] + [(1 << (m + 1)) | (y << 1) | b
                  for y in range(1 << m) if (table >> y) & 1 for b in (0, 1)]


def widths(outputs):
    """Collapse equal subtrees bottom up. None denotes a blank."""
    mixed = object()
    level = list(outputs)
    profile = []
    while len(level) > 1:
        level = [x if x == y else mixed for x, y in zip(level[::2], level[1::2])]
        profile.append(level.count(mixed))
    return profile[::-1]


def minimum(n, k):
    return [1 + ((k - 1) >> (n - d)) for d in range(n)]


def leaves(outputs):
    """Traverse from the root, stopping at each constant block of addresses."""
    n = len(outputs).bit_length() - 1
    blanks, other = [0] * (n + 1), [0] * (n + 1)

    def visit(lo, size, d):
        first = outputs[lo]
        if all(outputs[i] == first for i in range(lo + 1, lo + size)):
            (blanks if first is None else other)[d] += 1
        else:
            half = size // 2
            visit(lo, half, d + 1)
            visit(lo + half, half, d + 1)

    visit(0, 1 << n, 0)
    return blanks, other


def estimate(blanks, other, p, b, r):
    """Read only the lists allowed in §32t. The second return is the stopping depth."""
    n = len(blanks) - 1
    width = 1 - blanks[0] - other[0]
    for j in range(1, n + 1):
        listed = blanks[j] + (other[j] if j < n else 0)
        if listed >= 2 * p + 2 * b + 4:
            upper = (width - p - 2) << (n - j + 1)
            return (upper - 1) >> (r + 1), j
        width = 2 * width - listed
    occupied = (1 << n) - sum(count << (n - j) for j, count in enumerate(blanks))
    return (occupied - 1 + (1 << r)) >> (r + 1), None


def check_placements():
    stopped = set()
    for n in (2, 3, 4):
        for k in range(1, (1 << (n - 1)) + 2, 2):
            optimum = minimum(n, k)
            for places in combinations(range(1 << n), k):
                row = [None] * (1 << n)
                for i in places:
                    row[i] = i
                full = widths(row)
                erased = widths([int(x is not None) for x in row])
                blanks, other = leaves(row)
                assert sum(other) == other[n] == k
                assert sum(blanks) == ((1 << n) - k).bit_count() + sum(full) - sum(optimum)
                if all(2 * u <= 3 * v + 2 for u, v in zip(full, optimum)):
                    a, j = estimate(blanks, other, 1, 0, 0)
                    assert k // 2 <= a and 2 * a <= 3 * (k // 2)
                    stopped.add(j)
                assert all(head >= bound for head, bound in zip(full, optimum))
                assert all(head >= 1 for head in erased)
                if places == tuple(range(k)):
                    assert full == optimum and erased == [1] * n
    assert stopped == {None, 4}
    print("Both minima, blank totals and the half-error estimate checked through four tosses")


def check_perturbations():
    # The thirteen target words correspond to three solutions with one unused input.
    n, k = 6, 13
    optimum = minimum(n, k)
    stops = set()
    early = False
    tried = 0
    for stride in (1, 2, 4):
        for groups in range(1, k + 1):
            places = list(range(0, stride * groups, stride))
            places.extend(i for offset in range(1, stride)
                          for i in range(offset, stride * groups, stride))
            if len(places) < k:
                continue
            row = [None] * (1 << n)
            for label, i in enumerate(places[:k]):
                row[i] = label
            for i, replacement in product(range(1 << n), [None, *range(k + 1)]):
                if row[i] == replacement:
                    continue
                changed = row.copy()
                changed[i] = replacement
                profile = widths(changed)
                blanks, other = leaves(changed)
                assert other[n] >= k - 2
                assert sum(blanks) <= ((1 << n) - k).bit_count() + sum(profile) - sum(optimum) + 1
                if any(2 * u > 3 * v + 2 for u, v in zip(profile, optimum)):
                    continue
                a, j = estimate(blanks, other, 1, 1, 1)
                assert 3 <= a <= 4
                stops.add(j)
                early |= sum(other[:-1]) > 0
                tried += 1
    assert early and None in stops and n in stops and any(j and j < n for j in stops)
    print(f"One changed address checked on {tried} admissible trees, including early returns")


def check_intervals():
    # Take upper and lower endpoints independently at adjacent prefixes.
    spare = False
    for n in range(3, 12):
        for e in (Fraction(1, 2), Fraction(1, n), Fraction(1, 1 << (n - 1).bit_length() ** 2)):
            alpha = e / (2 * n + 2)
            for stride in (1, 3):
                table = sum(1 << y for y in range(0, 1 << (n - 2), stride))
                accepted = words(n - 2, table)
                k = len(accepted)
                row = [None] * (1 << n)

                def place(start, h, prefix, group):
                    estimate = len(group) * (1 + alpha if prefix % 2 else 1)
                    length = int((1 + alpha) ** h * estimate)
                    assert length >= len(group)
                    if not h:
                        assert length == len(group)
                        if length:
                            assert row[start] is None
                            row[start] = group[0]
                    elif group:
                        end = start
                        for bit in (0, 1):
                            child = [x for x in group if ((x >> (h - 1)) & 1) == bit]
                            end += place(end, h - 1, 2 * prefix + bit, child)
                        assert end <= start + length
                    return length

                length = place(0, n, 0, accepted)
                spare |= length > k
                assert k <= length <= (1 + e) * k
                assert [v for v in row if v is not None] == accepted
                assert all(u < (1 + e) * v + 1 for u, v in zip(minimum(n, length), minimum(n, k)))
    assert spare
    print("Rounded interval lengths checked through eleven tosses at three precisions")


def check_images():
    """Test the finite hashing step with a two-element cutoff and two output bits."""
    domain = range(8)
    maps = [[sum(((x & row).bit_count() % 2) << i for i, row in enumerate(matrix))
             for x in domain] for matrix in product(domain, repeat=2)]
    for x, y in combinations(domain, 2):
        assert 4 * sum(a[x] == a[y] for a in maps) == len(maps)
    outcomes = set()
    for table in range(256):
        support = [x for x in domain if (table >> x) & 1]
        for a in maps:
            image = {a[x] for x in support}
            if len(image) != len(support):
                continue
            count = sum(any(a[x] == z for x in support) for z in range(4))
            outcomes.add("large image" if count > 2 else "small image")
            answer = min(count, 2)
            break
        else:
            assert len(support) > 2
            outcomes.add("no injection")
            answer = 2
        assert answer == min(table.bit_count(), 2)
    assert len(outcomes) == 3
    print("All 64 linear maps from three bits to two and capped counts on all 256 supports checked")


def check_buckets():
    tried = 0
    for m in range(4):
        n = m + 2
        for table in range(1 << (1 << m)):
            accepted = words(m, table)
            for bits in range(n + 1):
                count = 1 << bits
                for offset in range(n + 1 - bits):
                    buckets = [[] for _ in range(count)]
                    for x in accepted:
                        buckets[(x >> offset) & (count - 1)].append(x)
                    t = max(map(len, buckets))
                    length = t * count
                    if length > 1 << n or min(map(len, buckets)) * 2 < t:
                        continue
                    tried += 1
                    row = [None] * (1 << n)
                    encode = {}
                    for i, bucket in enumerate(buckets):
                        for j, x in enumerate(bucket):
                            encode[x] = j * count + i
                            row[encode[x]] = x
                    assert all(0 <= encode[x] < length and row[encode[x]] == x for x in accepted)
                    assert all(x is None or encode[x] == i for i, x in enumerate(row))
                    assert None not in row[:(length + 1) // 2]
                    assert Counter(row) == Counter(accepted + [None] * (len(row) - len(accepted)))
                    assert any(x for x in row[:2]) == bool(table)
                    # Continue all the way to n inside the rectangle, even on unused slots.
                    live = [1 + ((length - 1) >> (n - d)) for d in range(n)]
                    assert all(a <= b <= 2 * c
                               for a, b, c in zip(widths(row), live, minimum(n, len(accepted))))
    print(f"Two-address search and the factor two checked on {tried} bucket layouts")


def check_thresholds():
    for m in range(4):
        size = 1 << m
        for table, j in product(range(1 << size), range(1, size + 1)):
            selector = table | (((1 << (size - j)) - 1) << size)
            k = len(words(m + 1, selector))
            assert k == 1 + 2 * (table.bit_count() + size - j)
            assert (minimum(m + 3, k)[2] > 1) == (table.bit_count() >= j)
            # Three unused bits give eight additional words at the midpoint.
            r = 3
            upper = (size - j) * (1 << r) + (1 << (r - 1))
            enlarged = sum(((selector >> y) & 1) << ((y << r) + z)
                           for y, z in product(range(size), range(1 << r)))
            enlarged |= ((1 << upper) - 1) << (size << r)
            kp = len(words(m + r + 1, enlarged))
            capacity = 1 << (m + r + 1)
            assert kp == capacity + 1 + (1 << r) * (2 * (table.bit_count() - j) + 1)
            for error in range(-6, 7):
                assert (kp + error > capacity) == (table.bit_count() >= j)
                assert 1 + abs(error) < capacity
                # The other two rows use only free bits, without the selector.
                measured = 1 + (table.bit_count() << (r + 1)) + error
                if measured >= 0:
                    assert ((measured - 1 + (1 << r)) >> (r + 1)) == table.bit_count()
    print("All selector thresholds through three inputs checked, including six addresses of error")


def check_mean():
    for h in range(2, 17):
        n = 3 * h
        occupied = {i << h for i in range(1 << h)} | {1}
        cursors = occupied
        cost = 0
        nodes = 0
        for depth in reversed(range(n)):
            cursors = {x >> 1 for x in cursors}
            cost += len(cursors) << (n - depth)
            nodes += len(cursors)
            if depth == 2 * h:
                assert len(cursors) == 1 << h
        optimum = minimum(n, len(occupied))
        assert nodes - sum(optimum) == h * ((1 << h) - 2)
        assert optimum[2 * h] == 2
        best = sum(width << (n - d) for d, width in enumerate(optimum))
        assert 0 < cost - best < (2 * h) << (n - h)
    print("Excess mean and width 2^h versus two checked through h = 16")


def check_fixed_strings():
    for h in range(1, 9):
        size = 1 << h
        n = 2 * h + 2
        row = [None] * (1 << n)
        row[0] = 0
        for x in range(size):
            for bit in (0, 1):
                i = (1 << (n - 1)) | (x << (h + 1)) | (x << 1) | bit
                row[i] = i
        assert widths(row)[h + 1] == size + 1
        assert minimum(n, 2 * size + 1)[h + 1] == 2
    print("Fixed coin strings compared with the law on equality through sixteen inputs")


CHECKS = (
    ("32n 32r 32s", check_placements),
    ("32o", check_buckets),
    ("32p", check_thresholds),
    ("32p 32r", check_mean),
    ("32q", check_fixed_strings),
    ("32s 32t", check_intervals),
    ("32t", check_perturbations),
    ("32u", check_images),
)


def check_unfinished_strings():
    for _, check in CHECKS:
        check()


if __name__ == "__main__":
    check_unfinished_strings()
