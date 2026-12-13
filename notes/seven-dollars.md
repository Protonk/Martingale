# You won't get up on seven

Suppose the gambler has seven dollars in his pocket. Someone hands him a proof that he will never get up with seven dollars. He gets up.

The proprietor would have been better advised to hand him a proof that the house owes him an eighth dollar. Given that proof, he'll stay. If the two proofs come one at a time, which has to come first?

We can arrange this experiment without a coin. The two pieces of paper concern different things. One predicts what the man will do. The other predicts what the house will do if he sits tight. We'll first see how a proof of agreement can cost a dollar. In the [experiment with two tables](#how-long-after-a-wrong-forecast) a single wrong forecast will give us back the first sign in the book. Then we'll [return to seven](#two-pieces-of-paper).

## What the proof would cost

Put $T=\mathrm{ZFC}$, assume it consistent and take a sufficiently strong standard finite fragment $F$ of $T$. Write $C_F=\operatorname{Con}(F)$. Use the proof scan $e$ of [§7](../paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language), retaining its steps and reading just those proofs using axioms of $F$. Keep the blank-input SAT sweep of [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock). It starts at exponent zero, verifies the answer and tries all assignments, advancing one clock on each confirmed miss. Count a dollar on each advance. Write $W(k)$ if the fixed search succeeds on every satisfiable formula with clock $(n+2)^k$, and $\Box_F X$ if $X$ has a proof in $F$. Run one instruction of each machine per tick. Let $m_k$ be the tick of the advance from clock $k$. This is a time, distinct from the length of the missed formula. By nesting, $m_k$ exists exactly when $\neg W(k)$.

Let $p_k$ be the first emission of an $F$-proof of $A_k$ below. Obtain the formula with its clock parameter by diagonal substitution as in [§22a](../paper/the-masters-tools.md#22a-two-proofs-of-the-same-sentence). Give a tie to the proof.
$$
 \begin{aligned}
 A_k&:\quad p_k\downarrow\ \longrightarrow\ m_k\downarrow\ \land\ m_k<p_k,\\
 B_k&:\quad m_k\downarrow\ \longrightarrow\ p_k\downarrow\ \land\ p_k\le m_k .
 \end{aligned}
$$
Here $A_k$ is literally an agreement test. One instrument reports whether the advance has occurred **before** the current tick. The other reports the same bit, except that it puts a one on the tick of the first proof. There can be at most one disagreement.

The fragment proves $A_k\lor B_k$. It proves $C_F\to A_k$, since any violation supplies both an $F$-proof of $A_k$ and a finite trace refuting it in $F$. Conversely, if $m_k$ occurs, either a proof has already appeared or $F$ can certify the miss and the absence of a proof through that tick. The latter two facts prove $A_k$ for every later tick. Thus in $T$,
$$
    A_k,\qquad \Box_F A_{\dot k}\longleftrightarrow\neg W(k),
          \qquad B_k\longleftrightarrow W(k).                       \tag{1}
$$
At a working clock both statements of order are true. Only the second can have a proof in $F$.

**What would that proof say about the first?** At a fixed numeral,
$$
 F\vdash B_k\qquad\Longleftrightarrow\qquad
 F\vdash A_k\leftrightarrow C_F .                                    \tag{2}
$$
Together the two orders force silence. In particular there is no proof of $A_k$, which implies $C_F$. This gives the forward implication. For the converse assume the equivalence has an $F$-proof and work in $F$. A violation of $B_k$ is a finite trace. It gives $A_k$ and $\Box_F A_{\dot k}$, hence $C_F$ and $\Box_F C_F$. Formalized Löb gives $\Box_F C_F\to\neg C_F$, as in [§16a](../paper/the-masters-tools.md#16a-two-complete-enumerations). The proof conversions are uniform in the numeral.

Here $E_+$ says that the first proof of either sign of $\theta$ in $e$ is positive, at some tick $t$. The §31d deadline is a program $b(t,k)$ provably total in $T$. Under a valid positive trace at $t$, $T$ must prove that dollar $k+1$, if ever paid, comes by round $b(t,k)$, counting the $t$ rounds before the sweep starts.

A proof of $W(k)$ in $F$ suffices for $B_k$. A proof of $B_k$ suffices for $W(k)$ in $F+C_F$. The uniform deadline of [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles) is equivalent to the existence of a fixed $F$ with
$$
 R\vdash\forall k\ (\Box_F A_{\dot k}\lor\Box_F B_{\dot k}),
       \qquad R=T+E_+ .
$$
Indeed, take $F$ large enough to certify working clocks as in §31d and use (1) for failures. Conversely search for either proof. A proof of $A_k$ comes after the payment and a proof of $B_k$ rules it out by reflection. On input $(t,k)$ return zero on an invalid first-positive trace. Otherwise add the startup delay $t$ to the tick of the first certificate. The proof in $R$ gives totality in $T$ because the valid trace supplies $E_+$.

The comparison of a proof with a finite witness has a long history. See [Kurahashi, *Some Observations on the FGH Theorem*, Theorems 1.1–1.2](https://arxiv.org/pdf/2110.14872#page=1).

## Which side of the box?

In [Nozick's account of Newcomb's problem, pp. 114–116](https://danielhoek.com/wp-content/uploads/2020/02/Nozick-Newcombs-Problem-and-Two-Principles-of-Choice.pdf#page=1), the choice comes after the prediction. On p. 116 he makes the back of the opaque box transparent. Somebody sitting on the other side can see what is in it. He can sit there hoping you will take both boxes.

Let him tell you.

Seat two gamblers at the same table. The proprietor wants a written forecast of whether they'll get up together. Staying seated together forever counts as agreement. He wants two answers on **one piece of paper**.

* $a$ is the answer if he keeps the envelope sealed.
* $b$ is the answer if he lets the second gambler read it.

One means agreement. The proprietor chooses what to do with the envelope only after it arrives. Both policies are specified in advance, so the forecast concerns two deterministic continuations of one history. We ask what can be proved about them. Neither gambler has to choose an optimal bet.

Fix clock $k$. Use the first proof in $e$ from $F$ of any one of the four joint forecasts. This is the only delivery. More precisely let $G_s,G_o$ assert agreement under the sealed and open policies respectively. For a sentence $X$ put $X^1=X$ and $X^0=\neg X$. The four conclusions are $G_s^a\land G_o^b$ at the given numeral, with spellings fixed by the same program substitution as in [§16d](../paper/the-masters-tools.md#16d-a-proof-that-changes-the-order). A proof about just one policy stays in the file.

Until delivery both gamblers sit still. On delivery the first gets up. If the envelope stays sealed the second gets up too. If he reads it, he gets up provided either the house paid dollar $k+1$ **strictly before delivery** or the paper says the two men will disagree if he reads it. Otherwise he stays seated forever. A later payment cannot change his mind.

Suppose the money hasn't come. If the paper says they'll agree, the first man gets up alone. If it says they'll disagree, they get up together. Write $p$ for the bit saying the money came earlier. On delivery the actual answers are
$$
                       (1,\ p\lor\neg b).
$$
The only correct forecast is $(1,1)$ and it requires $p=1$. Even if the proprietor leaves the envelope sealed, the paper is answerable for what would happen if he opened it.

Write $L_k$ for delivery. We get an exact price for silence **inside the fragment**.
$$
        F\vdash\quad \neg L_k\ \longleftrightarrow\ C_F\land W(k).     \tag{2a}
$$
A wrong first forecast refutes $F$. The finite record proves its negation in $F$, since both gamblers' responses are irrevocable, and already contains its proof. Thus $C_F$ requires any delivery to follow payment, with both bits one. Conversely a contradiction in $F$ supplies a forecast by explosion. And if payment comes with no delivery through that tick, $F$ can verify this prefix and prove $(1,1)$. They are still sitting together and any later delivery gets them both up. The proof must eventually arrive. This proves (2a).

Here is a distinction between two instruments that have never made a sound. Suppose $k$ works. There is no envelope. The proprietor never gets to choose. The fragment proves agreement with the envelope sealed. It can prove **neither answer** with the envelope open. Either proof could be joined to the proof for the sealed case and sent to the table. And even in the sealed case, where agreement is easy, a proof that the men will both stay seated would prove $C_F$.

We can count the difference. Since $F$ proves $G_s$, and $T$ proves $C_F$, we have
$$
  T\vdash\quad G_s\land G_o,\qquad
  \Box_F(G_s\leftrightarrow G_o)\ \longleftrightarrow\
  L_k\ \longleftrightarrow\ \neg W(k).                               \tag{2b}
$$
The proof predicate here uses the numeral for $k$. The equivalence of the two answers can be converted to a joint positive forecast, and a delivery gives just such a forecast in $T$. Strict precedence applies to the joint paper that actually triggers the gamblers. The conversion of a shorter proof can take time.

Give each clock its own table and let all tables read the same two streams. By any tick, the number of tables served is at most the number of dollars paid. Every paid dollar eventually has its own table served. If the first working clock is $k_0$, exactly $k_0$ tables ever receive a forecast, although the two answers agree at **every** table.

There is a control in which we needn't suppose anything about SAT. Have the house pay no money at all. Then (2a) says that permanent silence is equivalent in $F$ to its own consistency. Both gamblers stay seated. The distinction between the two proofs is already there.

### How long after a wrong forecast?

Set up two tables for clock $k$. One accepts forecasts proved in the finite fragment $F$. The other accepts forecasts proved in **all of $T$**. Each forecast describes the gamblers at its own table. Keep the code of $e$, the SAT machine and both schedules unchanged. The conclusions name the table and include the numeral for $k$ in a fixed readable position.

Write $s_k$ for the first delivery at the $T$ table and $r_k$ for the first at the $F$ table. Call the first delivery at the $T$ table **early** if no tick before it paid dollar $k+1$. A tie is early. By the two-bit calculation this forecast is wrong whichever pair is written on it.

The argument of (2a) works inside $T$ for its own table too. Now work in $R=T+E_+$. By [(11a)](../paper/the-masters-tools.md#8a-the-two-first-signs), $R$ has $\neg\operatorname{Con}(T)$ and still has $C_F$. Hence **every** $s_k$ exists. The tick $r_k$ exists just when clock $k$ fails. If $s_k$ is early and $r_k$ exists, then $r_k>s_k$.

**Proposition.** Fix any one adequate standard $F$. The deadline of §31d is equivalent to the existence of a program $g$ provably total in $T$ for which
$$
 R\vdash\forall k\ \bigl(s_k\text{ early}\ \land\ r_k\downarrow
                  \ \longrightarrow\ s_k<r_k\le g(s_k)\bigr).        \tag{2c}
$$
The program takes **only the tick of the wrong forecast**. Nobody gives it the clock, the first sign or even the contents of the envelope.

Given the deadline $b(t,k)$, run $e$ through the input tick $s$. Check whether it is a first delivery at a $T$ table, reading $k$ from the emitted conclusion. Replay the sweep to check that it is early. Return $s$ on a failed check. Otherwise the finite trace gives a $T$-proof refuting the very forecast just emitted. We have a contradiction proof. Run $e$ from the start until the first sign of $\theta$. By (11a) **one sign must come**. Return $s$ on a negative sign.

On a positive sign at $t$, check for dollar $k+1$ by round $b(t,k)$, including the startup delay $t$ of §31d. If absent, return $s$. If present, run to the first $F$ delivery and return its tick. By (2a) payment guarantees delivery. This proves totality in $T$, including the cases in which the sign is wrong or the clock works. In $R$ the sign is positive and the deadline catches every payment that ever comes, giving (2c).

Conversely on input $(t,k)$ check the first-positive trace, returning zero if invalid. Run to $s_k$. If the money came earlier, return $t+s_k$. Otherwise return $t+g(s_k)$. Should the house ever pay, (2a) supplies $r_k$, (2c) bounds it and the money precedes it. This is a deadline.

One can see exactly what a failure of (2c) would mean. By §31d take an arithmetic end-extension $M\subseteq_{\rm end}N$ between models of $R$ losing an old working clock $k$. The $T$ envelope is already on the table in $M$. Both models see the **same wrong prediction**, the same proof of it and the same finite refutation. In $M$ the other table sits in silence forever. In $N$ its envelope arrives later than every integer of $M$, in particular later than every $g(s_k)$ of the indicated kind. Conversely such a pair rules out (2c).

We can recognize the mistake on delivery. Can we set a time to quit waiting for the other envelope? Consistency of $T$ excludes an early $T$ delivery in the standard run. The question about the two tables belongs to the models of $R$.

## Two pieces of paper

Let the gambler keep the money. This time he can see how much he has, and both pieces of paper are about the amount in his pocket.

Write $u(s)$ for the count after $s$ instructions of the blank-input sweep. Under a positive sign at $t$, $u(s)=q(t+s)$ in §31d. Give the observer a proposed clock $j$. His display reads
$$
        c_j(s)=\min\{u(s),j+1\},\qquad
        D(j,i)=[c_j\text{ eventually stays at }i].
$$
The display settles, even if every clock fails. At $i\le j$ the assertion $D(j,i)$ says precisely that $i$ is the least working clock. At $i=j+1$ it says that $j$ fails. The house keeps counting after the display fills.

Choose a standard finite fragment $V$ of $T$ containing the elementary facts about the sweep, trace verification and proof coding. Choose a larger standard finite $F$ which proves reflection for $V$ on the single formula $\neg D(j,i)$ with numeral parameters. Such an $F$ exists by reflection in $T$ for the fixed list of axioms. Write $H(j,i)$ for “the observer on input $j$ stops and prints $i$”. His program can compute this spelling from its own code by [§8a](../paper/the-masters-tools.md#8a-the-two-first-signs). Fix distinct spellings of the two conclusions.

At tick $s$ read the count and all emissions of $e$ through step $s$, including this step. For the current reading $i=c_j(s)$ look for

| Paper | Claim | Accepted from |
|---|---|---|
| Denial | $\neg H(\bar j,\bar i)$, he won't get up on $i$ | $F$ |
| Veto | $\neg D(\bar j,\bar i)$, the display won't finish at $i$ | $V$ |

**Get up and print the reading the first time a denial is on file without a veto.** Keep both sorts of paper even when they arrive before the amount in question. At the ceiling the display cannot change, so a sound veto there is impossible once it is reached.

Each tick refers to the two original instruction counts. Comparing the records is a separate finite computation. The observer can replay both prefixes. He has no power to delay the SAT machine, to reorder the proof stream or to find out the value of $D$ by inspection.

### What the fragment can prove about him

$$
             F\vdash\forall j\ \bigl(\exists i\,H(j,i)
                          \longleftrightarrow \neg C_F\bigr).       \tag{3}
$$
If he stops, the trace proves $H(\bar j,\bar i)$ in $F$. The proof of its negation is in the trace. Conversely suppose there is a contradiction proof in $F$. The display eventually has some final value $i$. Reflection for $V$ excludes any veto of that value. Explosion and completeness of $e$ supply a denial, and it stays on file. He must have stopped by the time both the denial and the final reading are present. This argument takes place in $F$, which can reflect the smaller fragment even under $\neg C_F$.

So $T$ proves he never leaves. Put $S_F=F+\neg C_F$. By the second incompleteness theorem $T$ proves $S_F$ consistent, and $S_F$ proves he always leaves. There is no appeal to soundness of $S_F$.

**Strict precedence.** Work in $T$. If a denial arrives while its amount is on display, the veto must be strictly earlier in $e$. Otherwise the observer would stop at that tick or have stopped already. A single emission cannot carry both conclusions. For a denial received in advance the veto need only be there by the first tick showing that amount, if it ever comes.

For example, suppose he reaches seven at tick 50 and stays at seven through tick 80. A denial for seven at tick 63 puts a veto somewhere through tick 62. A denial at tick 40 only puts a veto somewhere through tick 50. The observer could receive the denial first and still have both pieces of paper by the time he has the seven dollars.

## Which amounts remain possible?

Let $H$ depend on the chosen $V,F$ throughout. The two implications we need are uniform theorems of $T$.
$$
 \boxed{\quad
  \Box_V\neg D(\dot j,\dot i)
      \ \longrightarrow\ \Box_F\neg H(\dot j,\dot i)
      \ \longrightarrow\ \neg D(j,i).
 \quad}                                                            \tag{4}
$$

* Given a veto, run $e$ to its emission. By (3) and $C_F$ the observer has not stopped. Certify that finite prefix in $F$. The veto stays on file, so the observer can never print $i$. This gives an actual $F$-proof of the denial.
* If the display settles at $i$, reflection excludes the veto. A denial at any time, however early or late, would make him stop. Again use (3) and $C_F$.

Also, for some fixed larger finite fragment $U$ the second implication in (4) gives
$$
 T\vdash \Box_F\neg H(\dot j,\dot i)
        \longrightarrow \Box_U\neg D(\dot j,\dot i).                \tag{5}
$$
Take $U$ containing the derivation of that implication. Supply the finite check of the denial proof at the numerals, then apply the derivation.

Call $i$ **possible** if $\operatorname{Con}(F+H(\bar j,\bar i))$. By deduction this is exactly the absence of an $F$-proof of the denial. By (3) we could equally well use $S_F+H(\bar j,\bar i)$. Thus the actual final reading is always possible, even though $T$ proves that the observer never prints it. In particular if $S_F$ proves a particular numeral is his answer, that numeral must be right. This last conclusion is special to the observer.

The idea of answering a proof about one's own output occurs in Hamkins's proof of Woodin's universal algorithm theorem. There the machine can append a proposed sequence. Here the SAT sweep has already put an amount on the display. All the observer can do is take it or wait. See [Hamkins, *The modal logic of arithmetic potentialism and the universal algorithm*, Theorem 14, pp. 12–13](https://arxiv.org/pdf/1801.04599#page=12).

### One argument for all the fragments

Take an increasing sequence $V_n$ exhausting $T$, starting with the indicated base. For each standard $n$ choose $F_n$ as above and use $H_n$ for its observer. These may be chosen effectively by searching for the reflection proofs. We only require a separate verification for each standard $n$.

**Proposition.** Let $M$ be a countable model of $R$ and $j,i\in M$. Assume the $V_n$ are the usual recursive initial fragments with a fixed base. The following are equivalent.

1. For every standard $n$, $M$ satisfies $\operatorname{Con}(F_n+H_n(\bar j,\bar i))$.
2. In some arithmetic end-extension $N\models R$ of $M$ the display at $j$ finishes at $i$. We allow $N=M$.

For 2 to 1, a denial proof in $M$ would persist to $N$, contradicting (4) there. For 1 to 2, the first implication in (4) shows that $M$ sees no proof of $\neg D(\bar j,\bar i)$ in any standard $V_n$. Thus $M$ regards $V_n+D(\bar j,\bar i)$ as consistent for every standard $n$. The positive trace makes $M$ nonstandard under consistency of $T$. Apply overspill to the **ordinary fragments $V_n$**, with the parameters $j,i$ fixed. We need no uniform reflection for the observers. Take a nonstandard such index and apply completeness inside $M$ as in [§22g](../paper/the-masters-tools.md#22g-a-finite-change-of-language). The internal model satisfies every standard axiom of $T$. The numeral map identifies the old arithmetic with an initial segment, because internally every predecessor of a numeral is one of the preceding numerals. The old trace still gives $E_+$. This proves 2, including for nonstandard $j,i$.

Compare [Hamkins, Lemmas 2–3, pp. 6–7](https://arxiv.org/pdf/1801.04599#page=6) for arithmetic. Here the internal model is of a fragment of set theory and the extension concerns its arithmetic alone.

## Just one dollar

The uniform deadline in §31d exists **if and only if** for one fixed pair $V,F$ we have
$$
 \boxed{\qquad R\vdash\forall j\
     \bigl(\Box_F\neg H(\dot j,\dot j)\ \lor\
           \Box_F\neg H(\dot j,\overline{j+1})\bigr).\qquad}       \tag{6}
$$
The bars in a proof predicate designate the numerals computed from the parameters. We only ask to exclude one of the last two amounts. Both may be excluded if the display settles earlier.

With the deadline, choose $V$ large enough to give the certificates of $W(j)$ in §31d. If $j$ works, its certificate excludes the ceiling $j+1$ in $V$. If it fails, the finite advance excludes $j$ in $V$. Translate by (4).

Conversely, on input $(t,k)$ check the positive trace, returning zero on failure. Start with $j=0$. At $j$ the house has paid exactly $j$ dollars. Look for either proof in (6).

* If the denial excludes $j+1$, clock $j$ works by (4). No more payments are coming. Return zero.
* If it excludes $j$, the next dollar must come. Indeed the count has reached $j$ and cannot finish there. Run the original sweep up to this payment. At $j=k$ return the payment round including the startup delay. Otherwise add one to $j$ and repeat.

For clarity, the program replays the sweep and can save its position while it checks proofs. The returned round is counted on the original clock. The trace allows the use of $R$, so $T$ proves termination, and the result is a deadline for payment $k+1$ if it occurs.

We can ask for the exact amount instead. Ask $R$ to prove that for every $j$, **some numeral** $i\le j+1$ has an $S_F$-proof of $H(\bar j,\bar i)$. The same deadline suffices. Every value other than the actual final one can be vetoed in $V$ using a proof of the first working clock and a trace of the preceding payments, or just the trace to the ceiling. By (4) collect the corresponding denials. The list is internally finite, even at nonstandard $j$. In $S_F$ use (3) and the list to prove the remaining value. Conversely such a proof excludes at least one of the two distinct amounts in (6). A denial proved in $S_F$ already has an $F$-proof, since under $C_F$ there is no output.

**If the deadline fails, one clock suffices for all the observers.** By §31d take an arithmetic end-extension $M\subseteq_{\rm end}N$ of countable models of $R$ losing an old working clock. Choose $j$ to be the least working clock of $M$. All preceding payments persist. In $M$ the display finishes at $j$. In $N$ it finishes at $j+1$, however many clocks were lost. The proposition makes both amounts possible in $M$ for every standard observer. Conversely such a collision excludes (6) for the cofinal family and hence excludes the deadline. The end-extension in the proposition is allowed to depend on the amount.

### A parity check

For the [prediction problem](odd-waits.md#which-waits-have-to-be-short) under a promised $W(j)$, delete the ceiling from consideration. The condition is that for some fixed observer, $R$ proves that **all possible amounts at most $j$ have the same parity**, for every $j$.

Given a predictor, take $V$ containing the proof of its conditional correctness, with the positive sign discharged. The trace at $t$ and the computation on $(t,j)$ can be certified there. A value $i\le j$ of the final display implies $W(j)$ and least exponent $i$. Thus $V$ vetoes every such $i$ with the wrong parity. Apply (4).

Conversely check the trace, then search for a list of $F$-denials covering either all even amounts through $j$ or all odd ones. Output the opposite parity. One list exists by internal finite collection, even if the promise fails. When $j$ works the actual total is at most $j$ and cannot be denied. This proves the claim with a program provably total in $T$.

## How much did the apparatus contribute?

One change to the **receiver** in (2) lets us remove the reference to the order sentence from the test for a certificate. This is a control. Keep $e$ unchanged. At step $s$ sound a bell if the record so far contains either an $F$-proof of contradiction or $F$-proofs of **both** $D$ and $D\to C_F$ for any sentence $D$. Let $b$ be the first bell. In $F$,
$$
                      b\downarrow\ \longleftrightarrow\ \neg C_F .
$$
Indeed the pair supplies a proof of $C_F$. Certify that proof inside $F$ and apply formalized Löb to obtain a proof of $\neg C_F$ as well. Join the proofs. The other direction uses completeness of $e$.

Accept this record too as a proof receipt, since the resulting contradiction proof can be converted to a proof of any sentence. Compare by the tick of the record. Charge the conversion separately. The raw $F$-proof of the order sentence is still accepted as before. Thus the first receipt is the earlier of the raw proof and $b$. The bell test itself knows nothing about the SAT search or the sentence compared.

Let $\triangleleft$ be $\le$ if the proof receipt wins a tie and $<$ if the payment wins a tie. Form $A^\triangleleft_k,B^\triangleleft_k$ afresh with this convention. The second order says that if $m_k$ occurs, the first proof receipt beats it according to $\triangleleft$. The first says that if there is a receipt, the payment beats it by the complementary convention.

For each fixed numeral $k$ we have an equivalence of **provability**.
$$
 F\vdash B^\triangleleft_k
 \quad\Longleftrightarrow\quad
 F\vdash \bigl(m_k\downarrow\ \longrightarrow\
                  b\downarrow\ \land\ b\triangleleft m_k\bigr).       \tag{7}
$$
A bell supplies a receipt, giving the reverse implication. For the forward one, suppose $F$ proves the second order. Together the orders preclude the bell. So $F$ proves $A^\triangleleft_k\to C_F$. Take the step $s$ at which such a proof is emitted. There is no actual proof of $A^\triangleleft_k$, since otherwise $F$ would prove $C_F$. The fragment can verify the finite absence through $s$. Any later raw proof of $A^\triangleleft_k$ rings the bell at the latest on its own step, by the pair test. Thus $F$ proves that the first receipt arrives precisely at the bell, if either occurs. This gives the right side of (7).

**One tick can matter.** For a control house, pay exactly once at $b$ if it comes. The right side with $\le$ is immediate. With $<$ it would prove $C_F$. The standard payment histories are both empty. The sentences depend on the tie convention. We have left the proof codes in their original order.

**At most one clock can change.** Return to the SAT payments of §24a, keeping this modified receiver. If the weak inequality in (7) is provable at $k$, the strict one is provable at $k+1$. Indeed payment $k+2$ must be strictly later than payment $k+1$ whenever it occurs. Both sets of certified clocks are final segments, with at most one integer between their thresholds. This uses the order of confirmed advances. First missed formula lengths can tie.

**What is left for SAT?** The observer is generic for a nondecreasing bounded display. Its possible readings have an exact interpretation for the fixed search. We still have to prove (6) for one fragment pair, or realize a single $M,j$ supporting both adjacent amounts for every standard observer. The artificial bell supplies neither. Even (6) would give the conditional deadline, leaving both directions of (25) to be settled for the original order.

## What Lean checked

In the [Lean file](../formal/Communication.lean), `ProofOrder.price_of_agreement` proves (2) in the Lindenbaum algebra from the order, silence, consistency and finite certification implications using formalized Löb. `Envelope` checks the two answers, strict precedence and (2a) given the three proof rules for a false forecast, a payment with a quiet prefix and explosion. `PaymentObserver` checks stabilization of a capped count, exclusion by a retained veto after a quiet prefix, strict precedence when the denial arrives during the wait, the effect of a denial of the final amount given sound vetoes, and the adjacent readings when a working clock is lost. The proof coding, reflection, model construction, equivalences with the deadline and parity, and the separate change of receiver in (7) are arguments on paper.
