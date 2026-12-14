# the master's tools?

[Manuscript](paper/the-masters-tools.md) · [Exact calculations](experiments/turnpike.py) · [Lean proofs](formal/Communication.lean)

The calculation enumerates the normalized realizations of Bloom's ruler and all distance profiles through diameter eleven. It evaluates the atom addresses and triangular gates and follows every initial setting to a repeated description on every labelled graph of four vertices. It compares the complete distance lists for all products of up to three rulers. On all 256 swap schedules through depth eight it checks (12) by direct tape subtraction and recovers the schedule from the payload digits and first zero runs of §10. For (15) it checks every payload address, the first quarter-density prefix and both joins at the far end of the exchange for halt depths one through eight.

For §6a it checks both orders of the strokes in the slotted drive. It enumerates all 5,021 reachable denominator pairs through sum 128, checks that each nonempty stroke record of sums has two histories, and distinguishes each pair by its sum and the next sum after a left stroke.

For §§12–14 it enumerates the loopless permutation digraphs through order four and the fixed ruler descriptions at two inputs in (20). It checks all partial terminal assignments through four inputs and the multiplicity of every rook monomial in the shifted permanent through the four-by-four board.

For §12a it enumerates the arc placements and complete cycle covers of the eight- and nine-vertex pairs. It compares the two polynomials after each indicated deletion and computes the coefficients 24 and 25 directly from the placements. The function `check_oriented_covers` gives the adjacency lists for the twelve-vertex pair without directed 2-cycles, checks the four bipartite components and enumerates all sixteen covers on each side.

For §§12b–12c it counts pairs of cycle packings with a common deletion and checks all 256 matching-sign patterns on the twelve-vertex graphs. On the 24-vertex layered graph it builds the 24 possible matchings on each side of the cut and checks all 576 completions.

For §12d it follows the cycles of all 4096 switch settings on that graph, records probe multiplicities and checks every single flip of each Hamiltonian setting. It builds the four-layer parity blocks through five input pairs and compares the full cycle lengths with the parity.

For §§12e–12g the [port calculation](experiments/port_tables.py) counts placements row by row. It compares serial and closed products with direct counts after each deletion, including examples with coincident ports and with a return arc. For the triangle and square in opposite orders it checks equality of the complete triangle decks and the squared difference 64 between the two closures. It verifies the five-vertex example where only the deck distinguishes the two orientations and the four cubic coefficients used in the single-host proof.

For §§12h–12j the [mirrored-graph calculation](experiments/undisturbed.py) verifies that the fourteen-vertex pieces have opposite spanning-path answers and identical port tables after each named deletion. For the thirteen-vertex closed pair it computes the raw permanents by a subset recurrence over permutations, at integer weights large enough to recover every coefficient. It compares all corresponding single-vertex deletions, the polynomial difference after the two mirror deletions, and the intersection of the two complete double-deletion decks. It enumerates the cycle covers through six successive three-vertex extensions.

For §§12i.1, 12i.3 and 12i.4 the same calculation joins corresponding vertices of two directed triangles by bidirected paths of lengths $(1,1,1)$, $(1,2,3)$, $(2,2,2)$, $(2,3,3)$ and $(3,3,3)$. It compares the coefficients after every named deletion of at most two vertices, through the first degree $d+2$ at which the two orientations can differ. At that degree it checks each entry of $XPB$ across the two triangles. The chord argument in §12i.2 is on paper. On the ten-vertex square it checks all 56 full polynomials, the explicit isomorphism, the two vertices with four single edges and both Hamilton cycle counts. On four directed triangles with one common vertex between the first two, the counts through degree three on the named double deletions separate all eight orientation classes up to global reversal.

Rerunning [Fable's single-cycle search](references/calculations/twelve/degree-two/cyc.c) on the class files gave 25, 53, 169, 475 and 1,676 reversals preserving all the named polynomials through two deletions at orders eight through twelve. With the preliminary test disabled, four reversals at order nine preserved the whole polynomial and changed Hamiltonicity. For the weaker hypothesis of §12i.1, compare only the coefficient vectors returned by the function *rook* on the named pairs of deleted vertices. The respective counts are 25, 54, 179, 577 and 2,618. In every case the result is isomorphic to the original digraph or to its converse. [Fable's report](references/calculations/twelve/degree-two/fable-degree-two.md) · [Direct permutation check](references/calculations/twelve/degree-two/check_cycle.py)

