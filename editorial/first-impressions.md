# First impressions of *the master's tools?*

Read against the draft at `4046ceb`. Links open the corresponding sections in the present edition. · [Editorial notes](reading-notes.md)

Each numbered section had a fresh Sol reader. Each reader saw the Markdown page with its heading and any epigraph, together with the brief background reproduced below where applicable. The sweep covered the numbered sections only. The reports are quoted as received. Statements inside them record what a reader took the page to mean and may contain errors.

The readers were asked what the section established, where they first lost the thread, if anywhere, and how readable they found it. Their choices were “clear”, “effortful but readable” and “lost”. The two Astra coordinators compared these reactions with the surrounding text.

| Sections | Clear | Effortful but readable | Lost |
|---|---:|---:|---:|
| 1–22k | 10 | 53 | 0 |
| 23–50 | 8 | 44 | 0 |
| All numbered sections | 18 | 97 | 0 |

## [§1. A ruler with four realizations](../paper/the-masters-tools.md#1-a-ruler-with-four-realizations)

**Clear**

> The section establishes that one distance multiset admits four oriented settings, which yield three possible left-gap readings and two possible larger-end-gap readings. The enumeration and table were easy to follow. The first phrase that made me pause was “the same contact alphabet sizes,” since the table gives the readings but leaves the counts implicit.

## [§2. A circuit that writes its description](../paper/the-masters-tools.md#2-a-circuit-that-writes-its-description)

**Effortful but readable**

> I understood that a description copies itself exactly when its contact values properly colour the graph, yielding bipartiteness or three-colourability, and that prescribed settings either settle within one step or never settle. I first paused at “every gap of 4 or 5 stays as it is for the first step.” I had to infer that each of those gaps belongs to just one reflection pair. Stating that correspondence there would make the dynamics easier to follow.

<details><summary>Background supplied to this reader</summary>

> A, B and their reflections are the only four normalized realizations of D₀, all changed by reflection. The contact p reads the left gap and u the larger end gap.

</details>

## [§3. Integer addresses and triangular gates](../paper/the-masters-tools.md#3-integer-addresses-and-triangular-gates)

**Effortful but readable**

> I understood that atom addressing preserves the shared distance multiset exactly at n=2 and n≥19, while sums of distances after a triangular gate distinguish the four original and reflected rulers. I first stumbled at “both contact values” because the packet mentions the two end gaps without defining the contact values or how they determine the languages. The squared-distance test and the triangular-gate calculation were easy to follow.

<details><summary>Background supplied to this reader</summary>

> A=(0,1,4,10,12,17), B=(0,1,8,11,13,17) have the same distances, as do their reflections in 17/2. The left and the larger end gaps yield three-colourability and bipartiteness as the two reproduction conditions (3).

</details>

## [§4. One distance list for several cells](../paper/the-masters-tools.md#4-one-distance-list-for-several-cells)

**Clear**

> I understood that a polynomial-time encoding into one exact distance list with an efficiently testable realization would imply P = NP. Keeping all settings distinct already forces exponential list size, and the base-18 construction realizes that scale. The final paragraph shows that the minimum mark count has a well-defined exponential growth rate. I followed the argument throughout. I inferred that “each setting reproduces itself” means that without wires every independent assignment is valid.

<details><summary>Background supplied to this reader</summary>

> D₀ is the distance list of the six-mark rulers of diameter 17 with four normalized realizations. In (3), L_p is the graph language of three-colourability, with a reproducing description assigning one ruler per vertex.

</details>

## [§5. Extension to the plane](../paper/the-masters-tools.md#5-extension-to-the-plane)

**Clear**

> I understood how ruler conflicts encode Wang tilings, how finite squares characterize plane existence, and how clocked three-colourability deciders turn P = NP into a tiling statement. The ZFC palette illustrates a different source of unprovability. I followed the construction throughout. I paused at “The author's lean” because the phrase assumes earlier context, though the two formulas immediately make the intended claim explicit.

<details><summary>Background supplied to this reader</summary>

> L_p is three-colourability. Ruler cells reflect on contact conflict.

</details>

## [§6. What reaches the receiver](../paper/the-masters-tools.md#6-what-reaches-the-receiver)

**Effortful but readable**

> The two apparatuses turn a program's halting into a publicly observable distinction between secrets. Choosing a Rosser-sentence search makes distinguishability, tiling, and the correctness of a particular polynomial-time algorithm undecidable in T. I first had to infer the observation rule at “The tick falls on the second payment and its acknowledgement is away from home.” The packet has yet to say what triggers a tick or what counts as home.

## [§7. Two presentations of the circuit language](../paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language)

**Clear**

> The section constructs a provably total program that agrees with three-colourability on standard inputs if ZFC is consistent, while ZFC can prove neither sign of the program’s language being in P. The first proof would force a tail that contradicts its conclusion. I followed the argument throughout. I paused at the initial silence because I could see why it preserves two short examples, but the proof here never uses them.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability on simple labelled graphs encoded by sorted adjacency lists. Candidates are programs with an explicit polynomial clock.

</details>

## [§8. Agreement on all graphs](../paper/the-masters-tools.md#8-agreement-on-all-graphs)

**Effortful but readable**

> I understood that each standard input has provable agreement, while the universal agreement sentence is equivalent over ZFC to its consistency. The first snag was “all admit a reproducing description.” I needed to know what that description does and how it explains rejection after a proof of θ switches the program to H. The reverse implication was easier to follow, especially the distinction between a trace and a proof certifying it.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. If T is consistent it decides neither sign of θ.

</details>

## [§8a. The two first signs](../paper/the-masters-tools.md#8a-the-two-first-signs)

**Effortful but readable**

> I understood that consistency makes each first sign separately consistent with ZFC, although neither occurs in the standard computation. The final construction shows why completeness of the proof enumeration has to be provable in ZFC for the agreement-to-consistency argument. I paused at “Have g copy e” because e had no definition in the packet. I inferred from the last sentence that it was the original proof enumerator.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. (10) equates global agreement of K with L_p to Con(T).

</details>

## [§9. One tape for all the clocks](../paper/the-masters-tools.md#9-one-tape-for-all-the-clocks)

**Effortful but readable**

> The section encodes refutations of polynomial-time candidates as sparse blocks of binary ones, making the resulting difference dyadic exactly when the language is in P and transcendental otherwise. I could follow the digit-access and complexity arguments. The first place I lost the thread was the closing reference to (11), whose statement I needed to understand the claimed equivalence.

<details><summary>Background supplied to this reader</summary>

> An exponent k clocks an ordinary candidate at (input length + 2)^k. T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. Under consistency, θ is independent.

</details>

## [§10. A first passage on a normal tape](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape)

**Effortful but readable**

> I understood the main result to be that a normal tape with efficient digit access can have a first prefix with at most one-quarter ones at a position determined by a program's halting time. The largest such position for a given program-size limit is a transform of busy beaver. I first paused at “clock k suffices exactly when (12) has at most k blocks of ones” because the packet gives no definition of (12).

<details><summary>Background supplied to this reader</summary>

> C concatenates binary atoms 2,6,10,… . At a signal depth d∈D_E swap the first two atoms (width d+3, first digit j_d=(d+1)2^d+2) to form C_E. Each swap contributes one separated block of ones to C_E−C.

</details>

## [§11. The two reductions](../paper/the-masters-tools.md#11-the-two-reductions)

**Effortful but readable**

> The section characterizes both reductions by the first proof sign, connects NP membership plus infinitude to consistency, and identifies what remains to prove for the P=NP equivalence. I first paused at “a clock exponent (c(|x|+1)).” The step would read more smoothly if it named the input length to which that exponent applies and explained why the clock covers the hardwired search on (G_z). The complement argument then follows.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. H diagonalizes against clocked nondeterministic machines on graphs G_z encoding their tables. Either first sign is possible in a model of consistent T.

</details>

## [§12. Two cycle covers](../paper/the-masters-tools.md#12-two-cycle-covers)

**Effortful but readable**

> I took the section to explain why exact algebraic counts carry distinctions that Boolean existence can erase. The two covers made that concrete: both have permanent one, but only one is Hamiltonian. I first lost the thread at “replay a purported small circuit inside the computation whose coefficient the circuit is to obtain.” I couldn’t tell what was being replayed or how the wire saving made the replay possible.

## [§12a. The permanent after a vertex deletion](../paper/the-masters-tools.md#12a-the-permanent-after-a-vertex-deletion)

**Effortful but readable**

> I understood that the permanent encodes partial arc sets, that matching deletion polynomials can still conceal opposite Hamiltonicity, and that fully labelled principal permanents recover the Hamilton cycle counts. The first snag was “with least terms 14 and 13 respectively.” I eventually read those as minima over the individual deletion evaluations at (1,0), but “terms” made me look back at the polynomial coefficients.

<details><summary>Background supplied to this reader</summary>

> A cycle cover of a loopless digraph selects one incoming and one outgoing arc per vertex. Its count is the permanent.

</details>

## [§12b. The weight of a return](../paper/the-masters-tools.md#12b-the-weight-of-a-return)

**Effortful but readable**

> I understood that a signed return can vanish through cancellation, that recording the cycle count or matching deletion labels can reveal distinctions hidden by coarser reports, and that partial reversal preserves the cycle data. The first sentence that made me pause was “The report admits every complete cover.” I had to infer that all complete covers were assigned to one report class before I could read the product formula.

<details><summary>Background supplied to this reader</summary>

> R_A(s,t)=per(A+sI+tJ), J all ones. The eight-vertex pair has equal R and different Hamiltonicity. R(1,0) counts cycle packings.

</details>

## [§12c. The closing matching](../paper/the-masters-tools.md#12c-the-closing-matching)

**Effortful but readable**

> I understood that exact replies after erasure require one mark per distinct answer row. The closing-matching example needs five bits on the 24-vertex graph when Alice commits first, versus one bit when the matching is known. I first paused at “the stopped integer K_0 already on the receipt,” because I did not know what was stopped or how its integer encodes the prefix bits. I could pick the thread back up at the permutation argument.

## [§12d. Reading the switches](../paper/the-masters-tools.md#12d-reading-the-switches)

**Effortful but readable**

