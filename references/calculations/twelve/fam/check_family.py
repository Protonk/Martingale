#!/usr/bin/env python3
"""Outside check of fam.c on small cases, from the census instead of from fam.c's generator.

usage: python3 check_family.py n dump_file census_file [census_file ...]
  census files: 32-byte records (type, ham, tau[14], k1, k2) written by enum3 / enum3x
  dump file:    lines 'P0 h h2 <D> | <D2>', 'P1 <D> | <D2>', 'P2 <D> | <D2>' from  DUMP=1 ./fam n 2

Census side: for every class with exactly two vertices in no 2-cycle, try EVERY set X of single arcs with
equal in- and out-degree at each vertex such that X and the remaining single arcs Y each contain two
arc-disjoint directed cycles; reverse X; test
  stage 0: c+(u,w)+c-(u,w) unchanged for all pairs      (the r_2 condition for named pair deletions)
  stage 1: rook polynomial of D-S unchanged for |S|<=1
  stage 2: rook polynomial of D-S unchanged for |S|<=2
  stage 3: R_{D-S}(s,t) unchanged for |S|<=2
Dump side: recheck every pair fam.c tested and compare the sets of isomorphism classes reaching each stage.
Rook polynomials here come from a recurrence on the components of the row/column graph, and are spot-checked
against a direct row-by-row count; nothing is shared with fam.c.
"""
import sys, struct, random
import numpy as np

def partitions(n):
    res = []
    def rec(rem, maxp, cur):
        if rem == 0:
            res.append(list(cur)); return
        for p in range(min(rem, maxp), 1, -1):
            if rem - p == 1: continue
            cur.append(p); rec(rem - p, p, cur); cur.pop()
    rec(n, n, [])
    return res

def read_census(n, files):
    types = partitions(n)
    for f in files:
        data = open(f, 'rb').read()
        for off in range(0, len(data), 32):
            typ, ham, tau, k1, k2 = struct.unpack_from('<BB14sQQ', data, off)
            sig = [0] * n; p = 0
            for l in types[typ]:
                for q in range(l): sig[p + q] = p + (q + 1) % l
                p += l
            yield tuple((sig[v], tau[v]) for v in range(n)), ham

def adjacency(out):
    n = len(out); A = np.zeros((n, n), dtype=np.int64)
    for v, ws in enumerate(out):
        for w in ws: A[v, w] += 1
    return A

def cert(out):
    import pynauty  # Only the isomorphism census needs certificates.
    return pynauty.certificate(pynauty.Graph(len(out), directed=True, adjacency_dict={v: list(ws) for v, ws in enumerate(out)}))

def in_family(A):
    if A.max() > 1 or np.diag(A).any(): return False
    return int(((A * A.T).sum(axis=1) == 0).sum()) == 2

def two_cycles(E):
    """E: arc list with in-degree = out-degree everywhere. True iff E holds two arc-disjoint directed cycles,
    i.e. E is non-empty and is not a single directed cycle."""
    if not E: return False
    nxt = {}
    for u, w in E:
        if u in nxt: return True
        nxt[u] = w
    u0 = E[0][0]; k = 1; v = nxt[u0]
    while v != u0:
        v = nxt[v]; k += 1
    return k < len(E)

BITS = {}
def admissible_sets(A):
    n = len(A)
    arcs = [(u, w) for u in range(n) for w in range(n) if A[u, w] and not A[w, u]]
    m = len(arcs)
    if m not in BITS:
        BITS[m] = ((np.arange(2 ** m)[:, None] >> np.arange(m)) & 1).astype(np.float32)
    bits = BITS[m]
    inc = np.zeros((m, n), dtype=np.float32)
    for i, (u, w) in enumerate(arcs):
        inc[i, u] += 1; inc[i, w] -= 1
    bal = np.flatnonzero((np.abs(bits @ inc) < 0.5).all(axis=1))
    for idx in bal:
        X = [arcs[i] for i in range(m) if bits[idx, i] > 0.5]
        Y = [arcs[i] for i in range(m) if bits[idx, i] < 0.5]
        if two_cycles(X) and two_cycles(Y):
            yield X

