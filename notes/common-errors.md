# Counting the errors two answers have in common

In [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock) a graph counts once if both programs give the wrong bit there. After a first positive sign, every failed exponent contributes exactly one such graph. Write $J$ for the common errors. We would like a way of proving $|J|>t$ from something we can learn about the programs separately.

Here are three places to start. Meyer supplies a count from two lists of displacements. Combinatorial Hodge theory gives the correction when the lists come from inconsistent comparisons. Ramanujan gives a test for whether two errors occurred at the same address. The applications to pairs of error sets below are deductions from the cited results.

## Two drawings, neither in the right order

Number the wires $0,\ldots,m-1$ from the top. Wire $i$ should finish at position $i$. Instead send it to $p_a(i)$, the least nonnegative residue of $ai$ modulo $m$, with $a$ prime to $m$. Have each pair cross at most once. An error on $i<j$ is a crossing. Do the same for $b$, also prime to $m$. Here $J$ consists of the pairs that cross in both drawings, wherever the two crossings happen.

![The pairs 2 and 4, 2 and 5, and 3 and 5 cross in both drawings.](common-crossings.svg)

The labels at both ends name the wires. Wire zero stays at the top and is omitted. Write $d_a(i)=p_a(i)-i$. Then

$$
 \boxed{\quad |J|=\frac{3}{2m}\sum_{i=0}^{m-1}d_a(i)d_b(i).\quad} \tag{1}
$$

| Wire | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $d_2$ | 1 | 2 | 3 | −3 | −2 | −1 |
| $d_3$ | 2 | 4 | −1 | 1 | −4 | −2 |
| Product | 2 | 8 | −3 | −3 | 8 | 2 |

The six products sum to 14. Multiplication by $3/14$ gives three common crossings. At modulus five the same multipliers give $2,-2,-2,2$. Each drawing has three crossings and they share none.

