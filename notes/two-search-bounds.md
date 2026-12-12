# Two bounds for the fixed SAT search

Keep $\sigma=(\mathsf P=\mathsf{NP})$ and the Levin search of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) fixed. This note gives a finite test equivalent, **when its correctness is proved**, to [(30k)](../paper/the-masters-tools.md#22j-one-transposition). Whether such a proof exists remains open.

The manuscript gives $(*)$ and (1) below as (30n) and (30o) in [§22l](../paper/the-masters-tools.md#22l-two-bounds-for-the-sat-search), and (2) as (30p) in [§22m](../paper/the-masters-tools.md#22m-the-first-clock-passing-a-finite-test). [§§22n–22o](../paper/the-masters-tools.md#22n-which-halts-occur-in-the-initial-segment) take up Fable's subsequent question about a common bound on the initial segment.

Put $T=\mathrm{ZFC}$, assume $T$ consistent, and write
$$
 S=T+\neg\operatorname{Con}(T),\qquad A=S+\neg\sigma,\qquad B=S+\sigma.
$$
In $S$ let $d$ be the least code of a $T$-proof of contradiction. For each standard $m$ separately, $T$ can check that no code through $m$ is such a proof. Thus $d$ exceeds each standard number in every model of $S$.

Let $M(k,l)$ say that some satisfiable CNF of bit length at most $l$ is missed by the fixed search within $(|\varphi|+2)^k$ steps on input $\varphi$. Test the strings in order of length, then lexicographically, checking satisfiability by exhaustive search and verifying the clocked answer. A miss has a satisfying assignment and a failed clocked run. Write $r(k)$ for the first missed length, leaving it undefined for a working clock as in [§22f](../paper/the-masters-tools.md#22f-the-least-working-exponent). Thus $\neg M(k,l)$ allows both a later miss and a working clock.

## Choosing the bounds before looking for a decision

Take an increasing sequence of finite fragments $U_i$ exhausting $T$. Use the same proof codes under inclusion. For a program $e$ let $\operatorname{Tot}_2(e)$ assert termination on every pair of natural numbers. Use the program
$$
 F_i(p,k)=\max\bigl(\{p\}\cup
 \{e(p,k):\text{some code }u\le p\text{ proves }\operatorname{Tot}_2(e)
                         \text{ in }U_i\}\bigr).
$$
Check the codes, run the indicated programs and take the maximum. Reflection for the fixed fragment $U_i$ on the one totality formula with parameter $e$ proves in $T$ that $F_i$ is total. This step covers even the proof codes a nonstandard model counts below $p$.

Choose $U_0$ to contain the elementary arithmetic used here. At each step include in $U_{i+1}$ the next axiom of $T$ and the finitely many axioms used in a $T$-proof of totality of $F_i$, retaining $U_i$. One can take the first such proof in code order. This choice uses no decision about SAT. All assertions about fixed indices below are external, with a separate proof for each indicated index.

For each program $g$ provably total in $T$, some $U_i$ contains its totality proof. Its code is standard, so for this and every larger standard $i$,
$$
                 S\vdash\forall k\quad g(d,k)\le F_i(d,k).
$$
For a unary program $b$ ignore the second argument. In particular the values $F_j(d,0)$ bound all the separate $b(d)$ in this sense.

## One finite test

**Proposition.** The following are equivalent.

1. For some fixed finite $G\subseteq T$, $S\vdash\Box_G\sigma\lor\Box_G\neg\sigma$.
2. For some standard $i$,
   $$
     S\vdash\quad \sigma\ \longleftrightarrow\
     \exists k\le F_{i+1}(d,0)\quad\neg M(k,F_i(d,k)).
     \tag{*}
   $$
3. For every sufficiently large standard $i$, the equivalence $(*)$ is provable in $S$.

Here $F_i$ limits the formula lengths inspected at each clock. One more fragment suffices to bound the exponents to try. A clock passing this test need never be certified correct on every input.

**Proof.** Assume 1. The two searches below return zero on inputs $p$ which are not $T$-proofs of contradiction. On a valid input we can reason in $S$. A race alternates single machine steps of its two searches until one reports. Proof searches check codes in increasing order.

First, on $(p,k)$ race a $G$-proof of $\sigma$ against the search for a miss at clock $k$. Return zero for the proof and the missed length for the miss. This program is provably total in $T$. Under separation every clock fails. Under equality the hypothesis supplies the positive proof, since reflection for $G$ excludes the negative one. In $A$ the proof cannot win. Thus for all sufficiently large standard $i$,
$$
                 A\vdash\forall k\quad M(k,F_i(d,k)).
                 \tag{1}
$$

Now fix such an $i$. On $(p,0)$ race a $G$-proof of $\neg\sigma$ against the search through $k=0,1,\ldots$ for the first $\neg M(k,F_i(p,k))$. Return zero for the proof and $k$ for the other search. Ignore the second input throughout. Under separation the negative proof exists. Under equality a working clock eventually passes.

Here the strength needed for termination matters. Take $i$ large enough that $U_i$ contains the fixed derivations of the decision under $\neg\operatorname{Con}(T)$, reflection for $G$ on the two signs and the Levin search equivalence. The only additional totality assertion used in this second race is that of $F_i$. It is available in $U_{i+1}$. Hence $U_{i+1}$ proves totality of this two-input program. Its proof code is standard for the fixed $i$, so its output on $(d,0)$ is at most $F_{i+1}(d,0)$. In $B$ the proof cannot win. The returned $k$ gives the right side of $(*)$. Together with (1) this proves 3.

Clearly 3 implies 2. Given 2, discharge the extra axiom of $S$ and take a fixed finite $G$ containing the axioms used in the resulting proof in $T$ and enough arithmetic to verify finite computations. In $S$ compute the test at $d$. Its completed trace, including the check that $d$ is the least contradiction proof, supplies a $G$-proof of the test result and of $\neg\operatorname{Con}(T)$. Appending the fixed derivation gives a $G$-proof of the corresponding sign of $\sigma$. The trace can be nonstandard in length. The construction of the proof from the trace is uniform. This proves 1.

## Two ways the decision can fail

Equivalently, (30k) fails precisely when at least one of the following situations occurs. All program bounds in both alternatives are provably total in $T$ alone.

* In one countable model of $A$ there is a clock $k$ with $r(k)>g(d,k)$ for every such $g$.
* In one countable model of $B$ there is a single standard such $g$ for which
  $$
      \forall k\le b(d)\quad M(k,g(d,k))
      \qquad\text{for each such unary }b.
      \tag{2}
  $$

The program quantifiers here range externally over standard programs with actual proofs. The clock quantifier in (2) ranges over the model's entire indicated interval.

Indeed the first situation contradicts (1). In the second choose $i$ large enough that $F_i$ dominates $g$ at $d$ and $(*)$ holds if (30k) holds. Taking $b(p)=F_{i+1}(p,0)$ contradicts $(*)$ in $B$.

Conversely suppose (30k) fails. If no $i$ gives (1), the requirements $\neg M(k,F_i(d,k))$ for one new constant $k$ are finitely consistent with $A$. Take the largest of finitely many indices, using monotonicity under inclusion. Compactness and domination give the first situation.

Otherwise fix $i$ giving (1). For each standard $j$ the theory
$$
             B+\forall k\le F_j(d,0)\quad M(k,F_i(d,k))
$$
is consistent. An inconsistency would give a proof in $B$ that some clock through this bound passes. By (1) no clock passes in $A$. This gives a correct finite test in $S$ with $F_j$ in place of $F_{i+1}$. The trace argument for $2\Rightarrow1$ works for any fixed $i,j$, contrary to the assumption. Again take the largest $j$ in a finite list and apply compactness. The resulting model gives (2) with $g=F_i$.

## Recovering the stronger termination requirement

Fix a model $N$ of $B$ satisfying (2). Write $k_0$ for its least working exponent. In (30f) the programs $a$ are provably total in $T+\neg\sigma$. Their termination in $N$ at $d$ needs proof, since $N$ satisfies $\sigma$.

Given one such $a$, form a program $b$. Return zero on an invalid contradiction proof $p$. Otherwise race $a(p)$ against the search for the first $k$ with $\neg M(k,g(p,k))$. Return the output of $a$ if it finishes first, or the exponent $k$ if the search wins. The program $b$ is provably total in $T$. Under separation $a$ finishes, and under equality a working clock passes.

In $N$ the search cannot win. It would return $k=b(d)$ with no miss through $g(d,k)$, contradicting (2) at its own output. Hence
$$
                       a(d)\downarrow\ =b(d)<k_0 .
$$
The strict inequality follows from (2) once more. This gives all of (30f) in the very same $N$.

Conversely, suppose $A\vdash\forall k\,M(k,g(d,k))$, as in (1) for $g=F_i$. For each $T$-provably total $b$ write a program which returns immediately unless $p$ is the least contradiction proof. In that case check $M(k,g(p,k))$ for every $k\le b(p)$ and return only if all checks succeed. This program is provably total in $T+\neg\sigma$. Its termination at $d$ in any $N$ satisfying (30f) gives (2) for this $b$. Thus once (1) holds, the replacement works in both directions model by model.

The first situation is (30g). The second requires more than $k_0>b(d)$ for every $T$-provably total $b$. One bound on missed lengths must work throughout all these intervals. For the changed language in [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language), the large least index is possible but the sign is already decided in $S$ by the first proof. Accordingly every proposed $g$ there must leave an earlier failing candidate whose error comes too late, when the least working index exceeds all the $b(d)$.

The open step for the ordinary SAT search is to establish either model situation or prove $(*)$ for one fixed index. The equivalence concerns reordering as in §22j. It does not determine the first sign of the original enumeration in (25).
