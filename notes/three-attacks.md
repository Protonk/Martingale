# How much of a language can a small machine get right?

The useful comparison is between the cost of specifying a solver **with its clock** and the position of its **first** error. Can an initial segment retain the whole solver and omit every error? Wojciech Kowalczyk made this work for finite automata in 1982. Two later attempts on SAT show what each side of that comparison costs.

## The question here

Use the [fixed SAT assignment search](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) and the [two bounds](two-search-bounds.md). Assume $T=\mathrm{ZFC}$ consistent. Put $S=T+\neg\operatorname{Con}(T)$, $\sigma=(\mathsf P=\mathsf{NP})$, $A=S+\neg\sigma$ and $B=S+\sigma$. In a countable model $N$ of $S$, let $d$ be the least code of a $T$-proof of contradiction. Let $I_N$ be the union of the intervals through $b(d)$ over standard programs $b$ with actual totality proofs in $T$.

At exponent $k$ the search has $(|\varphi|+2)^k$ machine steps on $\varphi$. Test CNF strings in order of bit length, breaking ties lexicographically. Check the returned assignment and use exhaustive search to establish satisfiability. Write $M(k,l)$ if a satisfiable formula is missed through length $l$, $r(k)$ for the first missed length when one exists, and $W(k)$ if none exists. The clocks are nested, so a miss at a larger exponent is also a miss at each smaller exponent.

