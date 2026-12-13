# Which way shall we round?

Count the people in the room. Count them again, including the proprietor. Subtract.

There is one proprietor. We can get this answer right without knowing whether anybody will ever get up. Now let the two counts be rounded to even numbers. In the game of [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles), asking for evidence that the subtraction gives **two** has a different meaning according to which way we round.

* Round down and the request costs us the full deadline in §31d.
* Round up and it costs us the parity of the least working clock, given a clock that works.

That one bit is exactly what we can be missing at the half bound in [§31d.2](../paper/the-masters-tools.md#31d2-half-the-chance-of-staying-forever).

## Ask Kahan

Velvel Kahan gives the following cure in [*How Futile are Mindless Assessments of Roundoff in Floating-Point Computation?*, §6, pp. 18–20](https://people.eecs.berkeley.edu/~wkahan/Mindless.pdf#page=18). Near zero we want
$$
                   F(z)=\frac{\exp(z)-1}{z},\qquad F(0)=1.
$$
Suppose $z$ is exact and $u$ is the rounded exponential. Almost all the leading digits cancel in $u-1$. Kahan keeps the subtraction. He gives up the exact $z$ in the denominator and uses $\log u$ instead. Return one if $u=1$.

Here are two examples in arithmetic with 53 significant binary digits, rounding each operation to nearest, including the exponential and logarithm.

| $z$ | $u$ | $(u-1)/z$ | Kahan's rule | $F(z)$ rounded once |
| --- | --- | ---: | ---: | ---: |
| $2^{-54}$ | $1$ | $0$ | $1$ | $1$ |
| $2^{-53}$ | $1+2^{-52}$ | $2$ | $1+2^{-52}$ | $1$ |

At the second input $1+z$ lies exactly halfway between two machine numbers. The next term of the exponential puts us over. In both rows the subtraction itself is exact.

Write $u=\exp(z+\beta)$. Before the remaining roundings, Kahan's quotient is exactly $F(z+\beta)$. How much can that matter? Since
$$
 F(z)=\int_0^1 e^{sz}\,ds,\qquad
 0\le\frac{F'(z)}{F(z)}=\frac{\int_0^1 s e^{sz}\,ds}{\int_0^1 e^{sz}\,ds}\le1,
$$
the change in $\log F$ is at most $|\beta|$. The two parts of the quotient have agreed on a slightly different question.

For the tickets in §31d.1 the wrong question is “What if the dollar just paid was the last?” Work in tickets, multiplying the probabilities by $N$. On payment $i$ the proprietor's two counts are $A_i=t-i+1$ and $B_i=t-i$. If there will be $m$ payments, both errors are $m-i$. On two successive payments we can reproduce the middle column of the table with integer arithmetic.
$$
      A_{i+1}-B_i=0,\qquad A_i-B_i=1,\qquad A_i-B_{i+1}=2.
$$
Moving both observations back a million payments costs nothing if the payments are there. Moving just one back a single payment costs the entire answer.

For any two errors $e_A,e_B$, subtraction passes on precisely $e_A-e_B$. The larger the counts compared with the difference, the more we should like to arrange for a common error. If what we want to detect is a failure of agreement, the same subtraction makes a sensitive instrument. We can test the instrument by putting in a discrepancy of exactly one.

## One extra chair

Keep the original enumeration and SAT search of [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock). Write $T=\mathrm{ZFC}$, $R=T+E_+$ and $t$ for the first positive stage. Let $q(s)$ count confirmed advances through round $s$ as in §31d. The total is the least working clock $k_0$, or $\infty$ if every clock fails.

Seat one person for each clock $0,\ldots,j$. Get up when the machine confirms the failure of your clock, in order, one per advance. At round $s$ there are $x_j(s)=\max(0,j+1-q(s))$ customers left. The proprietor stays. The two counts $x_j(s)+1$ and $x_j(s)$ always differ by one. Even if the search goes on forever, the count in this finite room settles at
$$
 x_j=\#\{i\le j:W(i)\}=
 \begin{cases}
 0 & \text{if clock }j\text{ fails},\\
 j+1-k_0 & \text{if clock }j\text{ works}.
 \end{cases}
$$

A lamp flashes when the **rounded** counts differ. With rounding to multiples of two we get

| People left besides the proprietor | Round both down | Round both up |
| --- | ---: | ---: |
| $0$ | $0$ | $2$ |
| $1$ | $2$ | $0$ |
| $2$ | $0$ | $2$ |
| $3$ | $2$ | $0$ |

We ask for a single standard program on $(t,j)$ which $R$ proves halts if and only if the **final** reading is two. It may use the trace and run the search. Nobody tells it when the room has settled. Its halt is irrevocable. The two directions of rounding complement one another, so the word *halts* matters.

**Down.** A final flash implies that $j$ works. At $j=k_0$ there is exactly one customer left and the lamp flashes. At round $s$ simulate the first $s$ steps of the program on each $i\le s$. Accept a halt at $i$ if $q(s)\ge i$. Every smaller clock has then failed and $i$ works. We have caught the last payment, allowing zero payments.

For a deadline at $j$, race this discovery against payment $j+1$. Return the round reached. In the first case no more payments are coming. In the second the one we wanted has arrived. At least one search succeeds. Checking the input trace first and returning zero on invalid inputs gives totality in $T$. Conversely the §31d deadlines through $j$ decide all $j+1$ clocks and hence the reading.

**Up.** Race the programs for $j$ and $j+1$. If $j$ fails the first one halts, since the room empties. If $j$ works exactly one halts, say at $h$, and $k_0\equiv h+1\pmod 2$. Thus the race gives a $T$-provably total program on $(t,j)$ whose parity prediction $R$ proves correct whenever $W(j)$. It may answer either way if the promise fails.

Conversely, halt if the prediction agrees with $j+1$ modulo two, or if payment $j+1$ arrives. This recognizes precisely the upward flash. The second exit matters when the promise fails.

## What was missing at half

Let $Q=2^{-k_0}$ with $2^{-\infty}=0$. Suppose a standard program on $t$ with private fair bits has halting probability $a$ satisfying
$$
                         R\vdash Q/2\le a\le Q .
$$
This time allow equality at half. Enumerate the fraction $a_s$ halted by step $s$ as in [§31d.2](../paper/the-masters-tools.md#31d2-half-the-chance-of-staying-forever). Wait for
$$
                         a_s>2^{-q(s)-2}.
$$
If the payments end, the inequality eventually holds. When it holds, $q(s)\le k_0\le q(s)+1$. Two further payments would contradict the mass already counted.

We now have a clock that works, namely $q(s)+1$. **Give that clock to the parity predictor.** Its answer singles out $k_0$. To give a deadline at $j$, race payment $j+1$ against a prediction obtained this way with $k_0\le j$. If all clocks fail, every payment arrives. If $j$ works, the prediction wins.

Thus the weak half bound together with the upward test is equivalent to the downward test. For the converse, the full deadline supplies the upward test and even $a=Q$ by §31d.2. The argument already works with $a>Q/4$ when $Q>0$.

**Can we dispense with either part?** Use the [late proof test](three-attacks.md#a-proof-that-comes-after-the-given-computations) of the [sharpness example](half-the-risk.md#why-strictly-more-than-half). Assume $T$ consistent. Pay once for certain. On finding a witness to $L(0,p)$ pay a fixed number of additional dollars, one per advance. Check $p$ in order, at most one candidate per round. These are artificial nested searches. Neither has a provable conditional deadline for the second payment. In a model of $R$ supplied by the construction, a witness exists but every such witness exceeds every $T$-provably total bound on $t$.

* Pay **one more**. The total is one or two. Halting on two tails meets the weak half bound in both cases. An upward program would give the missing deadline.
* Pay **two more**. The total is one or three. Always predict odd. The upward program exists, but a constant $a=1/8$ gives only $Q/4$ in the first case. Any program attaining strictly more than a quarter in both cases while staying below or at $Q$ would give the missing deadline.

## How little bias will do?

Put the graduations $d$ places apart for a fixed standard $d\ge2$. Choose a setting $r$ from $0,\ldots,d-1$. Use it for **both** counts. The first setting rounds down and the last rounds up.
$$
 C_r(x)=d\left\lfloor\frac{x+r}{d}\right\rfloor,\qquad
 C_r(x+1)-C_r(x)=d\,[x+r\equiv d-1\pmod d].
$$
At a fixed $x$ exactly one setting flashes. A uniform setting gives mean difference one and flash probability $1/d$, whatever the SAT search does. Every individual count is also right in the mean. Write $x=ad+b$ with $0\le b<d$. Exactly $b$ settings round it to $(a+1)d$ and the rest to $ad$.

There are two contracts the proprietor might offer. Under the first, halt with the same probability as a final flash. Pick a uniform setting and halt on setting zero. Under the second, **halt on the actual winning settings**. Now he can hand us setting zero, and we owe him the downward test. This is the distinction in [the riddle](../paper/the-masters-tools.md#31c1-a-gambler-at-the-end-of-the-universe) between quoting the odds and identifying the winning ticket.

Keep the first contract. With probability $\epsilon$ force a chosen setting $r$ instead of drawing uniformly. Take $\epsilon$ to be any positive dyadic fraction at most one. The probability that the final reading flashes becomes
$$
     p_r(t,j)=\frac{1-\epsilon}{d}+\epsilon\,[x_j+r\equiv d-1\pmod d].
$$
Ask for a program on $(t,j)$ whose halting probability $R$ proves is $p_r(t,j)$. As before, it has private fair bits. This is equivalent to recognizing the final flash at the chosen setting. Given a recognizer, on the uniform branch just halt with probability $1/d$. On the forced branch run the recognizer. Conversely count terminated strings until their fraction exceeds $(1-\epsilon)/d$.

Even an absolute error strictly below $\epsilon/2$ suffices if we use the midpoint as threshold. At equality the constant midpoint works for every room. We can make the departure from perfectly uniform settings as small as we like. The precision we ask of the answer has to follow it.

**Every setting except up gives the full deadline.** For $r<d-1$ the first positive number of people that flashes is $d-1-r$. Look for a halt on room $i+d-2-r$ together with $q(s)\ge i$. A flash requires $k_0\le i$, so these two observations give $k_0=i$. At the least working clock they occur. Conversely the deadlines decide every final reading.

**Up gives the residue of $k_0$ modulo $d$ on the promise $W(j)$.** Race rooms $j$ through $j+d-1$. If $j$ works, precisely one room $h$ flashes, giving $k_0\equiv h+1\pmod d$. Otherwise $j$ flashes. The converse uses the predicted residue and the same second exit as for two.

Consequently, with the upward test available, the exact threshold for the second program in [the odds question](half-the-risk.md#how-many-clocks-can-an-extension-lose) becomes
$$
               a\le Q,\qquad Q>0\ \Longrightarrow\ a>2^{-d}Q.
$$
Indeed $a_s>2^{-q(s)-d}$ leaves $d$ consecutive candidates, from $q(s)$ through $q(s)+d-1$. Ask for the residue using the top candidate. For sharpness among nested tests pay one dollar and, on the late proof, $d$ more. The residue is always one and $a=2^{-1-d}$ attains the weak bound. The second payment still has no deadline.

This gives a way to split the open problem for the unchanged SAT search. Can we obtain the weak half bound? Given a working clock, can we predict even the parity of the first one? The artificial houses show why these are separate questions for nested searches. We have neither program for SAT.

## Turn the dial while they get up

There is a trap in calibrating the apparatus. Go back to four settings. This time take a reading after **each** departure, while there are still departures. The right difference is one every time.

| People left $x$ | $7$ | $6$ | $5$ | $4$ | Mean difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hold the setting at $0$ | $4$ | $0$ | $0$ | $0$ | $1$ |
| Use $0,1,2,3$ | $4$ | $4$ | $4$ | $4$ | $4$ |
| Use $1,2,3,0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Both moving dials visit every setting once. Each is perfectly calibrated on every stationary count. With the people moving, the first dial always catches the proprietor crossing a graduation. The second never does.

Holding any one setting fixed works over $d$ successive departures. The subtractions telescope since the count after one departure is the count before the next, and $C_r(x+d)=C_r(x)+d$.

Suppose we insist on using every setting once, in an order fixed before learning the initial count. Write $x_i=b-i$ and $r_i$ for the setting at observation $i=0,\ldots,d-1$. The average is right for **every** starting count $b\ge d-1$ exactly when
$$
                         r_i-i\pmod d
$$
also runs through all the residues. This is a transversal of the cyclic Latin square with entry $r-i$ in row $i$, column $r$. See [Ian Wanless, *Transversals in Latin Squares*, Theorem 13](https://arxiv.org/pdf/0903.5142#page=14).

For odd $d$, take $r_i=-i\pmod d$. For even $d$ it cannot be done. The differences sum to zero modulo $d$ because the settings are a permutation. A complete list of residues sums to $d/2$ modulo $d$.

**An even dial takes exactly two sweeps** if each setting must occur equally often. On the first use $-i$, on the second $1-i$, reducing modulo $d$. The differences visit each even residue twice on the first sweep and each odd residue twice on the second. There are precisely two flashes in $2d$ observations, however the dial started.

Taking both counts on the same wrong payment was enough for exact subtraction. Keeping one graduation over a whole sweep is enough for exact averaging. Changing the graduation in step with the people lets us hide the proprietor, or count him $d$ times.

<details>
<summary>Finite checks in SageMath</summary>

Run with `sage -python`. The numbers of successful orders for $d=2,\ldots,9$ are $0,3,0,15,0,133,0,2025$. The checks on the rooms treat $k$ as given. They check the arithmetic used by the races. They cannot tell us when a machine halts.

~~~python
from itertools import permutations
from sage.all import RealField

F = RealField(53)
for n, raw, repaired in [(54, 0, 1), (53, 2, 1 + F(2)**-52)]:
    z = F(2)**-n
    u = z.exp()
    assert (u - 1)/z == raw
    assert (1 if u == 1 else (u - 1)/u.log()) == repaired

def flash(x, r, d):
    return (x + 1 + r)//d > (x + r)//d

for d in range(2, 10):
    count = sum(len({(r-i) % d for i, r in enumerate(order)}) == d
                for order in permutations(range(d)))
    print(d, count)

for d in range(2, 33):
    sweep = [(b-i) % d for b in (0, 1) for i in range(d)]
    for start in range(2*d, 3*d):
        assert sum(flash(start-i, r, d) for i, r in enumerate(sweep)) == 2
    for k in range(65):
        for i in range(65):
            for r in range(d-1):
                j = i + d-2-r
                assert (flash(max(0, j+1-k), r, d) and k >= i) == (k == i)
            hits = [h for h in range(i, i+d) if flash(max(0, h+1-k), d-1, d)]
            if k > i:
                assert i in hits
            else:
                assert len(hits) == 1 and (hits[0]+1) % d == k % d
~~~

</details>