> I followed the walk test, the argument that accepting states determine which switches have been read, and the four-position family where Hamiltonicity equals inner-product parity and exactly 2n probes suffice in the worst case. I first lost the connection at “In the four-layer block the positions of both factors are available to the reader.” I could follow the hidden weighted bit comparison on its own, but couldn’t tell what that final sentence was meant to establish about read order.

<details><summary>Background supplied to this reader</summary>

> π takes entrances to exits, τ closes back to entrances. Alternating layers of disjoint adjacent pairs permit straight or crossed connections at each switch. All m! possible π require distinct marks if τ is disclosed later.

</details>

## [§12e. A piece and its reverse](../paper/the-masters-tools.md#12e-a-piece-and-its-reverse)

**Clear**

> Testing two pieces in their reverse hosts forces their transfer tables to agree, and equal tables give equal permanents in every host. The triangle–square example shows that a piece and its reverse can agree in reversal-symmetric hosts, even on the deletion deck, yet differ when paired with the piece itself. I followed the argument. The final phrase “Both orders” made me pause to infer that it meant AB and BA.

<details><summary>Background supplied to this reader</summary>

> R_A(s,t)=per(A+sI+tJ), J all ones. The deletion deck lists these polynomials after each single-vertex deletion.

</details>

## [§12f. Recovering the deletion cards](../paper/the-masters-tools.md#12f-recovering-the-deletion-cards)

**Effortful but readable**

> I understood that the whole table and multiset of deletion tables characterize the reports in every host, and that the chosen finite family distinguishes them through cubic evaluations. I first hesitated at “compare the reports” because the term is undefined in the excerpt. The proof resolves it when the host-vertex cards are subtracted from the decks. The final example shows why agreement in the triangle alone is insufficient.

<details><summary>Background supplied to this reader</summary>

> W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order. A piece has an entrance and an exit. Its 2×2 table T reserves the entrance column and/or exit row. M=diag(1,√y) T diag(1,√y). Serial joining multiplies M, closure takes the trace. A and B are bidirected triangle and square each missing arc 0→1.

</details>

## [§12g. One host](../paper/the-masters-tools.md#12g-one-host)

**Clear**

> The full polynomial for the single host H_{w+3} distinguishes whole reservation tables and individual piece deletion tables. The first differing coefficient reduces the comparison to a cubic whose lowest nonzero coefficient is too small for the proposed rational root. After subtracting host deletions, the deck retains the piece cards with multiplicity. I followed the proof. “Fable tested” was the first unexplained reference, in the separate computational paragraph.

<details><summary>Background supplied to this reader</summary>

> W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order. H_m=A^m B A^{2m} uses serial copies of the opened bidirected triangle A and square B. T is the two-port reservation table. In comparing unlabelled single deletions, host cards can be subtracted once whole tables agree.

</details>

## [§12h. An undisturbed copy](../paper/the-masters-tools.md#12h-an-undisturbed-copy)

**Effortful but readable**

> The two joinings differ in spanning-path count but have the same placement data at the ports, even after corresponding vertex deletions, so their host polynomials and decks agree. I first slowed at “Of the columns $b,c$ one then remains available.” I had to infer that this is the branch where the surviving exit row uses its diagonal, and that the other branches cancel.

<details><summary>Background supplied to this reader</summary>

> W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order. The four port polynomials record reserving the entrance column, exit row, both or neither.

</details>

## [§12i. Thirteen vertices](../paper/the-masters-tools.md#12i-thirteen-vertices)

**Effortful but readable**

> I understood that thirteen is the minimum order for opposite Hamiltonicity with matching polynomials and single-deletion decks, and that a double deletion distinguishes this pair. The straight-minus-crossed factorization made the single-deletion agreement clear. I first lost the computational thread at (p_3-p_2), whose terms are undefined here. I could follow the displayed simplification, but I could not see how it yielded the differences used in the next identity.

<details><summary>Background supplied to this reader</summary>

> Take the seven-vertex piece with rows 12,23,36,14,0,46,0 and a=5,b=4,c=6. Join to its reverse copy by matching b,c to b′,c′ and returning a′→a. B(S) reserves exit rows S and forbids the diagonal at a, E(S) also reserves row a. Both are symmetric in the exits. W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order.

</details>

## [§12i.1. Two orientations](../paper/the-masters-tools.md#12i1-two-orientations)

**Effortful but readable**

> I read the claim as saying that the named two-vertex deletions determine the outcome of a cycle reversal up to isomorphism and converse. The triangle example shows how a three-arc count can pick up relative orientation where two-arc counts do not. I lost the connection at “Suppose two orientations … are reported”: I could follow the observation and example, but I couldn't tell how they were meant to connect to the general claim.

<details><summary>Background supplied to this reader</summary>

> W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order. A named deletion specifies the vertex labels. A single edge has just one orientation.

</details>

## [§12i.2. Chords of the reversed cycle](../paper/the-masters-tools.md#12i2-chords-of-the-reversed-cycle)

**Effortful but readable**

> I read this as classifying the single edges that can meet the reversed cycle. The deletion counts fix the signed adjacency square, which forces opposite vertices of a four-cycle to share exterior single edges and forces chords to alternate signs under rotation. The first place I paused was “Connectedness makes C spanning,” since connectedness is absent from the packet’s prior assumptions. The conclusion follows there if connectedness is assumed.

<details><summary>Background supplied to this reader</summary>

> D is simple loopless with two arcs in and two out. D′ reverses one cycle C of single edges. Assume all m-arc placement counts r_m agree after every named deletion of two vertices.

</details>

## [§12i.3. The shortest joining path](../paper/the-masters-tools.md#12i3-the-shortest-joining-path)

**Effortful but readable**

> I understood the shortest paths to isolate the first placement count that can detect the reversal. The double deletions make that count vanish, forcing a four-cycle whose opposite paths can be exchanged to realize the reversal. I first paused at “Group placements by their undirected edges with multiplicities,” where I had to infer that placements are the arc sets counted by r_m. I also had to infer that k denotes the cycle length.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. Here X is a single directed cycle C. Assume equal r_m after every double deletion. Only the case of all noncycle edges incident with C being bidirected remains.

</details>

## [§12i.4. Several cycles](../paper/the-masters-tools.md#12i4-several-cycles)

**Effortful but readable**

> I understood that matching named double-deletion counts determine the digraph up to reversal when at most one vertex has four single edges, and that the example shows how two such vertices can admit a change on the original names. I first paused at the claim that the two rows of PB come from distinct far endpoints. I had to unpack how P selects a row of B and how XPB=0 repeats it around the cycle.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. Matching double deletions force XB+BX=0. For disjoint vertex sets the shortest bidirected joins give a partial matching P with XPB=0.

</details>

## [§12i.5. Two exceptional vertices](../paper/the-masters-tools.md#12i5-two-exceptional-vertices)

**Effortful but readable**

> I understood the goal to be reconstruction up to transpose from the named two-vertex deletions, assuming a cycle cover without directed 2-cycles. I followed the argument through “Both exceptional vertices are therefore in $B$.” That is where I lost the link to the theorem. I was waiting to see how concentrating the exceptional vertices in $B$ conflicts with the cycle-cover hypothesis.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. A shortest path between disjoint X and B consists of bidirected edges. Each endpoint has exactly one such neighbour.

</details>

## [§12i.6. A two-cycle in every cover](../paper/the-masters-tools.md#12i6-a-two-cycle-in-every-cover)

**Effortful but readable**

> I understood that equal double deletions in the two-exception case force a square that makes every cycle cover use a 2-cycle, and that 2-SAT can detect whether a cover avoids one. I first paused at “far endpoints.” I had to read into the next paragraph to connect the repeated rows of PB to the distinct vertices at the other ends of the bidirected paths.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. A vertex with no bidirected neighbour is exceptional. In a proposed reversal with two exceptions, equal double deletions force disjoint X,B, both exceptions in B and XPB=0 for the shortest-path matching P. Some row i of PB is nonzero.

</details>

## [§12i.7. Three exceptional vertices](../paper/the-masters-tools.md#12i7-three-exceptional-vertices)

**Effortful but readable**

> I understood the argument to rule out shared exceptional vertices and reduce the cover case to two shortest contacts from one directed square through z. The opening reference to the conclusion of §12i.5 left me unsure of the ultimate claim. The first step I could not reconstruct was why a matched row of PB occurs at exactly two vertices with one ordinary neighbour between them. From the square onward, the cover constraint was easy to follow.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. Ordinary vertices have a bidirected neighbour. Equal double deletions imply XB+BX=0, and XPB=0 for the shortest bidirected joins when disjoint. Two equal matched rows of PB give endpoints with the same single predecessor and successor. A square joined at opposite corners to these endpoints forces a 2-cycle in a cover.

</details>

## [§12i.8. Four named deletions](../paper/the-masters-tools.md#12i8-four-named-deletions)

**Effortful but readable**

> I understood the four deletions to isolate mixed placements and give a positive difference: longer joins contribute nonnegatively, and the shortest joins leave four unit contributions. I first had to stop at “It uses the outgoing slot of z for η=1 and its incoming slot for η=−1.” I had to trace how the orientation at w determines the slot at z before I could follow the forbidden-edge count.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. In X the directed square z,a,b,c,z shares z with another directed cycle through s→z→r. The only shortest joins to B, of length d, start at a,c and end at t_a,t_c with common predecessor p and successor q. The proposed cover has no 2-cycle.

</details>

## [§12i.9. The first differing degree](../paper/the-masters-tools.md#12i9-the-first-differing-degree)

**Effortful but readable**

> I understood the construction to give a Hamiltonian graph whose mate is non-Hamiltonian, with double-deletion counts first differing at degree d+3. I could follow the cycle and the XPB cancellation. I paused at “leave at least one end of every surviving path unrestricted” because I could not see from the packet how an unrestricted end forces agreement, or what restriction the sentence refers to.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. P matches endpoints of shortest bidirected joins. XPB gives the first possible double-deletion difference. H is the alternating sum of four differences at degree d+3 for deletions (r,p),(r,q),(s,p),(s,q).

</details>

## [§12i.10. Four exceptional vertices](../paper/the-masters-tools.md#12i10-four-exceptional-vertices)

**Effortful but readable**

