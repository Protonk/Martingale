# Proof and formalization review

The [page readings](page-readings.md) start from [21e8508](https://github.com/Protonk/Martingale/tree/21e850841f709a57a0575170af8e972f61f53e9c). The questions below came from adversarial readings across section boundaries. Twelve overlapping assignments covered the argument, with an additional review of the schedule and three reviews of the formal evidence. Some readers took two adjacent assignments. All page references also work in the revised edition.

**The central result survives.** Assuming consistency, the proof search in §7 never changes the standard language. A proof of either sign would cause exactly the change refuting it. The two requirements on proof order in (25) remain separate and open. See [STATUS](../STATUS.md) for the quantifiers and [CHECKS](../CHECKS.md) for the evidence.

## What the referees tried to break

| Pages | Test and outcome |
|---|---|
| 4–18 | Allow coincident ruler marks. Counting occupied sites makes the lower bound on the root limit fail. Restrict the minimum in §4 to rulers without coincidences. In §3 keep both merged marks when counting distances. |
| 18–31 | Try the census conclusion on arbitrary digraphs. Only the stated regular class was enumerated. The two thirteen-vertex graphs give the upper bound independently. |
| 30–49 | Count a placement with two joining paths twice in §12i.8. The one spare arc must meet exactly one of the other two named vertices to have nonzero weight, which excludes the second joining path. |
| 49–65 | Ask whether the strictly increasing retiming can be implemented on a machine. A diagonal schedule defeats every machine. The proof uses only order on the record. |
| 64–77 | Put a spurious sign before an otherwise complete enumeration. The receiver needs provable correctness as well as completeness. The finite table in §22g also needs the negative sign. |
| 76–89 | Give a surviving program a nonstandard code. The round simulation in §10 now supplies the exponent uniformly. The two-step criterion in §22y proves existence of a chain, without prescribing its top. |
| 88–103 | Move the finite query bound outside the theory. The extraction proof in §25 needs a proof of its existence inside the theory. The extractor never requests its numerical value. |
| 101–116 | Delay an estimate forever on a single input. This distinguishes actual proofs from a proof in the theory of their existence. The nonrecurrence argument survives. |
| 116–130 | Make the machine list complete only on standard inputs. This spoils the halting-set argument where the sign occurs. Reversible local steps can also lose information at a variable stopping time. |
| 129–144 | Charge a whole continuation as one operation. State count alone says nothing about its running time. The bound counts oracle calls and work outside them. |
| 143–156 | Replace the signed-path erasure by an arbitrary idempotent reduction. It might also strip the last gadget in (45). The application now specifies the erasure, its private variables and the satisfiability premise. |
| 154–170 | Reveal the searchers’ first planned deletions too soon. The examiner could choose the separating deletion. The revised fixed-order construction survives the earlier bucket counterexamples. |

## Three counterexamples worth keeping

**What counts as a mark?** In §4 allow multiplicities and charge only the number of occupied sites. For each of $2m$ distinct primes $p$ choose a factor $p+z$ or $1+pz$. The product has positive coefficients on $0,\ldots,2m$. Its roots identify the choices. Its autocorrelation and total multiplicity are independent of the choices, so even the count of zero distances agrees. There are $4^m$ realizations on just $2m+1$ sites. Under this reading the limit would be one.

**Who can emit at the new time?** Number emissions from zero. At the $i$th emission at step $t$, put $h(t)=2t+1$ if machine $i$ emits at step $2t$, and $2t$ otherwise. Use $2t$ on silent steps. Bounded simulation proves totality and strict increase. No other event can land at $2t$. Machine $i$ disagrees with the proposed stream there in either case. The order tests in (25) survive every such relabelling.

**What does an enumeration cover?** Modify the ordinary machine list at index $i$ to loop if a contradiction has been found by step $i$. Under consistency the standard list is unchanged. In a model with a first positive sign, only finitely many indices could halt. The separated digits in §31e would no longer suffice for noncomputability in that model. The book now uses a list whose coverage is provable in the theory.

## Two places where the answer changed

**Pp. 113–114.** The delayed comparison in the theory remains valid. For a standard reader at clock zero, assume consistency. A shortest extension proof has length $a$. An unrestricted base proof at index $n$ exists exactly when the estimate finishes on every input through $n+a$. Sufficiency follows by building the proof with the shortest witness. For necessity any base proof of length $c$ must pass the bounded readiness test. Otherwise the base theory certifies the failure, giving a proof of the forbidden sign. Readiness uses an extension proof of length at least $a$. Thus a single hung computation blocks a whole tail. The identity estimate makes all unrestricted proofs available. Neither case permits an actual admission within its own allowance.

**P. 167.** The [fixed orders](../references/calculations/theta/fixed-order-schedule.md) answer §50 affirmatively for $h\ge10^6$. Take all labels in every trial. For a good part, all classes survive the first group and the clique disappears. The [earlier counterexamples](../references/calculations/theta/distinguishing-continuations.md) let whole classes disappear here. The revision charges each affected part to $B$. If the excess at the last group exceeded $\delta=\sqrt5-2$, any full pentagon left would have to meet that group in every class. The score would be at most $40h+\delta F+2B$, below cutoff on the stated event. This argument permits several losses in one damaged part.

The [expander estimate, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65) uses eight moves. Take eight additional stay choices and record a line every 1,024 steps. Replacing one transition at a time by averaging bounds the error without assuming independence. The [interval check](../experiments/turnpike.py#L2131) gives lower and upper marking fractions above 0.3535 and below 0.01161 respectively. The schedule has $O(n)$ entries with multiplicity. Its constant makes printing it impractical. Only the sets and orders are fixed. The oracle answers still determine the terminal sets.

## What now runs through Lean

The [local library](../formal/Communication.lean) builds and replays with the pinned dial. The Python checks remain as small reproducible examples.

| Section | Result and boundary |
|---|---|
| §6a | Brocot denominators encode a unique stroke history, every positive coprime pair occurs and the whole sum record leaves only the mirror ambiguity. One further left stroke separates equal-sum pairs. The totient formula is on paper. |
| §§31d.1–2 | Exact ticket counts and cancellation for arbitrary finite sizes. A bijection counts surviving toss strings and gives the strict half threshold. The halting-probability limit and its interpretation still require the argument in the text. |
| §§31d.8–10 | Completion is now a separate premise. The global and single-index criteria use the finite certification, proof construction and scheduling rules. The diagonal lemma, coding costs and reflection for the actual fragments remain external to these declarations. |
| §31d.12 | The cycle word attains the upper bound at every allowed size. Positions serve as labelled states. A strict rise rules out recurrence for an injective evolution with a monotone reading. |

## Where to formalize next

**First priority, the finite proof in §12i.15.** It feeds the two message bounds that follow. For each of the 105 pairings keep the pairing edges distinct even when parallel. On the 16-vertex core maximize the number of these edges used by a Hamilton cycle. The independent Sage check found either four or no cycle. The orientations split into 57 neither and 24 in each one-sided case. Prove the contraction and expansion first. The symbolic check can use five integers per edge, the constant and four coefficients of the lengths. On the 32 occurrences follow each marked incidence to the next mark in both directions. In 768 differences the length coefficients vanish. Each signed singleton occurs 80 times and each permitted two-entry pattern 16 times. This gives targets for a kernel-checked certificate, in place of testing the expression at five lengths.

**Largest remaining trust assumption, §§12a–i.** Verify the row recurrence for a placement with reserved columns, diagonals and deletions. Then separate checking a graph from covering an isomorphism class. The [census](../experiments/cover_census.cpp) compares entire profiles and sorted decks. Its input stream must cover the connected supports. A second count can detect omissions. Let $A_n$ count labelled simple loopless digraphs with two arcs in and out, with $A_0=1$. Fill rows with pairs of distinct off-diagonal columns, each with capacity two. For the connected count subtract the component through the first label,
$$
 C_n=A_n-\sum_{i=1}^{n-1}\binom{n-1}{i-1}C_i A_{n-i}.
$$
A separate computation gave $C_{12}=2\,714\,247\,736\,061\,400$. Compare this to the sum of $12!$ divided by each automorphism group order only after checking both group orders and pairwise inequivalence. The full census was not rerun for this review.

**Most reusable outside work, §12c.** [Landfall’s pinned Arithmetic library](https://github.com/Protonk/landfall/tree/0ae637a90ae33828bc557e74b4085e2343cd1427/formal/Arithmetic) uses the same Lean and Mathlib versions. Start with ContinuationMenu, ParityMenu, ParityScan and the five Continuation modules Frame, FirstGap, CompleteRecord, HeadAction and ScaledAction. Put $n=S-1$. The mask is a function from $n$ positions to bits. The gap numbered $i$ from zero reads integer bit $n+1-i$. The theorems `answer_menu_surjective` and `answer_menu_iff` cover the answer rows and message budget. The stopped reader has exact additional cost $\min(n,1)$. Confirm the indexing and replay the eight dependencies before claiming local coverage. We kept the upstream source separate.

**Small imports and large ones.** The [Widdershins coin client](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/formal/Clients/Coin.lean#L88) uses the dial already here. Specialize the horizontal and vertical walks to the same starting point and add the two signs for §12b. The [turnpike development](https://github.com/raresbuhai/ai-papers-lean-turnpike/blob/000e53c01ba30f411022360252ab896b673ecb4a/Turnpike/Solution.lean#L20) needs CSLib and a different Lean version. Keep it independently pinned. The [permanent theorem](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/vp-vnp/Solution.lean#L26) would still leave the rook substitution and the coefficient circuit in §14 to be proved here.

**What to keep from the web notes.** The [half-risk note](../notes/half-the-risk.md) uses a strict comparison. Formalize the step from a finite lower approximation above $2^{-q-r-1}$ and an upper bound $2^{-k}$ to $k\le q+r$. Prove that the comparison eventually succeeds if $q$ stabilizes. The arithmetic count is already in LastPayment. The model construction showing why equality fails is a separate task. In [the proof comparison note](../notes/hold-the-list-still.md) isolate the two proof searches and their separator before tackling syntax. A reusable lemma should require a total parser even on a conclusion outside the family.

For §35, the present SignedPath library inverts path signs. The missing step for (42) is the fibre of an attained transcript. Parametrize legal sign words by $k-1$ free bits. Prove by induction that reproducing the answers along the reached branch reproduces the branch itself. Translate the fibre by one solution and apply rank-nullity. This gives $2^{k-1-r}$ words and the inverse already checked gives at most one successful word.

## Editorial decisions

The test for a detour was whether the reader would lose a calculation, a counterexample or the reason for a choice. The comparison with record gaps in another digit stream went. So did the seven-tag bisection example in §12c, the catalogue of path extensions in §19 and the random pair-table comparison in §36. The binary16 question stays. It tells the reader which integer comparison to make in §49. The riddle, its two different blank pages and the author's own passages stay. The page readings record two suggestions for the author on pp. 2 and 168.
