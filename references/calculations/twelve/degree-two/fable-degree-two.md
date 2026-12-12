Not through twelve vertices, and beyond that I can't settle it. The hypothesis implies equal R and an equal deck, so the census already rules it out in that range. I also ran every such reversal directly.

| n | Reversals tested | All \|S\| ≤ 2 polynomials preserved | D′ is the converse of D on the same names | Other | Hamiltonicity changed |
|---|---|---|---|---|---|
| 8 | 5,933 | 25 | 22 | 3 | 0 |
| 9 | 65,908 | 53 | 47 | 6 | 0 |
| 10 | 827,909 | 169 | 142 | 27 | 0 |
| 11 | 11,500,435 | 475 | 390 | 85 | 0 |
| 12 | 174,198,382 | 1,676 | 1,325 | 351 | 0 |

**What the qualifying reversals are.** In this range every one of them produces a digraph isomorphic to D or to its converse, so Hamilton cycles correspond.

- **Cycle length other than 4:** D′ is exactly the converse of D. Every arc off the cycle lies in a 2-cycle.
- **Cycle length 4:** this is where all the "other" cases occur. Nearly all are the exchange of two opposite vertices of the 4-cycle (348 of 351 at n = 12). The remaining few are still isomorphic to D.

**The part I can prove.** If the cycle length k is not 4, the |S| = 2 conditions alone force every arc between the cycle and the rest of the digraph to lie in a 2-cycle.

1. The number of two-arc placements in D − {u,w} is a coefficient of R. It is fixed by the number of arcs between u and w, minus the number of common in-neighbours and common out-neighbours.
2. Take u = vᵢ on the cycle and w off it, and set g(j) = [w→vⱼ] − [vⱼ→w]. Comparing before and after reversal gives g(i+1) = g(i−1).
3. Since w has only two out-arcs and two in-arcs, a nonzero g with period 2 requires k = 4.

I have no proof that the arcs inside the complement, or the chords, must also be 2-cycles. That is observed in the search, not derived.

**Calibration.** With R alone, a single reversal can change Hamiltonicity: four do at n = 9. Requiring the named single deletions as well already stops it in this range.

**Checks.**

- **Exact comparison:** this search compares full coefficient tables, with no hashing.
- **Prefilter:** the two-arc count is used as a prefilter. Running without it for n ≤ 9 gives the same counts.
- **Direct sums:** two sample cases, including one of the non-exchange 4-cycle cases at n = 10, were confirmed by direct permutation sums.
- **Class list:** the n = 12 list is the one you recovered independently.

Files are in this folder:
- cyc.c
- check_cycle.py