> I read this as an order-twenty example where reversing X changes Hamiltonicity and the two-vertex deletion counts first separate at m=5. I paused at “the two sets.” Its immediate antecedent is the exceptional vertices grouped as {0,1} and {2,3}, but the listed edges meet neither pair. I inferred that the distance is between the vertex sets incident to X and B. The scope of the minimality claim also depends on the earlier square and twin conditions.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order. Exceptional vertices have no bidirected neighbour.

</details>

## [§12i.11. Four paths of equal length](../paper/the-masters-tools.md#12i11-four-paths-of-equal-length)

**Effortful but readable**

> I understood that equal subdivision preserves the Hamilton-cycle count gap and postpones the first placement-count difference for deletions of up to two vertices. I first slowed at “at most one single arc,” where I had to infer that “single” meant an arc of X or B, outside the bidirected paths. The subsequent reversal argument made that reading fit.

<details><summary>Background supplied to this reader</summary>

> X consists of cycles (4,0,5,1), (0,8,1,9), (10,11,12,13). B consists of paths 2→6→3, 2→7→3, 3→2 and 3→14→15→2. E reverses X in D. The bidirected endpoint pairs are (4,6),(5,7),(8,10),(9,11),(12,14),(13,15). W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order.

</details>

## [§12i.12. Three names at a shared vertex](../paper/the-masters-tools.md#12i12-three-names-at-a-shared-vertex)

**Effortful but readable**

> I followed the inclusion–exclusion and triangle argument as showing that a vertex incident to both reversed and retained single edges would violate the two-arc counts. I paused at “The path through $z$ occurs in exactly one orientation,” where “in exactly one of $D$ and $E$” would have oriented me faster. I was left wondering how the absence of a shared vertex implies the opening conclusion when different sets of single edges can be connected by bidirected edges.

<details><summary>Background supplied to this reader</summary>

> r_m counts placements of m arcs with no repeated tail or repeated head. A single edge has just one orientation.

</details>

## [§12i.13. Three names on a shortest path](../paper/the-masters-tools.md#12i13-three-names-on-a-shortest-path)

**Effortful but readable**

> I understood that three deletions detect a reversal between disjoint parts at the first possible degree, and that two deletions can fail even with the full placement polynomials. I first paused at “let $P$ match the ends”: I could infer the matrix indexing from $F=PB$, but only later did I realize the proof uses a one-to-one matching of the shortest-path endpoints.

<details><summary>Background supplied to this reader</summary>

> Graphs are connected simple loopless digraphs with indegree and outdegree two. r_m counts m-arc sets with distinct tails and distinct heads. X and B are the skew adjacency matrices of reversed and retained single arcs. Assume all counts agree for at most three named deletions. Shared vertices have already been excluded. A component contributing a difference needs single edges of both kinds.

</details>

## [§12i.14. Gaps on the incidence cycles](../paper/the-masters-tools.md#12i14-gaps-on-the-incidence-cycles)

**Clear**

> I understood that signed multiplicities from the marked gaps and unmarked cycles determine whether two cards have the same arc-placement polynomial, and that the first differing multiplicity locates the first differing coefficient. I followed the argument through. The opening phrase “agreement at every degree” briefly left me wondering whether it meant the full two-variable polynomial. Also, the notation r_j appears without an explicit definition, though its meaning is inferable.

<details><summary>Background supplied to this reader</summary>

> Each arc u→v joins row u to column v in the bipartite incidence graph, a union of cycles because all indegrees and outdegrees are two. A deletion card removes both occurrences of each named vertex. W counts placements using each adjacency row and column at most once, weighting diagonals x and arcs y. It and R=per(A+sI+tJ) determine each other at fixed order.

</details>

## [§12i.15. Four sums of odd gaps](../paper/the-masters-tools.md#12i15-four-sums-of-odd-gaps)

**Effortful but readable**

> The four odd-gap totals distinguish the two orientations whenever exactly one is Hamiltonian. The verification reduces Hamiltonicity to two length choices and the gap differences to finite differences at fixed parities. My first pause was “Every unmarked cycle has even length”: to see why the odd-gap total is even, I had to recall that marked cycles also have even length, since the incidence graph is bipartite.

<details><summary>Background supplied to this reader</summary>

> X consists of cycles (4,0,5,1), (0,8,1,9), (10,11,12,13). B consists of paths 2→6→3, 2→7→3, 3→2 and 3→14→15→2. E reverses X in D. In the row-column incidence cycles, mark both occurrences of each deleted name. For odd j the exponent b_j counts cyclic gaps of j edges between successive marks.

</details>

## [§12i.16. When the pair is named](../paper/the-masters-tools.md#12i16-when-the-pair-is-named)

**Effortful but readable**

> I understood the section to prove sharp bounds of three marks for the sum and four for the parity report when the receiver learns the pair afterward. The tables make the lower-bound argument easy to follow as a list of reports that must get distinct marks. I first stumbled at “Number the pairings as follows” because I didn’t know how the listed endpoint pairs and path lengths specify the graphs in a row.

<details><summary>Background supplied to this reader</summary>

> On deleting names (u,w), o_uw is the sum of odd incidence-cycle gaps. O lists o_uw for (0,11),(0,13),(4,11),(4,13), and s sums them. Opposite Hamiltonicity gives one or two changes of ±2, with equal sign and distinct second names if two. X consists of cycles (4,0,5,1), (0,8,1,9), (10,11,12,13). B consists of paths 2→6→3, 2→7→3, 3→2 and 3→14→15→2. E reverses X in D.

</details>

## [§12i.17. One bit and a random choice](../paper/the-masters-tools.md#12i17-one-bit-and-a-random-choice)

**Effortful but readable**

> The section reduces the graph task to identifying one of two offered colours with a one-bit message, then derives optimal worst-case errors for shared and independent coins. I first paused at “Fix the question and the member” because those names precede the formulation that explains them. Later, “Between the extremes the bit decides” briefly sounded like a rule for intermediate colours. Naming the pair $(1,m)$ there would settle it.

<details><summary>Background supplied to this reader</summary>

> The sender sees a graph report and commits a mark before the receiver learns the possible pair with opposite Hamiltonicity. One report has three necessary colours, another four. Every pair of colours can be offered.

</details>

## [§12j. The number of remaining cycles](../paper/the-masters-tools.md#12j-the-number-of-remaining-cycles)

**Effortful but readable**

> The layer construction gives two cycle counts with matching moments through order m−1 and opposite parity. I followed the recurrence and the contrast between testing for a spanning path and recording parity. The last paragraph asks me to take more on trust. “The whole port tables agree at every depth” is the first point where the packet leaves me without the definitions I need, especially for the table entries and B(S), E(S).

<details><summary>Background supplied to this reader</summary>

> The seven-vertex piece C has outgoing rows 12,23,36,14,0,46,0 on vertices 0 through 6. Its entrance is a=5, exits b=4,c=6.

</details>

## [§13. A permanent for the reproducing descriptions](../paper/the-masters-tools.md#13-a-permanent-for-the-reproducing-descriptions)

**Clear**

> The triangle construction realizes the monomials indexed by Boolean inputs and their pairwise products. Their exponent vectors give the correlation polytope, so a permanent projection would yield an extended formulation and hence a matrix-size lower bound. I followed the argument throughout. The final paragraph adds a separate result I could follow: partial assignments are feasible exactly when the forced true inputs create no prescribed conflict.

<details><summary>Background supplied to this reader</summary>

> The four settings A,B,A*,B* have left contacts 1,1,5,4. A description reproduces just when the contacts properly colour the graph.

</details>

## [§14. The number of true terminals](../paper/the-masters-tools.md#14-the-number-of-true-terminals)

**Effortful but readable**

> Fixing the number of true inputs makes extension NP-complete by encoding independent sets. With row and column conflicts instead, the witness polynomial records rook placements, and its top coefficient is the permanent. Truncated coefficient arithmetic explains the circuit-size transfer. My first pause was at “Two Boolean bits per vertex select a setting”: the available settings and the meaning of an unequal contact were missing from the packet, so I could follow the VNP argument only in outline.

<details><summary>Background supplied to this reader</summary>

> In J_n, w_ij is false exactly when both x_i and x_j are true. Formula (20) sums ∏X_i over true inputs times ∏Y_ij over jointly true pairs, with common multiplicity 2·4^(3 binom(n,2)).

</details>

## [§15. Restriction to matchings](../paper/the-masters-tools.md#15-restriction-to-matchings)

**Effortful but readable**

> I understood how the proof scan separates the complexity of the matching and nonmatching restrictions, when an injective reduction survives, and why closure under adding an isolated vertex encodes consistency. I first slowed at “use the compiler of §11”: I could follow why padding avoids collisions, but needed the compiler’s guarantee to understand why encoding the input in its states preserves the required answer. The final reference to prescribed extension felt abrupt.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. (11) asks for θ↔σ in T.

</details>

## [§16. The order of the two proofs](../paper/the-masters-tools.md#16-the-order-of-the-two-proofs)

**Effortful but readable**

> I understood (24) to identify computable end selection with being outside P, and (25) to require opposite proofs to arrive earlier in a fixed enumeration. I first paused at “the two proof obligations for the selector transfer.” I could follow the displayed conditions, but had to reconstruct what was being transferred from the earlier comparison with SAT. The trace replay paragraph made the distinction between producing an opposite proof and proving its precedence clear.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. (18) restricts K to matchings and their complement. Under consistency θ is independent of T.

</details>

## [§16a. Two complete enumerations](../paper/the-masters-tools.md#16a-two-complete-enumerations)

**Effortful but readable**

> I understood that two provably complete proof enumerators can give opposite diagonal outcomes under inconsistency, even though they agree under consistency. The first place I paused was “The box of §8a is independent of f.” I had to infer that the box is the fixed provability predicate for T. With that reading, the Löb argument shows that consistency rules out any proof the second enumerator would withhold.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. Each enumerator f gives its own diagonal θ_f. By (11a), proof of either sign of θ is equivalent in T to ¬Con(T).

</details>

## [§16b. Two consecutive proofs](../paper/the-masters-tools.md#16b-two-consecutive-proofs)

**Effortful but readable**

