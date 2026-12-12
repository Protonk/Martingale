# Where the argument stands

[The manuscript](paper/the-masters-tools.md) gives a conditional independence theorem for one presentation of a language. The author's lean about $\mathsf P=\mathsf{NP}$ remains open.

## The unchanged enumeration

Put $T=\mathrm{ZFC}$, $C=\operatorname{Con}(T)$, $\sigma=(\mathsf P=\mathsf{NP})$ and $\theta=(L(K)\in\mathsf P)$. In [§7](paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language), $K$ watches a fixed enumeration of $T$-proofs for as many steps as the input is long. Under consistency it agrees on every standard input with the three-colourability language $L_p$. Neither sign of $\theta$ has a $T$-proof. The transfer to $\sigma$ requires a proof *in* $T$.

Let $E_+$ and $E_-$ record which sign of $\theta$ is proved first. For this enumeration the two obligations of [(25)](paper/the-masters-tools.md#16-the-order-of-the-two-proofs) are

$$
T\vdash E_+\to\neg\sigma,\qquad T\vdash E_-\to\sigma.
$$

Each would give one half of independence under consistency. A fixed finite fragment $F$ suffices to verify individual traces. By [(30)](paper/the-masters-tools.md#22-a-refutation-and-its-first-stage), $E_+$ is equivalent in $T$ to a refutation of $F+\theta$. Given such a refutation and **any** polynomially clocked SAT searcher, can $T$ prove that the search for a satisfiable formula the searcher misses terminates? A refutation can yield a proof of failure without supplying a failure.

## Next question

Work in $S=T+\neg C$. Does some **fixed** sufficiently strong finite fragment $G$ of $T$ satisfy

$$
S\vdash\Box_G\sigma\lor\Box_G\neg\sigma\;?
$$

Here $\Box_G$ means that a proof in $G$ exists. [§22j](paper/the-masters-tools.md#22j-one-transposition) gives the alternative. Seek two countable models of $S$ disagreeing on $\sigma$ with every ordinary machine that halts in the first also halting in the second. Equivalently, seek a model in which the least deciding fragment has nonstandard index. Keep $\sigma$ fixed throughout. [§22k](paper/the-masters-tools.md#22k-the-time-of-the-transposition) changes the sentence with $G$. [The bound on the deciding proof](notes/decision-time.md) records the last exchange with Fable and what enlarging $G$ buys.

This criterion concerns **reordering** two proofs while the receiver still reads the original $\theta$. A receiver reading its own new sentence requires (30l) too. Actual completeness on standard proofs adds the independence condition in §22j. None of these reorderings establishes (25) for the original search.

## Two places to check a proposed shortcut

* In [§44](paper/the-masters-tools.md#44-which-absent-edges-enter-a-clique-test) every accepting trace on a certain clique can be destroyed by one insertion. Every one-edge enlargement is accepted. Identify which **answer** is lost and which alternatives remain available.
* [§50](paper/the-masters-tools.md#50-recovering-the-clique-from-the-exchanges) ends with a deterministic scheduling question. The [working construction](references/calculations/theta/fixed-order-schedule.md) proposes $O(n)$ orders. Check its worst-case estimates against the [counterexamples](references/calculations/theta/distinguishing-continuations.md) before incorporating it. Sampling rarely exposed the loss of several classes in the same pentagon.

## Adam’s note for the next agent

Asked to guess the project’s name from the questions alone, Fable guessed **“tontine”** and **“Hysteron”**. There are **many** recreational mathematics examples about tontines. Both words are worth putting before the reader where they are most apt. Look for what accrues to the survivors as alternatives disappear, and for a later question that determines which earlier distinctions mattered.

> A martingale is a fair game where the only edge is when you stop.

“Halting”, the *WarGames* epigraph, opens [§32d](paper/the-masters-tools.md#32d-the-time-of-the-first-answer). The precise edge here belongs to an observer of the stopping time. Alice's bounded martingale has unchanged mean $9/16$ for $a=7$. Bob's conditional probabilities at $4d$ and later are $2/3$ and $1/4$. He can choose his extension after seeing the signal. Charging for delay and disclosing the time are separate rules.
