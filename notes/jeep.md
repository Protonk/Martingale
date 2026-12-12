# One depot identifies the trip

The two rulers in [§1](../paper/the-masters-tools.md#1-a-ruler-with-four-realizations) give the same fifteen distances. The Jeep Problem gives two rulers on which a **single** distance identifies both marks and the ruler.

Use a unit tank, a unit of fuel per unit of travel and free storage in any fractions at finitely many sites. Start at a fixed base with $n$ tankfuls. Let $D_0(n)$ be the greatest outward distance if the jeep must come home and $D_1(n)$ the greatest distance if it finishes there. Include the zero mark. The [crossing calculation](common-errors.md#the-cut-the-jeep-crosses) gives

$$
 D_a(n)=\sum_{j=1}^n\frac1{2j-a},\qquad
 x_a(n,k)=D_a(n)-D_a(k)\quad(0\le k<n).
$$

Here $n$ counts the entire supply. In the notation of the star, $n=q+a$ and $D_a(q+a)=L_a(q)$.

**Proposition.** All the positive distances $x_a(n,k)$ are distinct, even when we pool the two lists. The required interior depots on an optimal trip are exactly the positions $x_a(n,k)$ with $1\le k<n$, measured from the base. Thus a fixed choice of sites sufficient for every integer supply through $N$ and either destination needs exactly

$$
                  2\sum_{n=1}^N(n-1)=N(N-1)
$$

interior depot sites. We choose the sites once. The driver learns the supply and the destination rule before each trip and may ignore unused sites.

| Supply | Must return | Finishes at the far end |
| ---: | --- | --- |
| 1 | none | none |
| 2 | $1/4$ | $1/3$ |
| 3 | $1/6,\ 5/12$ | $1/5,\ 8/15$ |

For example, the required depot at $5/12$ says the driver had three loads, must come back, and will use one load beyond this point. A stop added for convenience tells us none of this.

Here is what the receiver on the star can do. Fix the rule $a$ for two prefixes and report only the increase in **optimal** range. If the common counts are $q_1<q_2$, the report

$$
 L_a(q_2)-L_a(q_1)=x_a(q_2+a,q_1+a)
$$

recovers the rule and **both counts**, even if the receiver was told neither prefix length. A report of zero says only that the count stayed put. The distance says nothing about how many successful trials separated two failures.

## Why the sites are compulsory

[Fine, §§4–6 and the last paragraph of §8, p. 31](https://www.jstor.org/stable/2304923), puts the origin at the **destination**. In his one-way problem the optimal subdivisions are exactly the refinements of one subdivision. Turn the ruler round to put zero at the base. The same argument by crossings handles both destinations.

Write $v(x)$ for the amount of travel to the right of a cut $x$, and $p(x)$ for the number of passages across it. Then $-v'(x)=p(x)$ between turns. If $j-1<v(x)<j$, the unit capacity requires at least $j$ outward passages, and all but $a$ of them must be matched on the way home. Thus $p(x)\ge 2j-a$. Integrating over each unit decrease in $v$ gives the bound $D_a(n)$. The shuttles in the crossing calculation attain it using just the stated sites. Compare [Gale, §§2–3, pp. 494–497](https://www.jstor.org/stable/2317382).

Equality uses all $n$ units for travel. If the path length were smaller, the first interval of integration would be shortened or lost. And on each interval equality forces exactly $2j-a$ passages almost everywhere. Between consecutive fuel stops and endpoints an optimal path travels straight. A detour there could be cut out, leaving the saved fuel unused at the departure stop and arriving with the same load. So the passage count is constant inside every gap between sites. It must drop by two at each $x_a(n,k)$ with $1\le k<n$. Every one of those points must be available.

## Why no two distances agree

For the return trip, double the distance and the question becomes one about consecutive terms of the harmonic series. [Joriki's answer to Justin Myles Holmes (2011)](https://math.stackexchange.com/questions/21969/can-the-sums-of-two-sequences-of-reciprocals-of-consecutive-integers-be-equal/23644#23644) compares errors in the midpoint rule. We use that idea for both rulers. The useful error here is the error **relative to the term being added**.

**A denominator test.** The reduced denominator of a sum of reciprocals of $m$ consecutive even numbers is divisible by a power of two greater than $m$. Indeed, halve the denominators. Among the resulting consecutive integers exactly one carries the highest power of two, since between any two tied for highest there would be a higher one. At least one of these $m$ integers is divisible by $2^{\lfloor\log_2 m\rfloor}$. Restoring the factor two gives a power greater than $m$, and its unique occurrence prevents cancellation.

For a block of $m$ consecutive odd denominators starting at $u$, the reduced denominator of the sum has a prime factor greater than $m$, except for the lone term $1$. For $m=1,2$ this follows directly, since adjacent odd numbers are coprime. For $m\ge3$ and $u\ge m+2$ apply [Sylvester's theorem for arithmetic progressions, as stated by Laishram and Shorey, p. 1](https://www.isid.ac.in/~shanta/PAPERS/IndagNoAP.pdf#page=1). For $u\le m+1$, a prime strictly between $m$ and $2m$ lies in the block by Bertrand's postulate. In either case the prime divides just one denominator, since the step is two. It survives in the sum.

An even block and an odd block therefore have different reduced denominators, one even and one odd. Within either list, cancel any common terms of two putatively equal sums. Unless the original blocks were identical, we are left with two nonempty disjoint blocks of the same parity,

$$
 u,u+2,\ldots,v\quad\text{and}\quad w,w+2,\ldots,z,\qquad v<w,
$$

with $k$ and $\ell$ terms respectively. Write $S$ for their common reciprocal sum. The second block forces a prime power greater than $\ell$ into the denominator. Every prime power dividing the first denominator is at most $v$, since that denominator divides the least common multiple of the first block. Hence $\ell<v$.

Integrate $1/x$ over intervals of length two, first with the left endpoints of the intervals at the terms of the first block, then with the midpoints at those of the second. Decrease and strict convexity give

$$
 \frac12\log\frac{v+2}{u}<S<
 \frac12\log\frac{z+1}{w-1}
 =\frac12\log\left(1+\frac{2\ell}{w-1}\right)<\frac12\log 3.
$$

In particular $v+2<3u$, so $u>1$.

**The two errors.** Put $A=u-1,\ B=v+1,\ C=w-1,\ D=z+1$. The two midpoint integrals, each divided by two, are $I=\tfrac12\log(B/A)$ and $J=\tfrac12\log(D/C)$. The factor by which one such integral exceeds its midpoint approximation is

$$
 \frac{s}{2}\log\frac{s+1}{s-1}
 =1+\frac1{3s^2}+\frac1{5s^4}+\cdots .
$$

Every factor in the first block exceeds every factor in the second. The weights $1/s$ sum to the same $S$ in each block, so $I>J$. Consequently

$$
 g=\frac{BC-AD}{2}=kC-\ell A
$$

is a positive integer. This puts a lower bound on the difference. The same series puts an upper bound on the first error.

$$
 \begin{aligned}
 \frac{g}{BC}
 &<\frac12\log\frac{BC}{AD}=I-J<I-S\\
 &<\sum_{s=u,u+2,\ldots,v}\frac1{3s(s^2-1)}
 \le\frac1{6u}\left(\frac1A-\frac1B\right)=\frac{k}{3uAB}.
 \end{aligned}
$$

The last sum telescopes after replacing $1/s$ by $1/u$. Thus $3uAg<kC=\ell A+g$, or

$$
                 \ell>g(3u-1/A)\ge3u-1.
$$

But $\ell<v<3u-2$. This proves distinctness.

**What the receiver can compute.** Given a positive reduced fraction $p/b$, even an unsuccessful search for its two marks can be stopped. Handle $1$ separately. The denominator test gives fewer than $b$ terms, and if the first denominator is $u$ then $p/b\le m/u$. Hence $u\le mb/p$ and the last denominator is less than $b^2+2b$. Enumerate just those blocks and compare by integer arithmetic. The parity of $b$ already selects the ruler.

**Checks.** I checked all 65,792 positive distances for $n\le256$ by exact rational arithmetic in Sage's Python, including all 65,280 interior positions. I also checked the parity test and the bound for the receiver.

For $N=4$ I tried all 4,096 subsets of the twelve proposed sites. Work back from the destination with a requirement of zero. Across a gap of length $h$, if the next site requires $f$, take the least integer $j\ge1$ satisfying $j-(2j-a)h\ge f$. The new requirement is $f+(2j-a)h$. If no $j$ suffices, that gap is impassable. In all 32,768 tests the optimum was attained exactly when the subset included every prescribed site for that trip.

## Two centres for the same grid

The two rulers occur on a square lattice of one-ohm resistors. For a one-way trip put the centre at a vertex. For a return trip move it to the centre of a face.

Let $S_j$ be the vertices at Manhattan distance $j+1-a$ from the chosen centre, for $0\le j\le n$. Thus $S_0$ is one vertex when $a=1$ and the four corners of a face when $a=0$. Wire each of $S_0$ and $S_n$ into a terminal. Use only the grid inside the outer diamond. Let $C_j$ be the edges from $S_{j-1}$ to $S_j$, oriented outwards.

| Centre | Edges in $C_j$ | First three counts |
| --- | ---: | ---: |
| Vertex | $8j-4$ | $4,12,20$ |
| Face | $8j$ | $8,16,24$ |

At a vertex centre the first cut has four edges. For $j>1$ there are $4(j-1)$ points on $S_{j-1}$. Each has two outward edges, with a third on each of the four axes. At a face centre the absolute coordinate offsets are positive half-integers summing to $j$. There are $j$ choices in each quadrant and each point has two outward edges.

Short together the vertices of each intermediate layer too, as in [Doyle and Snell, *Random Walks and Electric Networks*, §2.2.3](https://www.cs.cmu.edu/afs/cs/academic/class/15859n-f16/RelatedWork/DoyleSnell.pdf#page=75). The vertex count is theirs. In either case $N_j=|C_j|=4(2j-a)$ resistors are now in parallel. With one ampere through the network the voltage drop from layer $k$ to layer $n$ is

$$
          \sum_{j=k+1}^{n}\frac1{N_j}
                 =\frac{D_a(n)-D_a(k)}4=\frac{x_a(n,k)}4.
$$

So one exact positive voltage drop in this circuit identifies the centre and both layers by the distance result above. At the $r$th common error on the [star](common-errors.md#the-jeep-problem) the new cut is $j=r+a$. Its $4(2r+a)$ edges are four times the increase of the vertex term. For the one-way trip the first four edges were already present.

### What did the shorting cost?

Leave the intermediate layers intact. Let $R_a(n)$ be the resistance between the two terminals and $I_e$ the current on edge $e$ for one ampere sent outwards. Orient edges within a layer arbitrarily and count each edge once. Their set is $B$. The sum of currents on each cut is one. Thus

$$
 \boxed{\displaystyle
 R_a(n)-\frac{D_a(n)}4=
 \sum_{j=1}^n\sum_{e\in C_j}\left(I_e-\frac1{N_j}\right)^2
 +\sum_{e\in B} I_e^2 .}
$$

Indeed $\sum_e I_e^2=R_a(n)$, since multiplying each edge current by its voltage drop and collecting terms at each vertex leaves just the terminal voltage difference. Expanding the squares subtracts $1/N_j$ on cut $j$. This gives the full error in applying the jeep calculation before shorting.

There is equality at $n=1,2$ by symmetry. For $n\ge3$ equality would give equal current on every edge of a cut and zero within layers. On $S_2$ about a vertex, an axial point has one inward and three outward edges, while a diagonal point has two of each. About a face, the points with offsets $(1/2,5/2)$ and $(3/2,3/2)$ have respectively one and two inward edges, both with two outward edges. Neither pair can conserve the proposed currents at both points. For example,

$$
   4R_1(3)=\frac{11}{7}>\frac{23}{15}=D_1(3),\qquad
   4R_0(3)=\frac{13}{14}>\frac{11}{12}=D_0(3).
$$

### What is guaranteed to return?

After shorting, discard loops and let the walker choose uniformly among incident edges, counting parallel edges separately. By [Doyle and Snell, §1.3.4](https://www.cs.cmu.edu/afs/cs/academic/class/15859n-f16/RelatedWork/DoyleSnell.pdf#page=42) the probability of reaching the outer terminal before the first return to the inner one is the effective conductance divided by the initial degree. Its reciprocal is $(2-a)D_a(n)$. This is also the expected number of visits to the inner terminal before escape, counting the initial visit. For the intact intermediate layers the reciprocal is $4(2-a)R_a(n)$.

The vertex bound proves recurrence on the plane as $n$ grows. Inside any fixed finite diamond the walk almost surely reaches the boundary or returns, since from every interior point a bounded path to a terminal has positive probability. The chance of reaching the boundary first tends to zero. To get the **upper** logarithmic bound on resistance as well, send a unit flow through one quadrant. Start at the vertex or the nearest corner of the face in that quadrant. On the $j$ points of its $(j-1)$st diagonal, numbered $k=0,\ldots,j-1$, split the incoming $1/j$ in proportions $(j-k)/(j+1)$ and $(k+1)/(j+1)$ to points $k$ and $k+1$ of the next diagonal. Each receives $1/(j+1)$. The energy across cut $j$ is at most $1/j$ since no current exceeds $1/j$ and they sum to one. [Thomson's principle](https://www.cs.cmu.edu/afs/cs/academic/class/15859n-f16/RelatedWork/DoyleSnell.pdf#page=50) gives $R_a(n)\le H_n$.

There is an important distinction for [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles). The planar walk has a computable deadline for **any prescribed positive risk** of being late. Compute the rational fraction of paths still out after each successive length and stop when it falls below that risk. Recurrence proves termination. No finite deadline has risk zero. The question for the SAT clock is whether even one verified miss exists.

**Checks.** In Sage's Python I counted the first 64 cuts about each centre and solved the unshorted voltage equations over the rationals through $n=8$ for both. The squared deviations gave the resistance difference in all 16 cases.

## When the next tank may never arrive

On the [star of marked inputs](common-errors.md#the-jeep-problem) a common error releases one tankful. No one promises another error. Give the driver a fixed base, require a return, and allow any choice of depot sites. After each release the driver can make a finite trip, possibly with many shuttles, or wait at base. Finish these moves before reading the next trial. The receiver records the farthest point **already visited** when the driver is home again. Let $V(q)$ be that record after $q$ releases. Someone who knew when the supply would stop could wait and attain $R(q)=D_0(q)=H_q/2$.

**Two releases.** No single schedule can be exact at both $q=1$ and $q=2$. Reaching $1/2$ and coming home spends the first tank. One more permits only another $1/2$ from scratch, while $R(2)=3/4$.

The least possible worst shortfall over these two readings is exactly **one eighth**, even allowing fuel left in the desert. If the second trip sets a record, the two returns cost at least $2V(1)+2V(2)$, so $V(1)+V(2)\le1$. The two targets sum to $5/4$. If the record stays put, the second shortfall alone is at least $1/4$. For equality, go to $3/8$, leave $1/4$ there and return. On the second tank pick up that quarter on the way out. The fuel on board becomes $5/8+1/4=7/8$, enough to go on to $5/8$ and come home. The two records miss by the same amount.

**Every release.** For an unbounded run, save tankfuls at base in batches of sizes $1,2,4,8,\ldots$. As each batch fills, make its optimal return trip, spending the whole batch. If the last completed batch had size $b$, then

$$
 2b-1\le q\le4b-2,\qquad V(q)=R(b),\qquad
 0\le R(q)-V(q)=\frac12\sum_{j=b+1}^q\frac1j
 \le\frac12\log(q/b)<\log 2 .
$$

Thus a single schedule reaches unbounded distances exactly when there are unboundedly many releases. This also works inside a model by finite rational inequalities alone. Each doubling adds between $1/4$ and $1/2$ to $R$, and the record lags by less than two doublings. No test for the last release occurs in the schedule.

The constant $\log 2$ is sharp for deterministic schedules made of **independent whole batches**. In this class a trip starts when its entire positive integer budget is on hand and carries no fuel over to a later trip. The driver can keep uncommitted fuel at base. Here is the factor four from [online bidding, Chrobak, Kenyon, Noga and Young, Theorems 1(a) and 2(a)](https://arxiv.org/pdf/cs/0504103#page=3) in these units.

Take the successive record batch sizes $b_i$, ignoring smaller batches, and put $s_i=\sum_{j\le i} b_j$. If the sizes are bounded the shortfall is unbounded. Otherwise just before the next record batch can be paid for, at release $s_{i+1}-1$, the record is at most $R(b_i)$. We have $\limsup_i s_{i+1}/b_i\ge4$. Indeed, if eventually $s_{i+1}\le c b_i$ for some $0<c<4$, write $r_i=s_i/b_i$. Then $r_i<c$ and

$$
 r_{i+1}-r_i\ \ge\ \frac{c}{c-r_i}-r_i
 =\frac{(r_i-c/2)^2+c-c^2/4}{c-r_i}\ \ge\ 1-c/4>0,
$$

which is impossible. Hence the shortfall has limit superior at least $\tfrac12\log4$, by summing $1/(2j)$ from $b_i+1$ to $s_{i+1}-1$. The argument leaves open what persistent caches can save over all prefixes. In the doubling schedule I checked the batch boundaries and the rational bound $H_q-H_b<2$ through 4,096 releases.

[Korf (2022)](https://doi.org/10.1080/00029890.2022.2051404) asks about an unknown desert width. His [abstract](https://www.researchgate.net/publication/360537559_A_Jeep_Crossing_a_Desert_of_Unknown_Width) reports doubling the iteration cost and a worst cost ratio of four. Here the uncertainty is the number of releases, and the loss is measured in distance.

**What the sign supplies.** For the single threshold in [§24a](../paper/the-masters-tools.md#24a-one-common-error-per-failed-clock), the driver already knows $t$. Wait for $t+1$ tankfuls and then go to $R(t+1)$ and back. No smaller supply suffices. The question is exactly whether $T$ proves that under $e_+(t)$ this particular driver eventually leaves, or there is a model in which the supply never exceeds $t$. The full first line of (25) requires unbounded supply in the model.

## A guide to the collection

Start with Fine's last paragraph, then read Gale's cut argument and the proof of Theorem B in the 1995 paper. These three give the compulsory sites, the number of passages, and the value of fuel that must still be available at a specified place.

| Reading | What to look for |
| --- | --- |
| N. J. Fine, [*The Jeep Problem*](https://www.jstor.org/stable/2304923) (1947), §§2, 4–6, 8 | A standard order of trips for fixed stations, then a common refinement to compare choices of stations. On p. 31 Fine states the converse about refinements. |
| David Gale, [*The Jeep Once More or Jeeper by the Dozen*](https://www.jstor.org/stable/2317382) (1970), pp. 494–497, 499–500 | Integrate the number of visits to a point. Equation (6) measures **twice** our radius. The last questions separate indefinite daily service from supplies at both ends. See also his [1971 correction](https://doi.org/10.2307/2316572). |
| A. Hausrath, B. Jackson, J. Mitchem and E. Schmeichel, [*Gale's Round-Trip Jeep Problem*](https://www.jstor.org/stable/2974949) (1995), Theorems A, B, 1–2 | The file labelled “lit review” solves the two-ended problem. Theorem B alone gives $R(n)-R(k)$ for delivering $k$ loads and getting home on a total of $n$. Thus $5/12$ in the table above is also the farthest one can deliver one load on three and come home. Figures 1–2 separate what can be used going out from what must wait for the return. |
| Olaf Helmer, *A Problem in Logistics: The Jeep Problem*, Appendix V (1 December 1946), §§6–7, 9 | A redundant base can be dropped, and a skipped integer fuel level gives an improvement. Section 9 changes the last passage count when a return is required. |
| Helmer, *Part 2* (1 March 1947), §§3–4, 8 | Allow just one intermediate base. The first example in §8 delivers two loads over $3/10$ with $3.7$ loads using a base at $1/10$, against $4.7$ without it. |
| C. G. Phipps, [*The Jeep Problem: A More General Solution*](https://www.jstor.org/stable/2305704) (1947), §2, pp. 459–460 | Who goes home determines the crossing count. Phipps compares none, all, and all but one, then returns to a single jeep. |
| Maurice Pollack, [*The Jeep Problem: The Maximum Rate of Delivery*](https://www.jstor.org/stable/2946427) (1965), pp. 1080–1081, (4) | With $N$ stages the long-run fraction delivered over distance $x<N/2$ is $(1-2x/N)^N$ in unit measures. Equal spacing wins here. The fuel left over at a station disappears from the limiting rate. |
| J. N. Franklin, [*The Range of a Fleet of Aircraft*](https://doi.org/10.1137/0108039) (1960), §§2, 4 | In the recurrence the state includes the surviving subset. Identical capacities and costs allow a count to replace the subset. |
| Herb Bailey, [*Jeeps Penetrating a Hostile Desert*](https://doi.org/10.1080/07468342.2009.11922357) (2009), pp. 182–187 | Compare caching with simultaneous and staggered departures. The last page distinguishes timing the meetings from proving optimality for Method 3. |
| S. J. Kifowit and T. A. Stamps, [*The Harmonic Series Diverges Again and Again*](https://www.stevekifowit.com/pubs/harmapa.pdf), Proofs 1 and 4 | Oresme's grouping gives a rational lower bound on each doubling. The fourth proof studies $H_{2n}-H_n$ directly. |
| Curtis E. LeMay with MacKinlay Kantor, *Mission with LeMay*, pp. 324–327 | The squeaking wheelbarrows on p. 325 concern friction. For the provenance of the mathematical question see Fine, p. 24, who explicitly leaves the original source unknown. |
