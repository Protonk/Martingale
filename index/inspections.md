# What an entry can get wrong

These inspections accompany [the subject index](README.md). The IDs in parentheses are searchable with `python3 index/verify_index.py --trace ID`. The [finite checks](inspect_math.py) run with `make check-index`. Where a reading of a source or a limiting argument is needed, the calculation covers only the stated finite or algebraic step.

## Two wrong answers that agree

**The proprietor's counts, §31d.1** (`g-two`, `g-errors`). Pay two dollars with two tickets in play. Before and after the first departure the counts are 2 and 1. At the last payment they are 1 and 0. Subtraction already gave the right answer the first time. Either of the earlier counts, used alone to recover the number of payments, gives the wrong number.

The check seats each ticket, removes it on its appointed payment and compares the two head counts separately with the book's formulas. For powers of two through 16, all caps from one to the number of tickets, all possible last payments and every reading through that payment, 775 of 961 readings are early. All 775 would pass a check of the difference alone. These are counts of test cases. They imply no distribution on payment histories. The example checks the arithmetic in the hypothetical game and supplies no model of it.

**A forced bit, §§38–39** (`var-two`, `dual-x`). For each forced bit the correct pair is that bit and its complement. Among the eight combinations of a forced bit and two reported bits, four pass the test for a change of sign. In two of those four both reports are wrong. The individual reference answers matter. In §35 the failed edges are likewise visible even when the path reaches the right endpoint (`cancel-path`). This link is a comparison.

## What was received?

**The two performances, §§12c and 31d.4** (`r-public`, `rows-who`, `r-ring`, `r-challenge`). Read the moves from the actual Markdown table, with A initially standing and B a strict improvement. The standing formulas after the three turns are A, B, B in the first performance and B, B, B in the second. The verifier gave the first correction in performance I, the builder in II. Both left one correction, the same multiset of author–formula pairs and B standing.

Asking which replies now improve B gives one answer row on these two histories. Also asking who corrected A gives two. One extra bit would suffice for that question on these histories. The use of §12c is an indexer's comparison. [Smith, pp. 172–173](https://www.asanet.org/wp-content/uploads/savvy/documents/spq/Smith_2008_SPQ_Snap.pdf#page=18) supplies the practice in the ring. The book supplies the strict mathematical test. The word in §22n merely describes receiving a proof (`!r-idiom`). Conversely, §22s explains how to recover the record from the stage without using the word (`r-trace`).

