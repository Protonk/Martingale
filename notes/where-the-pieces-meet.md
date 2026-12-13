# Where can the pieces meet?

Suppose the first SAT formula missed after [a long wait](little-room.md) is enormous because it contains an enormous number of little problems. How many variables or clauses do they have to share?

At a nonstandard clock in such a gap, take out as many variables and clauses as you please, provided their **number** fits in the smaller arithmetic. A connected piece larger than a fixed positive power of the original bit length must remain. The solver need never be told which vertices to take out.

There is a converse use for the calculation. Given a witnessed miss that *does* come apart, we can [find a much shorter witnessed miss at the same exponent](#a-descent-at-the-same-clock).

## A bound for a first miss

Use the unchanged search of [§10](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape). Let $F$ be a satisfiable formula of $b$ bits missed at clock $i$, with **every shorter satisfiable string solved at that clock**. Put $B=b+2$. No assumption on the proof enumeration is needed for the bound.

Allow a program to write another satisfiable CNF $G$ from $F$. A second program given $F$ and **any** solution of $G$ must return a solution of $F$. Charge $m$ bits for the two programs and their advice together, in a delimited coding, and allow each computation $B^d$ steps, $d\ge1$. These requirements concern this one input. Taking $G=F$ costs fixed $m,d$.

Make the simple incidence graph of $G$, with one vertex per variable and one per clause position. Join a variable to a clause when it occurs there with either sign. Remove **any** set $S$ of $s$ vertices. Write $M$ for the largest number of vertices in a remaining connected component, zero for the empty graph. This is graph deletion. In particular, removing a variable leaves all its incident clause vertices unless they too are selected.

**Proposition.** For a fixed standard integer $c\ge1$ the following holds in $T=\mathrm{ZFC}$. Put $D=s+M+2$. Then
$$
                 B^i < \big(2^{m+s} B^{d+1}D^i\big)^c.             \tag{1}
$$
In particular,
$$
 i\ge4c(d+1),\qquad m+s\le\frac{i\log_2 B}{4c}
       \quad\Longrightarrow\quad s+M+2>B^{1/(2c)}.                 \tag{2}
$$

The cost in (1) counts $s$ even if specifying the vertices individually would cost $s\log_2 B$ bits or more. The proof has to save those addresses.

## Find enough of the cut

Let $H$ consist of all vertices with degree at least $s+M$. A vertex outside $S$ has at most $s$ neighbours in $S$ and at most $M-1$ outside. Thus $H\subseteq S$. In the empty graph take $H$ empty.

Put back the vertices of $S\setminus H$. Each can touch at most $s+M$ of the former components. Every new component that uses a restored vertex has at most
$$
                        s+s(s+M)M
$$
vertices. The others have at most $M$. So after deleting only $H$ every component has at most $D^3$ vertices.

Given just $G$, try all degree thresholds from zero through one more than the maximum degree. One gives this $H$, even if the desired threshold is larger. We have paid for a polynomial number of choices.

## Put the clauses back

Fix a threshold. Try every assignment to the variable vertices of $H$. Let $J$ be the clauses in $H$ still unsatisfied by that assignment. In each component $P$ of the graph outside $H$, ask one local SAT question for each $A\subseteq J$.

* Satisfy the clauses in $P$ after substituting the fixed variables.
* For each $j\in A$ also satisfy the disjunction of just those literals of $j$ whose variables are in $P$.

An empty required disjunction fails. Fill in any variables that disappear from the local question arbitrarily. Each success records an assignment and the set $A$. This is a promise to cover **at least** $A$. For instance, a piece consisting of one free variable $x$ can contribute $x$ to one clause and $\neg x$ to another. It can cover either one separately. Crediting it with both would lose the calculation.

Start with the empty set. For each successive piece take all unions of a set already reached with one set offered by that piece. Keep one assignment per union. Different pieces use disjoint unfixed variables. Reaching $J$ therefore supplies a solution. Conversely a solution of $G$ gives one branch and one such cover, by choosing a true literal in each clause still owed. A piece with no share of the debt must still solve its own clauses.

For the good threshold there are at most $s$ fixed variables and removed clauses combined. The lists and all the union operations cost $2^{O(s)}$ times a polynomial in the length of $G$. For the local questions discard repeated copies of a literal, renumber variables locally and keep the translation back. There are at most $D^3$ variables and $D^3+s$ clauses in a question. Its encoded length plus two is at most $D^p$ for a fixed standard $p$. Even a clause of $G$ spanning every component contributes only its local literals.

## Which clock pays?

If $D^p\ge B$, (1) already holds with $c\ge p$. Otherwise **all** local questions are shorter than $F$. On the branch coming from a solution, every answer needed for its cover arrives within $D^{pi}$ steps of the same search. We can leave every unsuccessful question running.

Here are the scheduling details. One fixed program on $F$ tries all descriptions of rewrites and decoders, and for each rewrite all degree thresholds. For a threshold it tries the assignments, runs the local searches in parallel, updates the union table, decodes a recovered solution and verifies it on $F$. It needs neither $i$ nor the proposed cut. More explicitly, at stage $u=1,2,\ldots$ try descriptions of length at most $u$, allow $2^u$ steps per rewrite, local search and decoding, and skip thresholds deleting more than $u$ vertices. Do the union calculation with the verified answers so far. The whole stage costs a polynomial in $2^u+B$, including simulation, since the rewrite has length at most $2^u$ and even the largest table tried has at most $2^u$ entries.

Suppose one threshold deletes $h$ vertices and one branch has a cover for which all the required local searches succeed within $U\ge1$ steps each. By the first stage with
$$
                    2^u\ge 2^{m+h}B^d U
$$
a correct trial succeeds. By the [fixed-program simulation](little-room.md#what-all-the-old-answers-cost) there is a standard $c_0\ge1$ for which the original search succeeds within
$$
                      \big(2^{m+h}B^{d+1}U\big)^{c_0}
$$
steps. Take $c=p c_0$, $h\le s$ and $U=D^{pi}$. This gives the right side of (1). The miss makes the inequality strict. For (2), the first two factors after raising to $c$ cost at most $B^{i/4}$ apiece. The last must exceed $B^{i/2}$.

## A descent at the same clock

Now take **any** witnessed miss $(F,w)$ at $i$, with $w$ a satisfying assignment. Use the identity rewrite, with its fixed $m,d$. Suppose $i\ge4c(d+1)$. We can try the following test without the proposed cut $S$.

1. Try every degree threshold with $m+|H|\le i\log_2 B/(4c)$.
2. Use $w$ on the removed variables. For each clause still owed choose its first true literal under $w$ and give the clause to the component containing that variable. This specifies **one question per component**, including those owed no clauses. The restriction of $w$ solves it.
3. Keep the threshold if every one of these questions has bit length $l$ with $(l+2)^{2c_0}\le B$.

**If a threshold passes, one of those questions must be missed at $i$.** Otherwise its cover arrives with $U\le B^{i/(2c_0)}$. The time bound just proved is at most $B^{i/4+i/4+i/2}=B^i$, contradicting the miss. The program in that argument finds a cover by trying all possibilities. It never receives $w$.

Run clock $i$ on the indicated questions and keep a failure together with the projected assignment. Its length plus two is at most $\sqrt B$. There are only polynomially many questions to try. The witness lets us avoid enumerating the subsets of removed clauses in this direction.

In particular a passing threshold is guaranteed if **any** cut has $m+s\le i\log_2 B/(4c)$ and $s+M+2\le B^{1/(2c)}$. The degree argument gives $h\le s$ and the local length bound gives $l+2\le D^p\le B^{1/(2c_0)}$.

This gives the descent asked about in [§33](../paper/the-masters-tools.md#33-testing-a-proposed-state-count) on a restricted class for the unchanged Levin search. The delayed solver of that section can refuse an input solely because of its length. Its refusal gives no lower bound on the time of the original search. And even for the original search we have no guarantee of a passing threshold on every miss.

## Back to the wait

In a countable $N\models R=T+E_+$ let $t$ be the first positive stage and $k_0$ the least working clock. Put $r(-1)=0$, and for $i<k_0$ take $F$ to be the first miss at $i$. As in [the gap criterion](odd-waits.md#what-fits-between-the-two-misses), set
$$
          a=\max\{t,k_0,r(i-1)\},\qquad b=r(i).
$$
Suppose $b>g(a)$ for every standard program $g$ provably total in $T$. Pick any fitting lower arithmetic, containing $a$ and lying below $b$. Call its integers old. Every old integer is less than $\lfloor\log_2 B\rfloor$, since the arithmetic is closed under exponentiation.

Suppose $i$ is nonstandard. Put $X=B^{1/(4c)}$. For **any** rewrite as above in standard polynomial time with old description length, removing any old number of vertices leaves a component with **more than $X$ vertices**. Indeed (2) gives $s+M+2>X^2$. With $s$ old, $s+X+2<X^2$. The names of the vertices can lie outside every lower arithmetic. So can the code of the cut. Only its cardinality has to fit.

The rewrite and decoder can even consult a fixed binary oracle at old addresses, with the table on this finite range coded in $N$. Give them its replies through $\lfloor\log_2 B\rfloor$ as additional advice. This costs $O(\log B)$ bits and polynomial lookup time, still within (2) for nonstandard $i$. The oracle and programs must work for the rewrite and for decoding every solution as above.

## What would suffice for parity?

Fix a standard $d$ large enough to copy the input and the solution. Set $i_*=4c(d+1)$. Restrict attention to waits with $k_0-i$ odd and $i\ge i_*$. The following are equivalent.

1. Some standard $g$ provably total in $T$ satisfies $R\vdash b\le g(a)$ on these waits.
2. For some such $f$, $R$ proves that on each of these waits there exists a rewrite and a cut as above with $m+s\le f(a)$ and $M\le B^{1/(4c)}$.

From 1 take the identity and remove all vertices. Their number is bounded by a fixed polynomial in $b+2$. For the converse, if the bit budget in (2) fails, $\log_2 B<m+s$ since $i\ge4c$. Otherwise $X^2<s+X+2$, so $X<s+3$. In either case a deadline is
$$
                     b\le 2^{f(a)}+(f(a)+3)^{4c}.                 \tag{3}
$$
This conversion takes no algorithm for finding a cut. Even the rewrite can be chosen separately for each first miss. One can also insist on the identity throughout and ask just for a bound on the number of variables and clauses to remove.

For [the parity predictor](odd-waits.md#which-waits-have-to-be-short) we also need the odd waits at the finitely many clocks $i<i_*$. A gap there gives a standard clock working in the lower arithmetic, hence $\mathsf P=\mathsf{NP}$ on standard inputs. We cannot discard that possibility. If ordinary $\mathsf P\ne\mathsf{NP}$, each of those finitely many clocks has an actual finite miss verifiable in $T$, so a constant handles them all.

**What is still missing?** We have no proof that the first positive sign supplies the bound in 2. Nor does a large connected remainder by itself certify a miss. For $n\ge2$ take $n$ clauses on all $n$ variables, negating just variable $j$ in clause $j$. Deleting fewer than $n$ vertices leaves a connected graph on more than $n$ vertices. Setting every variable true solves the formula. What an odd gap at a nonstandard clock would require is that the obstruction survive **every** cheap way of rewriting the problem and recovering the answer.

<details>
<summary>Finite check of the graph bound and the clause calculation</summary>

There are 27 clauses on three named variables when each variable is absent, positive or negative. Allow the empty clause, repeated clauses and isolated variables. For each unordered triple with repetitions and each cut of the six vertices, check the degree argument, and separately use the entire proposed cut to test the union calculation. This gives 233,856 pairs of formulas and cuts. In 1,077 of them the degree test selects a nonempty set. Trying each satisfying assignment gives 680,960 checks of the projection used in the descent. The check enumerates local assignments in place of waiting for the clock. It tests the combinatorics only.

~~~python
from itertools import combinations_with_replacement, product

def subsets(A):
    A = tuple(A)
    return [frozenset(a for a,bit in zip(A,mask) if bit)
            for mask in product((0,1), repeat=len(A))]

V, J = frozenset((1,2,3)), frozenset((4,5,6))
cuts = subsets(V | J)
signs = {X:[frozenset(x*y for x,y in zip(X,v))
            for v in product((-1,1), repeat=len(X))] for X in subsets(V)}

def pieces(adj, cut):
    left = set(adj) - cut
    while left:
        C = {left.pop()}
        todo = list(C)
        while todo:
            Y = adj[todo.pop()] & left
            todo.extend(Y)
            C.update(Y)
            left -= Y
        yield frozenset(C)

def solve(F, H, parts):
    for u in signs[V & H]:
        need = {j for j in J & H if not (F[j] & u)}
        dp = {frozenset():u}
        for P in parts:
            local = {}
            for w in signs[V & P]:
                if all(F[j] & (u | w) for j in J & P):
                    hits = {j for j in need if F[j] & w}
                    for A in subsets(hits):
                        local[A] = w
            dp = {B | A:x | w for B,x in dp.items() for A,w in local.items()}
        if frozenset(need) in dp:
            return dp[frozenset(need)]

clauses = [L for X in subsets(V) for L in signs[X]]
count = marked = projections = 0
for rows in combinations_with_replacement(clauses, 3):
    F = dict(zip(sorted(J), rows))
    witnesses = [u for u in signs[V] if all(L & u for L in rows)]
    adj = {j:{abs(x) for x in F[j]} for j in J}
    adj.update({x:{j for j in J if x in adj[j]} for x in V})
    parts = {S:list(pieces(adj, S)) for S in cuts}
    size = {S:max(map(len, parts[S]), default=0) for S in cuts}
    for S in cuts:
        s, M = len(S), size[S]
        H = frozenset(v for v in adj if len(adj[v]) >= M+s)
        assert H <= S and size[H] <= max(M, s+s*(M+s)*M)
        marked += bool(H)
        w = solve(F, S, parts[S])
        assert (w is not None) == bool(witnesses)
        if witnesses:
            assert w in witnesses
        for u in witnesses:
            fixed = {x for x in u if abs(x) in S}
            owed = {j:min(map(abs,F[j] & u)) for j in J & S if not F[j] & fixed}
            paid = set()
            for P in parts[S]:
                local = {x for x in u if abs(x) in P}
                assert all(F[j] & (fixed | local) for j in J & P)
                share = {j for j in owed if owed[j] in P}
                assert all(F[j] & local for j in share)
                paid |= share
            assert paid == set(owed)
            projections += 1
        count += 1
print(count, marked, projections)
assert (count, marked, projections) == (233856, 1077, 680960)
~~~

</details>
