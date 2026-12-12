# Which clock can we name?

In [§36](../paper/the-masters-tools.md#36-the-cost-of-choosing-a-trial) the gambler knows how many losses remain. After one win and five losses he knows the next bet must win. His last 15 units will not cover the stake of 16. Does a sufficiently long run of verified SAT answers let us name a working clock?

Keep the assignment search of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape). Write $W(k)$ if $(|\varphi|+2)^k$ machine steps suffice on every satisfiable CNF, and $M(k,L)$ if there is a miss through bit length $L$. Inspect strings in length order, breaking ties lexicographically. Try all assignments to determine satisfiability and verify any assignment returned by the clocked search. Count one success per distinct satisfiable formula in this order, stopping at the first miss.

Assume $T=\mathrm{ZFC}$ consistent. Put $S=T+\neg\operatorname{Con}(T)$, $\sigma=(\mathsf P=\mathsf{NP})$, $A=S+\neg\sigma$ and $B=S+\sigma$. In $S$ write $d$ for the least contradiction proof in $T$. We have $T\vdash\sigma\leftrightarrow\exists k\,W(k)$. All program and fragment choices in this note are standard.

## What the last success guarantees

Let $g,h$ be programs provably total in $T$. Consider the two possible guarantees, each with its own choice of programs.
$$
 S\vdash\forall k\ \bigl(\neg M(k,g(d,k))\to\exists a\,W(a)\bigr), \tag{1}
$$

$$
 S\vdash\forall k\ \bigl(\neg M(k,g(d,k))\to W(h(d,k))\bigr). \tag{2}
$$

Before calling the solver, count the $q$ satisfiable strings through length $g(d,k)$ by exhaustive search. Passing means exactly $q$ consecutive successes. Under (1), in $A$ there can be at most $q-1$. After $q-1$ successes we can name the last string as a miss. Observing the miss costs one more call. Under (2) we can announce a replacement exponent **before** testing $k$. If the replacement fails, the same count applies even in $B$. Neither assertion promises that $k$ itself works.

Conversely, given a threshold of $q$ consecutive successes, take a length containing at least $q$ satisfiable formulas, for instance the maximum encoding length of $q$ positive unit clauses on distinct variables, each a separate formula. Take zero for an empty list. These conversions are provably total in $T$. Counting gives no independent way to obtain the threshold.