For §§12i.5–12i.6 we reproduced all ten of [Fable's search logs](references/calculations/twelve/fam/fam_output.txt) for orders 10–17 and the five isomorphism-class counts for orders 8–12. The [generator](references/calculations/twelve/fam/fam.c) tabulates arc placements and chosen diagonal entries. An entry contributing to the coefficient of $t^j$ in the permanent must be multiplied by $j!$ for the completions in the all-ones matrix. The factor is common to both graphs at that entry.

The [independent calculation](experiments/exceptional_vertices.py) places arcs row by row on all seven published pairs nearest to agreement and counts their Hamilton cycles. Given the generator's `PRINT=1` records, it also enumerates every cycle cover on both sides of every full match. At orders 14–16 there were 1,472 matching constructions and 17,152 covers counted with multiplicity. Every cover contained a directed two-cycle. For §§12i.7–12i.9 it checks all named double deletions on five pairs with three exceptional vertices. The shorter path lengths are 1, 2 and 3. The four-card sum is 4 when the other paths are two edges longer and 6 in the two trials where they are one edge longer.

For §§12i.10–12i.14 the [calculation on incidence cycles](experiments/square_twins.py) compares the first unequal gap multiplicity with direct row placements on all 211 cards of the twenty-vertex pair with at most two deletions. For the undeleted pair it checks that the first unequal degree is eight and the difference there is $-1$. It checks opposite Hamiltonicity and the first unequal degree at five shortest distances and six equal long-path lengths, through length twelve. At lengths three, four and five a separate row count checks every diagonal coefficient at the first unequal arc degree on the cards $\{2,10\}$ and $\{0,2,4\}$. At a shared vertex it tries all $6^4$ assignments to the four possible edges between neighbours of different kinds, including absence and both directions. On the six-vertex square it compares the full polynomials on all 22 named sets of size at most two and the two-arc counts on the three-vertex deletion.

At shortest distance one, rerunning [Fable's family generator](references/calculations/twelve/the-pair/square_twin_search.py) with the cyclic-gap comparison reproduced the counts through order twenty. Of 751,641 constructions at order twenty, 5,556 had opposite Hamiltonicity and 16 agreed through degree four on every named pair. Canonical labelling with reversed, retained and bidirected arcs distinguished by colour gave a single unordered pair. The minimum within this family uses Fable's generation of the candidates. The [standalone verifier](references/calculations/twelve/the-pair/verify_square_twin_pair.py) also accepts `--literal` to enumerate the small placements of the twenty-vertex example directly.

For §12i.15 the same script checks all 105 pairings at both extreme subdivisions, allowing parallel arcs at length one for the upper bound on Hamiltonicity. For each of the 48 pairings with opposite answers it checks the four named cards at all 16 parity representatives and their four separate increments by two. The proof that these five evaluations per representative suffice is in the paper. This is an independent calculation following Fable's *What the family looks like*.

For §§12i.16–12i.17 it verifies all nine rows of the two tables, including the Hamiltonicity of each graph, and compares the single bit computed from the integer totals with the four parities. It counts collisions for every partition of three or four reports into two classes and evaluates both private strategies over the real algebraic numbers.

For §§17–19 it verifies the eighteen-vertex colouring and the four greedy failures. It enumerates every perfect matching of the Fisher graphs of the tetrahedron, the complete bipartite graph of order six and the Petersen graph, checking (27) and constructing a colouring for each even complement. The first ternary cover of the tetrahedron is connected, has 108 vertices and girth nine, and inherits a proper three-edge-colouring.

For §22w the calculation assigns each of the eight subsets of three halting tests one of three states (absent, false, true). On all 6,561 assignments it enumerates the alternating chains starting true and recovers every realized truth value by the parity of the initial halts. For §22x it checks the missing unit vector against every binary $t$ by $(t+1)$ table for $1\le t\le4$. These checks cover the finite choices. The diagonal construction and the proof that $m+1$ proposals are sometimes necessary are in the manuscript.

For (31) the calculation tests the one- and two-step computation formulas for all 64 three-state transition tables with an absorbing accepting state. For (33) it checks which error is returned and how many graphs are queried on every table supported on the first eight inputs.

For §§28–30 it differentiates the polynomial map, checks the three velocities in the fibre and substitutes both card exchanges as rational functions. It tests all six variable renamings of the three-witness formula, the first eight harmonic crossings and their positive overshoot records, and the dyadic round counts for all 256 patterns on the first eight lengths.

For (39) it enumerates every marked unary machine through four states and checks the distinguishing continuations. For (40) it enumerates the satisfying assignments through four unit clauses and counts the misses detectable in the distinguished bit when the solver retains the last two units.

For §§31d.1–31d.2 it counts every ticket for displays bounded by $t\le32$, checking the common error at every payment. On all 1,024 ten-round schedules it enumerates the coin strings, counts departures at each round and checks the strict thresholds for zero through four additional advances. The equivalences over models are proofs on paper. The existence of the second program for SAT remains open.

For §31d.12 it tries every permutation of the labelled states for $1\le h\le2m$, $h+2m\le9$, retaining the 19,614 permutations that always change the visible mark. For each pair of sizes the greatest number of visits away from home is $2m-h+1$. It also constructs the extremal cycle for every $m$ through 64 and every admissible $h$.

For §§32a–32c it checks exact and capped interleaved computations on all nine-pair inputs and enumerates the models of the parity CNFs through three pairs. It optimizes one subsequent probe for each of the 65,536 one-bit summaries of four data bits and checks the attained distribution for eight data bits at every probe allowance. From the full truth tables through four pairs it finds every shortest certificate and the optimal adaptive cost of publishing the parity.

For §§32d–32f the [clock calculation](experiments/signal_game.py) enumerates the spanning cycles before and after each extension of the odd cycles through order thirteen. At each undecided binary prefix the two conditional probabilities average to their parent. For $a=7$ the stopped mean is $9/16$, with conditional means $2/3$ at $4d$ and $1/4$ later. For block sizes one and two the calculation minimizes over adaptive probes of the raw length bits and all useful signal times against Bob's stated strategies. Against Alice's strategies it tries both fixed choices and every map from signal times to extensions, with seventeen prices for the clock reading. It repeats the two optimizations on seven vertices for the first sign of $B$.

For §32g the same calculation minimizes the expected cost of returning the product alone. It allows sign and length probes in any order and stops on equal products. At both thresholds through $d=4$ it checks the minimum and the cost of starting with either sign at every undecided state of the length readings.

For §§32h–32i the calculation checks unit propagation on a circuit of three gates with every prefix of settings containing both input bits. On the eight disjunctions it tries every allowed setting through seven copies of the fixed tautology. All 6,561 assignments obtained at 270 bits satisfy the 252-bit predecessor. It checks both lists of calls for all 128 patterns of earlier successes by the original solver.

For §§32j–32k the [Walsh calculation](experiments/walsh_questions.py) checks the squared correlation bound for all nine-bit histories of §32a and the two expressions for the weight of every block word in the six-bit example. It checks every one-read answer through eight bits. At six and seven bits it recovers a full coset from the continuation by rational elimination on the prescribed masks.

For §§32l–32m it checks all sixteen binary gates, every Walsh coefficient on three through eight pairs, and all 4,096 ordered pairs of questions on the three disjunctions. The calculation counts triples with no common witness there and checks the probability formula on the projected masks through ten pairs.

For §§32n–32q the [sampling calculation](experiments/unfinished_strings.py) tries all placements of the prescribed words through four tosses, and checks the address conditions on 2,822 bucket layouts from projections onto consecutive bits. It tests every selector threshold through three input bits, including perturbations of up to six addresses after padding. It compares the mean and the unfinished counts through $h=16$ and checks the fixed order on equality through $h=8$.

For §§32r–32u the same calculation counts blank leaves directly and applies the estimate at the first depth with six blanks. On six tosses it changes one address at a time in placements of thirteen words. The 6,103 cases satisfying the width bound include a word returned early, exhaustion of all lists and stops both before and at the last depth. It checks the rounded child intervals through eleven tosses at three precisions. For the injection in §32u it tests all 64 linear maps from three bits to two and the count truncated at two on all 256 subsets.

For §§34–36 it strips signed paths from ordinary clause lists, restores their witnesses and checks both the Gray traversal and the sizes of the affine sets left by adaptive sign queries through six edges. It checks the distinct bounds for observing and naming a miss on every half-table of the eight four-edge returns and the two-copy construction on all 255 nonempty sets of signed three-variable clauses.

For §36 it replays all 512 nine-bet words from the Labouchere list $1,2,3,4,5$. It checks the 31 first completions on bet nine and the 83 paths with four wins and two entries left that finish with a win on bet ten. It verifies the invariant, the two capital requirements on p. 272 of [Rabung and Hyland](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=10) and the least capital for each of the 252 orders with five wins and five losses. Only $WLLLLLWWWW$ requires 60 units.

For §36a it computes the required capital backwards for each of the 126 continuations after each first result. The unique most expensive continuations require 51 units after a loss and 66 after a win. The [stopping argument](notes/one-reading.md#can-the-same-record-be-beaten-again) uses a conditional model construction and has no Lean verification. Existence of the indicated model for the fixed SAT search remains open.

For §37 it constructs a covering list or a list of trials on each of the 512 three-by-three error tables and on eight solvers returning fixed path assignments. It checks each block of eight for the maximum-weight rule and the alternating counterexample for the strict-majority rule.

For (44)–(46) it checks the two CNFs on all 256 three-variable relations, locates the forced choice on every failed restriction path from a satisfiable root, and checks the occurrence-count example. On each relation it also checks all three Hamming distance excesses of §38 and the assignments witnessing the designated one. It enumerates all 1,024 deterministic one-row finders and 128 one-bit finders on the 256 tables with four rows of two bits. Their minimum miss counts are 63 and 79 respectively.

For §38a it checks both Newton steps on rational triangles and enumerates the models of every one-clause deletion of the padded implication chains through eight original variables.

For §§38b–38c it checks irreducibility and degree for both radical lists through $n=9$. Eliminating $R_4$ gives an irreducible polynomial of degree 128 for $R_4+R_5$. Rational comparisons place the first rounding to 3 on the quarter grid at $R_7$. Factoring $n^2-n-1$ for $3\le n\le N$ at $N=5,100,1000$ gives $2,57,620$ selected rows and sums of $n-2$ equal to $5,3317,345779$. The independence of the successive square roots and the asymptotic count are proved in the manuscript.

For §38d it checks the interpolation bound at every possible choice of positive counts for two, four and eight assignments. For each degree from one up to one less than the number of assignments it checks that a polynomial attains the strongest bound on the grid, and compares this error with the interval optimum.

For §§42–44 it checks both signed CNFs on every four-vertex graph, ordered triangle candidate and two-colouring. It checks all 524,288 sound tables accepting the bare triangles and all 64 deletion masks on the bare-triangle circuit. It checks the capped clique search and its excess-edge bound on every six-vertex graph for each clique size from three to six.

For §§45–47 it checks all 32,768 two-colour pair tables on six optional edges, all 40,320 priority orders before and after closing the pentagon, and every two-vertex deletion on the joined graphs at clique sizes 3, 6, 9 and 12. The last two checks evaluate the theta cutoff from the exact values on induced subgraphs of these examples.

For §47a it compares all 512 deletion sets on the nine-vertex pair and all 16,384 on the pair with two pentagons. It checks which first deletions conceal the winning searcher from every later test, which leave identical labelled graphs, and which clause disappears from each nine-vertex clique formula in §48a.

For §46 it checks the two allowed perturbations on the 67-vertex set and the deletion of a twin. For §48 the numerical check is $19\sqrt5>42$. The same routine tests (56) of §49a on the one-part example of §50, checking every deletion and replacement type at its 80-vertex terminal set. The exchanges mark 95 of the 100 pentagon types and leave all 42 clique vertices unmarked. For the first fifteen Pell sizes it checks the norm equation, terminal score and both single-vertex deletion costs in §49. The probability and query bounds for arbitrary size are proved in §§48–50.

For §49a the calculation compares the least odd numerator above each of the first million positive multiples of $8\sqrt5$ by squaring integers. The only improvements over the initial gap of one occur at 9, 2,898 and 933,147. It checks the first fifteen sizes for the construction, its capacity, the cutoff comparisons and the Chebyshev recurrence. The proof that no smaller size attains each new record is in the manuscript.

## Reproducing the calculations

Run `make check` from the repository root for the finite checks above. The Makefile finds SageMath on the path or in its macOS application. Run `make calculations` for the exact section numbers, source lines and function names. A row with several numbers runs once in the full suite. Any one of those numbers selects it. A section with no entry gives an error.

### Changing one path length

Run `make check SECTION=12i.15` to check all 105 pairings. To try one of them, use the [same function](experiments/square_twins.py#L227) from the repository root with Sage on the path.

~~~sh
sage -python - <<'PYTHON'
from experiments.square_twins import odd_sum_difference

pairs = ((8, 10), (9, 13), (11, 14), (12, 15))
for last in (3, 5, 2):
    print(last, odd_sum_difference(pairs, (2, 1, 2, last)))
PYTHON
~~~

The entries are the four coordinates of $O(D)-O(E)$ in printed order. Changing the last length from three to five leaves $(0,0,2,0)$ unchanged. Changing it to two gives $(0,0,2,2)$. The proof in §12i.15 explains why, **with the parities fixed**, a base value and four increments suffice for every length.

### Separate graph censuses

The full censuses below are separate computations.

The [independent census for §12a](experiments/cover_census.cpp) takes connected undirected supports from nauty's `geng`. It assigns arcs on each edge subject to the two degree constraints and identifies isomorphic orientations with nauty. Every connected balanced digraph is strongly connected. For each resulting graph it records the arc and open-path counts of §12a and tests for a Hamilton cycle from vertex zero. Within each polynomial class containing both answers it compares the sorted lists of full single-vertex deletion polynomials.

| Order | Digraphs up to isomorphism | Distinct polynomials | Polynomials with both answers | Also sharing one deletion polynomial | Also sharing the deletion multiset |
|---:|---:|---:|---:|---:|---:|
| 8 | 616 | 418 | 2 | 0 | 0 |
| 9 | 4,988 | 2,921 | 3 | 1 | 0 |
| 10 | 46,883 | 25,188 | 14 | 5 | 0 |
| 11 | 493,406 | 254,198 | 46 | 41 | 0 |
| 12 | 5,712,809 | 2,889,421 | 289 | 211 | 0 |

For the order-twelve run one may give `geng` an edge range `e:e` for each support size $e$ from 12 through 24 and add the rows. The coefficient of $s^{n-2}$ in $R_A(s,0)$ counts directed 2-cycles and equals $2n-e$. Thus a polynomial class cannot straddle two support sizes. The unlabelled graph totals are also tabulated in [OEIS A307155](https://oeis.org/A307155). Fable's second search generates pairs of cycle covers. Its cheap coefficient key and final hashes group records, but it also uses a hash to discard repeated canonical graphs. The support census compares canonical rows and coefficient arrays in full. [Fable's report](references/calculations/twelve/Fable-answer.md) · [Search program](references/calculations/twelve/enum3.c)

Append `converses` after `simple` to classify all polynomial and deletion-deck values. For each polynomial the program identifies graphs up to global reversal, computes the exact decks when several classes remain, then tests the partial reversals within each equal-deck class. At orders 8 through 11 there are respectively 424, 2,946, 25,379 and 255,021 joint values. At ten and eleven, respectively one and five joint values are shared after global reversal. Each is connected by partial reversals.

Consider two connected pieces whose vertices have two arcs in and two out except for a missing incoming arc at the entrance and a missing outgoing arc at the exit. Remove one arc $x\to y$ from a bidirected triangle and attach $x$ to the entrance and the exit to $y$. The triangle has a spanning path from $y$ to $x$. The joined graph is Hamiltonian precisely when the piece has a spanning path between its ports. The order-twelve census therefore excludes equal triangle reports across opposite answers for all such pieces through nine vertices.

Fable's revised generator compares canonical adjacency rows in full. Repeating the generation gave byte-identical class files at orders eight through eleven. At ten and eleven, cutting every arc of the 46,883 and 493,406 simple parents gives 937,660 and 10,854,932 marked arcs, counting isomorphic pieces with multiplicity. The direct triangle run compared full reports for 3,656 and 52,280 cuts surviving the preliminary test. No report occurred with both path answers. The supplied permutation check agreed on six closures of orders eight and nine. Direct row placements agreed coefficient by coefficient on eight further closures of orders thirteen and fourteen and on all their cards. [Report](references/calculations/twelve/second-cut/Fable-enum-x.md) · [Exact generator](references/calculations/twelve/second-cut/enum3x.c) · [Triangle calculation](references/calculations/twelve/second-cut/gadhost.c) · [Permutation check](references/calculations/twelve/second-cut/check_host.py)

This enumeration covers exactly the connected pieces with distinct ports and no arc from exit to entrance. For an omitted example with entrance 0 and exit 1, take the rows $23,0,13,12$. The piece contains $1\to0$ and has the spanning path $0,2,3,1$. The separate open-piece program has a labelling error. It folds the two port cards into a running hash in vertex-number order. Cutting $0\to1$ and $1\to0$ from the same bidirected triangle gives isomorphic ported pieces and different final hashes. Folding the entrance card first and the exit card second gives 6,521 and 96,771 distinct final keys among the respective mixed preliminary groups. Neither run found a mixed final key. The direct triangle calculation sorts the entire closed deck. Its grouping keys are functions of the report, so a hash collision could only introduce a match. The converse from universal agreement of reports to equality of the open tables is proved in §§12e–12g. [Open-piece program](references/calculations/twelve/second-cut/gad.c)

From the repo root, run these commands in a shell opened with `sage -sh`.

~~~sh
cover_dir=$(mktemp -d)
c++ -O3 -std=c++20 -I"$SAGE_LOCAL/include" experiments/cover_census.cpp \
    "$SAGE_LOCAL/lib/libnauty.a" -o "$cover_dir/census"
for n in 3 4 5 6 7 8 9 10 11; do
    geng -q -c -d2 -D4 "$n" | "$cover_dir/census" "$n" simple
done
for edges in $(seq 12 24); do
    geng -q -c -d2 -D4 12 "${edges}:${edges}" | "$cover_dir/census" 12 simple
done
~~~

For the variant forbidding directed 2-cycles use four-regular supports (`-d4 -D4`) and mode `oriented`. Through order eleven there are no mixed classes. At order twelve, 569,750 digraphs give 290,566 polynomials, four of which have both answers. The deletion multisets distinguish the opposite graphs in all four classes. With parallel arcs allowed use `-d1 -D4` and mode `parallel`. The permanent uses the arc multiplicities. There are no mixed classes through order seven, and the simple eight-vertex pair remains available. Fable's original enumeration sums over permutations and uses NumPy and pynauty. [Original program](references/calculations/theta/hamilton_permanent_check.py)

## Proofs checked by Lean

The Lean file checks the restoring lap against the twelve-mark dial executor, the two tick positions for the reordered triangle, the lamp readings, and the finite-record criterion in (8). It checks uniform agreement in §8, the binary gaps in §9, and the layer counts and first-passage arithmetic in §10. In §11 it checks the explicit map in the first line of (16) and the obstruction from unbounded accepted outputs after a negative switch. It also checks the three-triangle relation and the extension criterion for arbitrary terminal pins in §13, and the branch criterion for the reverse compiler and the one-step test on edgeless graphs in §15. For (25) it derives the earlier-proof criterion from the three branch properties and proves its invariance under a strictly increasing change of clock. For §16a the Lean proof in the Lindenbaum algebra derives formalized Löb and the implication that a withheld proof forces the restart, assuming the derivability conditions, diagonal lemma and stated branch implications. For §12i.16 it checks that separating every pair by a later question forces the mark to be injective. The constructions of the enumerators and the arguments about ZFC, normality, polytopes and complexity classes are given in the manuscript.

For §6a the Brocot namespace proves that a pair of positive coprime denominators has a unique history. The sum followed by a left stroke distinguishes all pairs of equal sum. Two histories have the same complete series of sums exactly when they coincide or interchange the strokes throughout. The totient count follows on paper.

For §9a, `Disagreement.first_appearance` checks the first occurrence of each label when the counts through depth $d$ are at most $d$. For arbitrary nondecreasing counts, `Disagreement.recurs_iff` proves that a label occurs arbitrarily late exactly when one count is unbounded and the other always lies below that label. The conversion to a real uses the published interval construction on paper.

For §§16c–16e, `ProofOrder.identification` checks the unique orientation criterion for two Boolean readings when both signs occur. In the Lindenbaum algebra, `replay` and `paired_release` check the proof conversion and restart from certification of the first event and the two conditional orders. `agreement_first` uses formalized Löb to show that a winning proof whose arrival makes its conclusion imply consistency forces a contradiction proof. `calibration_precedence` checks the order table and strict precedence, assuming the old columns are distinct and undecided, the proof constraints and the effect of a certified first event. It groups $G,N$ together by (25c). The program specialization, the graph calculation, the use of completeness and the application to ZFC remain proofs on paper.

For §20, Lean checks the two reductions per identity wrapper and the order of the marked pops for every finite word after substitution. For §21 it checks the equivalence between the three allowable replies and a graph witness on the positive-first branch.

For §§22a–22b the `ProofComparison` namespace derives (30a) and (30b) from the finite certification rules, including the case of a proof in the extension shorter than the first miss. Given the padding construction, it checks (30c) even on common theorems. The diagonal formula, arithmetization of the rules and construction of the padded solver are in the manuscript.

For §22c the same namespace derives the absence of negative proofs in the selected consistent theory and the strict inequality between the first miss and any positive proof there. Given the finite certification and inclusion rules, `Race.signed_records` checks the five equivalences in (30d).

For §22d, `ProofOrder.sign_interval` checks (30e) in the Lindenbaum algebra using formalized Löb, the first-sign implications, the inclusion and reflection of each fixed fragment and the certification of the two bounds in a common fragment. The two proof assertions are indexed by the fragment for a given sentence. This avoids assuming that a fragment proves all equivalences proved in ZFC. `ProofOrder.silent_branch` checks the condition for two modified sentences to agree.

For §22g, `Halting.earlier_criterion` checks the certificate for an index below the least proof attaining the least axiom index. `changed_graphs` checks the lower bound on the first working decider from the individual diagonal disagreements. For §22h, `difference_criterion` gives the two increasing tests on realized records and `guarded_search` checks termination and the miss after the first halt, given (30i) for separation.

For §22i, `one_column` and `two_columns` give the eventual values of the two bounded simulations. `no_first` derives the contradiction given invariance under finite changes. `no_return` checks the restriction on the first table along a chain. `eventual_bound` uses the padded disagreements on the hard language to bound the missed lengths after the final change.

For §22j, `ProofOrder.transposed_block` checks the first sign and preservation of the list up to permutation. `release_criterion` derives the transfer and the condition for releasing the held proofs from (30k), reflection and the two branch descriptions.

For §22k, `Halting.finite_timeouts` checks the simultaneous timeout for each finite list, given correctness of completed simulations, closure under bounded simulation and exclusion of a single uniformly correct test. The model constructions, compactness arguments, elementary extensions, arithmetization and implementation of the proof enumerations in §§22e–22k are in the manuscript.

The arguments in §§22l–22x, including the extraction criterion, the comparison of the first proof with the first passing clock, the chains of arithmetic end-extensions and the two derivability criteria, have no Lean verification. Both the implication from (30s) to (30u) and the elimination of the reply in (30z) remain open for the fixed SAT search.

For §§23–25, Lean checks the two kinds of computation error, the common-error equivalence (32) given the compiler and padding properties, and the finite-table argument given a finite set covering the queries outside the prescribed family. The exhaustive search bound, the count (32a) and the coding of $\Pi^0_2$ sentences in §24a are proved in the manuscript. For (34) Lean checks the transfer of a bounded miss from the delayed program to the original solver. The computability equivalence and the construction of the delay are proved in §27.

For §§29–30, Lean checks the finite-class extension of the table argument, the parity and integer counts in (36), and the first paying round for any least missed length. Section 30 gives the convergence proof for the ratio in (38).

For (39) Lean checks that the states up to the first mark are distinct and that the capped counter attains this length. For §§32–33 it checks the wrong bit from a collision and the two possible returns when testing a proposed state count on a delayed solver. Given descent, it derives the strict bound on the first miss. Section 33 constructs the delayed solver from the proposed count.

For §§31d.1–31d.2 the LastPayment namespace counts surviving tickets for every finite cap, payment and pool size satisfying the stated inequalities. It proves the common error, the single winner and the sum of the two final counts. Splitting a toss string after the observed payments gives a bijection from the survivors to arbitrary remaining suffixes. Counting these proves the strict threshold for every finite allowance and the equality case at one remaining payment. The program and model arguments remain on paper.

For §§31d.3–31d.6 the Receipt namespace starts with the rank of each proposed formula. It checks the existence of one representative on any finite list, the equivalence with admitting no receipt, the loss of the successful challenge itself, the test for a final record and the $k+1$ calls along one play. For §31d.11 it proves that a repeated complete handover freezes a monotone reading and counts distinct private records over a constant public interval. For §31d.12 the Excursion namespace proves that a recurrence can be reversed to the initial state under an injective transition and proves the upper bound on the excursion. Its sharp_cycle theorem constructs a cyclic word with the required state counts and first return for every admissible pair of sizes. The states are the positions in the word. The no_repeat_after_rise theorem combines reversibility and monotonicity to exclude every recurrence after a strict rise.

For §§31d.8–31d.10 the DelayedProof namespace derives both proof index sets, the strict inequality for the shortest lengths, the three readings in (39d.5) and the bound for a program included in the maximum. Completion of the estimate is an explicit hypothesis where needed. With a known miss and no sign, unrestricted proofs at arbitrarily large indices are equivalent to proofs at all indices and to totality of the estimate. This uses two scheduling assumptions. Readiness requires all the prefix computations, and their totality suffices for eventual readiness. Other hypotheses include finite certification, the construction of a proof on a tail from the numeral length test, combination with the remaining finite cases, and eventual fit by specializing a universal proof. For a shortest extension proof of length $a$, at_index gives the exact criterion through $n+a$ when readiness at that index requires and follows from completion through that prefix. The diagonal construction, coding estimates, reflection, proof speed-up criterion, machine implementations and model arguments remain on paper. Neither the §31d deadline nor either direction of (25) has been established for the fixed SAT search.

For §§32h–32i Lean checks the choice of the initial failed formula given the gate specification, the unique change given monotonicity and the endpoint values, and transfer of the assignment to the shorter input. The two programs, their clocks and the construction of the gate formula are given in the manuscript.

For §§32l–32m Lean checks the two parity questions at an arbitrary binary gate and the forced third answer given a common witness for the first two. The proofs of the list bounds and the count on a cycle are in the manuscript.

For §§32n–32q Lean checks the threshold comparison from the capacity and strict bound after two tosses, and the two-address decision given the encoder and decoder conditions. The construction of the buckets and the uniform complexity reductions are in the manuscript.

For §§32r–32t Lean checks the leaf identity on finite binary trees, its bound with missing words, the excess width forced by the list length and the relative error before rounding. The calculation of the minimum, the algorithms for listing and assigning addresses, and the reductions in §32u are in the manuscript.

For (41) Lean derives descent to the core and transfer of a miss to the raw solver while the gate is open. It also checks that edge signs and path values determine one another, and the cumulative integer weight bound used in (43). The random sampling and finite cover arguments are given in the manuscript.

For §§38–39 Lean checks existence of a lost step, viability of the opposite bit, and the error under either sign. Given one optional verified bit per side, it proves both are absent at a lost step. The manuscript explains how to obtain those bits from the listed solvers. The oracle comparison (47) is proved in the manuscript.

For §42 Lean checks the upward-closure identity for a sound test accepting every bare witness and locates a single added edge when acceptance is lost. The CLIQUE reduction and the random restriction bound are proved in the manuscript.

For §46 Lean checks that a terminal vertex set containing a witness equals that witness when the test accepts every induced subgraph retaining it.

Run `make lean` from the repository root. The first run downloads the locked packages and the required portion of the Mathlib cache. The script builds with warnings treated as errors and replays the declarations of [Communication](formal/Communication.lean) with Lean’s kernel. The [fourteen dial modules](formal/Widdershins) are included at the revisions recorded in the [manifest](references/manifest.json).

### Using a Lean theorem

`make proofs` uses Python 3 to list the public theorems of [Communication](formal/Communication.lean) by section, with their current source lines. The last two groups belong to separate notes. The [declarations grouped by section](formal/Statements.lean) can also be opened directly in Lean.

After `make lean`, run `make proofs SECTION=32s` to see the types and axiom dependencies. Read the hypotheses in the types. For example, in §16 the three branch properties are arguments to `proof_order_transfer`. The axiom list alone won't tell you that. For a hypothesis given by a structure, use `#print` on its name to see its fields.

In §32s let $u,v$ be the actual and minimum numbers of unfinished strings at depth $d$. At depth $d+1$ use `next` and `ideal` for the corresponding counts, taking both equal to $K$ at the last level. Six blank leaves force at least three excess strings at depth $d$. Here is that step as a use of [the general inequality](formal/Communication.lean#L2043).

~~~sh
(cd formal && lake env lean --stdin <<'LEAN'
import Communication
open MastersTools.Sampling

example {u v next ideal : ℕ} (digits : 2 * v ≤ ideal + 1)
    (survive : ideal ≤ next) (listed : next + 6 ≤ 2 * u) : v + 3 ≤ u := by
  exact many_leaves (p := 1) (b := 0) digits survive listed
LEAN
)
~~~

To see where the six enters, replace it by five. Take $v=2$, $u=4$ and `ideal = next = 3`. Now $3+5=2u$, yet $v+3>u$. The inference fails even if we add the width bound at $\varepsilon=1/2$.

## Earlier searches

The [working files](references/calculations) include the original searches and logs. Their claims are subject to the corrections above. Only the isomorphism comparison in `fam/check_family.py` needs `pynauty`. Its import has been moved into `cert` so that the re-pairing search runs under Sage alone. To repeat that search, run the following commands from the repository root.

~~~sh
cd references/calculations/twelve
PYTHONPATH="$PWD/fam:$PWD/the-pair" sage -python repair/repair_run.py 7
~~~

The [revised schedule](references/calculations/theta/fixed-order-schedule.md) answers the question of §50. The [counterexamples](references/calculations/theta/distinguishing-continuations.md) concern weaker bucket conditions. Each part losing even one class in the first group is charged to the bad-part count in the revised proof. The suite uses 168-bit real intervals for the score, spectral error and two marking bounds for $h\ge10^6$. The construction and frequency estimates are proved in the note. The suite does not enumerate the list of orders.
