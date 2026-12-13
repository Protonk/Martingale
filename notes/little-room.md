# A little room

One question whose code fits in the room will tell the two arithmetics apart. Give a solver the answers to **all** the questions whose codes fit. Can it quickly find a satisfying assignment on the first formula missed by the smaller model's winning clock?

## What has to fit and what cannot fit

Use [the wait after $i$ payments](odd-waits.md#what-fits-between-the-two-misses) in a countable $N\models R$, with $T=\mathrm{ZFC}$ consistent, $R=T+E_+$ and $t$ the first positive stage. Suppose $N$ has least working exponent $k_0$ for the unchanged Levin search of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape). For $i<k_0$ put
$$
            a=\max\{t,k_0,r(i-1)\},\qquad b=r(i),
$$
where $r(i)$ is the first missed length at clock $i$ and $r(-1)=0$. Assume $g(a)<b$ for every standard unary program $g$ provably total in $T$. This is the nonstandard score condition. **Whether the SAT search admits such a gap is open.**

Call a number *old* relative to a particular arithmetic $C$ when it belongs to $C$. Let $\mathcal C$ be the family of initial segments of the integers of $N$ containing $a$, lying wholly below $b$ and isomorphic to the arithmetic of a countable model $P$ of $T$. For $C\in\mathcal C$ identify the integers of $P$ with $C$. Every such $P$ sees the same first sign and has least working clock $i$. We compare arithmetics only.

It is useful to have the exact rule for putting something in and keeping something out. If $a\le u<v\le b$, then
$$
 \boxed{\quad\exists C\ (u\in C,\ v\notin C)
        \quad\Longleftrightarrow\quad
        g(u)<v\ \text{for every such }g.\quad}                    \tag{1}
$$
This is the [lemma on fitting the smaller arithmetic](odd-waits.md#what-fits-between-the-two-misses) applied to $u,v$. In particular,
$$
 \begin{aligned}
 \bigcap_{C\in\mathcal C} C &= \{x:\exists g\quad x\le g(a)\},\\
 \bigcup_{C\in\mathcal C} C &= \{x:\forall g\quad g(x)<b\}.
 \end{aligned}                                                    \tag{2}
$$
Indeed a completed computation at an old input gives an old output. To omit $x$ beyond every $g(a)$ use $u=a,v=x$ if $x<b$. To include $x>a$ use $u=x,v=b$. The quantifiers over programs here are external.

For instance no $C$ contains $\lfloor\log_2 b\rfloor$. Exponentiating its successor would exceed $b$. The same goes for the result of any fixed standard number of successive binary logarithms. Yet every $C$ contains the code of the following program, with $i$ built in.

> Try SAT formulas in length order with lexicographic ties. Run clock $i$, verify the answer and check satisfiability exhaustively. At the first miss print the formula and the first satisfying assignment, then halt.

Its code is bounded by a provably total function of $a$. In $N$ this little program prints a string of length $b$. In every $P$ it runs forever.

## How many fit?

**Neither extremum in (2) is attained.** Recall that $Y(x,y)\ge h$ for positive $h$ requires $x<y$, $h\le y$ and that every unary program with a totality proof in $T$ of code at most $h$ finish on all inputs through $x$ within $y$ steps with output below $y$.

Take any fitting $P$. For every standard $h$, $P$ agrees that the programs proved total through $h$ are all total. There are just finitely many actual proofs to use. By overspill take a nonstandard $H$ in $P$ with this property. Then
$$
                    P\models\forall x\,\exists y\quad Y(x,y)\ge H.
$$
For each $x$ take a common bound on the internally finite list of computations. The finite score check at old $x,y,H$ persists in $N$.

* At $x=a$ this gives an old $y$ above every $g(a)$. By (1) we can fit another arithmetic below $y$, strictly inside $C$.
* For **every** old $x$ this gives $Y(x,b)\ge H$ in $N$, by monotonicity in the second argument. Take in $N$ the largest $u<b$ with this property. It lies beyond $C$, since otherwise its successor would still be old. Yet $Y(u,b)$ is nonstandard. By (1) we can include $u$ in a strictly larger fitting arithmetic.

The second argument also works with $b$ replaced by any number above $C$ and below $b$. Between two different fitting arithmetics we can insert another by taking that number in the larger one.

**There are continuum many distinct ranges, even for copies of one and the same $P$.** Fix the whole intersection in (2) pointwise. It is a proper cut of $C$ closed under exponentiation. Apply [Saeideh Bahrami, thesis abstract, results (1) and (2)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6D4662823009F3B5EBD2834837AB4E6C/S1079898619000076a.pdf/div-class-title-self-embeddings-of-models-of-peano-arithmetic-div.pdf#page=1) to $C$ on both sides with $n=0$. The ranges all lie in $C$. Here is also a direct way to see the branching using [Bahrami and Enayat, Theorem 3.3](https://arxiv.org/pdf/1703.02588#page=13).

Given a finite list of elements of $C$, take the first line of (2) with the maximum of the list and $a$ as input. This gives a cut containing the list and the original intersection. It is closed under exponentiation by composition, and the overspill argument above makes it proper. Choose $m$ in $C$ above the cut. In $P$, for each standard finite list of bounded formulas, all existing least witnesses on parameters through $m$ have a common bound. Apply overspill to initial lists of formula codes, using satisfaction for the set structure of arithmetic in $P$. We obtain one bound in $C$ for all standard formulas. Theorem 3.3, with distinguished elements zero, now gives a proper initial self-embedding fixing that cut. The two standard systems over the cut agree since the source and target are identical.

Start with the identity on $C$. Given an embedding $e$ and finitely many values already frozen, precompose with such a self-embedding fixing their arguments. The range shrinks. On one branch keep this smaller map. On the other keep $e$ and freeze a value lost in the shrinkage. Along each branch freeze also the next argument in an enumeration of $C$ and the preimage of the next target element if it is still in range. Ranges only shrink. At the limit every argument has an image and every element remaining in all the ranges has a frozen preimage. The range is their intersection, hence initial. Two branches that split cannot give the same range.

## One question gives it away

Ask each model its own halting question about the displayed program. Write $D_i$ for the assertion that it halts. The program has the same code in each. Every smaller model answers no. The upper model answers yes. The parameter $i$ can be nonstandard. This need not give a standard blank-input program distinguishing the models.

Both answers come with proofs that fit. By [§8](../paper/the-masters-tools.md#8-agreement-on-all-graphs), from the trace at $t$ we can compute a $T$-proof of contradiction. Append the two deductions by explosion. The codes of the resulting $T$-proofs of $D_i$ and $\neg D_i$ lie in the intersection in (2), by bounding the constructions on all inputs through $a$.

**Neither answer has an old proof in any fixed standard finite fragment of $T$.** Reflect a proof of $D_i$ in $P$. Carry a proof of $\neg D_i$ up and reflect it in $N$. Either would contradict the answer there. These are internal proof codes, with the numeral for $i$ inserted in the same standard formula.

For an odd gap the same holds for both parity predictions **even with a working clock supplied as a premise**. Take $j=k_0^N$. Both models have $W(j)$. One refutes the implication from $W(j)$ to an even least exponent and the other refutes the implication to an odd one. A proof in the smaller arithmetic from a fixed standard fragment would make its conclusion true in both.

Even the upper model's answers to every halting question through any old address $x$ fit together in every arithmetic containing $x$. Their table is an integer below $2^{x+1}$. The smaller model has that integer. Its own halting table disagrees with it as soon as the list includes our program.

## Where does the assignment go?

Let $F$ be the first satisfiable formula missed by clock $i$ in $N$ and let $w$ be its first satisfying assignment, one bit per distinct variable in order of occurrence. For every old $x$, the first $x$ bits of $F$ fit in the smaller arithmetic. So does the prefix of $w$ through that many positions, padded with zeros if necessary. In either case the bits can be stored below $2^x$.

The same halting oracle can tell us **which** bits. Give it a fixed program with inputs $i,p$ and a bit choosing the formula or the assignment. Run the search above. Halt only if the requested string has a one at position $p$. For every old $p$ this is an old question. Even if the upper answer is yes, the smaller arithmetic never finishes the search.

With unrestricted addresses a solver given $F,i$ can ask for the assignment bit by bit in a standard polynomial in $b$. Use a halting oracle on program and input pairs with delimited binary fields. There are at most $b$ questions of length $O(\log(b+2))$, since $i<b$. Charge for writing the query and one step for the answer. The oracle does the unbounded search.

## What all the old answers cost

Give the solver the entire $b$-bit string $F$. Now allow **any** binary oracle with a fixed answer at each address, even one chosen for $F$. Count internally in $N$, with a finite coded run there. The solver is deterministic and may have advice. We charge the length $m$ of a delimited description containing both the machine and its advice.

Put $L=\log_2(b+2)$ and $\ell=\lfloor L\rfloor$. Every old integer is below $\ell$, for every fitting arithmetic. Count by $q_*$ the **distinct** addresses at least $\ell$ queried on the successful run. Number binary questions injectively by integers, for instance by prefixing a one. Assume $m$ belongs to some fitting arithmetic.

**Claim.** There is a fixed standard $c$ such that any such run producing a satisfying assignment within $(b+2)^d$ steps, $d\ge1$, requires
$$
                     q_* > (i/c-d-3)L.                           \tag{3}
$$
The right side is useful when the clock that missed is sufficiently large compared with the time allowed to the oracle machine.

Suppose a run takes $\tau$ steps and asks $q$ distinct questions altogether. A single ordinary program can try all descriptions and all lists of replies in order of increasing total cost. At stage $s$ try all pairs of strings of combined length at most $s$, simulating each for $2^s$ steps. On each new address read the next bit of the reply string. Reuse it on every repetition. Discard a trial that runs out of bits. Check every proposed assignment directly against $F$.

By stage $m+q+\lceil\log_2(\tau+1)\rceil$ one trial has followed the successful run. It need never decide which answers were true. The number of trials is at most exponential in the stage, and simulation, table lookup and verification cost polynomial time in $2^s+b+2$. Apply the fixed-program simulation of §10 to this **one** program, allowing polynomial overhead. For the universal search bound see [Trevisan, §2.1, Theorem 1](https://eccc.weizmann.ac.il/report/2010/034/download/#page=3), stated for 3SAT. Here the verification is for the manuscript's CNF encoding. For a standard $c$ the fixed search therefore succeeds within
$$
                 2^{c(m+q)}(\tau+b+2)^c
$$
steps. Since it missed at $i$, this exceeds $(b+2)^i$. Now $m<\ell$, $q\le\ell+q_*$ and $\tau+b+2\le(b+2)^{d+1}$. Taking logarithms gives (3).

If $i$ is nonstandard and $d$ is standard, the number of distinct questions that escape **every** fitting arithmetic exceeds every standard multiple of $\log_2(b+2)$. Repetition of old questions cannot evade the bound. A reply carrying a witness or a waiting time would be a different channel.

Still assuming $i$ nonstandard, apply this to the bit queries above. If the number of variables belonged to even one fitting arithmetic, every position would belong to it and so would every question. Consequently for every $C\in\mathcal C$ and every $x\in C$, the first $x$ bits of $w$ have a code in $C$, yet $|w|\notin C$. The length conclusion also follows directly from [the exhaustive search bound in §24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock). If the variable count were old, so would be the number of assignments, hence there would be fewer than $b$ of them.

If $i$ is standard, the smaller model already supplies a working standard clock on all standard inputs. This implies $\mathsf P=\mathsf{NP}$ externally, by checking finite runs. We have no right to exclude that case. Thus, assuming ordinary $\mathsf P\ne\mathsf{NP}$, every gap under discussion would have the strong conclusion. The quantitative bound itself needs no separation assumption.

The short program at the start does recover the assignment if allowed to finish in $N$. The obstruction concerns the time allowed to use the information. Existence of such a gap for the fixed SAT search, in particular one with $k_0-i$ odd, remains open.
