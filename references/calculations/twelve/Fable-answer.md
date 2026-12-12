Not through twelve vertices. An exhaustive search finds no such pair, and I can't settle the question beyond that in either direction. Adjacency matrices are 0/1 and 2-cycles are allowed.

| n | Digraphs up to isomorphism | R values shared by a Hamiltonian and a non-Hamiltonian digraph | Same, with the deck added |
|---|---|---|---|
| 8 | 616 | 2 | 0 |
| 9 | 4,988 | 3 | 0 |
| 10 | 46,883 | 14 | 0 |
| 11 | 493,406 | 46 | 0 |
| 12 | 5,712,809 | 289 | 0 |

**Why the deck is so strong.** Through eleven vertices, R together with the deck identifies the digraph up to two operations:

- **Global converse:** reversing every arc.
- **Partial converse:** reversing the arcs inside a vertex set that has exactly one arc entering and one arc leaving, then reattaching those two arcs at the swapped ends. This accounts for one extra coincidence at n = 10 and five at n = 11.

Both operations carry Hamilton cycles to Hamilton cycles: the cycle crosses such a set once, and that segment is simply traversed backwards. So in that range nothing the deck fails to see can change Hamiltonicity. At n = 12 I checked only the mixed question, not this classification.

**A direct construction also fails at small sizes.** The obvious way to build a counterexample is two one-in one-out pieces that are interchangeable in every host for both R and the deck, where one has a Hamiltonian path between its ports and the other does not. No such pair exists among pieces with up to eleven vertices.

**Checks.**

- **Enumeration:** complete against labelled counts for n ≤ 8; the same generator is used above that.
- **n ≤ 11:** two differently organized programs agree on every count.
- **n = 8:** recomputed independently by direct sums over permutations, giving 418 values of R and 424 of R with deck, none of the latter mixed.
- **n = 12:** one program only.
- **Hashing and prefilter:** comparisons use 128-bit hashes of the coefficient tables, and a cheap prefilter that is a function of R. Neither can hide a true coincidence.

The search program is `enum3.c`.