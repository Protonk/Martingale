# Where is the bit?

Two birds, a builder and a verifier. They agree about which finished tapes pass. At which stroke did the builder first make success impossible?

The [foreword](../paper/the-masters-tools.md#foreword) asks what happens when we press on one part of the water balloon. Here are some experiments in which we can see where the work went. The most useful distinction is between **changing the checker** and **changing which question it has to answer first**.

The closest precedents are [a movable twist](#the-twist-has-no-address) and [a game with two unfinished tapes](#two-birds-have-to-agree-where). In [our experiment](#exchange-the-first-two-questions) the same clause always fails and the same one-bit repair always works. Exchanging the first two questions lets us read SAT from the feedback.

## Four readings of the same tape

Use [§35](../paper/the-masters-tools.md#35-random-signs-with-a-fixed-return) with eight zero signs and both ends pinned to zero. The builder hands over $0\,1111111\,0$. A one in a report means that a comparison failed.

| Comparisons | Report |
| --- | --- |
| Each interior bit against zero | $1111111$ |
| Every consecutive pair | $10000001$ |
| Omit the last pair | $1000000$ |
| Omit the first pair | $0000001$ |

All four checkers accept exactly the same tape. More surprisingly, each **full report** recovers the proposed tape. For the last two, start at the retained end and take successive sums modulo two. The two seven-place comparisons along the path can put the sole failure at opposite ends. Even reversible changes of report can change the number and location of the marks.

What could a later reader recover if we also lost the setting of the instrument?

## The salary came from the query

Look up employees earning exactly 50,000. One query copies the salary from the qualifying record. Another prints the constant 50,000 beside each qualifying name. Their answers agree on every database. One source of the number is a cell in the table. The other is the text of the question.

This is the example of [Buneman, Khanna and Tan, *Why and Where*, §6](https://www.pure.ed.ac.uk/ws/files/16509989/Why_and_Where_A_Characterization_of_Data_Provenance.pdf#page=13). There is also a positive result. For the well-formed queries with equality conditions in [their Theorem 3](https://www.pure.ed.ac.uk/ws/files/16509989/Why_and_Where_A_Characterization_of_Data_Provenance.pdf#page=11), equivalent rewrites preserve the family of minimal witnesses for an output.

An ingenious repair went wrong. Take the union of the sources that **any** equivalent query could use. This makes the answer independent of which rewrite we started with. Take a table $R$ of products and ingredients. Ask for the ingredients $y$ of product $p$. Adding a second requirement that *some* product contains $y$ preserves every answer. The row for $p$ already proves it. But now a comment about a different product containing $y$ can accompany the answer about $p$. [Gatterbauer, Meliou and Suciu, *Default-all is dangerous!*, §4, Example 1](https://www.usenix.org/legacy/events/tapp11/tech/final_files/Gatterbauer.pdf#page=3).

There is a warning here about the conversation on the proof tape. The enumerator eventually prints a proof of $\bar c=\bar c$ for the code $c$ of any fixed finite transcript. All its finite alternatives pass that test too. An invariant can be perfectly indifferent to the distinction we wanted to recover.

## The twist has no address

Cai, Fürer and Immerman replace each vertex of a base graph by a small graph with paired ports. Across a base edge the two connections can run straight or cross. A symmetry at one vertex can interchange the two ports on **two** incident edges. If exactly one was crossed, the crossing has moved. If both were crossed, they cancel.

For the construction on a connected base of minimum degree at least two in [Lemma 6.2](https://people.cs.umass.edu/~immerman/pub/opt.pdf#page=17), the parity of the twists determines the isomorphism type among these choices. One twist can be moved to any edge. The graph cannot tell us which edge was twisted at construction.

Even the surviving bit can elude a powerful observer. If deleting any set of at most $s$ base vertices still leaves a component containing more than half the base vertices, the two types agree in the authors' $s$-variable counting game. In the proof the defender keeps room to move the twist away from the marked vertices. [Theorem 6.4 and Corollary 6.5](https://people.cs.umass.edu/~immerman/pub/opt.pdf#page=17) give degree-three examples requiring linearly many variables despite admitting a linear-time canonical labelling algorithm.

Change the instrument. In a related presentation of these graphs, Dawar, Grohe, Holm and Laubner define linear equations over the two-element field directly from the structure. Solvability detects even parity. One can test it by comparing the ranks of the coefficient and augmented matrices. [*Logics with Rank Operators*, Lemma III.7 and Theorem III.8](https://www.cl.cam.ac.uk/~ad260/papers/lics09.pdf#page=5).

This is especially close to [our separator argument](where-the-pieces-meet.md). There the vertices belong to a formula's incidence graph and the pieces have to be small enough for a clock. Here they belong to the base graph and the defender needs a component larger than half. The two separator bounds have different jobs.

## Knowing there is a failure

Put a bit on each edge of a connected graph and require the incident bits at each vertex $v$ to sum modulo two to a prescribed $c_v$. Choose the charges with odd total. Write $d_v$ for the error at $v$. For **every** edge assignment,
$$
                 \bigoplus_v d_v=\bigoplus_v c_v=1.
$$
Every edge was counted twice. Flip all the edges along a path. Only its endpoints change their error bits. By pairing off the vertices where the current and desired error patterns differ, we can realize **every odd set** of failures, including a single failure at any chosen vertex.

These are Tseitin contradictions. Here the charges stay fixed and the assignment changes. In the previous experiment we moved a twist by isomorphism.

* To establish that a check fails, an observer given the charges needs zero probes of the assignment. To name a failed vertex, even a randomized observer with bounded error needs $\Omega(n/\log n)$ edge probes on suitable bounded-degree expanders with $n$ vertices. See [Göös and Pitassi, Theorem 3, the expander application and §4.1](https://www.cs.toronto.edu/~toni/Papers/block-sensitivity.pdf#page=18).
* To prove impossibility, adding the parity equations works at once. In the ordinary translation to clauses, every resolution refutation on the degree-three expanders of [Ben-Sasson and Wigderson, Theorem 4.4 and Corollary 4.5](https://people.inf.ethz.ch/emo/SatSem05/Papers/BensassonWidgerson01.pdf#page=7) has exponential size.

One comparison changes the question asked of the tape. The other changes what counts as a proof of the very same answer.

## Two birds have to agree where

Fix a nonconstant Boolean function $f$. Give Alice a word it accepts and Bob a word it rejects. They both know $f$. Each sees only their own word. They exchange bits until they can name a coordinate on which the words differ. Local computation is free.

The least worst-case number of bits in a deterministic protocol equals the minimum depth of a circuit for $f$ using binary AND and OR with literals at the leaves. This is [Karchmer and Wigderson, Theorem 2.1, pp. 541–542](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW88/KW88.pdf#page=3).

Start at the output. At an OR gate Alice names a child true for her. Both children are false for Bob. At an AND gate Bob names a child false for him. Both are true for Alice. One bit takes them down one level while preserving the disagreement. At a literal they know the address. Conversely a protocol gives a formula by replacing Alice's turns with OR, Bob's with AND and terminal answers with appropriately signed literals. The **cost** survives optimization over all these instruments. The protocols need not choose the same address.

Now give them unfinished tapes. For a partial tape $\rho$, write
$$
 \widetilde f(\rho)=
 \begin{cases}
 1 &\text{if every completion passes},\\
 0 &\text{if every completion fails},\\
 {*} &\text{if either outcome is possible}.
 \end{cases}
$$
Alice gets a tape forcing 1 and Bob one forcing 0. They must name an address where both have already written, with opposite values. Such an address exists. Otherwise one completion would extend both tapes.

Suppose each gate handles a blank by returning the answer if forced by its own inputs, and a blank otherwise. Trouble begins when the same blank arrives twice. The expression
$$
                     (\neg s\land x)\lor(s\land y)
$$
on $s=*,\,x=y=1$ delivers a blank. Both completions give 1. Add the term $x\land y$ and the discrepancy disappears. The extra term changes no completed answer. See [Ikenmeyer et al., Figure 1](https://people.iith.ac.in/karteek/assets/pdf/hazardfree_jacm.pdf#page=2).

A hazard-free formula delivers $\widetilde f$ on every partial tape. The communication cost of the unfinished game is **exactly** the least depth of such a formula. It stays the same if both players receive only *minimal* forcing tapes, where erasing any written bit would lose the guarantee. [Ikenmeyer, Komarath and Saurabh, Definition 5 and Theorems 7 and 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.74/LIPIcs.ITCS.2023.74.pdf#page=10).

**The promise matters.** Both players arrive already on the correct sides of the divide. In [§38](../paper/the-masters-tools.md#38-a-bit-forced-by-the-clauses) we have to find out whether the builder has crossed it.

## When a matching is finished

Give the verifier a square binary matrix. She accepts just when it is a permutation matrix. She can count to one in every row and column with a circuit of linear size in the number of entries.

Now put zeros in the forbidden cells and leave the permitted cells blank. Asking whether a 1 output is still possible asks whether the permitted cells contain a perfect matching. Here is why getting all those partial readings right is expensive for a gate-by-gate instrument.

Keep two bits per wire for whether the local calculation still permits zero and one respectively. For an input cell with permission bit $p$ they are $(1,p)$. NOT swaps the pair. AND takes the OR of the zero bits and the AND of the one bits. OR does the reverse. These operations give the local three-valued evaluation, which can lose correlations. If the circuit is hazard-free, the second bit at the output is exact. We have built a monotone circuit for bipartite matching with only constant-factor overhead.

This is [Jukna's exact matching example, Corollaries 2–3](https://web.vu.lt/mif/s.jukna/ftp/hazards-prepr.pdf#page=9). For $n$ vertices in the bipartite graph, [Rao, preprint revision 5, Corollary 2](https://eccc.weizmann.ac.il/report/2026/129/revision/5/download/#page=2) now gives an $\exp(\Omega(\sqrt n))$ monotone gate lower bound. The same bound thus applies to the hazard-free checker. An ordinary algorithm given the permissions explicitly can find a maximum matching in polynomial time. A related obstruction survives auxiliary variables when the required inference procedure is unit propagation. See [Bessiere, Katsirelos, Narodytska and Walsh, Theorem 2 and Corollary 4 on ALLDIFFERENT](https://arxiv.org/pdf/0905.3757#page=4).

## Charge the instrument too

Ask for the shortest program that prints the correct bit for **this one** input, with no proof obligation. Two constant programs cover every case. Even charging for runtime leaves that minimum bounded. We have allowed the choice of program to contain the answer.

For a tautology $\tau$ and a fixed propositional proof system $P$, Krajíček takes
$$
                   i_P(\tau)=\min_{P(w)=\tau}\mathrm{Kt}(w\mid\tau).
$$
Here the charge includes the program length and the logarithm of the time to produce a **checkable proof**. A fixed proof searcher's log time plus its description bounds the minimum from above. A single searcher for $P$ can find proofs in time $2^{O(i_P(\tau))}$. Polynomial-time proof translations in both directions preserve the measure up to constant factors. [*Information in propositional proofs and algorithmic proof search*, Definition 3.1 and Lemmas 3.2–3.4](https://arxiv.org/pdf/2104.04711#page=8).

Compare [the simulation in *A little room*](little-room.md#what-all-the-old-answers-cost). We can enumerate hypothetical conversations with a binary oracle and verify the resulting SAT assignment without ever certifying the conversation. For the sign of an unbounded wait we have no such general verification step.

## Exchange the first two questions

Here is our experiment. The builder always proposes zero. Before going on to the next variable, an ideal verifier keeps the zero if **some** satisfying completion remains. Otherwise she writes a one. Start with a satisfiable formula. The procedure always ends with a satisfying assignment. The verifier can answer by exhaustive search. No polynomial bound is assumed for her.

This is lexicographic minimization in the chosen order. [Reith and Vollmer, Theorem 2, proof, Case 2](https://eccc.weizmann.ac.il/report/1998/022/download/#page=7) discuss the difficulty of finding the first solution even when the all-ones solution is known in advance. Adding a common literal to every clause to test whether a bit is forced occurs in [Kilby, Slaney, Thiébaux and Walsh, proof of Theorem 2](https://cdn.aaai.org/AAAI/2005/AAAI05-217.pdf#page=2). The order swap, repair and parity calculations below combine these ideas for our two machines.

Let $G$ be any CNF on $x_1,\ldots,x_n$. Choose an odd $q\ge1$, with $q=1$ sufficient. Introduce $a,b$, copies $z_1,\ldots,z_q$ of $b$, and copies $y_i$ of $x_i$. Give both machines the single formula
$$
\begin{aligned}
 F_G={}&(a\lor b)\land(\neg a\lor\neg b)\\
       &{}\land\bigwedge_{j=1}^q(z_j\leftrightarrow b)
            \land\bigwedge_{i=1}^n(y_i\leftrightarrow x_i)\\
       &{}\land\bigwedge_{C\in G}
         (\neg b\lor\neg z_1\lor\cdots\lor\neg z_q\lor C).
\end{aligned}
$$
Each equality stands for its two binary clauses. Use the same tape layout throughout. After $a,b$ in either order, visit $z$, then $x$, then $y$, each in index order.

**Disconnect feedback.** The all-zero proposal fails exactly one clause, $a\lor b$. Flipping $a$ is always the unique one-bit repair. Flipping $b$ alone breaks its agreement with $z_1$. In fact no trial within $q$ flips of the proposal can make a single clause on the last line false. Doing that takes $b=z_1=\cdots=z_q=1$. The formula is public. This last statement concerns what the clause lamps reveal in those trials.

**Connect feedback.** First put a one in a cell if the two indicated values admit *some* completion. This is the whole table the verifier needs for the first two questions.

| | $b=0$ | $b=1$ |
| --- | ---: | ---: |
| $a=0$ | 0 | $\operatorname{SAT}(G)$ |
| $a=1$ | 1 | 0 |

Trying $b=0$ first asks whether the first column contains a one. Trying $a=0$ first asks the same question of the first row.

Record the first step requiring correction and the parity of the total number of corrected proposals. That first step is also the first impossible prefix of the uncorrected tape in the order visited.

| Order | Condition | Final $(a,b)$ | First correction | Total corrections |
| --- | --- | --- | ---: | ---: |
| $b,a$ | Any $G$ | $(1,0)$ | 2 | 1 |
| $a,b$ | $G$ unsatisfiable | $(1,0)$ | 1 | 1 |
| $a,b$ | $G$ satisfiable | $(0,1)$ | 2 | $1+q+2|x^*|_1$ |

Here $x^*$ is the lexicographically first model of $G$ and $|x^*|_1$ counts its ones. Starting with $b=0$ makes every clause containing $G$ true. Only $a$ must change. Starting with $a=0$ forces $b=1$, all the $z_j=1$ and hence $G$. If that choice is possible, every one in the solution of $G$ costs two corrections. If it is impossible, $a$ changes immediately and $b=0$ works.

Thus for the order $a,b$ **each** of these tests decides SAT on $G$.

* Was the first correction at step two?
* Was the number of corrections even?

For the order $b,a$ the answers are always yes and no respectively. The completed-tape verifier is identical. For any fixed odd radius $q$ the reduction has polynomial size. On this family a single SAT decision suffices for both readings.

Let $j_{ab}$ and $j_{ba}$ be the **names** of the first variables corrected in the two runs, and let $r_{ab}$ and $r_{ba}$ count the corrections. Comparing the two records gives
$$
      [j_{ab}\ne j_{ba}]
      = (r_{ab}+r_{ba})\bmod 2
      = \operatorname{SAT}(G).
$$
One comparison survives the following change to the instrument.

**What survives a rewrite?** If a new formula on the old variables and auxiliaries has exactly the old solutions after projection, every old partial assignment has a completion in one formula iff it does in the other. Thus the first loss in any fixed order of the old variables survives, with the auxiliaries left until the end. The parity of *all* corrections can disappear. Append just one more copy of $b$ at the end. Every solution extends uniquely. In the last row we add one correction, and in the other rows none. The total is now odd in every case. Comparing the two parities always returns zero. Comparing the two names still decides SAT.

There is an exact answer to what we can keep on the original coordinates. Save every *minimal* partial tape admitting no accepting completion. A partial tape fails precisely when it contains one of them, by deleting entries until no more can be deleted while preserving failure. Conversely, knowing which partial tapes fail recovers this family by minimization. In clause language these are the prime implicates, with each forbidden assignment written as the clause excluding it. See [Jukna, Theorem 4 on zero hazards](https://web.vu.lt/mif/s.jukna/ftp/hazards-prepr.pdf#page=13). The list can be long. For even parity on $n$ bits every odd word is minimal, since any blank can repair parity. There are $2^{n-1}$ such words.

For a known deterministic builder whose only feedback is the retained bit, the final **word** and the visit order let us replay each proposal on the corrected prefix and recover the corrections. Keeping just the final acceptance bit loses that ability. The choice of recorder is part of the experiment.

## What this buys for a first miss

Suppose $G$ itself is a satisfiable miss of the [fixed Levin search](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) at clock $i$, with $l$ input bits. Take $q=1$. Every $F_G$ has an immediately writable solution, so one fixed standard exponent covers the whole family. But the corrected word in order $a,b$ supplies a solution of $G$ by projection.

More generally fix a deterministic polynomial-time builder on $G$ proposing one bit at each of the at most $l$ variable positions, using the retained prefix. If the verifier changes $r$ of its proposals, some list of $r$ positions reproduces a solution. Try sets of positions in order of size, replay the builder with precisely those reversals and verify each completed assignment. The sets through size $r$ number at most $(l+1)^r$ by padding a sorted list with zeros. A fixed program does this without being given $i$ or $r$. For a standard $c$ depending on that program, the original search succeeds within $(l+2)^{c(r+1)}$ steps. Hence
$$
                              r>i/c-1 .
$$
For the zero builder on $G$ this bounds $|x^*|_1$ from below and therefore the last row's cost. The replay needs only *some* satisfying word. Establishing that it is the first one carries a different obligation.

In a [hypothetical gap](odd-waits.md#what-fits-between-the-two-misses) at nonstandard $i$, the very same $F_G$ would therefore take one correction in order $b,a$ and more than every standard number in order $a,b$. Its correction parity in the latter order is already known once we assume $G$ satisfiable. **The [open prediction problem](which-way.md#one-extra-chair) for [§31d](../paper/the-masters-tools.md#31d-when-the-count-settles) concerns the parity of the number of failed clocks.** No argument here identifies the two counts or bounds the waits with odd remainder.

<details>
<summary>Finite check of the order swap</summary>

For each of the 256 truth tables on three variables form a CNF with one blocking clause per false row. Try $q=1,3$. Enumerate all 655,360 completed tapes across these instances, recording each clause failure separately. Obtain the corrected words by filtering the surviving rows at each position. This checks the nearby readings, unique repair, first correction, parity and selected model. Repeat with the final copy of $b$. It makes no timing claim.

~~~python
from itertools import product

def corrected(rows, order):
    left = rows
    changes = []
    for step, j in enumerate(order, 1):
        keep = [w for w in left if w[j] == 0]
        if keep:
            left = keep
        else:
            changes.append(step)
    assert len(left) == 1 and len(changes) == sum(left[0])
    return left[0], changes

triples = list(product((0,1), repeat=3))
count = 0
for q in (1,3):
    n = 2 + q + 6
    zero = (0,)*n
    easy = (1,) + zero[1:]
    orders = [list(range(n)), [1,0] + list(range(2,n))]
    for table in range(256):
        # A clause of G excludes just the triple t at which it is false.
        bad = {t for j,t in enumerate(triples) if not (table >> j) & 1}
        rows = []
        for w in product((0,1), repeat=n):
            a,b = w[:2]
            z,x,y = w[2:-6],w[-6:-3],w[-3:]
            errors = [a == b == 0, a == b == 1]
            for l,r in list(zip(z,[b]*q)) + list(zip(x,y)):
                errors.extend([l > r, r > l])
            guard_errors = [bool(b and all(z) and x == t) for t in bad]
            if sum(w) <= q:
                assert not any(guard_errors)
            if w == zero:
                assert errors[0] and sum(errors) == 1
            if not any(errors) and not any(guard_errors):
                rows.append(w)
            count += 1
        assert [w for w in rows if sum(w) <= 1] == [easy]
        assert {w[:2] for w in rows} == ({(1,0),(0,1)} if table else {(1,0)})
        extended = [w + (w[1],) for w in rows]
        names = []
        for order, first, parity in [(orders[0], 2 if table else 1, int(not table)),
                                     (orders[1], 2, 1)]:
            out, steps = corrected(rows, order)
            assert steps[0] == first and len(steps) % 2 == parity
            out2, steps2 = corrected(extended, order + [n])
            assert out2[:-1] == out and steps2[0] == first and len(steps2) % 2 == 1
            names.append(order[steps2[0]-1])
            if order[0] == 1 or not table:
                assert out == easy and steps == [first]
            else:
                assert out[-6:-3] == min(set(triples) - bad)
        assert (names[0] != names[1]) == bool(table)
assert count == 655360
print(count, "completed tapes checked")
~~~

</details>