def reverse(out, X):
    new = [list(ws) for ws in out]
    for u, w in X: new[u].remove(w)
    for u, w in X: new[w].append(u)
    return tuple(tuple(ws) for ws in new)

def paircount(A):
    C = A @ A.T + A.T @ A
    return C - np.diag(np.diag(C))

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(a, b):
    r = [0] * max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r
PATH = {0: [1], 1: [1, 1]}
def path(e):
    if e < 0: return [0]
    if e not in PATH: PATH[e] = padd(path(e - 1), [0] + path(e - 2))
    return PATH[e]
def cyc(l):
    return padd(path(l - 1), [0] + path(l - 3))

def rookpoly(out, S=()):
    """matchings of the row/column graph of D-S, by size"""
    n = len(out); S = set(S)
    radj = {u: [w for w in out[u] if w not in S] for u in range(n) if u not in S}
    cadj = {}
    for u, ws in radj.items():
        for w in ws: cadj.setdefault(w, []).append(u)
    seen = set(); poly = [1]
    for x in [('r', u) for u in radj] + [('c', w) for w in cadj]:
        if x in seen: continue
        seen.add(x); stack = [x]; nv = 0; deg = 0
        while stack:
            y = stack.pop(); nv += 1
            nb = [('c', w) for w in radj[y[1]]] if y[0] == 'r' else [('r', u) for u in cadj[y[1]]]
            deg += len(nb)
            for z in nb:
                if z not in seen: seen.add(z); stack.append(z)
        e = deg // 2
        poly = pmul(poly, cyc(e) if e == nv else path(e))
    while len(poly) > 1 and poly[-1] == 0: poly.pop()
    return tuple(poly)

def rook_direct(out, S=()):
    """the same numbers by placing rooks row by row"""
    n = len(out); S = set(S); rows = [u for u in range(n) if u not in S]
    dp = {(0, 0): 1}
    for u in rows:
        nd = dict(dp)
        for (mask, k), c in dp.items():
            for w in out[u]:
                if w in S or (mask >> w) & 1: continue
                key = (mask | (1 << w), k + 1); nd[key] = nd.get(key, 0) + c
        dp = nd
    res = {}
    for (mask, k), c in dp.items(): res[k] = res.get(k, 0) + c
    return tuple(res.get(k, 0) for k in range(max(res) + 1))

def stage12(out, out2):
    n = len(out)
    if rookpoly(out) != rookpoly(out2): return 0
    for v in range(n):
        if rookpoly(out, (v,)) != rookpoly(out2, (v,)): return 0
    for u in range(n):
        for w in range(u + 1, n):
            if rookpoly(out, (u, w)) != rookpoly(out2, (u, w)): return 1
    return 2

def full_tables(out):
    """coefficient tables of R_{D-S}(s,t) for all named |S|<=2: sum over loop sets L of the rook polynomial of D-S-L"""
    n = len(out); cache = {}
    for U in range(1 << n):
        cache[U] = rookpoly(out, [v for v in range(n) if (U >> v) & 1])
    T = {}
    named = [()] + [(v,) for v in range(n)] + [(u, w) for u in range(n) for w in range(u + 1, n)]
    for S in named:
        sm = sum(1 << v for v in S); tab = {}
        for U in range(1 << n):
            if U & sm != sm: continue
            j = bin(U).count('1') - len(S)
            for i, c in enumerate(cache[U]): tab[(j, i)] = tab.get((j, i), 0) + c
        T[S] = tab
    return T

def hamiltonian(out):
    n = len(out)
    def rec(v, vis, k):
        if k == n: return 0 in out[v]
        return any(rec(w, vis | (1 << w), k + 1) for w in out[v] if not (vis >> w) & 1)
    return rec(0, 1, 1)

