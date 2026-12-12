# The size of the first deciding proof

This is a working note on [§§22j–22k](../paper/the-masters-tools.md#22j-one-transposition), following Fable’s reply. The hypothesis is still open for $\sigma=(\mathsf P=\mathsf{NP})$.

Use the ordinary proof predicates. Let $G$ be a fixed finite fragment of $T=\mathrm{ZFC}$ strong enough for the elementary proof and program manipulations below. Write $\mathrm{LC}(p)$ for the bounded test that $p$ is the least code of a contradiction proof in $T$. Let $D_G(x)$ test whether $x$ is a $G$-proof of either sign of $\sigma$. In $S=T+\neg\operatorname{Con}(T)$ write $d$ for the unique $p$ with $\mathrm{LC}(p)$.

Assume $S\vdash\exists x\,D_G(x)$. For some finite $T_0\subseteq T$ the search

$$
 f(p)=\mu x\,[\neg\mathrm{LC}(p)\lor D_G(x)]
$$

is provably total in $T_0$. Indeed, take the axioms used in a proof of the hypothesis after discharging $\neg\operatorname{Con}(T)$, together with the arithmetic needed for search. Thus a larger finite fragment containing $G\cup T_0$ can prove totality of a bound for its own deciding proof. If proof encodings change on inclusion, compose with the elementary proof translation.

For the **same** $G$ the following are equivalent.

1. Some program $b$ provably total in $G$ satisfies $S\vdash\exists x\le b(d)\,D_G(x)$.
2. Some $\Pi_1$ sentence $\beta$ provable in $T$ satisfies $G+\beta+\neg\operatorname{Con}(T)\vdash\exists x\,D_G(x)$.

For $1\Rightarrow2$ let $\beta$ say that for all $p,y$ and computation records $u$, if $\mathrm{LC}(p)$ and $u$ certifies $b(p)=y$, then $\exists x\le y\,D_G(x)$. This is $\Pi_1$. The theory $T$ proves it by cases on consistency. The fragment $G$ proves termination of $b$ and can use $\beta$ at the least contradiction proof.

For $2\Rightarrow1$ write $\beta=\forall z\,R(z)$ with bounded $R$. Search for the least $y$ satisfying

$$
 \neg\mathrm{LC}(p)\lor\neg R(y)\lor D_G(y).
$$

The second condition proves totality of this search in $G$ by cases on $\beta$. In $S$, at $p=d$, only the last disjunct can hold. Proof codes and proof lengths can be interchanged here by bounding the finitely many strings of a given length in the chosen coding.

The step of adjoining $T_0$ only applies **after** a decision in a fixed fragment has been proved in $S$. It supplies no initial fragment for $\sigma$. The long-delay construction in §22k uses a sentence chosen after $G$ is fixed.
