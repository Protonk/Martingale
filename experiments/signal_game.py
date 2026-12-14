"""The two signed cycles in §§32d–32g. Run with sage -python."""

from fractions import Fraction
from functools import cache
from itertools import product


def check_extensions(d):
    n = 2 * d + 1
    forward = {(i, (i + 1) % n) for i in range(n)}
    backward = {(v, u) for u, v in forward}
    arcs = forward | backward

    def cycles(edges):
        def extend(v, unused):
            if not unused and (v, 0) in edges:
                yield {(v, 0)}
            for w in unused:
                if (v, w) in edges:
                    for rest in extend(w, unused - {w}):
                        yield {(v, w)} | rest

        return list(extend(0, {v for v, _ in edges} - {0}))

    assert set(map(frozenset, cycles(arcs))) == {frozenset(forward), frozenset(backward)}
    for u, v, direction in [(0, 1, forward), (1, 0, backward)]:
        path = {(u, n), (n, v)}
        assert cycles(arcs | path) == [(direction - {(u, v)}) | path]


def least_ticks(d, a, force_b, *, early_a=0, early_b=0, first_digit=None):
    """Minimize against a fixed (possibly mixed) reply given the signal time.

    Branch on every unread raw bit. For a fixed reply law the signs convey
    no information about the length, so their probes can be put last without
    changing the signal time. After the comparison any spare ticks can read
    the other signs. More than 2d spare ticks is dominated by reading them all.
    """
    block = (1 << d) - 1
    masks = [block << (i * d) for i in range(4)]

    @cache
    def finish(length_reads, a_wins):
        other = early_b if a_wins else early_a
        first = length_reads + 2 * d + other
        costs = []
        for extra in range(2 * d - other + 1):
            time = first + extra
            p = force_b(time)
            change = p if a_wins else 1 - p
            costs.append(time + change * (2 * d - other - extra))
        return min(costs)

    @cache
    def visit(seen, ones):
        low = high = 0
        for i, mask in enumerate(masks):
            if seen & mask == mask:
                digit = (ones & mask).bit_count() % 2
                low |= digit << i
                high |= digit << i
            else:
                high |= 1 << i
        if low >= a or high < a:
            return finish(seen.bit_count(), low >= a)

        return min(Fraction(visit(seen | bit, ones) + visit(seen | bit, ones | bit), 2)
                   for bit in probes if not seen & bit)

    probes = [1 << i for i in range(4 * d)]
    if first_digit is None:
        value = visit(0, 0)
    else:
        bit = 1 << (first_digit * d)
        value = Fraction(visit(bit, 0) + visit(bit, bit), 2)
    visit.cache_clear()
    return value


def reply_costs(d, a, prepare, *, early_b=0, pair_last=False):
    """Try both blind extensions and all maps from observed times to extensions."""
    costs = {}
    for x in range(16):
        j = next(j for j in range(1, 5)
                 if all((y < a) == (x < a) for y in range(16) if y >> (4 - j) == x >> (4 - j)))
        p = prepare if j == 1 else 0
        for extra, weight in [(0, 1 - p), (d, p)]:
            if weight == 0:
                continue
            signs = [0, early_b]
            signs[int(x < a)] = 2 * d
            signs[1] = max(signs[1], extra)
            if pair_last and j == 4 and x < a:
                signs[0] = early_b
            time = j * d + sum(signs)
            row = costs.setdefault(time, [0, 0])
            for b in (0, 1):
                ticks = time + 2 * d - signs[b]
                row[b] += weight * Fraction(ticks, 16)
    blind = max(map(sum, zip(*costs.values())))
    timed = max(map(sum, product(*costs.values())))
    return blind, timed


def check_first_sign(d, r):
    lower = max(least_ticks(d, 7, lambda t, b=b: b, early_b=r) for b in (0, 1))
    upper = reply_costs(d, 7, 0, early_b=r)[0]
    assert lower == upper == max(5 * d, Fraction(76 * d + 9 * r, 16))
    lower = least_ticks(d, 7, lambda t: int(t < 5 * d), early_b=r)
    upper = reply_costs(d, 7, 1, early_b=r, pair_last=True)[1]
    assert lower == upper == Fraction(84 * d + r, 16)


