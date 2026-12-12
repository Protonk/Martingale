#!/usr/bin/env python3
"""Re-pairings of the 16-vertex core.

Core single arcs:  X: 4>0>5>1>4, 0>8>1>9>0, 10>11>12>13>10     Y: 2>6>3, 2>7>3, 3>2, 3>14>15>2
Bidirected edges 4-6 and 5-7 are kept.  The ends 8..15 are paired by four bidirected paths of positive lengths
(paths between X and Y longer than one; digraph simple, connected, 2-in 2-out).  D' = D with X reversed.

Exact test for a named pair {u,w} (as stated by the user): mark row u, column u, row w, column w on the row/column
incidence cycles; each cyclic gap g gives +[g] ([1] is the empty path and is dropped), each untouched cycle with h
nodes gives +[2h]-[h]; the arc-placement polynomials of D-{u,w} and D'-{u,w} agree iff the multiplicities agree.

Parts: explicit digraphs and the test (make, bcycles, signature, first_failure, scan);
       the same test with the path lengths as variables (skeleton, sym_signature, solve_case).
needs check_family.py and square_twin_search.py in the same folder.
"""
import sys, os, itertools, collections
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_family as cf, square_twin_search as st

XC = [(4, 0), (0, 5), (5, 1), (1, 4), (0, 8), (8, 1), (1, 9), (9, 0), (10, 11), (11, 12), (12, 13), (13, 10)]
YC = [(2, 6), (6, 3), (2, 7), (7, 3), (3, 2), (3, 14), (14, 15), (15, 2)]
ENDS = list(range(8, 16)); YENDS = {14, 15}
MATCHINGS = [tuple(m) for m in st.matchings(ENDS)]

# ---------------- explicit digraphs ----------------
def make(m, lens):
    for (u, v), L in zip(m, lens):
        if ((u in YENDS) != (v in YENDS)) and L < 2: return None
    out = st.build(XC, YC, [((4, 6), 1), ((5, 7), 1)] + list(zip(m, lens)), 16)
    return out if st.valid(out) else None

def bcycles(out):
    """row/column incidence cycles; node 2v = row v, 2v+1 = column v; pos[node] = (cycle, index), list of cycle lengths"""
    n = len(out); inn = [[] for _ in range(n)]
    for u, ws in enumerate(out):
        for w in ws: inn[w].append(u)
    pos = [None] * (2 * n); lens = []
    for u in range(n):
        if pos[2 * u] is not None: continue
        c = len(lens); i = 0; cur = u; col = out[u][0]
        while True:
            pos[2 * cur] = (c, i); pos[2 * col + 1] = (c, i + 1); i += 2
            nxt = inn[col][0] if inn[col][1] == cur else inn[col][1]
            col = out[nxt][0] if out[nxt][1] == col else out[nxt][1]
            cur = nxt
            if cur == u: break
        lens.append(i)
    return pos, lens

def signature(pos, lens, u, w):
    marks = {}
    for node in (2 * u, 2 * u + 1, 2 * w, 2 * w + 1):
        c, i = pos[node]; marks.setdefault(c, []).append(i)
    sig = {}
    for c, h in enumerate(lens):
        if c in marks:
            idx = sorted(marks[c])
            for a, b in zip(idx, idx[1:] + [idx[0] + h]):
                if b - a != 1: sig[b - a] = sig.get(b - a, 0) + 1
        else:
            sig[2 * h] = sig.get(2 * h, 0) + 1; sig[h] = sig.get(h, 0) - 1
    return {g: c for g, c in sig.items() if c}

def first_failure(out, out2):
    """None if every named pair passes, else the first failing pair"""
    p1, l1 = bcycles(out); p2, l2 = bcycles(out2); n = len(out)
    for u in range(n):
        for w in range(u + 1, n):
            if signature(p1, l1, u, w) != signature(p2, l2, u, w): return (u, w)
    return None

def hamiltonian(out): return st.hamilton_cycle(out) is not None

def scan(N):
    stats = collections.Counter(); passing = []
    for m in MATCHINGS:
        for lens in itertools.product(range(1, N + 1), repeat=4):
            out = make(m, lens)
            if out is None: continue
            stats['admissible'] += 1; out2 = cf.reverse(out, XC)
            if first_failure(out, out2) is None:
                h, h2 = hamiltonian(out), hamiltonian(out2)
                passing.append((m, lens, h, h2)); stats['pass'] += 1
                stats['pass, Hamiltonicity ' + ('changes' if h != h2 else 'both' if h else 'neither')] += 1
    return stats, passing

# ---------------- path lengths as variables ----------------
# status[j]: '1' length 1; 'E' even length >= 2; 'O' odd length >= 3.  A form (c0,c1,..,c4) means c0 + c1*L1 + .. + c4*L4.
ZERO = (0, 0, 0, 0, 0); ONE = (1, 0, 0, 0, 0)
def fadd(a, b): return tuple(x + y for x, y in zip(a, b))
def fsub(a, b): return tuple(x - y for x, y in zip(a, b))
def fscale(a, k): return tuple(x * k for x in a)
def evalf(f, L): return f[0] + sum(c * x for c, x in zip(f[1:], L))
def status_of(lens): return tuple('1' if L == 1 else ('E' if L % 2 == 0 else 'O') for L in lens)
def representative(status): return tuple({'1': 1, 'E': 2, 'O': 3}[s] for s in status)