> I followed how buffering makes opposite-sign proofs adjacent, how swapping their order changes the language, and why an examiner given the unordered pair needs one bit to recover the sign. I first paused at the final equivalence's “C,” which the packet does not define. The surrounding sentences suggest it means Con(T), after which the pointwise agreement versus unprovable finite difference makes sense.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. A is θ with the original search. B uses a second search whose first sign is reversed if a sign occurs. They agree precisely under Con(T).

</details>

## [§17. A common counterexample to colouring programs](../paper/the-masters-tools.md#17-a-common-counterexample-to-colouring-programs)

**Effortful but readable**

> I understood the equivalence as saying that P≠NP holds exactly when every finite list of polynomial-time colouring programs shares arbitrarily large colourable counterexamples in this graph family. The Fisher construction and the argument for (26) tracked. I first lost the thread at “To prove the first line of (25),” because I could follow what the search tests but lacked the statement of (25) and the meaning of E₊.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. σ means P=NP. Reproducing descriptions in (3) correspond to proper three-colourings.

</details>

## [§18. The first change of perfect matching](../paper/the-masters-tools.md#18-the-first-change-of-perfect-matching)

**Clear**

> I understood that changing the all-links matching amounts to selecting disjoint base cycles, and that a three-edge-colouring requires those cycles to be even and span the base. On K₄ a smallest change improves the odd-cycle count but cannot be retained in a successful matching. I briefly paused at “successful choice” to connect it to the opening even-complement criterion. Nothing stopped me.

<details><summary>Background supplied to this reader</summary>

> A cubic base B gives a triangle per vertex in B^Δ, joined by one link per base edge. Three-colouring the line graph Y(B) is equivalent to three-edge-colouring B.

</details>

## [§19. Colourable graphs on which a bounded move fails](../paper/the-masters-tools.md#19-colourable-graphs-on-which-a-bounded-move-fails)

**Effortful but readable**

> The covers preserve three-edge-colourability and odd cycles while increasing girth, so any fixed bound on matching changes can leave the initial matching stuck. I first hesitated at “a colouring with the current matching as one colour class,” because I had to infer that the matching lives in the triangle expansion, whereas the existence claim concerns the line graph of the base. I followed the cover construction, but the final reference to o(M) had no definition in the packet.

<details><summary>Background supplied to this reader</summary>

> A cubic base B gives a triangle per vertex in B^Δ, joined by one link per base edge. Three-colouring the line graph Y(B) is equivalent to three-edge-colouring B. Starting from the matching of all links, the least nonzero symmetric difference to another matching is twice the base girth.

</details>

## [§20. A clock inside a proof](../paper/the-masters-tools.md#20-a-clock-inside-a-proof)

**Effortful but readable**

> I understood that a fixed proof can produce different call orders at the same elapsed time, and that padding can change the elapsed time without changing the resulting process. A fixed enumerator's stage instead determines the prefix by replay. I first lost the connection at “either checked result has positive sign in (25).” The packet does not explain what the sign records, so I could follow the trace calculation more confidently than its consequence for first signs.

## [§21. A checked reply](../paper/the-masters-tools.md#21-a-checked-reply)

**Effortful but readable**

> I understood that totality of the checked-reply machine reduces to supplying graph witnesses at a positive-first proof stage, even though consistency makes every standard input exit immediately. I first hesitated at “Define a machine R on triples”: the move from the SAT challenge game to this different reply mechanism leaves me to infer whether the game is an analogy or supplies an ingredient.

<details><summary>Background supplied to this reader</summary>

> T is ZFC and σ means P=NP. P₊(t) says step t emits a proof of θ. E₊ means the positive sign came first. A proof of either sign exists exactly under ¬Con(T). In (26), separation is equivalent to finding for every b,n a sufficiently large graph defeating the first b colouring programs.

</details>

## [§22. A refutation and its first stage](../paper/the-masters-tools.md#22-a-refutation-and-its-first-stage)

**Clear**

> The first emitted sign determines which finite-fragment extension is refutable. Every refutation can be reduced to one built from the first-sign trace, so the positive obligation amounts to proving that a SAT search program has a missed witness on each such input. I followed the reduction. The final sentence about Fable was abrupt because the packet does not identify Fable or specify which hypothesis it means.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. The two obligations (25) are E₊→¬σ and E₋→σ.

</details>

## [§22a. Two proofs of the same sentence](../paper/the-masters-tools.md#22a-two-proofs-of-the-same-sentence)

**Effortful but readable**

> I understood that F proves the self-referential sentence exactly when the searcher misses a satisfiable formula, while R can also prove it if R is inconsistent. The final paragraph uses this to classify the set of provable instances. My first pause was “For F this contradicts reflection.” The packet hadn't stated the reflection principle being used, so I had to infer what T knows about F from that sentence.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. F is a fixed finite fragment certifying the traces. R=F+θ. In T, E₊ iff □_F¬θ iff ¬Con(R), E₋ iff □_Fθ. π refutes R.

</details>

## [§22b. Removing one axiom](../paper/the-masters-tools.md#22b-removing-one-axiom)

**Effortful but readable**

> I took this to separate unrestricted axiom removal from removal by a length-bounded search. The delayed searchers make the bounded claim equivalent to the absence of a refutation of R, even with polynomial slack. I first had to pause at “Failure gives a refutation π to which §22 applies.” I could infer that the bounded search excludes the miss case, but the move from that exclusion to an explicit refutation is compressed.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. F is a fixed finite fragment certifying the traces. R=F+θ. In T, E₊ iff □_F¬θ iff ¬Con(R), E₋ iff □_Fθ. π refutes R. M(w) says clocked searcher w misses a satisfiable formula. By (30a) □_F A_w iff M(w) and □_R A_w iff M(w) or E₊. M(w,l), P_J(w,l) test for a miss, respectively a J-proof of A_w, of length at most l.

</details>

## [§22c. The two signs](../paper/the-masters-tools.md#22c-the-two-signs)

**Effortful but readable**

> I understood that the same first-miss comparison controls provability and refutability in F and R for every D, while D determines the truth of an instance when no miss occurs. The first place I paused was “By (30) J is consistent.” The packet gives the equivalence that handles J=R, but I had to supply the separate consistency fact for J=F before following the argument about proof lengths.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. F is a fixed finite fragment certifying the traces. R=F+θ. In T, E₊ iff □_F¬θ iff ¬Con(R), E₋ iff □_Fθ. π refutes R. M(w) says clocked searcher w misses a satisfiable formula. In §22a the first proof of A_w is compared with the first miss by bit length.

</details>

## [§22d. An interval of sentences](../paper/the-masters-tools.md#22d-an-interval-of-sentences)

**Effortful but readable**

> I read this as characterizing exactly which sentences let provability and refutability in a finite fragment detect the respective first signs. The clipping formula parameterizes that interval, and the final application asks whether P=NP already belongs to it. I first hesitated at “The signs are reversed as in (30),” because I could not tell what assignment was being reversed. The displayed equivalences restored the thread.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. F is a fixed finite fragment certifying the traces. R=F+θ. In T, E₊ iff □_F¬θ iff ¬Con(R), E₋ iff □_Fθ. π refutes R. By (11a), each sign has a proof iff ¬Con(T).

</details>

## [§22e. Halting in two models](../paper/the-masters-tools.md#22e-halting-in-two-models)

**Effortful but readable**

> The proposition characterizes when opposite verdicts on D can coexist with inclusion of halting theories. Initial embeddings then preserve the first proof sign, so such a pair for either verdict on P=NP would rule out (25). I first paused at “the arithmetics are nonstandard by consistency of T.” I had to supply the link that S asserts a contradiction proof while consistency rules out every standard code for one.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. (25) asks T to prove E₊→¬σ and E₋→σ. Provability of either sign is equivalent in T to ¬Con(T).

</details>

## [§22f. The least working exponent](../paper/the-masters-tools.md#22f-the-least-working-exponent)

**Effortful but readable**

> I understood the section to characterize halting-preserving pairs in both directions using bounds on working clocks and missed lengths, and to turn a uniform bound on missed lengths into a halting test for P=NP. The first “Apply §22e” made me pause. The stated equivalence concerns whether a sentence is provably equivalent to a halt, while the preceding argument shows that N satisfies every halting statement provable in A. The connection could use a sentence.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. C means Con(T), S=T+¬C. σ means P=NP. d is the least proof of contradiction in T. M≼ₕN means every standard program halting in M halts in N. For arithmetical D a pair M≼ₕN with D true then false exists exactly when D is not provably equivalent in S to a halt. One may arrange that the integers of M form an initial segment of those of N.

</details>

## [§22g. A finite change of language](../paper/the-masters-tools.md#22g-a-finite-change-of-language)

**Effortful but readable**

> A provably finite change can move the first correct decider beyond every T-provably total bound evaluated at d in a single model, even when the original index has such a bound. Requiring totality in T+¬D and convergence in that model rules out the example. I first had to pause at “the numeral map embeds the integers of M as an initial segment” to understand how the internal model retains the old proof search and computations.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. In S=T+¬Con(T), d is the least T-contradiction proof. (30f) asks for one model of S+D where the least working index exceeds all b(d) for b provably total in T+¬D and all those computations converge.

</details>

## [§22h. Three models](../paper/the-masters-tools.md#22h-three-models)

**Effortful but readable**

> I understood that a true–false–true chain exists exactly when the sentence cannot be expressed as one halt and one nonhalt. For P≠NP the chain amounts to finding a clock above every stated bound whose first miss also exceeds every stated bound of the second kind. My first pause was “arrange the initial segments of §22e.” I needed that earlier result to see why the values computed in the first two models can be compared in the third.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. C means Con(T), S=T+¬C. σ means P=NP. d is the least proof of contradiction in T. M≼ₕN means every standard program halting in M halts in N. A=S+¬σ, B=S+σ. H_u says u halts. r(k) is the first length missed by the nested SAT clock k. Under σ the working exponents form a nonempty final segment.

</details>

## [§22i. A change of answer](../paper/the-masters-tools.md#22i-a-change-of-answer)

**Effortful but readable**

