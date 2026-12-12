No. R_A does not determine Hamiltonicity, and it first fails at eight vertices. I took A to be a 0/1 matrix, so no parallel arcs, with 2-cycles allowed.

**The smallest pair.** These two digraphs on vertices 0–7 have identical R:

| Vertex | G₁ out-neighbours | G₂ out-neighbours |
|---|---|---|
| 0 | 1, 3 | 1, 5 |
| 1 | 0, 2 | 0, 2 |
| 2 | 3, 7 | 3, 6 |
| 3 | 2, 4 | 2, 4 |
| 4 | 1, 5 | 3, 5 |
| 5 | 4, 6 | 0, 7 |
| 6 | 5, 7 | 4, 7 |
| 7 | 0, 6 | 1, 6 |

- **G₁ is Hamiltonian.** It has two Hamilton cycles: 0→1→2→3→4→5→6→7→0 and 0→3→2→7→6→5→4→1→0.
- **G₂ is not.** Its four cycle covers have cycle lengths (6,2), (4,4), (4,2,2) and (4,2,2).

Both are strongly connected. For both:

- per(A + sI) = s⁸ + 5s⁶ + 12s⁴ + 16s² + 4
- rook numbers r₀,…,r₈ = 1, 16, 104, 352, 660, 672, 336, 64, 4

The full polynomial has 41 nonzero coefficients, and all of them agree.

**How often it happens at n = 8.** The class has 616 digraphs up to isomorphism and 418 distinct polynomials. Exactly two polynomials are shared by a Hamiltonian and a non-Hamiltonian digraph. The other one covers three digraphs: two with one Hamilton cycle each, and one with none.

**Why it can fail.** R counts partial permutations by how many loops and how many arcs they use. It never records how many cycles the arcs close into, and Hamiltonicity depends on that.

**Checks.**

- **n ≤ 7:** exhaustive search finds no counterexample, matching your result.
- **n = 8:** two implementations agree. One computes R from rook numbers of induced subdigraphs. The other sums over all 8! permutations directly.
- **Completeness:** the 616 classes account for all 22,025,430 labelled connected digraphs in the class.

**Variants,** each from a single implementation:

- **Parallel arcs allowed:** the threshold stays at eight; nothing appears through seven vertices.
- **2-cycles forbidden:** no counterexample through eleven vertices. Both digraphs above contain 2-cycles.

The script `hamilton_permanent_check.py` reproduces the n = 8 result.