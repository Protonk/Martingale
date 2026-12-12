# Fixed orders for the exchange test

**Proposition.** Put $T=14h$ and $n=(42h)^2=9T^2$. For $h\ge 10^6$, a deterministic algorithm given $n$ constructs a list of $O(n)$ priority orders in time polynomial in $n$. Take the whole label set in every trial of (56). On every labelling of the graph of §48, each pentagon vertex is marked in more than $0.35$ of the trials and each clique vertex in fewer than $0.012$. Discarding vertices marked in at least a quarter of the trials leaves the clique and the isolates. [The question in §50](../../../paper/the-masters-tools.md#50-recovering-the-clique-from-the-exchanges)

The graph is a join of $h$ parts, padded with isolates. Each part is a $K_{42}$ disjoint from a join of twenty pentagons. Each pentagon vertex stands for a class of $T$ independent twins. A trial visits the labels in its prescribed order and deletes a label whenever the remaining set still passes the threshold $\tau=42h-7/8$. It marks the terminal set $J$, and also any $x\notin J$ for which $J-u+x$ passes for at least one $u\in J$.

Fable proposed taking the whole graph in every trial and visiting three buckets in order. The following example concerns the sufficient conditions in that proposal. Fable's earlier adaptive algorithm uses sole replacements.

## A bucket assignment

In every part put the clique and two whole pentagons in Early. Put one whole class from each of ten other pentagons in Mid. Put all remaining labels in Late. Within Early visit all pentagon labels in all parts before visiting any clique label. Exactly two pentagons per part have a class wholly in Early. Exactly $12h$ pentagons have a class wholly contained in the union of Early and Mid.

The two early pentagons per part can be deleted because the whole clique is present. Each pentagon side is then worth $18\sqrt5<41$. Deleting one clique label would take the total from $42h$ to $42h-1$, so every such deletion is refused. All remaining pentagon labels are deleted. The terminal set is the clique, and a single pentagon label cannot repair any deletion from it. Eight pentagons per part lie wholly in Late. All eight go unmarked.

## The score before Late

Let $D\subseteq H\subseteq[n]$. The buckets, in order, are $[n]\setminus H$, $H\setminus D$, and $D$. Ties can be settled in increasing label order. Call a part good if its clique misses $H$ and all its one hundred pentagon classes meet $H$. Throughout Early its pentagon side is worth $20\sqrt5>42$, so every clique vertex in a good part is deleted at zero cost.

Let $B$ be the number of other parts, $F$ the number of pentagons whose five classes all meet $D$, and $\delta=\sqrt5-2$. Suppose $B\le h/40$ and $F\le8h$. At the start of Late the excess of the score over $\tau$ is at most $\delta$.

Indeed, suppose the excess were greater. It was at least as large at every earlier deletion. If a pentagon is still full, every one of its five classes must meet $D$. Otherwise a representative of a class missing $D$ was visited and retained while the pentagon was full. Its deletion cost at most $\delta$, since the remaining four classes still contain an edge. Any partial pentagon is worth at most two. The pentagon sides together are therefore worth at most $40h+\delta F$. In a good part the clique is gone. In any other part the maximum of its clique and pentagon scores is at most $40+\delta F_i+2$, where $F_i$ counts the pentagons of that part covered by $D$. Consequently the score is at most
$$
  40h+\delta F+2B\ \le\ (40+8\delta+1/20)h<42h-7/8
$$
for $h\ge15$. This contradicts positivity. Padding isolates have no effect at this threshold.

In a good part, a pentagon whose five classes meet $D$ is full at the start of Late. The first loss of a class would cost $\delta$, so it is refused by the strict threshold. All five representatives survive and (56) marks their whole classes. For the clique estimate, fix two different pentagons in the part. If each meets $D$ in even one vertex, each retains some vertex through the end of Late. Deleting its last one would cost one. Thus after any one deletion from $J$ a pentagon vertex remains in that part. Inserting one of its clique vertices leaves its local score unchanged, so (56) marks none of that clique.

## Generating the two subsets

Set $\varepsilon=10^{-8}$, $K=10^{12}$. Choose the first prime $q\ge KT$, so $q\le2KT$ by Bertrand's postulate. Embed the $n$ labels as distinct points of $\mathbb F_q^2$ in lexicographic order. Index the $q^2$ nonvertical lines $y=ax+b$ by $(a,b)$. For any set $S$ of $s\le10T$ labels, a uniform line meets it with probability $\alpha$ satisfying
$$
  \frac{s}{q}-\frac{\binom{s}{2}}{q^2}\le\alpha\le\frac{s}{q}.
$$
Each point lies on $q$ lines and each pair on at most one. Write $x=s/q$ and $r_c=\lfloor cq/T\rfloor$. Both $1-\alpha$ and $e^{-x}$ lie in $[1-x,1-x+x^2/2]$. For $c=17/10,16$ this gives
$$
  \big|(1-\alpha)^{r_c}-e^{-cs/T}\big|
   \le r_c x^2/2+x\le(50c+10)/K<\varepsilon/2.
$$

Use the Margulis–Gabber–Galil graph on line indices $(\mathbb Z/q)^2$. Its normalized second eigenvalue is at most $5\sqrt2/8$. Make the walk lazy by adding eight loops per vertex, so its nonconstant eigenvalues have absolute value at most $\rho=(1+5\sqrt2/8)/2<1$. Take $d=1024$, for which $\rho^d\le\varepsilon/(64K)$. Enumerate every start and every sequence of labelled edges, observing the starting line and then one line every $d$ steps, until $r_{16}$ lines have been observed. Count repeated trials with their multiplicities. Let $D$ be the union of the first $r_{17/10}$ observed lines, restricted to labels, and $H$ the union of all $r_{16}$. [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65)

Under uniform enumeration, let $P$ be the $d$-step transition matrix, $U$ uniform averaging, and $Q$ the diagonal projection onto the lines missing $S$. The probability that all $r$ observed lines miss $S$ is the matrix coefficient of $Q(PQ)^{r-1}$ at the unit constant vector. Replacing the copies of $P$ by $U$ one at a time changes it by at most $(r-1)\lVert P-U\rVert$, since all remaining factors are contractions. With $U$ in every position the coefficient is $(1-\alpha)^r$. Since $r_{16}\le32K$, each of the two avoidance probabilities differs from $e^{-cs/T}$ by at most $\varepsilon$. Also each observed line is uniform, so any fixed label belongs to $H$ with probability at most $r_{16}/q\le16/T$.

There are $q^2\,16^{d(r_{16}-1)}=O(n)$ trials. The walk length is bounded independently of $n$. Trial division finds $q$ in polynomial time in $n$. Each trial can be printed in label order within the three buckets by testing incidence of each label against the indicated lines. The constant in the list length is very large.

## Frequencies

All probabilities below are fractions of this one fixed list, for an arbitrary labelling. Write $p=(1-e^{-1.7})^5$. Inclusion–exclusion on the five classes gives an error at most $31\varepsilon$ from $p$ for the probability a pentagon is covered by $D$. For two different pentagons the corresponding probability differs from $p^2$ by at most $1023\varepsilon$, using their ten disjoint classes. Thus
$$
 \mathbb EF\le 20h(p+31\varepsilon),\qquad
 \operatorname{Var}F\le 5h+400h^2(1023+62)\varepsilon.
$$
The first variance term bounds the individual Bernoulli variances. The $62\varepsilon$ bounds the difference between the product of two individual means and $p^2$.

Put $g=48/h+100(e^{-16}+\varepsilon)$. The union bound over 42 clique labels and 100 classes bounds the probability that any specified part is bad by $g$. Markov's inequality gives $\Pr(B>h/40)\le40g$. Chebyshev's inequality and the preceding variance bound give
$$
 \Pr(F>8h)\le f=
 \frac{5/h+400(1023+62)\varepsilon}
      {(8-20(p+31\varepsilon))^2}.
$$
For $h\ge 10^6$, $g<0.000061$ and $f<0.00873$. A specified pentagon vertex is marked with probability at least $p-31\varepsilon-41g-f>0.35$. A specified clique vertex is marked with probability at most $41g+f+2(e^{-8.5}+\varepsilon)<0.012$, since each of its two prescribed pentagons has $5T$ labels. Isolates are deleted and cannot repair a deletion from $J$.

Fable's shorter existence bound follows from the same estimates. For this purpose assign each label independently to nested buckets with probabilities $1-e^{-1.7/T}$ for $D$ and $1-e^{-16/T}$ for $H$. The two avoidance probabilities for each $S$ are then exactly $e^{-c|S|/T}$. Over independent trials, Hoeffding's inequality and a union bound over the two tests for every set of at most $10T$ labels give a list of $O(T\log n)=O(h\log n)$ trials with all empirical errors below $\varepsilon$. Apply the avoidance estimate to the 42 clique labels together. This adds at most $\varepsilon$ to $g$, preserving both marking bounds. The construction by lines gives the uniform $O(n)$ list.
