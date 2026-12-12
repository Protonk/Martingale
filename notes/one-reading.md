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
