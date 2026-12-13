# How many dollars after a long wait?

A gambler who can predict the parity of the final payment count need never decide that a wait is terminal. He can stop during a wait, announce the parity of the number of dollars **already in his pocket**, and let the house make an even number of further payments. There is a single rule for doing this whenever any predictor works. All we have to choose is how far down a list of proofs he reads.

Keep the proof enumeration of [§7](../paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language) and the fixed Levin search of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape). Assume $T=\mathrm{ZFC}$ consistent. Put $R=T+E_+$ and write $t$ for the first positive stage. Pay one dollar per confirmed miss as in [§31d.2](../paper/the-masters-tools.md#31d2-half-the-chance-of-staying-forever). At clock $i$ inspect CNF strings in order of bit length, breaking ties lexicographically. Verify the answer and check satisfiability exhaustively. Advance at the first satisfiable miss. The clock on a string of length $n$ is $(n+2)^i$. Giving an answer here ends the prediction. The house goes on counting.

Write $W(j)$ when clock $j$ works. When there is a working clock, write $k_0$ for the least working exponent. There are $k_0$ payments. For $i<k_0$ write $r(i)$ for the first missed length at clock $i$ and put $r(-1)=0$. Lengths can tie. The wait after $i$ payments ends at $r(i)$, with $k_0-i$ payments still due at the start of the wait, counting the one that ends it.

## Which waits have to be short?

The [upward rounding question](which-way.md#one-extra-chair) asks for a standard program $f$ provably total in $T$ with
$$
 R\vdash\forall j\quad W(j)\ \longrightarrow\ f(t,j)=k_0\bmod 2.
$$
It is given a proposed upper bound $j$, with no certificate of $W(j)$. Its answer is unrestricted when $j$ fails.

**Proposition.** Such a predictor exists exactly when some standard unary program $g$ provably total in $T$ satisfies
$$
 R\vdash\quad i<k_0,\quad k_0-i\text{ odd}\quad\Longrightarrow\quad
 r(i)\le g\bigl(\max\{t,k_0,r(i-1)\}\bigr).                         \tag{1}
$$
Throughout, a formula mentioning $k_0$ in a proof is universally quantified with the premise that $k_0$ is the least working exponent.

**From a prediction to a bound.** On input $a$ check for a first positive sign by stage $a$. Return zero if absent. For every $i<j\le a$ make two tests.

* Has clock $i$ been reached? For $i=0$ take yes. Otherwise require a miss at $i-1$ through length $a$.
* Does $f(t,j)$ differ from $i\bmod 2$?

On two yeses, search for a miss at $i$. This search must finish **even if the proposed upper bound is false**. If $j$ fails, so does $i$. If $j$ works then $i\le k_0$, and the parity answer excludes equality. These cases give totality in $T$ since the trace supplies $E_+$. Take the largest first missed length found, with default zero. For the input in (1), the choice $j=k_0$ passes both tests.

**From a bound to a prediction.** Replace $g$ by the running maximum. Check the trace first, returning zero on invalid input. Having seen $i$ payments, return $j\bmod 2$ if $i=j$. Otherwise try clock $i$ through length
$$
                  g\bigl(\max\{t,j,r(i-1)\}\bigr).
$$
On a miss take the dollar and repeat. On silence return $i\bmod 2$. This always terminates. If $j$ works, $i\le k_0\le j$ and an odd number of remaining payments would have forced the next one by this length.

For example, with seven payments the only bounds required in (1) are at clocks $0,2,4,6$. The next payment may take as long as it likes at clock $3$. Stopping there gives the right answer with four dollars still to come. The procedure never needs to know that there will be seven.

## A finite score

For integers $a,b$ form $Y(a,b)$ as follows. Take the greatest $h$ with $1\le h\le b$ satisfying both tests below, or zero if there is none.

1. $a<b$.
2. For every proof code through $h$ proving in $T$ the totality of a unary program, run the program on every input through $a$. Each run must halt within $b$ steps with output strictly below $b$.

Fix the proof coding, the syntactic form of totality and the machine step throughout. This is a primitive recursive calculation, using only bounded simulation even on a spurious proof. The score increases weakly in $b$ and decreases weakly in $a$. For every **fixed standard** $h\ge1$, $T$ proves that the search for the first $b$ with $Y(a,b)\ge h$ terminates for every $a$. Use the finitely many actual totality proofs through $h$. We make no uniform reflection assumption for arbitrary $h$.

Give wait $i$ the score
$$
                   Y_i=Y\bigl(\max\{t,k_0,r(i-1)\},r(i)\bigr).
$$
Then (1) is equivalent to a single standard $h\ge1$ with
$$
               R\vdash\quad i<k_0,\quad k_0-i\text{ odd}
                          \ \longrightarrow\ Y_i<h.                \tag{2}
$$
Indeed take $h$ at least the code of the totality proof for $g$. A score that high would give $g(a)<r(i)$ at the very input in (1). Conversely use the first $b$ reaching $h$ as the bound in (1).

Thus the predictor can use just $h$. At $i=0$ and after each payment use $j$ in place of $k_0$ in the score and increase the length $b$ from zero. **At the first score of $h$ or more, he may announce $i\bmod 2$ before trying even the first formula of length $b$.** If the first miss came earlier he has already restarted at the next clock. If it comes at $b$ or later, the score with the true $k_0\le j$ at that first miss is at least $h$. By (2) the number still to come is even. As before, stop immediately at $i=j$. This is a stopping test for the observer. The underlying search and its instruction count are unchanged.

## What fits between the two misses?

Fix **one countable** $N\models R$ with least working exponent $k_0$. Consider the countable models $P\models R$ whose arithmetic is an initial segment of the arithmetic of $N$ containing the integer $k_0$. We identify the integers under the embedding. A miss found in $P$ persists in $N$, so $k_0$ works in $P$ too.

For every $i<k_0$ in $N$ we have
$$
          \boxed{\quad \exists P\ \bigl(k_0^P=i\bigr)
               \quad\Longleftrightarrow\quad
                     Y_i>n\ \text{ for every standard }n .\quad}   \tag{3}
$$
The score is calculated in $N$. The model on the left is allowed to depend on $i$. All the resulting initial segments lie in the arithmetic of the original $N$ and are automatically nested in the order of the indicated clocks. If $i<i'$ the segment with least clock $i'$ contains $r(i)$ and the one with least clock $i$ omits it.

Here is the ingredient in (3). [Kowalczyk, Theorems I.2–I.3 and II.1](https://sage.cnpereading.com/storage/sage/journal/article/FUN/1982/FUN_1982_5_2.r2025-03-07/unzip/10.3233_FI-1982-5207.pdf#page=5) uses a Kirby–Paris indicator for initial segments satisfying PA. We need the arithmetic of a model of **ZFC**. We give the argument because PA alone would give us no reason to apply the promised proof in $R$.

**Lemma.** For $a,b$ in this $N$, the following are equivalent.

1. $Y(a,b)$ exceeds every standard integer.
2. $g(a)<b$ for every standard program $g$ with a totality proof in $T$.
3. The arithmetic of some countable model of $T$ embeds as an initial segment of $N$ containing $a$ and lying wholly below $b$.

The first condition implies the second by taking a fixed proof code. For the reverse, at a fixed standard $h$ take the maximum of the running times and outputs on all inputs through $a$ for the finitely many proved programs through $h$, also including $a,h$ in the maximum. This is itself a $T$-provably total function of $a$. The third condition implies the second because a completed computation persists in the larger arithmetic.

**From 2 to 3.** Give $T$ a new constant $c\in\omega$. For each standard bounded formula of arithmetic $\delta(x,z)$ add the axiom
$$
 \neg\exists z\,\delta(c,z)
       \qquad\text{if}\qquad N\models\neg\exists z<b\,\delta(a,z).
$$
If finitely many additions were inconsistent with $T$, then $T$ would prove
$$
                  \forall x\,\exists z\,\bigvee_{\nu=1}^{l}\delta_\nu(x,z).
$$
Searching for the least such $z$ gives a provably total program whose output at $a$ must be below $b$, contrary to the choice of every disjunct. Here $c$ is a free choice of integer in the new theory. Using an internal numeral for $a$ in its place would spoil this argument.

We need a countable model $P$ of this theory with the same standard system as $N$, meaning the same subsets of the standard integers coded by binary digits. Here are the details.

* The theory is coded on standard indices in $N$. The axioms of $T$ are recursive and the test for the additions uses satisfaction in the set structure $\omega^N$ as computed by $N$. Include also a fresh integer greater than each standard numeral, one axiom at a time. Finite consistency is preserved.
* Any externally consistent theory so coded has a complete consistent extension coded on standard indices in $N$. For each standard $n$ we can decide the first $n$ sentences so as to avoid proofs of contradiction of code at most $n$ from the theory and the decisions. This finite check agrees with the external one on standard codes. By overspill take such a list for nonstandard $n$. Its standard decisions are complete and no standard finite refutation is possible.
* Enumerate externally the sets of standard integers coded in $N$. At each stage add a fresh integer prescribing the standard bits of the next set, and fresh Henkin witnesses for the preceding language. Every finite bit prescription is possible. The expanded theory is still coded in $N$. Take a coded complete extension as above and repeat. In the term model of the union every integer is named at a finite stage. Its standard digits are coded in $N$ by the complete decisions at that stage. The prescribed integers give the reverse inclusion.

Now use [Bahrami and Enayat, Theorem 3.3](https://arxiv.org/pdf/1703.02588#page=13) with the standard cut, the two distinguished integers $c,a$ and upper bound $b$. Both arithmetics are countable nonstandard models of PA. The standard cut is closed under exponentiation. For each bounded $\delta$, if $P\models\exists z\,\delta(c,z)$ then $N\models\exists z<b\,\delta(a,z)$ by the added axioms. Standard parameters can be written into the test as numerals. The theorem embeds the arithmetic of $P$ below $b$ sending $c$ to $a$. This proves the lemma.

**Proof of (3).** Put $a=\max\{t,k_0,r(i-1)\}$ and $b=r(i)$. An initial segment as on the left contains the first positive stage and the previous first miss when $i>0$. It must omit $b$, since the finite calculation there would defeat $i$. Apply the lemma. Conversely the segment supplied by the lemma contains $t,k_0$ and the preceding miss when required. The first-sign check at $t$ gives $R$ in the smaller model. Clock $i$ works throughout it since every length is below $b$. All checks here are finite computations preserved between the two arithmetics. We have embedded no set universes.

## The obstruction to prediction

Failure of (2) gives, by compactness and downward Löwenheim–Skolem, a single countable $N\models R$ and the same $i,k_0$ with $k_0-i$ odd and $Y_i$ above all standard integers. Apply (3). Conversely any such pair defeats every predictor. On input $(t,k_0)$ it must give the same answer in the two models, since the smaller model finishes the computation. The correct answers are opposite.

Thus **parity is predictable exactly when every arithmetic end-extension between countable models of $R$ that retains at least one old working clock loses an even number of them.** If one survives, the new least exponent is itself old by initiality. If none survives, the prediction has lost its promise.

Under the [weak half bound](which-way.md#what-was-missing-at-half), at most one old working clock can be lost. In that case only the last wait $i=k_0-1$ can have nonstandard score. The open SAT step in (2) is to bound the scores with odd remainder by one standard number, or obtain a model with such a score above all standard numbers. The proof used nesting and finite checks. It leaves both this step and the weak half bound open for the unchanged search.

<details>
<summary>Finite check of the stopping rule</summary>

Substitute four increasing functions for the first length at which the score reaches the threshold. Use a dummy initial parameter of two. Let the observer stop just before trying the threshold length. On every wrong prediction the wait that stopped him must have reached the threshold even with the true upper bound. The check includes coincident first misses and equality at the threshold. It tests the stopping arithmetic alone.

~~~python
from itertools import combinations_with_replacement

def predict(j, b, first_miss_before):
    i = previous = 0
    while i < j:
        answer = first_miss_before(i, b(max(2, j, previous)))
        if answer is None:
            break
        previous = answer
        i += 1
    return i

count = 0
for k in range(9):
    for r in combinations_with_replacement((0, 1, 2, 5, 8, 11, 23, 37), k):
        def first_miss_before(i, n):
            return r[i] if i < len(r) and r[i] < n else None
        prior = (0,) + r
        for b in (lambda a: a+1, lambda a: a+3, lambda a: 2*a+1, lambda a: (a+1)**2):
            for j in range(k, 11):
                i = predict(j, b, first_miss_before)
                if i % 2 != k % 2:
                    assert i < k and r[i] >= b(max(2, k, prior[i]))
                count += 1
assert count == 200200
~~~

</details>
