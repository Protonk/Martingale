# Hold the list still

There were seven unanswered letters on Monday. There are seven on Friday. How many of Monday's letters have been answered?

Make a copy of Monday's list. On Friday count how many letters **on the copy** still lack an answer. To learn what happened to the seventh letter alone, make a second copy leaving it off. Consult the same Friday mail for both copies.

## Two cuts in one record

Use the [two tables](seven-dollars.md#how-long-after-a-wrong-forecast) with $T=\mathrm{ZFC}$, $R=T+E_+$ and one fixed adequate standard finite fragment $F$ of $T$. Assume $T$ consistent. Keep the proof codes and order of [§7](../paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language), the two sets of forecast sentences, the [SAT sweep](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock) and the timing rule. Both streams start at zero. One instruction of each per tick, one proof emission at most. The startup delay $t$ in §31d is added only when reporting a round there.

For clock $k$, let $s_k$ and $r_k$ be the first deliveries at the $T$ and $F$ tables. The former is early if the sweep has not confirmed the miss at $k$ strictly before $s_k$. A tie is early. Write $m_k$ for the tick of confirmation. In $R$, $s_k$ always exists. The other two ticks exist together, precisely when clock $k$ fails. For an early delivery with an answer,
$$
              s_k\le m_k<r_k,\qquad
              r_k-s_k=(m_k-s_k)+(r_k-m_k).
$$
These are deliveries at two tables for the **same clock**. Each paper forecasts the actions at its own table. Neither table sends the other a message.

The second wait already has a bound provably total in $T$. Given $k,m$, check that the sweep confirms this miss at $m$. Return zero on failure. On success run the proof scan up to the first $F$ delivery. By [(2a)](seven-dollars.md#which-side-of-the-box) this terminates. Even $m$ alone suffices, since the sweep identifies the clock. Hence a bound in $s_k$ on either $m_k$ or $r_k$, when they exist, gives one on the other. Take a running maximum of the conversion if given only an upper bound. There is no assertion that the second wait is small.

Cut the record twice. Put
$$
 \begin{aligned}
   I_s &= \{k:s_k\le s\text{ and the delivery was early}\},\\
   J_h &= \{k:r_k\le h\},\\
   D(s,h)&=|I_s\setminus J_h|.
 \end{aligned}
$$
Absent events do not enter the sets. These are finite replays. The two readings $s,h$ do nothing to the running machines.

* **Hold the list fixed.** For $h\le H$, the number of its answers received in $(h,H]$ is
$$
                  D(s,h)-D(s,H)=|I_s\cap(J_H\setminus J_h)|.
$$
* **Hold the answers fixed.** Suppose tick $s$ adds clock $k$ to the list. It adds only that clock. Then
$$
              D(s,h)-D(s-1,h)=[k\notin J_h].                         \tag{1}
$$

In (1) the difference starts at one when $h=s$. It drops to zero at the first answer, if any. Adding it for $h=s,\ldots,H-1$ gives exactly $\min\{r_k,H\}-s$ for $H\ge s$, taking the minimum to be $H$ if the answer never comes. In particular, a long wait and permanent silence give the very same readings until the answer arrives.

For example, give the letter counter these figures.

| Unanswered letters | Mail through $h$ | Mail through $H$ |
|---|---:|---:|
| First six | 6 | 5 |
| First seven | 7 | 6 |

The two sixes conceal one arrival and one answer. Subtract down either column. Letter seven was unanswered both times. Subtract along either row. One of the first six was answered.

## How accurate a bound?

The earliest tick at or after $s$ by which all answers ever coming to this list have arrived is
$$
                 B(s)=\max\bigl(\{s\}\cup
                  \{r_k:k\in I_s,\ r_k\downarrow\}\bigr).
$$
This maximum exists by finiteness. Its definition asks an unbounded question. Write $D_*(s)$ for the eventual count. It is the number of **working** clocks on the list.

**Proposition.** The [§31d deadline](../paper/the-masters-tools.md#31d-when-the-count-settles) is equivalent to any one of the following outputs on input $s$. In each case require one standard program provably total in $T$ and a proof of correctness for all $s$ in $R$.

1. Any upper bound on $B(s)$.
2. The exact value of $B(s)$.
3. Just $D_*(s)\bmod 2$.

By [(2c)](seven-dollars.md#how-long-after-a-wrong-forecast), take the maximum of $s$ and the proposed bounds for early deliveries through $s$. This gives 1. Replay through that bound. Start at $s$ and replace it by the tick of any later answer on the list, in order. This gives 2. Reading the count then gives 3.

For the return trip let $p(s)$ be the predicted parity. At a new entry for $k$, (1) at the eventual values gives
$$
                 p(s)\mathbin{\oplus}p(s-1)=[W(k)].                 \tag{2}
$$
On input $(t,k)$ check the first-positive trace, returning zero if invalid. Run to $s_k$. If the payment has already occurred, return its round including $t$. Otherwise apply (2). If the bits differ, return zero. If they agree, run to the payment and return its round. The valid trace supplies $E_+$, so $T$ proves termination in all cases.

The [earlier parity question](odd-waits.md#which-waits-have-to-be-short) promises a working clock. Here the prediction must be right on every prefix, including those containing no working clock at all. We get to use the program twice. A parity reading at any two arbitrary finite times gives no such guarantee.

If $T$ is consistent, no early $T$ delivery occurs in the standard run. The open question concerns what can be proved in $R$.

## Can we hold the sentence fixed too?

Yes. Use a different comparison, already built into [§22a](../paper/the-masters-tools.md#22a-two-proofs-of-the-same-sentence). Here the unit is **bits**. The order in which the original scan emits proofs is unchanged.

Take $F$ as in §22 and let $G=F+\theta$. Apply the diagonal formula of §22a to the fixed Levin search with clock $(n+2)^k$, using $k$ as the parameter. Call the sentence $X_k$. Its spelling, including the numeral, is identical for both checkers. For $U=F,G$, let $P_U(k,l)$ say that among **the same proof strings of at most $l$ bits** there is a $U$-proof of $X_k$. Use identical rules and coding so every $F$-proof is already a $G$-proof of the same length. The one extra permission is to use $\theta$ as an axiom.

Write $M(k,l)$ for a satisfiable miss through $l$ bits. The formula of §22a says
$$
 X_k\ \longleftrightarrow\ \forall l\,
 \big[(P_F(k,l)\lor(\theta\land P_G(k,l)))\longrightarrow M(k,l)\big].
$$
We compare the two existence bits. Several proofs of the same conclusion still give one. For a common theorem let
$$
 \begin{aligned}
     a_k&=\text{shortest }G\text{-proof length},\\
     b_k&=\text{first missed formula length},\\
     c_k&=\text{shortest }F\text{-proof length}.
 \end{aligned}
$$
By §22a, $a_k\le c_k$ and $b_k\le c_k$. In particular
$$
        [P_G(k,l)]-[P_F(k,l)]=[a_k\le l<c_k].
$$
The number of consecutive length cutoffs at which the answers differ is exactly $c_k-a_k$. This includes zero. Where only $G$ proves the sentence the disagreement persists.

**Proposition.** The §31d deadline is equivalent to a unary $H$ provably total in $T$ with
$$
  T\vdash\quad \forall k,l\quad
  P_G(k,l)\land\Box_F X_{\dot k}\ \longrightarrow\ P_F(k,H(l)).     \tag{3}
$$
Thus one can equally ask for a bound in $a_k$ on $c_k-a_k$ on common theorems. Take a running maximum for the converse. The premise that an $F$-proof exists supplies neither that proof nor its length to the program.

**From the deadline.** At input $l$ list the finitely many $k$ with $P_G(k,l)$ by parsing the conclusions. For each, test $M(k,l)$. If it holds, find an $F$-proof by (30a). Otherwise §22a gives $E_+$. Run the original scan to its first sign and use the deadline at $(t,k)$ to decide whether payment $k+1$ ever comes. On payment find an $F$-proof. On silence through the deadline there is no such proof by (30a). Return the largest length found or zero. Each search has a proof of termination in $T$.

**From (3).** Given a valid positive trace, [§22](../paper/the-masters-tools.md#22-a-refutation-and-its-first-stage) constructs a refutation of $G$. Append a proof of $X_k$ and call the resulting length $l$. If clock $k$ ever fails, (30a) gives $\Box_F X_{\dot k}$, so (3) and §22a give $M(k,H(l))$. Test through that length. On success run to the payment, which must occur by nesting, and report its round. Otherwise return zero, also the answer on an invalid trace. This gives the deadline.

We can see which part of the difference is at issue.
$$
 c_k-a_k=\max(0,b_k-a_k)+\bigl(c_k-\max(a_k,b_k)\bigr).
$$
The second part has a bound provably total in $T$ in terms of $\max(a_k,b_k)$. At input $x$ list just the $k$ with $P_G(k,x)$ **and** $M(k,x)$, then find their $F$-proofs by (30a). The question is whether the first part has such a bound in $a_k$ alone. Whenever $b_k>a_k$, §22a already gives the positive sign. Under consistency this never happens at a standard instance. The finite calculation that produces the sign still gives no deadline for the missed formula.

Keep the search fixed throughout. The padding example in [§22b](../paper/the-masters-tools.md#22b-removing-one-axiom) changes the solver. Dropping the common-theorem premise from (3) would require every extra-axiom proof to be replaceable. Under $E_+$ there is such a proof for every $k$, so (30a) would give a miss at every clock. Conversely, given the first line of (25), (30a) guarantees a replacement for every listed $k$. Search for them all and take the largest length. Neither that line nor (3) has been proved for SAT.

The [Lean checks](../formal/Communication.lean) in the Envelope namespace verify the fixed-list count, the addition of one question and the parity change. The conversions between provably total programs and the proof-length comparison are arguments on paper.

## What survives a change of sentence?

[§31d.7](../paper/the-masters-tools.md#31d7-how-much-shorter-is-the-proof) gives Fable's criterion. Keep both proof index sets, with construction and recognition verified in $T$. The existence of a bound in (3) is unchanged. We can still make the shortest replacement exceed any one proposed estimate by choosing the sentence afterwards. [§§31d.8–31d.10](../paper/the-masters-tools.md#31d8-ask-for-the-estimate-first) check the delayed formula with both the time and the output tested and recover the first sign from proofs that fit their own allowance.

The [finite exhibition](../paper/the-masters-tools.md#31d3-which-picture-goes-with-which-label) puts all the answers to the list of length $L$ on one SAT formula. On [one play with no length cutoff](../paper/the-masters-tools.md#31d11-how-much-must-they-remember-to-pass), the same open bound would allow the machines to return to a complete earlier state once the corrections end. Letting them pass forever while a correction remains possible destroys the implication back to (3).
