#!/usr/bin/env python3
"""Runs the re-pairing analysis and prints every number quoted.  usage: python3 repair_run.py [N]   (explicit scan up to length N, default 7)"""
import sys, os, itertools, collections, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repair_family as rf
cf = rf.cf
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7

def in_family(lens, piv):
    return all(ex[0] + sum(ex[i] * lens[i - 1] for i in range(1, 5)) == lens[k - 1] for k, ex in piv.items())

print("pairings of the ends 8..15:", len(rf.MATCHINGS))
# 1. Hamiltonicity: depends on the pairing and on which paths have length 1
ham = collections.Counter()
for m in rf.MATCHINGS:
    for lens in itertools.product((1, 2), repeat=4):
        out = rf.make(m, lens)
        if out is None: continue
        ham[(rf.hamiltonian(out), rf.hamiltonian(cf.reverse(out, rf.XC)))] += 1
print("1. (pairing, which paths have length 1): admissible", sum(ham.values()), "; Hamiltonian (D, D'):", dict(ham))

# 2. the same test with lengths as variables, every pairing and every length class (1 / even / odd >= 3)
t = time.time(); cases = {}
for m in rf.MATCHINGS:
    for status in itertools.product('1EO', repeat=4):
        out = rf.make(m, rf.representative(status))
        if out is None: continue
        h, h2 = rf.hamiltonian(out), rf.hamiltonian(cf.reverse(out, rf.XC))
        cases[(m, status)] = (h, h2, rf.solve_case(m, status)[0])
chg = [k for k, v in cases.items() if v[0] != v[1]]
print(f"2. length classes: {len(cases)} admissible; Hamiltonicity changes in {len(chg)}; "
      f"of those, classes with any family of lengths on which all pairs of core vertices pass: {sum(1 for k in chg if cases[k][2])}  ({time.time()-t:.0f} s)")
fam = collections.defaultdict(lambda: [0, 0, set()])
for (m, status), (h, h2, leaves) in cases.items():
    for piv in leaves:
        key = (m, rf.describe(piv, status)); fam[key][0] += 1; fam[key][1] += len(rf.integer_points(status, piv, 9)); fam[key][2].add((h, h2))
print("   families on which all pairs of core vertices pass and that contain integer points:")
for (m, desc), (ncls, npts, hs) in sorted(fam.items(), key=str):
    if npts: print("     ", m, "|", desc, "| length classes", ncls, "| Hamiltonian (D, D'):", sorted(hs))
print("   families without integer points, by relation:", dict(collections.Counter(desc for (m, desc), v in fam.items() if v[1] == 0)))

# 3. explicit digraphs, all lengths up to N: the exact test on every named pair, and the symbolic answer on core pairs
t = time.time(); tally = collections.Counter(); stats = collections.Counter(); passing = collections.Counter()
for m in rf.MATCHINGS:
    for lens in itertools.product(range(1, N + 1), repeat=4):
        out = rf.make(m, lens)
        if out is None: continue
        stats['admissible'] += 1; out2 = cf.reverse(out, rf.XC); p1, l1 = rf.bcycles(out); p2, l2 = rf.bcycles(out2); n = len(out)
        core = all(rf.signature(p1, l1, u, w) == rf.signature(p2, l2, u, w) for u in range(16) for w in range(u + 1, 16))
        tally[(core, any(in_family(lens, piv) for piv in cases[(m, rf.status_of(lens))][2]))] += 1
        if core and all(rf.signature(p1, l1, u, w) == rf.signature(p2, l2, u, w) for u in range(n) for w in range(max(u + 1, 16), n)):
            h, h2 = rf.hamiltonian(out), rf.hamiltonian(out2)
            stats['every named pair passes'] += 1; stats[f"  Hamiltonian (D, D') = {(h, h2)}"] += 1; passing[m] += 1
print(f"3. explicit digraphs with all lengths <= {N}: {dict(stats)}  ({time.time()-t:.0f} s)")
print("   pairings that pass:", dict(passing))
print("   (core pairs pass on the explicit digraph, lengths lie in a symbolic family):", dict(tally))

# 4. spot check at larger lengths
random.seed(11); t = time.time(); tally = collections.Counter()
while sum(tally.values()) < 3000:
    m = random.choice(rf.MATCHINGS); lens = tuple(random.choice((1, random.randint(2, 40), random.randint(2, 12))) for _ in range(4))
    if sum(tally.values()) % 3 == 0: lens = (lens[0], lens[0]) + lens[2:]
    out = rf.make(m, lens)
    if out is None: continue
    out2 = cf.reverse(out, rf.XC); p1, l1 = rf.bcycles(out); p2, l2 = rf.bcycles(out2)
    core = all(rf.signature(p1, l1, u, w) == rf.signature(p2, l2, u, w) for u in range(16) for w in range(u + 1, 16))
    tally[(core, any(in_family(lens, piv) for piv in cases[(m, rf.status_of(lens))][2]))] += 1
print(f"4. 3000 random members with lengths up to 40: (explicit, symbolic) = {dict(tally)}  ({time.time()-t:.0f} s)")

# 5. reversing X against reversing only 10>11>12>13>10 and exchanging the names 0 and 1
random.seed(5); same = tot = 0
for _ in range(500):
    m = random.choice(rf.MATCHINGS); lens = tuple(random.randint(1, 5) for _ in range(4)); out = rf.make(m, lens)
    if out is None: continue
    d1 = cf.reverse(out, rf.XC); d2 = cf.reverse(out, rf.XC[8:]); sw = {0: 1, 1: 0}
    rel = {sw.get(v, v): tuple(sorted(sw.get(w, w) for w in ws)) for v, ws in enumerate(d2)}
    tot += 1; same += all(tuple(sorted(d1[v])) == rel[v] for v in range(len(out)))
print(f"5. D' equals (D with only the 4-cycle reversed) after exchanging the names 0 and 1: {same} of {tot} random members")
