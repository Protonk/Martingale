#!/usr/bin/env python3
"""Self-contained check of one explicit pair (20 vertices, d = 1).  Standard library only.

D is given by out-neighbour lists, X by a list of arcs; D' is D with the arcs of X reversed.
Everything else (single arcs, Y, exceptional vertices, bidirected paths, the square, the twins, d,
Hamiltonicity, placement counts) is recomputed here from D and X.

usage: python3 verify_square_twin_pair.py              (counts by a row-by-row recurrence)
       python3 verify_square_twin_pair.py --literal    (also enumerates every set of m <= d+3 arcs directly; slower)
"""
import itertools, sys

D = {0: (5, 8), 1: (4, 9), 2: (6, 7), 3: (2, 14), 4: (0, 6), 5: (1, 7), 6: (3, 4), 7: (3, 5), 8: (1, 10), 9: (0, 11),
     10: (11, 8), 11: (12, 9), 12: (13, 16), 13: (10, 18), 14: (15, 17), 15: (2, 19), 16: (12, 17), 17: (16, 14), 18: (13, 19), 19: (18, 15)}
X = [(4, 0), (0, 5), (5, 1), (1, 4), (0, 8), (8, 1), (1, 9), (9, 0), (10, 11), (11, 12), (12, 13), (13, 10)]

n = len(D); V = range(n)
arcsD = {(u, w) for u in V for w in D[u]}
assert set(X) <= arcsD
arcsD2 = (arcsD - set(X)) | {(w, u) for (u, w) in X}
D2 = {u: tuple(sorted(w for (x, w) in arcsD2 if x == u)) for u in V}

def describe(arcs):
    ok = len(arcs) == 2 * n and all(u != w for u, w in arcs)
    ok = ok and all(sum(1 for a in arcs if a[0] == v) == 2 and sum(1 for a in arcs if a[1] == v) == 2 for v in V)
    seen, stack = {0}, [0]
    while stack:
        v = stack.pop()
        for (u, w) in arcs:
            for x, y in ((u, w), (w, u)):
                if x == v and y not in seen: seen.add(y); stack.append(y)
    return ok and len(seen) == n
print("D  simple, loopless, two arcs in and two out everywhere, connected:", describe(arcsD))
print("D' simple, loopless, two arcs in and two out everywhere, connected:", describe(arcsD2))

# ---- structure
single = {(u, w) for (u, w) in arcsD if (w, u) not in arcsD}
Y = single - set(X); Xs = set(X)
VX = {v for a in Xs for v in a}; VY = {v for a in Y for v in a}
bal = lambda part: all(sum(1 for a in part if a[0] == v) == sum(1 for a in part if a[1] == v) for v in V)
bid = {v: sorted(w for w in D[v] if (w, v) in arcsD) for v in V}
exc = [v for v in V if not bid[v]]
print("single arcs:", len(single), "; X:", len(Xs), "; Y:", len(Y), "; X, Y vertex-disjoint:", not (VX & VY), "; balanced:", bal(Xs), bal(Y))
print("vertices with no bidirected neighbour:", exc, "; in X:", sorted(set(exc) & VX), "; in Y:", sorted(set(exc) & VY))
paths = []
for s in V:
    if len(bid[s]) == 1:
        chain = [s, bid[s][0]]
        while len(bid[chain[-1]]) == 2: chain.append([w for w in bid[chain[-1]] if w != chain[-2]][0])
        if chain[0] < chain[-1]: paths.append(chain)
between = [c for c in paths if (c[0] in VX) != (c[-1] in VX)]
d = min(len(c) - 1 for c in between); shortest = [c for c in between if len(c) - 1 == d]
print("bidirected paths:", "; ".join("-".join(map(str, c)) for c in paths))
print("between the parts:", "; ".join("-".join(map(str, c)) + " (length %d)" % (len(c) - 1) for c in between), "; d =", d, "; shortest:", len(shortest))
ends = [(c[0], c[-1]) if c[0] in VX else (c[-1], c[0]) for c in shortest]
(a, y1), (b, y2) = ends
sq = [(z, z2) for z in exc for z2 in exc if {(a, z), (z, b), (b, z2), (z2, a)} <= Xs]
print(f"square in X: {a} -> {sq[0][0]} -> {b} -> {sq[0][1]} -> {a}, with {a}, {b} ordinary and {sq[0][0]}, {sq[0][1]} exceptional:", len(sq) == 1 and a not in exc and b not in exc)
pred = lambda v: sorted(u for (u, w) in Y if w == v); succ = lambda v: sorted(w for (u, w) in Y if u == v)
print(f"y1 = {y1}, y2 = {y2}: single predecessors {pred(y1)}, {pred(y2)}; single successors {succ(y1)}, {succ(y2)}; same:", pred(y1) == pred(y2) and succ(y1) == succ(y2) and y1 != y2)

