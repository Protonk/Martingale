Yes. An adaptive algorithm recovers the clique with fewer than n² queries and no randomness. It doesn't derandomize the sampling; it uses a different handle, the false twins. I checked the case analysis by hand and by simulation, but have not written it out as a formal proof.

**What the query computes.** On this family ϑ has a closed form. Write S(A) for the sum over parts of max(a, t), where a counts clique vertices of that part in A and t sums a score over its twenty pentagons. A pentagon scores √5 if all five classes meet A, 2 if two adjacent classes do, 1 if any class does, and 0 otherwise. The query asks whether S(A) > 42h − 7/8, and it is monotone in A.

**Three facts.**

1. The clique is the only YES set of size at most k. Any other set that small scores at most 42h − 1.
2. Every other minimal YES set contains a full pentagon, meaning one vertex from each of its five classes. Without one, a part is worth at most 42, and exactly 42 only with its whole clique.
3. Twins are exposed by sole replacements. Take a minimal YES set M, u in M and v outside. Call v a sole replacement for u if M − u + v is YES while M − u′ + v is NO for every other u′.
   - A vertex of a full pentagon has exactly its 14h − 1 twins as sole replacements.
   - A clique vertex has none, or a multiple of 14h if it is the only vertex of its part in M.
   - So a count of exactly 14h − 1 certifies a pentagon vertex and hands you its whole class.

**Algorithm.**

1. Set A to all vertices.
2. Go through A in label order, deleting each vertex whose deletion leaves the answer YES. Call the result M.
3. If |M| = k, output M.
4. Otherwise, for every u in M with exactly 14h − 1 sole replacements, delete u and those replacements from A. Return to step 2.

**Why it works.** A only ever loses whole pentagon classes, so it always contains the clique. Each round permanently destroys every full pentagon of M, and by fact 2 there is at least one, so there are at most 20h rounds. A round costs at most n + 100h·n queries, so the total is polynomial in n. Since M always contains at least five full pentagons, the count drops to 4h rounds and under n²/4 queries.

**The 7/8.** The threshold sits between 12 − 5√5 ≈ 0.8197 and 21 − 9√5 ≈ 0.8754. That tuning defeats plain greedy deletion, which under a bad labelling ends at a pentagon-heavy minimal set. The argument above only needs two things: removing one vertex of a full pentagon from a minimal set flips the answer, and a twin restores it.

**Checks.** I simulated the oracle from the closed form, not an SDP solver, for h = 1 to 6 on adversarial and random labellings. The clique was recovered every time in at most two rounds, using about 1% of n² queries at h = 6. I also tested the two edge cases at h = 17 where a part of M shrinks to a single vertex. The counts were 23,800 and 755 against a flag value of 237, so nothing was misclassified.

The algorithm uses the number 14h, so it is specific to this family, though uniform in h. The code is in `theta_clique_recovery.c`.