# Which clock did we name?

Keep the proof enumeration of [§7](../paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language). Assume $T$ consistent. Write $R=T+E_+$ and let $t$ be the unique first-positive stage in $R$. Each program called total below has a proof of totality in $T$. On inputs which fail the bounded check $e_+(t)$ our programs may return zero.

## One reading

Fable points out that for $\omega=\forall t\,(e_+(t)\to W(t))$ the [one reading question](../STATUS.md#can-we-certify-one-reading) asks exactly whether
$$
                  R\vdash\omega\longleftrightarrow H_e
$$
for some standard machine $e$ on blank input. A conditional deadline for the first miss of $t$ lets the machine find the sign, test through the deadline and halt on a pass. Conversely on a valid $t$ race $e$ against the first miss. The equivalence proves termination in $T$ on this branch. Only the miss can win if the clock fails.

The deadline fails to exist precisely when some countable $N\models R$ has a first miss at $t$ beyond every $b(t)$. For a finite list of proposed bounds take their maximum and apply compactness. By [§22s](../paper/the-masters-tools.md#22s-how-many-candidates-survive) these bounds generate the same cut $I_N$ as the bounds on $d$. In [(30q)](../paper/the-masters-tools.md#22n-which-halts-occur-in-the-initial-segment) the lower model retains the positive sign and loses the halt of the machine seeking that miss. Thus $t$ works there.

With a deadline, take the fixed fragment $G$ certifying $W(t)$ whenever it holds. Reflection gives the converse. Discharging the extra axiom then gives Fable's remaining question for [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock). Can $R$ prove $\operatorname{Con}(G+\neg W(\dot t))$? This is equivalent in $R$ to $\neg\Box_G W(\dot t)$, hence to a miss at $t$.

## The last failed clock

Let $a$ be total. Give the first working exponent in $[0,a(t)]$ a default value if the interval contains none. Put
$$
 c_a(t)=\min\bigl(\{j\le a(t):W(j)\}\cup\{a(t)+1\}\bigr).
$$
The following two demands are equivalent for the fixed SAT search.

* Some total $B$ satisfies $R\vdash\forall j\le a(t)\,(\neg W(j)\to M(j,B(t)))$.
* Some total $f$ satisfies $R\vdash f(t)=c_a(t)$.

Given $B$, take the first clock passing through length $B(t)$, with the same default. Given $f$, return zero if its answer is zero. Otherwise search for the first miss at $f(t)-1$. This clock fails even in the default case. By nesting its first missed length covers every smaller clock.

In particular, take $a(t)=t$. A deadline for $t$ itself decides whether to use the default. **If $t$ works, what names the least clock that works?** This is the extra question required for a deadline on the interval.

For a total $b$ write $D(b)$ for the existence of a total $h_b$ with
$$
              R\vdash\neg W(b(t))\to M(b(t),h_b(t)).
$$
Suppose the separate assertions $D(b)$ hold for every $b$. If one total $g(t,j)$ gives $h_b(t)=g(t,b(t))$ for all of them, the interval question has a positive answer. Indeed, compute the least $j\le a(t)$ passing through $g(t,j)$, with the usual default. This computation is itself a name $b(t)$. By the guarantee for that name, a returned clock in the interval works. Every earlier clock has a witnessed miss.

What if the deadlines depend on the program naming the clock? In $N\models R$ write
$$
    D_N=\{b(t): b\text{ is a standard program provably total in }T\},
    \qquad I_N=\{j:j\le u\text{ for some }u\in D_N\}.
$$
Under the separate assertions, the interval question fails exactly when in some countable $N\models R$ the least working clock exists, is at most $a(t)$ and lies outside $D_N$.

Indeed failure gives, by compactness, a single $j\le a(t)$ with a first miss beyond $I_N$. If $a(t)$ failed, $D(a)$ would bound that miss. Thus $k_0\le a(t)$. If $k_0$ had a name, so would its predecessor, whose first miss would cover $j$. Conversely an unnamed $k_0\le a(t)$ is positive. If the first miss of $k_0-1$ were at most some $b(t)$, the first clock passing through that length would name $k_0$ by a bounded search through $a(t)$.

## A clock between the names

Here is a nested primitive recursive miss test for which **every** $D(b)$ holds, yet a clock below $t$ has its first miss beyond $I_N$ in **every** $N\models R$. The test uses the proof enumeration. It changes the search in [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape).

Run the scan up to the first sign. Only on a positive first sign at $t$ initialize an interval $[L,U]=[1,t]$. Until initialization take $L=0$. Process proof codes $i=0,1,\ldots$ in order while $L<U$. If $i$ proves totality in $T$ of a unary program, run that program on $t$ and let $v$ be the result. For any other code take $v=0$. With $m=\lfloor(L+U)/2\rfloor$ replace the interval by
$$
  \begin{cases}
      \left[m+1,U\right],& v\le m,\\
      \left[L,m\right],& v>m .
  \end{cases}
$$
Keep the old interval until the replacement is complete. A computation that never finishes leaves it there forever. Count individual machine instructions, including the proof checks and the simulations. At a singleton stop changing the interval. Let $L_n$ be the last published lower endpoint after $n$ instructions and put
$$
                   M_*(k,n)=[k<L_n].
$$
Bounded simulation suffices. In $R$ the lower endpoints increase weakly and have a maximum $c\in[1,t]$. This is the least working clock. Every interval after initialization contains $c$. In particular $R$ proves that $t$ works.

Fix a standard proof code $i$ for totality of $b$. In $R$, $t\ge 2^{i+1}$ by a finite check using [§8a](../paper/the-masters-tools.md#8a-the-two-first-signs). At least $\lfloor\log_2 t\rfloor$ splits fit. For this fixed $i$, the finitely many totality proofs through $i$ suffice in $T$ to finish the simulations through $i$. Count the instructions to that replacement for $h_b(t)$. This is a separate totality proof for each standard $i$.

The retained half excludes $b(t)$. Either $b(t)<L$ and its miss is already visible, or $U<b(t)$ and it works forever. Thus $D(b)$ holds and $c\ne b(t)$. Even **one fixed finite fragment** suffices to certify the working named clocks, separately for every $b$. It need only verify a supplied trace ending with $U<b(t)$ and use the invariant that all subsequent intervals are contained in this one.

Now $c-1<t$ fails. If it failed by any $b(t)$, then $L_{b(t)}=c$. Simulating that many instructions would name $c$. So its first miss exceeds every $b(t)$.

Restricting the third condition of [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles) to $j\le t$ still requires a proof for every integer in that interval. The separate proofs for standard names leave out $c-1$, even though the certifying fragment is fixed.

## What changes if the answers are SAT assignments?

There is also a conditional comparison using the very same formulas. Run the original clock $k$ on a formula of length $n$. In addition replay $n$ instructions of the interval machine. After initialization withhold the answer if $k<t+L_n$. Charge the extra polynomial time separately. Here $k$ specifies the budget of the original subroutine. Under consistency the new rule never withholds an answer on a standard input.

In $R$ the modified family satisfies
$$
             \widehat W(k)\longleftrightarrow W(k)\land k\ge t+c .
$$
Indeed arbitrarily long satisfiable lists of unit clauses witness any permanent withholding. Nesting gives the same existence assertion $\exists k\,W(k)$ for the two families, since the extra requirement disappears by $2t$.

If the original separate deadlines hold, so do the modified ones. For $k=b(t)$ use the original deadline and the split for the name $\max(0,b(t)-t)$. If the gate excludes $k$, a satisfiable unit list at least as long as the time of that split witnesses failure. Its length is computable by a total program. Take the larger bound.

In any model of $R+W(t)$ the new least working clock is $t+c\le 2t$. Its predecessor has no original miss, and the gate cannot withhold its answer within $I_N$. This comparison assumes such a model exists. The halving example above needs no such assumption. Whether the **unchanged** SAT search can have an unnamed least working clock below a working $t$ under the separate deadlines remains open.

## One machine at all the clocks

Can we charge every step and keep the same conclusion? Fix a deterministic multitape realization $V$ of the search in §10. A transition acts on all tapes, each head moving at most one cell. The input is read-only. The receiver takes an explicit assignment from the output tape at halt, with at least one bit per variable. A timeout gives no answer.

There is a single machine $A$ which never receives $k$. Use exactly $(n+2)^k$ transitions as its budget. In $R$ we have
$$
                W_A(k)\longleftrightarrow W(k)\land k\ge t+c .
$$
On every standard input the running times of $A$ and $V$ agree under consistency.

Run $V$ and the proof scan in parallel by taking the product of their finite controls on separate tapes. Advance a spare head one cell per transition to record the stage. Give a simultaneous finish to $V$. Unless a positive first sign arrives while $V$ is still running, return exactly as $V$ does.

On this sign start over on fresh work tapes. For a satisfiable input let $s$ be the original running time, $N=n+2$, and put
$$
 h=\min\{i:s\le N^i\},\qquad q=\max(h,t+L_n).
$$
We have $s>t$. Obtain $s$ and the answer by a faster simulation. Replay $n$ instructions of the interval machine to obtain $L_n$, using zero before initialization.

Here is the timing detail needed to keep even a run with $s=N^h$ within its original power when $q=h$. Pack 256 cells per tape symbol. For each head the current block and its two neighbours contain every cell touched in 256 steps. Read the triples, apply the precomputed transition in the finite control, rewrite the triples and reposition the heads. These passes take fewer than 16 transitions per group, simultaneously on all tapes. Count groups by a binary increment with the head returning to the low bit. Over $m$ increments fewer than $m$ carries occur in total. Keep the length of a final partial group in the control. Thus the simulation costs at most $s/4+O(n+1)$ including input packing. [Meyer, *Complexity Theory*, Lemma 3.9](https://www.tu-braunschweig.de/fileadmin/Redaktionsgruppen/Institute_Fakultaet_1/TCS/Lecture_Notes/complexity.pdf#page=26)

Set $D=N^{q-1}$. Increment a zero register of $\lfloor\log_2 D\rfloor+1$ bits until it overflows. This takes strictly more than $D$ increments and at most $2D$, again with linear total cost. The first $t$ steps, replay, integer arithmetic and writing the answer cost at most a fixed polynomial in $n+t+\log_2(s+1)$. Since $t\le q$ and $s\le N^q$, this polynomial is $O(D)$ for large $q$. Thus for a standard constant $C$,
$$
                 N^{q-1}<\operatorname{time}_A\le s/4+CD\le N^q .
$$
Here $q\ge t$ exceeds each required standard constant. So does $n$ on this branch. For each fixed finite set of lengths, all original successful searches there finish within a standard bound, below $t$ by a finite check.

Every original miss persists. At $k\ge t+c$ every original success still fits. For $k<t+c$, take a list of distinct positive units with more than $t$ variables and length past the first publication of $c$. Writing the answer takes $V$ past the sign and $q>k$. This proves the equivalence.

Even **on positive unit lists alone**, the least working clock of $A$ is $t+c$ in $R$. The original search solves these at a fixed standard exponent. Each named failure of $A$ on the lists has a deadline by the split above, using more than $t$ variables. Yet the first failure at $t+c-1$ on the lists is beyond $I_N$ in every $N\models R$. This needs no assumption about $W(t)$. On all formulas the earlier conditional comparison applies.

This also locates Fable's objection. A program that immediately writes the all-ones assignment beats the delay on these inputs. The fixed Levin search can run it. $A$ loses that provable simulation guarantee. In general, replaying a generator of formulas alone would need a further argument to recover their witnesses.

## Can the same record be beaten again?

Return to the **unchanged** search. Fable suggests recording
$$
             \varepsilon(x)=\min\{k:\neg M(k,x)\}.
$$
Exhaustive search supplies a provable upper bound at each finite $x$. A record starts when $\varepsilon$ increases. If $k_0$ exists and is positive, the last record starts at $r(k_0-1)$. Under the separate deadlines, an unnamed $k_0\le t$ means that every record seen through a named length is beaten within the cut. Indeed $\varepsilon(b(t))$ is itself named and must fail. The last record starts outside the cut.

**Proposition.** Assume the separate deadlines $D(b)$ for the fixed search. A common conditional deadline on $[0,t]$ fails to exist exactly when some countable $P\models R+W(t)$ has a proper initial self-embedding $j$ of its arithmetic with
$$
                        j(t)=t,\qquad j(k_0)<k_0 .
$$
In that case we can put the whole image below the length at which the last record starts.

**Fable's reduction.** Take $N$ with unnamed $k_0\le t$ as above. Pass by (30q) to $P$ with $\mathcal H(P)=\mathcal E(N)=\mathcal E(P)$. The sign persists since the scan finishes within the cut. Clock $t$ works in $P$, since a miss there would give a halt in $N$. If $k_0^P=f(t)$, the successful finite test through $h_f(t)$ in $P$ persists in $N$ by inclusion of halts. The deadline gives $W(f(t))$ there. The miss of the predecessor also persists when $f(t)>0$. This would name $k_0^N$.

**Fit the copy below the last record.** In $P$ put $k=k_0^P$ and $u=r(k-1)$. We have $k>0$ and $u\notin I_P$. Otherwise the first passing clock through a named upper bound on $u$ would name $k$. Every standard machine halting in $P$ finishes inside $I_P$. In particular every parameter-free existential arithmetic assertion with bounded matrix true in $P$ has a witness below $u$. Have its search wait as many additional steps as the witness before halting.

Apply [Bahrami and Enayat, Theorem 3.3](https://arxiv.org/pdf/1703.02588#page=13) as in [§22z](../paper/the-masters-tools.md#22z-when-a-step-repeats), with the arithmetic of $P$ on both sides, standard cut, distinguished elements zero and bound $u$. The standard systems agree and standard parameters can be written as numerals in the witness test. We obtain $j(\mathbb N^P)<u$. The first sign fixes $t$. The miss at $k-1$ maps to one at $j(k)-1$ of length $j(u)<u$. Hence $j(k)\le k$. Equality would give a miss at $k-1$ before its first miss.

Conversely such a $j$ fixes every $b(t)$ by preservation of completed computations. Thus the least working clock is unnamed, which excludes a common deadline. Only arithmetic is embedded. The two copies agree on every standard halting question.

**One record defeats all forecasts.** Work in this same $P$. For each positive standard $i$ put $x_i=j^i(u)$ and $a_i=j^i(k)$, with $x_0=u$ and $a_0=k$. The finite tests at $u-1,u$ show that a record starts at $x_i$ with value $a_i$. It is beaten, since $a_i<k$. But it works throughout the image of $j^i$. In particular
$$
        x_i<r(a_i)\le x_{i-1},\qquad
        g(t,u)\downarrow\ \Longrightarrow\
        g(t,x_i)\downarrow\ <r(a_i)
$$
for every standard program $g$, with halting evaluated in $P$. The upper bound $x_{i-1}$ follows from $a_i<a_{i-1}$. The next record cannot start inside the image, where every completed test at $a_i$ passes. Yet $g(t,x_i)=j^i(g(t,u))$ belongs to that image whenever the computation on the right finishes.

Thus even a partial program asked to halt **only at the last record** faces a difficulty. If it halts at $u$, it also halts at every $x_i$. It can reconstruct the entire finite record through the supplied length. At $x_i$ its running time and any further horizon it prints belong to the image, as does their sum with $x_i$. The next record starts later still. The machine that simply waits for another record has exactly the reverse behaviour.

Reading any finite list $x_m,\ldots,x_1$ in that order gives arbitrarily many such waits. Inside $P$ the number of increases is bounded by $t$. The open step is the existence of a copy moving $k_0$ for SAT, or a proof that every such embedding fixes it. For the artificial machine on positive unit lists the same proof applies with upper bound $2t$ and least working clock $t+c$. In that example the moving copy exists under consistency alone.

## One more

There is a difference between handing the gambler a proposed last record and letting him choose when to get up. Give him $t$ and show him $\varepsilon(x)$ at each successive length $x=0,1,\ldots$. Pay one unit on every strict increase. Play continues without him when he stops. He may also continue forever. There is no cost for waiting in this version.

Take any standard deterministic program using this information. If it ever stops in $P$, let $\tau$ be the length then on view. The entire play through his decision can be computed from $t$. The computation is finite in $P$, even if its time is nonstandard. Its image under $j$ has the same program and input, so $j(\tau)=\tau$ by determinism.

Even the weaker hypothesis $j(k_0)<k_0$ suffices. If $\tau\ge u$, the finite computation of $\varepsilon(\tau)$ gives $k_0$. Its output would be fixed too. Thus $\tau<u$, and for every positive standard $m$,
$$
             \tau=j^m(\tau)<j^m(u)<\cdots<j(u)<u .
$$
Here each $j^i(u)$ is an actual increase by the two adjacent finite tests. The successive starts move strictly down since their heights do. The gambler leaves at least $m+1$ more payments on the table, for every standard $m$. He did not receive an outside signal, a private stream of random bits or the code of a nonstandard strategy. The quantifier over standard programs is external. In $P$ itself a program with the numeral for $u$ built in can stop there.

**What would it cost him to stay?** At his stopping time let the same program print any positive integer $b$ to set a price of $1/b$ per further length. For this comparison even let the house waive all charges after the last payment. The input $t$, the time $\tau$ and the denominator $b$ are fixed by $j$. Every fixed length $v$ is less than $u$, since otherwise $\varepsilon(v)=k_0$ would be fixed. Apply this to $v=\tau+bt$ to get
$$
             \tau+bt<u,\qquad \frac{u-\tau}{b}>t .
$$
There can be at most $t$ payments altogether. At any positive rate he can compute then, the cost of staying through the last one exceeds all of them combined. This does not price a shorter stay. In particular, the length of the wait for the very next payment at $\tau$ need not exceed $b$.