# ---- Hamiltonicity
def hamilton_dfs(G):
    path, its, vis = [0], [iter(G[0])], {0}
    while its:
        for w in its[-1]:
            if len(path) == n:
                if w == 0: return list(path)
            elif w not in vis:
                vis.add(w); path.append(w); its.append(iter(G[w])); break
        else:
            its.pop(); vis.discard(path.pop())
    return None
def cycle_covers(G):
    """all ways to keep one out-arc at every vertex so that every vertex also keeps one in-arc, as lists of cycles"""
    covers = []
    def rec(v, perm, used):
        if v == n:
            left, cyc = set(V), []
            while left:
                v0 = min(left); c = [v0]; left.discard(v0); x = perm[v0]
                while x != v0: c.append(x); left.discard(x); x = perm[x]
                cyc.append(c)
            covers.append(cyc); return
        for w in G[v]:
            if w not in used: rec(v + 1, perm + [w], used | {w})
    rec(0, [], frozenset())
    return covers
for name, G in (("D ", D), ("D'", D2)):
    hc = hamilton_dfs(G); cv = cycle_covers(G)
    print(f"{name}: exhaustive depth-first search:", "Hamilton cycle " + " ".join(map(str, hc)) if hc else "no Hamilton cycle")
    print(f"    {len(cv)} cycle covers, cycle lengths:", "; ".join(str(sorted((len(c) for c in x), reverse=True)) for x in cv))

# ---- placements of m arcs with distinct tails and distinct heads, after deleting {u, w}
def counts_dp(G, S, mmax):
    """row by row: layers[m] maps a set of used heads (as a bit mask) to the number of placements of m arcs using exactly those heads"""
    layers = [{0: 1}] + [{} for _ in range(mmax)]
    for u in V:
        if u in S: continue
        for m in range(mmax - 1, -1, -1):                 # descending, so each tail is used at most once
            for mask, c in list(layers[m].items()):
                for w in G[u]:
                    if w in S or (mask >> w) & 1: continue
                    layers[m + 1][mask | (1 << w)] = layers[m + 1].get(mask | (1 << w), 0) + c
    return [sum(layer.values()) for layer in layers]
def counts_literal(G, S, mmax):
    arcs = [(u, w) for u in V if u not in S for w in G[u] if w not in S]
    return [sum(1 for c in itertools.combinations(arcs, m) if len({x[0] for x in c}) == m and len({x[1] for x in c}) == m) for m in range(mmax + 1)]
literal = "--literal" in sys.argv
pairs = [(u, w) for u in V for w in V if u < w]
M = d + 5
equal = [0] * (M + 1); lit_ok = True; first_diff = []
for (u, w) in pairs:
    c1, c2 = counts_dp(D, {u, w}, M), counts_dp(D2, {u, w}, M)
    for m in range(M + 1): equal[m] += (c1[m] == c2[m])
    if c1[d + 4] != c2[d + 4]: first_diff.append((u, w, c1[d + 4], c2[d + 4]))
    if literal:
        lit_ok = lit_ok and counts_literal(D, {u, w}, d + 3) == c1[:d + 4] and counts_literal(D2, {u, w}, d + 3) == c2[:d + 4]
print(f"\n{len(pairs)} named pairs {{u,w}}; number with equal counts in D-{{u,w}} and D'-{{u,w}}, by m:")
print("   " + "  ".join(f"m={m}: {equal[m]}" for m in range(M + 1)))
print(f"all named pairs agree for every m <= d+3 = {d + 3}:", all(equal[m] == len(pairs) for m in range(d + 4)))
if literal: print(f"literal enumeration of arc sets for m <= {d + 3} gives the same counts for every named pair:", lit_ok)
print(f"pairs that differ at m = {d + 4} (u, w, count in D, count in D'):", first_diff)