In [§22o](../paper/the-masters-tools.md#22o-a-working-clock-beyond-the-initial-segment), $N\models B$ and the least working exponent $k_0$ is outside $I_N$. Every exponent in the segment fails. Can we choose **one** standard program $g$ provably total in $T$ with
$$
              \forall k\in I_N\qquad r(k)\le g(d,k)?
$$
We may choose $g$ after $N$. A single miss outside the segment defeats every $g$. There is a second possibility. All first misses may lie in the segment, and for each proposed $g$ a different exponent may outlast its bound. The two possibilities call for different constructions.

## Two attempts that fell short for SAT

### 1. Give the solver a very late cutoff

For a total computable $H$, hardwire $m$ into a program that computes $H(m)$, solves SAT exhaustively on formula codes through $H(m)$ and gives up beyond it. For each fixed $m$ the initial computation takes constant time as a function of the input length, and there are only finitely many codes to solve. Thus each program admits a polynomial clock. To beat a bound on first errors indexed by the solver, the argument also needs a small index for the clocked program as $m$ varies. In particular, the clock must allow time to compute $H(m)$ even on a tiny input. The short instruction to compute it gives no such estimate.

See [da Costa and Doria (2000), §§5.9–5.18](https://arxiv.org/pdf/math/0006079#page=13) and [Schindler (2000), pp. 1–3](https://arxiv.org/pdf/math/0007025#page=2). In Schindler's reconstruction even a polynomial index bound for the particular diagonal family would already imply $\mathsf P=\mathsf{NP}$. The general assertion for arbitrary computable cutoffs fails. The special case remains a separate burden.

Here is a check of the general obstruction using only outputs. Take a fixed effective enumeration of explicitly clocked solvers starting at zero. For $m\ge2$ set $L=m^m$ and list $L+2$ satisfiable formula codes $z_0<\cdots<z_{L+1}$. A cutoff at $z_j$ with explicit failure afterwards gives a distinct vector of verified successes for each $j$. The first $L+1$ solvers give at most $L+1$ vectors. Run them on the list and take $H(m)$ to be the first $z_j$ whose vector is absent. Set $H(0)=H(1)=0$. This defines a total computable cutoff. Every representative of its behaviour has **numerical index** greater than $m^m$ for $m\ge2$. This comparison concerns index values. [§27](../paper/the-masters-tools.md#27-the-first-missed-formula) separately measures binary description lengths.

### 2. Let a fast-growing function supply the exponent

Use a diagonal program $F_T$ which waits for the outputs on inputs through $n$ of all programs with a $T$-proof of totality of code at most $n$, then exceeds their maximum. Replace the exponent parameter $a$ by a computation of $F_T(a)$. In the formulation of [da Costa, Doria and Bir (2007), §8, Proposition 8.12 and Lemma 8.15](https://janos.cs.technion.ac.il/COURSES/238900-13/Papers/daCosta-Doria-Bir-AMC11929comcopy1.pdf#page=16), written in our notation, the resulting equality sentence satisfies
$$
          \sigma^{F_T}\ \longleftrightarrow\
          \sigma\ \lor\ \neg\operatorname{Tot}(F_T).
$$
This matters exactly where we work. In $S$, append to a contradiction proof a derivation of totality for a fixed infinite loop. Once the bound includes that proof, the computation of the maximum waits forever. Thus $S$ proves the second disjunct. The modified equality comes for free without exhibiting a working SAT clock.

The [conditional transfer in Proposition 8.21](https://janos.cs.technion.ac.il/COURSES/238900-13/Papers/daCosta-Doria-Bir-AMC11929comcopy1.pdf#page=17) assumes $\omega$-consistency of the extension by the modified equality. The authors label the argument in §8.1 speculative. What fails here is the unconditional inference to ordinary equality. In §22l reflection establishes totality for each **fixed finite fragment** separately. Replacing that fragment by the whole theory would lose precisely this guarantee.

## A successful construction

Kowalczyk took a unary language consisting of the words $0^{a_n}$ at specially chosen, increasingly sparse lengths. On standard inputs it is nonregular. An infinite regular unary language is eventually periodic and so has bounded gaps eventually. For the given arithmetic presentation he proved that regularity is independent of Peano arithmetic. See [Kowalczyk (1982), Theorem II.5 and Corollary II.6, p. 240, and Theorem III.1, pp. 241–242](https://sage.cnpereading.com/storage/sage/journal/article/FUN/1982/FUN_1982_5_2.r2025-03-07/unzip/10.3233_FI-1982-5207.pdf#page=8).

Use a chain of states counting up to $a_n$ and a rejecting sink. Mark precisely the states $a_0,\ldots,a_n$ accepting. A primitive recursive function $f(a_n)$ bounds the complete automaton code and the early word codes. The machine rejects every longer word. Its first error has length **exactly** $a_{n+1}$.

The arithmetic work is stronger than a strict inequality. For each standard $t$ one can choose $n$ so that the Kirby–Paris indicator $Y(f(a_n),a_{n+1})$ exceeds $t$. Compactness gives a model with a nonstandard indicator value. The indicator supplies an initial segment satisfying PA which contains the automaton and lies below the next error. Agreement on the retained word codes is absolute. Inside that segment the automaton is correct on every word.

Kowalczyk then gave a **sufficient condition** for an NP-complete set. In Theorem III.2 one PA-provably total $f$ must bound both the machine code and its polynomial exponent in terms of $a_n$, while the machine gets every word **code** below $a_{n+1}$ right. He left the construction of such machines open. [Theorems III.2–III.3 and final remarks, pp. 243–244](https://sage.cnpereading.com/storage/sage/journal/article/FUN/1982/FUN_1982_5_2.r2025-03-07/unzip/10.3233_FI-1982-5207.pdf#page=11) ([DOI](https://doi.org/10.3233/FI-1982-5207)).

## What the comparison gives us

The following calculations use our fragments and SAT bit lengths. They do not require $I_N$ itself to satisfy PA. For the fixed tower of [§22l](../paper/the-masters-tools.md#22l-two-bounds-for-the-sat-search), put $D_i(p)=F_i(p,0)$ and abbreviate $D_i(d)$ to $D_i$. These values are cofinal in $I_N$. For every $T$-provably total $g$, all sufficiently large standard $i$ give $g(d,k)\le F_i(d,k)$ for every $k$ in the model.

**Consecutive bounds.** For each fixed standard $i$, the next fragment proves totality of the two-input program ignoring $t$ and returning
$$
 e_i(p,t)=1+\max\{D_i(p)+1,\ F_i(p,D_i(p)+1)\}.
$$
Indeed $U_{i+1}$ proves totality of $F_i$. This proof of totality for $e_i$ has standard code below $d$. Evaluating the maximum for $F_{i+1}(d,0)$ gives
$$
          S\vdash\quad \max\{D_i+1,F_i(d,D_i+1)\}<D_{i+1}.
$$
This is a separate proof for each $i$. The numerical interval is available. We have no reason yet that SAT first fails there. In the unary example the definition of the language located the next accepted word.

For example, it would suffice for failure of (30k) to have
$$
               A+\neg M(D_i+1,D_{i+1})
               \quad\text{consistent for arbitrarily large standard }i.
$$
It would contradict (30o) at each such $i$, whereas (30k) implies (30o) eventually. This is a sufficient test on the separation side. The next two tests characterize the two possibilities on the equality side of §22o.

### One miss outside the segment

The first case of §22o is possible exactly when for **some fixed** standard $i$, for every standard $j>i$,
$$
               B+\neg M(D_i,D_j)+\neg W(D_j)
               \quad\text{is consistent}.
$$
In a comparable pair take $D_i$ large enough to work in the first model. All its finite success tests persist in the second, where every $D_j$ fails. Conversely the largest $j$ covers any finite list of requirements by nesting. Compactness gives one countable $N$ with $k_0$ outside $I_N$ and the first miss at $D_i$ outside $I_N$. The machine looking for that miss never halts within the segment. By (30q) there is a $P\preceq_h N$ in which it never halts at all. Hence $D_i$ works in $P$, which therefore satisfies $B$.

### Every miss inside, with no common bound

For fixed standard $i<j$ let
$$
 R_{ij}=\exists k\;\bigl(D_i<k\le D_j\ \land\
         \neg M(k,F_i(d,k))\ \land\ M(k,D_j)\bigr).
$$
The first miss at this $k$ must lie strictly after $F_i(d,k)$ and at or before $D_j$.

**Claim.** The second case of §22o is possible exactly when there is an increasing sequence of standard indices $i_0<i_1<\cdots$ such that for every $s$,
$$
                 B+R_{i_0 i_1}+\cdots+R_{i_s i_{s+1}}
                 \quad\text{is consistent}.
$$
One sequence must work for all its finite prefixes. No computable choice of indices is assumed.

In a model of the second case every first miss for $k\in I$ lies in $I$, and every proposed common bound fails. Start at any standard $i$. Choose a standard $u$ with $r(D_i)\le D_u$. The program $g(p,k)=\max\{D_u(p),F_i(p,k)\}$ is provably total in $T$. Take $k\in I$ with $r(k)>g(d,k)$. Nesting forces $k>D_i$. Take $j>i$ large enough that $D_j$ covers both $k$ and $r(k)$. This gives $R_{ij}$ and we may repeat from $j$.

Conversely take a countable $N$ realizing the whole sequence by compactness. The witnessing exponents are cofinal in $I_N$. Each misses within the segment, hence so does every smaller exponent. Thus $k_0$ is outside. Each proposed $g$ is eventually dominated by $F_{i_s}$, so a witness to $R_{i_s i_{s+1}}$ defeats it. Every $\kappa_g(d)$ therefore lies in $I_N$. By [§22n](../paper/the-masters-tools.md#22n-which-halts-occur-in-the-initial-segment) take $P\models B$ with $\mathcal H(P)=\mathcal E(N)=\mathcal E(P)$. All $R_{ij}$ on the sequence persist in $P$. For fixed $i,j$ the complete test after finding $d$ is provably terminating in $T$ as a function of $d$, so a standard machine testing it positively halts within $I_N$. Its halt in $P$ gives the same answer. The cofinal misses give $k_0^P\notin I_P$, as required.

## Can the exponent in (30o) be bounded too?

Keep the tower fixed. Suppose for every sufficiently large standard $i$ there is a separate proof
$$
         A\vdash\forall k\le D_{i+1}\ M(k,F_i(d,k)).
$$
Does this force $A\vdash\forall k\ M(k,F_j(d,k))$ for some fixed standard $j$? For an abstract nested search with a primitive recursive bounded miss test the answer is **no**, even with a common bound on all the separate intervals. Here is a construction using [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language).

### A proof that comes after the given computations

Use the Gödel numbers of the axioms of $T$ as their indices. For a $T$-proof $p$ write $z(p)$ for the largest axiom index used, or zero if none is used. Define the primitive recursive test $L(x,p)$ by the following checks.

1. Check that $p$ is a $T$-proof of contradiction. Locate the first such proof $d$ by checking codes through $p$.
2. For each $T$-proof of totality of a two-input program $e$ with **proof code** at most $z(p)$, check that $e(d,x)$ halts within $p$ machine steps with output strictly less than $p$.

For every fixed $T$-provably total $g$ we have a separate proof
$$
            S\vdash\forall x,p\quad L(x,p)\ \longrightarrow\ g(d,x)<p.
            \tag{1}
$$
Indeed, let $v$ be the code of its totality proof. Reflection for the fixed finite fragment with axiom indices through $v$ excludes a contradiction proof using only those axioms. Hence $z(p)>v$ and the simulation includes $g$.

**Existence in an extension.** Given any countable $M\models S$ and any integer $x$ in it, there is a countable model of $S$ end-extending its arithmetic in which $\exists p\, L(x,p)$ holds.

In $M$ each standard $z$ satisfies both of the following conditions. The fragment $V_z$ of axioms through index $z$ is consistent. Also all programs with $T$-totality proofs of code at most $z$ on two inputs halt on $(d,x)$. The first assertion uses reflection for a fixed fragment and the second uses just the finitely many actual proofs. By overspill take a nonstandard $z$ satisfying both. In $M$ take a common bound on those finitely many running times and outputs.

As in §22g, apply the second incompleteness theorem and completeness inside $M$ to obtain a countable model of $V_z+\neg\operatorname{Con}(V_z)$ with the numeral for $z$ in the proof predicate. Externally this is a model of $T$ because $V_z$ includes every standard axiom. The numeral map preserves the old integers as an initial segment. In particular $d$ is retained. A new contradiction proof $p$ for $V_z$ is above every old integer by consistency of $V_z$ in $M$. Read it as a $T$-proof with $z(p)\le z$, retaining the same codes. All the required computations are old, below $p$ in both time and output. Hence $L(x,p)$.

### Two successive uses

At $(k,l)$ check for a least $c\le k$ with $L(0,c)$. Define $M_*(k,l)$ as follows.

* If no such $c$ is found, require $l\ge 2^{k+1}$.
* Otherwise require some $q\le l$ with $L(c,q)$ and $l\ge 2^{k+1}(q+1)$.

All tests are bounded and primitive recursive. As $k$ increases, once $c$ is seen it is retained. Thus $M_*$ is increasing in $l$ and decreasing in $k$. Successive finite first misses at least double. Put $\sigma_*=\exists k\,\forall l\,\neg M_*(k,l)$ and $A_*=S+\neg\sigma_*$.

For each $T$-provably total unary $b$, apply (1) to $g(u,x)=b(u)$. No $c$ can occur through $b(d)$. Hence
$$
             S\vdash\forall k\le b(d)\quad r_*(k)=2^{k+1}.
$$
In particular the bounded assertion above holds for $A_*$ for all sufficiently large standard $i$, since $F_i(d,k)$ then dominates $2^{k+1}$.

Start with a countable model of $S$. Apply the extension construction at $x=0$ and take the least $c$ with $L(0,c)$. Apply it again at $x=c$. The least $c$ persists, and now there is a least $q$ with $L(c,q)$. Every exponent fails, so the resulting model satisfies $A_*$. Yet at the single exponent $c$, (1) gives
$$
               r_*(c)=2^{c+1}(q+1)>q>g(d,c)
               \qquad\text{for every }T\text{-provably total }g.
$$
Thus every proposed global bound fails in one model. The first proof places the exponent beyond every prescribed interval. The second puts its first miss beyond every allowed bound even with that exponent as input.

The other sign is possible too. The first extension shows that $S+\exists p\,L(0,p)$ is consistent. If it proved that the least such $c$ always has a $q$ with $L(c,q)$, consider the program on $(u,x)$ checking by bounded tests that $u$ is the least contradiction proof and $x$ is the least witness to $L(0,x)$. Return zero on failure and otherwise search for and return the least such $q$ for $x$. The supposed proof would give totality in $T$ by discharging the two extra hypotheses on the valid branch. At $(d,c)$ its output would contradict (1). Hence there is a model with $c$ and no $q$, in which $c$ is a working exponent.

## Fable's reply on the bounded exponents

For the fixed SAT search, can failure of (30o) at every standard index always be witnessed for arbitrarily large $i$ by a model of $A$ with a passing $k\le D_{i+1}$?

Suppose the bounded assertions hold from some standard $i_0$ on. As Fable observed, if the unrestricted assertion fails at every level, take the pair $P\models B$, $N\models A$ of [§22f](../paper/the-masters-tools.md#22f-the-least-working-exponent) with the arithmetic of $P$ an initial segment of that of $N$. Any working exponent of $P$ through $D_{i+1}$ would have a miss in $N$ through the old length $F_i(d,k)$, for $i\ge i_0$. The completed test in $P$ excludes this. Thus $k_0^P$ exceeds every $b(d)$ for $b$ provably total in $T$. In (30j) the totality proofs for $b$ may use $\neg\sigma$ as well.

Conversely, still assuming the bounded assertions, it suffices that every model of $B$ have a passing $k\le D_{i+1}$ for **some standard $i\ge i_0$**. Compactness then supplies a finite disjunction of tests true in $B$. Every disjunct fails in $A$. The trace argument of §22l gives all of (30k). In particular this works if $B\vdash W(b(d))$ for a $b$ provably total in $T$.

### The cost of checking the abstract test

Fable proposed using elapsed time to make the test cheap and asked whether we could keep the exact offset between $F_i$ and $D_{i+1}$. For the example above we can.

Run one machine on blank input. For $j=0,1,\ldots$ in turn try $l=0,1,\ldots$ until $M_*(j,l)$ holds, then signal and advance to $j+1$. Use the primitive recursive implementation of the test and spend at least one machine step on each trial. Write $\rho(k)$ for the step of signal $k$, counting signals from zero. Set
$$
       \widehat r(k)=2^{\rho(k)}
$$
when the signal occurs. For $x>0$ test $\widehat r(k)\le x$ by simulating just $\lfloor\log_2 x\rfloor$ steps and checking whether signal $k$ has occurred. At zero answer no. This costs polynomial time in the **binary lengths** of $k,x$. Nesting ensures that exactly the same clocks work. Each finite $\widehat r(k)$ exceeds $r_*(k)$, and for $K>k$ with both finite,
$$
 \widehat r(K)-\widehat r(k)
 \ \ge\ (2^{K-k}-1)2^{\rho(k)}
 \ \ge\ (K-k)\log_2\widehat r(k).
$$

For the offset, simulate the first $k+1$ stages with each stage $j$ cut off after trying $l=2^{j+1}$. Count the steps of the original machine and exponentiate two to that count, returning zero if any stage fails to signal by its cutoff. This gives **one** program $h(k)$ provably total in $T$. For every $T$-provably total $b$ we have a separate proof in $S$ that $\widehat r(k)=h(k)$ throughout $k\le b(d)$, by the exact formula for $r_*$ there. Choose $i$ large enough for $F_i(d,k)$ to dominate this one $h(k)$, then take $b(p)=F_{i+1}(p,0)$. This leaves the offset unchanged. Applying a growing function directly to the maximum $F_i(d,k)$ would give no such estimate. At $c$ in the second extension the new miss is still later than every $g(d,c)$.

This argument uses the particular first misses of the example. A fast test of a proposed length does not implement the example by Levin search for an NP relation.

### Varying the contradiction proof

Fable also suggested allowing any $x\ge d$ in place of $d$. Even restricting $x$ to codes of actual contradiction proofs **in the model** gives an equivalent form of unrestricted (30o). Suppose for one standard $i$ that
$$
 A\vdash\forall p\;\bigl(\mathrm{Proof}_T(p,\bot)\to
             \forall k\le F_{i+1}(p,0)\ M(k,F_i(p,k))\bigr).
$$
Pad $d$ by repetitions of the conclusion to obtain a proof $p=P(d,k)$ with code at least $k$. Generating $k+1$ distinct paddings and taking the largest code suffices. The bound $F_{i+1}(p,0)\ge p$ admits $k$. The program $(u,k)\mapsto F_i(P(u,k),k)$ is provably total in $T$, returning zero for invalid $u$. Domination at $d$ gives (30o).

Conversely given (30o) at $j$, use the program on $(p,k)$ finding the first contradiction proof $u\le p$ by bounded inspection, returning $F_j(u,k)$ if found and zero otherwise. For all sufficiently large standard $i$ its totality proof is in $U_i$ and has code below $d$. Thus $F_i(p,k)$ dominates $F_j(d,k)$ whenever $p\ge d$. No monotonicity in the first input of $F_i$ is needed.

[Which clock can we name?](naming-a-clock.md) separates the existence of a working clock from the ability to supply one. The bounded question remains open for ordinary SAT, as do both directions of (25) for the unchanged enumeration.