> I understood that two programs agree with three-colourability on standard inputs but allow different numbers of changes in polynomial-time membership along model chains. The first inference I could not reconstruct was “In particular (30j) holds”: I could follow the two alternations, but needed the link from those triples to the restriction on bounds for the disagreement lengths. The final paragraph gives an eventual bound with a threshold of a different kind.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. C means Con(T), S=T+¬C. σ means P=NP. d is the least proof of contradiction in T. M≼ₕN means every standard program halting in M halts in N. D_J says L(J)∈P. L_p is three-colourability. H_u says u halts. Chains with truth pattern 10 or 101 for D exist iff over S, D cannot be represented by a halt or a difference of halts, respectively. Can use initial segments. r_J(k) is the least length by which the first k+1 deciders have each erred. (30j) excludes a bound on r_J(k) provably total in T for k above a threshold b(d) provably total in T+¬D_J.

</details>

## [§22j. One transposition](../paper/the-masters-tools.md#22j-one-transposition)

**Effortful but readable**

> I understood (30k) as the criterion for making the receiver track P=NP by swapping two proofs, with (30l) needed when the receiver reads its own sentence. I first paused at “neither pair exists” because the proposition had introduced only “a pair.” The next paragraph made the two directions of disagreement clear. “For actual completeness as well” stopped me again because I had read “proved correct and complete in T” as already covering completeness.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. S=T+¬C, C=Con(T). M≼ₕN means every standard halt in M persists in N. In §16b the enumeration can change while scanning for proofs of the original θ. In (11a), each sign has a proof iff ¬C.

</details>

## [§22k. The time of the transposition](../paper/the-masters-tools.md#22k-the-time-of-the-transposition)

**Effortful but readable**

> I understood that the construction replaces P=NP by a sentence equivalent under consistency, while making the fragment’s shortest deciding proof exceed every bound it can prove total in one model of S. I first paused at “Either result can be certified in G by its trace.” I had to work out that S is asserting the existence of a G-proof from its computation trace, which may be nonstandard.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. C means Con(T), S=T+¬C. σ means P=NP. d is the least proof of contradiction in T. M≼ₕN means every standard program halting in M halts in N. §16b considers proofs of θ and ¬θ. In §22j (30k) says some fixed finite G decides σ in S's sense. One can hold the block from the first sign through its opposite, swapping end proofs to put the negative first if G proves σ and the positive first otherwise.

</details>

## [§23. The length of an accepting computation](../paper/the-masters-tools.md#23-the-length-of-an-accepting-computation)

**Effortful but readable**

> I understood the split: an error can expose a satisfiable formula the solver missed, or it can arise because acceptance happens after the tableau cutoff. The delayed machine and self-application illustrate the second case, and the final solver can recover the full deterministic tableau while missing an ordinary SAT instance. I first paused at “run the bounded proof scan,” since the packet never says what bounds that scan or how it defines the two signs.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ yields a first-positive trace at t. K on inputs of length ≥t answers one on the matching encoding a clocked nondeterministic machine just if no branch accepts that input within the clock. SAT searcher w returns a proposed assignment. v_w is one exactly on success.

</details>

## [§24. A common error on a prescribed family](../paper/the-masters-tools.md#24-a-common-error-on-a-prescribed-family)

**Clear**

> I understood (32) to say that the two programs share an error exactly when the first sign is positive and w misses a satisfiable formula. Padding lets that same formula reach the positive stage without changing what w sees. The separate diagonal errors do not establish a shared one. I followed the argument through that distinction. The closing reference to (30) is the only point I could not place from the packet.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ yields a first-positive trace at t. K on inputs of length ≥t answers one on the matching encoding a clocked nondeterministic machine just if no branch accepts that input within the clock. Prior to a sign K decides three-colourability. A negative first sign makes it reject. E₊ says the first proof is positive. v_w(φ) checks the assignment given by w, V(φ,a) checks a.

</details>

## [§25. How many graphs a refutation inspects](../paper/the-masters-tools.md#25-how-many-graphs-a-refutation-inspects)

**Clear**

> A uniform bound on distinct queries outside S lets finite tables reproduce the run against the true K bits there. The same replay forces the reported error into S, where it yields a satisfiable formula that w misses. I followed why the algorithm needs no value of q. The examples made clear why access to program code or termination on each finite table alone gives a different situation.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ yields a first-positive trace at t. K on inputs of length ≥t answers one on the matching encoding a clocked nondeterministic machine just if no branch accepts that input within the clock. S consists of padded matchings encoding machines testing literal CNFs with exponent e₀. On S use 1−v_w(φ) after t, where v_w checks the assignment returned by SAT searcher w. A K-error there gives a satisfiable formula w misses.

</details>

## [§26. The last query](../paper/the-masters-tools.md#26-the-last-query)

**Effortful but readable**

> I understood why every finite table yields an error, and why the worst query count across tables equals the search’s reporting time. The fixed missed clause makes clear how the control isolates halting time. I first lost the thread at “the first admissible bell,” whose meaning and relevance I couldn’t infer. The final sentence brought me back to the exact query count.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ yields a first-positive trace at t. K on inputs of length ≥t answers one on the matching encoding a clocked nondeterministic machine just if no branch accepts that input within the clock. S consists of padded matchings encoding machines testing literal CNFs with exponent e₀. On S use 1−v_w(φ) after t, where v_w checks the assignment returned by SAT searcher w. A K-error there gives a satisfiable formula w misses. The candidate uses a finite table of deviations from zero outside S. In §25, a uniform bound on distinct queries outside S suffices to extract a miss.

</details>

## [§27. The first missed formula](../paper/the-masters-tools.md#27-the-first-missed-formula)

**Effortful but readable**

> I understood that a computable bound on finite first SAT misses is equivalent to P ≠ NP. The delayed self-simulation forces a miss within a length where the modified solver still agrees with the original. I first lost the thread at “From a refutation π one already gets a short K-error.” Without knowing what a K-error or the candidate’s “own matching” is, I could follow the SAT example but not the comparison.

## [§28. The three inverse branches](../paper/the-masters-tools.md#28-the-three-inverse-branches)

**Effortful but readable**

> The projective cubic gives three local inverse branches over reports with distinct roots. The examples show that the starting branch determines the lifted velocity, loops can permute branches, and a lift can escape to infinity. I first lost the thread at “The penny loop exchanges the roots −1,1.” The packet gives no path for the penny loop, so I could follow the second exchange but had to take the first on trust.

## [§29. Transport of a graph error](../paper/the-masters-tools.md#29-transport-of-a-graph-error)

**Effortful but readable**

> I understood how flipping both bits transports an error, how swapping the program labels can make two apparent errors the same error, and how class tables extend the finite-query argument. The first place I lost the thread was “The two card exchanges can be realized on SAT witnesses.” The preceding paragraph mentions a penny and a dial, so I didn't know which exchanges were meant until I reached the variable swaps.

<details><summary>Background supplied to this reader</summary>

> On the family S the programs D_w⁰,D_w¹ give the same bit, off S each returns its index. Common errors are misses of SAT searcher w after a first positive proof. §25 tests a procedure against O, which uses the common rule on S and K itself outside S. In §26 the y_i are padded rejecting machines with K-bit 1.

</details>

## [§30. A harmonic payment on a common error](../paper/the-masters-tools.md#30-a-harmonic-payment-on-a-common-error)

**Effortful but readable**

> I understood that alternating errors give harmonic payments, while requiring both errors on one graph gives a logarithmically growing total with coefficient α_w. The coefficient determines the crossing ratio and encodes the first missed length up to a factor of two. I lost the thread at “A refutation provides a clock with the raw e² return on alternating errors.” I couldn't tell what was being refuted or how that supplied the clock.

<details><summary>Background supplied to this reader</summary>

> e_i indicates that program i errs. On two matchings outside S the error vectors are (1,0),(0,1). At X(φ,j) padded past t both programs err iff SAT searcher w misses satisfiable φ. b(w) is its first missed length, or ∞. By (34) a computable bound by code size on all finite b is equivalent to P≠NP.

</details>

## [§31. States before the first miss](../paper/the-masters-tools.md#31-states-before-the-first-miss)

**Effortful but readable**

> The orbit needs exactly (b+1) states to reach its first mark at (b), or one state if there is no miss. A prescribed input family then gives an analogous halting obstruction. “Consequently (T) proves” was my first pause because the packet never identifies (T). I could follow the claim about the clock family conditionally, but needed §27 to know what (pi) fixes and why the proposed count stays constant.

<details><summary>Background supplied to this reader</summary>

> a_k is one if SAT searcher w misses a satisfiable string of length k. b(w) is the first such length, or ∞. α_w=∑ a_k / 2^(k+1). A computable size bound on all finite b is equivalent to P≠NP.

</details>

## [§32. A clause boundary](../paper/the-masters-tools.md#32-a-clause-boundary)

**Effortful but readable**

> I understood the clause family as an Index test: if the solver's reported bits factor through too few summaries, a collision exposes a SAT miss. A solver can pass the whole family and still fail elsewhere. I first paused at “codes of length $m$” because I couldn't tell what was being encoded or how $m$ related to $n$. The bounds and graph consequence then depended on notation and references outside the packet.

<details><summary>Background supplied to this reader</summary>

> w is a polynomially clocked SAT search program. A miss is a satisfiable formula on which its answer fails verification.

</details>

## [§32a. Reads on either side of a cut](../paper/the-masters-tools.md#32a-reads-on-either-side-of-a-cut)

**Clear**

> The section bounds how often a parity solver can pass through one of a prescribed set of states while making few reads from one string before the cut and few from the other afterward. I briefly paused at “Fix M possible states at the cut” to ask whether these were all possible states or a chosen subset. The definition of g and the later reference to “named states” settled that.

## [§32b. One bit kept for a later parity](../paper/the-masters-tools.md#32b-one-bit-kept-for-a-later-parity)

**Effortful but readable**

> Saving the parity of the data gives the optimal probe-count distribution. The section then uses a uniquely satisfiable CNF to turn a parity error into a SAT miss, and explains the NP∩coNP condition for forcing an answer bit with succinct circuit inputs. I first slowed at “as required in (32)” because I couldn’t tell from the packet whether exhibiting a missed formula and its assignment exhausted the requirements of (32).

<details><summary>Background supplied to this reader</summary>

