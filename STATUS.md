# Where the argument stands

[The manuscript](paper/the-masters-tools.md) gives a conditional independence theorem for one presentation of a language. Whether $\mathsf P=\mathsf{NP}$ is independent of ZFC remains open.

## The unchanged enumeration

Put $T=\mathrm{ZFC}$, $C=\operatorname{Con}(T)$, $\sigma=(\mathsf P=\mathsf{NP})$ and $\theta=(L(K)\in\mathsf P)$. In [§7](paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language), $K$ watches a fixed enumeration of $T$-proofs for as many steps as the input is long. Under consistency it agrees on every standard input with the three-colourability language $L_p$. Neither sign of $\theta$ has a $T$-proof. The transfer to $\sigma$ requires a proof *in* $T$.

Let $E_+$ and $E_-$ record which sign of $\theta$ is proved first. For this enumeration the two obligations of [(25)](paper/the-masters-tools.md#16-the-order-of-the-two-proofs) are

$$
T\vdash E_+\to\neg\sigma,\qquad T\vdash E_-\to\sigma.
$$

Each would give one half of independence under consistency. A fixed finite fragment $F$ suffices to verify individual traces. By [(30)](paper/the-masters-tools.md#22-a-refutation-and-its-first-stage), $E_+$ is equivalent in $T$ to a refutation of $F+\theta$. Given such a refutation and **any** polynomially clocked SAT searcher, can $T$ prove that the search for a satisfiable formula the searcher misses terminates? A refutation can yield a proof of failure without supplying a failure.

## Can the SAT answer identify the first sign?

[§9a](paper/the-masters-tools.md#9a-when-to-count-the-same-disagreement-again) uses the two counts of §9 in the second reduction of Becher, Heiber and Slaman. Print the outstanding disagreements again only when a new error is reported. A label recurs infinitely often exactly when one count is unbounded and the other stays below that label. The resulting computable real is normal in every base if (11) holds and in none otherwise. Its binary normality is equivalent in $T$ to (11). The two directed lists separate the obligations of (25).

Keep the enumeration $e$ of §7 and assume $T$ consistent. [§16c](paper/the-masters-tools.md#16c-which-question-identifies-the-other) asks for two models of $S=T+\neg C$ with the **same** truth value of $\sigma$ and opposite first signs in $e$. Such a pair exists exactly when neither sentence $P_i=(D_i\leftrightarrow\sigma)$ has a $T$-proof. Here $D_0$ keeps the original order and $D_1$ reverses it. Ruling out the pair would still leave the orientation to determine. One model of $S$ with $E_+\land\neg\sigma$ or $E_-\land\sigma$ would then select $P_0$.

[§16c.1](paper/the-masters-tools.md#16c1-half-past) assumes consistency and the complete axiomatization in Corollary 1.4 of the December 2026 Schanuel preprint. Opposite signs can occur at the same time in a shared nonstandard ordered exponential field. The models have separate sets of natural numbers. Requiring this common field and time leaves the question about agreement on $\sigma$ unchanged.

[§§16d–16e](paper/the-masters-tools.md#16d-a-proof-that-changes-the-order) build two new scans. A proof of their graph agreement $G$ or of binary normality $N$ for their §9a number must be preceded in $e$ by a proof of one of the two $P_i$. Conversely a proof of either $P_i$ suffices for both $G$ and $N$. Neither negation is provable. Thus the pair of models exists exactly when $G$ is independent of $T$. With only $P_0$ admitted to the comparison, (25d) tests provability for the original order alone. The new programs do not modify $e$. Finding or excluding the pair and proving either line of (25) remain open.

## The first stage as a SAT exponent

Keep the first-positive stage $t$ of [§22s](paper/the-masters-tools.md#22s-how-many-candidates-survive) and use that very integer as the exponent of the fixed Levin search. Can we prove
$$
             T\vdash\forall t\,\bigl(e_+(t)\to\exists n\,M(t,n)\bigr)?
$$
By nesting this would defeat every exponent through $t$. Under consistency, $T+E_+$ is consistent by (11b) and its first stage exceeds every standard integer. A positive answer would therefore exclude a $T$-proof of $W(\bar k)$ for any standard $k$. Larger exponents in the model would still have to be handled for the first line of (25). A negative answer gives a model of $T$ with $e_+(t)$ and $W(t)$, hence $T\nvdash\neg\sigma$.

Fable found neither a proof nor a model. [§24a](paper/the-masters-tools.md#24a-one-common-error-per-failed-clock) shows that an exponent of order $t/\log t$ already suffices for every colouring formula used before the sign. At exponent $t$ any miss for large $t$ gives a matching past the sign without padding. The diagonal calculation in (31) still gives only a computation cut short.

Use the padding instead to count instructions. For the fixed pair in (32a), each failed exponent gives exactly one common error. Under $e_+(t)$ the open step is to prove in $T$ that the pair has at least $t+1$ distinct common errors, or to build a model with at most $t$. The full positive implication requires unboundedly many in the model. Varying the pair on the same family of matchings can make infinitude express any $\Pi^0_2$ sentence. The question concerns the particular pair running the fixed SAT search.

[How would we recognize the next error?](notes/next-error.md) reduces the question at $k=t$ to a failure of clause weakening. Can $T$ prove that under $e_+(t)$ adding a single literal to an existing clause turns some verified success at $t$ into a timeout at $t$? Consistent unit lists are covered at this exponent. When deletion shortens the encoding, two earlier answers determine whether success is due before the current trial starts. The [family of late successes](notes/next-error.md#what-if-we-see-the-whole-family) alone leaves the parent undecided. With the constants in the note, if the clock fails, the first such family precedes the first miss by at least $2d$ bits. Its parent succeeds.

## What a count makes exact

[§31a](paper/the-masters-tools.md#31a-a-window-that-can-start-anywhere) adapts Downey, Jockusch and Schupp's lower density construction to windows starting anywhere. The ordinary and Banach lower densities of computable sets have the same range. In §30 a shifted window of length $2^d$ leaves only one round undetermined by the first $d$ length tests.

[§§31b–31c](paper/the-masters-tools.md#31b-counting-the-solvers-that-miss) assign rounds to all clocked SAT searchers. Dividing the count in an aligned block of $4^m$ rounds by three and discarding the remainder recovers exactly which of the first $m$ searchers have reported a miss by the block's time limit. If $C_m$ is the maximum in a window of that length, $4C_m-C_{m+1}$ is zero for a failing searcher $m$ and three for a working one. A bound provably total in $T$ on when to find a window within two marks of the maximum under $e_+(t)$ is equivalent to the **full first line** of (25).

[§31d](paper/the-masters-tools.md#31d-when-the-count-settles) returns to the original nested clocks. Their density is rational in either case. A provable uniform rate under $e_+(t)$ is equivalent to preservation of every old working clock in every arithmetic end-extension between models of $T+E_+$. This would bound the time of each advance conditional on its occurrence.

[§8b](paper/the-masters-tools.md#8b-the-spectator) separates replaying the proof scan from obeying the first sign. Both computations terminate at each input. A single machine running them to the first disagreement halts exactly under $\neg\operatorname{Con}(T)$, provably in $T$.

[§§31d.3–31d.6](paper/the-masters-tools.md#31d3-which-picture-goes-with-which-label) give a finite list of proof questions one common SAT test. A receipt is a satisfiable formula missed by strictly more listed clocks. With all clocks admitted, a program must give a receipt if it can and otherwise return the standing formula unchanged. Provable termination and correctness in $T+E_+$ even just along the play from $(x)$ are equivalent to the deadline. At most $k+1$ replies decide clock $k$. There is no corresponding bound of $k+1$ on the computation time.

[§§31d.7–31d.10](paper/the-masters-tools.md#31d7-how-much-shorter-is-the-proof) prove Fable's invariance under changes of sentence preserving the two index sets in $T$, with effective construction and recognition verified there. For the delayed families, one $F$-proof fitting its own allowance, a single $F$-proof for all allowances, and eventual success at every allowance are each equivalent to $E_s\land\neg W(k)$ in (39d.5). For clock zero under consistency, the unrestricted reader finds proofs at arbitrarily large standard indices exactly when the estimate actually runs on every standard input. In that case he finds one at every index. A single failed computation blocks the entire tail. Under consistency the closed reader at clock zero has a permanently dark lamp and never repeats a complete configuration. The two directions of (25) still require different statements about varying $k$.

**Open step.** In [§31d.11](paper/the-masters-tools.md#31d11-how-much-must-they-remember-to-pass) can we give a closed deterministic pair for which $T+E_+$ proves that turns finish, a position admitting a correction is eventually improved, and a complete handover repeats if the corrections end? Equivalently, can we exclude an arithmetic end-extension between models of $T+E_+$ losing the old least working clock? If such an extension exists, its smaller model works simultaneously against all standard pairs with proofs of the first two requirements. No complete handover repeats there, even after the standing formula settles. [§31d.12](paper/the-masters-tools.md#31d12-may-i-decline-the-return) explains why imposing reversible handovers would change the question.

[You won't get up on seven](notes/seven-dollars.md) gives the observer a display capped at $j+1$. He gets up if a fragment $F$ proves he won't leave on the current amount and a smaller fragment $V$ has yet to prove the display must change. A denial arriving while that amount is on display requires a strictly earlier veto. Across a cofinal family of observers, the amounts consistent with a departure in the corresponding fragments are exactly the final readings obtainable in arithmetic end-extensions. The [open step](notes/seven-dollars.md#just-one-dollar) is to find one fixed pair $V,F$ for which $T+E_+$ proves that $F$ excludes at least one of the two departures $j,j+1$ at every $j$, or find a single model and clock where both survive every such observer. This is equivalent to the §31d deadline. The separate [tie experiment](notes/seven-dollars.md#how-much-did-the-apparatus-contribute) changes the proof receiver.

[Which side of the box?](notes/seven-dollars.md#which-side-of-the-box) asks the fragment to forecast two gamblers' agreement both if the forecast stays sealed and if one of them reads it. Agreement is provable for the sealed case. A joint forecast arrives exactly when the clock fails. At a second table accepting proofs from all of $T$, every clock gets a forecast in $T+E_+$. Any such forecast delivered before or with its payment refutes itself. The §31d deadline is equivalent to a [bound on the first table's delivery, if any](notes/seven-dollars.md#how-long-after-a-wrong-forecast), provably total in $T$ and proved in $T+E_+$ for these early forecasts. Its only input is the tick of the wrong forecast at the second table.

[Hold the list still](notes/hold-the-list-still.md) cuts the same record twice. The §31d deadline is equivalent to predicting the parity of the number of early forecasts in each prefix that will **never** have a corresponding delivery at the other table. Consecutive prefixes differ by at most one arrival. In [§22a's comparison](notes/hold-the-list-still.md#can-we-hold-the-sentence-fixed-too) the open question is whether, on common theorems for the fixed Levin clocks, $T$ can bound the shortest $F$-proof length by a program provably total in $T$ on the shortest $(F+\theta)$-proof length. Removing the common-theorem premise would give the first line of (25).

[§31d.1](paper/the-masters-tools.md#31d1-which-dollar) answers the riddle. Both provisional counts have the same error, so their difference is right from the first payment. [§31d.2](paper/the-masters-tools.md#31d2-half-the-chance-of-staying-forever) pays one dollar per confirmed advance. Tossing on each payment and leaving on the first head gives departure probability exactly $D$ of (39d). Put $Q=1-D$. Can one standard program on $t$ have halting probability $a$ for which $T+E_+$ proves $a\le Q$ and $Q>0\to a>Q/2$? This is equivalent to the full rate in §31d. Replacing $Q/2$ by $2^{-r-1}Q$ is [equivalent to losing at most $r$ old working clocks](notes/half-the-risk.md#how-many-clocks-can-an-extension-lose) in any one arithmetic end-extension, for fixed standard $r\ge0$.

[Which way shall we round?](notes/which-way.md) splits the rate into two open questions for the unchanged SAT search. Can we attain the **weak** bound $Q/2\le a\le Q$? Is there a program $f(t,j)$ provably total in $T$ for which $T+E_+$ proves that whenever $j$ works, $f(t,j)$ gives the parity of the least working exponent? Together these suffice. The first leaves two consecutive possibilities and provides a working clock on which to ask the second. Neither alone suffices for general nested searches. With the residue modulo $d$ available under the same promise, the sharp requirement among nested searches is $a\le Q$ and $Q>0\to a>2^{-d}Q$ for fixed standard $d\ge2$.

[How many dollars after a long wait?](notes/odd-waits.md) gives the exact obstruction to parity. Can an arithmetic end-extension between countable models of $T+E_+$ retain an old working clock and lose **an odd number** of them? In a single upper model with least working exponent $k_0$, let $r(i)$ be the first missed length at $i$ and $r(-1)=0$. Such a pair exists exactly when some $i<k_0$ with $k_0-i$ odd has $r(i)>g(\max\{t,k_0,r(i-1)\})$ for every standard program $g$ provably total in $T$. [Each such gap](notes/odd-waits.md#what-fits-between-the-two-misses) admits a lower arithmetic in that very model with least working clock $i$. The open step for SAT is to realize one such gap or prove one uniform bound on all waits with odd remainder. Under the weak half bound only $i=k_0-1$ could give such a gap.

[A little room](notes/little-room.md) describes the gap conditional on its existence. It holds continuum many distinct initial segments isomorphic to the same lower arithmetic. There is neither a smallest nor a largest fitting segment. The program seeking a miss at $i$ has a code in every segment, and its halting separates each smaller model from the upper one. For nonstandard $i$, even an arbitrary binary oracle queried only at old addresses cannot supply a satisfying assignment on the first missed formula in time polynomial in its length with standard degree, given an old program and old advice. [The query bound](notes/little-room.md#what-all-the-old-answers-cost) uses the fixed Levin search. When $i$ is standard the lower model already gives $\mathsf P=\mathsf{NP}$ on standard inputs. Neither case has been realized for SAT.

[Where can the pieces meet?](notes/where-the-pieces-meet.md) gives [a descent at the same exponent](notes/where-the-pieces-meet.md#a-descent-at-the-same-clock) for witnessed misses passing a degree and length test. In a gap at nonstandard $i$, deleting any old number of variables and clauses from the incidence graph of the first miss leaves a component larger than $(r(i)+2)^\epsilon$ for a fixed standard $\epsilon>0$. This survives polynomial-time rewrites with old description length that can translate every solution back. [For the odd waits above a fixed clock threshold](notes/where-the-pieces-meet.md#what-would-suffice-for-parity), a provable bound in $a=\max\{t,k_0,r(i-1)\}$ on how many vertices suffice to leave only pieces this small is equivalent to a deadline. Can the first sign supply such a bound? The finitely many smaller clocks still need deadlines too.

[Where is the bit?](notes/where-is-the-bit.md) compares what survives a change of checker, receiver or question order. In [the two orders](notes/where-is-the-bit.md#exchange-the-first-two-questions), a satisfiable formula with a known one-bit repair encodes SAT in whether the first variable requiring correction changes. Adding a uniquely determined final bit erases the same distinction from correction parity. The first loss survives rewrites preserving all solutions on the original coordinates, with those coordinates visited first in the same order. The open step for the gambler remains a bound on waits with an odd number of **clock advances** left.

[§31e](paper/the-masters-tools.md#31e-one-error-in-common) gives each of two new programs exactly one error in every successive pair of padded unit clauses. The [count on four graphs](notes/common-errors.md#an-exact-count-from-two-half-densities) is zero or two until the original pair's $(t+1)$st error is confirmed, then exactly one. Their common density $\Gamma$ is $1/4$ if the change occurs and encodes self-input halting otherwise. Thus under $e_+(t)$ the open step is equivalently to prove in $T$ that $\Gamma$ is computable, or find a model of $T$ with $e_+(t)$ and $W(t)$. The two individual densities are $1/2$ throughout. The negative line of (25) remains separate.

[§§31f–31g](paper/the-masters-tools.md#31f-which-exit-did-they-use) put the four graphs at the exits of a maze. From any of four hidden starts the probability of a common error on the same exit, rounded to quarters, gives the exact common count divided by four. Independent exits always give a quarter after rounding. With the starting corner fixed, the mean $Z$ of the exact joint probabilities is noncomputable in either case. After the change $Z$ identifies the starting corner while the mean of the rounded probabilities is exactly $1/4$. Under $e_+(t)$ the open question is equivalently whether $T$ proves that some prefix mean $Z_N$ exceeds $3/16$. If the change comes at $s$ this happens between $s$ and $9s$. Nothing yet forces the change.

### Can we certify one reading?

Write $\Gamma_N$ for the mean of the first $N$ joint probabilities **after rounding each to quarters**. Ask for one positive integer $B(t)$ computed by a program provably total in $T$ such that

$$
 T\vdash\forall t\ \bigl(e_+(t)\to|\Gamma_{B(t)}-\Gamma|<1/8\bigr).
$$

This is equivalent to a deadline for the change **if it ever occurs**. Before the change only multiples of four can pay, each at most $1/2$, so $\Gamma_N\le1/8$. If the change occurs then $\Gamma=1/4$, so a certified reading must include the change. Conversely, given a positive conditional deadline $b(t)$, take $B(t)=2b(t)$. If the change comes by $b(t)$, fewer than half the terms can differ from $1/4$, each by at most $1/4$. If it never comes, every prefix lies in $[0,1/8]$ and $\Gamma$ lies strictly inside that interval by (39e).

By [§31d](paper/the-masters-tools.md#31d-when-the-count-settles) with only $j=t$ retained, this asks whether one fixed finite fragment $G\subset T$ satisfies

$$
 T\vdash\forall t\ \bigl(e_+(t)\land W(t)\to\Box_G W(\dot t)\bigr).
$$

With a deadline, a fixed fragment can verify the trace and prove that silence through the deadline implies $W(t)$. Conversely race a proof in $G$ against the advance at clock $t$, returning immediately on an invalid trace. Reflection for $G$ makes the race sound. Failure of this condition would give an arithmetic end-extension between models of $T+E_+$ in which clock $t$ works in the first model and fails in the second. A positive answer still leaves the decisive step of excluding a silent run through the deadline.

Fable's [single-model criterion](notes/one-reading.md#one-reading) asks whether a first miss at $t$ can lie beyond every $T$-provably total bound on $t$ in one model of $T+E_+$. This remains open. Either a proof that $t$ always works there or a proof that it always fails would give a conditional deadline.

There is a further question if we vary the clock. Suppose each standard $T$-provably total program $b$ has a separate conditional deadline for $b(t)$. In a model where $t$ works, must the **least** working exponent equal $f(t)$ for some such program $f$? By [the last failed clock](notes/one-reading.md#the-last-failed-clock) this is exactly what is needed to cover every $j\le t$ by one deadline. [Successive halvings](notes/one-reading.md#a-clock-between-the-names) give a negative answer for an abstract nested test, even with a common fragment certifying the working named clocks. The example deliberately reads totality proofs. The question for the fixed SAT search is open.

Fable suggested keeping the record $\varepsilon(x)$ of the least clock passing through length $x$. Under the separate deadlines, failure of a common deadline through $t$ is equivalent to [one countable model of $T+E_++W(t)$ with an initial self-embedding of its arithmetic](notes/one-reading.md#can-the-same-record-be-beaten-again) fixing $t$ and moving $k_0$ down. The image can fit below the start of the last record. Any standard program halting there on $(t,x)$ also halts at arbitrarily many earlier record starts in the same model. Every horizon it reports at those earlier starts is beaten by the wait for the next record. Can such an embedding move $k_0$ for the unchanged search?

[One fixed machine](notes/one-reading.md#one-machine-at-all-the-clocks) realizes this behaviour on positive unit lists with the ordinary power clocks, under consistency. It deliberately delays its answer. Levin search can solve those lists directly at a fixed standard exponent. The construction and the embedding argument are proofs on paper.

[§36a](paper/the-masters-tools.md#36a-one-more) gives the player the choice of when to stop. In the hypothesized model every standard deterministic rule that stops at $\tau$ leaves more than any standard number of payments ahead. If it also prints a positive denominator $b$, the last payment comes after $\tau+bt$. At that rate staying through the last payment costs more than all the payments combined. The question for SAT is still whether the least working exponent can move while $t$ stays fixed.

In the [riddle after §31d](paper/the-masters-tools.md#a-gambler-at-the-end-of-the-universe) the player has a private fair coin. With [one ticket per payment](notes/getting-up.md#one-ticket-wins) he can name his chance of leaving on the last payment and put an arbitrarily small named upper bound on the chance of staying forever. Fable's two probabilities have identical errors when estimated after each payment. Their difference is right from the first dollar. In the conditional model any named positive lower bound on leaving with all the payments is smaller than the chance of staying forever divided by any positive standard integer.

[Without the model assumption](notes/getting-up.md#back-to-a-proof-in-the-theory), cap the display at $t+1$. Can $T+E_+$ prove for one standard rule that the player leaves almost surely and leaves at or after the start of the final record with probability at least $1/L(t)$ for some positive $T$-provably total $L$? This is equivalent to a common conditional deadline for all clocks through $t$. It remains open for the unchanged SAT search.

### Counting common errors on the jeep trip

[Counting the errors two answers have in common](notes/common-errors.md) compares this problem with crossing counts, Ramanujan sums and signed counts in geometry. For a fixed finite batch, [two readings that go to zero](notes/common-errors.md#two-readings-that-go-to-zero) recover the common count when multiplied and averaged over a period before taking the pointwise limit. The resulting harmonic sum can grow on a single common error.

On the [star of marked inputs](notes/common-errors.md#the-jeep-problem) the triangle products are all nonnegative. The $r$th common error increases the vertex inner product by $2r$, or by $2r+1$ with one unpaired error. These are the optimal crossing numbers for a jeep returning to base or finishing at the far end. The new interval is attached at the base. [One depot identifies the trip](notes/jeep.md) shows that a required depot determines the supply and both marks on the appropriate ruler. At a fixed base, releasing one tank per common error permits a single schedule with unbounded return radius exactly when the supply is unbounded. The open step is to prove in $T$ that under $e_+(t)$ some finite prefix of this particular search has more than $t$ common errors, or to build a model with at most $t$ in all. A batch confined to one exponent admits at most one common error.

The [two centres of the grid](notes/jeep.md#two-centres-for-the-same-grid) give both jeep rulers as four times the resistance between shorted diamond layers. For the intact intermediate layers the additional resistance is the sum of squared current deviations on the cuts and squared currents within layers. It is strictly positive from the third cut on.

## The fixed fragment question

Work in $S=T+\neg C$. Does some **fixed** sufficiently strong finite fragment $G$ of $T$ satisfy

$$
S\vdash\Box_G\sigma\lor\Box_G\neg\sigma\;?
$$

Here $\Box_G$ means that a proof in $G$ exists. [§22j](paper/the-masters-tools.md#22j-one-transposition) gives the alternative. Seek two countable models of $S$ disagreeing on $\sigma$ with every ordinary machine that halts in the first also halting in the second. Equivalently, seek a model in which the least deciding fragment has nonstandard index. Keep $\sigma$ fixed throughout. [§22k](paper/the-masters-tools.md#22k-the-time-of-the-transposition) changes the sentence with $G$. [The bound on the deciding proof](notes/decision-time.md) records the last exchange with Fable and what enlarging $G$ buys.

[§§22l–22m](paper/the-masters-tools.md#22l-two-bounds-for-the-sat-search) give an equivalent test using only programs provably total in $T$. At the least contradiction proof $d$, one finite fragment supplies a bound on the formula lengths to inspect at each Levin clock. The next fragment supplies a bound on the exponents to try. [The working note](notes/two-search-bounds.md) gives the two races in detail. The open step is to prove (30n) in $S$ for one fixed index, or obtain one of the following models.

* In $S+\neg\sigma$ one clock has its first miss beyond every $T$-provably total bound $g(d,k)$.
* In $S+\sigma$ a single $T$-provably total $g$ bounds the first miss of **every** clock $k\le b(d)$, for every $T$-provably total $b$, in the same model. A working clock then lies beyond all those intervals. That last inequality alone is insufficient by §22g.

This criterion concerns **reordering** two proofs while the receiver still reads the original $\theta$. A receiver reading its own new sentence requires (30l) too. Actual completeness on standard proofs adds the independence condition in §22j. None of these reorderings establishes (25) for the original search.

## Which halts must the models share?

In a countable $N\models S$ take $I_N$ to consist of the integers bounded by some $b(d)$ with $b$ provably total in $T$. Let $\mathcal E(N)$ record the standard machines halting on blank input within $I_N$. [§22n](paper/the-masters-tools.md#22n-which-halts-occur-in-the-initial-segment) constructs a countable $P\models S$ whose entire halting record is $\mathcal E(N)$. Thus for a negative answer to (30k) it suffices, and is necessary, to find two models of $S$ agreeing on $\mathcal E$ and disagreeing on $\sigma$. The constructed $P$ precedes both and disagrees with at least one.

[§22o](paper/the-masters-tools.md#22o-a-working-clock-beyond-the-initial-segment) takes up Fable's reply. Suppose $N\models S+\sigma$ with least working exponent $k_0$ outside $I_N$. Must one $g$ as in (30p) bound first misses throughout $I_N$? A counterexample exists if and only if one of two situations occurs.

* There are $P\preceq_h N$ satisfying $S+\sigma$ with $k_0^P\in I_P$ and $k_0^N\notin I_N$.
* There is a $P\models S+\sigma$ with $k_0^P\notin I_P$ and $\mathcal H(P)=\mathcal E(P)$.

Neither case is known for the fixed SAT search. Equation (30r) tests a single $g$ across all models. [§22r](paper/the-masters-tools.md#22r-the-first-proof-of-equality) shows when choosing $g$ after $N$ is given leads to a single bound across models.

[Two failed attacks on SAT and a successful construction for finite automata](notes/three-attacks.md) give a comparison with Kowalczyk's initial segments. Write $D_i=F_i(d,0)$. For each fixed standard $i$ the next fragment proves totality of the program returning $1+\max\{D_i(p)+1,F_i(p,D_i(p)+1)\}$, where $D_i(p)=F_i(p,0)$. Thus $F_i(d,D_i+1)<D_{i+1}$ in $S$. Locating actual first misses remains open. The note gives separate consistency tests for the two cases above.

On the separation side, can failure of (30o) for every standard $i$ always be witnessed for arbitrarily large $i$ by a model of $A$ and a passing $k\le D_{i+1}$? The proof of §22m allows unrestricted $k$. [Two applications of the extension in §22g](notes/three-attacks.md#can-the-exponent-in-30o-be-bounded-too) give a negative answer for an abstract nested primitive recursive miss test. Its first misses equal $2^{k+1}$ throughout every $I_N$, yet one exponent beyond the segment can have a first miss exceeding every $g(d,k)$. [Fable's elapsed-time construction](notes/three-attacks.md#the-cost-of-checking-the-abstract-test) makes the test polynomial in the binary input lengths while preserving the exact offset between $F_i$ and $D_{i+1}$ in this example. Uniformity over [all contradiction proofs](notes/three-attacks.md#varying-the-contradiction-proof) would already be equivalent to unrestricted (30o). The question for fixed SAT clocks at the least proof remains open.

The proofs in §§22l–22r use reflection for each fixed fragment, the Levin search equivalence and compactness. They have not been formalized in Lean. The searches in (30n) use the least contradiction proof inside $S$. Under consistency no standard input supplies it.

## What does each successful computation consume?

In [§36](paper/the-masters-tools.md#36-the-cost-of-choosing-a-trial) the examiner knows how many distinct words the program gets right. For SAT count consecutive successes on satisfiable strings in length order. A $T$-provably total threshold at $(d,k)$ after which $S$ guarantees that **some** clock works is equivalent to unrestricted (30o). Counting alone supplies no threshold.

[§22p](paper/the-masters-tools.md#22p-which-clock-can-we-name) gives the guarantee of existence as (30s). Under this hypothesis fix a finite $G\subset T$ with $B\vdash\Box_G\sigma$. Can we announce a particular replacement exponent $h(d,k)$ before the test? Fable's equivalent question (30u) asks for a $T$-provably total program extracting a working clock from **any** $G$-proof of $\sigma$ and the least contradiction proof $d$, with correctness proved in $T$.

[§22q](paper/the-masters-tools.md#22q-when-every-old-clock-fails) gives the alternative under (30s). Seek a countable $P\models B$ in which no standard finite fragment proves $W$ at any numeral of $P$. Equivalently, $P$ admits an arithmetic end-extension $N\models B$ in which **every** exponent of $P$ fails. The [working note](notes/naming-a-clock.md) gives the version with $\sigma$ adjoined to the fragments and two examples separating the proof obligations for other searches.

Equation (30w) in [§22r](paper/the-masters-tools.md#22r-the-first-proof-of-equality) uses (30s) alone. In any $N\models B$, some first-miss bound works throughout $I_N$ exactly when the least $G$-proof code $\pi_0$ for $\sigma$ lies outside $I_N$. In that event the fixed $g$ of (30s) works. Thus under (30s) a counterexample to the question in §22o requires exactly $\pi_0\in I_N$ and $k_0\notin I_N$. The stronger (30u) would rule this out. Whether (30s) holds and whether it implies (30u) for the fixed SAT search both remain open.

## What does a reply buy?

[§22s](paper/the-masters-tools.md#22s-how-many-candidates-survive) takes up Jeong Dongwoo's proposal to hold the proof enumeration fixed and count surviving SAT candidates. A first-sign stage, the full trace through it and $d$ give each other by programs provably total in $T$ on the indicated inputs, with defaults elsewhere. On a positive first sign, the bound (30x) on when the count reaches zero is equivalent to the first line of (25). On a negative first sign, the bound (30y) on a batch surviving every horizon gives a working Levin exponent. Assuming both lines of (25), (30y) is equivalent to (30u).

[§§22t–22v](paper/the-masters-tools.md#22t-what-is-a-missed-formula-worth) let the player revise the exponent after each verified miss. Under (30s), winning in $r$ proposals is equivalent to the absence of a chain of $r$ successive extensions as in (30v). From the $\Pi^0_2$ arithmetic theorems of $T$ alone, intuitionistic derivability of $E_G$ is equivalent to (30u), and classical derivability is equivalent to winning in some fixed finite number of proposals. The proof also applies directly with a negative first sign as the input check. These arguments have no Lean verification.

[§§22w–22x](paper/the-masters-tools.md#22w-one-signal-at-each-extension) give graph programs which $T$ proves accept at most $m$ graphs and which require exactly $m+1$ proposals. Under consistency they reject every standard input. The [working note](notes/one-more-try.md) gives an abstract test requiring exactly two proposals and explains why $K'$ defeats every fixed number.

[§22y](paper/the-masters-tools.md#22y-which-halts-must-change) gives the exact count. Winning in $s$ proposals is equivalent to fixing at most $s-1$ standard machines so that every step $P\rightsquigarrow N$ adds a halt on the list. Equivalently [one of $s$ possibly partial machines](notes/one-more-try.md#what-changed-at-the-step) provably halts with a working exponent, with the disjunction proved in $B_G$. [§22z](paper/the-masters-tools.md#22z-when-a-step-repeats) gives Fable's criterion for indefinite repetition. No fixed number wins exactly when some step adds no standard halt at all. Equivalently, some countable model of $B_G$ admits an initial self-embedding of its arithmetic with image below $k_0$. Under (30s) the second case of §22o would suffice. These are proofs on paper.

The next test for the **fixed SAT search** is whether (30z) implies (30u). Can the player dispense with the examiner's single reply? Under (30s), if a pair as in (30v) exists, must there be a chain of two such steps, possibly starting elsewhere? Equivalently, can there be a pair and yet one fixed standard machine acquiring a new halt across every pair? A yes to this last question would separate (30z) from (30u). Both directions of (25) remain open.

## What can be recovered from a reading?

[§6a](paper/the-masters-tools.md#6a-what-the-clock-keeps) uses the two denominator updates from Brocot's gear calculation. Their working pair recovers every stroke in order. A final sum $H$ alone allows $\varphi(H)$ histories. All the sums together allow two histories after at least one stroke, distinguished by the next left update. This realizes (8) without a separate record of the initial order.

[§§38b–38c](paper/the-masters-tools.md#38b-one-stopping-time-or-all-of-them) compare the half-angle iteration with John D. Cook's question about Ramanujan's radical. With rational constants and free field operations, keeping all exact answers available through $N$ costs $N-1$ square roots for the former and $\Theta(N^2)$ for the latter. The latter rounds to 3 on the quarter grid from the seventh term on. The degree argument applies to exact values and gives no lower bound for a SAT clock.

[§38c.1](paper/the-masters-tools.md#38c1-which-goes-first) assumes real Schanuel. Free exponentials followed by free logarithms preserve all the square-root degree bounds. For $2^{1/2^m}$ the exact cost is $m$ roots in that order and zero in the reverse order.

[§38d](paper/the-masters-tools.md#38d-which-errors-count) gives the exact least worst error of a degree-bounded polynomial reporting whether the supplied count of satisfying assignments is zero. For $N=2^m$ with $m\ge1$, every degree bound $d\ge2$ permits strictly smaller error on the actual counts than on $\{0\}\cup[1,N]$. The Chebyshev polynomial is optimal on the latter domain. This leaves the cost of obtaining the count open.

[§49a](paper/the-masters-tools.md#49a-when-does-the-next-value-fit) sharpens the order estimate in §49 to the exact least deficit after a terminal deletion for every $h$. The $r$th record first fits in $\lceil(\mathcal T_r(161)+23)/336\rceil$ parts. The first three sizes are 1, 155 and 49,681. The argument uses the particular family of §48.

## Two places to check a proposed shortcut

* In [§44](paper/the-masters-tools.md#44-which-absent-edges-enter-a-clique-test) every accepting trace on a certain clique can be destroyed by one insertion. Every one-edge enlargement is accepted. Identify which **answer** is lost and which alternatives remain available.
* The [revised construction](references/calculations/theta/fixed-order-schedule.md) answers the question at the end of [§50](paper/the-masters-tools.md#50-recovering-the-clique-from-the-exchanges). For $h\ge10^6$ a deterministic polynomial-time algorithm prints $O(n)$ priority orders working on all labellings. Each trial starts with all labels. The terminal sets and exchange queries still depend on the answers. The [audit](editorial/proof-review.md) explains the role of damaged parts and the size of the constant.

## Adam’s note for the next agent

Asked to guess the project’s name from the questions alone, Fable guessed **“tontine”** and **“Hysteron”**. There are **many** recreational mathematics examples about tontines. Both words are worth putting before the reader where they are most apt. Look for what accrues to the survivors as alternatives disappear, and for a later question that determines which earlier distinctions mattered.

> A martingale is a fair game where the only edge is when you stop.

“Halting”, the *WarGames* epigraph, opens [§32d](paper/the-masters-tools.md#32d-the-time-of-the-first-answer). The precise edge here belongs to an observer of the stopping time. Alice's bounded martingale has unchanged mean $9/16$ for $a=7$. Bob's conditional probabilities at $4d$ and later are $2/3$ and $1/4$. He can choose his extension after seeing the signal. Charging for delay and disclosing the time are separate rules.
