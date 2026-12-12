**No such pair exists on 17 or fewer vertices.** Beyond that the question is open; I have no proof.

Notation: R_{D−S}(s,t) = per(A_{D−S} + sI + tJ), and "named" means the two graphs share a vertex labelling under which R_{D−S} agrees for each S.

## What the hypotheses force (proved, any n)

- **Same skeleton.** For a named pair {u,w}, the two leading coefficients in t of R_{D−{u,w}} give the number of arcs between u and w, and c⁺(u,w)+c⁻(u,w), the common out-neighbours plus common in-neighbours. So both graphs have the same 2-cycles and the same single edges. D′ is D with a set X of single arcs reversed, and X has equal in- and out-degree at every vertex.
- **Cycle condition.** Write Y for the single arcs kept. I read your condition as: neither X nor Y is empty or a single directed cycle.
- **Pair counts.** Let ξ_u and η_u be the signed adjacency vectors of u along X and Y (+1 at out-neighbours, −1 at in-neighbours). Then c⁺+c⁻ is unchanged exactly when ⟨ξ_u,η_w⟩ + ⟨ξ_w,η_u⟩ = 0 for all u ≠ w.
- **No vertex meets both X and Y.** A vertex other than the two exceptional ones, z₁ and z₂, has at most one single arc in and one out, and balance puts both in X or both in Y. Suppose z₁ had arcs in both. Choose an X-neighbour p and a Y-neighbour q of z₁, neither equal to z₂; this is possible because z₁ is in no 2-cycle. Then ⟨ξ_p,η_q⟩ has contributions only from z₁ and z₂ and equals ±1 or ±2, which violates the condition. Conversely, vertex-disjoint X and Y satisfy it trivially.

So X and Y are vertex-disjoint and joined only by bidirected paths. Two shapes remain:

- z₁ and z₂ lie on one side, and the other side is at least two disjoint directed cycles.
- The single arcs at each z form two closed loops, and one figure-eight is reversed while the other is kept.

The smallest case has 10 vertices.

## Search

For each n the program builds every digraph of the family with every admissible X, reverses X, tests both for a Hamilton cycle, and compares. Counts are labelled constructions, with isomorphic repeats.

| n | (D, X) tested | opposite Hamiltonicity | of those, same rook polynomial for D and every D−v | and for every D−{u,w} | fewest named pairs that differ |
|---|---|---|---|---|---|
| 10 | 56 | 12 | 0 | 0 | n/a |
| 11 | 256 | 32 | 0 | 0 | n/a |
| 12 | 5,838 | 1,278 | 0 | 0 | n/a |
| 13 | 31,330 | 5,566 | 32 | 0 | 30 of 78 |
| 14 | 452,053 | 109,160 | 34 | 0 | 9 of 91 |
| 15 | 2,656,191 | 490,892 | 1,604 | 0 | 9 of 105 |
| 16 | 29,989,688 | 6,501,194 | 3,586 | 0 | 9 of 120 |
| 17 | 186,760,864 | 31,193,940 | 44,236 | 0 | 9 of 136 |

The rook polynomial is the s = 0 part of R: the number of ways to choose k arcs with distinct tails and distinct heads. Every opposite-Hamiltonicity pair fails there, at named pair deletions, before s enters.

For n ≤ 16 I also compared the pairs with equal Hamiltonicity. Full agreement on all named |S| ≤ 2 first occurs at n = 14, with 160, 256 and 1,056 constructions at n = 14, 15, 16. In every one D′ is isomorphic to D.

## Checks and limits

- **Generator.** Its isomorphism-class counts equal the census counts of digraphs with exactly two vertices in no 2-cycle, for n = 8 to 12 (107; 336; 2,442; 9,241; 58,767).
- **Outside check, n = 10 to 12.** `check_family.py` starts from the census, tries every balanced set of single arcs without using the disjointness lemma, and has its own rook code. The same isomorphism classes reach each stage as in the C program, and all 6,150 pairs the C program tested were rechecked one by one.
- **R tables.** The Python tables agree with direct sums over permutations on an 8-vertex and a 10-vertex digraph, for every named |S| ≤ 2 tried.
- **n ≥ 13** rests on the C program alone, apart from three example pairs rechecked in Python.
- **n = 17** covers only pairs of opposite Hamiltonicity.

Files are in this chat:
- fam.c
- check_family.py
- fam_output.txt