**A gap in the list, §§31d.4–31d.5** (`rank-finite`, `rank-rise`). Suppose the least successful clocks on two formulas are 1 and 3. For a list containing just 0 and 3 both formulas are missed by exactly the listed clock 0. With all exponents admitted the second formula defeats two further clocks. A rise from u to v counts on a finite list precisely when the list meets the half-open interval [u,v). This is the test in [the Lean development](../formal/Communication.lean#L1065). We checked every subset of the five labels 0 through 4 and all pairs of ranks from 0 through 5. The ranks are test data. We claim no particular SAT formulas realizing them.

**An erased head, §§12c and 35** (`rows-tail`, `rows-paper`). In [What a Return Remembers, §§2–3](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md#3-stop-before-hearing-the-question), preserving a reading and choosing a continuation are different operations. We evaluated each of the 255 heads with positive digits and sum from one to eight, allowing a final 1. Applied to the two tails 0 and 1/2, the maps give integer readings after scaling. At sum two the heads (2) and (1,1) both stop at 4 and continue to 3 and 5 respectively. For each sum S the first S−1 bits of the continued readings cover all patterns exactly once. The check also compares the signed change on every head to the parity of its length.

## A correct page can contain a false claim

**Rabung and Hyland, §36** (`bet-count`, `bet-inv`, `dual-bet`). Three claims require three decisions about the same paper.

* [Page 269](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=7) and [Figure 3](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=8) disagree. Starting at length five, a win removes two entries if available and a loss adds one. Counting only paths still alive, 31 finish on bet nine by erasing a singleton. Another 83 have length two then and finish if bet ten is a win. The book already corrects the prose.
* [Page 272](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=10) gives two ten-bet examples. Replaying the stakes in order, the maximum of stake minus accumulated profit before each bet is 6 for WWLLWLLWLW and 57 for WLWLLLLWWW. Both finish with profit 15. The book uses these examples. The 59-unit question is its own further experiment.
* The expectation on that same page omits the overshoot on a singleton. The [working note](../notes/getting-up.md#what-the-last-bet-erased) treats it. There is deliberately no locator for that expectation under §36.

One finite check of the third decision needs no stopping theorem. Let D be the number of bets with unlimited credit. Start all the probability at length five. From each positive length move 9/19 of its mass down two and 10/19 up one, removing mass that reaches zero or less. Just before bet j+1 the surviving mass is the probability that D exceeds j. Summing the first 35 masses as exact fractions gives

$$
    E[\min(D,35)] = \sum_{j=0}^{34}\Pr(D>j)
    \simeq 11.897362 > 95/8.
$$

Truncation can only lower the mean. Even that lower bound contradicts the published value. Separately the check verifies the algebra at −3/5 in the note, including the missing probability 1263/3125 and corrected mean 40109/3125. The note proves the passage to the limit.

**Three other corrections already in the book.** The cited steps were checked against the linked versions. These checks do not extend to the rest of the articles.

| Entry | Passage | Independent reason |
|---|---|---|
| `dual-tp`, §9a | [Becher, Heiber and Slaman, Definition 4.7 and Lemma 4.8](https://arxiv.org/pdf/1311.0335#page=7) | Equal pieces of relative length 2 to the power −q require 2 to the power q pieces to cover the interval. The count printed in the definition is q. |
| `dual-ban`, §31a | [Downey, Jockusch and Schupp, Lemma 5.3, p. 26](https://homepages.ecs.vuw.ac.nz/~downey/publications/DensityCE_JML.pdf#page=26) | A subsequence gives one inequality. Each intervening density is at least the smaller endpoint density. The endpoint indices tend to infinity, giving the reverse inequality. The final display repeats the first direction. |
| `dual-wheel`, §49 | [Brocot, Kirk translation, Table 8, p. 7](https://www.hsn161.com/HSN/BrocotByKirk.pdf#page=6) | Adding (191,23) to (1802,217) gives (1993,240). The signed error 23p−191q remains −1. For the printed (1883,240) it is −2531. |

## A name can survive a change of meaning

**R and G, §§22a, 31d and 31d.2–31d.7** (`theory-r`, `theory-sign`, `theory-back`, `theory-frag`, `proof-who`). At p. 63, $R=F+\theta$. On p. 107 the gambler works in $R=T+E_+$. That theory proves $\neg\theta$ by §7 and even proves the inconsistency of the earlier R by (30). On p. 108 the earlier theory returns as $G=F+\theta$. The proposed certifying fragment called G on p. 102 is called U when the machine needs it on p. 111. Reading the same letter throughout would put the wrong theory in the proof search. The local definitions support the argument. The question key now checks the two changes separately.

**The unit of a clock, §§22f–22g** (`fixed-exp`, `fixed-index`). In the first test k is an exponent on the fixed Levin search. In the second it bounds indices of graph deciders. Failure of the second test requires a counterexample to each candidate. Nesting survives the change and the form of a witness changes.

**Same title, different contribution** (`dual-land`, `sg-lands`, `sg-limited`, `clock-land`). My first index draft assigned the graph move of §19 to *Landfall*. [The collection, pp. 75–76](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=75) gives Dido the order specifying which box she can correct. The graph move is made here. The same collection supplies the signed end in §16 on pp. 85–86. The [nine-page paper, p. 6](../references/papers/landfall.pdf#page=6) is the source about choosing when to signal in §32d. The attribution error was in the index draft.

**Same operation, different cost** (`rad-log`, `theta-natural`, `pay-log`). The cue “natural logarithm” retrieved both a free calculator key in §38c.1 and a trial count in §50. The question key now asks for the role. In §31b the replay budget is the floor of the binary logarithm. Even the bit length of a positive input would be one too large.

**Two hypotheses from one preprint** (`sig-shared`, `rad-s`). The shared-field argument of §16c.1 assumes the complete axiomatization and consistency. The square-root lower bound of §38c.1 uses the real case of Schanuel's conjecture. The [edition record](../SOURCES.md#public-editions) distinguishes Corollary 1.4 and Theorem 1.1. The checks here leave both assumptions in place.

## Where three readers looked first

Three fresh sessions of the same model received the same [seven questions](questions.psv) in different orders. Each recorded a lookup term before seeing the [index at 55e5a43](https://github.com/Protonk/Martingale/blob/55e5a4386c6e0b1b42ac106d76ddae0b5c001100/output/pdf/the-masters-tools-index.pdf). Each then saw the entire index as extracted text, with no access to the book. All three chose the intended page first on every question. The last column gives their alternatives in reader order. A dash means the reader offered none.

| Question | A | B | C | First page | Alternatives A / B / C |
|---|---|---|---|---:|---|
| 1 | consistency | consistency | consistency | 12 | — / — / — |
| 2 | one-way communication | one-way communication | one-way communication | 22 | 121 / 122 / 121 |
| 3 | parity | nonstandard integers | nonstandard integers | 54 | — / — / — |
| 4 | pairwise consistency | parity queries | pairwise consistency | 134 | 133 / — / 133 |
| 5 | membership queries | membership queries | query complexity | 146 | 132 / 132 / 132 |
| 6 | minimax approximation | minimax approximation | minimax approximation | 154 | — / — / — |
| 7 | lower density | lower density | computable density | 99 | — / — / — |

These are observations about that edition. The question key tests the revised entries. Where the readers supplied no alternative, the editor chose a passage to check against. A page choice after scanning all the columns leaves open how a reader following just the first heading would fare.

**The direction of the message** (`close-message`). Fix the public receipt. The sender knows the row and sends one symbol before learning the column. The number of symbols required is the number of distinct rows, or its base-two logarithm rounded up in fixed-width bits. Compare [Klauck, Fact 2.7](https://arxiv.org/pdf/cs/0111062#page=5). Section 32 gives the Index instance. Section 32a permits further reads. Section 12c gives the general calculation without them.

**A query and a task** (`bet-member`). In §36, given the word, the two possible paths are known and distinct. One call reveals exactly whether the word belongs to the success set, and that bit suffices to reconstruct the reply. This is a [membership query in Angluin's sense, p. 329](https://homepages.math.uic.edu/~lreyzin/papers/angluin88.pdf#page=11). The examiner needs one nonmember. Section 32k constructs a list of candidates from a continuation. All three readers gave that page as their second choice.

**Where the third answer comes from** (`parity-pairs`, `parity-third`). In §32l a linear table determines the answer at the sum of two masks by the first two answers. In §32m choose first coordinates of adjacent pairs. Both singletons and their sum lie in the chosen set, giving three negative signs. A single word would give a positive product. Every two of these answers still have a common witness.

## Reopening a decision

For a new doubt, record the question, ID, exact source and version, the local test, and every use found in the text. Make the smallest example that distinguishes the alternatives. Keep the case open if the test does not decide it. Record the repair where the error occurred and check the other uses again. A green check of the PDF alone cannot close a mathematical question.
