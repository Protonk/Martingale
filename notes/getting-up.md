# When does he get up?

The gambler can have no deadline and leave with probability one. He can also have a last possible departure and a positive chance of staying forever. In the hypothetical model of §36a he can quote his exact chance of leaving on the last payment. What he cannot then quote, if that chance is positive, is his chance of ever leaving.

## What the last bet erased

First give the gambler of [§36](../paper/the-masters-tools.md#36-the-cost-of-choosing-a-trial) unlimited credit. In [Rabung and Hyland, §3, pp. 267–272](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=5) he begins with five entries and wins independently with probability $9/19$. On a win he erases both ends, counting a lone entry once. On a loss he adds an entry. Let $D$ be the number of bets to empty the list. For every finite $s$ the first $s$ bets might all be losses.

Count two erasures even on a win with one entry left. With $W_s$ wins by bet $s$ the resulting walk is
$$
 Y_s=5+s-3W_s,\qquad D=\min\{s:Y_s\le0\}.
$$
The walk ends at $0$ if the last win erased a pair and at $-1$ if it erased a singleton. The physical list ends empty in either case. **The bet number alone tells us which.** Since $Y_D\equiv 5+D\pmod 3$, a finish on bet $3i$ erases a singleton and a finish on bet $3i+1$ erases a pair. In [their Figure 3](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=8) all 31 finishes on bet nine erase a singleton. All 83 on bet ten erase a pair.

The mean change per bet is $-8/19$. Sum the conditional means before stopping, first through at most $s$ bets. Then
$$
 5-\tfrac8{19}\mathbb E(D\wedge s)=\mathbb E Y_{D\wedge s}\ge-1.
$$
Thus $\mathbb E D\le 6\cdot19/8$ and the cycle ends almost surely. Now $|Y_{D\wedge s}|\le5+2D$ lets us pass to the limit. The [mean on p. 272](https://www.mathstat.dal.ca/FQ/Scanned/20-3/rabung.pdf#page=10) takes the terminal value to be zero throughout. To recover the missing term, add the probabilities of finishing on bets $3,6,9,\ldots$.
$$
 \tfrac8{19}\mathbb E D=5+a,\qquad
 a=\Pr(Y_D=-1)=\sum_{i\ge1}\Pr(D=3i).
$$

There is a short way to do the sum. Put $z=-3/5$. Since
$$
 \tfrac9{19}z^{-2}+\tfrac{10}{19}z=1,
$$
the stopped reading $z^{Y_{D\wedge s}}$ is a martingale bounded in absolute value by $5/3$. Its two terminal readings give
$$
 (-3/5)^5=(1-a)-\tfrac53 a,\qquad
 a=\frac{1263}{3125},\qquad
 \mathbb E D=\frac{40109}{3125}=12.83488.
$$
The printed formula gives $95/8=11.875$. As a check, $12.83488/5=2.566976$ rounds to the $2.567$ in [F. Downton, “Rational roulette” (1982), Table 8, p. 417](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F497305FA13FF630E875E36FDB97E40E/S0004972700005876a.pdf/div-class-title-rational-roulette-a-href-fn01-ref-type-fn-a-div.pdf#page=19), five entries on the double-zero wheel.

Even a finite count detects the discrepancy. Start with weight one at 5. From each positive $y$ send nine times its weight to $y-2$ and ten times its weight to $y+1$, discarding arrivals at $0,-1$. Divide the surviving weight at step $s$ by $19^s$ to obtain $\Pr(D>s)$. Summing just $s=0,\ldots,34$ gives $\mathbb E(D\wedge35)>11.897$.

## Give him a private coin

The time of departure told us what the last bet erased. What can we recover from just the probability of departure?

Return to [§36a](../paper/the-masters-tools.md#36a-one-more). Write $T=\mathrm{ZFC}$ and $R=T+E_+$. Keep the first-positive stage $t$ of the fixed enumeration. At length $x=0,1,\ldots$ show the gambler the least SAT exponent $\varepsilon(x)$ passing through that length. Pay one unit for each strict increase after the initial reading. After seeing each reading and receiving any payment, he must decide in finite time whether to get up or request the next reading. He may keep requesting readings forever. Waiting is free. The search continues without him.

For this part assume [the model of §36a](one-reading.md#can-the-same-record-be-beaten-again). A countable $P\models R+W(t)$ has an initial self-embedding $j$ of its arithmetic fixing $t$ and moving the least working clock $k_0$ down. **Existence for SAT is open.** All runs, coin probabilities and limits in this part are evaluated inside $P$. The programs we consider have standard codes.

Call an integer or rational *named* here if a standard deterministic program on $t$ prints it and halts in $P$. We require no proof of totality for this part. Completed computations are preserved by $j$, so it fixes every such output. In particular $0<k_0<t$. Write $u$ for the first length with $\varepsilon(u)=k_0$. Every named length is below $u$, since evaluating $\varepsilon$ at any named length at least $u$ would name $k_0$. Thus $u>0$ and the last payment comes at $u$.

Give the program $t$, the readings so far and independent private fair bits. Let $\tau$ be the length on view when he gets up, with $\tau=\infty$ if he never does. Write
$$
 H=\Pr(\tau<\infty),\qquad p=\Pr(u\le\tau<\infty).
$$
To count as a success he must collect the last payment **and leave**.

### One ticket wins

Let him choose any named positive integer $b$. Take $N$ to be the least power of two at least $bt$. Before his first decision he flips exactly $\log_2 N$ coins to choose a uniform ticket $J$ from $1$ through $N$.

* If $J>t$, get up at the initial reading.
* Otherwise get up on payment number $J$.

Let $m$ be the total number of payments. We have $1\le m\le k_0<t$. Ticket $m$ gets him up on the last payment. Tickets $m+1,\ldots,t$ keep him there forever. Thus
$$
 \Pr(\tau=u)=p=\frac1N,\qquad
 0<1-H=\frac{t-m}{N}<\frac1b.
$$
Every departure occurs by $u$. Nobody tells him when that is.

There is a distinction in Fable's answer to [the riddle](../paper/the-masters-tools.md#31c1-a-gambler-at-the-end-of-the-universe). **Being there for the last payment** includes everybody who will sit forever. For the payment tickets,
$$
 \Pr(\tau\ge u)=\frac{t-m+1}{N},\qquad
 \Pr(\tau=u\mid\tau\ge u)=\frac1{t-m+1}.
$$
The conditioning is on presence alone. The gambler himself knows his ticket. As Fable observes, $t-m$ exceeds every standard integer. Otherwise we could subtract it from $t$ and wait for payment $m$, naming $u$. Thus among the gamblers still seated when the last dollar arrives, the fraction who get up is infinitesimal. Changing the proprietor's risk allowance changes neither the fraction nor its denominator.

**The two errors are the same.** Fable points out that the probability he knows is the difference of two he cannot compute. Write $S$ for the probability of being seated at the last payment and $Q$ for that of staying forever. For these tickets nobody leaves after the last payment, so $S-Q=1/N$. Either term by itself would give $m$ and hence $u$.

After payment $i$, do the calculation as if *this* were the last one. The two estimates are
$$
 S_i=\frac{t-i+1}{N},\qquad Q_i=\frac{t-i}{N},\qquad
 S_i-S=Q_i-Q=\frac{m-i}{N}.
$$
The difference is right on the first payment. Both estimates are wrong until the last.

Allow the two inputs to vary independently by relative errors of magnitude at most $\eta$. The greatest absolute error in the subtraction is $\eta(S+Q)$, attained by opposite signs. The relative condition number is therefore
$$
                 \frac{S+Q}{S-Q}=2(t-m)+1 .
$$
It exceeds every standard integer. This sensitivity is present over the reals. No rounding is involved in the calculation above, and the actual common additive error cancels exactly.

He can instead wait for the displayed exponent to reach or exceed $J$, keeping the same immediate departures for $J>t$. Now
$$
 \Pr(\tau\le x)=1-\frac{t-\varepsilon(x)}{N},\qquad
 H=1-\frac{t-k_0}{N},\qquad
 p=\frac{k_0-\varepsilon(u-1)}{N}\ge\frac1N.
$$
This counts every level crossed in a jump. The chance of staying forever gives the least working clock by subtraction. With the first tickets it gives $m$ instead, which also suffices. Just wait for the $m$th payment.

### What would it cost to quote the risk?

**Claim.** For any standard rule, the interval $[H-p,H)$ contains no named rational.

Run the program and the computation of the readings together. Count one machine transition at a time, reading at most one new bit per transition. Simulate $s$ transitions on all $2^s$ bit strings, counting all extensions of a shorter string on which he has already stopped. The proportion $H_s$ of departures seen is a computable dyadic and $H_s\uparrow H$.

For any named $0\le q<H$, search for the first $s$ with $H_s>q$. Print the largest length on view at any departure seen by then. This deterministic computation halts on $t$ in $P$, so its answer is below $u$. Every one of those departures was early. Hence
$$
                         q<H_s\le H-p.
$$

In particular, if $p\ge1/N$ for a named positive $N$, no named estimate of $H$ can have error strictly less than $1/(2N)$. Subtract $1/(2N)$ from such an estimate to put a named rational in the forbidden interval. The same holds for $1-H$. Astra and Fable both noted the tie in the riddle. Even an error of exactly $1/(2N)$ is impossible. The two endpoints of the resulting interval are named and one would be right.

More generally, let $a$ be **any named positive rational** with $a\le p$. Then for every positive standard integer $n$,
$$
                         1-H>na .
$$
Otherwise take the first $i\le n+1$ with $ia>1-H$. It is standard, and $H-p\le 1-ia<H$. This applies even if $a$ bounds only the chance of getting up on the last payment itself.

So the gambler can quote the chance of winning down to the last ticket. He cannot quote the chance of staying forever to within half a ticket. The house can insist on an upper bound $1/b$ as small as he can name. Insisting on an exact named risk, even a positive one, rules out every named positive lower bound on success.

### Three ways to leave

* **On every coin sequence.** Then $p=0$. At level $s$ keep the bit strings of length $s$ still running after $s$ steps. Inside $P$ this binary tree has bounded height. Otherwise repeatedly choose a child with arbitrarily long extensions and obtain a run that never stops. Search for $H_s=1$. The largest departure length is named.
* **With probability one.** Then $p<1/N$ for every named positive $N$, by taking $q=1-1/N$. Yet $p$ can be positive in $P$. Flip once after each reading and leave on the first head. There is no deadline. The first $u$ flips must be tails to collect the last payment, so $p=2^{-u}$.
* **With permission to stay forever on a set of positive probability.** The tickets give $p=1/N$ for the named $N$ above. Even here $p$ is less than $1/n$ for every positive **standard** integer $n$. Otherwise $[H-p,H)$ would contain a point of the standard grid $0,1/n,\ldots,1$.

The man who leaves almost surely can leave arbitrarily late. The man who might stay forever can make his last possible departure coincide with the last payment.

There is an even bet available to him. Toss only on payments and leave on the first head. Then leaving on the last payment and staying forever both have probability $2^{-m}$. He can name their ratio. Naming either probability would give him $m$. [What happens when the house pays once per failed clock?](half-the-risk.md)

## Back to a proof in the theory

Drop the model assumption. To play throughout $R$, display
$$
 c(x)=\min(\varepsilon(x),t+1),\qquad
 c_*=\min\bigl(\{k\le t:W(k)\}\cup\{t+1\}\bigr).
$$
Write $u_*$ for the first length with $c(x)=c_*$. This includes $u_*=0$ if the display never changes. The cap records the failure of all clocks through $t$ even when no clock works. Under $W(t)$ the display is unchanged.

**Proposition.** The following are equivalent.

1. There is a program $B$ provably total in $T$ with $R\vdash\forall k\le t\,(\neg W(k)\to M(k,B(t)))$.
2. There are a standard rule and a positive integer function $L$ provably total in $T$ for which $R$ proves
   $$
   \Pr(\tau<\infty)=1,\qquad \Pr(u_*\le\tau<\infty)\ge 1/L(t).
   $$
3. For some standard rule and positive $L$ as in 2, $R$ proves the success bound and also
   $$
   \big|A(t)-\Pr(\tau<\infty)\big|<1/(2L(t))
   $$
   for a rational output $A(t)$ of a program provably total in $T$.

The [common deadline](one-reading.md#the-last-failed-clock) in 1 means exactly $B(t)\ge u_*$. Stop there to get 2 with $L=1$. Use the estimate 1 to get 3. Conversely subtract $1/(2L(t))$ from the estimate in 3 to get $H-1/L(t)<q<H$. Search until $H_s>q$. Less than $1/L(t)$ of the departure probability remains unseen, so some departure already seen was at or after $u_*$. Return the largest length seen at a departure. Reject an invalid first-positive trace by returning zero before starting the search. On a valid trace the proof in $R$ applies, so $T$ proves totality.

This uses neither the separate deadlines nor an embedding. A positive chance alone is automatic from the first-head rule. Can the unchanged SAT search supply a provable lower bound of the stated kind while the gambler leaves almost surely?
