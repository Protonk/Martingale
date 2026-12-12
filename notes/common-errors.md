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

### Two chords with the same intervals

Fable suggested reading (3) beside David Lewin's [*Re: Intervallic Relations between Two Collections of Notes* (1959), p. 299](https://doi.org/10.2307/842856). Seat the twelve notes on a circle. For each step $h$ count the pairs that go from a note of $A$ to a note of $B$ in $h$ steps. This is Lewin's interval function. See also [Yust on Lewin's two notes of 1959–60](https://open.bu.edu/server/api/core/bitstreams/2d176a34-bcfc-4130-b462-373a31f73055/content#page=3).

On a circle of size $N$ write $I_{A,B}(h)=\#\{(a,b)\in A\times B:b-a\equiv h\bmod N\}$. The entry at zero answers our question. For $q,d\mid N$,

$$
 C_q=\sum_{h=0}^{N-1} I_{A,B}(h)c_q(h),\qquad
 \frac1d\sum_{q\mid d} C_q=\sum_{d\mid h} I_{A,B}(h)
 \quad(0\le h<N).
$$

The first equality uses the evenness of $c_q$. The second follows from (3). Starting with $d=N$ and subtracting the entries already accounted for at larger multiples of $d$ recovers precisely the totals grouped by $\gcd(h,N)$. Even the whole list of orders can lose the direction of a step.

Try the [Z-related pair in Mandereau and others, Fig. 1](https://doi.org/10.1080/17459737.2011.608819). Let $A=\{0,1,4,6\}$ and $B=\{0,1,3,7\}$. Here are the directed counts, starting at zero.

$$
 \begin{aligned}
 I_{A,A}=I_{B,B}&=(4,1,1,1,1,1,2,1,1,1,1,1),\\
 I_{A,B}&=(2,2,1,2,0,0,2,2,1,2,0,2).
 \end{aligned}
$$

These are circular cousins of [Bloom's rulers](../paper/the-masters-tools.md#1-a-ruler-with-four-realizations). The gaps round the two circles are $1,3,2,6$ and $1,2,4,5$, so no rotation or reflection takes one set to the other. Even if each player reports **every** interval within their own chord, changing the second chord from $A$ to $B$ cuts the common count from four to two without changing either report. The [two rulers made by the jeep](jeep.md) have the opposite property. Even one positive distance identifies both marks and the ruler.

### Two readings that go to zero

Fable's other suggestion was D. Menchoff (Menshov), “Sur l'unicité du développement trigonométrique,” *C. R. Acad. Sci. Paris* **163** (1916), 433–436. There is a trigonometric series with some nonzero coefficients which converges to zero outside a closed set of measure zero. The exception matters. Convergence to zero **everywhere** on the circle forces every coefficient to vanish. See [Kechris and Louveau, pp. 1–2](https://assets.cambridge.org/97805213/58118/excerpt/9780521358118_excerpt.pdf#page=2). Even deciding which closed exceptional sets still force uniqueness is non-Borel, by [Kaufman and Solovay, in Kechris, Theorem 18.1](https://pma.caltech.edu/documents/5627/uniqueness.pdf#page=46). The rank in [§22w](../paper/the-masters-tools.md#22w-one-signal-at-each-extension) counts alternations on a finite list of halting tests. That argument gives no such classification.

On the positive **integers** Ramanujan gives us zero at every address. We can recover the common count from two such zeros if we multiply early enough.

Fix finite sets $A,B$ of nonnegative integers. For $s\ge1$ put

$$
 F_Q(A,s)=\sum_{a\in A}\sum_{q=1}^Q\frac{c_q(s+a)}q,\qquad
 L_Q=\operatorname{lcm}(1,\ldots,Q).
$$

At each fixed $s$ both $F_Q(A,s)$ and $F_Q(B,s)$ tend to zero by [Ramanujan, §7, (7.4)](https://ramanujan.sirinudi.org/Volumes/published/ram21.pdf#page=9). He uses a consequence of the prime number theorem. Everything needed for the following finite calculation is in (3).

Multiply at the **same** $s$ and average over one period. Now allow every $q\le Q$, using the actual integer differences in $C_q$.

$$
 E_Q=\frac1{L_Q}\sum_{s=1}^{L_Q}F_Q(A,s)F_Q(B,s)
     =\sum_{q=1}^Q\frac{C_q}{q^2}. \tag{4}
$$

Indeed write each $c_q$ as the sum of powers of the primitive $q$th roots. Two roots survive the average exactly when their product is one. They have the same order and leave the power with exponent $a-b$.

Read this average at successively shorter cutoffs and put $S_0=0$. Grouping the terms by $d=rq$ gives

$$
 \begin{aligned}
 S_Q&=\sum_{r=1}^Q\frac{E_{\lfloor Q/r\rfloor}}{r^2}
      =\sum_{d=1}^Q\frac1{d^2}\sum_{q\mid d}C_q\\
    &=\sum_{d=1}^Q\frac{\#\{(a,b)\in A\times B:d\mid a-b\}}d\\
    &=H_Q\,|A\cap B|+
      \sum_{\substack{a\in A,\ b\in B\\a\ne b}}
      \ \sum_{\substack{d\mid |a-b|\\d\le Q}}\frac1d ,
 \end{aligned} \tag{5}
$$

where $H_Q=\sum_{d=1}^Q1/d$. For each unequal pair this is the finite divisor sum behind [Ramanujan, (5.1)](https://ramanujan.sirinudi.org/Volumes/published/ram21.pdf#page=6) at exponent one. **An equal pair has difference zero. Every positive integer divides it.** Once $Q$ exceeds every separation,

$$
 \boxed{\quad Q(S_Q-S_{Q-1})=|A\cap B|.\quad} \tag{6}
$$

For the six addresses above, $S_3=17/3$ in both rows. From $Q=4$ on, the first row gives $2H_Q+2$ and the second stays at $71/12$. At the fifth step the increases are $2/5$ and zero. Each common address adds $1/(2Q)$ to **half** the sum at step $Q$, exactly the next interval for a [jeep coming home](#the-cut-the-jeep-crosses).

Even the single average (4) retains the answer in the limit. Let $D_Q=\sum_{q\le Q}\varphi(q)/q^2$ be its value for $A=B=\{0\}$. By (5), $H_Q\le\zeta(2)D_Q$. For $h\ne0$, Möbius inversion of (3) gives $|c_q(h)|\le\sum_{d\mid |h|}d$. Thus all unequal pairs together contribute a bounded amount to (4), while each equal pair contributes $D_Q$. It follows that

$$
 \lim_{Q\to\infty}\frac{E_Q}{D_Q}=|A\cap B|.
$$

Taking the pointwise limit first would give the receiver two identically zero functions. In (6) the receiver uses only finite records. Increasing $Q$ tests the **same** errors at more moduli. On the star below a further tank requires a **new** common error. The two uses of the harmonic series leave that distinction intact.

**Check.** I computed the full periods in (4) in Sage's Python for $1\le Q\le10$ and the 171 unordered pairs with repetition from the sixteen subsets of $\{0,1,2,3\}$ and the two chords. All 1,710 means agreed with the sum over orders, and (5) agreed with the direct congruence counts.

## An exact count from two half densities

In [§31e](../paper/the-masters-tools.md#31e-one-error-in-common) each program errs exactly once on each successive pair of padded unit clauses. The individual counts agree on every union of complete pairs. Give the first program a bit $x$ and the second a bit $y$ for each group of four graphs. Each chooses its errors without seeing the other's bit.

| | Second errs at 2 and 4 ($y=0$) | Second errs at 1 and 4 ($y=1$) |
| --- | ---: | ---: |
| First errs at 1 and 3 ($x=0$) | 0 | 1 |
| First errs at 2 and 4 ($x=1$) | 2 | 1 |

With just one pair this is impossible. If the first program can choose either position, either choice by the second program agrees with exactly one of them. With two pairs the second program can take one position from each row of the first program's alternatives. The common count then has to be one.

In group $n$ the count is $2x_n(1-y_n)+y_n$. Its parity recovers $y_n$ before we learn anything about the rule for $x_n$. This also follows from the identity $e_0+e_1=(e_0\oplus e_1)+2e_0e_1$ used in (36). The individual counts sum to four. The number of disagreements is four or zero in the first column, exactly two in the second.

Take any of the computable lists of bits in [§31a](../paper/the-masters-tools.md#31a-a-window-that-can-start-anywhere) for $x_n$, using the bounded generator there. Let $y_n$ start at zero and change permanently to one at a signal. If the signal never comes, the ordinary lower and upper densities of common errors are half the corresponding densities of the list. So are the Banach densities. A shifted window loses at most six positions to its two incomplete groups. Conversely every whole window of bits gives a window of complete groups. If the signal comes, all four densities are $1/4$. In every complete group from then on the answer is exact, even if the list itself has no density.

Thus the possible **lower Banach densities of the intersection** for two such polynomial-time error sets on the padded unit clauses are exactly the reals in $[0,1/2]$ with $\Sigma^0_2$ lower rational cut. For sufficiency double the desired real, use §31a, and keep the second program in the first column. Necessity follows from the half counts and the shifted-window test of §31a. The programs have time for the bounded generator because the padding is written out.

For (39e) the first program uses a binary list whose density records self-input halting. The second changes columns upon confirmation of the $(t+1)$st common error of the **original** programs in §24a after a positive first sign at $t$. It needs no information about any halting bit. The intersection density on the unit clauses is then computable exactly when the signal comes. The new table does not force that signal.

**Finite checks.** In Sage's Python I tried all 256 lists of eight first bits and all nine choices of the change time, including no change. The individual discrepancy bound held on 1,216,512 windows. The common count agreed on all 82,944 windows of complete groups. For §§31a–31d I also checked 2,102,272 shifted dyadic windows, 80,256 pieces of the rounded rational blocks, 210,000 aligned blocks in (39b), 2,500 maximum counts and 11,264 run tests in (39d). The maximum calculation used all choices of report times $1,4,7,9,\infty$ for four indices with all later indices reporting at step one. It checked the bound on reporting times in all 1,771,880 windows within two of the maximum through round 1,024 at levels one through four.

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

## The Jeep Problem

There is a batch for [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock) on which the triangle products have the required sign. The successive increases in the vertex term give the crossing numbers of the Jeep Problem, including the change when the jeep has to return.

Work under $e_+(t)$. Take the first $N$ marks of the blank-input machine, keeping their instruction numbers $s_i$. Label the spokes of a star with the distinct graphs $X(\varphi_i,t+s_i)$. On spoke $i$ the two programs agree, so the error pair is $(z_i,z_i)$. Here $z_i=1$ exactly when that trial advances the clock. Include each spoke at the mark, before the exhaustive test for that trial. Earlier outcomes determine which trial comes next. Put $q=\sum_i z_i$.

Choose $a=0$ or $1$. For $a=1$ add a single spoke on which only the first program errs. Take a matching beyond the sign for an immediate rejector with exponent different from $e_0$. Then $K=1$ and the programs disagree. Name the program giving zero first.

Put the centre first in the vertex order. Extend the edge arrays by zero between leaves to use (2). These zeros are bookkeeping, with no further graph queries. The vertex term $P$ and triangle term $C$ are

$$
 P=(q+a)q+q,\qquad C=q(N-q),\qquad P+C=(N+1+a)q .
$$

The centre contributes $(q+a)q$ and the leaves contribute $q$. Two ordinary spokes contribute $(z_i-z_j)^2$ through their triangle. A triangle using the extra spoke contributes $(1-z_i)(-z_i)=0$. Every triangle product is nonnegative.

If a trial succeeds or its formula is unsatisfiable, $P$ stays put. On the $r$th common error it increases by

$$
 r(r+1+a)-(r-1)(r+a)=2r+a .
$$

The intervening trials have disappeared from this difference. In the total $(N+1+a)q$ they are still present. On a hit the triangle term increases by precisely the number of earlier trials that did not advance the clock.

### The cut the jeep crosses

Give the jeep unit capacity, unit fuel cost per unit distance, free caches and $q+a$ tankfuls at the base. For $a=0$ it must return. For $a=1$ it finishes at the far end. Take $q$ outward and return excursions and the optional final outward journey. The number of passes across the first interval is $2q+a$. The two factors at the centre of the star count the outward and homeward passes.

For each $r\ge1$, extend the optimal plan for $r-1+a$ tanks by putting a new base a distance $h=1/(2r+a)$ behind the old one. Shuttle $r+a-1$ times to the old base and back, leaving $1-2h$ each time. Go out once more. For a return journey reserve $h$ at the old base for the last trip home. The fuel available to run the old plan is exactly

$$
 (r+a-1)(1-2h)+(1-h)-(1-a)h=r-1+a .
$$

For the converse, at an interior cut with more than $r-1+a$ tankfuls consumed beyond it, at least $r+a$ outward passages are necessary. All but $a$ of them have to come back. Thus the interval over which the remaining consumption falls by one tankful, from $r+a$ to $r-1+a$, has length at most $1/(2r+a)$. For $a=1$ the final tank gives at most one further unit. This yields the classical optimal outward distance

$$
 L_a(q)=a+\sum_{r=1}^q\frac1{2r+a}.
$$

See [Zhao and Ben-Israel, Theorem 1](https://benisrael.net/JEEP.pdf#page=5) and [§5, Fig. 4](https://benisrael.net/JEEP.pdf#page=10). With three common errors the return radius is $1/2+1/4+1/6=11/12$. Adding the unpaired spoke gives one-way range $1+1/3+1/5+1/7=176/105$.

**The order matters.** The next common error buys an interval at the *base* of the old trip. A driver setting out from a fixed base before knowing how many intervals will be needed faces a different problem. Compare [Korf, *A Jeep Crossing a Desert of Unknown Width* (2022)](https://doi.org/10.1080/00029890.2022.2051404). Here even the arrival of the next tank is in question. The signs of the triangle products are settled on the star, but $P>t(t+1+a)$ is still exactly $q>t$. This construction supplies no lower bound on $q$.

I checked both versions on all 2,046 binary lists with their choice of $a$ through $N=9$, and checked the fuel balance with rational arithmetic through $r=64$.

[One depot identifies the trip](jeep.md) gives the exact number of depot sites for all supplies through a given size. [When the next tank may never arrive](jeep.md#when-the-next-tank-may-never-arrive) keeps the base fixed and releases a tank at each common error. One schedule comes within $\log 2$ of the optimal return radius at every prefix.