def check_one_answer(d, a):
    """Minimize for the product alone, including the option to compare products."""
    # Positive entries count unread bits. A completed digit b is stored as -b.
    @cache
    def probability_a(blocks):
        possible = [x for x in range(16)
                    if all(k > 0 or (x >> i) & 1 == -k for i, k in enumerate(blocks))]
        return Fraction(sum(x >= a for x in possible), len(possible))

    def length_choices(blocks, continuation):
        for i, k in enumerate(blocks):
            if k > 0:
                after = (k - 1,) if k > 1 else (0, -1)
                yield 1 + Fraction(sum(continuation(blocks[:i] + (n,) + blocks[i+1:])
                                       for n in after), len(after))

    @cache
    def comparison(blocks):
        if probability_a(blocks) in (0, 1):
            return 0
        return min(length_choices(blocks, comparison))

    @cache
    def cost(blocks, left, right):
        p = probability_a(blocks)
        if p in (0, 1):
            return left if p else right
        if not left and not right:
            # Average over the last sign. Equality ends the search immediately.
            return Fraction(comparison(blocks), 2)
        choices = list(length_choices(blocks, lambda h: cost(h, left, right)))
        if left:
            choices.append(1 + cost(blocks, left - 1, right))
        if right:
            choices.append(1 + cost(blocks, left, right - 1))
        return min(choices)

    n = 2 * d
    assert cost((d,) * 4, n, n) == Fraction(31 * d, 8)
    for blocks in product(range(-1, d + 1), repeat=4):
        p = probability_a(blocks)
        if 0 < p < 1:
            best = cost(blocks, n, n)
            assert best == comparison(blocks) + n
            assert 1 + cost(blocks, n - 1, n) == best + 1 - p
            assert 1 + cost(blocks, n, n - 1) == best + p
    cost.cache_clear()


def check_stopped_estimates(a):
    """Conditional probabilities for the leading-digit strategy in §§32d–32e."""
    def probability(lo, width):
        return Fraction(sum(x >= a for x in range(lo, lo + width)), width)

    by_time = {}
    for x in range(16):
        lo, width = 0, 16
        j = 0
        while 0 < probability(lo, width) < 1:
            half = width // 2
            assert 2 * probability(lo, width) == (
                probability(lo, half) + probability(lo + half, half))
            lo += half if x >= lo + half else 0
            width = half
            j += 1
        assert probability(lo, width) == int(x >= a)
        # Units of d. On a first-digit decision Alice reads d extra signs.
        by_time.setdefault(max(4, j + 2), []).append(probability(lo, width))
    assert sum(map(sum, by_time.values())) / 16 == Fraction(16 - a, 16)
    if a == 7:
        now = by_time[4]
        later = by_time[5] + by_time[6]
        assert sum(now) / len(now) == Fraction(2, 3)
        assert sum(later) / len(later) == Fraction(1, 4)


def check_clock_estimates():
    for a in (5, 7):
        check_stopped_estimates(a)


def check_cycle_extensions():
    for d in range(1, 7):
        check_extensions(d)


def check_clock_readings():
    for d in (1, 2):
        timed = Fraction(21 * d, 4)
        for a, blind in [(5, timed), (7, 5 * d)]:
            assert least_ticks(d, a, lambda t: 1) == blind
            assert reply_costs(d, a, 0)[0] == blind
            assert reply_costs(d, a, 1)[1] == timed

        def cutoffs(t):
            return Fraction(int(t < 4 * d) + int(t < 5 * d), 2)

        assert least_ticks(d, 7, cutoffs, first_digit=3) == timed
        for i in range(3):
            assert least_ticks(d, 7, cutoffs, first_digit=i) > timed
        assert least_ticks(d, 7, cutoffs, early_a=1) > timed


def check_signs_and_prices():
    for d in (1, 2):
        timed = Fraction(21 * d, 4)
        for r in range(d + 1):
            check_first_sign(d, r)

        mixed = least_ticks(d, 7, lambda t: Fraction(t < 4 * d, 2))
        assert mixed == timed
        for i in range(17):
            price = Fraction(i * d, 16)
            p = max(Fraction(1, 2), 1 - price / d)
            blind, bought = reply_costs(d, 7, p)
            assert max(blind, bought - price) == max(5 * d, mixed - price / 2)
    check_first_sign(3, 1)


def check_product_costs():
    for d in range(1, 5):
        for a in (5, 7):
            check_one_answer(d, a)
    print("Product alone: optimal cost and both first-sign penalties at every undecided length state through d=4")


CHECKS = (
    ("32d 32e", check_clock_estimates),
    ("32d", check_cycle_extensions),
    ("32d 32e", check_clock_readings),
    ("32f", check_signs_and_prices),
    ("32g", check_product_costs),
)


def check_signal_game():
    for _, check in CHECKS:
        check()
    print("Extensions through 13 vertices, adaptive first probes, the 1/16 tick on seven vertices and 17 clock prices")


if __name__ == "__main__":
    check_signal_game()