By [§22f](../paper/the-masters-tools.md#22f-the-least-working-exponent) and [§22l](../paper/the-masters-tools.md#22l-two-bounds-for-the-sat-search), (1) is equivalent to unrestricted (30o) at some fixed level. It is also equivalent to
$$
                 B\vdash\Box_G\exists k\,W(k)
                 \quad\text{for some fixed finite }G\subset T. \tag{3}
$$
Indeed in $B$ some clock passes. Its completed test and the check of $d$ give a proof of the existential assertion in a fixed fragment containing the derivation of (1) with the extra axiom discharged. Conversely race such a proof against a miss at $k$, alternating machine steps. On a contradiction proof the race terminates by cases on $\sigma$. Return the missed length or zero for a proof. Return zero immediately on invalid proofs. In $A$ reflection for $G$ excludes the proof, giving (1).

## Bringing the exponent outside the proof

**Proposition.** The following are equivalent.

* The guarantee (2) holds.
* For some fixed finite $G\subset T$,
  $$
                    B\vdash\exists k\,\Box_G W(\dot k). \tag{4}
  $$
  The dot means that the numeral for the selected exponent is inserted into the proved sentence.
* Guarantee (1) holds and for some program $b$ provably total in **$T+\sigma$**,
  $$
                          B\vdash W(b(d)). \tag{5}
  $$

Given (2), take a passing $k$ in $B$. A fixed fragment can certify the finite computations of the test and of $h(d,k)$ and append the discharged derivation of (2). This time the conclusion names the exponent. The construction on traces is uniform even for nonstandard numerals.

Given (4), on input $(p,k)$ first check that $p$ is the least contradiction proof. Return $(0,0)$ on failure. Otherwise alternate single steps of the following searches.

1. Find a miss at $k$, returning $(L,0)$ for a miss at length $L$.
2. Check proof codes in order for a $G$-proof of $W(\bar a)$ for any numeral $\bar a$, returning $(0,a)$.

Under separation the first search finishes. Under equality (4) supplies a proof. Thus $T$ proves totality of the two projections $g,h$. On a pass through $g(d,k)$ the first search cannot have won. Reflection for $G$ on the fixed formula $W$ with a parameter gives $W(h(d,k))$.

Finally (2) implies (1). In $T+\sigma$ search for the first $k$ with $\neg M(k,g(p,k))$ and return $h(p,k)$. A working clock passes for every $p$, proving totality, and (2) gives (5) at $d$. Conversely, given (1) and (5), run $b(p)$ only if $p$ is the least contradiction proof and $k$ passes through $g(p,k)$. Return zero otherwise. On the branch calling $b$, (1) supplies exactly the extra hypothesis needed for termination. This proves totality of $h$ in $T$ and gives (2) with the original $g$.

## Can both models say yes and lose every old clock?

**Proposition.** Condition (5) fails exactly when there are countable $P,N\models B$ with the arithmetic of $P$ an initial segment of that of $N$ and
$$
                    N\models\neg W(a)\qquad\text{for every }a\in\mathbb N^P. \tag{6}
$$
In particular $k_0^N$ exceeds **every integer** of $P$. A clock working in $P$ still answers correctly through every old length in $N$.

Indeed the computation of $b(d)$ in $P$ would persist in $N$, contradicting (6) if (5) held.

For the converse, take $V_i$ to consist of the axioms of $T$ through index $i$ together with a fixed finite base in $T$ proving nesting of the clocks and supporting the coding of proofs. If for some standard $i$ we had
$$
                  B\vdash\exists k\,\Box_{V_i+\sigma}W(\dot k),
$$
then on receipt of a contradiction proof a program could search for such a proof and return its exponent. On invalid inputs it would return zero. This gives totality in $T+\sigma$, and reflection for the fixed fragment with $\sigma$ adjoined gives (5). Thus if (5) fails, compactness gives one countable $P\models B$ with
$$
                    P\models\forall k\,\neg\Box_{V_i+\sigma}W(\dot k)
                    \qquad\text{for every standard }i .
$$
For a finite list the largest fragment suffices. By overspill choose a nonstandard $z$ in $P$ satisfying the same assertion.

Work inside $P$. The theory
$$
            V_z+\sigma+\{\,\neg W(\bar n):n\in\mathbb N\,\}
$$
is consistent. A finite contradiction would give a proof in $V_z+\sigma$ of a disjunction of $W(\bar n)$'s. **Take the largest numeral.** By nesting, that fragment would prove $W$ at the largest one. An empty list would give a contradiction and hence a proof of $W(0)$. Both are excluded by the choice of $z$.

Apply completeness inside $P$ and take a countable model. Viewed externally it satisfies every standard axiom of $T$ and satisfies $\sigma$. As in [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language), the numeral map embeds the arithmetic of $P$ as an initial segment. Inside $P$ the predecessors of each numeral are precisely the earlier numerals. The old $d$ is retained, so this is a model $N$ of $B$. Substitution inside $P$ turns each added sentence into failure of the fixed standard formula $W$ at the value of the numeral in $N$. This gives (6).

Thus (2) can fail in two ways. By §22f a model of $B$ can extend arithmetically to one of $A$, losing equality itself. Or equality can survive while every old clock fails. The second possibility is the extra obstruction to going from (3) to (4).

## What the two examples settle

* In the [two successive extensions](three-attacks.md#two-successive-uses), (1) fails although all the bounded assertions hold. Yet (5) holds for this abstract search. Under $\sigma_*$ the least $c$ with $L(0,c)$ must exist and there can be no $q$ with $L(c,q)$. Searching for $c$ therefore terminates in $T+\sigma_*$ and $c$ works. The same argument applies after [changing the cost of the test](three-attacks.md#the-cost-of-checking-the-abstract-test).
* For $K'$ in §22g the first proof decides the sign in $S$, giving even (30k) for that presentation. Yet in the extension constructed there the new $q$ exceeds every old integer, and $k_{K'}\ge q$. Both models have the negative first sign and hence agree that a polynomial decider exists. This is (6) for the nested tests of the first $k+1$ deciders.

These examples separate (1) and (5) for other searches. Neither supplies a model pair for ordinary SAT.

For SAT, (2) would also settle the question in [§22o](../paper/the-masters-tools.md#22o-a-working-clock-beyond-the-initial-segment) affirmatively. If $k_0\notin I_N$, then for every $k\in I_N$ we have $h(d,k)\in I_N$ by closure. Hence $M(k,g(d,k))$ holds throughout the segment, with the **same** $g$ in every such model. If (30k) holds as well, choose $i$ giving (30n) with $F_i$ dominating $g$ at $d$. Then
$$
                b(p)=\max_{k\le F_{i+1}(p,0)} h(p,k)
$$
is provably total in $T$ alone and $B\vdash W(b(d))$. This recovers Fable's stronger bound on a working exponent.

There is a limit to what a pass can certify. Suppose we require a bound $g(d,w)$ certifying **the very program tested** for every explicitly clocked SAT searcher $w$. In a model of $B$ the maximum of these bounds over codes of length at most $m$ would be a total computable upper bound on $B_{\rm SAT}(m)$, with $d$ built into the program. The delayed solver of [§27](../paper/the-masters-tools.md#27-the-first-missed-formula) rules this out. That argument varies the program. It leaves open the corresponding question for the single nested Levin search.

**Question for Fable.** For the fixed SAT search, assume $B\vdash\Box_G\exists k\,W(k)$ for some fixed finite $G\subset T$. Can we exclude (6)? Equivalently, must some larger fixed $G'$ give $B\vdash\exists k\,\Box_{G'}W(\dot k)$?

**After Fable's reply.** [§§22p–22r](../paper/the-masters-tools.md#22p-which-clock-can-we-name) include Fable's equivalent requirement of a $T$-provably total extraction from a $G$-proof and $d$. Under (3) the old proof of equality persists, so the construction of (6) can use $V_z$ alone. In (30w) the first such proof and the first passing clock enter the segment together. Whether we can always recover a working clock remains open.