def skeleton(m, status, reverse):
    """incidence cycles of D (or D' if reverse) on the 32 row/column nodes of the core, rails as weighted edges;
    returns [(list of (node, prefix form), cycle length form)]"""
    arcs = ([(w, u) for (u, w) in XC] if reverse else list(XC)) + YC + [(4, 6), (6, 4), (5, 7), (7, 5)]
    adj = {x: [] for x in range(32)}; eid = [0]
    def edge(a, b, wt):
        adj[a].append((b, wt, eid[0])); adj[b].append((a, wt, eid[0])); eid[0] += 1
    for u, w in arcs: edge(2 * u, 2 * w + 1, ONE)
    for j, ((e, f), s) in enumerate(zip(m, status)):
        wt = ONE if s == '1' else tuple(1 if i == j + 1 else 0 for i in range(5))
        if s in ('1', 'O'):
            edge(2 * e + 1, 2 * f, wt); edge(2 * e, 2 * f + 1, wt)       # odd: column e ~ row f, row e ~ column f
        else:
            edge(2 * e + 1, 2 * f + 1, wt); edge(2 * e, 2 * f, wt)       # even: column e ~ column f, row e ~ row f
    assert all(len(v) == 2 for v in adj.values())
    seen = set(); cycles = []
    for s0 in range(32):
        if s0 in seen: continue
        cyc = []; pref = ZERO; cur = s0; last = None
        while True:
            seen.add(cur); cyc.append((cur, pref))
            nxt, wt, e = adj[cur][0] if adj[cur][0][2] != last else adj[cur][1]
            pref = fadd(pref, wt); last = e; cur = nxt
            if cur == s0: break
        cycles.append((cyc, pref))
    return cycles

def sym_signature(cycles, u, w):
    marks = {2 * u, 2 * u + 1, 2 * w, 2 * w + 1}; sig = collections.Counter()
    for cyc, total in cycles:
        hit = [pref for node, pref in cyc if node in marks]
        if hit:
            for a, b in zip(hit, hit[1:] + [fadd(hit[0], total)]):
                g = fsub(b, a)
                if g != ONE: sig[g] += 1
        else:
            sig[fscale(total, 2)] += 1; sig[total] -= 1
    return sig

def reduce_form(f, piv):
    f = tuple(Fr(x) for x in f)
    for k, expr in piv.items():
        if f[k] != 0:
            c = f[k]; f = tuple((0 if i == k else f[i]) + c * expr[i] for i in range(5))
    return f

def add_equation(e, piv):
    """piv plus the equation e = 0 (e already reduced); None if contradictory"""
    ks = [k for k in range(1, 5) if e[k] != 0]
    if not ks: return dict(piv) if e[0] == 0 else None
    k = ks[-1]; expr = tuple(0 if i == k else -e[i] / e[k] for i in range(5))
    new = {}
    for k2, ex in piv.items():
        c = ex[k]; new[k2] = tuple((0 if i == k else ex[i]) + c * expr[i] for i in range(5))
    new[k] = expr
    return new

def solve_case(m, status):
    """All affine families of lengths (within the status class) on which every pair of core vertices passes the test.
    Branching: if a form f has positive multiplicity in the formal difference, some form g of negative multiplicity
    must take the same value; every such equation f = g is followed up."""
    c1 = skeleton(m, status, False); c2 = skeleton(m, status, True)
    raw = []
    for u in range(16):
        for w in range(u + 1, 16):
            d = sym_signature(c1, u, w); d.subtract(sym_signature(c2, u, w))
            d = {f: c for f, c in d.items() if c}
            if d: raw.append(((u, w), d))
    leaves = []; seen = set()
    def rec(piv):
        key = tuple(sorted(piv.items()))
        if key in seen: return
        seen.add(key)
        for pair, d in raw:
            red = collections.Counter()
            for f, c in d.items(): red[reduce_form(f, piv)] += c
            pos = [f for f, c in red.items() if c > 0]; neg = [f for f, c in red.items() if c < 0]
            if pos or neg:
                if not pos or not neg: return
                for g in neg:
                    p2 = add_equation(fsub(pos[0], g), piv)
                    if p2 is not None: rec(p2)
                return
        leaves.append(piv)
    rec({})
    return leaves, len(raw)

def integer_points(status, piv, bound):
    """integer length vectors of the status class in the family piv, free lengths up to bound"""
    free = [k for k in range(1, 5) if status[k - 1] != '1' and k not in piv]
    def allowed(s): return [1] if s == '1' else [L for L in range(2, bound + 1) if (L % 2 == 0) == (s == 'E')]
    pts = []
    for vals in itertools.product(*[allowed(status[k - 1]) for k in free]):
        L = [1, 1, 1, 1]
        for k, v in zip(free, vals): L[k - 1] = v
        ok = True
        for k, ex in piv.items():
            if status[k - 1] == '1': continue
            val = ex[0] + sum(ex[i] * L[i - 1] for i in range(1, 5) if i not in piv)
            if val.denominator != 1 or val < 2 or (val % 2 == 0) != (status[k - 1] == 'E'):
                ok = False; break
            L[k - 1] = int(val)
        if ok: pts.append(tuple(L))
    return pts

def describe(piv, status):
    names = ['', 'L1', 'L2', 'L3', 'L4']; parts = []
    for k, ex in sorted(piv.items()):
        rhs = ' + '.join(([str(ex[0])] if ex[0] != 0 else []) + [(f"{ex[i]}*" if ex[i] != 1 else '') + names[i] for i in range(1, 5) if ex[i] != 0]) or '0'
        parts.append(f"{names[k]} = {rhs}")
    return '; '.join(parts) if parts else 'no relation'
