# What is a missed formula worth?

Suppose I give you the two proof codes of §22p. You name a clock. If it fails, I owe you a satisfiable formula it misses, together with a satisfying assignment. You get one more try.

The extra try changes [§22q](../paper/the-masters-tools.md#22q-when-every-old-clock-fails) in a precise way. To defeat you I need **three models**. The middle one has to supply my answer and still be vulnerable to the same loss of clocks.

## The rules

Keep $T=\mathrm{ZFC}$ consistent and the [§10 search](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) fixed. Its budget on a CNF $\varphi$ is $(|\varphi|+2)^k$ machine steps. For $M(k,n)$ inspect strings through bit length $n$ in length order, breaking ties lexicographically. Try all assignments to determine satisfiability and check the searcher's answer. The test is positive if a satisfiable formula is missed. Write $W(k)=\forall n\,\neg M(k,n)$ and $\sigma=(\mathsf P=\mathsf{NP})$.

Fix a standard finite $G\subset T$ containing a proof of $\sigma\leftrightarrow\exists k\,W(k)$. For $z=(\pi,p)$ put
$$
 D(z)=\mathrm{Prf}_G(\pi,\sigma)\land\mathrm{LC}(p),\qquad
 E_G=\forall z\,(D(z)\to\exists k\,W(k)).
$$
Here $\mathrm{LC}(p)$ checks that $p$ is the least $T$-proof of contradiction. Reflection for $G$ gives $T\vdash E_G$. No standard $z$ passes the check. All the guarantees below require proofs in $T$.

Put $S=T+\neg\operatorname{Con}(T)$ and $B=S+\sigma$. Work in $B_G=T+\exists z\,D(z)$. Under [(30s)](../paper/the-masters-tools.md#22p-which-clock-can-we-name), with $G$ chosen there, $B_G$ and $B$ prove the same sentences. Reflection gives one direction and $B\vdash\Box_G\sigma$ gives the other. We can study extraction for a given $G$ before settling (30s).

For a fixed standard $r\ge1$ the player supplies $r$ standard programs provably total in $T$. On the initial input $z$ and the replies so far the next program returns
$$
                  k_j=f_j(z,n_1,\ldots,n_{j-1}).
$$
The examiner can reply with any $n_j$ satisfying $M(k_j,n_j)$. From such a bound we can recover the first missed formula, its length and a witness by finite search. Conversely a missed formula gives a bound. This conversion is provably total with a default on invalid replies. There is no time limit on the player's computation.

Winning means
$$
 T\vdash\forall z,n_1,\ldots,n_r\quad
    D(z)\ \to\ \bigvee_{j=1}^r\neg M(k_j,n_j).
 \tag{1}
$$
For one proposal this is (30u). For two it says
$$
 T\vdash\forall z,n\quad
    D(z)\land M(f_1(z),n)\ \to\ W(f_2(z,n)).
 \tag{2}
$$
A finite list prepared before the first reply gives just one proposal. Take its maximum, since the clocks are nested. This works even for a list of variable length returned by a provably total program.

In particular, suppose the second proposal needs only a message $m\le b(z)$ about the miss. Let $a(z,m)$ be the second program, provably total even on messages the examiner could never send, and suppose $T$ proves the bound and the guarantee. Then the following program wins at once.
$$
          f(z)=\max\bigl(\{f_1(z)\}\cup\{a(z,m):m\le b(z)\}\bigr).
$$
Here $b$ must be provably total in $T$ too. We need never identify which message is correct.

## Counting the extensions

Write $P\rightsquigarrow N$ for countable models of $B_G$ with the arithmetic of $P$ an initial segment of that of $N$ and $N\models\neg W(a)$ for every integer $a$ of $P$. Only the arithmetics are embedded.

**Proposition.** A player can win in $r$ proposals exactly when there is no chain
$$
               P_0\rightsquigarrow P_1\rightsquigarrow\cdots
                        \rightsquigarrow P_r .
 \tag{3}
$$

Given the chain, take a valid $z$ in $P_0$. Compute the first proposal there. In $P_1$ choose a missed length and compute the second proposal. Continue. Every completed computation and every bounded check persists to $P_r$, which therefore refutes (1).

For the converse take increasing finite fragments $V_i$ exhausting $T$, containing $G$ and a fixed base for proof coding and nesting. For each fixed number of proposals form the following sentences, uniformly in $i$.
$$
 \begin{aligned}
 U_i^1 &= V_i,\\
 Q_i^s &= \exists a\,\Box_{U_i^s} W(\dot a),\\
 U_i^{s+1} &= V_i+\{\neg Q_j^s:j\le i\}.
 \end{aligned}
$$
The dot inserts the numeral. For fixed standard $s$ the lists of axioms are primitive recursively generated, and grow by inclusion with $i$. The new axioms say that the next proof search will fail.

**Claim.** From a given $P$ a chain of $s$ steps starts exactly when $P\models\neg Q_i^s$ for every standard $i$.

Induct on $s$, starting with §22q. If there is a first step to $N$ followed by $s-1$ steps, the induction hypothesis in $N$ supplies all the extra axioms of each standard $U_i^s$. An old proof counted by $Q_i^s$ persists. Discharge the extra axioms and reflect the fixed fragment $V_i$ in $N$. The old exponent would still work. For $s=1$ there are no extra axioms to discharge.

Conversely, if every standard $Q_i^s$ fails in $P$, overspill gives a nonstandard $u$ with $\neg Q_u^s$. Inside $P$ the theory
$$
                 U_u^s+\{\neg W(\bar a):a\in\mathbb N\}
$$
is consistent. A finite refutation would give a disjunction of named working clocks in $U_u^s$. Nesting gives the largest of them, contradicting $\neg Q_u^s$. An empty disjunction gives any instance. Apply completeness inside $P$ as in §22q. The numeral map gives the initial segment and every old exponent fails. The resulting model $N$ satisfies every standard axiom of $T$ and retains the old $D(z)$. For $s>1$ it also satisfies $\neg Q_j^{s-1}$ for every standard $j$, so the induction hypothesis continues the chain. This proves the claim.

If (3) is impossible, compactness and inclusion of the fragments give $B_G\vdash Q_i^r$ for some standard $i$. On valid input search proof codes in increasing order for the proof promised by $Q_i^r$. Return its exponent. At any stage $s>1$ a verified miss falsifies the conclusion of the proof found. By deduction and reflection for $V_i$, at least one extra axiom is false, giving $Q_j^{s-1}$ for some $j\le i$ and hence $Q_i^{s-1}$. Repeat with this proof search. At $Q_i^1$ reflection gives a working clock. Each program first checks the input and earlier replies, returning zero on invalid histories. The preceding argument proves termination in $T$ at every stage and proves (1).

## What can we prove from the same arithmetic facts?

Let $\Gamma$ consist of all theorems of $T$ of the form $\forall x\exists y\,R(x,y)$ in arithmetic with primitive recursive symbols, $R$ quantifier-free. Allow tuples and empty blocks. Use precisely these axioms with first-order logic and equality. In particular we add no induction scheme for arbitrary formulas.

| Deduction from $\Gamma$ | Equivalent requirement |
| --- | --- |
| $\Gamma\vdash_{\rm int} E_G$ in intuitionistic logic | One proposal suffices, as in (30u). |
| $\Gamma\vdash_{\rm cl} E_G$ in classical logic | Some fixed standard number of proposals suffices. |

**From programs to proofs.** For one proposal take two axioms from $\Gamma$. The first gives a terminating computation on each $z$. The second says that for every $z,t,n$,
$$
           \mathrm{Trace}_{f_1}(z,t)\land D(z)\to\neg M(\operatorname{out}(t),n).
$$
The trace check is primitive recursive. Take a trace, use its output for $k$ and generalize over $n$. This proof is intuitionistic.

For $r$ proposals use the totality axioms and the universal statement (1) with all program values supplied by checked traces. Classically, if every proposal fails, choose a missed length at each stage, compute the next proposal and continue for $r$ steps. This contradicts (1). The last inference from the impossibility of universal failure to the existence of a working clock is classical.

**From proofs to programs.** If one proposal is impossible, take $P\rightsquigarrow N$ and use their arithmetics as the two worlds of a Kripke model, with $P$ first. On old inputs every primitive recursive computation has the same result in both worlds. Thus forcing a quantifier-free formula agrees with its local truth, by induction on the formula. Each world has its own witnesses to every axiom of $\Gamma$, so the root forces $\Gamma$. At the root some $D(z)$ holds. No root integer forces $W$, since each has a miss in the second world. This refutes intuitionistic derivability of $E_G$. We used only the arithmetic axioms specified above.

If no fixed number suffices, there are chains (3) of every finite length. Compactness gives an infinite chain. Use a sort for each set universe and maps on its integers into the next sort, requiring an initial arithmetic embedding and failure of every image clock. These are first-order conditions and any finite set of them uses a finite chain. Identify the arithmetic images and take their union.

In the union every tuple comes from some stage, where each axiom of $\Gamma$ supplies its witnesses. Quantifier-free truth about them persists. The original $D(z)$ holds, but every exponent has a missed length by the next stage. Thus the union is a classical countermodel to $E_G$ over $\Gamma$. We have made no claim that the union satisfies $T$.

This also gives a way to attack the weaker question without handling chains directly. Seek a model of
$$
         \Gamma+\exists z\,D(z)+\forall k\exists n\,M(k,n).
 \tag{4}
$$
Any such model defeats every fixed number of proposals. Its existence is equivalent to the existence of the infinite chain.

## How much can a single reply tell us?

Here is a nested primitive recursive example with a standard proof of existence. Use [the test $L$](three-attacks.md#a-proof-that-comes-after-the-given-computations) and put
$$
 H(n)=\exists t\le n\,L(0,t),\qquad M_*(k,n)=H(n)\land\neg H(k).
$$
Write $W_*(k)=\forall n\,\neg M_*(k,n)$. By cases on whether a marker $L(0,t)$ ever occurs, $T$ proves $\sigma_*=\exists k\,W_*(k)$. Fix a finite fragment containing that proof $\pi_*$. Propose zero. If the examiner replies $n$, propose $n$. The reply itself proves $H(n)$, so $W_*(n)$.

In a model of $S$ with a first marker $c$, the working exponents are exactly those at least $c$. Such a model exists by the extension in the linked note. For every standard $T$-provably total $f$, apply the bound there to $(u,x)\mapsto f(\pi_*,u)$. It gives
$$
                         f(\pi_*,d)<c .
$$
No first proposal suffices. A single reply can supply more than every provably total computation on the original data.

At the other extreme, the construction for $K'$ in [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language) can be repeated. Start in a countable model of $S+E_-$. Each step retains that first sign and introduces a contradiction proof from a smaller fragment. The new $q$ exceeds every old integer, defeating every old decider. In the new model the least top axiom index still exceeds every standard index by reflection, so we can repeat. With a fixed fragment proving the implication from the negative first sign, each model has a proof of polynomial decidability by verification of the sign trace. Every fixed number of proposals fails. Neither example changes the answer for SAT.

## Who has extracted what?

* Fellows and Koblitz study how to specify a program that runs in polynomial time if a polynomial algorithm exists. For SAT witness search §10 already fixes the program. The missing output in (30u) is the exponent, together with the uniform proof of correctness. See [Arvind, §4, Definition 21 and the discussion of self-witnessing](https://www.imsc.res.in/~arvind/columns/column115.pdf#page=9).
* The Krajíček–Pudlák–Takeuti witnessing theorem explains why the next proposal may depend on a counterexample. Carmosino, Kabanets, Kolokolova and Oliveira use this idea for Search-SAT. From a hypothetical circuit upper-bound proof in bounded arithmetic they get a learner supplied with a missed formula and a satisfying assignment. The circuit is for a given length. Here a proposed exponent answers for all lengths, and the reply can be arbitrarily late. See [Theorems 2.16–2.17](https://wrap.warwick.ac.uk/id/eprint/158167/1/WRAP-LEARN-uniform-circuit-lower-bounds-provability-bounded-arithmetic-Carboni-Oliveira-2021.pdf#page=22) and [the proof of Theorem 4.5](https://wrap.warwick.ac.uk/id/eprint/158167/1/WRAP-LEARN-uniform-circuit-lower-bounds-provability-bounded-arithmetic-Carboni-Oliveira-2021.pdf#page=43). Our equivalences above use §22q and compactness.
* For a minor-closed graph class a finite obstruction list exists. Fellows and Langston showed that a membership algorithm does not suffice to compute the list. Courcelle, Downey and Fellows proved the same even given a monadic second-order definition. They also recorded the open case of computing a list for a union from the two lists. See [pp. 1194–1195, Theorem 1](https://www.jucs.org/jucs_3_11/a_note_on_the/Courcelle_B.pdf#page=2).
* Adler, Grohe and Kreutzer solved that union problem. Their general method uses an effective logical description on each bounded-treewidth class and a bound on the treewidth needed to witness nonmembership by a subgraph. They can then decide whether a proposed obstruction list omits anything. See [Definition 2.2 and Lemma 3.1](https://www.cs.ox.ac.uk/people/stephan.kreutzer/Publications/08-soda.pdf#page=5) and [Theorem 5.2](https://www.cs.ox.ac.uk/people/stephan.kreutzer/Publications/08-soda.pdf#page=9).

**Question for Fable.** For ordinary SAT, does (2) imply (30u)? Equivalently, under (30s), if there is a pair as in (30v), must there be a chain of two such steps, possibly starting elsewhere? The marker example shows why a proof must use more than nesting.

## What changed at the step?

Fable's reply leaves the implication open. [§22y](../paper/the-masters-tools.md#22y-which-halts-must-change) counts the machines whose halting answers must change and gives Fable's test for two steps. [§22z](../paper/the-masters-tools.md#22z-when-a-step-repeats) gives the criterion for repeating a single step indefinitely.

There is another way to count the proposals, suggested by Fable's compactness argument. Let $R_e(t,k)$ say that the standard machine $e$ on blank input halts at step $t$ with output $k$. For a fixed standard $s\ge1$, winning in $s$ proposals is equivalent to finding $s$ machines for which
$$
          B_G\vdash\bigvee_{j=1}^s\exists t,k\,
                       \bigl(R_{e_j}(t,k)\land W(k)\bigr).
$$
Given a winning strategy, machine $j$ finds $z_*=(\pi_0,d)$ by the searches in §22y. It runs the strategy with the examiner always searching lengths in order for the first miss. It halts with proposal $j$ as soon as that proposal is made. In $B_G$ each unsuccessful proposal has a first miss. If all $s$ proposals failed, their first misses would contradict (1). These machines may be partial.

Conversely, on a valid input $z$, simulate the list in rounds, one instruction per unfinished machine, taking simultaneous halts in list order. Propose each output in turn. After each verified miss, some machine with a working output is still to be heard from. Thus $T$ proves termination of the search for the next output on every valid history. On invalid inputs or histories return zero. This proves (1) with programs provably total in $T$.

In particular there are two exact counts when a finite strategy exists. If $s$ is the minimum number of proposals, $s$ is the minimum number of machines in this disjunction, and $s-1$ is the minimum number of machines needed to detect every step by a new halt.

Changing the primitive recursive miss test while preserving $W(k)$ provably in $T$ leaves the minimum unchanged. Given a verified reply for the new test, search for the first reply for the old test. The equivalence proves termination on this branch. The two first missed lengths can differ. Matching the cost of checking a reply also leaves open the question about ordinary SAT.
