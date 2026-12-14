# Reading the proof, page by page

The first readers had the text of [21e8508](https://github.com/Protonk/Martingale/blob/21e850841f709a57a0575170af8e972f61f53e9c/paper/the-masters-tools.pdf). Each Sol reader began with one page and no conversation or earlier report, then could look up prerequisites. Page 4 had two readers, one for each section. The marked leaf, the riddle and the unmarked leaf had separate readers. The riddle report below gives away the answer.

Of the 171 first readings, 154 passed and 17 raised a question. These are initial judgments. A pass means the reader could reconstruct the step. It carries no guarantee of truth. Independent Astra referees also followed arguments across page boundaries. Their findings inform the decisions below. See the [proof and formalization review](proof-review.md) for the scope of those checks.

Each entry gives the first reader’s account, edited for length and notation. Decisions record changes or reasons to retain the text. Rereadings use fresh readers who have seen neither the earlier report nor the proposed remedy. All 56 changed pages passed a fresh reading of the final text. Page 20 took a further reading after the three-cycle calculation was added. Page numbers refer to the book.

### 1 · For~~e~~word

**Pass** · The foreword argues that mathematical problems can be designed so that the expected form of an answer helps a solver retrace a stalled calculation. Follow the midterm story from the three forward attempts to the whole-number guess and the reverse operations that reconnect it to the starting point. There is no snag and no prior dependency. The takeaway is that a plausible answer can guide the search for a derivation, while the connection through the middle is what completes the solution.

### 2 · Foreword, continued

**Check** · The opening turns the previous page’s backward search from a plausible answer into a question about what disciplinary conventions let us see. Follow the answer key, the Poe convention and the code comment, then read Kuhn’s outsider and insider through those examples. The first snag is “So I’ll be bold too” after “I solved this problem,” where the object of “solved” can shift from the exam problem to P versus NP. Name the problem at that transition. The ZFC claim is explicitly framed as belief.

**Decision** · Keep the author’s foreword. The opening of the README and the theorem in §7 now identify exactly which problem has been settled.

### 3 · What will you find there?

**Pass** · The age puzzle asks whether two exact ages determine the elapsed days between births. Interpret “seven and a half” as seven years and six months, then subtract each age from a common date in Gregorian calendar order. January 15 in 2020 and in 2021 give different gaps because shifting the Queen’s reconstructed birthday forward a year crosses February 29, 1920, while shifting Alice’s crosses no leap day. The first snag is the unspecified common date and calendar convention. No earlier page is needed.

### 4 · 0. Two households, both alike in dignity

**Pass** · Section 0 asks which descriptions are fixed points of the operation that builds a closed circuit, runs it once, and reads the description it writes. To reconstruct the test, choose admissible ruler settings, assemble the circuit, and compare its complete output with the original description. There is no snag in the setup. Section 1 supplies the candidate settings from the fifteen distances and §2 supplies the encoding and update rule. The distances constrain the settings before the circuit tests them.

### 4 · 1. A ruler with four realizations

**Pass** · The distance multiset has exactly four normalized rulers. Anchor 0 and 17, reflect to put 1 on the ruler, and test a mark at 4 or 13 to supply distance 13. In each branch, discard repeated or forbidden distances and compare the six surviving candidate pairs against the full multiset. The small-diameter claims can be reconstructed independently by grouping endpoint-containing subsets by sorted pairwise differences and counting reflection orbits. The first-gap contact distinguishes three outputs, while the larger-end-gap contact distinguishes two.

### 5 · 2. A circuit that writes its description

**Pass** · By the contact table in §1, reflection always changes the setting, so fixed descriptions are exactly proper colourings with the contact alphabet. Choose representatives vertex by vertex for the converse. The degree-four hardness uses the cited three-colour theorem. For the dynamics, equal neighbours of the same type toggle together forever. Without such an edge initially, only conflicting 1s toggle, leaving any successor conflict permanent. Thus the first successor settles eventual reproduction for the left contact, while the larger-gap contact preserves every conflict.

**Decision** · Delimited lists charge isolated vertices to the input length.

**Rereading · pass** · The four settings give the claimed contact values, so proper colourings characterize fixed descriptions and any conflict remaining after the first update persists.

### 6 · 3. Integer addresses and triangular gates

**Check** · Using the rulers in (1), count eligible cofactors by blocks and compare squared-distance sums to recover exactly the stated address cases. The four gate totals follow by counting pairs of original marks, but §1 defines distances on sets. Specify that coincident outputs retain their mark labels for this readout.

**Decision** · Keep both occurrences at a merged point. All fifteen pairs contribute.

**Rereading · pass** · The atom enumeration gives the stated affine cases and preserves the contact equalities at n=2, and direct pairwise calculation confirms the distance-square differences and all four triangular-gate sums.

### 7 · 4. One distance list for several cells

**Pass** · Polynomial enumeration and (3) give the conditional decision barrier. Count the four settings per isolated cell for (5), then recover independent choices digitwise and multiply autocorrelations for (6). The same argument with radix exceeding the common diameter gives submultiplicativity. The counting bound forces exponential growth in marks.

**Decision** · Exclude coincidences in the minimum. Counting occupied sites instead would change the limit.

**Rereading · pass** · The enumeration argument gives the claimed complexity and size bounds, and the digit construction yields distinct realizations with the same distances and a submultiplicative mark count.

### 8 · 5. Extension to the plane

**Pass** · Reflection detects mismatched edges, and finitely branching square restrictions recover a plane tiling. Using (3) and the cited machine-to-tiles construction, enumerate finite graph encodings and halt on the first clocked answer that differs from exhaustive search. Every incorrect clocked candidate has a finite obstructing square.

### 9 · 6. What reaches the receiver

**Pass** · Count crossings of zero in each payment and compare the first post-halt round, or read the stored mod-seven bit. The palette uses §5 and correctness uses §2’s bipartiteness test. The same Rosser search makes distinguishability, tileability, and correctness of the modified algorithm independent of ZFC.

### 10 · 6a. What the clock keeps

**Pass** · The backlash advance erases the order while the denominator pair preserves it. Follow the pin to each slot end, then reconstruct each denominator stroke by subtracting the smaller entry from the larger. For (8), mirror pairs give equal public sums until a halt triggers a common left stroke.

**Decision** · Link the general recovery and mirror theorems for the working pair.

**Rereading · pass** · Both stroke calculations check, and the ordered pair can be unwound by subtraction while its mirrored histories produce identical sums until the halt-triggered left stroke.

### 11 · 7. Two presentations of the circuit language

**Pass** · Relative to §5’s ZFC and polynomial clocks, complement each nondeterministic candidate on its encoded graph, then use the fixed point to make the first proof force the opposite complexity verdict through a finite-prefix change. Consistency gives independence for this program’s presentation and agreement with the circuit language on every standard input.

**Decision** · Make the final marker a single transition. The proof check can take arbitrarily many earlier transitions.

**Rereading · pass** · The clocked diagonal language excludes every NP candidate, and either first proof fixes a tail that forces the opposite sign in T, leaving K on the exhaustive branch on every standard input under consistency.

### 12 · 8. Agreement on all graphs

**Pass** · Universal agreement is equivalent in T to consistency. Reconstruct it by using §7’s complete enumeration and arbitrarily long edgeless witnesses in one direction, then certifying the first-sign trace to obtain proofs of both signs in the other. Agreement on each standard input leaves the polynomial-time equivalence open.

### 13 · 8a. The two first signs

**Pass** · Sections 7–8 turn a first sign into a contradiction proof. In the extension by the opposite diagonal sentence, excluding the remaining possible sign would prove that extension’s consistency. The self-indexed enumerator would certify agreement by freezing, so Gödel’s second theorem prevents the freeze. Standard completeness alone cannot recover (10).

### 14 · 8b. The spectator

**Pass** · Compare the spectator and K in length-lexicographic order. Provable totality lets the driver reach every finite comparison unless it has already disagreed, and (10) makes halting equivalent to inconsistency. Section 7 supplies the shared scan and different responses. Every standard prefix is provable even though nonhalting is independent.

### 15 · 9. One tape for all the clocks

**Pass** · Refute clocked candidates in order and expand each sibling swap as a disjoint block of ones. Finite refutations give dyadicity, while the logarithmic-squared digit count and Theorem 7.1 force transcendence for infinite refutations. Sections 5 and 7 supply the candidate enumeration and the independent instance K.

### 16 · 9a. When to count the same disagreement again

**Pass** · Print the depth once and repeat the interval between refutation counts only on a signal. Each label repeats infinitely exactly when it exceeds the count of the unique silent search. With §9’s finiteness equivalences and the Becher–Heiber–Slaman reduction, this gives (13a). Restricting the trigger gives the two implications.

**Decision** · Repair the partition used by the second reduction. Remove the aside on the unused first reduction.

**Rereading · pass** · Printing the disagreement interval only on a new signal makes a label recur infinitely often exactly when one count is bounded and the other crosses that label and keeps advancing, and the two one-sided variants select the stated implications.

### 17 · 10. A first passage on a normal tape

**Pass** · Count one excess one per atom, then use the imported zero run to hold the count at u_d+1 through the first quarter-density crossing. The atom addresses and (12) support the occurrence and clock claims. Finite swaps preserve normality while the greatest passage length grows as h(B(s)).

**Decision** · Give the search schedule and uniform exponent inside the theory. Cut the digression on records in another sequence.

**Rereading · pass** · The atom counts and insertion give the claimed first passage, and the nested clocks and bounded simulation justify the remaining search claims.

### 18 · 11. The two reductions

**Pass** · Reconstruct (16)–(18) by splitting on the first sign in §§7–8a. The positive branch compiles an exhaustive complement test into its own diagonal graph, then patches finitely many exceptions. The negative branch gives a finite target. The reductions isolate two separate implications still needed for the complexity equivalence.

### 19 · 12. Two cycle covers

**Pass** · The two permutation matrices each admit exactly one cycle cover, and only the four-cycle is Hamiltonian. Count six four-cycles and three pairings to recover the permanent nine. Equation (3) makes a membership-reversing reduction equivalent to NP = coNP. Existence therefore depends on which witnesses the representation retains.

### 20 · 12a. The permanent after a vertex deletion

**Pass** · Expand by the adjacency arcs first, then choose diagonals on unused vertices and permute the remaining rows. Direct arc-set enumeration reproduces both examples’ deletion comparisons. First-order claims depend on the cited censuses and §12i. Labelled principal permanents recover Hamilton counts by isolating the cycle through one fixed vertex.

**Decision** · Restrict the census to its enumerated class. A rereader obtained 20 and 21 for the coefficient by omitting the path-free term. Direct enumeration gave one three-cycle per graph, through 2, 6, 8 and 2, 6, 7 respectively. Show the four diagonal choices explicitly.

**Rereading · pass** · The coefficient formula follows from choosing unused diagonal vertices, and direct enumeration verifies the displayed examples, including the three-cycle contribution of four to the two-deletion coefficient.

### 21 · 12b. The weight of a return

**Check** · Refining a report can expose signed cancellations. Apply the triangle inequality, factor the twelve-vertex covers by the alternating matchings in §12a, and square the eight-vertex deletion counts to get 1746 and 1754. Specify one walk of twelve right steps and one of twelve up steps.

**Decision** · Specify each walk and restrict the partial reversal count to the census class.

**Rereading · pass** · The cancellation and signing formulas follow from the report classes, the listed graphs reproduce both deletion moments, and reversing each affected cycle gives the stated weight-preserving bijection.

### 22 · 12c. The closing matching

**Pass** · The fixed cover needs five bits before the closing matching is known, one after. Choose an m-cycle that sends the displaced index back, making the competing product fix that index. Three alternating layers route zero, one, or two crossings between pairs. The row criterion also explains why identical counts reveal nothing.

**Decision** · Replace the seven-tag detour with the recursion that writes every requested bit row.

**Rereading · pass** · The row argument gives the stated message lengths, the prefix recursion realizes every binary row, and enumerating the three alternating layers gives all 24 permutations.

### 23 · 12d. Reading the switches

**Pass** · Use §12c’s layered matchings to trace a first return, enumerate 1024 Hamiltonian settings, and see why swapping two successors splits a Hamiltonian cycle. An accepting continuation reads exactly the complement of its history’s switches. The four-layer blocks multiply to one involution raised to the inner-product parity, giving the promised probe bound.

### 24 · 12e. A piece and its reverse

**Pass** · Two reverse hosts determine the port table. Sum placements over the joining arcs to obtain matrix multiplication and trace, then transpose under reversal for the weighted sum of squares. Section 12a converts the permanent coefficients. Enumerating row choices confirms the example, whose two orders differ in a designated host.

### 25 · 12f. Recovering the deletion cards

**Pass** · The whole table and deletion multiset are recovered from 3w+1 fixed hosts. Apply §12e’s trace formula in the eigenbasis of M_A. Each unequal pair collides at most three times by the cubic root bound, so after canceling host cards an unmatched piece card must surface.

### 26 · 12g. One host

**Pass** · Serial multiplication from §§12e–12f turns the lowest-degree table difference into a cubic evaluated at (65/11)^m. Clearing denominators would force its first nonzero coefficient to be divisible by 65^m, beyond the placement bound at m=w+3. Subtracting host deletions then recovers the piece deck with multiplicities.

### 27 · 12h. An undisturbed copy

**Pass** · Straight and crossed joins differ in spanning port paths but agree on whole and single-deletion port tables. Enumerate column-disjoint placements on the three available rows to verify p₂=p₃, then pair joining-arc subsets by their reservations on the damaged side. The intact side supplies symmetry. §12f transfers equality to every host.

### 28 · 12i. Thirteen vertices

**Pass** · At order thirteen, opposite Hamiltonicity coexists with matching whole and single-deletion polynomials. Using §12h, split placements by forward arcs and the common diagonal, then subtract to factor the singleton terms. An intact copy cancels them, while deleting both copies’ vertex 1 exposes a difference. Minimality uses the §12a census.

### 29 · 12i.1. Two orientations

**Pass** · Named double-deletion placement counts determine a single-cycle reversal up to isomorphism and converse by §§12i.2–3. In the triangle prism, the disjoint signed triangle matrices explain degree-two agreement. Deleting a joining pair leaves two three-edge incidence paths or a square and two isolated edges, yielding six or eight triples.

### 30 · 12i.2. Chords of the reversed cycle

**Pass** · Under §12i.1’s hypotheses, count pairs with distinct heads and tails to recover the squared skew adjacency matrix. Expanding its invariance gives anticommutation, forcing exterior entries to repeat by parity and chords to alternate under rotation. The resulting swaps or rotations settle the cases with single edges incident to the cycle.

### 31 · 12i.3. The shortest joining path

**Pass** · After §12i.2 leaves bidirected links out of C, pair placements by reversing components that meet only C. The first mixed contributions come from shortest joining paths with one single arc at each end. Two deletions expose XPB, whose vanishing forces equal opposite rows on a four-cycle. Exchanging their paths realizes the reversal.

### 32 · 12i.4. Several cycles

**Pass** · With at most one vertex incident to four single arcs, equal named deletion counts force equality up to transpose. Use §12i.2 to exclude a shared vertex, then §12i.3 to repeat a nonzero matched row two steps around a cycle, forcing two exceptional vertices. The example shows sharpness on fixed names.

### 33 · 12i.5. Two exceptional vertices

**Pass** · Named double-deletion counts determine the digraph up to transpose under the cover hypothesis. Use §12i.2 to exclude shared vertices, then §12i.3 to obtain XPB=0. An ordinary neighbour forces equal nonzero rows, placing both exceptional vertices in B. Section 12i.6 uses the resulting cycles in X to finish.

### 34 · 12i.6. A two-cycle in every cover

**Pass** · Under §12i.5, the nonzero row repeats every two places and occurs at most twice, forcing a square. The far endpoints split the predecessor and successor arcs, so their paths enter and leave at opposite corners, stranding one corner in a two-cycle. §12b also gives the cover test by 2-SAT.

### 35 · 12i.7. Three exceptional vertices

**Pass** · The anticommutator excludes shared vertices by sign addition or by forcing three equal entries in an ordinary column. The repeated rows of PB and the cover argument from §§12i.4–6 then force exactly two shortest contacts on one square through z. This reduces the three-exception case to §12i.8.

### 36 · 12i.8. Four named deletions

**Pass** · The four named deletions force a positive difference. Apply inclusion–exclusion to restrict the contributing placements, then use §12i.3 to count the longer paths and the spare arc at each shortest path. The two contributions through b cancel, while each of the four through z contributes one under §12i.7’s configuration.

**Decision** · Count only spare arcs of nonzero weight and exclude another joining path.

**Rereading · pass** · The deletion weight isolates the two joining-path lengths, and the slot conflicts at z give four positive contributions while the contributions at b cancel.

### 37 · 12i.9. The first differing degree

**Pass** · The mates differ in Hamiltonicity and first separate at degree d+3. Check both short contacts by noting that an unused contact forces its t vertex between p and q, stranding the other t. The square orientations then force the traversal. Equal endpoint rows cancel by §12i.3, while §12i.8 gives H=4.

### 38 · 12i.10. Four exceptional vertices

**Pass** · Rebuild the two arc sets, enumerate successor permutations for cycle covers, and count rook placements row by row with occupied column masks. The unique Hamilton cycle and all eight degree-five discrepancies check. Order twenty is a minimum within the prescribed configuration and depends on the linked search.

### 39 · 12i.11. Four paths of equal length

**Pass** · Subdivide the six-path example in §12i.10 to preserve Hamilton cycle counts. Section cuts and inclusion–exclusion pair placements missing a section. Reverse unmixed placement components, then tally the surviving mixed paths and free diagonals. Two deletions first detect degree ℓ+2, while three detect degree three.

### 40 · 12i.12. Three names at a shared vertex

**Pass** · The recovery theorem excludes a shared vertex by inclusion–exclusion on three names. Disjoint placements cancel by common support (§12i.4), and the triangle test forces three edges at one endpoint to point the same way. No snag in the local argument. Section 12i.13 handles disjoint parts and completes recovery.

### 41 · 12i.13. Three names on a shortest path

**Pass** · Reconstruct the triple difference by multiplying the surviving end signs on each shortest path and removing the terms for deleted path starts. With the pair identity from §12i.3, equal triples force identical nonzero rows across a component, violating indegree two. The six-vertex example makes three names sharp.

### 42 · 12i.14. Gaps on the incidence cycles

**Pass** · With the incidence cycles of §12b, marked gaps leave paths whose matching recurrence gives the substituted product. Expanding its first unequal factor and using y = −z + O(z²) yields the stated sign. Rebuilding §12i.10’s cycles confirms degree eight for the undeleted pair. Signed gap multiplicities characterize card agreement.

**Decision** · Specify the specialization to arc placements.

**Rereading · pass** · The surviving paths and unmarked cycles give the product, whose first differing exponent gives the first differing placement count, and the example cycle lengths check out.

### 43 · 12i.15. Four sums of odd gaps

**Pass** · Opposite Hamiltonicity forces the four card odd-gap sums to differ in one or two same-sign entries of magnitude two. Bracket Hamiltonicity by the length-one and length-two tests, then check one representative and four increments per parity. The §12i.14 multiplicities make these sums recoverable from the placement polynomials.

### 44 · 12i.16. When the pair is named

**Pass** · The late-named pair requires three marks for totals and four for parity reports. Apply §12i.15 to separate each pair by residue modulo three or XOR within each second-name class. The listed same-order examples form complete graphs on the respective reports. Naming the pair early reduces either cost to one bit.

### 45 · 12i.17. One bit and a random choice

**Pass** · The one-bit minimax errors follow by counting same-class pairs for shared coins and bounding the ordered sending probabilities on adjacent pairs for private coins. The explicit protocols attain all four bounds. Section 12i.16 supplies complete pair tables and computable colours, transferring both bounds.

### 46 · 12j. The number of remaining cycles

**Pass** · Enumerate the four restored covers from §12h and track whether the new three-vertex layer adds a cycle. Adding and subtracting the recurrences gives the binomial formulas and moment agreement. Reflect the layers using §12h’s boundary symmetry to recover equal port tables. Parity distinguishes the promised sides exactly.

**Decision** · Name the one arc cut in each copy.

**Rereading · pass** · The four starting covers and two continuations give the stated moments and parity, and layer reflection preserves the port tables and added-vertex deletion cards by the original boundary symmetry.

### 47 · 13. A permanent for the reproducing descriptions

**Pass** · Using the setting multiplicities and colouring criterion from §§1–2, enumerate the triangle extensions, then check that w is false exactly when both inputs are true. The specialized support gives the correlation polytope, so its cited extension bound yields (19). Partial assignments reduce to forced true inputs.

### 48 · 14. The number of true terminals

**Pass** · By (20), prescribing true pair terminals forbids selecting both endpoints, so fixing the number selected encodes independent set. For cell inputs, zero the conflicting pairs and extract the top rook coefficient by truncated convolution to recover the permanent. No local snag. The general circuit lower bound depends on the cited permanent theorem.

### 49 · 15. Restriction to matchings

**Pass** · Split the bounded scan by first sign to recover the matching and nonmatching classifications. The three-vertex path preserves colourability, §11’s compiler gives an injective reverse reduction using disjoint output lengths, and induction along edgeless graphs recovers consistency via §8. Injectivity makes the finite negative branch decisive regardless of the colouring complexity.

### 50 · 16. The order of the two proofs

**Pass** · Signed exits are computably selectable exactly when no clocked solver works. The constant negative selector handles that case. Otherwise, flip a correct solver after a bounded self-halting test to recover the halting predicate. With §7 and (18), transfer requires strict precedence in the fixed enumeration. Replay only constructs an opposite proof.

**Decision** · Use all machines on strings. Distinguish relabelling from machine-step scheduling.

**Rereading · pass** · The clocked reduction forces a selector to decide halting when a correct solver exists, and producing an opposite proof from a trace gives no precedence guarantee in the fixed enumeration.

### 51 · 16a. Two complete enumerations

**Pass** · Reconstruct (25a) by withholding both signs of B until e supplies a sign of A, then emitting the opposite sign of B. By (11a) the trigger supplies a contradiction proof, so the search succeeds. Formalized Löb excludes withholding under consistency and establishes provable completeness.

### 52 · 16b. Two consecutive proofs

**Pass** · Use (11a) to release the buffered pair, then apply §7’s receiver to its two orders. By §16a these give complexity sentences A and B. Once both scans see their first signs, their symmetric difference eventually equals infinite H. Erasing order hides the bit that selects the branch.

### 53 · 16c. Which question identifies the other?

**Pass** · By (11a–b) both first signs occur among models of S and exhaust them. The forbidden pair means their sets of σ-values are disjoint, hence opposite singletons. The table from (25a–b) identifies one valid transfer, and completeness makes it provable. Either transfer proof conversely forbids the pair.

### 54 · 16d. A proof that changes the order

**Pass** · Simultaneous release gives identical languages for equal orders and finite variants of H and the empty language for opposite orders. Apply the two-search construction of §9a for normality and use §7’s padded rejecting-machine matchings to witness disagreement. The equivalences precede the completeness proof.

### 55 · 16e. What an agreement costs

**Pass** · Certify the first table entry and transfer any withheld proof to the corresponding D_i to force release. Under consistency, a positive agreement entry yields a proof of consistency, and a negative entry yields contradictory proofs via (25c). Thus agreement proofs recover earlier calibration proofs, exactly P_0 in the single-order construction.

### 56 · 17. A common counterexample to colouring programs

**Pass** · Reconstruct (26) by transferring colours across opposite triangle edges, then combine any finite covering list with a small-base table and Hall’s theorem to invoke Holyer. SAT self-reduction gives the converse. I reproduced all four K4 failures. By (18), totality of the pair search is exactly the positive-sign obligation.

### 57 · 18. The first change of perfect matching

**Pass** · Using the Fisher triangles from §17, count removed links and inserted internal edges once per covered vertex. Each covered base cycle triples in the complement, and each uncovered vertex leaves a triangle. In K₄ the smallest moves select triangles, while success requires a spanning four-cycle.

### 58 · 19. Colourable graphs on which a bounded move fails

**Check** · The voltage lifts preserve colourability and raise girth, so (27) freezes the initial matching at any fixed bound. The claimed first girth of nine needs a lower bound. Zero voltage forces every signed edge count divisible by three. Below nine these counts must vanish, requiring five support edges traversed twice.

**Decision** · Supply the girth-nine lower bound. Cut the catalogue of path lengths.

**Rereading · pass** · The connected covers preserve the pulled-back edge colouring and odd cycles while raising girth, and equation (27) converts girth into the exact first-move size used throughout the page.

### 59 · 20. A clock inside a proof

**Pass** · Count six setup reductions, then one push and one labelled identity pop per letter. Each padding identity likewise adds two reductions. Section 16 fixes the enumeration, and §12c supplies the answer-row criterion. Trace order and elapsed time can vary while replay from a fixed enumeration stage determines the prefix.

### 60 · 21. A checked reply

**Pass** · Split the replay into silence at t for the positive sign, an earlier negative output, and a positive first proof. The first two exits are bounded, while (26) governs termination for all b,n in the third. By (11a) and enumeration completeness, consistency gives the first exit on every standard input.

### 61 · 22. A refutation and its first stage

**Pass** · Certify the first trace in F to produce the refutation, then reverse by discharging the extra axiom and replaying §7’s complete enumeration. Con(F) excludes the opposite first sign. With §16’s obligation and SAT self-reduction, the remaining task is proving exhaustive witness search terminates uniformly in T.

**Decision** · Identify which requests allow replacement by the canonical refutation.

**Rereading · pass** · An F-refutation gives a proof of the opposite sign, and consistency of F forces the required first sign so the stage-based refutation preserves the SAT witness obligation.

### 62 · 22a. Two proofs of the same sentence

**Check** · Equation (30a) equates provability with a miss, allowing a refutation for R. Reconstruct by certifying searches up to the first miss and using (30) against premature proofs. Specify that §22’s F supports uniform numeralwise certification of both bounded tests and miss monotonicity. Section 8a then supplies productivity under σ.

**Decision** · Specify uniform certification of the tests, monotonicity and a self-index including its clock.

**Rereading · pass** · The bounded proof comparison gives both equivalences via the first miss and the refutation criterion in (30), and the solver that watches for its own code gives the productive function under equality.

### 63 · 22b. Removing one axiom

**Pass** · Substitute (30a) to recover the unrestricted equivalence. For the bounded version, append a short instance to an R-refutation and shield the searcher against misses through an exponential cutoff. No snag given §22a’s uniform proof constructions and (11b). The bounded procedure succeeds on standard proofs, but T cannot prove uniform success.

### 64 · 22c. The two signs

**Pass** · Use (30) to select the consistent proof search and §22a to certify bounded tests. A negative proof supplies its own defeating witness, while a positive proof requires an earlier miss. The first miss therefore yields an F-proof. When the searches are silent, D controls truth independently of provability.

### 65 · 22d. An interval of sentences

**Pass** · The interval bounds characterize the two fixed-fragment proof predicates. Certify each trace for one direction. For the other, apply formalized Löb to obtain a first sign, then use fixed-fragment reflection to identify it. Equation (11a) reduces equality of the clipped sentences to agreement under consistency.

### 66 · 22e. Halting in two models

**Pass** · Failure of halting definability gives two models that disagree on D while agreeing upward on halting. Reconstruct them by compactness, compiling finite conjunctions and disjunctions into waiting and dovetailing programs. Friedman’s theorem supplies initial embeddings after matching standard systems. Section 7 shows independence alone cannot supply such a pair.

### 67 · 22f. The least working exponent

**Pass** · The two clock inequalities characterize the two halting inclusions via §22e’s initial segments. Reconstruct necessity by retaining old computations and sufficiency by guarding halting tests with a contradiction proof, racing against a miss in the reverse direction. Compactness compresses failure of the reverse inequality into one provably total bound.

### 68 · 22g. A finite change of language

**Pass** · A finite change can push the least decider index past every T-provably total bound at d. Diagonalize below q using its certificates, then use internal incompleteness to move q beyond the old cut while preserving completed computations. With §8a and §22f, the waiting program explains why the full condition excludes the example.

**Decision** · The finite-table decider works under the negative sign.

**Rereading · pass** · The least-fragment certificate blocks every index below q, and internal completeness gives an arithmetic end-extension that retains d and every old total output while moving q above them.

### 69 · 22h. Three models

**Pass** · Compactness reduces the three-model pattern to convexity among finite halting records. Recognize the upward closure of the true records and subtract the upward closure of their false extensions. Using §§22e–22f, the middle model supplies the clock, and the timed halt and race reconstruct the bounding programs.

### 70 · 22i. A change of answer

**Pass** · Opposite eventual branches rule out each searched equivalence, so standard inputs keep L_p. Once the first proof fixes the row, the observed halts permit one switch for J_1 and two for J_2. Sections 22e–22h give the alternations. Section 7 padding bounds miss lengths beyond a model-dependent cutoff.

### 71 · 22j. One transposition

**Pass** · A standard fragment decision persists as a halt and reflects in both models. Otherwise the halting diagram permits an opposite answer by compactness. Use the resulting uniform fragment to order the two proofs as in §16. No snag found. With a self-reading receiver, (30l) also guarantees release.

**Decision** · Require provable correctness as well as completeness of the enumeration.

**Rereading · pass** · Finite-fragment reflection accounts for both directions of the halting criterion, and the delayed release establishes the self-reading transfer before invoking completeness.

### 72 · 22k. The time of the transposition

**Pass** · Reconstruct the slow decision by flipping the bit named in the first S-proof of an equivalence, then use compactness to turn any finite cover by fast computations into a G-provably total bit program. Sections 16b and 22j supply the trace and transfer. Proof length inherits the delay through bounded enumeration.

### 73 · 22l. Two bounds for the SAT search

**Pass** · The fixed-fragment decision in (30k) is equivalent to a bounded SAT clock test. Race positive proofs against misses, then negative proofs against passing clocks. Domination bounds the missed lengths and the first passing exponent. Conversely certify the bounded test trace in a fixed fragment. No snag given §22k’s reflection.

### 74 · 22m. The first clock passing a finite test

**Pass** · Section 22l supplies the nested dominating bounds. Apply compactness first to a single exponent escaping every miss bound in A, then to growing intervals on which one bound finds misses in B. The race transfers the second obstruction to (30f), since a winning test would bound itself.

### 75 · 22n. Which halts occur in the initial segment?

**Pass** · Paired bounded simulations preserve the initial-segment halt set under the halting preorder. Reconstruct its realization by compactness, turning any finite obstruction into a single provable halt by dovetailing. No snag given §22m’s closure and §22l’s miss search. The realization supplies a common predecessor for §22j’s disagreement criterion.

### 76 · 22o. A working clock beyond the initial segment

**Pass** · Use (30q) to realize the initial-segment halts of a counterexample, then split on the new model’s least working clock. Recover the two counterexamples by transferring bounded negative tests or by bounding halting outputs. Compactness gives (30r) for a fixed g, whose quantifier precedes the model.

### 77 · 22p. Which clock can we name?

**Pass** · A complete finite test certifies equality under (30s). Naming a working clock is stronger. Reconstruct the equivalences by compiling successful traces into fragment proofs, extracting numeral witnesses by proof search, and reflecting the supplied equality proof. The last branch uses leastness to substitute p for d. No snag beyond the reflection dependency.

### 78 · 22q. When every old clock fails

**Pass** · Under (30s), every old clock can fail in an end-extension exactly when no fixed finite fragment internally proves an old instance of W. Overspill and nesting make the simultaneous denials consistent, then §22g’s numeral embedding preserves the §22p proof of equality. Compactness converts the criterion into the obstruction to (30t).

### 79 · 22r. The first proof of equality

**Pass** · Under (30s), reconstruct (30w) by searching from the first passing g-clock to the least G-proof, then from that proof to each first passing clock. Section 22p supplies proof existence and reflection, while §22m supplies cut closure. The opening question fails exactly when the proof is inside and the working clock outside.

### 80 · 22s. How many candidates survive?

**Pass** · Bound the first error lengths of a finite batch by their maximum, then search for the first empty horizon on a positive trace. For a negative trace, convert a surviving batch to a Levin exponent by self-reduction. With both implications in (25), §22p's proof input and the negative trace are interchangeable.

**Decision** · Use SAT syntax for the batch of machines.

**Rereading · pass** · The finite-batch argument works by collecting a bound on all first errors, and under both implications of (25) the checked negative trace and the proof inputs of (30u) can be obtained from each other in provably total time.

### 81 · 22t. What is a missed formula worth?

**Pass** · Sections 22l and 22p supply the bounded miss test and proof-code premises. Recover a missed formula by exhaustive search through the reported bound, then negate the existence of two valid replies to obtain (30z). Taking the maximum over all bounded-message outputs removes the reply by nesting.

### 82 · 22u. Counting the extensions

**Pass** · A winning r-proposal strategy exists exactly when there is no r-step chain. Carry proposals and misses forward along a chain. Conversely iterate §22q’s overspill and reflection argument, use compactness to obtain one finite fragment, then let each verified miss force a proof search at the next lower level.

### 83 · 22v. The same axioms in two logics

**Pass** · Trace totality and correctness axioms prove the clock assertion with one proposal intuitionistically or finitely many classically. For the converses, §22u supplies a two-world countermodel or a chain whose union satisfies the axioms. The first-sign substitution uses persistence of the input check and requires no prior reflection implication.

### 84 · 22w. One signal at each extension

**Check** · The machine signals once per extension. Reconstruct it from the finite-record ranks of §22h and the self-referential proof search. In the last sentence, say “the bounded simulation through each old time is absolute” since the whole run may be unfinished. The §22e embeddings then place every new signal beyond all old times.

**Decision** · Only the finite simulation through an old time must be absolute.

**Rereading · pass** · The finite record rank gives the required parity representation, so diagonalization forces an alternating chain in which persistence and the signal bound give exactly one new signal at each extension.

### 85 · 22x. The cost of a finite language

**Pass** · Each reply forces a new accepted graph into the tabulation, so m+1 proposals suffice. For sharpness, omit a unit vector from the old deciders’ block rows. The §22w chain puts each new block beyond every preceding index, allowing §22u’s reply argument with fixed credentials.

### 86 · 22y. Which halts must change?

**Check** · Machines that wait for successive least misses detect each step after the common transcript, and halt persistence bounds chain length. Section 22u proves the converse. In the final test, say explicitly that some model satisfying the inequalities implies some two-step chain. The argument does not recover that model as endpoint.

**Decision** · State the chain test with an existential quantifier on the model.

**Rereading · pass** · The least-reply simulation gains a new halting machine at every extension, persistence gives the converse, and the first-miss bounds encode the two-proposal game.

### 87 · 22z. When a step repeats

**Pass** · An unlimited proposal count is equivalent to a step preserving every standard halting answer. Compactness uses §22y. Witness search transfers definable values into the old segment, and bounded Friedman embedding puts an arithmetic copy below the least working clock. Repeating that embedding supplies arbitrarily long chains by §22u.

### 88 · 23. The length of an accepting computation

**Pass** · Compare the checked assignment bit with acceptance at the cutoff and at the declared clock to recover the two disjoint errors. Section 7 supplies diagonal disagreement, and explicit tableau output forces that disagreement into the delay case. Section 22 requires a missed satisfiable formula, which that case cannot supply.

### 89 · 24. A common error on a prescribed family

**Pass** · Reconstruct (32) by splitting on template membership and the first sign. Under §7, a positive sign makes the template answer the complement of satisfiability, so padding any formula missed by w gives a shared error. By (30), a refutation supplies separate diagonal errors, leaving their coincidence open.

**Decision** · Have both programs reject malformed strings.

**Rereading · pass** · Outside the prescribed family one of the two outputs is correct, and inside it padding converts a verified SAT miss into a common error exactly when the first sign is positive.

### 90 · 24a. One common error per failed clock

**Pass** · Under a first positive sign, replay the length-ordered SAT search at each clock. Padding selects one marked instruction, and §24 makes its matching a common error exactly for a verified miss. Clock nesting gives one error per failed clock, while sequential witness searches realize arbitrary Π⁰₂ infinitude conditions.

**Decision** · Charge one transition for entering the marked state.

**Rereading · pass** · Verified bits make common errors occur exactly at the first miss of each failed clock, and distinct padded graphs also encode the successive witness marks.

### 91 · 25. How many graphs a refutation inspects

**Check** · Replay the oracle run with a finite table, then also correct the reported graph if it lies outside S. Equation (32) decodes the surviving error. For the claimed extraction proof in T, specify that T proves the query bound or the corresponding finiteness of the oracle run.

**Decision** · Locate the query bound inside the theory. A prefix of maximal distinct count exists even before termination is known.

**Rereading · pass** · A finite table reproduces the run with correct outside replies when it visits finitely many outside graphs, and adding the reported graph to the table forces the error onto the family that decodes to a missed satisfiable formula.

### 92 · 26. The last query

**Pass** · Under the positive trace, padded rejecting machines supply distinct K-positive matchings outside S. Alternate queries with search instructions. A first zero at query k+1 or a report at tick s_w gives the minimum, and every finite prefix is realizable by §25 tables. A fixed missed clause isolates halting time.

### 93 · 27. The first missed formula

**Check** · SAT separation is equivalent to computably bounding finite first misses. Search all codes under separation, then use a self-input program that halts after the proposed bound to force a miss within it. Name t as §22’s first-positive stage recovered from the refutation. The SAT bound needed for (25) remains open.

**Decision** · Name the stage recovered from the refutation.

**Rereading · pass** · The finite search computes the maximum under separation, and the delayed self-application turns any total upper bound into a finite miss for an arbitrary clocked solver.

### 94 · 28. The three inverse branches

**Pass** · Eliminate s to get the projective cubic, then recover s from its derivative and treat infinity at x=0. The two root paths give adjacent transpositions, and the explicit branch x=-1/(2t) escapes as t approaches zero. No snag or earlier dependency. Continuous reports determine lifts on the distinct-root locus.

**Decision** · Exclude the double root from the two finite inverse formulas.

**Rereading · pass** · The inverse formulas recover all simple projective roots, and the computed velocities, loop permutations and escaping branch follow from those formulas.

### 95 · 29. Transport of a graph error

**Pass** · Cancel K in the error parity, then cancel the shared flip in the transport identity. The three-cycle has no fixed satisfying witness, while collecting transported answers restores equivariance. For the §25 extension, replay with one bit per visited class and correct the reported class if necessary.

### 96 · 30. A harmonic payment on a common error

**Pass** · Use (36) for ordinary harmonic payments and (32) for the common-error indicator. Count rounds of each two-adic valuation, then sum by parts to recover the crossing ratio. No snag in the derivation. The bounds in (37) identify a uniform computable positive-density bound with §27’s bound on finite first misses.

### 97 · 31. States before the first miss

**Pass** · Append enough zeroes to bring the later of two orbit positions to the first mark. This distinguishes all positions through that mark, and a saturating counter attains the bound. Equation (37) gives the payment bound, §27 excludes raw-table-only counts, and the unit-clause family excludes computable uniform bounds there.

### 98 · 31a. A window that can start anywhere

**Pass** · Count valuation classes from §30 in dyadic windows to recover (37) uniformly. For general computable bits, telescope the floor differences on factorial blocks and tile by a fixed length to recover the lower cut. The unit lists of §31 realize the prescribed densities with an immediate first miss.

### 99 · 31b. Counting the solvers that miss

**Pass** · Count residues of each 4-adic valuation, then divide by three and discard the endpoint remainder to read the reporting digits. Uniformly bound the omitted residue classes to obtain both Banach densities. No snag with the clocked searchers inherited from §22s and the padded graphs of §24. Counts recover individual reporting status.

### 100 · 31c. Four consecutive maxima

**Pass** · Count each of the first m residue classes and place the remaining round on a late refusal to reconstruct the maximum. Three marks per reporting class make a two-mark deficit enough to bound every finite first miss by (39), and (34) then turns a computable endpoint bound into separation.

### 101 · 31d. When the count settles

**Pass** · Count valuation classes as §24a’s replay advances, and straddle a multiple of 2^j to detect a failed clock. Compare prefix discrepancies with missed-clock deadlines, race advances against fixed-fragment proofs, then apply §22g’s numeral embedding. Losing one working clock suffices to obstruct a provable uniform density rate.

### 102 · Marked blank

**Pass** · The page signals an intentional break, and its single bracketed line makes that purpose apparent on first reading. There is no mathematical claim to reconstruct and no prerequisite to consult. The reader can proceed directly to the following page without looking for missing text.

### 103 · A gambler at the end of the universe?

**Pass** · Draw a ticket before the first reading. Leave at zero with the unused mass. Each possible last dollar has the same probability. An estimate within half a ticket leaves at most two adjacent candidates. A program for each would include one that prints the forbidden tick. Can the gambler finish the draw before the next reading?

**Decision** · Allow a finite draw before tick zero. An independent solution worked under precisely this convention.

**Rereading · pass** · A uniform ticket draw makes the last payment the unique winning ticket and keeps the chance of sitting forever below the named fraction, while a half-ticket approximation would leave at most two computable guesses for the last payment count.

### 104 · Unmarked blank

**Pass** · The page contains only the blank-page marker, so its role is purely in the layout. Reading across the break means proceeding directly to the next printed page. There is no mathematical claim to reconstruct, no prerequisite, and no snag.

### 105 · 31d.1. Which dollar?

**Pass** · Count tickets before and after payment to recover the winning mass by subtraction. The shared timing error cancels, while either final count recovers the payment index. No snag given §31d’s forbidden tick. Simulated departures show that risk exceeds every standard multiple of a computable positive lower bound on winning probability.

**Decision** · Link the general ticket proof.

**Rereading · pass** · The ticket counts give the stated risk and winning chance, and the simulation threshold forces a departure at or after the last payment, contradicting the house premise.

### 106 · 31d.2. Half the chance of staying forever

**Pass** · The half-risk criterion recovers §31d’s conditional deadlines by racing the next payment against a certified lower bound above half the current survival probability. Conversely, a passed deadline certifies the current clock, whose index sets the number of tails required to halt. Equality at half can conceal one late payment.

**Decision** · Link the exact strict threshold in Lean.

**Rereading · pass** · The finite halting count forces release before any further advance, and a deadline at the current clock conversely identifies exactly when to perform the tail tosses.

### 107 · 31d.3. Which picture goes with which label?

**Pass** · One satisfiable input encodes all listed F-provability answers. By (30a) and the nested clocks of §10, choose a shortest miss at the largest provable exponent, or any satisfiable input when none is provable. For standard lists, consistency excludes the positive sign, so §22a bounds the required miss by L.

### 108 · 31d.4. Who gave the receipt?

**Pass** · Nested clock misses make each correction enlarge the standing miss set and shrink the available replies. Replay the two rows from A to see how identical unordered records assign credit differently. By §31d.3, a maximal miss set realizes (39d.1). Continuing play needs less information than awarding credit.

### 109 · 31d.5. Who rings the bell?

**Pass** · The bell is equivalent to the §31d deadline. Track the running maximum of least successful exponents. Use bounded sweep replays to identify the least working clock and wait until the maximum reaches it. Conversely race the bell against a threshold crossing. The reading at the bell recovers that clock.

### 110 · 31d.6. Take away the bell

**Pass** · The deadline gives an obligatory receipt-or-copy program by racing the two proof types in §7, using (30a) and §31d certification. Conversely, strict increases force a decision within k+1 replies, and §31d.5 converts a miss to a payment deadline. Equality certifies the least working exponent.

### 111 · 31d.7. How much shorter is the proof?

**Pass** · A provably total bound on shortening common proofs is equivalent to the clock deadline. Enumerate the short G-proofs and race each F-proof search against a separator witness. In reverse, the bound detects extra theorems. The deadline uses §31d, and the exhibition equivalences use the picture and schedule of §§31d.3 and 31d.5.

**Decision** · Require total recognition on arbitrary conclusions and witness the estimate computation explicitly.

**Rereading · pass** · The two provability equivalences make the bounded proof test a separator, and racing that separator against a fragment proof recovers the bound and the deadline.

### 112 · 31d.8. Ask for the estimate first

**Pass** · The fixed point makes a short F-proof certify a completed estimate under the opposite axiom. Reconstruct its provability from a miss by first obtaining a G-proof, then splitting at d and on the axiom. Equation (30) handles refutations, while T-totality supplies the computation that F certifies.

**Decision** · Specify the numeral and the syntactic length bound verified in the fragment.

**Rereading · pass** · The bounded proof tests establish both diagonal requirements in T, and a miss and one completed estimate computation yield an F-proof by cases on the added axiom.

### 113 · 31d.9. A proof in its own allowance

**Check** · Use §31d.8’s length bound to force the sign from one admission, then join the certified tail and finite prefix and specialize cheaply by §22b. The final no-signal inference needs a reader provably exhausting both columns with finitely many checks per step. Specify that schedule so eventual fits imply later admissions.

**Decision** · Separate the internal prediction from the standard run. If the estimate fails to halt on one input, both unrestricted columns lose every standard proof from that point on under consistency.

**Rereading · pass** · The proof-length bound forces the first sign from any admission, and the finite miss certificate gives a uniform proof whose specializations eventually fit their allowances.

### 114 · 31d.10. How much work did the clock do?

**Pass** · Enumerate the fragment’s bounded totality proofs to reconstruct the dominating estimate, then apply §31d.9 to translate admissions. A repeated configuration would certify permanent silence and hence consistency by (11a). Count shorter binary records and replay from the stored index for sharpness. Handovers measure retained bits independently of replay cost.

**Decision** · State the internal bound and the exact extra condition for the unrestricted reader. Lamp nonrecurrence needs only consistency.

**Rereading · pass** · The fixed finite-fragment estimate eventually includes each certified program, the known miss supplies the search bound in T, and repetition would yield a proof of consistency, giving the sharp handover bound by counting binary records.

### 115 · 31d.11. How much must they remember to pass?

**Pass** · The deadline is equivalent to provable complete-state recurrence after corrections cease. Reset the §31d.6 programs after each turn, or race a repeat against exceeding the queried clock. The §31d end-extension preserves any finite pass cycle while forcing a correction, so stabilized plays need unbounded private state.

### 116 · 31d.12. May I decline the return?

**Pass** · Reserve the other h−1 distinct home successors to get the sharp 2m−h+1 bound. An alternating block and singleton excursions realize equality. The integer register makes indefinite avoidance reversible. In §31d.11 complete handovers determine continuations, so injectivity pulls any recurrence back across a strict correction, contradicting strict increase.

**Decision** · Link the cycle attaining the bound for every admissible state count.

**Rereading · pass** · Distinct home successors force the stated finite bound, the alternating cycle attains it, and the integer register gives an invertible trajectory that never returns.

### 117 · 31e. One error in common

**Pass** · Intersect the four-position error patterns to get one shared error after the switch, and twice the halting bit before it. Equation (32a) identifies the permanent switch, while §31b gives the uniform density and separated digits. Computability under a positive sign would certify the next required common error.

**Decision** · Fix the machine list and two indices. The theory itself must know that the list covers all machines.

**Rereading · pass** · The table gives each program one error per pair, and the eventual switch in the second program changes the common-error density from the separated halting-digit series to one quarter exactly when the original pair reaches the required error.

### 118 · 31f. Which exit did they use?

**Pass** · Eliminate the middle square’s voltages and diagonalize the square adjacency matrix to recover the exit laws and the depth recurrence. The total positive deviation from uniform is below an eighth, so quarter rounding gives the subset count and recovers §31e’s parity for shared exits.

### 119 · 31g. Where did the walker start?

**Pass** · Combine §31e’s common-error sets with the rotated exit law of §31f to recover the two affine means. Their ranges verify corner recovery after the switch, and the pre-switch cap and ninefold time bound verify finite certification under §24a. Rounding retains the switch, while the exact mean also encodes halting.

### 120 · 32. A clause boundary

**Pass** · The two clauses force z to copy unit j. A summary collision forces equal reported bits at a differing coordinate, yielding a witnessed miss. Equations (37), (30), and (32) turn its length and a refutation into the density bound and padded common error. The family’s explicit solver shows the limitation.

### 121 · 32a. Reads on either side of a cut

**Pass** · The cut bounds signed agreement on counted parity runs. Expand each truncated decision tree in low-degree monomials, multiply the arrival and continuation matrices entrywise, and project the orthogonal parity matrix onto their sum’s column space. Section 12d supplies the parity problem. Exact coverage is at most R/N.

### 122 · 32b. One bit kept for a later parity

**Check** · Section 32a bounds the exact probe distribution. Saving parity attains it by choosing the smaller support. The pinned CNF computes the same bit by recurrence. Specify the cut, states and budgets defining g in the solver application. The resulting miss supplies the SAT witness in (32). The circuit case uses certificates for both answers.

**Decision** · Fix the cut, state list and read limits before drawing the trial.

**Rereading · pass** · The parity mark attains the capped Hamming-ball bound at every probe budget, the pinned recurrence turns a wrong bit into a certified missed formula, and guarded witness clauses establish the stated NP and coNP equivalence.

### 123 · 32c. When the bit is written

**Pass** · Section 32b’s parity recurrence makes every unresolved pair flippable. Count one probe per pair plus one for each first-read one to recover the optimal mean, 3n/2. Copying before simulation changes early reads while preserving verification. Counting masks for each fixed u gives the zero-output fibre and the reversible record bound.

**Decision** · Require invertibility at delivery and charge retained elapsed time. A permutation at each step allows distinct starts to merge at different stopping times.

**Rereading · pass** · A reader can derive the certificate condition by flipping an unresolved pair, then verify the fair-probe bound, the read-timing example, and the zero-output record count.

### 124 · 32d. The time of the first answer

**Pass** · Extend the parity decision tree and use the odd threshold to force one undecided cell at each depth. Leading digits attain the resulting 15d/8 probe cost, and forcing B gives the stated clockless values. The table checks directly. Section 32e supplies the timed bounds. Signal-time conditioning can reveal the winner.

### 125 · 32e. One reading of the clock

**Pass** · Reconstruct the clock value from §32d’s decision tree, the padded signal schedule, and Bob’s threshold at 5d. Equality and the switch to 4d force the padding for a=7. The all-zero and all-one lower digits rule out early sign reads on the common leading-block prefix.

### 126 · 32f. Reading a sign first

**Pass** · The first-sign constraint and private clock price yield the stated values. Use §32d’s parity exposure to decouple R from X, then charge R at X=7 against §32e’s threshold. Match the two last-column signal times for equality. Randomizing the threshold purchase gives the price bound.

### 127 · 32g. One answer

**Pass** · Simulate signs with fair coins and complete the comparison to invoke §32d’s 15d/8 lower bound. When both products are read first, the last sign makes disagreement equiprobable, and disagreement forces comparison. This gives the 31d/8 minimum and wrong-cycle surcharge, yielding the sharp privacy cost a/16 by probing A first.

### 128 · 32h. One fixed formula

**Check** · Replaying Bob's bits gives a fixed miss. Suffix stripping gives padding monotonicity, and the verifier circuit for §30's miss bit gives either a decoded miss or the circuit formula itself. Specify that the trial search skips branches left incomplete by unit propagation, as the eighth disjunction in the example requires.

**Decision** · Keep an existing variable on restriction and require the trial to produce a total assignment.

**Rereading · pass** · The prefix runs give padding monotonicity, and the verified circuit witness or failed run on the circuit formula gives the required length-indexed miss in either branch.

### 129 · 32i. The first successful copy

**Pass** · From §32h, strip copies for monotonicity and use exhaustive input settings at the endpoint. Telescoping gives one jump per missed length, and the longer answer restricts to the shorter formula. Section 27 supplies the least missed length. Bob’s search is polynomial in the returned length for each fixed solver.

**Decision** · Specify polynomial-cost specialization and fix the auxiliary string.

**Rereading · pass** · The endpoint trial bound and monotonicity give exactly one change per missed length, and the bounded simulation verifies the dependence of Bob’s polynomial degree on Alice’s code.

### 130 · 32j. The weight of an unfinished word

**Pass** · Continuations from §32a suffice to list every history with large signed bias. Apply Walsh orthogonality to marginalize each block, estimate its weight with paired masks sharing a substitute history, and join surviving words. Two low-degree Cauchy bounds supply the threshold. The bias counts wrong answers negatively and excluded runs as zero.

**Decision** · Specify real-valued functions and sampling access.

**Rereading · pass** · Orthogonality gives the block weights, the shared samples estimate them, and the read bounds imply that every history above the correlation threshold survives all joins.

### 131 · 32k. A list from the continuation

**Pass** · Interpolate the continuation on low-weight histories, then use field masks to isolate characters and test span membership along §32j’s block joins. The §32a rank bound caps each affine one-read class, and a coset construction attains the mark minimum. Omission supplies a tested mask where a restriction or correctness fails.

**Decision** · Separate the indexed oracle from the work charged. The affine set contains the actual fibre.

**Rereading · pass** · Interpolation puts every exact row in the continuation span, the powering masks preserve the independence needed for block joins, and the affine mark bound is attained by the coset construction.

### 132 · 32l. One assignment

**Pass** · The single jump in §32i gives one Walsh coefficient, and prefix weights telescope. Use §32j to list heavy witnesses and §32h to check them. The three assignments defeat separate parity checks. Conditioning each binary gate on its first input proves pair consistency suffices for linear tables, while triples enforce linearity.

### 133 · 32m. The third question

**Pass** · Pairwise witness consistency allows every satisfying Fourier coefficient to vanish. Reconstruct by adding the local rank images, canceling singleton against edge contributions, and counting six orders per edge or triangle in the parity test. The affine wire lift uses the special verifier for §32h. Three questions can expose inconsistency.

### 134 · 32n. The unfinished strings

**Pass** · Count completed depth-d prefixes by flooring each output mass, then realize the bounds with binary-expansion leaves. Odd numerators give bit width one, while distinct words force full depth. Sections 32o–32p supply bounded traversal, bucket packing, and threshold tests. Forgetting the word changes the benchmark and the computational requirement.

### 135 · 32o. Addresses for the words

**Pass** · For §32n’s exact word law, the sampler’s bounded unfinished tree decides satisfiability. Conversely, expand the centred load moment, union-bound over buckets, and use polynomial-hierarchy collapse to search for a balanced map. Interleaving bucket ranks produces distinct addresses in a prefix of length at most twice the word count.

### 136 · 32p. The second toss

**Pass** · Using §32n’s prefix capacities, four simulations distinguish one unfinished prefix from at least two, and selector padding converts the test into counting by bisection. Unused bits make the threshold gaps larger than the address error. The occupied-address example shows that near-optimal mean can coexist with exponentially inflated depth counts.

### 137 · 32q. One address

**Pass** · At depth h+1 the equality test leaves all prefixes 1x undecided, whereas §32n’s law needs only two. Inspect addresses zero and one, then challenge a missed accepting word via its encoder. The clocked construction from §32o reduces a violation to a bounded SAT miss for §22.

**Decision** · Give all three programs the circuit explicitly.

**Rereading · pass** · The equality example gives the stated unfinished count and both reductions preserve the claimed obligation by using the first two addresses and clock-bounded satisfiability tests.

### 138 · 32r. The blank leaves

**Pass** · An additive polynomial allowance in unfinished vertices is equivalent to polynomial-time exact counting. Count leaves by subtracting occupied labels, then use padded satisfiability to make prefix searches for blank leaves efficient. Summing their address weights and rounding recovers the count. The minima and padding come from §§32n and 32p.

### 139 · 32s. Relative error

**Pass** · Under §32n’s exact word law, §32o gives SAT and §32r lists blanks by depth. The sixth blank removes three blocks from the preceding width bound, yielding the relative upper estimate. Conversely, finer prefix counts fit into nested integer intervals, yielding the sampler. Both constructions check out.

### 140 · 32t. The precision of the count

**Pass** · Samplers and deterministic counts match at the stated precision and tolerate polynomial width and variation allowances. Pad prefix circuits with zero-constrained inputs for §32s, then use §32r’s rounding and prefix search with the adjusted leaf threshold. Subunit count intervals explain the exact-count consequences.

**Decision** · Keep the general padding estimate and give the truncation proof once.

**Rereading · pass** · The width test and leaf threshold recover the stated count estimate, and padding makes the prefix estimates sufficiently precise for the converse.

### 141 · 32u. Counting the image

**Pass** · Padding makes the §32t integer estimate exact below the cutoff. To recover truncated counts from restricted exact counts, hash accepting inputs injectively into twice the cutoff exponent and pad the image circuit. The §32o moment bound and truncated bucket tests recover the estimate. Whether P=NP supplies restricted counting remains open.

### 142 · 33. Testing a proposed state count

**Check** · The §27 delay forces a finite first miss b, yielding either a miss of w or s+1 distinguishable prefixes by §31. The listed zero checks cover only lengths b−s through b−1. Have the verifier also check all shorter lengths so the certificate establishes agreement is required through b.

**Decision** · Check all lengths below the reported mark so the certificate verifies that the prefix of required agreement extends that far.

**Rereading · pass** · The delayed solver forces a finite first miss, and testing all shorter lengths certifies the distinct states whenever that miss is at or above the proposed count.

### 143 · 34. A clock on the reduced formula

**Check** · Idempotence gives both runs the same gate, so a miss projects to a core and §33’s early miss is exactly an early core miss by w. In the §35 construction, explicitly require the suffix variables to be absent from the retained prefix. Otherwise erasure can prevent witness lifting.

**Decision** · Require fresh suffix variables and select the erasure that leaves the later pair fixed.

**Rereading · pass** · Idempotence makes the clock test identical on a formula and its core, so projection preserves a miss and the first missed core is governed by the first failure of w or the first core at the cutoff.

### 144 · 35. Random signs with a fixed return

**Pass** · Prefix XORs biject even sign words with closed path assignments and give the stated Gray order. Fixing adaptive replies leaves an affine fiber, so a fixed output succeeds on at most one word. The earlier density bound turns a kernel perturbation into a length and payment-density certificate.

**Decision** · Use fresh path variables, including when closing the last sign.

**Rereading · pass** · The Gray order changes two signs at each step, and the adaptive transcript fixes an affine fiber on which a printed assignment can succeed at most once, yielding both miss bounds.

### 145 · 36. The cost of choosing a trial

**Pass** · Enumerate the balanced bet orders with a running stake-minus-profit maximum to recover the 60-unit peak. For the half-table, eliminate a possible success per distinct successful call, or sum the geometric waiting time for independent draws. Section 35 supplies the path witnesses, while (32) transfers misses without changing the graph answer.

**Decision** · Drop a comparison with random pair tables that supplied no step in the proof.

**Rereading · pass** · Enumerating the 252 orders confirms the finish and capital figures, and the fixed success count, unique path assignments, and copy symmetry justify the remaining claims.

### 146 · 36a. One more

**Pass** · Backward stake requirements reproduce both rows, and the deterministic all-success transcript fixes the trial table. Using §22l’s finite miss test, the assumed embedding fixes the stopping time and quoted price but moves the final rise earlier. Its iterates give arbitrarily many remaining payments, while waiting through the last costs more than all payments.

**Decision** · Preserve bounded checks of complete computations without assuming elementarity.

**Rereading · pass** · The continuation counts and cash requirements match enumeration, the fixed trial table realizes the scripted successes, and the embedding gives distinct later rises and the stated fee bound under the open model hypothesis.

### 147 · 37. One distribution for the short solvers

**Check** · The union bound forces a majority-weight miss, and repeated halving gives the uniform-slot guarantee. Label the four-edge example a standalone payoff table because §34 strips these terminal paths from cores. The common-core miss equivalence uses (30) and witness lifting, leaving exclusion of a finite cover from the refutation open.

**Decision** · Distinguish the eight-word demonstration of the weighting rule from the use of cores.

**Rereading · pass** · The union bound forces a formula that defeats more than half the current weight, the weight calculation yields the stated miss rate, and the solver that tries the whole list establishes the equivalence via core lifting.

### 148 · 38. A bit forced by the clauses

**Pass** · Append the predicted units to preserve satisfiability until the first wrong forced choice, and flip its encoded answer with XOR. Conditioning the Hamming distances on c gives excess equal to the satisfying fraction. The XOR suffix survives §34’s reduction, and positive excess encodes precisely the miss required in §22.

### 149 · 38a. Newton's method on the return triangle

**Pass** · Differentiate the triangle excess to recover the half-angle and negative-cube updates. Match §38’s side lengths and count the chain’s unique model after each clause deletion to recover the smallest positive launch. The shrinking orbit makes launch the decisive reading for both receiver thresholds.

### 150 · 38b. One stopping time or all of them

**Pass** · Reconstruct the exact single-output counts by Eisenstein for the cosine iteration and sign changes for the nested radical, recovering each inner root from the output. No snag arose. Section 38c supplies the quadratic joint lower bound. Inverting the quarter midpoint locates the crossing and shows how rounding removes the growing output burden.

**Decision** · Replace reliance on a resultant calculation with an argument about the two towers and embeddings.

**Rereading · pass** · The field degrees justify the exact root counts, the next section supplies the quadratic lower bound, and the inverse recurrence verifies the rounding threshold.

### 151 · 38c. How many square roots can be shared?

**Pass** · With the recurrence and operation count from §38b, isolate a prime above 2N in the conjugate product of second radicands, then use independent sign changes at each later layer. Petrow’s prime sums leave linearly many eligible rows, yielding a quadratic degree exponent even with first roots free.

### 152 · 38d. Which errors count?

**Pass** · Given the satisfying-assignment count from §38, Chebyshev alternation gives the interval optimum. The second extremum misses the integer grid by algebraic integrality, so interpolating the remaining extreme signs yields a strict improvement. Discrete alternation and Lagrange weights give the exact grid charge. The cost of obtaining the count is separate.

### 153 · 39. The two runs on the same restriction

**Pass** · Run the finite solver list on both XOR encodings from (45). A verified assignment would preserve satisfiability, so the first loss witnesses a common miss, while a universal solver in the list rules one out. Complementary reports can both be wrong, and §24 transfers the loss to graph bits.

### 154 · 40. The oracle in the sentence

**Pass** · TQBF gives ordinary SAT search for every R. Almost surely the tagged oracle separates P from NP. Reconstruct (46) by subtracting the probability all rows are unmarked from the probability the inspected rows and final guess are unmarked. Fresh lengths support iteration. Equation (30) supplies the fixed-enumeration analogy.

**Decision** · Give explicit polynomial-length oracle addresses.

**Rereading · pass** · Granting full rows yields the stated miss bound, the four-row counts agree with it and with the one-bit optimum, and choosing each new length beyond the earlier tests preserves the conditional bound.

### 155 · 41. The fixed graph language under both oracles

**Check** · Equation (47) follows from §7’s clock diagonal, §40’s oracle construction, and exhaustive majority simulation after fixing a high-density cylinder. Clarify “In T” by coding almost-sure failure as arbitrarily small rational measures of finite correctness events for each machine. Separate graph errors still leave the ordinary SAT-search implication open.

**Decision** · Express the null event by rational bounds on finite tests. Require a verified assignment only on satisfiable pairs.

**Rereading · pass** · The binary clock gives the required diagonal disagreements, and the finite conditioning argument justifies both graph-language entries while leaving the ordinary SAT implication open.

### 156 · 42. One added edge

**Pass** · Failure of polynomial SAT search is equivalent to an edge insertion drop for every sufficiently large clock prefix. Reconstruct the monotone closure from bare cliques, then use the square-order padding to recover CLIQUE if a prefix has no drop. By §39, each drop certifies misses on both calls.

### 157 · 43. How many edges can be added to the clique?

**Pass** · Every drop in (49) requires enough added edges to defeat the bounded deletion search. Keep a known clique alive by branching on nonedge endpoints, then charge each eligible outsider at least k−1 incidences. The verified witnesses extend to both calls in (45). The triangle example exceeds the cap for just one solver.

### 158 · 44. Which absent edges enter a clique test?

**Pass** · Randomly deleting positions preserves a width-r accepting trace with probability at least (1-p)^d p^r. Averaging the cited monotone lower bound therefore gives (50). Section 43 preserves acceptance after each single insertion, even when that insertion kills a chosen trace. No local snag. The chooser-drop derivation remains open.

### 159 · 45. The last Ramsey layer

**Pass** · Separation is equivalent to homogeneous deletion families of every finite depth. Minimize a common miss by deleting up to r edges at a time, then thin the surviving excess edges by successive finite Ramsey applications. §43 guarantees room for thinning, and depth one recovers §42. One solver handles every immediate predecessor.

### 160 · 46. A clique test after a vertex deletion

**Pass** · Follow the accepting deletions to a terminal graph. The theta sandwich forces it either to equal the surviving clique or to have neither witness required by §42. The §48 example has theta 0.000388 below threshold, so the parity perturbation explains why coarse accuracy permits duplicate vertices at termination.

### 161 · 47. Orders fixed before the graph

**Pass** · With §46’s cutoff, an intact pentagon lets the scan delete a triangle vertex, while a broken one makes that deletion fail. Multiply the per-copy success probabilities, then union-bound over fixed orders. The three pair-deletion counts follow by the same cutoff comparisons and distinguish the clique on every labelling.

### 162 · 47a. Two possible triangles

**Pass** · Using §46 and the pentagon value from §47, classify each deletion by whether it preserves a triangle or whole pentagon. Count nonempty deletions in each pentagon and choose which candidate triangle to break. Uniform relabelling makes the indistinguishable first discards yield optimal errors of 1/18 and 1/9.

**Decision** · Withhold the instantiated programs before the discard.

**Rereading · pass** · The triangle and pentagon survival conditions give the stated separating-set counts, and uniform hidden labels make the ambiguous first discards occur with the stated probabilities under either observation rule.

### 163 · 48. How many deletions give the same answer?

**Pass** · Each emptied clone class costs 14h deletions, so 19h intact pentagons still certify acceptance by §47’s theta join rule and §46’s cutoff. The first 7h² discards therefore depend only on the random tape. Uniform labels give the hypergeometric bound, and a union bound handles multiple procedures.

### 164 · 48a. The first discarded label

**Pass** · Section 48’s pentagons force every initial trial to pass. Deleting x erases the differing edge, while the two searchers separate by clique preservation and the final colouring bound. Uniform discards give minimax error 1/(2n), with only an infimum under bounded fair bits.

**Decision** · Specify who knows the role labels before the trial.

**Rereading · pass** · The surviving pentagons force identical trial answers, the two searchers separate the original graphs, and the disclosed record loses exactly the edge choice when the discarded label is x, giving the stated minimax bound.

### 165 · 49. Exchanges in a terminal set

**Pass** · Collapse occupied types as in §48 and multiply by the conjugate to bound every quarter-midpoint gap, certifying the §46 approximation. Pack nine full pentagons per Pell part, distribute the edge and singleton counts among the remaining slots, and complete one edge. Adding clique parts preserves terminality and gives the sharp deficit scale.

### 166 · 49a. When does the next value fit?

**Pass** · The exact minimum deficit stays constant between successive Pell fitting thresholds. Build each threshold witness with full pentagons and integer contributions, then pad by clique parts. Using §49's score and cutoff, divide any better candidate by the current Pell unit. Odd parity forces the next threshold.

### 167 · 50. Recovering the clique from the exchanges

**Pass** · Using §§48–49, count sampled types in a terminal set and bound clique marks by sampled clique vertices and sparsely represented parts. Transitivity gives the two marking probabilities, and Hoeffding yields recovery in the stated query bound. No snag found. The all-labellings union bound gives a schedule’s existence, leaving efficient construction open.

**Decision** · Answer the schedule question using the revised construction for all sufficiently large sizes. The exchange queries remain adaptive.

**Rereading · pass** · The one-exchange rule and partwise value bounds give the stated marking gaps, and the quarter threshold gives the claimed recovery probability and query count.

### 168 · Conclusion

**Check** · The conclusion recasts mathematical incompleteness as a source of surprise open to everyone. Follow the mountain image into the circus, then read the author’s reliance on fallible robots as a personal example. The first copy snag is “don’t need do”. The reader suggests adding “to” before “do.” No technical prerequisite.

**Decision** · Retain the author’s own closing prose. The suggested insertion is a copy edit for the author.

### 169 · The Holy Spirit

**Pass** · Mitchell's epigraph makes the wish to share a transformative view vivid. The teacher portraits show what the author has received, and the turn toward the reader makes the book an act of repayment. No snag or mathematical prerequisite. The closing distinction is between passing something on and making someone act.

### 170 · Sources

**Pass** · The sources connect examples and imported results to precise equations, theorem numbers, and notebook sections. To reproduce the ruler count, use (1) to fix endpoints at 0 and 17, then test every four-element interior subset in the linked script. The noisy partial-digest citation has a distinct input hypothesis.

## Reading forward

Twelve Astra readers worked from the [171 pages at 6d02428](https://github.com/Protonk/Martingale/blob/6d024286e6239098ee8e08f64496478a7c928043/paper/the-masters-tools.md). Page numbers here refer to that later edition. Two teams of six each read the book in order, changing readers after pages 28, 56, 88, 117 and 142. The next reader inherited the team's observations and could look back at any page reached. One team recorded an observation before each page turn. The other paused at the ends of 39 groups of three to five pages. The reading tool withheld later text until the observation was in.

The handovers cost something. A successor could recover a definition but might never know to look for a doubt that the previous reader left unrecorded. The comparisons below concern these two readings. They cannot tell us how much of a difference to attribute to the size of the group.

| Page | What happened | Decision |
|---|---|---|
| 9 | Both readers could distinguish the starting marks by timing the tick within the second payment. | Give the receiver the reports in order without their times. |
| 12 | Both readers distinguished the author's belief from the §7 theorem. Here they had to decide what (11) would still have to do. | Move the sentence about the open question from §11 to the point of transfer. |
| 46 | One reader went back nineteen pages for the ports. The other hesitated over whether a diagonal could enter the sample. | Restore the three names and specify the arc each sampled cover must use. |
| 62 | The page reader met a restriction on answers depending on a program before meeting the program. | Put the replacement of the refutation after the test for a miss. |
| 95–96 | One reader wondered what the inverse branches were doing here. The next page supplied the two swaps on witnesses. | Leave the interval of doubt. |
| 126 | One reader had to locate Alice's extra reads in the numerator. The other wanted to know which row made them compulsory. | Give those reads a term of their own and identify the row. |
| 169 | Symmetry of the graph alone might leave a numerical routine free to use the labels. | Recall why the approximation may change while the bit stays fixed. |
