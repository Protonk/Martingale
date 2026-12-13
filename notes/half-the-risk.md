# Half the chance of staying forever

Give the gambler a dollar at each advance of the **unchanged** machine of [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock). Each failed clock pays once, after the exhaustive check. In [the riddle](../paper/the-masters-tools.md#31c1-a-gambler-at-the-end-of-the-universe) a jump of several levels paid just one dollar. Here the machine tests the clocks one at a time. There is no cap at $t$.

Work in $R=T+E_+$, with $T=\mathrm{ZFC}$ consistent and $t$ the first-positive stage. Use the count $q(n)$ of [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles) through round $n$. The total number of advances is the least working exponent $k_0$, with $k_0=\infty$ if every clock fails.

## One toss per advance

Toss a fresh fair coin on receipt of each dollar. Leave on the first head. Let $\tau$ be the departure round, infinity if he stays forever. Since the first $q(n)$ tosses must all be tails for him to remain after round $n$,
$$
 \Pr(\tau\le n)=1-2^{-q(n)},\qquad
 \Pr(\tau<\infty)=D,\qquad
 \Pr(\tau=\infty)=Q=1-D=2^{-k_0}.
$$
Here $2^{-\infty}=0$. The chance of ever leaving is **exactly the density in (39d)**. The first line of (25) asks for a proof in $R$ that he leaves almost surely.

When $0<k_0<\infty$, let $u$ be the last payment round. Being present just before that toss has probability $S=2Q$. He leaves then with probability $S-Q=Q$. He can offer even odds on leaving at the last payment against staying forever without being able to price either event separately. The [relative condition number of the subtraction](getting-up.md#one-ticket-wins) is now three. The price still gives $k_0$ exactly.

There is a uniform bound of $2^{-j}$ on the chance of needing more than $j$ tosses. In rounds the remaining chance of a finite departure is
$$
             \Pr(n<\tau<\infty)=2^{-q(n)}-Q .
$$
If clock $j$ fails and $q(n)\le j$, this is at least $2^{-j-1}$. A deadline for getting strictly below that threshold therefore bounds the advance at $j$ if it occurs. Conversely use the maximum of the conditional deadlines through $j+1$. Either all the payments are in or $q(n)\ge j+2$. As in §31d the deadlines must be uniform in $t,j$, provably total in $T$ and proved correct in $R$.

## Can anybody still seated get up?

Keep all departures on heads. After each round the house may also release a gambler who has seen only tails. Its rule has a standard program, the input $t$, the history to date and, if desired, private fair bits. Each decision takes finite time. It cannot see a future toss. Require proofs in $R$ of both promises.

* A release costs the gambler no future payment.
* If the payments are finite, the probability of a release is positive.

**These two promises together are equivalent to the uniform deadline in §31d.** No lower bound on the positive probability is required.

Given the deadline $b(t,j)$, put $j=q(n)$ and release everyone still seated as soon as $n\ge b(t,j)$. A further payment would mean that clock $j$ failed but had yet to pay by its deadline. If $k_0$ is finite, everyone is gone by $\max(u,b(t,k_0))$, using $u=0$ for an empty list.

Conversely, check $e_+(t)$, returning zero on failure. On a valid input race two searches. Look for the $(j+1)$st payment and for any finite transcript ending in release. Dovetail machine steps over finite strings of private bits, supplying tails at every payment. Every such transcript has positive probability. If payments continue forever the first search succeeds. If they end the second succeeds. Return the round found. In the second case every payment has already occurred. Thus $T$ proves totality and $R$ proves the required conditional deadline.

One safe release would suffice to release everybody. The difficulty is recognizing when the next toss will never be offered.

## What if we compare only the probabilities?

Give a second program the same $t$ and a private fair coin. Its chance of halting is $a$. It need never locate a single gambler still seated at the first table. Can it account for strictly more than half the chance of staying forever, without exceeding that chance?
$$
                      a\le Q,\qquad Q>0\ \Longrightarrow\ a>Q/2 .
$$
Both inequalities must be proved in $R$ for one standard program. For $Q=0$ the first one forces $a=0$.

Run the second program for $s$ transitions on all $2^s$ bit strings, reading at most one bit per transition and counting all extensions of a halted prefix. The fraction $a_s$ that have halted increases to $a$. At the first round satisfying
$$
                           a_s>2^{-q(s)-1}
$$
we know that $q(s)=k_0$. **One more dollar would halve the upper bound on $a$ and put it below what we have already counted.** If the payments end, the strict inequality eventually holds. This gives precisely the safe release above.

The direction of approximation matters. The first table gives $2^{-q(s)}$ approaching $Q$ from above. A second copy of the table would do that too. The second program must put probability on the books from below. Every halted computation is irrevocable.

Conversely, with a deadline we can run the release rule on tails alone. If it releases us after $k$ dollars, toss $k$ fresh coins and halt just when all are tails. Loop on the other outcomes. This realizes $a=Q$ even when $Q=0$, since then no release comes.

## How many clocks can an extension lose?

Each further factor of two allows one more lost clock. Fix a standard integer $r\ge0$. The following conditions are equivalent.

1. One standard program on $t$ has halting probability $a$ with
   $$
    R\vdash a\le Q\ \land\ (Q>0\to a>2^{-r-1}Q).
   $$
2. There is a standard partial deterministic program on $t$ for which $R$ proves that it halts exactly when $k_0$ is finite and then returns a working $k\le k_0+r$.
3. In every arithmetic end-extension $P\subseteq_{\rm end}N$ between countable models of $R$, if $k_0^P$ is finite then $N\models W(k_0^P+r)$.
4. Some fixed finite fragment $G\subset T$ satisfies
   $$
             R\vdash\forall j\,\bigl(W(j)\to\Box_G W(\dot{j+r})\bigr),
   $$
   where the numeral inserted is that of the computed sum.
5. One program $b$ provably total in $T$ satisfies
   $$
             R\vdash\forall j\,\bigl(\neg W(j+r)\to q(b(t,j))>j\bigr).
   $$

**1 to 2.** Wait until $a_s>2^{-q(s)-r-1}$. This cannot happen when $k_0=\infty$. Otherwise it eventually happens and forces $q(s)\le k_0\le q(s)+r$. Return the upper endpoint.

**2 to 1.** On return of $k$, halt just on $k$ tails as above. This even gives $2^{-r}Q\le a\le Q$.

**2 to 3.** The trace giving $t$ persists, as does the completed computation returning $k$. Its correctness in $N$ gives $W(k)$ there. Nesting gives the claim.

We can also see the loss directly in the fractions. In $P$ take any $s$ with $a_s>2^{-k_0^P-r-1}$. The finite count at $s$ is unchanged in $N$, so
$$
                 2^{-k_0^N}\ge a_s>2^{-k_0^P-r-1}.
$$
This compares two integers using one finite count. It requires no identification of the models' sets of infinite coin sequences.

**3 to 4.** Repeat the compactness argument of §31d. If 4 fails, take a countable $P\models R$ with one working $j$ and no proof of $W(\overline{j+r})$ in any standard initial fragment. The fragments increase, so every finite demand is met. Overspill gives a nonstandard initial fragment with the same omission. Inside $P$ adjoin $\neg W(\overline{j+r})$ to it and apply completeness. The numeral map gives an arithmetic end-extension as in [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language). It keeps the first sign and loses $j+r$, hence also $k_0^P+r$.

**4 to 5.** On a valid trace race the $(j+1)$st payment against a proof of $W(\overline{j+r})$ in $G$. Return the payment round or zero respectively. If $j$ works the proof exists. Otherwise the payment comes. Reflection excludes the proof when $j+r$ fails. Return zero on an invalid trace.

**5 to 2.** Try $j=0,1,\ldots$ until $q(b(t,j))\le j$. Then $j+r$ works. The first such $j$ is at most $k_0$ when a working clock exists. Return $j+r$.

At $r=0$ these are the conditions of §31d. The count in 3 concerns clocks lost in **one** extension. The chain in §22u counts successive extensions, each losing *all* old working clocks.

## Why strictly more than half?

Here is an artificial nested test with just one doubtful payment. Pay the first dollar unconditionally. Pay a second only on finding a witness to [the bounded test $L(0,p)$](three-attacks.md#a-proof-that-comes-after-the-given-computations). Equivalently, clock zero fails at length one, clock one first fails at the least such $p$, and every clock from two on works.

Now $Q$ is either $1/2$ or $1/4$. A second program halting just on two tails always gives $Q/2\le a\le Q$. Yet there is no uniform deadline for the second dollar. Start with a countable model of $R$ and use the linked extension at zero. The positive sign persists. In the extension a witness exists, and every witness exceeds every $T$-provably total bound on $t$ by (1) of that construction and the conversion between $t$ and $d$ in [§22s](../paper/the-masters-tools.md#22s-how-many-candidates-survive). A deadline for the second payment would bound a witness.

The example establishes sharpness among nested tests. It changes the search. For the fixed SAT machine we have the first coin and the exact identity $D=\Pr(\tau<\infty)$. What remains open is the existence of the second program with a proof of the strict half bound, or equivalently the safe release rule.
