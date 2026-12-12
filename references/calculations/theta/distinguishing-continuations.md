# Distinguishing continuations

Fix the observable and the permitted continuations. Two histories are equivalent if every continuation gives the same observation from both. For a deterministic machine a proposed summary is sufficient if the present observation, the legal moves and the summary after each move are functions of the summary and the move. Induction then covers every finite continuation. To show that the summary retains precisely the necessary distinctions, exhibit a continuation separating each pair of distinct summary values. This is the right-congruence argument in Myhill–Nerode minimization. [Notes on state minimization, pp. 2–3](https://cs.stanford.edu/people/trevisan/cs154-12/notemindfa.pdf#page=3)

## A named prime

Fix a prime $p$ and a cofactor $k$ coprime to it. Let $Q_p(m)$ be the coefficient of $m^{-s}$ in the formal Dirichlet series $\log(1+p^{-s}\zeta(s))$. At $m=p^2k$ only the linear and quadratic terms contribute. The first counts one cofactor, the second counts ordered pairs with product $k$. Thus $Q_p(p^2k)=1-d(k)/2$, where $d$ counts divisors. For $p=2$, the cofactors $3$ and $5$ both give zero. Multiply each by $3$. The resulting values are $Q_2(36)=-1/2$ and $Q_2(60)=-1$.

Let $A$ be the primes other than $p$ that a future multiplication may use. The exact equivalence class of $k$ for these observations is determined by
$$
                   \bigl(d(k),(v_q(k))_{q\in A}\bigr).
$$
Indeed, if $a$ has its prime factors in $A$, then
$$
  d(ka)=d(k)\prod_{q\mid a}
              \frac{v_q(k)+v_q(a)+1}{v_q(k)+1}.
$$
Conversely, the present observation gives $d(k)$. Multiplying once by $q$ gives the ratio $d(kq)/d(k)=1+1/(v_q(k)+1)$, which determines $v_q(k)$. If every prime other than $p$ may be named, these observations distinguish every pair of cofactors.

For distinct primes $q_i\ne p$, write $k_X=\prod_{i\in X}q_i$. Then
$$
       d(k_X k_S)=2^{|X|+|S|}(3/4)^{|X\cap S|}.
$$
The equality $d(k_X k_S)=d(k_X)d(k_S)$ observes exactly whether $X$ and $S$ are disjoint. The same Boolean function occurs in one exchange trial.

## A named part

> *The Answer*
>
> “Forty-two,” said Deep Thought, with infinite majesty and calm.
>
> — Douglas Adams, *The Hitchhiker’s Guide to the Galaxy*, Chapter 27.

Use the graph of §48 with $h=m+1\ge2$ parts and take all vertices in one trial. The score is the sum of the part scores. Within a part, take the larger of its clique count and the sum of its twenty pentagon scores. A pentagon contributes $\sqrt5$ with all five classes present, two with a proper support containing an edge, one with a nonempty independent support, and zero otherwise. Greedy deletion preserves the strict inequality $\mathrm{score}>\tau=42h-7/8$. At the end, (56) marks the survivors and all their successful one-vertex replacements. [The graph and exchange rule, §§48–50](../../../paper/the-masters-tools.md#48-how-many-deletions-give-the-same-answer)

**Proposition.** On one labelled graph with fixed Early, Mid and Late buckets there are prefixes indexed by $X\subseteq[m]$ and continuation rules indexed by $S\subseteq[m]$. The final exchange test marks every vertex of the designated $K_{42}$ exactly when $X\cap S=\varnothing$. Otherwise it marks none of them.

Number the designated part $0$ and the others $1,\ldots,m$. Put all clique vertices in Early. In part zero put three classes of each of three pentagons in Early, leaving two nonadjacent classes of each in Late. In each of the other $m$ parts put two entire pentagons in Early. Of the pentagons untouched by Early, choose nine in part zero and ten in each other part. Put one class of each chosen pentagon in Mid and all remaining unassigned labels in Late. Put the padding isolates first in Early. Every part has exactly twelve pentagons with a class wholly before Late.

The prefix visits the Early pentagon labels of part zero. In each other part $i$ it empties the first Early pentagon and visits three classes of the second. Number the latter's classes cyclically from zero. Leave $\{0,1\}$ live if $i\in X$, and $\{0,2\}$ otherwise. All these deletions succeed since the entire clique is still present. Every prefix has the same length, the same sequence of answers and the same number of live classes in every pentagon.

For each $i\in[m]\setminus S$, the continuation first visits class zero of the second Early pentagon of part $i$. These deletions also succeed. Next visit the entire designated clique consecutively. Finish the unvisited labels in bucket order, using fixed priorities within each bucket and putting all other parts ahead of part zero in Late. This rule uses the same named classes and target for every $X$.

At the first target clique vertex the pentagon side of part zero is $V=17\sqrt5+3$, strictly between $41$ and $41+1/8$. Every other part is worth $42$ except those in $X\cap S$. In each of those the surviving pair is adjacent, so the part is worth $18\sqrt5+2=42+\alpha$, where $\alpha=18\sqrt5-40>1/8$. The score after the proposed deletion is
$$
                  42(h-1)+V+\alpha\,|X\cap S|.
$$
If the intersection is empty, all 42 target deletions are refused. If it is nonempty, the first succeeds and the remaining 41 cost zero since $V>41$. At the end of the prefix itself the total score was $42h+\alpha|X|$. Thus even that exact score agrees for histories of equal cardinality.

It remains to check the exchanges when the target clique is gone. Just before the Late labels of part zero are visited, at least one earlier deletion has been refused. Otherwise only vertices of part zero would remain, worth at most $20\sqrt5<\tau$. A single deletion costs at most one, so from the first refusal onwards the excess over $\tau$ is at most one. At this point the Late labels of part zero alone have pentagon score $8\sqrt5+9\cdot2+3$. Only this part can lose further score and the total stays above $\tau$. In particular at least two of its pentagon vertices remain in the terminal set $J$. After any one deletion from $J$, inserting one target clique vertex leaves the part score unchanged. Each $J-u$ already fails the threshold by monotonicity of the deletion test. This proves the assertion for (56).

Taking $S=\{i\}$ reads membership of $i$ in $X$. A summary from which these final marks can be determined for every $S$ must take at least $2^m$ values on the displayed histories. The set $X$ itself suffices there. At a single fixed prefix score one already needs $\binom{m}{\lfloor m/2\rfloor}$ values on the middle layer. The $m$ singleton continuations separate all histories. Fewer binary observations cannot distinguish $2^m$ possibilities in the worst case.

Fix $i\ne j$. The histories $[m]\setminus\{i\}$ and $[m]\setminus\{j\}$ have equal prefix scores. Of the $2^m$ continuations in this family, exactly two separate them, $S=\{i\}$ and $S=\{j\}$. A uniform random continuation misses the distinction with probability $1-2^{1-m}$. If both $X$ and $S$ are sampled independently by fair bits, the mark occurs with probability $(3/4)^m$. These statements concern one trial resumed from its summary. Marking frequencies over a fixed list of many trials have a separate proof. [The fixed-order construction](fixed-order-schedule.md)

## The independent bucket calculation

Fable's revised value condition (a′) suffices. The classes meeting Mid or Late remain throughout Early. If their score exceeds 42, deleting any Early clique vertex costs zero. In the construction above, the designated part has only three affected pentagons and its protected value is $17\sqrt5+3<42$, so it falls outside (a′). Condition (b′) forces the excess at the start of Late to be at most $\delta=\sqrt5-2$ for $h\ge6$. Indeed, suppose it exceeded $\delta$. It was then greater than $\delta$ throughout the preceding visits. Each of the $12h$ counted pentagons has a class wholly before Late. If still full, it would have retained a representative of that class whose deletion cost at most $\delta$. Hence all $12h$ are partial. Their parts have already lost their cliques by (a′), and the other parts are each worth at most $20\sqrt5$. The total is at most $20h\sqrt5-12h\delta=(40+8\delta)h\le\tau+\delta$, a contradiction.

The expected loss from restricting the count to good parts grows with $h$. Under Fable's independent label probabilities let $T=14h$. Two specified pentagons in a part lie entirely in Early with probability $(1-6/T)^{10T}\to e^{-60}$. Both qualify for the unrestricted count. Their part fails (a′) since even its other eighteen full pentagons are worth less than 42. These two alone give an expected loss of at least $2h(1-6/T)^{10T}$. A small positive loss per part suffices to invalidate the claimed additive $O(1)$.

The original probabilities nevertheless suffice for the quarter threshold for large $h$. Let $Y_i$ count the pentagons with some class missing Late in part $i$, counting zero if the part fails (a′). A class lies wholly in Early with probability at most $e^{-6}$. The probability that twelve pentagons in a part are affected, or that any one pentagon loses three classes, is at most
$$
             r=\binom{20}{12}(5e^{-6})^{12}+200 e^{-18}<0.00000305.
$$
Outside these events the protected score is at least $9\sqrt5+22>42$. The chance a clique label lies outside Early is at most $18/h$ for the whole part. Putting $p=(1-e^{-1.7})^5$, the unrestricted mean tends to $20(1-p)$, so $\liminf\mathbb E Y_i\ge20(1-p-r)>12.70$. The $Y_i$ are independent between parts and bounded by twenty. Chebyshev's inequality gives $\Pr(\sum_iY_i<12h)=O(1/h)$.

In a good part under (b′), a pentagon with all five classes meeting Late keeps all five, since the first class loss costs $\delta$. Exchanges mark their twins. Two pentagons each meeting Late retain at least one vertex each, since the last vertex costs one. Their presence excludes the clique from the exchange marks. Thus a specified pentagon vertex has limiting lower marking probability at least $p-r>0.3646$, and a specified clique vertex has limiting upper probability at most $r+2e^{-8.5}<0.00042$. Here the latter union bound uses two fixed pentagons of $5T$ labels each. Both estimates allow every order within each bucket.

## Two tiling comparisons

For Fulmek's hexagon of side two, substituting into his formula for an even intrusion of depth one gives $6,8,6$ tilings at the three positions. The intact hexagon has twenty. Position enters the path determinant even when the same two triangles are removed up to translation. [Fulmek, Proposition 3 and Corollary 2](https://arxiv.org/pdf/2302.00959#page=20)

Winfree proves a condition under which every first wrong attachment has a one-site witness. Restore the correct tiles around that site. In his assembly model the attachment stays legal as long as its site is open, since bond strengths are nonnegative and mismatches contribute zero. A successful test at every single vacancy in every producible assembly therefore controls collective damage under his hypotheses. In the graph above, deleting the common class zero elsewhere can reverse the target decision. The permitted continuation determines which positions matter. [Winfree, Lemmas 1–2](https://www.cs.jhu.edu/~basu/Papers/self_healing_paper.pdf#page=10)