**The short route through number theory.** Let $I(a,m)$ count inversions of $p_a$. [Meyer's formula, quoted by Tsukerman, Theorem 2.2](https://www.impan.pl/shop/en/publication/transaction/download/product/83370#page=2), gives

$$
 I(a,m)=\frac{(m-1)(m-2)}4-3m\,s(a,m)
        =\frac{3}{2m}\sum_i d_a(i)^2.
$$

Indeed the Dedekind sum $s(a,m)$ is the sum over $1\le i<m$ of $(i/m-1/2)(p_a(i)/m-1/2)$. Subtract it from $s(1,m)$ and expand the square. Order the wires by their positions in the first drawing. The second now reads $p_{ba^{-1}}$ in this order. Its inversions are precisely the pairs on which the drawings disagree. So [the binary identity (36)](../paper/the-masters-tools.md#29-transport-of-a-graph-error) gives

$$
 2|J|=I(a,m)+I(b,m)-I(ba^{-1},m).
$$

In the last sum of squares change variables by $i\mapsto p_a(i)$. The displacements become $d_b(i)-d_a(i)$, giving (1).

## What each triangle contributes

There is a second proof which explains the three. Give every edge $ij$, $i<j$, of the complete graph on $m$ vertices two arbitrary error bits $x_{ij},y_{ij}$. They need not describe consistent rankings. For the first list form

$$
 d_x(i)=\sum_{j>i}x_{ij}-\sum_{j<i}x_{ji},\qquad
 c_x(i,j,k)=x_{ij}+x_{jk}-x_{ik}\quad(i<j<k).
$$

Do the same for $y$. Then

$$
 \boxed{\quad m|J|=\sum_i d_x(i)d_y(i)
                 +\sum_{i<j<k} c_x(i,j,k)c_y(i,j,k).\quad} \tag{2}
$$

An edge paired with itself occurs at both ends and on its $m-2$ triangles. Two different edges meeting at a vertex occur there and in their unique triangle with opposite signs. Disjoint edges never occur together. This is the edge Laplacian on a filled simplex, applied to two different lists. See [Jiang, Lim, Yao and Ye, Definition 7 and (22)](https://www.math.ucdavis.edu/~saito/data/tensor/jiang-lim-yao-ye-hodgerank.pdf#page=21).

**One omitted triangle can manufacture agreement.** On three vertices let the first list err only on $12$ and the second only on $13$. Their vertex totals have inner product $1$. The triangle contributes $1\cdot(-1)$. The correct count is zero. Even knowing all the vertex totals can leave the answer undecided. In edge order $12,23,13$, both $110$ and $001$ have totals $(1,0,-1)$. Giving both observers the first list yields two shared errors. Giving both the second yields one.

**If each list comes from a ranking**, $d_x(i)$ is the displacement of wire $i$. On a triple the six permutations give $c_x=1$ for reversal of the cyclic order and $0$ otherwise. Thus the second term in (2) counts triples reversed by both rankings. In particular the vertex inner product alone gives a lower bound after division by $m$.

**For the two multiplications**, translation of all three inputs by $h$ rotates the two output circles by $ah$ and $bh$. The family of triples reversed by both is preserved. Every vertex therefore belongs to the same number of these triples. At vertex zero that number is exactly $|J|$, since both maps fix zero. Counting a triple at each of its three vertices gives $m|J|/3$ triples. Substitute in (2) to get (1).

This last step used a symmetry of the *joint* reversals. For example, arbitrary rankings swapping just the first two wires in both drawings give one common crossing and squared displacement sum two. The factor $3/(2m)$ fails already at $m=4$.

## Ramanujan and the address of an error

For two sets $A,B$ of bad addresses in $\{0,\ldots,N-1\}$, put

$$
 c_q(h)=\sum_{\substack{1\le u\le q\\(u,q)=1}}\cos(2\pi uh/q),
 \qquad C_q=\sum_{a\in A,\ b\in B}c_q(a-b).
$$

In [*On certain trigonometrical sums and their applications in the theory of numbers* (1918), §2, (2.3)–(2.6)](https://ramanujan.sirinudi.org/Volumes/published/ram21.pdf#page=2), Ramanujan groups the $N$th roots of unity by their exact orders. Their sum at exponent $h$ is $N$ if $N$ divides $h$ and zero otherwise. Consequently

$$
 \sum_{q\mid N}c_q(h)=N[\,N\mid h\,],\qquad
 |A\cap B|=\frac1N\sum_{q\mid N}C_q. \tag{3}
$$

Take $N=6$ and $A=\{0,1\}$. The two choices of $B$ below have identical counts in every residue class modulo every proper divisor of six.

| $B$ | $C_1$ | $C_2$ | $C_3$ | $C_6$ | Common addresses |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\{0,1\}$ | 4 | 0 | 2 | 6 | 2 |
| $\{3,4\}$ | 4 | 0 | 2 | −6 | 0 |

Leave out order six and each row gives one. Both answers are wrong. What changes is which readings belong to one another.

**How small can the ambiguity be?** Suppose $N>1$ has $r$ distinct prime divisors. Two different sets with these identical proper-divisor counts must have at least $2^{r-1}$ elements apiece. This is sharp.

Write the signed difference of their indicators in Chinese remainder coordinates, one coordinate for each prime power $p^a$ exactly dividing $N$. Fixing a residue modulo $N/p$ frees just the top base-$p$ digit of that coordinate. Fix all lower digits. In each remaining box every coordinate line sums to zero. Any nonzero box has at least $2^r$ nonzero entries. Slice in one direction. At least two slices are nonzero and each inherits the other line sums, proving the claim by induction. Half the entries have each sign. Conversely, on a box with two choices per digit, put opposite signs on the two parities. All the line sums vanish. The counts modulo the $N/p$ determine those at every proper divisor.

This is the switching phenomenon in discrete tomography. Compare [Hajdu and Tijdeman, Theorem 1](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf#page=4), and the related minimum for sets meeting a line in zero or two points in [Potapov, §1, Propositions 2–3](https://old.math.nsc.ru/~potapov/SMJ13.pdf#page=2). The box argument here allows longer lines and unequal side lengths.

For the programs in §24a the disagreement mask is available too. If we already knew both total error counts on a finite batch, (36) would give its common count immediately. The six-address example varies the mask. It tests what the separate periodic records remember on their own.

## Where the literature takes the count

### When a count forces a witness

* **Folding a triangle.** Label the vertices of a triangulation by the three original corners, respecting the boundary faces. Move each vertex to its label. Little triangles may flatten, turn over or cover the whole original triangle many times. Counting the surviving copies with their orientation gives exactly one. Indeed every internal edge occurs twice with opposite orientations, leaving the boundary. [Kannai, *Using oriented volume to prove Sperner's lemma*, Lemma 1, (2)](https://link.springer.com/content/pdf/10.1007/s40505-013-0013-5.pdf#page=3). This is the example I would read first for an interior allowed to go wrong.
* **Drawing a graph badly.** In every general position polygonal drawing of $K_5$ in the plane, count the intersections between edges with no common endpoint. The count is odd. A particular pair can cross more than once. Keeping just one mark for each pair that ever crossed can destroy the parity argument. [Skopenkov, *Invariants of graph drawings in the plane*, Lemma 1.4.3](https://arxiv.org/pdf/1805.10237#page=11).
* **The ninth point.** Two plane cubics over an algebraically closed field meeting in nine distinct points impose a dependency. A third cubic through eight must pass through the ninth. The list of common zeros carries a constraint on every later test of the indicated degree. [Caviglia and De Stefani, introduction and Figure 1](https://www.math.purdue.edu/~gcavigli/Articles-PDF/%5B23%5D.pdf#page=1).
* **Real lines on a cubic surface.** The total can be 3, 7, 15 or 27. On every smooth real cubic surface the number of hyperbolic lines less the number of elliptic ones is three. The signed count forces at least three real lines. [Kass and Wickelgren, introduction, (1)–(2)](https://arxiv.org/pdf/1708.01175#page=1).
* **Two Boolean errors.** Suppose the error bits $e_0,e_1$ on $\mathbb F_2^n$ have polynomial degrees $d_0,d_1$. Apply [Warning's second theorem, Clark, Forrow and Schmitt, Theorem 1.2](https://community.middlebury.edu/~jschmitt/papers/Clark-Forrow-Schmitt_March_3_2015.pdf#page=2), to $1+e_0,1+e_1$, omitting zero equations. If $d_0+d_1<n$, a single common error forces at least $2^{n-d_0-d_1}$. This is a lower bound on *distinct inputs*.

### When the errors themselves are observations

* **Counting lattice points in two growing shapes.** Subtract area from each count, divide by the square root of the dilation and average the product over dilations. For smooth convex planar domains of positive boundary curvature, [Kimmel's Theorem 1.2](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1112/mtk.12126#page=6) gives a sum over matching frequencies with positive weights. For disks centered at the origin of radii $1$ and $r$ the match requires $\|u\|=r\|v\|$ for nonzero integer vectors. Taking $r=\sqrt2$ admits a match. Irrational $r^2$ excludes every match. The individual discrepancies need never be computed to decide between these cases.
* **Counting targets without names.** A sensor reports the number of targets it sees. The same target can be counted in many places. If every compact definable region of visibility has the same nonzero Euler characteristic $M$, integrating the readings against Euler characteristic and dividing by $M$ gives the number of targets. [Baryshnikov and Ghrist, Theorem 3.2](https://repository.upenn.edu/bitstreams/f8961244-b955-42d0-b0ea-7e4fc226ea54/download). This suggests asking what stays constant across all the padded copies of a miss.
* **Two classifiers.** The event in §24 is called *tandem loss*. [Masegosa, Lorenzen, Igel and Seldin, Lemmas 2 and 4](https://proceedings.neurips.cc/paper_files/paper/2020/file/386854131f58a556343e056f03626e00-Paper.pdf#page=3), identify the average joint loss of two independent draws of a classifier with a second moment. In the binary case the disagreement correction is precisely the averaged arithmetic of (36). Independence is in the draws. Both face the same example.
* **Two proofreaders.** If they detect $A,B$ misprints and detect $C>0$ in common, [Pólya, *Probabilities in Proofreading*, p. 42](https://www.cs.princeton.edu/courses/archive/fall07/cos323/papers/Polya76.pdf#page=2), estimates the number missed by both as $(A-C)(B-C)/C$. The overlap observed is joint success. The estimate of joint failure relies on independent detection with fixed probabilities. The two programs of §24 share a solver.
* **Several corrupted messages.** In interleaved Reed–Solomon decoding, the rows can carry different wrong symbols. Their syndromes can be used together to locate the corrupted columns. [Schmidt, Sidorenko and Bossert, pp. 4–5](https://arxiv.org/pdf/cs/0610074#page=4). A column counts when at least one entry is wrong. This distinction matters if we try to import the method.

### Two further routes from Ramanujan

* [Beck and Robins, Theorem 3.7](https://arxiv.org/pdf/math/0111329#page=10), use Dedekind–Rademacher sums to count lattice points in rational triangles. Related sums also enter the coefficients of the partition formula. [Pribitkin and Williams, discussion after Theorem 1](https://math.berkeley.edu/~btw/rademacher2.pdf#page=2). [Rademacher's original announcement, (2) and (4)](https://www.pnas.org/doi/pdf/10.1073/pnas.23.2.78#page=2), shows the change in the summands that turned the Hardy–Ramanujan approximation into an absolutely convergent exact count.
* [Berndt, Li and Zaharescu, *The final problem*, §1, (1.8) and (1.10)](https://www.math.ucdavis.edu/~junxian/paper/finalproblempaper.pdf), explain why proving Ramanujan's identities about the circle and divisor problems in his order of summation required further work after other orders had been handled. For a conditionally convergent sum even a list containing every contribution leaves a question about the receiver.

## What would help §24a

Equation (2) gives a finite sufficient condition. Label the edges of a complete graph on $m$ vertices by **distinct** inputs to the two fixed programs. Use their actual error bits for $x,y$. If their triangle products are nonnegative and the vertex inner product exceeds $mt$, the batch contains at least $t+1$ distinct common errors. Rankings suffice for the sign condition. A proof along this route needs both the sign condition and a lower bound on the vertex term. Individual diagonal failures supply neither.

Warning's theorem also diagnoses a difficulty. In a batch confined to marks at one exponent in §24a there can be at most one common error. On any injectively indexed Boolean cube in such a batch, a hit makes the product $e_0e_1$ the indicator of a single vertex. Its multilinear polynomial over $\mathbb F_2$ has degree $n$, since it is a product of one literal per coordinate. A low-degree argument that produces many hits must therefore reach more than one exponent.

The open step remains to force more than $t$ common errors **in the model** under $e_+(t)$, or produce a model with at most $t$. Infinitely many are required for the first line of (25).

**Finite checks.** With Sage's Python I checked (1) directly against the crossing sets of all 37,701 ordered pairs of units for $2\le m\le64$, and (2) on all 4,160 pairs of binary edge lists for $m=3,4$. I checked the divisor filter through $N=99$ and the first ambiguous set sizes through $N=16$ by grouping subsets by their proper-divisor counts.
