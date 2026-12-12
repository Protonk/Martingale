# How Far Must We Go to Report a Return?
*A triangle, two observers, one clock*

## 1. The experiment

Take three distinct, noncollinear points \(A,B,C\) in the Euclidean plane. Let signals travel at a constant speed \(v>0\).

Alice stands at \(A\) with a clock. Dido stands at \(C\), without one. At \(B\) is a passive relay. Assume ideal transmission with no processing delay.

Alice simultaneously sends identical signals along two routes:

\[
A\longrightarrow C,
\qquad
A\longrightarrow B\longrightarrow C.
\]

Dido returns each signal immediately along \(C\to A\).

Alice records the return times:

\[
T_0=\frac{2|AC|}{v},
\qquad
T_1=\frac{|AB|+|BC|+|CA|}{v}.
\]

The difference is

\[
\boxed{
\Delta T
=\frac{|AB|+|BC|-|AC|}{v}>0.
}
\]

The inequality is strict because the three points are not collinear.

**One clock suffices to distinguish the two returns.** No synchronization between Alice and Dido is required. Indeed, Alice need only distinguish which return arrives first; she need not know the precise travel times.

One route goes out and back. The other completes a circuit of the triangle.

## 2. Three delays

Consider the triangle with side lengths

\[
|AB|=3,\qquad |BC|=4,\qquad |CA|=5.
\]

Take \(v=1\). The direct round trip between \(A\) and \(C\) takes ten ticks; the circuit through \(B\) takes twelve. The excess is two.

Repeat the experiment with the sender and receiver assigned to each of the three pairs of vertices, using the remaining vertex as relay.

| Endpoints | Direct route | Indirect route | Excess |
|---|---:|---:|---:|
| \(A,B\) | 3 | 5 + 4 | 6 |
| \(B,C\) | 4 | 3 + 5 | 4 |
| \(A,C\) | 5 | 3 + 4 | 2 |

The three excesses are

\[
\boxed{6,\ 4,\ 2.}
\]

Their sum is twelve, exactly the perimeter of the triangle.

In general, write the three side lengths as \(a,b,c\), their perimeter as \(P=a+b+c\), and their three indirect-route excess lengths as \(d_a,d_b,d_c\). Then

\[
d_a=P-2a,\qquad
d_b=P-2b,\qquad
d_c=P-2c.
\]

Consequently,

\[
d_a+d_b+d_c=P,
\]

and

\[
\boxed{
a=\frac{d_b+d_c}{2},
}
\]

with analogous expressions for \(b\) and \(c\).

The differences between direct and indirect routes determine the triangle's side lengths. The clock measures these differences as times; recovering absolute lengths also requires the signal speed.

Conversely, every triple of positive excess lengths gives a nondegenerate triangle, since the reconstructed sides satisfy \(b+c-a=d_a>0\) and the two cyclic inequalities. If side \(c\) is fixed at length \(L\), then \(d_a+d_b=2L\).

## 3. No universal minimum

Fix the endpoints \(A\) and \(C\), separated by distance \(L>0\). Place

\[
A=(0,0),\qquad C=(L,0),
\]

and choose

\[
B=(t,\varepsilon),
\qquad 0<t<L,\quad \varepsilon>0.
\]

The return-time difference is

\[
\Delta T(\varepsilon)
=
\frac{
\sqrt{t^2+\varepsilon^2}
+
\sqrt{(L-t)^2+\varepsilon^2}
-L
}{v}.
\]

For every \(\varepsilon>0\),

\[
\Delta T(\varepsilon)>0.
\]

Yet

\[
\boxed{
\lim_{\varepsilon\to0^+}\Delta T(\varepsilon)=0.
}
\]

Thus, even with fixed endpoints and a fixed signal speed,

\[
\boxed{
\inf_{B\notin AC}\Delta T=0.
}
\]

There is no universal positive minimum excess distance, nor any corresponding minimum difference in return times.

Each nondegenerate triangle supplies a strictly positive distinction. The collection of all such triangles supplies no uniform positive separation.

A clock with perfect resolution distinguishes every instance. For any fixed temporal resolution \(\tau>0\), however, there exists a nondegenerate triangle with

\[
0<\Delta T<\tau.
\]

Hence no fixed resolution suffices for a uniformly reliable, single-shot timing distinction across the entire family.

This is not an undecidability theorem. It separates the existence of an exact distinction from the existence of a uniform observational margin.

## 4. Three kinds of loop

The geometry suggests two other constructions, already encountered in *Back Where?*.

**A Wilson loop.** Assign each directed edge a value in \(\{+1,-1\}\), using the same value in either direction. For a closed walk \(\gamma\), form

\[
W(\gamma)=\prod_{e\in\gamma}\sigma_e.
\]

This records whether an even or odd number of sign reversals occurred along the circuit. Under the usual vertex sign changes, the product is invariant.

In the toroidal construction of *Back Where?*, two rules agree on every small contractible square yet disagree on a circuit that winds around the torus. The local records do not determine the global result.

**A Feynman loop.** At the three vertices of a triangular diagram, prescribe external momenta and impose conservation. Once the consistency condition holds, an internal circulation remains free. Choosing one internal momentum determines the other two; a loop contribution integrates over the possible choices.

The closed diagram therefore retains a degree of freedom that its external constraints do not determine.

**A timed return.** Our triangle instead assigns lengths to routes. The quantity measured is the excess travel time between two paths with the same endpoints, returned to one clock.

These are different mathematical constructions. A Wilson-loop product is not a travel-time difference, and a Feynman loop integral is not a physical signal traversing the diagram. Nevertheless, all three make it possible to ask what a closed circuit preserves, what it leaves undetermined, and what additional observation can distinguish its alternatives.

## 5. What does a return report?

There are three distinct questions.

1. **Has the signal returned?** Alice's reception establishes this, given the transmission protocol.

2. **Which route did it take?** Under the stated assumptions, the relative arrival times distinguish the direct route from the detour.

3. **Does the report identify every part of the history?** Not necessarily. *Back Where?* supplies closed walks whose different hidden starting states produce identical listener records, even after an arithmetically guaranteed return.

The triangle supplies a particularly simple case in which additional information resolves a distinction. It does not guarantee that every distinction can be resolved by travelling farther, or by repeating a circuit.

The amount of travel and the information obtained from that travel are separate quantities.

## 6. Result

We have constructed a finite, exact experiment using three noncollinear points, two observers, and one clock.

It establishes:

- A strict difference in travel times between direct and indirect routes.
- A reconstruction of triangle geometry from three such differences.
- The absence of a universal positive lower bound on the difference, even with fixed endpoints.
- The distinction between a completed circuit and an informative report of that circuit.

The first three statements follow from elementary Euclidean geometry. The fourth concerns what the observers are permitted to measure and retain.

The construction invites a sharper question:

**What information must a returning signal carry for an observer to distinguish its history, and can that requirement be bounded uniformly over the machines under consideration?**

The triangle answers the first part for one small family of histories. Its vanishing delay margin shows why the second part is a different mathematical problem.

---

*Companion: Back Where?, especially sheets 6b, 8a, and 9, for the distinction between a closed walk, its listener record, loop momentum, and a \(\mathbb Z_2\) Wilson loop.*