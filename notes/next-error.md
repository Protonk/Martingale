# How would we recognize the next error?

At the start of a trial in [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock), suppose the first sign was positive at $t$ and $q$ common errors have been confirmed. The current exponent is $k=q$. Can we tell, **before asking the clock**, whether it owes us a solution on the next formula?

When deleting a literal shortens the encoding, two earlier answers suffice. The time taken by one earlier success can also guarantee success on the new trial.

## One more literal

Use the very same search on each string, with its own budget $(|\varphi|+2)^k$. Write $v_k(\varphi)=1$ only for a verified assignment. A zero can mean either a timeout or an unsatisfiable formula. Look at

$$
 G=(\neg y)\land(x),\qquad F=(\neg y)\land(x\lor y).
$$

If the clock succeeds on $G$, it owes us an answer on $F$. Adding the literal $y$ to an existing clause can only make the requirement easier to meet. Even if the added literal introduces a new variable, its value can be chosen arbitrarily when extending the old assignment.

**Criterion.** In the current sweep at $k$ there will be another common error if and only if at least one of the following happens.

* The clock fails on a consistent list of unit clauses, including the empty conjunction if allowed.
* Adding one literal to an existing clause changes a verified success to a failure at the same exponent.

One can prescribe just two tests per formula. Find the first clause of $F$ with two or more literal occurrences. Delete its first occurrence to make $F_1$ and its second to make $F_2$. Then

$$
                         F\equiv F_1\lor F_2. \tag{1}
$$

Any assignment satisfying the clause leaves a true literal after at least one of the deletions. Repeated literals cause no problem. Conversely each shorter clause implies the original. Evaluate both sides on the original variable set.

Suppose $W(k)$ fails. Choose a satisfiable miss with the fewest literal occurrences. It has no empty clause. Unless it is a unit list, at least one child in (1) is satisfiable, hence solved by minimality. So

$$
                 v_k(F)=0,\qquad v_k(F_1)\lor v_k(F_2)=1. \tag{2}
$$

