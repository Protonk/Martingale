#!/usr/bin/env python3
"""Search for the square/twin family.

D: connected simple loopless digraph, two arcs in and two out at every vertex.
Single arcs (arcs not in a 2-cycle) split into vertex-disjoint balanced parts X and Y; each part holds exactly
two vertices with no bidirected neighbour ("exceptional").  D' = D with X reversed.
  X contains a directed square a -> z -> b -> z' -> a with z, z' exceptional, a, b ordinary.
  Y contains p -> y1 -> q and p -> y2 -> q (y1, y2 have the same single predecessor and successor; p, q exceptional).
  Bidirected paths a ... y1 and b ... y2 have length d; every other bidirected path between the parts is longer.
Test: exactly one of D, D' Hamiltonian, and for every named pair {u,w} the numbers of m-arc placements with
distinct tails and distinct heads in D-{u,w} and D'-{u,w} agree for all m <= d+3.

usage: python3 square_twin_search.py nmin nmax dmax
needs check_family.py (rook polynomials by component recurrence, Hamiltonicity, reversal) in the same folder.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_family as cf

Z, Z2, P, Q, A_, B_, Y1, Y2 = range(8)

def cycle_sets(total, maxp=None):
    """multisets of free-cycle lengths >= 3 with the given total"""
    if maxp is None: maxp = total
    if total == 0:
        yield (); return
    for c in range(min(total, maxp), 2, -1):
        for rest in cycle_sets(total - c, c): yield (c,) + rest

def x_specs(xs):
    """single-arc structures of X beyond the square, on xs further ordinary vertices"""
    for used in range(0, xs + 1):
        for fc in cycle_sets(xs - used):
            for e1 in range(0, used + 1):
                e2 = used - e1
                if (e1, e2) != (0, 0): yield ('cross', e1, e2, fc)      # z -> e1 vertices -> z',  z' -> e2 vertices -> z
                if e1 >= 2 and e2 >= 2: yield ('loops', e1, e2, fc)     # z -> e1 vertices -> z,   z' -> e2 vertices -> z'

def y_specs(ys):
    """single-arc structures of Y beyond p -> {y1,y2} -> q: two strands q -> ... -> p (not both empty), free cycles"""
    for used in range(1, ys + 1):
        for fc in cycle_sets(ys - used):
            for f1 in range(0, used // 2 + 1): yield (f1, used - f1, fc)

def single_arcs(xspec, yspec):
    nxt = [8]
    def strand(src, dst, k, arcs, slots):
        prev = src
        for _ in range(k):
            arcs.append((prev, nxt[0])); slots.append(nxt[0]); prev = nxt[0]; nxt[0] += 1
        arcs.append((prev, dst))
    def cycle(k, arcs, slots):
        vs = list(range(nxt[0], nxt[0] + k)); nxt[0] += k
        for i in range(k): arcs.append((vs[i], vs[(i + 1) % k]))
        slots.extend(vs)
    X = [(A_, Z), (Z, B_), (B_, Z2), (Z2, A_)]; xslots = [A_, B_]
    kind, e1, e2, fc = xspec
    if kind == 'cross':
        strand(Z, Z2, e1, X, xslots); strand(Z2, Z, e2, X, xslots)
    else:
        strand(Z, Z, e1, X, xslots); strand(Z2, Z2, e2, X, xslots)
    for c in fc: cycle(c, X, xslots)
    Y = [(P, Y1), (Y1, Q), (P, Y2), (Y2, Q)]; yslots = [Y1, Y2]
    f1, f2, fcy = yspec
    strand(Q, P, f1, Y, yslots); strand(Q, P, f2, Y, yslots)
    for c in fcy: cycle(c, Y, yslots)
    return X, Y, xslots, yslots, nxt[0]

def matchings(items):
    if not items:
        yield []; return
    a = items[0]
    for i in range(1, len(items)):
        for m in matchings(items[1:i] + items[i + 1:]): yield [(a, items[i])] + m

def length_choices(interior, mins):
    """path lengths L_i >= mins_i with sum(L_i - 1) = interior"""
    if not mins:
        if interior == 0: yield ()
        return
    for L in range(mins[0], interior + 2):
        for rest in length_choices(interior - (L - 1), mins[1:]): yield (L,) + rest

def build(X, Y, paths, nv):
    out = {v: [] for v in range(nv)}
    for u, w in X + Y: out[u].append(w)
    nxt = nv
    for (u, v), L in paths:
        chain = [u] + list(range(nxt, nxt + L - 1)) + [v]; nxt += L - 1
        for s, t in zip(chain, chain[1:]):
            out.setdefault(s, []).append(t); out.setdefault(t, []).append(s)
    return tuple(tuple(out[v]) for v in range(nxt))

def valid(out):
    n = len(out); indeg = [0] * n
    for v, ws in enumerate(out):
        if len(ws) != 2 or ws[0] == ws[1] or v in ws: return False
        for w in ws: indeg[w] += 1
    if any(x != 2 for x in indeg): return False
    seen = {0}; stack = [0]; und = [set(ws) for ws in out]
    for v, ws in enumerate(out):
        for w in ws: und[w].add(v)
    while stack:
        for w in und[stack.pop()]:
            if w not in seen: seen.add(w); stack.append(w)
    return len(seen) == n

def hamilton_cycle(out):
    """a Hamilton cycle as a vertex list, or None (exhaustive depth-first search)"""
    n = len(out); path = [0]; it = [iter(out[0])]; vis = 1
    while it:
        for w in it[-1]:
            if len(path) == n:
                if w == 0: return list(path)
                continue
            if not (vis >> w) & 1:
                vis |= 1 << w; path.append(w); it.append(iter(out[w])); break
        else:
            it.pop(); v = path.pop(); vis &= ~(1 << v)
    return None

def low_rook(out, S, mmax):
    p = cf.rookpoly(out, S)
    return tuple(p[m] if m < len(p) else 0 for m in range(mmax + 1))

def pairs_agree(out, out2, mmax):
    n = len(out)
    return all(low_rook(out, (u, w), mmax) == low_rook(out2, (u, w), mmax) for u in range(n) for w in range(u + 1, n))

def hypotheses(out, X):
    """Check the stated hypotheses from the digraph and X alone; returns (d, a, b, y1, y2) or raises AssertionError."""
    n = len(out); A = cf.adjacency(out)
    assert valid(out)
    single = {(u, w) for u in range(n) for w in range(n) if A[u, w] and not A[w, u]}
    X = set(X); assert X <= single
    Y = single - X
    VX = {v for a in X for v in a}; VY = {v for a in Y for v in a}
    assert not (VX & VY)
    for part in (X, Y):
        for v in range(n): assert sum(1 for a in part if a[0] == v) == sum(1 for a in part if a[1] == v)
    exc = {v for v in range(n) if not any(A[v, w] and A[w, v] for w in range(n))}
    assert len(exc & VX) == 2 and len(exc & VY) == 2 and len(exc) == 4
    bid = {v: [w for w in range(n) if A[v, w] and A[w, v]] for v in range(n)}
    cross = []                                       # maximal bidirected paths with one end in each part
    for s in sorted(VX - exc):
        assert len(bid[s]) == 1
        prev, cur, L = s, bid[s][0], 1
        while len(bid[cur]) == 2:
            prev, cur = cur, [w for w in bid[cur] if w != prev][0]; L += 1
        if cur in VY: cross.append((L, s, cur))
    d = min(L for L, _, _ in cross); short = [c for c in cross if c[0] == d]
    assert len(short) == 2
    (_, a, y1), (_, b, y2) = short
    assert y1 != y2 and a != b
    squares = [(z, z2) for z in exc for z2 in exc if {(a, z), (z, b), (b, z2), (z2, a)} <= X]
    assert len(squares) == 1 and squares[0][0] != squares[0][1]
    pred = lambda v: [u for (u, w) in Y if w == v]; succ = lambda v: [w for (u, w) in Y if u == v]
    assert pred(y1) == pred(y2) and succ(y1) == succ(y2) and len(pred(y1)) == 1 and len(succ(y1)) == 1
    return d, a, b, y1, y2

def search(n, d, found, stats):
    for xs in range(1, n):
        for ys in range(1, n):
            base = 8 + xs + ys + 2 * (d - 1)
            if (xs + ys) % 2 or base > n: continue
            for xspec in x_specs(xs):
                for yspec in y_specs(ys):
                    X, Y, xslots, yslots, nv = single_arcs(xspec, yspec)
                    xset = set(xslots); sing = set(X + Y)
                    rest = [s for s in xslots + yslots if s not in (A_, B_, Y1, Y2)]
                    for m in matchings(rest):
                        mins = [d + 1 if (u in xset) != (v in xset) else (2 if (u, v) in sing or (v, u) in sing else 1) for u, v in m]
                        for lens in length_choices(n - base, mins):
                            out = build(X, Y, [((A_, Y1), d), ((B_, Y2), d)] + list(zip(m, lens)), nv)
                            if len(out) != n or not valid(out): continue
                            stats['built'] += 1
                            out2 = cf.reverse(out, X)
                            h, h2 = hamilton_cycle(out) is not None, hamilton_cycle(out2) is not None
                            stats['both' if h and h2 else 'neither' if not (h or h2) else 'opposite'] += 1
                            if h == h2: continue
                            if pairs_agree(out, out2, d + 3):
                                stats['agree'] += 1; found.append((n, d, out, out2, tuple(X), xspec, yspec))

if __name__ == '__main__':
    nmin, nmax, dmax = map(int, sys.argv[1:4])
    for d in range(1, dmax + 1):
        for n in range(nmin, nmax + 1):
            found = []; stats = dict(built=0, both=0, neither=0, opposite=0, agree=0)
            search(n, d, found, stats)
            print(f"d={d} n={n}: {stats['built']} digraphs with X; Hamiltonian both {stats['both']}, neither {stats['neither']}, exactly one {stats['opposite']}; "
                  f"of those, placements agree for all named pairs and m<={d+3}: {stats['agree']}", flush=True)
            for (n_, d_, out, out2, X, xspec, yspec) in found[:3]:
                print("   D :", ' '.join(f"{v}>{a},{b}" for v, (a, b) in enumerate(out)))
                print("   D':", ' '.join(f"{v}>{a},{b}" for v, (a, b) in enumerate(out2)), "| X:", ' '.join(f"{u}>{w}" for u, w in X))