> The task is parity u·v over uniform n-bit inputs. At most p reads of v before the cut, M states there, at most r reads of u after it. V(n,r)=∑_{j≤r} binom(n,j), V_r=V(n,r), R=M V_p V_r. The fraction of runs within the restrictions is g. The sign (-1)^(u·v) records Hamiltonicity of the switch graph. A miss by a clocked SAT searcher yields a common error in (32).

</details>

## [§32c. When the bit is written](../paper/the-masters-tools.md#32c-when-the-bit-is-written)

**Effortful but readable**

> I followed the gap between mean shortest certificate size and optimal mean probe cost before publication. The tape-copy example shows that equivalent verification behavior can conceal different reads before output, and the final count gives the record size needed for reversible reset on the zero branch. I first stumbled at “simulate $w$ with its original step limit”: the packet has not introduced $w$, and the verification notation $v_w$ and $b(w)$ arrives without definitions.

<details><summary>Background supplied to this reader</summary>

> The task is parity u·v over uniform n-bit inputs. At most p reads of v before the cut, M states there, at most r reads of u after it. V(n,r)=∑_{j≤r} binom(n,j), V_r=V(n,r), R=M V_p V_r. The fraction of runs within the restrictions is g. The input fields are u_i,v_i, c_i=u_i∧v_i and z_i=z_{i−1}⊕c_i, starting at zero. The clauses force z_n=u·v. A probe reads one input bit.

</details>

## [§32d. The time of the first answer](../paper/the-masters-tools.md#32d-the-time-of-the-first-answer)

**Effortful but readable**

> I understood how the parity-block decision tree and the cost of reading signs give the values when Bob sees only the signal. The first place I lost the thread was the table headed “with T.” The text ends with the counts by first decisive digit, and I could see how these might let Bob infer the shorter cycle from the timing, but I could not see how the stated values account for Alice’s option to wait.

## [§32e. One reading of the clock](../paper/the-masters-tools.md#32e-one-reading-of-the-clock)

**Effortful but readable**

> I read this as showing that Bob's clock yields value 21d/4, with the matching lower bound and forced behavior of optimal Alice strategies worked out for a=7. I first paused at “Bob can require both sets of signs on two inputs and one input respectively.” I had to reconstruct that Bob makes one choice per signal time and that “both” counts the signs Alice already read for her first answer.

<details><summary>Background supplied to this reader</summary>

> Four independent d-bit parities give the bits of a fair integer X∈[0,15]. Cycle A is shorter iff X≥a, a=5 or 7. Each cycle has 2d private fair signs. Alice reads one bit or sign or waits each tick. She records the shorter cycle and product, then signals. Bob forces A or B for her second answer. Alice minimizes mean total ticks, Bob maximizes. In decreasing digit order J, the number of completed blocks, has counts 8,4,2,2 by first decisive digit 1,2,3,4. The A counts are 8,0,0,1 for a=7 and 8,0,2,1 for a=5.

</details>

## [§32f. Reading a sign first](../paper/the-masters-tools.md#32f-reading-a-sign-first)

**Effortful but readable**

> I understood the cost of prereading B signs under each information regime, and how private versus announced clock purchases change the value. I first lost the thread at “Whether J is three or four”: J is not defined in the packet, so I had to infer that it counts comparison blocks. I could follow the pairing of X=6 and X=7, but needed the preceding table to check the timing.

<details><summary>Background supplied to this reader</summary>

> Four independent d-bit parities give the bits of a fair integer X∈[0,15]. Cycle A is shorter iff X≥a, a=5 or 7. Each cycle has 2d private fair signs. Alice reads one bit or sign or waits each tick. She records the shorter cycle and product, then signals. Bob forces A or B for her second answer. Alice minimizes mean total ticks, Bob maximizes. Bob either sees the signal time T or receives just the signal. Comparison needs 15d/8 ticks in expectation. Signalling immediately in decreasing digit order gives 5d against B for a=7. With time disclosed Alice can pool the first two signal times at 4d by prereading d signs of B when the first digit suffices.

</details>

## [§32g. One answer](../paper/the-masters-tools.md#32g-one-answer)

**Clear**

> I understood why asking for just the shorter cycle's product still gives a minimum of 31d/8 probes and forces comparison before the first sign probe. Hiding the first probe's time and address adds exactly a/16. I paused at “Subtracting the cost of the simulated comparison” to line up the two cases: on E the actual procedure pays for all 4d signs and half the remaining comparison, while the simulation pays for the full remaining comparison.

<details><summary>Background supplied to this reader</summary>

> Four independent d-bit parities give the bits of a fair integer X∈[0,15]. Cycle A is shorter iff X≥a, a=5 or 7. Each cycle has 2d private fair signs. Alice reads one bit or sign or waits each tick. She records the shorter cycle and product, then signals. Bob forces A or B for her second answer. Alice minimizes mean total ticks, Bob maximizes. Before the last bit of a parity block its parity remains fair. Comparing in decreasing digit order needs 15d/8 expected ticks.

</details>

## [§32h. One fixed formula](../paper/the-masters-tools.md#32h-one-fixed-formula)

**Effortful but readable**

> I understood the section to turn an adaptive win into a single witnessed miss, then construct in polynomial time a formula that A misses and whose satisfiability records whether A has a length-m miss. I first paused at “check each completed assignment”: I wasn't sure what happens when unit propagation leaves variables unset. The padding example clarified that a trial with variables still unset produces no answer.

<details><summary>Background supplied to this reader</summary>

> v_w(D) is 1 exactly if searcher w's output satisfies D. V(x,y) verifies assignment y for formula x.

</details>

## [§32i. The first successful copy](../paper/the-masters-tools.md#32i-the-first-successful-copy)

**Effortful but readable**

> I understood the first change in a padded row to give Bob a missed formula and its satisfying assignment, with work polynomial in the returned length for a fixed solver. I first paused at “The new answer must come from $u$ on the longer string” because the packet introduces $A$ but leaves the roles of $u$ and $w$ implicit. The later clocking argument explains why Bob’s polynomial degree can depend on Alice’s solver.

<details><summary>Background supplied to this reader</summary>

> P appends a fixed tautology using z. v_A records success of A, which tries the first 2⌊log₂(N+2)⌋ variables exhaustively with unit propagation on length N and retries without final copies. D_m is missed by A and satisfiable iff a_m(A)=1, i.e. A misses a satisfiable m-bit formula. D_m is either that formula x or Q_m, the gate expansion of the miss test with 2m inputs.

</details>

## [§32j. The weight of an unfinished word](../paper/the-masters-tools.md#32j-the-weight-of-an-unfinished-word)

**Effortful but readable**

> I understood how block marginals enable a search for heavy Walsh words, and how the two degree bounds turn that search into a short list containing every history with large signed bias. I first slowed at $F_\omega(v)=\chi_d(v)B_s(t,v)$, where I needed §32a to recall what the substitute history and continuation encode. The example with resampled histories made the shared sample requirement concrete.

<details><summary>Background supplied to this reader</summary>

> The task is parity u·v over uniform n-bit inputs. At most p reads of v before the cut, M states there, at most r reads of u after it. V(n,r)=∑_{j≤r} binom(n,j), V_r=V(n,r), R=M V_p V_r. The fraction of runs within the restrictions is g. The signed parity matrix has rows indexed by u and columns by v.

</details>

## [§32k. A list from the continuation](../paper/the-masters-tools.md#32k-a-list-from-the-continuation)

**Effortful but readable**

> I understood the section to construct, from the continuations alone, a polynomial-work list containing every word whose masks are all handled correctly, and then to give the exact mark count in the one-read case. The first snag was “every row Y(u,·)”: the packet never defines Y. I inferred it was the actual signed answer as a function of the mask. The reference to §32j also leaves the block and join order implicit.

<details><summary>Background supplied to this reader</summary>

> The task is parity u·v over uniform n-bit inputs. At most p reads of v before the cut, M states there, at most r reads of u after it. V(n,r)=∑_{j≤r} binom(n,j), V_r=V(n,r), R=M V_p V_r. The fraction of runs within the restrictions is g. B_s(t,v) is the signed answer from state s on data t, mask v, zero if the r budget is exceeded. For each fixed v it has degree ≤r in t.

</details>

## [§32l. One assignment](../paper/the-masters-tools.md#32l-one-assignment)

**Effortful but readable**

> I read the section as turning the first miss into a single Walsh spike, then asking when parity answers recover an actual satisfying assignment. The gate argument made the distinction between individual and joint answers concrete. My first pause was “The second string can have length exponential in m.” I had to infer that the calls were evaluations at the interval endpoints and that the string was the padded input to the endpoint evaluation.

<details><summary>Background supplied to this reader</summary>

> v_A is a SAT success bit. h_{m,j}=v_A(P^{j−m}D_m) is nondecreasing from zero to the indicator of some miss at length m by j=2^m. Q_m is the CNF encoding this miss test with gate variables. χ_x(p)=(-1)^(x·p). A prefix has weight equal to the sum of squared Walsh coefficients over its completions.

</details>

## [§32m. The third question](../paper/the-masters-tools.md#32m-the-third-question)

**Effortful but readable**

> I understood the construction to give answers with a common satisfying witness for every pair, zero correlation with every satisfying assignment, and an explicit chance that the third answer conflicts with the first two. I first lost the thread at “all the wires of a choice of (Q_{252}).” I could follow the affine lifting once stated, but the packet does not define (Q_{252}) or explain how the verifier modification fits into it.

<details><summary>Background supplied to this reader</summary>

> Mask p asks for a sign χ_b(p)=(-1)^(b·p) from a satisfying assignment b. A common witness for several questions is a single assignment giving all the reported signs.

</details>

## [§32n. The unfinished strings](../paper/the-masters-tools.md#32n-the-unfinished-strings)

**Effortful but readable**

> I understood the section to derive the minimum number of unfinished prefixes at each depth, then show that approximating this minimum efficiently can be harder for a yes/no report than for the word itself. I paused at “a leaf at each place occupied by a one”: stating that the digit of weight 2^{-d} gives one leaf at depth d would make the construction immediate.

<details><summary>Background supplied to this reader</summary>

> §32d compares a uniform four-bit integer with a=5 or 7. A rare disagreement was calculated in §32m.

</details>