Conversely either success supplies an assignment for $F$ itself. This proves the criterion by (32a). The argument works in $T$ without any assumption on the relative bit lengths of the strings. It uses the same solver throughout. In [§33](../paper/the-masters-tools.md#33-testing-a-proposed-state-count) the proposed descent needed a miss on a shorter input. Here the shorter input supplies a successful answer that we can check on the longer one.

## What the receiver knows before the mark

Keep the length order, lexicographic ties and instruction count of §§22l and 24a. Suppose deleting a literal from a nonunit clause makes the string earlier in that order, as for an explicit list with length fields that do not grow on deletion. At the start of the current trial every earlier trial at $k$ has finished without a miss. Otherwise the machine would already have changed clocks. The receiver can retain the marked bits for this sweep.

Read $p(F)=v_k(F_1)\lor v_k(F_2)$ from those records. For unit lists use consistency and for an empty clause use zero. By (1), $p(F)$ is **exactly** the satisfiability bit of $F$. Before the clock runs we know which trials require success. At the mark we know whether one has failed.

| Prior bit $p(F)$ | Mark $v_k(F)$ | Conclusion |
| ---: | ---: | --- |
| 0 | 0 | Unsatisfiable. Continue. |
| 1 | 1 | Verified success. Continue. |
| 1 | 0 | Both programs err on $X(F,t+s)$, where $s$ is this instruction number. |

The fourth combination contradicts verification. For the last row the receiver can recover a witness by replaying one successful child, or directly from the units. The original machine still performs its exhaustive check. Skipping it would change later instruction numbers and hence the marked graphs.

If the encoding puts a child later, the receiver can run the two tests separately. A positive answer still certifies satisfiability. Two zeros alone then leave the question open. The global equivalence (2) with the unit exception survives because its proof minimizes occurrences.

**A count can force a miss without naming it.** Suppose deletions strictly shorten bit length. For each length $n$, sum $p(F)$ over the formulas of that length to obtain $P_k(n)$, the number of successes due according to earlier answers. Separately sum $v_k(F)$ to get $A_k(n)$, running the same clock on the whole length even if the actual machine would move on. The first missed length is exactly

$$
                 r(k)=\min\{n:P_k(n)>A_k(n)\}
$$

whenever either side exists. Up to and including that length the earlier answers are correct. At that length a deficit of $j$ means exactly $j$ missed formulas, of which only the first contributes to this sweep of §24a. Beyond the first missed length the earlier records can themselves be wrong.

## Which successes leave room for an error?

For Levin search there is a fixed integer $c\ge1$ such that, whenever $k\ge c(h+1)$, success at $h$ on **any** single deletion guarantees success at $k$ on the original formula. A fixed program tries the deletions, dovetails the unbounded search on them, and extends the first verified answer. If one child succeeds within its $h$ budget, this program and its universal simulation cost at most $(n+2)^{c(h+1)}$ on an $n$-bit input. The program never needs $h$ as an input. This uses the fixed-program simulation of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) as in §24a. Compare [Trevisan, Theorem 1](https://eccc.weizmann.ac.il/report/2010/034/download/#page=3), stated for 3SAT. We allow polynomial overhead and take $c$ large enough to cover the fixed unit-list solver too.

Thus, at a possible first miss with $k\ge c(h+1)$, the two earlier tests must satisfy

$$
           v_h(F_1)=v_h(F_2)=0,\qquad
           v_k(F_1)\lor v_k(F_2)=1. \tag{3}
$$

The receiver can obtain the $h$ bits by bounded replay. A success early enough rules out a miss. A later success proves that a solution is due and leaves open whether this clock will supply it. Even (3) does not assert $v_k(F)=0$.

## A whole family of late successes

There is a stronger necessary condition. In the ordinary ordered list of clauses, retain the positions and multiplicities of literals. In each clause pair off its **distinct** signed literals in order of first appearance, leaving one unpaired if necessary. Designate the first occurrence of each paired literal. Write $m$ for the total number of pairs.

Let $a$ cover all the fixed program simulations below, including the one just used. Take $c=2a$ throughout, leaving room for a second calculation with the same constants. For $k\ge4c$ put

$$
 u=\lfloor k/(2c)\rfloor,\qquad h=u-1,\qquad
 d=\max\{j:3^j\le(n+2)^u\}.
$$

**Proposition.** Let $F$ be a satisfiable miss of $n$ bits at $k$ such that every satisfiable proper deletion of literals succeeds at $k$. This holds at a miss of minimum occurrence count, and at the actual first miss when deletions come earlier. Then $m>d$. In the first $d$ pairs one can designate one occurrence per pair so that deleting any nonempty subset of those $d$ occurrences gives

$$
                          v_h=0,\qquad v_k=1 .
$$

There are $2^d-1$ different such strings. All have a common satisfying assignment with $F$ after restricting it to their remaining variables.

**Proof.** A clause with $r\ge1$ distinct literals has $r\le3^{\lfloor r/2\rfloor}$. Try one literal per clause and check the selected literals for consistency. There are at most $3^m$ choices. If $m\le d$, the time for the fixed search on a satisfiable input is at most

$$
           ((n+2)3^m)^c\le(n+2)^{c(1+u)}\le(n+2)^k.
$$

So $m>d$. On each of the first $d$ pairs allow three moves, leaving it alone or deleting either designated occurrence. If any of these $3^d$ formulas succeeds at $h$, the original search can succeed in time at most

$$
           ((n+2)^{h+1}3^d)^c\le(n+2)^{2cu}\le(n+2)^k ,
$$

again impossible. To justify the uniform program, run a separate computation for each possible prefix length $j=1,\ldots,m$ in round robin. In computation $j$ dovetail the searches on the $3^j-1$ changed strings. Extend any verified answer. The extra factor for the $m$ computations is polynomial in $n$. Starting them lazily avoids preparing longer lists before the shorter ones can run. Neither $d$ nor $k$ needs to be given to the program.

Finally fix one true occurrence per clause under a model of $F$. In each pair designate for deletion an occurrence other than that fixed one. All subsets preserve the model. Distinct subsets change different literal multiplicities at specified clause positions. Every nonempty subset gives a proper deletion and so succeeds at $k$, proving the claim.

These are many misses at **one smaller exponent**. The actual machine at that exponent stops at its first miss. The large number of related formulas gives no corresponding number of common errors.

## What if we see the whole family?

Fable's reply distinguishes the direction in which a solution transfers. A success at a smaller exponent on a deletion can give a success at a larger exponent on the parent. A failure at the smaller exponent leaves the larger one open. This matters when reading the proposition backwards.

Write $L(k)$ if some formula with $m>d$ has the indicated family of $2^d-1$ proper deletions, all successful at $k$, all failing at $h$, with one common satisfying assignment. Compute $d$ from the length of that parent, and impose **no** condition on its own answer. Then in $T$, for $k\ge4c$,

$$
            \neg W(\lfloor k/2\rfloor)\ \Longrightarrow\
            L(k)\ \Longrightarrow\ \neg W(h).
$$

For the first implication take a miss of minimum occurrence count at $\lfloor k/2\rfloor$. The two simulations in the proposition need exponents at most $a(1+u)$ and $2au$, both at most $\lfloor k/2\rfloor$. So there are more than $d$ pairs and every indicated deletion fails at $h$. Each preserving proper deletion succeeds at $\lfloor k/2\rfloor$, hence at $k$. The other implication uses any one of these deletions. In particular, in any model with a least working exponent $k_0\ge4c$, the family occurs at $k_0$ itself. This is conditional on the model. It supplies no such model.

There is a way to see the difference **within a single sweep**. Suppose deletions strictly shorten the encoding and $k$ fails. Let the actual first miss have length $n=r(k)$, with $d$ calculated at that length. Try the first $3d$ pairs. The same two costs now have exponents bounded by

$$
              a(1+3u)\le4au\le k,\qquad a(u+3u)=4au\le k.
$$

Thus $m>3d$, and none of the changes on these pairs succeeds at $h$. Reserve the first $d$ pairs. Fix one true occurrence per clause as before and delete a preserving occurrence in any nonempty selection of the **last $2d$ of these $3d$ pairs**. This gives $2^{2d}-1$ distinct earlier parents, all solved at $k$.

Each deletion costs at most one pair and leaves the first $d$ pairs in their original order. On a new parent the recomputed depth $d'$ is at most $d$. Its first $d'$ pairs therefore give the entire family again. Each preserving deletion is still a change on the original $3d$ pairs and is shorter than $n$, so it fails at $h$ and succeeds at $k$.

Let $\lambda(k)$ be the earliest length exhibiting $L(k)$. Deleting one chosen occurrence from each of the last $2d$ pairs gives

$$
                   r(h)<\lambda(k)\le r(k)-2d .
$$

For the strict inequality take one child of a family at $\lambda(k)$. Thus even the **first** such family has a successful parent. In (2) the failure of the parent is essential. Including it gives the equivalence Fable used.

## What remains to be forced

Assume $T$ consistent. For any fixed standard $c$ a finite check excludes a positive first sign through $4c$. Thus in $T$ under $e_+(t)$ the unit exception is unavailable at $k=t$. The question of the $(t+1)$st common error becomes

$$
 T\ \vdash\ \forall t\ \bigl[e_+(t)\ \longrightarrow\
 \exists F\,\bigl(v_t(F)=0\ \land\ (v_t(F_1)\lor v_t(F_2))=1\bigr)\bigr],
$$

where $F$ has a nonunit clause of size at least two. Can the first proof force a failure of this single rule for adding a literal? The criterion recognizes the failure if it occurs. Existence remains open. The first line of (25) requires failure at arbitrarily large exponents in the model.

**Finite checks.** In Sage's Python I checked (1) for every pair of positions under every assignment on two variables, taking up to two ordered clauses of lengths zero through three and also single clauses of length four. This gave 148,416 checks on 7,567 formulas. For the 20,844 satisfying formula-assignment pairs I checked the construction of distinct deletions preserving the assignment.

On the 32 deletions, including the original, of $(x\lor\neg y\lor y)\land(\neg x\lor y)$ I checked all $2^{19}$ possible sound success records. The first missed formula in occurrence order was always the first failure of the local test, with the unit case included. Grouping by literal count, the first deficit always gave the exact number of misses in that group. These calculations check the combinatorics. The time estimates use the simulation argument above.

For the additional $2d$ pairs I sampled 128 lists at each depth $d=1,2,3$ with repeated signed literals and a designated true literal per clause. Across 10,368 new parents the first $d$ pairs survived in order. On 62,592 further deletions I checked that deleting in two stages gave the same string as deleting the combined set from the original, with the designated true literals still present.
