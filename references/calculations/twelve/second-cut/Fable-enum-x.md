You're right about the hashing. My argument covered only the final buckets; the `seen` discard compares two hash words of the canonical form, so a collision there could have dropped a class. I reran sizes ten and eleven comparing full canonical adjacency rows (`enum3x.c`), and the class lists are byte-identical to the hashed ones: 46,883 and 493,406.

**What I used at sizes ten and eleven.** I used no hosts, and my earlier sentence claimed more than that check showed. It compared a host-independent invariant of each piece F = H − (b→a), with entrance a and exit b:

- **Four tables T[α,β][j][i].** Each counts pairs (S, P): S is a set of j loop vertices, and P is a set of i arcs with distinct tails and distinct heads that avoid S. With α = 1, no arc of P enters a and a is not in S. With β = 1, the same holds for arcs leaving b.
- **The same four tables for every F − v.** The entrance and the exit stay labelled, and the remaining vertices form a multiset.

Equal invariants are sufficient for two pieces to give equal R and equal deck in every host. No two pieces with opposite path status had equal invariants at sizes up to eleven. That rules out universal interchangeability, but says nothing about a particular host, so the triangle closure was unchecked at ten and eleven.

**The triangle closure, now run directly.** With K the bidirected triangle minus x→y, joined by x→a and b→y, the host's table is the sum over α, β of T_F[α,β] convolved with T_K[β,α], with the arc count shifted by α + β. Deck members come from the tables of F − v and K − u in the same way. I checked this formula against direct permanents on six hosts with eight and nine vertices, vertex by vertex.

| Piece size | Host size | Pieces | (R, deck) shared by opposite pieces |
|---|---|---|---|
| 6–9 | 9–12 | 264 to 89,784 | 0, agreeing with the census |
| 10 | 13 | 937,660 | 0 |
| 11 | 14 | 10,854,932 | 0 |

A first pass groups pieces by the lowest rows of the host's R and deck, which are functions of (R, deck). The second pass computes everything for the groups containing both kinds: 3,656 pieces at size ten and 52,280 at eleven.

**Limits.**

- **Scope:** at sizes ten and eleven, triangle closures are compared only with each other, not with all digraphs on 13 or 14 vertices.
- **Hashing:** the final grouping still compares 128-bit hashes of the tables. No step discards a piece by hash, so a collision could only produce a spurious match, and there were none.

Files are in this folder:
- gad.c
- gadhost.c
- check_host.py
- enum3x.c