## [§32o. Addresses for the words](../paper/the-masters-tools.md#32o-addresses-for-the-words)

**Clear**

> I read this as an equivalence with P=NP. Bounding unfinished prefixes lets you decide circuit satisfiability, and P=NP lets you find balanced buckets whose interleaved ranks furnish dense addresses for the sampler. I paused at “whether any completion of a proposed prefix of the map description succeeds.” It took a moment to see that success is already a polynomial-time predicate on a complete description, so existence of a completion is another NP query.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. The first row of §32n asks for U_d≤2U_d* in the word experiment.

</details>

## [§32p. The second toss](../paper/the-masters-tools.md#32p-the-second-toss)

**Effortful but readable**

> I read this as recovering the circuit count from tight stopping guarantees, extending the reductions to small sampling error, and showing that a near-minimal mean can hide a large excess at one depth. I first paused at “there is just one unfinished string”: the strict multiplier gives at most one, and the address assignment and existence of a word supply the rest. The reference to the first row in the error argument was harder to reconstruct.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. §32n asks for U_d<2U_d* for the word or U_d≤2U_d* for the bit. §32o assigns each word its own n-bit address.

</details>

## [§32q. One address](../paper/the-masters-tools.md#32q-one-address)

**Effortful but readable**

> I understood why preserving individual coin assignments forces many more unfinished prefixes, and why the address rules make satisfiability decidable from two decoder calls. I lost the thread at “The first obligation in §22 is therefore equivalent.” The packet leaves that obligation and the roles of T and π unstated, so I could follow the polynomial-bound idea in the last paragraph but could not connect it back to the claimed equivalence.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. §32o allows arbitrary reassignment of addresses so long as the exact law holds, with U_d≤2U_d* equivalent to P=NP.

</details>

## [§32r. The blank leaves](../paper/the-masters-tools.md#32r-the-blank-leaves)

**Effortful but readable**

> I understood that excess total width counts extra blank leaves and that polynomial excess permits exact counting even with the stated sampling error. I had to pause at “addresses” to infer that these are full n-bit strings, including unused tosses after an early stop. The final example’s numerical contrast is clear, although I couldn’t connect the width formula to the earlier construction from the packet alone.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. A polynomial multiple of minimum word width suffices for P=NP. Exact counts give optimal samplers.

</details>

## [§32s. Relative error](../paper/the-masters-tools.md#32s-relative-error)

**Effortful but readable**

> I read this as an equivalence between near-minimal sampler width and deterministic relative approximation of the satisfying-assignment count. I could follow the sixth-blank argument, though “Subtract one, divide by two and take the integer part” made me pause to identify the quantity to use. Naming H(U_d−3) explicitly there would help.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. For #C=0 the frontier can be explored if polynomially bounded. With P=NP, blank leaves can be listed by asking if a prefix extends to one not yet listed.

</details>

## [§32t. The precision of the count](../paper/the-masters-tools.md#32t-the-precision-of-the-count)

**Effortful but readable**

> I understood that padding closes the precision gap between sampling and approximate counting, and that the equivalence survives polynomial slack in width and total variation. The first place I lost the thread was “the same traversal with this width limit gives P=NP.” The background describes a traversal under P=NP, so I needed a reminder of the traversal that instead decides satisfiability. The examples of precision yielding exact counts were easy to follow.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. §32s gives an estimate between #C and (1+ε)#C from U_d≤(1+ε)U_d*+1. Conversely an upper estimate for each prefix count within factor 1+ε/(2n+2) gives that sampler. In §32r blank leaves are enumerated by prefix in polynomial time under P=NP, with rounding after padding in the approximate case.

</details>

## [§32u. Counting the image](../paper/the-masters-tools.md#32u-counting-the-image)

**Effortful but readable**

> I understood the section to equate near-optimal sampling with truncated counting, and with P=NP plus exact counting on circuits with few inputs. The injective image argument was easy to follow. I first had to pause at “the bucket calculation of §32o”: the packet gives the load bound but leaves the family of maps implicit, so I had to infer what the final prefix search would range over.

<details><summary>Background supplied to this reader</summary>

> For circuit C on m inputs take n=m+2, W_C={0^n} ∪ {1yb:C(y)=1, b a bit}, K=1+2#C. Each word has mass 2^(−n), the rest is blank. A uniform polynomial-time sampler uses ≤n fair bits, U_d counts unfinished prefixes of length d. For d<n the minimum U_d* is ceil(K/2^(n−d)) for words and 1 for the bit indicating a word. By §32t a sampler with U_d≤(1+ε)U_d*+1 for the ε here is equivalent to a deterministic polynomial time estimate between #C and (1+ε)#C. Padding gives exact counts for sufficiently few accepting inputs.

</details>

## [§33. Testing a proposed state count](../paper/the-masters-tools.md#33-testing-a-proposed-state-count)

**Effortful but readable**

> I followed how delaying the halt yields either a miss of the original solver or a finite table forcing more states than proposed. I also followed why descent for the same solver would rule out the table and why variable restriction falls short. I first lost the thread at “Equation (30) supplies the stage for padding,” since the packet leaves the stage and its role in the proposed descent implicit.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ gives a first-positive trace. (25) asks first that T derive P≠NP given such π. b(w) is the first length at which SAT searcher w misses a satisfiable formula, ∞ if none. By (39) a machine marking the missed lengths on the orbit 1,10,100,… through the first miss needs b(w)+1 states for finite b and one otherwise.

</details>

## [§34. A clock on the reduced formula](../paper/the-masters-tools.md#34-a-clock-on-the-reduced-formula)

**Effortful but readable**

> I understood that timing on the core gives the same cutoff on both inputs, so every miss descends to a core and a miss below the proposed count comes from the original solver. The first expression that slowed me was “the proposed $s_\pi(d)$ as in §33.” I could follow the inequalities by treating it as a threshold, but I did not know what it counts or why that threshold matters.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ gives a first-positive trace. (25) asks first that T derive P≠NP given such π. b(w) is the first length at which SAT searcher w misses a satisfiable formula, ∞ if none. In §27 d(w,u) runs u(u) for the input length in steps, returns no assignment upon a halt and otherwise runs w.

</details>

## [§35. Random signs with a fixed return](../paper/the-masters-tools.md#35-random-signs-with-a-fixed-return)

**Clear**

> Even-parity edge signs give a satisfiable path with a fixed return, and its assignment uniquely identifies the signs. Gray order changes exactly two signs at each step. If the solver’s parity queries leave more than one sign word compatible with a transcript, its fixed output must fail on at least one of them, giving a missed length. I paused at G(2j) to align the bit indices with the path, then could follow the argument.

<details><summary>Background supplied to this reader</summary>

> w is a clocked SAT searcher. b(w) is its first missed satisfiable length. α_w is the sum of 2^(−l−1) over all such lengths l. ν₂ is the 2-adic valuation.

</details>

## [§36. The cost of choosing a trial](../paper/the-masters-tools.md#36-the-cost-of-choosing-a-trial)

**Effortful but readable**

> I understood the trial bounds and how the program can control where misses occur, and the two-copy construction shows that symmetry can coexist with ordinary 3-SAT hardness. I first lost the thread at “On every matching X(B∧path_e,j) … K=0”: the packet gives me neither K nor what makes X a matching. I could follow the solver-error examples but had to take their connection to the graph answer on trust.

<details><summary>Background supplied to this reader</summary>

> Append a path to B with x₀=x_k=0 and x_i=x_{i−1}⊕e_i. H consists of even k-bit sign words e. The satisfying path is uniquely fixed by e.

</details>

## [§37. One distribution for the short solvers](../paper/the-masters-tools.md#37-one-distribution-for-the-short-solvers)

**Effortful but readable**

> I understood the proposition to build a computable test distribution where every short solver misses more than a quarter of the slots, provided no list of the specified size covers the cores. The weighting proof was easy to follow. I first lost the thread at “By (30),” where (E_+), (sigma), and then “under separation” appear without a reminder of what they mean.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation π of F+θ gives a first-positive trace. (25) asks first that T derive P≠NP given such π. b(w) is the first length at which SAT searcher w misses a satisfiable formula, ∞ if none. Each formula reduces in polynomial time to a core Cφ with transport of witnesses in both directions. A common miss gives an error shared by both graph programs on padded copies past the positive stage. They also have opposite individual errors on two fixed off-family matchings.

</details>

## [§38. A bit forced by the clauses](../paper/the-masters-tools.md#38-a-bit-forced-by-the-clauses)

**Effortful but readable**

> I understood that predicting forced bits suffices to solve SAT, that a failed run exposes a wrong forced choice encodable in two formulas, and that positive Hamming triangle excess encodes a satisfiable input missed by a clocked searcher. I first paused at “The three excesses of §6,” since I had to reconstruct which distances were being subtracted and how this new construction related to the preceding pair. The calculation and final paragraph restored the thread.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. A refutation of F+θ gives a positive first sign. §22 asks to extract a satisfiable formula missed by any given polynomially clocked solver.

</details>

## [§38a. Newton's method on the return triangle](../paper/the-masters-tools.md#38a-newtons-method-on-the-return-triangle)

**Effortful but readable**

> I followed the angle-halving Newton iteration for the zero and the alternating cubic iteration for the minimum. Padding makes the latter converge, and a crossing detects SAT until finite resolution hides the smallest launch. My first pause was “the strip height at the pseudo-Chebyshev node”: neither the strip nor its height had been introduced. I could follow the intercept calculation algebraically, but I could not picture the vertices or see how that paragraph fit the rest.

<details><summary>Background supplied to this reader</summary>

> In §38 a CNF D on m variables yields distances 1/2 along the base, 1/4+ρ/2 on each leg where ρ is its satisfying fraction. The excess is the detour less the direct distance.

</details>

## [§39. The two runs on the same restriction](../paper/the-masters-tools.md#39-the-two-runs-on-the-same-restriction)

**Effortful but readable**

