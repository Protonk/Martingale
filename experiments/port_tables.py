"""Direct row placements for the two-port graphs in §§12e–12g."""

from functools import cache
from typing import NamedTuple


class Piece(NamedTuple):
    out: tuple
    entrance: int
    exit: int


def placements(out, x, y, deleted=None, reserved_row=None, reserved_column=None):
    """Sum placement weights, including the empty placement."""
    if deleted is not None and deleted in (reserved_row, reserved_column):
        return 0
    used = 0
    for column in (deleted, reserved_column):
        if column is not None:
            used |= 1 << column

    @cache
    def count(row, columns):
        if row == len(out):
            return 1
        total = count(row + 1, columns)
        if row == deleted or row == reserved_row:
            return total
        if not (columns >> row) & 1:
            total += x * count(row + 1, columns | (1 << row))
        for head in out[row]:
            if not (columns >> head) & 1:
                total += y * count(row + 1, columns | (1 << head))
        return total

    value = count(0, used)
    count.cache_clear()
    return value


def table(piece, x, y, deleted=None):
    from sage.all import matrix

    return matrix([[placements(piece.out, x, y, deleted, row, column)
                    for row in (None, piece.exit)]
                   for column in (None, piece.entrance)])


def series(left, right):
    offset = len(left.out)
    out = list(left.out)
    out[left.exit] += (offset + right.entrance,)
    out.extend(tuple(offset + v for v in row) for row in right.out)
    return Piece(tuple(out), left.entrance, offset + right.exit)


def close(left, right):
    joined = series(left, right)
    out = list(joined.out)
    out[joined.exit] += (joined.entrance,)
    return tuple(out)


TRIANGLE = Piece(((2,), (0, 2), (0, 1)), 1, 0)
SQUARE = Piece(((3,), (0, 2), (1, 3), (0, 2)), 1, 0)


def check_single_host(triangle=TRIANGLE, square=SQUARE):
    from sage.all import QQ, diagonal_matrix, matrix

    basis = matrix([[4, -2], [1, 1]])
    weights = diagonal_matrix([1, 8])
    a = table(triangle, 3, 8) * weights
    b = table(square, 3, 8) * weights
    assert basis.inverse() * a * basis == 32 * diagonal_matrix([65, 11])
    assert basis.inverse() * b * basis == (QQ(128)/3) * matrix([[650, 11], [22, 112]])
    assert 650 * 25 * 9 < 65**3 and 23 < 65

    # In this basis the four coefficients occupy different powers of z.
    for i in range(2):
        for j in range(2):
            unit = matrix(2, 2, 0)
            unit[i, j] = 1
            for u in (unit, 6 * basis * unit * basis.inverse()):
                c = 6 * basis.inverse() * u * basis
                coefficients = (112*c[1, 1], 11*c[1, 0], 22*c[0, 1], 650*c[0, 0])
                for m in (0, 1, 7):
                    z = (QQ(65)/11)**m
                    p = sum(value * z**k for k, value in enumerate(coefficients))
                    actual = (u * a**m * b * a**(2*m)).trace()
                    assert actual == (QQ(128)/18) * 352**(3*m) * p


def check_pieces():
    from sage.all import diagonal_matrix, matrix

    triangle, square = TRIANGLE, SQUARE
    forward, backward = series(triangle, square), series(square, triangle)
    a, b = table(triangle, 1, 1), table(square, 1, 1)
    assert a == matrix([[27, 13], [13, 7]])
    assert b == matrix([[86, 42], [42, 22]])
    assert (a*b - b*a).list() == [0, 8, -8, 0]
    assert matrix([(a**m * b * a**(2*m)).list() for m in range(4)]).rank() == 4

    # The first piece retains its return arc. The second has coincident ports.
    with_return = Piece(((2, 3), (0,), (1, 3), (1, 2)), 0, 1)
    coincident = Piece(((2, 3), (0, 2), (0, 1), (1,)), 3, 3)
    for x, y in ((1, 1), (2, 3)):
        d = diagonal_matrix([1, y])
        for left, right in ((triangle, square), (with_return, coincident)):
            joined = series(left, right)
            closed = close(left, right)
            for v in (None, *range(len(closed))):
                on_left = v if v is not None and v < len(left.out) else None
                on_right = v - len(left.out) if v is not None and v >= len(left.out) else None
                product = table(left, x, y, on_left) * d * table(right, x, y, on_right)
                assert table(joined, x, y, v) == product
                assert placements(closed, x, y, v) == (product * d).trace()
        f, g = table(forward, x, y), table(backward, x, y)
        assert g == f.transpose()
        difference = sum(y**(i+j) * (f[i,j]-g[i,j])**2 for i in range(2) for j in range(2))
        self_f = placements(close(forward, backward), x, y)
        self_g = placements(close(backward, forward), x, y)
        mixed = placements(close(forward, forward), x, y)
        assert self_f == self_g and self_f - 2*mixed + self_g == difference
        if (x, y) == (1, 1):
            assert difference == 128

    # At these weights each coefficient of a polynomial on ten vertices
    # occupies its own base digit. Every row has at most four choices.
    base = 4**10 + 1
    x, y = base**11, base
    reports = []
    for piece in (forward, backward):
        out = close(piece, triangle)
        reports.append((placements(out, x, y),
                        sorted(placements(out, x, y, v) for v in range(len(out)))))
    assert reports[0] == reports[1]

    five = Piece(((3, 4), (4,), (1, 3), (0, 2), (1, 2)), 0, 1)
    incoming = tuple(tuple(v for v, row in enumerate(five.out) if u in row) for u in range(5))
    reversed_five = Piece(incoming, five.exit, five.entrance)
    base = 4**5 + 1
    five_table = table(five, base**6, base)
    assert five_table == five_table.transpose() == table(reversed_five, base**6, base)
    decks = []
    for piece in (five, reversed_five):
        out = close(piece, forward)
        decks.append([placements(out, 1, 1, v) for v in range(len(out))])
    assert decks[0].count(248812) == 1 and 248812 not in decks[1]


CHECKS = (
    ("12e 12f", check_pieces),
    ("12g", check_single_host),
)


def check_port_tables():
    for _, check in CHECKS:
        check()
    print("Reversed pieces, triangle cards, the square difference and the single-host calculation checked")


if __name__ == "__main__":
    check_port_tables()
