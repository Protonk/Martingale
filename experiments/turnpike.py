"""Reproduce the finite calculations in “the master's tools?” with sage -python."""

from collections import Counter
from functools import cache
from itertools import combinations, count, islice, permutations, product
from math import comb, factorial, gcd, isqrt, prod

A = (0, 1, 4, 10, 12, 17)
B = (0, 1, 8, 11, 13, 17)
D0 = Counter((*range(1, 14), 16, 17))


def distances(points):
    return Counter(abs(y - x) for x, y in combinations(points, 2))


def reflect(ruler):
    return tuple(ruler[-1] - x for x in reversed(ruler))


RULERS = (A, B, reflect(A), reflect(B))

def census():
    candidates = list(combinations(range(1, 17), 4))
    assert len(candidates) == 1820
    rulers = set()
    for marks in candidates:
        ruler = (0, *marks, 17)
        if distances(ruler) == D0:
            rulers.add(ruler)
    assert rulers == set(RULERS)
    print(f"{len(candidates)} candidates, {len(rulers)} normalized realizations")
    return RULERS


def atom_values(n, size):
    """Enumerate the positive multiples of n which are not multiples of n squared."""
    return list(islice((n * j for j in count(1) if j % n), size))


def arithmetic(rulers=RULERS):
    moment_differences = []
    for n in range(2, 24):
        atoms = atom_values(n, 18)
        points = [tuple(atoms[j] for j in ruler) for ruler in (A, B)]
        assert all(atoms[j] == n * (1 + j + j // (n - 1)) for j in range(18))
        first, second = map(distances, points)
        assert (first == second) == (n == 2 or n >= 19)
        if 3 <= n <= 18:
            totals = [sum(d * d * count for d, count in data.items()) for data in (first, second)]
            difference, remainder = divmod(totals[0] - totals[1], n * n)
            assert remainder == 0
            moment_differences.append(difference)
    assert moment_differences == [48, 37, 19, 49, 33, 31, 31, 12, 12, -21, 12, -47, 12, 12, 12, 12]
    print("Squared-distance differences, n = 3 through 18:", *moment_differences)

    sums = []
    for ruler in rulers:
        triangular = [x * (x - 1) // 2 for x in ruler]
        observed = sum(d * count for d, count in distances(triangular).items())
        assert observed == sum((2 * j - 5) * x for j, x in enumerate(triangular))
        sums.append(observed)
    assert sums == [917, 941, 1067, 1043]
    print("Triangular-gate distance sums for A, B and their mirrors:", *sums)


def port(contact, ruler):
    first_gap = ruler[1] - ruler[0]
    if contact == "left":
        return first_gap
    if contact == "larger":
        return max(first_gap, ruler[-1] - ruler[-2])
    raise ValueError(f"unknown contact {contact!r}")


def check_small_diameters():
    for diameter in range(1, 12):
        profiles = {}
        for count in range(diameter):
            for interior in combinations(range(1, diameter), count):
                ruler = (0, *interior, diameter)
                profile = frozenset(distances(ruler).items())
                profiles.setdefault(profile, set()).add(min(ruler, reflect(ruler)))
        if diameter < 11:
            assert all(len(classes) == 1 for classes in profiles.values())

    first = (0, 1, 2, 6, 8, 11)
    second = (0, 1, 6, 7, 9, 11)
    assert profiles[frozenset(distances(first).items())] == {first, second}
    settings = (first, second, reflect(first), reflect(second))
    assert [port("left", s) for s in settings] == [1, 1, 3, 2]
    assert [port("larger", s) for s in settings] == [3, 2, 3, 2]
    print("Distance profiles through diameter 11 and the four smaller ruler settings checked")


def build(description):
    """Wire the comparisons and load the literals of a closed, one-generation circuit."""
    contact, neighbours, rulers = description
    readings = [port(contact, ruler) for ruler in rulers]
    cells = []
    for v, ruler in enumerate(rulers):
        incoming = tuple(readings[w] for w in neighbours[v])
        cells.append((readings[v], incoming, ruler, reflect(ruler)))

    def emit():
        settings = tuple(mirror if reading in incoming else ruler
                         for reading, incoming, ruler, mirror in cells)
        return contact, neighbours, settings

    return emit


def check_reachability(contact, successors, fixed):
    """Follow each orbit to a repeat, checking the bound on the first fixed generation."""
    for initial, child in successors.items():
        if contact == "larger":
            assert successors[child] == initial
        if child in fixed:
            continue
        seen = set()
        current = child
        while current not in seen:
            assert current not in fixed
            seen.add(current)
            current = successors[current]


def check_graphs(rulers=RULERS):
    edges = list(combinations(range(4), 2))
    contacts = (("larger", 2), ("left", 3))
    assignments = tuple(product(rulers, repeat=4))
    for edge_mask in range(1 << len(edges)):
        pairs = [edge for i, edge in enumerate(edges) if edge_mask & (1 << i)]
        neighbours = tuple(tuple(w for w in range(4) if (min(v, w), max(v, w)) in pairs)
                           for v in range(4))
        for contact, q in contacts:
            colourable = any(all(colours[v] != colours[w] for v, w in pairs)
                             for colours in product(range(q), repeat=4))
            successors = {}
            for settings in assignments:
                kind, wiring, child = build((contact, neighbours, settings))()
                assert (kind, wiring) == (contact, neighbours)
                successors[settings] = child
            fixed = {settings for settings, child in successors.items() if child == settings}
            assert bool(fixed) == colourable
            check_reachability(contact, successors, fixed)
            if len(pairs) == 6:
                assert not fixed
            if not pairs:
                assert len(fixed) == 4 ** 4
    triangle = ((1, 2), (0, 2), (0, 1))
    fixed = 0
    for settings in product(rulers, repeat=3):
        description = ("left", triangle, settings)
        output = build(description)()
        if output == description:
            assert build(output)() == description
            fixed += 1
    assert fixed == 12
    print("Fixed descriptions and all forward orbits checked on 64 labelled four-vertex graphs")
    print("Reproducing descriptions on the triangle with the left contact:", fixed)


def check_products(rulers=RULERS):
    for m in range(1, 4):
        supports = set()
        common = None
        for settings in product(rulers, repeat=m):
            points = tuple(sorted(sum(x * 18 ** j for j, x in enumerate(digits))
                                  for digits in product(*settings)))
            assert len(set(points)) == 6 ** m
            assert points[0] == 0 and points[-1] == 18 ** m - 1
            record = distances(points)
            if common is None:
                common = record
            assert record == common
            supports.add(points)
        assert len(supports) == 4 ** m
        entries = sum(common.values())
        print(f"Cells = {m}: {len(supports)} distinct rulers, one list of {entries} distances")


def level_start(depth):
    return (depth + 1) * (1 << depth) + 2


def check_sibling_swaps():
    """Compare the binary blocks in (12) with subtraction of the actual atom tapes."""
    last_depth = 8
    atoms = atom_values(2, 1 << (last_depth + 1))
    words = [format(atom, "b") for atom in atoms]
    ordinary = "".join(words)
    initial_value = int(ordinary, 2)

    for mask in range(1 << last_depth):
        ordered = words.copy()
        difference = bytearray(b"0" * len(ordinary))
        for depth in range(1, last_depth + 1):
            if not mask & (1 << (depth - 1)):
                continue
            first_word = 1 << depth
            ordered[first_word], ordered[first_word + 1] = ordered[first_word + 1], ordered[first_word]
            width = depth + 3
            first_digit = level_start(depth)
            offset = first_digit + width - 3  # zero-based start of the ones in (12)
            difference[offset:offset + width] = b"1" * width
        swapped = "".join(ordered)
        assert int(swapped, 2) - initial_value == int(difference, 2)
        assert sum(a != b for a, b in zip(ordinary, swapped)) == 2 * mask.bit_count()
        for depth in range(1, last_depth + 1):
            indicator = (mask >> (depth - 1)) & 1
            start = level_start(depth)
            assert int(swapped[start + depth - 1]) == indicator
            if depth >= 2:
                assert swapped.index("0" * depth) + 1 == start + 1 + (depth + 3) * indicator
    print(f"All {1 << last_depth} swap schedules through depth {last_depth} agree with the binary difference")


def depth_at(position):
    """Locate a fractional digit after the initial word 10."""
    low, high = 0, position.bit_length()
    while high - low > 1:
        mid = (low + high) // 2
        if level_start(mid) <= position:
            low = mid
        else:
            high = mid
    return low


def ordinary_digit(position):
    if position < 1:
        raise ValueError("positions start at one")
    if position <= 2:
        return int(position == 1)
    depth = depth_at(position)
    width = depth + 3
    word, offset = divmod(position - level_start(depth), width)
    atom = 4 * ((1 << depth) + word) + 2
    return (atom >> (width - 1 - offset)) & 1


def passage_digit(position, first_halt_within):
    """Digit of Y_e. The callback simulates only the requested number of steps."""
    if position <= 2:
        return ordinary_digit(position)
    depth = first_halt_within(depth_at(position))
    if depth is None:
        return ordinary_digit(position)
    start = level_start(depth)
    remote_depth = 4 * start
    if position < start + remote_depth + 3:
        return int(position in (start, start + remote_depth + 1))
    shift = remote_depth - depth
    if remote_depth >= position.bit_length():
        return ordinary_digit(position - shift)
    short_start = level_start(remote_depth) + shift
    if position < short_start:
        return ordinary_digit(position - shift)
    if position < short_start + depth + 3:
        return int(position in (short_start, short_start + depth + 1))
    return ordinary_digit(position)


def check_first_passages():
    last_depth = 8
    atoms = atom_values(2, 1 << (last_depth + 2))
    original = "".join(format(atom, "b") for atom in atoms)
    ones = 0
    for position, bit in enumerate(original, 1):
        ones += int(bit)
        assert 4 * ones > position
        assert passage_digit(position, lambda _: None) == int(bit)

    for depth in range(1, last_depth + 1):
        def first_halt_within(budget):
            return depth if depth <= budget else None

        start = level_start(depth)
        boundary = start - 1
        for value in range(1 << depth):
            offset = start + (depth + 3) * value
            assert original[offset:offset + depth] == format(value, f"0{depth}b")
        prior_ones = original[:boundary].count("1")
        remote_depth = 4 * start
        imported = format(4 * (1 << remote_depth) + 2, "b")
        assert 2 * prior_ones - boundary == (1 << depth) - 1
        assert level_start(depth + 1) - 1 == 4 * prior_ones + 1

        # The far end of the exchange lies beyond these directly enumerated words.
        prefix = original[:boundary] + imported + original[boundary + depth + 3:][:32]
        ones = 0
        first = None
        for position, bit in enumerate(prefix, 1):
            ones += int(bit)
            if first is None and 4 * ones <= position:
                first = position
            assert passage_digit(position, first_halt_within) == int(bit)
        assert first == (depth + 2) * (1 << (depth + 1)) + 4

        # Check both joins at the remote end by writing its three neighbouring words.
        remote_index = 1 << remote_depth
        previous = format(4 * (remote_index - 1) + 2, "b")
        short = format(4 * (1 << depth) + 2, "b")
        following = format(4 * (remote_index + 1) + 2, "b")
        window = previous[-8:] + short + following[:8]
        window_start = level_start(remote_depth) + remote_depth - depth - 8
        assert all(passage_digit(window_start + i, first_halt_within) == int(bit)
                   for i, bit in enumerate(window))
    print(f"First quarter-density passages and both remote joins checked at halt depths 1 through {last_depth}")


def check_cycle_covers():
    """A loopless permutation digraph has exactly one cycle cover."""
    for n in range(2, 5):
        covers = Counter()
        for successor in permutations(range(n)):
            if any(i == j for i, j in enumerate(successor)):
                continue
            seen = set()
            vertex = 0
            while vertex not in seen:
                seen.add(vertex)
                vertex = successor[vertex]
            covers[len(seen) == n] += 1
        assert covers == ({True: 1}, {True: 2}, {True: 6, False: 3})[n - 2]
    print("First loopless disconnected cycle cover at order four: three of nine permutation digraphs")


def partial_covers(out, removed=()):
    """Count placements by arcs and open paths, and full covers by cycle lengths."""
    vertices = [i for i in range(len(out)) if i not in removed]
    choices = [(None, *(j for j in out[i] if j not in removed)) for i in vertices]
    placements, covers = Counter(), Counter()
    for selected in product(*choices):
        arcs = {i: j for i, j in zip(vertices, selected) if j is not None}
        heads = set(arcs.values())
        if len(heads) != len(arcs):
            continue
        placements[len(arcs), len(arcs.keys() - heads)] += 1
        if len(arcs) == len(vertices):
            lengths = []
            while heads:
                v = next(iter(heads))
                length = 0
                while v in heads:
                    heads.remove(v)
                    length += 1
                    v = arcs[v]
                lengths.append(length)
            covers[tuple(sorted(lengths, reverse=True))] += 1
    return placements, covers


def shifted_permanent(out, removed=()):
    n = len(out) - len(removed)
    placements, _ = partial_covers(out, removed)
    coefficients = Counter()
    for (arcs, paths), count in placements.items():
        unused = n - arcs - paths
        for diagonal in range(unused + 1):
            free = n - arcs - diagonal
            coefficients[diagonal, free] += count * comb(unused, diagonal) * factorial(free)
    return coefficients


def check_shifted_covers():
    left = ((1, 3), (0, 2), (3, 7), (2, 4), (1, 5), (4, 6), (5, 7), (0, 6))
    right = ((1, 5), (0, 2), (3, 6), (2, 4), (3, 5), (0, 7), (4, 7), (1, 6))
    left_placements, left_covers = partial_covers(left)
    right_placements, right_covers = partial_covers(right)
    assert left_placements == right_placements
    assert left_covers == {(8,): 2, (6, 2): 1, (2, 2, 2, 2): 1}
    assert right_covers == {(6, 2): 1, (4, 4): 1, (4, 2, 2): 2}
    assert len(shifted_permanent(left)) == 41
    for graph, least, paired in ((left, 14, 1746), (right, 13, 1754)):
        readings = []
        for v in range(8):
            coefficients = shifted_permanent(graph, (v,))
            readings.append(sum(count for (d, t), count in coefficients.items() if t == 0))
        assert (sum(readings), min(readings)) == (118, least)
        assert sum(count * count for count in readings) == paired

    left = ((1, 2), (0, 4), (4, 6), (0, 6), (3, 8), (3, 7), (7, 8), (1, 5), (2, 5))
    right = (*left[:-2], left[-1], left[-2])
    assert [partial_covers(g)[1][(9,)] for g in (left, right)] == [5, 0]
    for removed in ((), (0,), (4,)):
        assert partial_covers(left, removed)[0] == partial_covers(right, removed)[0]
    removed = (0, 4)
    a, b = (partial_covers(g, removed)[0] for g in (left, right))
    assert {key for key in a.keys() | b.keys() if a[key] != b[key]} == {(3, 1), (3, 2), (3, 3)}
    assert [(a[3, p], b[3, p]) for p in (1, 2, 3)] == [(20, 21), (38, 36), (9, 10)]
    a, b = (shifted_permanent(g, removed) for g in (left, right))
    assert (a[3, 1], b[3, 1]) == (24, 25)
    a.subtract(b)
    assert {key: value for key, value in a.items() if value} == {(3, 1): -1, (2, 2): -2}
    print("Shifted permanents, cycle types and vertex deletions for the eight- and nine-vertex pairs checked")


def check_cover_signs(out, incidence, hamiltonian_count):
    """Enumerate equally likely sign products for the four bipartite cycles."""
    # Set the two matching products at one row of each component, with all other arcs positive.
    rows = [min(component) for component in incidence.connected_components(sort=False)]
    covers = []
    for successor in product(*out):
        if len(set(successor)) != len(out):
            continue
        selected = [2 * i + out[v].index(successor[v]) for i, v in enumerate(rows)]
        orbit = {0}
        v = successor[0]
        while v not in orbit:
            orbit.add(v)
            v = successor[v]
        covers.append((selected, len(orbit) == len(out)))
    assert sum(one_cycle for _, one_cycle in covers) == hamiltonian_count
    law = Counter()
    for signs in product((-1, 1), repeat=2 * len(rows)):
        total, hamiltonian = 0, 0
        for selected, one_cycle in covers:
            weight = prod(signs[j] for j in selected)
            total += weight
            if one_cycle:
                hamiltonian += weight
        law[total] += 1
        if hamiltonian_count:
            assert hamiltonian % 2 == 1
        else:
            assert hamiltonian == 0
    assert law == {-16: 8, 0: 240, 16: 8}


def check_oriented_covers():
    """The first collision without opposite arcs occurs at twelve vertices."""
    from sage.all import DiGraph, Graph

    examples = (
        ((1, 2), (6, 8), (3, 10), (8, 9), (3, 5), (6, 9),
         (0, 7), (5, 10), (7, 11), (0, 11), (1, 4), (2, 4)),
        ((1, 2), (8, 9), (5, 9), (0, 7), (5, 8), (3, 6),
         (0, 11), (6, 10), (7, 11), (3, 10), (1, 4), (2, 4)),
    )
    profiles = []
    for out, expected in zip(examples, ({2: 16}, {1: 11, 3: 5})):
        graph = DiGraph(dict(enumerate(out)), format="dict_of_lists")
        assert graph.is_strongly_connected()
        assert all(graph.in_degree(v) == graph.out_degree(v) == 2 for v in range(12))
        assert all(v != w and v not in out[w] for v, row in enumerate(out) for w in row)
        incidence = Graph([(v, 12 + w) for v, row in enumerate(out) for w in row], format="list_of_edges")
        assert incidence.connected_components_sizes() == [6, 6, 6, 6]
        profile, covers = partial_covers(out)
        profiles.append(profile)
        by_cycle_count = Counter()
        for cycle_lengths, count in covers.items():
            by_cycle_count[len(cycle_lengths)] += count
        assert by_cycle_count == expected
        check_cover_signs(out, incidence, by_cycle_count[1])
    assert profiles[0] == profiles[1]
    print("Twelve-vertex pair: 0 versus 11 Hamilton cycles, signed total zero in 240 of 256 sign-product patterns")


def check_closing_matchings():
    """Build both halves of the 24-vertex graph, then test every common closure."""
    halves = []
    for first_offset in (0, 1):
        reachable = {tuple(range(4))}
        for layer, expected in enumerate((4, 16, 24)):
            offset = (first_offset + layer) % 2
            following = set()
            for switches in product((False, True), repeat=2):
                step = list(range(4))
                for i, swap in zip(range(offset, 4, 2), switches):
                    if swap:
                        j = (i + 1) % 4
                        step[i], step[j] = step[j], step[i]
                following.update(tuple(step[v] for v in path) for path in reachable)
            reachable = following
            assert len(reachable) == expected
        halves.append(sorted(reachable))

    prefixes, closures = halves
    rows = set()
    for prefix in prefixes:
        row = []
        for closing in closures:
            v = closing[prefix[0]]
            period = 1
            while v != 0:
                v = closing[prefix[v]]
                period += 1
            row.append(period == 4)
        assert sum(row) == 6
        rows.add(tuple(row))
    assert len(rows) == 24
    print("Four open paths: all 24 answer rows distinct, six Hamiltonian closing matchings per row")


def switch_cycles(layers):
    """Follow the selected arcs and count the probes made on each closed walk."""
    width = 2 * len(layers[0])
    entrances = set(range(width))
    lengths = []
    while entrances:
        start = min(entrances)
        position = start
        probes = Counter()
        while position in entrances:
            entrances.remove(position)
            for layer, switches in enumerate(layers):
                offset = layer % 2
                local = (position - offset) % width
                switch = local // 2
                probes[layer, switch] += 1
                if switches[switch]:
                    position = (offset + (local ^ 1)) % width
        assert position == start
        assert max(probes.values()) <= 2
        lengths.append(sum(probes.values()))
    assert sum(lengths) == width * len(layers)
    return tuple(sorted(lengths))


def check_switch_reads():
    cycles = {}
    for bits in product((0, 1), repeat=12):
        layers = tuple(zip(bits[::2], bits[1::2]))
        cycles[bits] = len(switch_cycles(layers))
    assert sum(count == 1 for count in cycles.values()) == 1024
    for bits, count in cycles.items():
        if count == 1:
            for i in range(12):
                changed = (*bits[:i], 1 - bits[i], *bits[i + 1:])
                assert cycles[changed] == 2

    for n in range(1, 6):
        for u, v in product(range(1 << n), repeat=2):
            layers = []
            for i in range(n):
                a, b = (u >> i) & 1, (v >> i) & 1
                layers.extend(((a, a), (b, 0), (a, a), (b, 0)))
            layers.extend(((1, 0), (0, 0)))
            length = len(layers)
            odd = (u & v).bit_count() % 2
            expected = (4 * length,) if odd else (length, length, 2 * length)
            assert switch_cycles(layers) == expected
    print("All 4096 switch settings and every flip of a Hamiltonian cover checked; parity blocks through five pairs")


def check_correlation_gadget(rulers=RULERS):
    """Enumerate the actual fixed descriptions of J_2 in (20)."""
    # Anchor 0,1,2 = F,T,B. Vertices 3,4,5 = x_1,x_2,w_12.
    edges = [*combinations(range(3), 2), (2, 3), (2, 4), (2, 5)]
    for start, terminals in zip((6, 9, 12), ((3, 4, 5), (5, 3, 0), (5, 4, 0))):
        triangle = range(start, start + 3)
        edges.extend(combinations(triangle, 2))
        edges.extend(zip(terminals, triangle))
    neighbours = [[] for _ in range(15)]
    for v, w in edges:
        neighbours[v].append(w)
        neighbours[w].append(v)
    neighbours = tuple(tuple(sorted(row)) for row in neighbours)
    gaps = {ruler: port("left", ruler) for ruler in rulers}
    anchor = (4, 5, 1)
    counts = Counter()
    settings = []

    def extend():
        v = len(settings)
        if v == len(neighbours):
            description = ("left", neighbours, tuple(settings))
            assert build(description)() == description
            counts[gaps[settings[3]] == 5, gaps[settings[4]] == 5, gaps[settings[5]] == 4] += 1
            return
        for ruler in rulers:
            colour = gaps[ruler]
            if v < 3 and colour != anchor[v]:
                continue
            if any(w < v and gaps[settings[w]] == colour for w in neighbours[v]):
                continue
            settings.append(ruler)
            extend()
            settings.pop()

    extend()
    assert counts == {(a, b, a and b): 2 * 4 ** 3 for a, b in product((False, True), repeat=2)}
    print("J_2: four projected monomials, each with 128 reproducing descriptions")


def check_partial_pins():
    """Compare the two-pass extension test with all possible Boolean witnesses."""
    for n in range(1, 5):
        pairs = tuple(combinations(range(n), 2))
        # The boundary stores w_ij, which is false exactly when both inputs are true.
        boundaries = [inputs + tuple(not (inputs[i] and inputs[j]) for i, j in pairs)
                      for inputs in product((False, True), repeat=n)]
        extendible = set()
        for boundary in boundaries:
            extendible.update(product(*((None, bit) for bit in boundary)))
        for pins in product((None, False, True), repeat=n + len(pairs)):
            forced = {i for i, pin in enumerate(pins[:n]) if pin is True}
            pair_pins = pins[n:]
            for (i, j), pin in zip(pairs, pair_pins):
                if pin is False:
                    forced.update((i, j))
            allowed = (all(pins[i] is not False for i in forced)
                       and all(pin is not True or i not in forced or j not in forced
                               for (i, j), pin in zip(pairs, pair_pins)))
            assert allowed == (pins in extendible)
    print("All partial input and pair assignments through four inputs agree with the extension test")


def check_rook_coefficients():
    """Check the rook monomials and their multiplicities in the shifted permanent."""
    for side in range(1, 5):
        cells = tuple(product(range(side), repeat=2))
        extensions = Counter()
        for order in permutations(range(side)):
            placement = tuple(enumerate(order))
            for k in range(side + 1):
                extensions.update(combinations(placement, k))
        by_degree = Counter()
        top = set()
        for k in range(len(cells) + 1):
            for selected in combinations(cells, k):
                rows = {i for i, _ in selected}
                columns = {j for _, j in selected}
                if len(rows) == len(columns) == k:
                    by_degree[k] += 1
                    assert extensions[selected] == factorial(side - k)
                    if k == side:
                        top.add(selected)
        expected = {k: comb(side, k) ** 2 * factorial(k) for k in range(side + 1)}
        assert by_degree == expected
        assert top == {tuple(enumerate(order)) for order in permutations(range(side))}
    print("Rook coefficients and all top-degree permanent monomials checked through the 4 by 4 board")


def first_greedy_failure(neighbours, order, by_saturation):
    """Visit uncoloured vertices in the given tie order and always use the least free colour."""
    remaining = list(order)
    blocked = [set() for _ in neighbours]
    while remaining:
        v = max(remaining, key=lambda u: len(blocked[u])) if by_saturation else remaining[0]
        available = {1, 2, 3} - blocked[v]
        if not available:
            return v
        colour = min(available)
        remaining.remove(v)
        for w in neighbours[v]:
            blocked[w].add(colour)
    return None


def check_greedy_witness(decorated):
    # Lexicographic order of the corners (u, v) is the order of 4*u + v in K4.
    edges = sorted(tuple(sorted(edge)) for edge in decorated.edge_iterator(labels=False))
    neighbours = [{j for j, other in enumerate(edges) if i != j and set(edge).intersection(other)}
                  for i, edge in enumerate(edges)]
    witness = tuple(map(int, "321123231321321123"))
    assert len(witness) == len(edges) == 18
    assert all(witness[i] != witness[j] for i, row in enumerate(neighbours) for j in row)
    for order, expected in ((range(18), 13), (range(17, -1, -1), 6)):
        for by_saturation in (False, True):
            assert first_greedy_failure(neighbours, order, by_saturation) == expected
    print("One 18-vertex graph and colouring defeat four greedy rules at labels 13 and 6")


def check_fisher_matchings():
    """Enumerate the matchings independently and compare their complements with (27)."""
    from sage.all import Graph, graphs

    tetrahedron = graphs.CompleteGraph(4)
    examples = ((tetrahedron, 3), (graphs.CompleteBipartiteGraph(3, 3), 6),
                (graphs.PetersenGraph(), 0))
    for base, expected_good in examples:
        decorated = Graph()
        links = {}
        for u, v in base.edge_iterator(labels=False):
            link = ((u, v), (v, u))
            links[u, v] = frozenset(link)
            decorated.add_edge(*link)
        for v in base:
            corners = [(v, w) for w in base.neighbors(v)]
            decorated.add_edges(combinations(corners, 2))
        public = decorated.line_graph(labels=False)
        assert public.is_regular(4) and 2 * public.order() == 9 * base.order()

        initial = set(links.values())
        seen = set()
        counts = Counter()
        good_matchings = 0
        for matching in decorated.perfect_matchings():
            chosen = {frozenset(edge) for edge in matching}
            removed = frozenset(edge for edge, link in links.items() if link not in chosen)
            assert removed not in seen
            seen.add(removed)
            cycles = Graph()
            cycles.add_edges(removed)
            assert all(cycles.degree(v) == 2 for v in cycles)
            predicted = [3] * (base.order() - cycles.order())
            predicted.extend(3 * len(c) for c in cycles.connected_components(sort=False))

            remainder = decorated.copy()
            remainder.delete_edges(matching)
            lengths = tuple(sorted(len(c) for c in remainder.connected_components(sort=False)))
            distance = len(initial ^ chosen)
            assert lengths == tuple(sorted(predicted)) and distance == 2 * cycles.order()
            counts[distance, lengths] += 1
            if all(length % 2 == 0 for length in lengths):
                good_matchings += 1
                colours = dict.fromkeys(chosen, 0)
                for cycle in remainder.cycle_basis():
                    for i, v in enumerate(cycle):
                        colours[frozenset((cycle[i - 1], v))] = 1 + i % 2
                assert all({colours[frozenset((v, w))] for w in decorated.neighbors(v)}
                           == {0, 1, 2} for v in decorated)

        assert len(seen) == 2 ** (base.size() - base.order() + 1)
        assert min(distance for distance, _ in counts if distance) == 2 * base.girth()
        if base is tetrahedron:
            assert counts == {(0, (3, 3, 3, 3)): 1, (6, (3, 9)): 4, (8, (12,)): 3}
            check_greedy_witness(decorated)
        assert good_matchings == expected_good
        print(f"{base.name()}: {len(seen)} Fisher matchings, {good_matchings} with even complement")


def check_first_cubic_cover():
    """Use the star at zero as the tree of K4 and one ternary coordinate per chord."""
    from sage.all import Graph

    chords = {(1, 2): 0, (1, 3): 1, (2, 3): 2}
    cover = Graph()
    for z in product(range(3), repeat=3):
        for u, v in combinations(range(4), 2):
            end = list(z)
            if (u, v) in chords:
                j = chords[u, v]
                end[j] = (end[j] + 1) % 3
            cover.add_edge((u, z), (v, tuple(end)), u ^ v)
    assert (cover.order(), cover.size(), cover.girth()) == (108, 162, 9)
    assert cover.is_connected() and not cover.is_bipartite()
    assert all({edge[2] for edge in cover.edges_incident(v)} == {1, 2, 3} for v in cover)
    print("First ternary cover of K4: 108 vertices, girth 9, inherited three-edge-colouring")


def check_alternating_records():
    """§22w. A mask records the subset of three machines seen to halt."""
    for labels in product((None, False, True), repeat=8):
        records = [x for x in range(8) if labels[x] is not None]
        rank = dict.fromkeys(records, 0)
        # Strict inclusion increases the mask, and a chain has at most four terms.
        for length in range(1, 5):
            for chain in combinations(records, length):
                if any(x & y != x for x, y in zip(chain, chain[1:])):
                    continue
                if any(labels[x] != (j % 2 == 0) for j, x in enumerate(chain)):
                    continue
                for x in records:
                    if chain[-1] & x == chain[-1]:
                        rank[x] = length
        for x in records:
            halts = [any(y & x == y and rank[y] >= j for y in records) for j in range(1, 5)]
            assert halts == [j <= rank[x] for j in range(1, 5)]
            assert sum(halts) % 2 == labels[x]
    print("Alternating ranks recover all realized labels on 6,561 families of three-test records")


def check_missing_unit_vectors():
    """§22x. Each row must fail on some graph, possibly a rejected graph."""
    for t in range(1, 5):
        vectors = [tuple(int(i == j) for i in range(t + 1)) for j in range(t + 1)]
        for rows in product(product((0, 1), repeat=t + 1), repeat=t):
            j = next(j for j, vector in enumerate(vectors) if vector not in rows)
            for row in rows:
                assert row[j] == 0 or sum(row) > 1
    print("One accepted graph defeats every row on all t by (t+1) binary tables through t = 4")


def computation_formula(successors, steps):
    """One state per row, starting in state zero and ending in the absorbing accept state."""
    width = len(successors)
    rows = [tuple(range(t * width + 1, (t + 1) * width + 1)) for t in range(steps + 1)]
    clauses = [(rows[0][0],), (rows[-1][-1],)]
    for row in rows:
        clauses.append(row)
        clauses.extend((-u, -v) for u, v in combinations(row, 2))
    for before, after in zip(rows, rows[1:]):
        for state, allowed in enumerate(successors):
            clauses.extend((-before[state], -after[j]) for j in range(width) if j not in allowed)
    return clauses


def satisfies(clauses, assignment):
    return all(any(assignment[abs(lit) - 1] == (lit > 0) for lit in clause) for clause in clauses)


def check_computation_windows():
    """Compare (31) to the actual CNFs for all three-state tables with state two absorbing."""
    answers = {s: list(product((False, True), repeat=3 * (s + 1))) for s in (1, 2)}
    counts = Counter()
    for mask in range(1 << 6):
        successors = [{j for j in range(3) if mask & (1 << (3 * i + j))} for i in range(2)]
        successors.append({2})
        within_one = 2 in successors[0]
        within_two = any(2 in successors[state] for state in successors[0])
        short = computation_formula(successors, 1)
        full = computation_formula(successors, 2)
        assert any(satisfies(full, a) for a in answers[2]) == within_two
        checked = [satisfies(short, a) for a in answers[1]]
        assert any(checked) == within_one
        for verified in checked:
            discrepancy = (not verified) != (not within_two)
            missed = within_one and not verified
            late = within_two and not within_one
            assert discrepancy == (missed or late) and not (missed and late)
        counts[within_one, within_two] += 1
    assert counts == {(True, True): 32, (False, True): 8, (False, False): 24}
    print("64 transition tables: 32 accept by step one, 8 first accept at step two, 24 reject through two")


def check_last_query():
    """Run (33) with each finite table on eight marked inputs, including tables with gaps."""
    for mask in range(1 << 8):
        table = {i + 1 for i in range(8) if mask & (1 << i)}
        first_zero = next(i for i in range(1, 10) if i not in table)
        for halt in (*range(1, 11), None):
            for query in range(1, 10):
                if query not in table:
                    returned_formula = False
                    break
                if query == halt:
                    returned_formula = True
                    break
            assert query == (first_zero if halt is None else min(first_zero, halt))
            assert returned_formula == (halt is not None and halt < first_zero)
    print("Last-query count and both exits checked on all 256 finite tables through input eight")


def check_lady_branches():
    """Differentiate the published map and substitute the paths from the student draft."""
    from sage.all import PolynomialRing, QQ, matrix, vector

    ring = PolynomialRing(QQ, names=("x", "y", "z"))
    x, y, z = ring.gens()
    N = 1 + x * y
    D = (4 + 3 * x * y) * y**2 + N**2 * z
    reports = (N * D, y + 3 * x * D, 2 * x - 3 * x**2 * y - x**3 * z)
    derivative = matrix([[f.derivative(v) for v in ring.gens()] for f in reports])
    assert derivative.det() == -2

    def report(point):
        return tuple(f(*point) for f in reports)

    u = PolynomialRing(QQ, "u").fraction_field().gen()
    assert report((0, y, z)) == (4 * y**2 + z, y, 0)
    assert report((-1 / (2 * u), 3 * u, 26 * u**2)) == (-u**2, 0, 0)
    queen = (u / (1 - u**2), u, -(1 - u**2) * (1 + 2 * u**2))
    assert report(queen) == (-1, -2 * u, 2 * u)

    def point_at_root(t, p, q):
        slope = 3 * q * t**2 / 2 - 2 * t + p / 2
        first = 1 / slope
        second = t - slope
        return first, second, (2 * first - 3 * first**2 * second - q) / first**3

    def specialize(point, value):
        functions = [u.parent()(coordinate) for coordinate in point]
        return tuple(f.numerator()(value) / f.denominator()(value) for f in functions)

    outgoing = [point_at_root(root, -2 * u, 2 * u) for root in (-1, 1, 1 / u)]
    assert all(report(point) == (-1, -2 * u, 2 * u) for point in outgoing)
    assert [specialize(point, 0) for point in outgoing] == [
        (QQ(1) / 2, -3, 26), (-QQ(1) / 2, 3, 26), (0, 0, -1)]
    junction = [specialize(point, QQ(1) / 3) for point in outgoing]
    r, p, q = (u**2 - 4) / 3, -2 * u**2 / 3, QQ(2) / 3
    turning = [point_at_root(root, p, q) for root in (-1, 2 - u, 2 + u)]
    assert all(report(point) == (r, p, q) for point in turning)
    assert [specialize(point, 1) for point in turning] == junction
    assert [specialize(point, -1) for point in turning] == [junction[0], junction[2], junction[1]]

    tangents = [((0, 0, -1), (0, 0, 1))]
    for t in (QQ(-1), QQ(1)):
        tangents.append(((-1 / (2 * t), 3 * t, 26), (-1 / (4 * t**3), -3 / (2 * t), -26)))
    for point, tangent in tangents:
        assert report(point) == (-1, 0, 0)
        assert derivative.apply_map(lambda f: f(*point)) * vector(tangent) == vector([1, 0, 0])
    print("Jacobian, three source velocities and both lifted card exchanges checked over the rationals")


def check_three_witnesses():
    """Keep the ordered CNF string fixed while the variable permutations act on its solutions."""
    clauses = ((1, 2, 3), (-1, -2), (-1, -3), (-2, -3))
    canonical = sorted(tuple(sorted(clause)) for clause in clauses)
    solutions = {a for a in product((0, 1), repeat=3) if satisfies(clauses, a)}
    queen = (0, 0, 1)
    assert solutions == {(1, 0, 0), (0, 1, 0), queen}
    orbit = set()
    for order in permutations((1, 2, 3)):
        renamed = [tuple(sorted(order[abs(v) - 1] * (1 if v > 0 else -1) for v in clause))
                   for clause in clauses]
        assert sorted(renamed) == canonical
        orbit.add(tuple(queen[i - 1] for i in order))
    assert orbit == solutions
    assert all((b, c, a) != (a, b, c) for a, b, c in solutions)
    print("All six variable permutations preserve the canonical formula and permute its three witnesses")


def check_harmonic_payments():
    """Compare the dyadic count with its proposed digits, and compute the raw clock exactly."""
    from fractions import Fraction

    length_classes = [(n & -n).bit_length() - 1 for n in range(1, 256)]
    for mask in range(256):
        missed = {k for k in range(8) if mask & (1 << k)}
        paying = [n for n, k in enumerate(length_classes, 1) if k in missed]
        if missed:
            assert paying[0] == 2**min(missed)
        else:
            assert not paying
        for d in range(1, 9):
            count = sum(n < 2**d for n in paying)
            assert count == sum(2**(d - k - 1) for k in missed if k < d)

    total = Fraction(0)
    crossings = []
    overshoot_records = []
    least_positive = Fraction(1)
    for n in range(1, 1675):
        # Outside S the two outputs are 0 and 1. Alternate the true K-bit.
        errors = (0 != n % 2, 1 != n % 2)
        assert not all(errors)
        total += Fraction(sum(errors), n)
        if total >= len(crossings) + 1:
            crossings.append(n)
            overshoot = total - len(crossings)
            if 0 < overshoot < least_positive:
                least_positive = overshoot
                overshoot_records.append(n)
    assert crossings == [1, 4, 11, 31, 83, 227, 616, 1674]
    assert overshoot_records == [4, 11, 83, 616, 1674]
    print("All 256 dyadic payment patterns and the first eight raw harmonic crossings checked")


def check_first_mark():
    """Enumerate unary machines with initial state zero and every choice of marked states."""
    total = 0
    for size in range(1, 5):
        possible = set()
        for step in product(range(size), repeat=size):
            orbit = []
            state = 0
            while state not in orbit:
                orbit.append(state)
                state = step[state]
            for marks in product((False, True), repeat=size):
                total += 1
                first = next((i for i, state in enumerate(orbit) if marks[state]), None)
                possible.add(first)
                if first is None:
                    continue
                for i, j in combinations(range(first + 1), 2):
                    earlier, later = orbit[i], orbit[j]
                    for _ in range(first - j):
                        earlier, later = step[earlier], step[later]
                    assert not marks[earlier] and marks[later]
        assert possible == {None, *range(size)}
    print(f"First marks and all distinguishing continuations checked on {total} unary machines")


def check_clause_boundary():
    """Compare the index bit with the unique SAT witness, using full and two-bit summaries."""
    for n in range(1, 5):
        prefixes = list(product((0, 1), repeat=n))
        assignments = list(product((0, 1), repeat=n + 1))
        rows = set()
        wrong_prefixes = set()
        for u in prefixes:
            units = [(i,) if bit else (-i,) for i, bit in enumerate(u, 2)]
            retained = (0,) * max(0, n - 2) + u[-2:]
            row = []
            for j in range(n):
                xj = j + 2
                clauses = [*units, (-1, xj), (1, -xj)]
                valid = [a for a in assignments if satisfies(clauses, a)]
                assert valid == [(u[j], *u)]
                answer = (retained[j], *retained)
                row.append(answer[0])
                if answer[0] != u[j]:
                    assert not satisfies(clauses, answer)
                    wrong_prefixes.add(u)
            rows.add(tuple(row))
        assert len(rows) == min(4, 2**n)
        assert len(wrong_prefixes) == 2**n - len(rows)
        if n == 3:
            assert (1, 0, 0) in wrong_prefixes and (0, 0, 0) not in wrong_prefixes
    print("Clause-boundary witnesses checked through four units, with equality in the row bound")


def xor_gate(left, right, output):
    return ((left, right, -output), (left, -right, output),
            (-left, right, output), (-left, -right, -output))


def check_parity_clauses():
    for n in range(1, 4):
        for u, v in product(range(1 << n), repeat=2):
            clauses = [(-1,)]
            expected = [0]
            previous_z = 1
            for i in range(n):
                a, b, c, z = range(4 * i + 2, 4 * i + 6)
                left, right = (u >> i) & 1, (v >> i) & 1
                clauses.extend(((a if left else -a,), (b if right else -b,)))
                clauses.extend(((-a, -b, c), (a, -c), (b, -c)))
                clauses.extend(xor_gate(previous_z, c, z))
                expected.extend((left, right, left & right, expected[-1] ^ (left & right)))
                previous_z = z
            models = [word for word in product((0, 1), repeat=len(expected)) if satisfies(clauses, word)]
            assert models == [tuple(expected)]
            assert expected[-1] == (u & v).bit_count() % 2
    print("All models of the parity CNFs checked through three pairs of unit signs")


def check_one_bit_marks():
    """Try every one-bit summary of four data bits and every choice of a subsequent probe."""
    n = 4
    size = 1 << n
    full = (1 << size) - 1
    coordinates = [sum(1 << u for u in range(size) if u & (1 << i)) for i in range(n)]
    # A cell is the set of data words with a given mark. Count correct early stops in that cell.
    stops = [0] * (full + 1)
    for v in range(size):
        odd = sum(1 << u for u in range(size) if (u & v).bit_count() % 2)
        even = full ^ odd
        monochrome = [cell.bit_count() if cell & odd == 0 or cell & even == 0 else 0
                      for cell in range(full + 1)]
        for cell in range(full + 1):
            stops[cell] += max(monochrome[cell & probe] + monochrome[cell & (full ^ probe)]
                               for probe in coordinates)
    parity_mark = sum(1 << u for u in range(size) if u.bit_count() % 2)
    assert stops[parity_mark] + stops[full ^ parity_mark] == 160
    assert max(stops[cell] + stops[full ^ cell] for cell in range(full + 1)) == 160

    n = 8
    size = 1 << n
    full = size - 1
    costs = Counter()
    for v in range(size):
        use_mark = v.bit_count() > n // 2
        read_mask = full ^ v if use_mark else v
        for u in range(size):
            answer = (u & read_mask).bit_count() % 2
            if use_mark:
                answer ^= u.bit_count() % 2
            assert answer == (u & v).bit_count() % 2
            costs[read_mask.bit_count()] += 1
    for r in range(n + 1):
        volume = sum(comb(n, j) for j in range(r + 1))
        assert sum(count for k, count in costs.items() if k <= r) == size * min(size, 2 * volume)
    assert 128 * costs[4] == 35 * size**2
    print("All 65536 one-bit marks on four-bit data checked; the optimal eight-bit read distribution attained")


def check_mixed_cut():
    """Compare an exact nine-pair computation with a copy capped at one read on each side."""
    n = 9
    size = 1 << n
    first_four = (1 << 4) - 1
    counted, wrong = 0, 0
    for u, v in product(range(size), repeat=2):
        # Before the cut look up the mask bits selected by the first four data bits.
        # Afterwards look up the data bits selected by the last five mask bits.
        early = u & first_four
        late = v & ~first_four
        expected = (u & v).bit_count() % 2
        assert ((v & early).bit_count() + (u & late).bit_count()) % 2 == expected
        # With a cap of one, keep only the first requested bit in each half.
        first_early = early & -early
        first_late = late & -late
        reported = bool(v & first_early) ^ bool(u & first_late)
        if early.bit_count() <= 1 and late.bit_count() <= 1:
            assert reported == expected
            counted += 1
        wrong += reported != expected
    assert counted == 30 * size
    assert 64 * counted <= 25 * size**2
    assert 16 * wrong >= 3 * size**2
    print("All nine-pair inputs checked for interleaved reads, with and without the two one-probe caps")


def check_parity_publication():
    """Find the smallest certificates and optimal adaptive probe costs from the truth table."""
    for n in range(1, 5):
        bits = 2 * n
        answers = {word: sum(a * b for a, b in zip(word[::2], word[1::2])) % 2
                   for word in product((0, 1), repeat=bits)}
        assert 2 * sum(bit == 0 for bit in answers.values()) == 4**n + 2**n
        shortest = dict.fromkeys(answers, bits)
        forced = set()
        for view in product((-1, 0, 1), repeat=bits):
            completions = list(product(*[(0, 1) if x == -1 else (x,) for x in view]))
            determined = len({answers[word] for word in completions}) == 1
            assert determined == all(0 in pair or pair == (1, 1)
                                     for pair in zip(view[::2], view[1::2]))
            if determined:
                forced.add(view)
                size = bits - view.count(-1)
                for word in completions:
                    shortest[word] = min(shortest[word], size)
        for word, size in shortest.items():
            assert size == n + sum(a * b for a, b in zip(word[::2], word[1::2]))

        @cache
        def total_reads(view):
            if view in forced:
                return 0
            cost = min(sum(total_reads(view[:i] + (answer,) + view[i + 1:]) for answer in (0, 1))
                       for i, bit in enumerate(view) if bit == -1)
            return (1 << view.count(-1)) + cost

        assert 4 * sum(shortest.values()) == 5 * n * len(answers)
        assert 2 * total_reads((-1,) * bits) == 3 * n * len(answers)
    print("All partial readings through four pairs checked for parity certificates and optimal adaptive reads")


def check_first_copy():
    """The fallback, the repeated clause and the two lists of calls in §§32h–32i."""
    def propagate(clauses, bits, count):
        values = {i: bit for i, bit in enumerate(bits, 1)}
        old_size = -1
        while old_size != len(values):
            old_size = len(values)
            for clause in clauses:
                if any(values.get(abs(a)) == (a > 0) for a in clause):
                    continue
                free = [a for a in clause if abs(a) not in values]
                if not free:
                    return None
                if len(free) == 1:
                    a = free[0]
                    values[abs(a)] = a > 0
        if len(values) == count:
            result = tuple(values[i] for i in range(1, count + 1))
            assert satisfies(clauses, result)
            return result
        return None

    # All settings must evaluate the gates, including when some gate bits were guessed too.
    # Wire 3 = AND(1,2), wire 4 = NOT(2), wire 5 = OR(3,4).
    circuit = ((1, -1), (2, -2), (-1, -2, 3), (1, -3), (2, -3),
               (2, 4), (-2, -4), (3, 4, -5), (-3, 5), (-4, 5), (5,))
    for k in range(2, 6):
        for bits in product((False, True), repeat=k):
            x, y = bits[:2]
            wires = (x, y, x and y, not y, (x and y) or not y)
            expected = wires if wires[-1] and bits == wires[:k] else None
            assert propagate(circuit, bits, 5) == expected

    base = tuple((i, i + 1) for i in range(1, 17, 2))
    forms = [base + ((1, -1),) * j for j in range(8)]
    lengths = [6 * sum(len(c) + 1 for c in form) for form in forms]
    assert lengths[-2:] == [252, 270]
    counts = []
    for form, length in zip(forms, lengths):
        limit = min(16, 2 * ((length + 2).bit_length() - 1))
        completed = [a for bits in product((False, True), repeat=limit)
                     if (a := propagate(form, bits, 16)) is not None]
        counts.append(len(completed))
    assert counts == [0] * 7 + [3**8]
    assert all(satisfies(forms[-2], a) for a in completed)

    # Allow the old solver any pattern of successes before the fallback first succeeds.
    for old in product((False, True), repeat=7):
        hits = old + (True,)
        prefix, ahead = [], []
        for j, length in enumerate(lengths):
            prefix.append(any(hits[:j + 1]))
            boundary = 2
            while boundary <= length + 2:
                boundary **= 2
            ahead.append(any(hit and n + 2 < boundary for hit, n in zip(hits, lengths)))
        assert prefix == [j >= hits.index(True) for j in range(8)]
        assert ahead == [any(old)] * 7 + [True]
    print("First successful copy: 252 to 270 bits, 6561 transfers and 128 patterns of earlier successes")


def signed_path(first, signs):
    clauses = [(-first,)]
    for x, bit in enumerate(signs, first):
        left = x if bit else -x
        clauses.extend(((left, x + 1), (-left, -(x + 1))))
    clauses.append((-(first + len(signs)),))
    return tuple(clauses)


def strip_signed_paths(clauses):
    """Recognize complete terminal blocks on fresh variables and retain their signs for the lift."""
    removed = []
    while clauses and len(clauses[-1]) == 1 and clauses[-1][0] < 0:
        start = next((j for j in range(len(clauses) - 2, -1, -1) if len(clauses[j]) == 1), None)
        if start is None:
            break
        first = -clauses[start][0]
        k = -clauses[-1][0] - first
        inside = clauses[start + 1:-1]
        if first <= 0 or k < 2 or len(inside) != 2 * k or any(len(c) != 2 for c in inside):
            break
        signs = tuple(int(c[0] > 0) for c in inside[::2])
        if sum(signs) % 2 or clauses[start:] != signed_path(first, signs):
            break
        old_variables = {abs(lit) for c in clauses[:start] for lit in c}
        if first != len(old_variables) + 1 or any(v == 0 or v >= first for v in old_variables):
            break
        removed.append((first, signs))
        clauses = clauses[:start]
    return clauses, list(reversed(removed))


def lift_signed_paths(assignment, blocks):
    values = list(assignment)
    for first, signs in blocks:
        assert first == len(values) + 1
        values.append(0)
        for bit in signs:
            values.append(values[-1] ^ bit)
    return tuple(values)


def check_signed_returns():
    """Check projection, adaptive parity observations and blind choices on actual CNFs."""
    from sage.all import GF, matrix

    base = ((1,),)
    for k in range(2, 7):
        forms = {}
        witnesses = {}
        for word in range(2**k):
            signs = tuple((word >> i) & 1 for i in range(k))
            formula = base + signed_path(2, signs)
            core, blocks = strip_signed_paths(formula)
            valid = [a for a in product((0, 1), repeat=k + 2) if satisfies(formula, a)]
            if sum(signs) % 2:
                assert (core, blocks) == (formula, []) and not valid
                continue
            assert core == base and blocks == [(2, signs)]
            witness = lift_signed_paths((1,), blocks)
            assert valid == [witness]
            path_number = int("".join(map(str, witness[2:])), 2)
            sign_number = int("".join(map(str, signs)), 2)
            assert sign_number == path_number ^ (path_number >> 1)
            forms[word], witnesses[word] = formula, witness

        gray_order = [(2 * j) ^ j for j in range(2**(k - 1))]
        for j in range(1, len(gray_order)):
            second_bit = (j & -j).bit_length()
            assert gray_order[j] ^ gray_order[j - 1] == 1 + (1 << second_bit)
        assert gray_order[-1] ^ gray_order[0] == 1 + (1 << (k - 1))

        for first_query in range(2**k):
            by_trace = {}
            for word in forms:
                first_bit = (word & first_query).bit_count() % 2
                second_query = first_query >> 1 if first_bit else first_query ^ 1
                second_bit = (word & second_query).bit_count() % 2
                trace = (first_query, first_bit, second_query, second_bit)
                by_trace.setdefault(trace, []).append(word)
            for (a, _, b, _), compatible in by_trace.items():
                masks = [2**k - 1, a, b, a ^ b]
                rows = [[(mask >> i) & 1 for i in range(k)] for mask in masks]
                rank_on_even_words = matrix(GF(2), rows).rank() - 1
                assert len(compatible) == 2**(k - 1 - rank_on_even_words)
                printed = witnesses[compatible[0]]
                assert sum(satisfies(forms[word], printed) for word in compatible) == 1

        if k == 4:
            agree_on_first = [word for word in forms if word & 1 == 0]
            assert len(agree_on_first) == 4
            assert sum(satisfies(forms[word], witnesses[0]) for word in agree_on_first) == 1
            assert witnesses[0b1100] == (1, 0, 0, 0, 1, 0)
            first_misses = []
            tables = []
            for half in combinations(forms, 4):
                good = set(half)
                verified = set()
                for word, formula in forms.items():
                    answer = witnesses[word if word in good else word ^ 0b0011]
                    assert answer[1] == answer[-1] == 0
                    if satisfies(formula, answer):
                        verified.add(word)
                assert verified == good
                tables.append(verified)
                first_misses.append(next(i for i, word in enumerate(forms, 1) if word not in verified))
                no_miss = sum(all(w in verified for w in draw) for draw in product(forms, repeat=3))
                assert no_miss * 8 == len(forms)**3
            assert max(first_misses) == 5
            # On an all-success trace, a word is a certain miss iff no compatible table contains it.
            for calls in range(5):
                for seen in combinations(forms, calls):
                    possible = set().union(*(t for t in tables if t.issuperset(seen)))
                    assert possible == (set(seen) if calls == 4 else set(forms))

    nested = base + signed_path(2, (1, 1)) + signed_path(5, (0, 1, 1))
    core, blocks = strip_signed_paths(nested)
    assert core == base and strip_signed_paths(core) == (core, [])
    assert satisfies(nested, lift_signed_paths((1,), blocks))
    shared = ((2,),) + signed_path(2, (1, 1))
    assert strip_signed_paths(shared) == (shared, [])
    gapped = base + signed_path(4, (0, 0))
    assert strip_signed_paths(gapped) == (gapped, [])
    print("Signed-path witnesses and affine transcript sizes checked through six edges; all 70 half-tables checked")


def check_labouchere():
    """Compare first completions with the capital needed before each wager in §36."""
    def play(word):
        entries = (1, 2, 3, 4, 5)
        profit = 0
        bets = []
        for outcome in word:
            if not entries:
                break
            stake = entries[0] if len(entries) == 1 else entries[0] + entries[-1]
            bets.append((entries, profit, stake))
            if outcome == "W":
                entries = entries[1:-1]
                profit += stake
            else:
                entries += (stake,)
                profit -= stake
            assert profit + sum(entries) == 15
        return bets, entries

    # The 83 paths to (4, 5) in Figure 3 are still live at bet nine.
    ninth = 0
    tenth = set()
    for word in product("WL", repeat=9):
        bets, left = play(word)
        if len(bets) < 9:
            continue
        if not left:
            ninth += 1
        elif word.count("W") == 4:
            assert len(left) == 2
            tenth.add("".join(word) + "W")
    assert (ninth, len(tenth)) == (31, 83)

    capital = {}
    finishes = set()
    for wins in combinations(range(10), 5):
        word = "".join("W" if i in wins else "L" for i in range(10))
        bets, left = play(word)
        assert not left
        if len(bets) == 10:
            finishes.add(word)
        capital[word] = max(stake - profit for _, profit, stake in bets)
    assert finishes == tenth and len(capital) == 252
    assert capital["WWLLWLLWLW"] == 6 and capital["WLWLLLLWWW"] == 57
    assert {w: amount for w, amount in capital.items() if amount > 59} == {"WLLLLLWWWW": 60}
    bets, _ = play("WLLLLLWWWW")
    assert bets[6] == ((2, 3, 4, 6, 8, 10, 12, 14), -44, 16)
    print("Labouchere: 31 finishes on nine, 83 on ten, one of 252 balanced orders requires 60 units")


def check_symmetric_cores():
    """Test restriction and extension for every nonempty subset of the eight signed triples."""
    triples = [tuple(i * sign for i, sign in enumerate(signs, 1))
               for signs in product((-1, 1), repeat=3)]
    flags = tuple((x, 7, 8) for x in range(1, 7))
    swap = (4, 5, 6, 1, 2, 3, 8, 7)
    for mask in range(1, 256):
        base = tuple(c for i, c in enumerate(triples) if mask & (1 << i))
        other = tuple(tuple(lit + 3 if lit > 0 else lit - 3 for lit in c) for c in base)
        formula = base + other + flags
        assert strip_signed_paths(formula) == (formula, [])
        clauses = {frozenset(c) for c in formula}
        for c in clauses:
            moved = frozenset(swap[abs(lit) - 1] * (1 if lit > 0 else -1) for lit in c)
            assert moved in clauses and moved != c
        expected = {a for a in product((0, 1), repeat=3) if satisfies(base, a)}
        assert all(satisfies(formula, a + a + (1, 1)) for a in expected)
        projected = {a[:3] for a in product((0, 1), repeat=8) if satisfies(formula, a)}
        assert projected == expected
    print("Signed two-copy symmetry and SAT witness projections checked on all 255 nonempty triple sets")


def cover_or_trials(errors, list_size, code_bits):
    """Use the code bound only through the number of solver rows. True entries are verified misses."""
    columns = range(len(errors[0]))
    solvers = range(len(errors))
    assert list_size >= 1 and len(columns) < 2**list_size and len(solvers) < 2**(code_bits + 1)
    for group in combinations(solvers, min(list_size, len(solvers))):
        if all(any(not errors[i][j] for i in group) for j in columns):
            return "cover", group

    weights = [1] * len(solvers)
    trials = []
    for _ in range(8 * (1 << code_bits.bit_length())):
        missed = [sum(weights[i] for i in solvers if errors[i][j]) for j in columns]
        j = max(columns, key=missed.__getitem__)
        assert 2 * missed[j] > sum(weights)
        trials.append(j)
        # Doubling the weights of successes has the same proportions as halving those of misses.
        for i in solvers:
            if not errors[i][j]:
                weights[i] *= 2
    return "trials", trials


def check_trial_lists():
    counts = Counter()
    for mask in range(1 << 9):
        errors = [[bool(mask & (1 << (3 * i + j))) for j in range(3)] for i in range(3)]
        kind, selected = cover_or_trials(errors, list_size=2, code_bits=1)
        counts[kind] += 1
        if kind == "cover":
            assert len(selected) <= 2 and all(any(not errors[i][j] for i in selected) for j in range(3))
        else:
            assert len(selected) == 16
            assert all(sum(row[j] for j in selected) > 4 for row in errors)
            assert all(any(a and b for a, b in zip(left, right)) for left, right in product(errors, repeat=2))

    signs = [e for e in product((0, 1), repeat=4) if sum(e) % 2 == 0]
    forms = [((1,),) + signed_path(2, e) for e in signs]
    answers = [lift_signed_paths((1,), [(2, e)]) for e in signs]
    # Solver i prints the same assignment on every input, correct only on history i.
    errors = [[not satisfies(formula, answer) for formula in forms] for answer in answers]
    kind, trials = cover_or_trials(errors, list_size=4, code_bits=3)
    assert kind == "trials" and len(trials) == 32
    assert all(sorted(trials[j:j + 8]) == list(range(8)) for j in range(0, 32, 8))
    assert all(sum(row[j] for j in trials) == 28 for row in errors)
    # A strict majority alone permits alternating between just two words.
    weights = [1] * 8
    alternating = [0, 1] * 16
    for j in alternating:
        assert 2 * sum(w for w, row in zip(weights, errors) if row[j]) > sum(weights)
        weights = [w if row[j] else 2 * w for w, row in zip(weights, errors)]
    assert [sum(row[j] for j in alternating) for row in errors] == [16, 16] + [32] * 6
    print(f"All 512 three-by-three tables checked: {counts['cover']} covers, {counts['trials']} trial lists")
    print("Eight fixed path assignments each miss 28 of the 32 sampled slots")


def forced_bit_formula(base, x, variable_count, sign):
    t, z = variable_count + 1, variable_count + 2
    return (*base, (t if sign else -t,), *xor_gate(x, t, z))


def check_forced_choices():
    """Test both complete CNF strings and every possible three-step restriction path."""
    words = list(product((0, 1), repeat=3))
    five_bits = list(product((0, 1), repeat=5))
    blockers = [tuple(-i if bit else i for i, bit in enumerate(word, 1)) for word in words]
    declarations = tuple((i, -i) for i in range(1, 4))
    loss_count = 0
    for mask in range(256):
        models = {word for i, word in enumerate(words) if mask & (1 << i)}
        base = declarations + tuple(clause for word, clause in zip(words, blockers) if word not in models)
        # The endpoints are the false formula and c (variable 4), with t at 5.
        middle = ((-4, 5), *((4, *clause) for clause in base))
        distance_ab = distance_bc = distance_ac = 0
        for assignment in five_bits:
            c = assignment[3]
            b = satisfies(middle, assignment)
            distance_ab += b
            distance_bc += b != c
            distance_ac += c
            assert (b and not c) == (not c and assignment[:3] in models)
        assert distance_ab + distance_bc - distance_ac == 4 * len(models)
        assert distance_ab + distance_ac - distance_bc == len(five_bits) // 2
        assert distance_bc + distance_ac - distance_ab == len(five_bits) // 2
        for x in range(1, 4):
            forms = [forced_bit_formula(base, x, 3, s) for s in (0, 1)]
            assert forms[0][len(base)] == (-4,) and forms[1][len(base)] == (4,)
            assert sum(c != d for c, d in zip(*forms)) == 1
            for s, form in enumerate(forms):
                assert strip_signed_paths(form) == (form, [])
                expected = {(*a, s, a[x - 1] ^ s) for a in models}
                assert {a for a in five_bits if satisfies(form, a)} == expected
        if not models:
            continue
        for guess in set(words) - models:
            extensions = models
            for i, bit in enumerate(guess):
                following = {a for a in extensions if a[i] == bit}
                if not following:
                    assert {a[i] for a in extensions} == {1 - bit}
                    prefix = tuple((j if b else -j,) for j, b in enumerate(guess[:i], 1))
                    for s in (0, 1):
                        form = forced_bit_formula(base + prefix, i + 1, 3, s)
                        actual = [a for a in five_bits if satisfies(form, a)]
                        assert actual and all(a[-1] != (bit ^ s) for a in actual)
                    loss_count += 1
                    break
                extensions = following
    assert loss_count == 1016

    base = ((-1, 2), (-1, -2), (1, 3), (1, 4), (1, 5))
    positive = sum(c.count(1) for c in base)
    negative = sum(c.count(-1) for c in base)
    assert (positive, negative) == (3, 2)
    for s in (0, 1):
        form = forced_bit_formula(base, 1, 5, s)
        actual = [a for a in product((0, 1), repeat=7) if satisfies(form, a)]
        assert (0, 0, 1, 1, 1, s, s) in actual
        predicted = int(positive > negative) ^ s
        assert all(a[-1] != predicted for a in actual)
    print(f"One-sign CNFs checked on all 256 three-variable relations and {loss_count} first losses")


def check_newton_returns():
    """Check both Newton steps on rational triangles and enumerate the padded chains of §38a."""
    from fractions import Fraction

    for numerator in range(-3, 4):
        half_angle_tangent = Fraction(numerator, 4)
        square = half_angle_tangent ** 2
        height = 2 * half_angle_tangent / (1 - square)
        leg = (1 + square) / (1 - square)
        slope = 2 * height / leg
        curvature = 2 / leg ** 3
        assert leg ** 2 == 1 + height ** 2
        if height:
            assert height - 2 * (leg - 1) / slope == half_angle_tangent
        assert height - slope / curvature == -(height ** 3)

    for m in range(1, 9):
        chain = [(1,)] + [(-i, i + 1) for i in range(1, m)] + [(-m,)]
        units = [(i,) for i in range(m + 1, m + 4)]
        assignments = list(product((0, 1), repeat=m + 3))
        assert not any(satisfies(chain + units, word) for word in assignments)
        for cut in range(len(chain)):
            formula = chain[:cut] + chain[cut + 1:] + units
            models = [word for word in assignments if satisfies(formula, word)]
            assert models == [(1,) * cut + (0,) * (m - cut) + (1, 1, 1)]
            density = Fraction(len(models), len(assignments))
            leg = Fraction(1, 4) + density / 2
            normalized_height_squared = 16 * leg ** 2 - 1
            assert normalized_height_squared == Fraction(1, 2 ** (m + 1)) * (1 + density)
    print("Both Newton steps and every one-clause deletion of the padded chains through eight variables checked")


def check_radical_lists():
    """Check the finite comparisons and field degrees in §§38b–38c."""
    from math import isqrt
    from sage.all import PolynomialRing, QQ, ZZ

    # Invert the outside radicals up to the first rational tail.
    def cook_equation(n, value):
        a = isqrt(n + 1)
        rational_tail = a * a == n + 1
        for j in range(2, n if rational_tail else n + 1):
            value = (value ** 2 - 1) / j
        return value - (a if rational_tail else 1)

    x = PolynomialRing(QQ, "x").gen()
    newton = x
    for n in range(2, 10):
        newton = newton ** 2 - 2
        assert newton.degree() == 2 ** (n - 1) and newton.is_irreducible()
        cook = cook_equation(n, x).monic()
        assert cook.degree() == 2 ** (n - 1 - int(n in (3, 8))) and cook.is_irreducible()

    y, z = PolynomialRing(QQ, names=("y", "z")).gens()
    joint = cook_equation(4, y).resultant(cook_equation(5, z - y), y).univariate_polynomial()
    assert joint.degree() == 128 and joint.is_irreducible()

    # Each inverse comparison is valid only while both sides are nonnegative.
    threshold = QQ(23) / 8
    for j in range(2, 7):
        assert threshold > 1
        threshold = (threshold ** 2 - 1) / j
    assert 1 < threshold < 2 and threshold ** 2 < 8

    for size, count_rows, roots in [(5, 2, 5), (100, 57, 3317), (1000, 620, 345779)]:
        selected = {}
        for n in range(3, size + 1):
            d = n * n - n - 1
            assert 1 - (n - 1) ** 2 * (n + 1) == -n * d
            for p, exponent in ZZ(d).factor():
                if p > 2 * size:
                    assert isqrt(n + 1) ** 2 != n + 1
                    assert exponent == 1 and p not in selected and n not in selected.values()
                    selected[p] = n
        assert len(selected) == count_rows
        assert sum(n - 2 for n in selected.values()) == roots
    print("Radical degrees through n = 9, joint degree 128, quarter cutoff and three prime counts checked")


def check_marked_rows():
    """Compare a whole row with one bit, optimizing the final guess in each model."""
    tables = list(product(range(4), repeat=4))
    optimal = len(tables)
    for inspected in range(4):
        for outputs in tables:
            misses = sum(0 in rows and rows[outputs[rows[inspected]]] != 0 for rows in tables)
            optimal = min(optimal, misses)
    assert optimal == 63
    assert sum(0 in rows and rows[0] != 0 and rows[1] != 0 for rows in tables) == optimal
    assert sum(0 in rows for rows in tables) == 175
    bit_optimal = min(
        sum(0 in rows and rows[outputs[(rows[i] >> j) & 1]] != 0 for rows in tables)
        for i in range(4) for j in range(2) for outputs in product(range(4), repeat=2)
    )
    assert bit_optimal == 79
    print("On 256 tables the 1024 one-row and 128 one-bit finders attain 63 and 79 misses")


def check_graph_choice_strings():
    """Read every four-vertex graph from signed units and check both versions of (45)."""
    n, k, selector = 4, 3, 1
    edge_var = {e: i for i, e in enumerate(combinations(range(n), 2), 2)}
    first_slot = 2 + len(edge_var)
    slots = [[first_slot + i * n + v for v in range(n)] for i in range(k)]
    first_colour = first_slot + k * n
    colours = [[first_colour + v * (k - 1) + c for c in range(k - 1)] for v in range(n)]
    last_var = colours[-1][-1]

    def exactly_one(row):
        return [tuple(row)] + [(-a, -b) for a, b in combinations(row, 2)]

    clique_test = [clause for row in slots for clause in exactly_one(row)]
    for first, second in combinations(slots, 2):
        clique_test.extend((-first[v], -second[v]) for v in range(n))
        for (u, v), bit in edge_var.items():
            clique_test.extend(((-first[u], -second[v], bit), (-first[v], -second[u], bit)))
    colour_test = [clause for row in colours for clause in exactly_one(row)]
    for (u, v), bit in edge_var.items():
        colour_test.extend((-bit, -colours[u][c], -colours[v][c]) for c in range(k - 1))
    clauses = [(-selector, *c) for c in clique_test] + [(selector, *c) for c in colour_test]

    # Each witness has private variables, edges it requires, and edges it forbids.
    witnesses = []
    for vertices in permutations(range(n), k):
        selected = {row[v] for row, v in zip(slots, vertices)}
        required = set(combinations(sorted(vertices), 2))
        witnesses.append((True, selected, required, set()))
    for colouring in product(range(k - 1), repeat=n):
        selected = {row[c] for row, c in zip(colours, colouring)}
        forbidden = {(u, v) for u, v in edge_var if colouring[u] == colouring[v]}
        witnesses.append((False, selected, set(), forbidden))

    for graph_bits in product((False, True), repeat=len(edge_var)):
        graph = {e for e, present in zip(edge_var, graph_bits) if present}
        units = [(v if e in graph else -v,) for e, v in edge_var.items()]
        forms = [forced_bit_formula(units + clauses, selector, last_var, s) for s in (0, 1)]
        present_vars = {edge_var[e] for e in graph}
        for bit, selected, required, forbidden in witnesses:
            true_vars = present_vars | selected
            if bit:
                true_vars.add(selector)
            assignment = tuple(i in true_vars for i in range(1, last_var + 1))
            expected = required <= graph and forbidden.isdisjoint(graph)
            for s, form in enumerate(forms):
                assert satisfies(form, (*assignment, s, bit ^ s)) == expected
    print("Both signed CNFs checked on all four-vertex graphs, clique lists and two-colourings")


def check_clique_choices():
    edges = list(combinations(range(4), 2))
    triangles = [sum(1 << edges.index(e) for e in combinations(vertices, 2))
                 for vertices in combinations(range(4), 3)]
    graphs = range(1 << len(edges))
    bare = sum(1 << g for g in triangles)
    contains = sum(1 << g for g in graphs if any(g & t == t for t in triangles))
    assert (bare.bit_count(), contains.bit_count()) == (4, 23)

    # Bit g in a table is its answer on graph g. A shift aligns answers one edge apart.
    edge_bits = [1 << i for i in range(len(edges))]
    missing = {e: sum(1 << g for g in graphs if not g & e) for e in edge_bits}
    optional = contains ^ bare
    subset = optional
    table_count = 0
    while True:
        table = bare | subset
        drop = any(table & missing[e] & ~(table >> e) for e in edge_bits)
        assert drop == (table != contains)
        table_count += 1
        if subset == 0:
            break
        subset = (subset - 1) & optional
    assert table_count == 2**19

    # The bare-triangle circuit has four terms, each specifying all six edge bits.
    full_graph = max(graphs)
    terms = [(t, full_graph ^ t) for t in triangles]
    survival_weight = Counter()
    for deleted in graphs:
        retained = full_graph ^ deleted
        for g in graphs:
            positives = g & retained
            survives = any((present & positives) == present and (absent & deleted) == absent
                           for present, absent in terms)
            if survives:
                assert positives in triangles
                if g in triangles:
                    survival_weight[g] += 3**retained.bit_count()
    assert survival_weight == {t: 27 for t in triangles}  # denominator 4**6 at p = 1/4
    print(f"All {table_count} triangle tables checked; one is increasing. "
          "All 64 deletion masks checked on all 64 graphs")


def find_clique_with_cap(n, edges, k):
    """Search the high-degree vertices by covering nonedges up to the logarithmic cap."""
    degrees = Counter(v for edge in edges for v in edge)
    candidates = tuple(v for v in range(n) if degrees[v] >= k - 1)
    budget = len(candidates) - k
    if not 0 <= budget <= n.bit_length() - 1:
        return None

    def search(vertices, remaining):
        nonedge = next((pair for pair in combinations(vertices, 2) if pair not in edges), None)
        if nonedge is None:
            return vertices[:k]
        if remaining:
            for v in nonedge:
                found = search(tuple(u for u in vertices if u != v), remaining - 1)
                if found is not None:
                    return found
        return None

    return search(candidates, budget)


def check_clique_edge_budget():
    n = 6
    pairs = list(combinations(range(n), 2))
    for k in range(3, n + 1):
        cliques = [set(combinations(vertices, 2)) for vertices in combinations(range(n), k)]
        for mask in range(1 << len(pairs)):
            edges = {edge for i, edge in enumerate(pairs) if mask & (1 << i)}
            found = find_clique_with_cap(n, edges, k)
            if found is not None:
                assert len(set(found)) == k and set(combinations(found, 2)) <= edges
            elif any(clique <= edges for clique in cliques):
                assert 2 * (len(edges) - comb(k, 2)) > (k - 1) * (n.bit_length() - 1)

    path_and_triangle = {(0, 1), (0, 2), (1, 2), (3, 4), (4, 5)}
    assert find_clique_with_cap(6, path_and_triangle, 3) == (0, 1, 2)
    assert find_clique_with_cap(6, path_and_triangle | {(3, 5)}, 3) is None
    print("Clique witnesses and excess-edge bounds checked on all 32768 six-vertex graphs, k = 3 to 6")


def check_ramsey_deletions():
    # A missed top with six optional edges. The two-deletion faces have two
    # possible nonempty profiles. The one- and three-deletion profiles are fixed.
    def triple_masks(n):
        pair_index = {edge: i for i, edge in enumerate(combinations(range(n), 2))}
        return [sum(1 << pair_index[edge] for edge in combinations(triple, 2))
                for triple in combinations(range(n), 3)]

    triangles = triple_masks(6)
    for colouring in range(1 << 15):
        assert any((colouring & triple) in (0, triple) for triple in triangles)
    cycle = sum(1 << i for i, (u, v) in enumerate(combinations(range(5), 2))
                if v - u in (1, 4))
    assert all((cycle & triple) not in (0, triple) for triple in triple_masks(5))
    print("All 32768 pair profiles on six optional edges checked; the pentagon avoids a uniform triple on five")


def theta_above_cutoff(integer_part, roots, numerator):
    """Compare integer_part + roots * sqrt(5) to numerator/32."""
    gap = numerator - 32 * integer_part
    return gap < 0 or 5 * (32 * roots) ** 2 > gap ** 2


def joined_theta_test(kept, copies, closed=True):
    """Evaluate the threshold on these induced subgraphs with exact integer arithmetic."""
    integer_part = 0
    roots = 0
    for block in range(copies):
        local = (kept >> (8 * block)) & 255
        triangle = (local & 7).bit_count()
        cycle = local >> 3
        if closed and cycle == 31 and triangle < 3:
            roots += 1
            continue
        has_edge = bool(cycle & (cycle >> 1)) or (closed and (cycle & 17) == 17)
        cycle_value = 2 if has_edge else int(bool(cycle))
        integer_part += max(triangle, cycle_value)
    if kept >> (8 * copies) and not (integer_part or roots):
        integer_part = 1

    cutoff = 32 * (3 * copies - 1) + 4
    lo = theta_above_cutoff(integer_part, roots, cutoff - 1)
    hi = theta_above_cutoff(integer_part, roots, cutoff + 1)
    assert lo == hi
    return lo


def check_theta_orders():
    def terminal(order, table):
        kept = 255
        while True:
            for vertex in order:
                bit = 1 << vertex
                if kept & bit and table[kept ^ bit]:
                    kept ^= bit
                    break
            else:
                return kept

    closed = [joined_theta_test(mask, 1) for mask in range(256)]
    opened = [joined_theta_test(mask, 1, closed=False) for mask in range(256)]
    successes = 0
    for order in permutations(range(8)):
        assert terminal(order, opened) == 7
        result = terminal(order, closed)
        assert result == (7 if order[0] >= 3 else 248)
        successes += result == 7
    assert successes == 5 * factorial(7)

    for copies in range(1, 5):
        k = 3 * copies
        n = k * k
        full = (1 << n) - 1
        counts = [0] * n
        for u, v in combinations(range(n), 2):
            if not joined_theta_test(full ^ (1 << u) ^ (1 << v), copies):
                counts[u] += 1
                counts[v] += 1
        assert counts == ([k + 2] * 3 + [3] * 5) * copies + [0] * (n - 8 * copies)
    print("All 40320 orders checked before and after closing the pentagon; 25200 succeed after")
    print("Pair-deletion counts recover the planted clique at k = 3, 6, 9, 12")


def check_first_discard():
    """Compare all surviving labelled graphs and all deletion reports in §47a."""
    from sage.all import Graph

    t, x, y, z = range(4)
    for pentagons in (1, 2):
        n = 4 + 5 * pentagons
        edges = [(t, x), (t, y), (t, z)]
        for first in range(4, n, 5):
            edges.extend((first + j, first + (j + 1) % 5) for j in range(5))
        graphs = [Graph([list(range(n)), edges + [(x, v)]], format="vertices_and_edges")
                  for v in (y, z)]
        for graph, active in zip(graphs, (y, z)):
            triangles = [triple for triple in combinations(range(n), 3)
                         if all(graph.has_edge(*pair) for pair in combinations(triple, 2))]
            assert triangles == [(t, x, active)]

        reports = {}
        separating_sizes = Counter()
        for removed in range(1 << n):
            kept = [v for v in range(n) if not (removed >> v) & 1]
            # On these graphs the only odd cycles are triangles and whole pentagons.
            pair = tuple(not graph.subgraph(kept).is_bipartite() for graph in graphs)
            reports[removed] = pair
            if pair[0] != pair[1]:
                separating_sizes[removed.bit_count()] += 1
            if removed.bit_count() <= pentagons:
                assert pair == (True, True)
        assert min(separating_sizes) == pentagons + 1
        assert separating_sizes[pentagons + 1] == 2 * 5**pentagons
        assert sum(separating_sizes.values()) == 2 * 31**pentagons

        one_per_pentagon = sum(1 << first for first in range(4, n, 5))
        assert reports[one_per_pentagon | (1 << y)] == (False, True)
        assert reports[one_per_pentagon | (1 << z)] == (True, False)
        for first in range(n):
            kept = [v for v in range(n) if v != first]
            assert (graphs[0].subgraph(kept) == graphs[1].subgraph(kept)) == (first == x)
            same_reports = all(a == b for removed, (a, b) in reports.items()
                               if (removed >> first) & 1)
            assert same_reports == (first in (t, x))

        if pentagons == 1:
            original_pair = [graph.copy() for graph in graphs]
            for graph, inactive in zip(original_pair, (z, y)):
                graph.delete_edge(t, inactive)
            for removed, pair in reports.items():
                kept = [v for v in range(n) if not (removed >> v) & 1]
                assert tuple(not graph.subgraph(kept).is_bipartite() for graph in original_pair) == pair

            # The common cardinality clauses undergo the same substitution on both sides.
            nonedges = [[(-u - 1, -v - 1) for u, v in combinations(range(n), 2)
                         if not graph.has_edge(u, v)] for graph in graphs]
            assert set(nonedges[0]) ^ set(nonedges[1]) == {(-x - 1, -y - 1), (-x - 1, -z - 1)}
            residuals = [[clause for clause in clauses if -x - 1 not in clause] for clauses in nonedges]
            assert residuals[0] == residuals[1]
            for clauses, active in zip(nonedges, (y, z)):
                models = [triple for triple in combinations(range(n), 3)
                          if satisfies(clauses, [v in triple for v in range(n)])]
                assert models == [(t, x, active)]
    print("All 512 and 16384 deletion sets checked on the switched triangle pairs; "
          "only deleting x makes the labelled residual graphs equal")


def check_terminal_exchanges():
    # One part of §48. A mask records which of the five vertex types occur.
    def passes(types, clique_vertices=0):
        masks = [0] * 20
        for pentagon, vertex in types:
            masks[pentagon] |= 1 << vertex
        integer_part = 0
        roots = 0
        for mask in masks:
            if mask == 31:
                roots += 1
            elif (mask & (mask >> 1)) or (mask & 17) == 17:
                integer_part += 2
            else:
                integer_part += bool(mask)
        return clique_vertices >= 42 or theta_above_cutoff(integer_part, roots, 32 * 41 + 4)

    terminal = {(p, v) for p in range(14) for v in range(5)}
    terminal.update((p, v) for p in range(14, 19) for v in (0, 1))
    assert len(terminal) == 80 and passes(terminal)
    deletions = [terminal - {v} for v in sorted(terminal)]
    assert all(not passes(remainder) for remainder in deletions)
    assert all(not passes(remainder, clique_vertices=1) for remainder in deletions)
    marked = {(p, v) for p in range(20) for v in range(5)
              if any(passes(remainder | {(p, v)}) for remainder in deletions)}
    all_types = set(product(range(20), range(5)))
    assert all_types - marked == {(p, 3) for p in range(14, 19)}
    assert 19 ** 2 * 5 > 42 ** 2
    print("Exact terminal exchange on 80 vertices marks 95 of 100 pentagon types and no clique vertex")


def check_pell_deletions():
    # §46. The 67-vertex set and its 66-vertex deletion of a twin have this same score.
    # Even allowing error 1/1024, the two shifts ±1/64 force opposite answers.
    threshold = 32 * 41 + 4
    assert 9 * 5 + 10 * 2 + 2 == 67
    assert not theta_above_cutoff(21, 9, threshold)
    assert theta_above_cutoff(32 * 21, 32 * 9, 32 * threshold - 15)
    assert not theta_above_cutoff(32 * 21, 32 * 9, 32 * threshold + 15)
    x, size = 1, 0
    for _ in range(15):
        x, size = 161 * x + 25920 * size, x + 161 * size
        assert x * x - 5 * (72 * size) ** 2 == 1 and x % 8 == 1
        integer_part = 42 * size - (x + 7) // 8
        full_pentagons = 9 * size
        assert 11 * size < integer_part <= 22 * size
        threshold = 32 * 42 * size - 28
        assert theta_above_cutoff(integer_part - 2, full_pentagons + 1, threshold)
        assert not theta_above_cutoff(integer_part, full_pentagons, threshold)
        assert not theta_above_cutoff(integer_part - 3, full_pentagons + 1, threshold)
    print("Pell terminal sets and both deletion costs checked at the first 15 sizes")


def check_brocot_clock():
    # §6a. A pin at x in the slot [y, y+1] moves the load only at contact.
    def strokes(*moves):
        x = y = 0
        for move in moves:
            x += move
            y = max(x - 1, min(y, x))
            yield x, y

    assert list(strokes(2, -1, 1)) == [(2, 1), (1, 1), (2, 1)]
    assert list(strokes(-1, 2, 1)) == [(-1, -1), (1, 0), (2, 1)]

    # Stop each path when the next sum would exceed the bound.
    bound = 128
    pending = [(1, 1, (2,))]
    pairs = set()
    records = Counter()
    while pending:
        a, b, record = pending.pop()
        assert (a, b) not in pairs and record[-1] == a + b
        pairs.add((a, b))
        records[record] += 1
        for x, y in ((a + b, b), (a, a + b)):
            if x + y <= bound:
                pending.append((x, y, record + (x + y,)))
    assert pairs == {(x, h - x) for h in range(2, bound + 1)
                     for x in range(1, h) if gcd(x, h) == 1}
    assert all(n == (1 if len(r) == 1 else 2) for r, n in records.items())
    assert len({(x + y, x + 2*y) for x, y in pairs}) == len(pairs)
    print(f"Brocot clock: {len(pairs)} pairs through sum {bound}, two histories per nonempty stroke record")


def check_count_polynomials():
    # §38d. Interpolation at 0 and d+1 positive nodes gives an error lower
    # bound. Exhibit a polynomial meeting the largest bound on the whole grid.
    from sage.all import QQ, PolynomialRing
    ring = PolynomialRing(QQ, 'x')
    x = ring.gen()

    def weights(nodes):
        return sum(prod(QQ(b) / abs(a - b) for b in nodes if b != a)
                   for a in nodes)

    for n in (2, 4, 8):
        t = (n + 1 - 2*x) / (n - 1)
        previous, current = ring.one(), t
        for d in range(1, n):
            nodes = min(combinations(range(1, n+1), d+1), key=weights)
            error = 1 / (1 + weights(nodes))
            p = ring.lagrange_polynomial([(a, (-1)**i * error) for i, a in enumerate(nodes)])
            assert p(0) == 1 - error and all(abs(p(j)) <= error for j in range(1, n+1))
            continuous = 1 / (1 + current(0))
            assert error == continuous if d == 1 else error < continuous
            if (n, d) == (4, 2):
                assert 6*p == x*x - 5*x + 5 and 50*continuous == 9
            previous, current = current, 2*t*current - previous
    print("Exact polynomial errors on all positive counts for 2, 4 and 8 assignments")


def check_pell_records():
    # §49a. Scan positive deficits with odd numerator, even allowing every
    # quarter midpoint. The comparison is exact since c increases strictly.
    records = [(1, 0)]
    for c in range(1, 1_000_001):
        x = 2 * ((isqrt(320*c*c) + 1) // 2) + 1
        a, b = records[-1]
        if (x - a)**2 < 320*(c - b)**2:
            records.append((x, c))

    x, c = 1, 0
    earlier, chebyshev = 1, 161
    sizes = []
    for r in range(1, 16):
        x, c = 161*x + 2880*c, 9*x + 161*c
        assert x == chebyshev and x*x - 320*c*c == 1 and x % 8 == 1
        earlier, chebyshev = chebyshev, 322*chebyshev - earlier
        if r <= 3:
            assert records[r] == (x, c)
        h = (x + 23 + 335) // 336
        sizes.append(h)
        a = 42*h - (x + 23)//8
        edges = 9 if r == 1 else 0
        singles = a - 2*edges
        assert 0 <= a < 42 and singles >= 0 and c+1 + edges + singles <= 20*h
        threshold = 32*42*h - 28
        assert theta_above_cutoff(a, c+1, threshold)
        assert not theta_above_cutoff(a+2, c, threshold)
        assert not theta_above_cutoff(a-1, c+1, threshold)
    assert len(records) == 4 and sizes[:3] == [1, 155, 49681]
    assert 23*1993 - 191*240 == -1 and 23*1883 - 191*240 == -2531
    assert 40*56*41*261 == 22960*6*6*29
    print("Odd numerators through a million pentagon counts and the first 15 minimum sizes checked")


def check_remaining_capital():
    """Work backwards from each possible continuation after the first bet in §36a."""
    def needed(entries, word):
        if not entries:
            return 0
        assert word
        stake = entries[0] if len(entries) == 1 else entries[0] + entries[-1]
        if word[0] == "W":
            return max(stake, needed(entries[1:-1], word[1:]) - stake)
        return stake + needed(entries + (stake,), word[1:])

    for entries, wins, cash, worst, margin in (
            ((1, 2, 3, 4, 5, 6), 5, 53, "WWLLLLWWW", 2),
            ((2, 3, 4), 4, 65, "LLLLLWWWW", -1)):
        costs = {}
        for positions in combinations(range(9), wins):
            word = "".join("W" if i in positions else "L" for i in range(9))
            costs[word] = needed(entries, word)
        assert len(costs) == 126
        assert cash - max(costs.values()) == margin
        assert [w for w, cost in costs.items() if cost == cash - margin] == [worst]
    print("Labouchere after one bet: 53 covers 51, 65 falls short of 66")


def check_last_payment():
    """Count tickets and first heads in §§31d.1–31d.2, using integer masses."""
    for t in range(1, 33):
        # Tickets above t leave immediately. The others wait for their number.
        tickets = range(1, (1 << t.bit_length()) + 1)
        for k in range(1, t + 1):
            stops = [0 if j > t else j if j <= k else None for j in tickets]
            forever = stops.count(None)
            seated = sum(i is None or i >= k for i in stops)
            assert seated - forever == stops.count(k) == 1
            assert seated + forever == 2 * (t - k) + 1
            for i in range(1, k + 1):
                before = sum(j is None or j >= i for j in stops)
                after = sum(j is None or j > i for j in stops)
                assert before - seated == after - forever == k - i

    for schedule in product((0, 1), repeat=10):
        paydays = [s for s, paid in enumerate(schedule, 1) if paid]
        k = len(paydays)
        # Bit zero is the first toss. All tails means no finite departure.
        exits = Counter(paydays[(w & -w).bit_length() - 1] for w in range(1, 1 << k))
        risk = (1 << k) - sum(exits.values())
        assert risk == 1
        if k:
            assert exits[paydays[-1]] == risk
        for s in range(11):
            q = sum(schedule[:s])
            left = sum(mass for day, mass in exits.items() if day <= s)
            outstanding = (1 << k) - left
            assert outstanding == 1 << (k - q)
            # The greatest admissible a_s is Q. Equality with the half
            # threshold still allows exactly one more advance.
            assert (2 * risk == outstanding) == (k - q == 1)
            for r in range(5):
                assert (risk << (r + 1) > outstanding) == (k - q <= r)
    print("Last-payment tickets through 32 and first heads on all 1024 ten-round schedules checked")


def check_three_mark_returns():
    """§31d.12. Each permutation acts on labelled complete states."""
    checked = 0
    for m in range(1, 65):
        for h in range(1, 2 * m + 1):
            limit = 2 * m - h + 1
            away = [1, 2] * m
            cycle = [0] + away[:limit]
            for mark in away[limit:]:
                cycle.extend([0, mark])
            assert [cycle.count(i) for i in range(3)] == [h, m, m]
            assert all(a != b for a, b in zip(cycle, cycle[1:] + cycle[:1]))
            assert (cycle + [0]).index(0, 1) - 1 == limit

            if len(cycle) > 9:
                continue
            marks = [0] * h + away
            longest = 0
            for step in permutations(range(len(marks))):
                if any(marks[i] == marks[j] for i, j in enumerate(step)):
                    continue
                for start in range(h):
                    state = step[start]
                    visits = 0
                    while marks[state]:
                        visits += 1
                        state = step[state]
                    longest = max(longest, visits)
                checked += 1
            assert longest == limit
    print(f"Three-mark returns checked on {checked} legal permutations through nine states "
          "and extremal cycles through 64 states at each away mark")


def check_fixed_order_estimates():
    """Bounds in the three-bucket proof for §50, with outward rounding."""
    from sage.all import RealIntervalField

    real = RealIntervalField(168)
    eps = real(10) ** -8
    K, h = 10**12, real(10)**6
    delta = real(5).sqrt() - 2
    assert 40 + 8 * delta + real(1)/20 < 42 - real(7)/(8 * 15)
    rho = (1 + 5 * real(2).sqrt()/8)/2
    assert rho**1024 < eps/(64*K)
    assert real(810)/K < eps/2

    # All bounds are worst at the smallest allowed h.
    p = (1 - (-real(17)/10).exp())**5
    gap = 8 - 20 * (p + 31*eps)
    assert gap > 0
    f = (5/h + 400 * (1023 + 62) * eps) / gap**2
    g = 48/h + 100 * ((-real(16)).exp() + eps)
    assert f < real(873)/10**5 and g < real(61)/10**6
    assert p - 31*eps - 41*g - f > real(35)/100
    assert 41*g + f + 2*((-real(17)/2).exp() + eps) < real(12)/1000
    print("Fixed orders: interval bounds separate 0.35 and 0.012 at h >= 10^6")


def suite():
    """Each row runs once, even when several sections share its calculation."""
    if __package__:
        from .exceptional_vertices import check_family_examples, check_four_cards
        from . import port_tables, signal_game, square_twins, undisturbed, unfinished_strings, walsh_questions
    else:
        from exceptional_vertices import check_family_examples, check_four_cards
        import port_tables, signal_game, square_twins, undisturbed, unfinished_strings, walsh_questions

    return (
        ("1", census),
        ("1", check_small_diameters),
        ("2", check_graphs),
        ("3", arithmetic),
        ("4", check_products),
        ("6a", check_brocot_clock),
        ("9 10", check_sibling_swaps),
        ("10", check_first_passages),
        ("12", check_cycle_covers),
        ("12a 12b", check_shifted_covers),
        ("12a 12b", check_oriented_covers),
        ("12c", check_closing_matchings),
        ("12d", check_switch_reads),
        *port_tables.CHECKS,
        *undisturbed.CHECKS,
        ("12i.5 12i.6", check_family_examples),
        ("12i.7 12i.8 12i.9", check_four_cards),
        *square_twins.CHECKS,
        ("13", check_correlation_gadget),
        ("13", check_partial_pins),
        ("14", check_rook_coefficients),
        ("17 18", check_fisher_matchings),
        ("19", check_first_cubic_cover),
        ("22w", check_alternating_records),
        ("22x", check_missing_unit_vectors),
        ("23", check_computation_windows),
        ("26", check_last_query),
        ("28", check_lady_branches),
        ("29", check_three_witnesses),
        ("30", check_harmonic_payments),
        ("31", check_first_mark),
        ("31d.1 31d.2", check_last_payment),
        ("31d.12", check_three_mark_returns),
        ("32", check_clause_boundary),
        ("32a", check_mixed_cut),
        ("32b", check_parity_clauses),
        ("32b", check_one_bit_marks),
        ("32c", check_parity_publication),
        *signal_game.CHECKS,
        ("32h 32i", check_first_copy),
        *walsh_questions.CHECKS,
        *unfinished_strings.CHECKS,
        ("34 35 36", check_signed_returns),
        ("36", check_labouchere),
        ("36", check_symmetric_cores),
        ("36a", check_remaining_capital),
        ("37", check_trial_lists),
        ("38 39", check_forced_choices),
        ("38a", check_newton_returns),
        ("38b 38c", check_radical_lists),
        ("38d", check_count_polynomials),
        ("40", check_marked_rows),
        ("42", check_graph_choice_strings),
        ("42 44", check_clique_choices),
        ("43", check_clique_edge_budget),
        ("45", check_ramsey_deletions),
        ("46 49", check_pell_deletions),
        ("47", check_theta_orders),
        ("47a 48a", check_first_discard),
        ("48 49a 50", check_terminal_exchanges),
        ("49 49a", check_pell_records),
        ("50", check_fixed_order_estimates),
    )


def main():
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="list sections, sources and calls without running")
    mode.add_argument("--section", help="run checks for one section, e.g. 12i.15 or §12i.15")
    args = parser.parse_args()
    if not __debug__:
        parser.error("checks require assertions. Remove -O and unset PYTHONOPTIMIZE")

    checks = suite()
    if args.section is not None:
        section = args.section.removeprefix("§")
        checks = [(ids, check) for ids, check in checks if section in ids.split()]
        if not checks:
            parser.error(f"no finite check for section {args.section!r}. See --list")

    for ids, check in checks:
        labels = " ".join("§" + s for s in ids.split())
        code = check.__code__
        source = f"experiments/{Path(code.co_filename).name}:{code.co_firstlineno}"
        print(f"{labels:<23} {source:<40} {check.__name__}()", flush=not args.list)
        if not args.list:
            check()
    if not args.list:
        print(f"Passed {len(checks)} check{'s' if len(checks) != 1 else ''}")


if __name__ == "__main__":
    main()