def parse(s):
    return tuple(tuple(int(x) for x in tok.split('>')[1].split(',')) for tok in s.split())

def main():
    n = int(sys.argv[1]); dumpfile = sys.argv[2]; census = sys.argv[3:]
    random.seed(1)
    # ---- census side
    nfam = 0; C = [set(), set(), set(), set()]; npairs = [0, 0, 0, 0]; opp = [0, 0, 0, 0]; spot = 0
    for out, ham in read_census(n, census):
        A = adjacency(out)
        if not in_family(A): continue
        nfam += 1; pc = paircount(A); ce = None
        for X in admissible_sets(A):
            out2 = reverse(out, X); A2 = adjacency(out2)
            assert (A2.sum(axis=0) == 2).all() and (A2.sum(axis=1) == 2).all() and A2.max() == 1
            if not (paircount(A2) == pc).all(): continue
            if ce is None: ce = cert(out)
            st = stage12(out, out2)
            if st == 2 and full_tables(out) == full_tables(out2): st = 3
            h2 = hamiltonian(out2)
            for k in range(st + 1):
                C[k].add(ce); npairs[k] += 1; opp[k] += (bool(ham) != h2)
            if random.random() < 0.2:
                S = random.sample(range(n), random.randint(0, 3)); spot += 1
                assert rookpoly(out2, S) == rook_direct(out2, S) and rookpoly(out, S) == rook_direct(out, S)
    print(f"n={n} census: {nfam} classes in the family")
    for k, name in enumerate(["pair counts", "rook polynomials, |S|<=1", "rook polynomials, |S|<=2", "R_(D-S), |S|<=2"]):
        print(f"   unchanged {name}: {npairs[k]} (class, X) pairs in {len(C[k])} classes; opposite Hamiltonicity in {opp[k]}")
    print(f"   rook recurrence against direct count on {spot} random deletions: agree")
    # ---- dump side
    F = [set(), set(), set()]; lab = {}; bad = 0; nP0 = 0
    for line in open(dumpfile):
        tag, rest = line.split(' ', 1)
        if tag == 'P0':
            h, h2, rest = rest.split(' ', 2); d, d2 = (parse(x) for x in rest.split('|'))
            lab[(d, d2)] = [int(h), int(h2), 0]; nP0 += 1
        else:
            d, d2 = (parse(x) for x in rest.split('|')); lab[(d, d2)][2] = max(lab[(d, d2)][2], int(tag[1]))
    for (d, d2), (h, h2, st) in lab.items():
        A = adjacency(d); A2 = adjacency(d2)
        X = [(u, w) for u in range(n) for w in range(n) if A[u, w] and not A2[u, w]]
        ok = in_family(A) and all(not A[w, u] for u, w in X) and all(sorted(a) == sorted(b) for a, b in zip(reverse(d, X), d2))
        Y = [(u, w) for u in range(n) for w in range(n) if A[u, w] and not A[w, u] and (u, w) not in X]
        ok = ok and two_cycles(X) and two_cycles(Y) and (paircount(A) == paircount(A2)).all()
        ok = ok and hamiltonian(d) == bool(h) and hamiltonian(d2) == bool(h2) and stage12(d, d2) == st
        if not ok: bad += 1
        ce = cert(d)
        for k in range(st + 1): F[k].add(ce)
    print(f"   fam.c dump: {nP0} tested pairs ({len(lab)} distinct); rechecked here (family, X admissible, pair counts, both Hamiltonicity flags, stage reached): {len(lab) - bad} agree, {bad} disagree")
    for k, name in enumerate(["pair counts", "rook polynomials, |S|<=1", "rook polynomials, |S|<=2"]):
        print(f"   classes reaching '{name}': census {len(C[k])}, fam.c {len(F[k])}, identical sets: {C[k] == F[k]}")

if __name__ == '__main__':
    main()