> I followed how a first failed restriction yields two satisfiable encodings missed by every bounded searcher, and why checking the sign change cannot detect two wrong answers. I first hesitated at “Taking $L=|C_0(D,x)|+1$ excludes a cover at that length,” since the packet gives no definition of cover or its length convention. The final paragraph sharpens the missing step: a canonical refutation supplies graph bits, while an exposed replay supplies correct choices.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. (45) gives C_s(D,x)=D∧(t=s)∧(z=x⊕t) with fresh t,z. In (44) one fixes variables successively by a proposed forced-bit rule. A first loss takes a satisfiable prefix to an unsatisfiable one. T is ZFC.

</details>

## [§40. The oracle in the sentence](../paper/the-masters-tools.md#40-the-oracle-in-the-sentence)

**Effortful but readable**

> The section distinguishes oracle access in the machines from oracle help finding an ordinary ZFC proof. It shows that TQBF makes ordinary SAT search easy throughout the family, while relativized P=NP holds at the empty R and fails almost surely for random R. I first paused at “In (30) even the order of enumeration is fixed,” since the packet doesn't identify that enumeration. The next sentence let me recover the point about checking a suggested stage.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. σ is P=NP for the ordinary machines.

</details>

## [§41. The fixed graph language under both oracles](../paper/the-masters-tools.md#41-the-fixed-graph-language-under-both-oracles)

**Effortful but readable**

> I understood that the fixed graph language is in oracle polynomial time exactly when the positive proof branch is absent, for the empty and almost every random oracle, even though the two rows disagree on relativized P versus NP. I followed the finite-fixing argument. I lost the thread at “An error of the required kind”: the packet did not tell me what kind of error was required or why the program had to be ordinary.

<details><summary>Background supplied to this reader</summary>

> T is ZFC. L_p is three-colourability, L_u bipartiteness. σ means P=NP. θ says L(K)∈P. K scans T-proofs for the input length in steps. A first proof of θ (E₊) switches to H outside NP, a first proof of ¬θ (E₋) to rejection. Otherwise K decides L_p. H complements a clocked machine on its own matching. A_R pairs a fixed PSPACE-complete Q with an independent random bit oracle R, A_∅ has the latter empty. In (45) each satisfiable formula has two extensions testable with SAT.

</details>

## [§42. One added edge](../paper/the-masters-tools.md#42-one-added-edge)

**Effortful but readable**

> I took the section to show that closing the checked chooser upward gives the clique predicate, and that a missed clique yields a one-edge drop where both SAT calls fail. I first lost the thread at “we have in $T$” in (49), where $\sigma$ appears without a definition in the packet. The next sentence suggests it asserts the existence of a correct polynomial-time SAT searcher, and the padding argument explains the square-order restriction.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. C_s(D,x)=D∧(t=s)∧(z=x⊕t) in (45), with fresh t,z. For the choice p_m(D,x) run W_m on both, use x from the first verified success, or zero if none. T is ZFC.

</details>

## [§43. How many edges can be added to the clique?](../paper/the-masters-tools.md#43-how-many-edges-can-be-added-to-the-clique)

**Clear**

> The degree test bounds the number of extra candidates near a bare clique, and branching on nonedges gives one clocked solver that succeeds throughout that range. Consequently, the graph after an acceptance drop must have more added edges than the stated threshold. The six-vertex example makes it easy to distinguish a drop for the capped solver from a drop for the whole solver family. Nothing stopped my reading.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. a_m on graph G accepts iff some solver gives a verified k-clique via one of the two encodings (45), which allow clique or (k−1)-colouring. For m≥m₀ every bare clique K_U is accepted. (49) concerns a drop from one to zero on adding a single edge.

</details>

## [§44. Which absent edges enter a clique test?](../paper/the-masters-tools.md#44-which-absent-edges-enter-a-clique-test)

**Effortful but readable**

> I followed the random deletion argument to the conclusion that almost every bare clique needs many absent-edge literals in every accepting trace. I first stumbled at “This uses their random restriction on a chooser,” where I could not tell what this added to the preceding calculation. The matching and interpolation paragraphs read as asides, and the jump to the arithmetic refutation was abrupt. I did not see how the trace bound advances the desired single-edge drop.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. a_m on graph G accepts iff some solver gives a verified k-clique via one of the two encodings (45), which allow clique or (k−1)-colouring. For m≥m₀ every bare clique K_U is accepted. (49) concerns a drop from one to zero on adding a single edge.

</details>

## [§45. The last Ramsey layer](../paper/the-masters-tools.md#45-the-last-ramsey-layer)

**Effortful but readable**

> I followed the construction of a missed graph with an r-edge family whose deletions have the same successful solvers at each size, so every insertion order ends by defeating all the remaining solvers. I first lost the thread at “In T, separation is equivalent to the existence of (51) on a square board.” The packet leaves T, separation, and the square-board condition undefined, so I could follow the local construction but couldn’t place the equivalence.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. a_m on graph G accepts iff some solver gives a verified k-clique via one of the two encodings (45), which allow clique or (k−1)-colouring. For m≥m₀ every bare clique K_U is accepted. (49) concerns a drop from one to zero on adding a single edge. For m≥m₀ a solver also succeeds if at most k+⌊log₂ n⌋ vertices have degree ≥k−1 and the graph contains a k-clique.

</details>

## [§46. A clique test after a vertex deletion](../paper/the-masters-tools.md#46-a-clique-test-after-a-vertex-deletion)

**Effortful but readable**

> I understood the deletion procedure to find either an exact k-clique or an induced subgraph whose theta test certifies a gap between clique and chromatic numbers. The first place I had to pause was “For the second outcome B_J in §42”, since B_J and its two matchings are missing from the setup. The final paragraph conveys why coarse precision can leave a duplicate, though I couldn’t picture the pentagon construction from the forward reference.

<details><summary>Background supplied to this reader</summary>

> W_m comprises all polynomially clocked SAT searchers of code length ≤m. a_m on graph G accepts iff some solver gives a verified k-clique via one of the two encodings (45), which allow clique or (k−1)-colouring. For m≥m₀ every bare clique K_U is accepted. (49) concerns a drop from one to zero on adding a single edge. On the positive branch K on a padded matching for a formula is one iff it is unsatisfiable.

</details>

## [§47. Orders fixed before the graph](../paper/the-masters-tools.md#47-orders-fixed-before-the-graph)

**Effortful but readable**

> I understood that exponentially many orders can be needed if they are fixed in advance, that one edge insertion can destroy the last success, and that pair-deletion counts recover the clique in this construction. The first step I had to supply was why a graph colourable with k−1 colours makes the test refuse. I could follow the final neighbourhood question, though the reference to (52) left me unsure which deletion tests it proposes using.

<details><summary>Background supplied to this reader</summary>

> b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative. λ is additive on joins and takes the maximum on disjoint unions. λ(C₅)=√5.

</details>

## [§47a. Two possible triangles](../paper/the-masters-tools.md#47a-two-possible-triangles)

**Effortful but readable**

> I understood how the pentagons mask the choice of triangle, how discarding a label can erase the distinction, and why edge lists and deletion tests give different optimal error rates. I first paused at “the least possible number of edge positions for this exchange.” I had to infer that “this exchange” means reversing which of the two specified deletions preserves a triangle.

<details><summary>Background supplied to this reader</summary>

> b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative. This test accepts a triangle or a pentagon and rejects bipartite graphs for k=3.

</details>

## [§48. How many deletions give the same answer?](../paper/the-masters-tools.md#48-how-many-deletions-give-the-same-answer)

**Effortful but readable**

> The construction hides a unique clique from a deletion-test-only procedure: every early answer is positive, so its first discards are blind and success is exponentially unlikely under random labelling. I first paused at “Within each part one connected component is $K_{42}$.” I had to infer that we switch from the complement back to the original graph within the recovered part. The probability argument was easy to follow.

<details><summary>Background supplied to this reader</summary>

> b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative. λ is additive on joins and takes the maximum on disjoint unions. λ(C₅)=√5. Duplicating vertices as independent twins preserves λ.

</details>

## [§48a. The first discarded label](../paper/the-masters-tools.md#48a-the-first-discarded-label)

**Effortful but readable**

> I understood the construction to hide the distinguishing edge from every preliminary test and erase it if the first discard is x, yielding the randomized minimax error 1/(2n). I had to pause at “The searcher starting with y” to distinguish the searcher being evaluated from the examiner making the discard. The next paragraph made their roles clear.

<details><summary>Background supplied to this reader</summary>

> b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative. By (54) the §48 join of 20h pentagons with 14h twins per type still suffices for a positive answer after deleting at most n/126 vertices.

</details>

## [§49. Exchanges in a terminal set](../paper/the-masters-tools.md#49-exchanges-in-a-terminal-set)

**Effortful but readable**

> I understood the section to show that threshold queries are exact, that terminal deletions can miss the cutoff by order n⁻¹ᐟ², and that random sampling followed by exchanges marks each pentagon vertex with probability above 3/8 for large h. I first lost the thread at “Include each label independently in R,” where I had to read ahead to see why the section had switched from measuring terminal deficits to marking vertices.

<details><summary>Background supplied to this reader</summary>

> For k=42h and n=k² join h parts, each K₄₂ disjoint from the join of 20 pentagons with 14h twins per vertex. Add isolates. U unites the cliques. b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative.

</details>

## [§50. Recovering the clique from the exchanges](../paper/the-masters-tools.md#50-recovering-the-clique-from-the-exchanges)

**Clear**

> The local exchange argument bounds how often clique vertices are marked. Their marking rate is separated from the pentagon vertices’ rate, so repeated trials recover the clique with verification. The last paragraph explains why a schedule that works for every labelling exists and leaves its efficient deterministic construction open. I paused briefly to connect transitivity to averaging over the marked clique vertices, but nothing stopped me.

<details><summary>Background supplied to this reader</summary>

> For k=42h and n=k² join h parts, each K₄₂ disjoint from the join of 20 pentagons with 14h twins per vertex. Add isolates. U unites the cliques. b_k tests λ=ϑ(complement) above k−7/8 using absolute error ≤1/[1024(|V|+1)]. Delete if the test stays positive, restarting in priority order. At a terminal set J all single deletions test negative. λ takes max within a part and adds across joins, with at most √5 per pentagon. A trial samples R at rate p=1/1024. If positive it reduces R to J in random priority order and marks J plus every vertex able to replace one vertex of J with positive test (56). A pentagon vertex is marked with probability >3/8 for large h.

</details>
