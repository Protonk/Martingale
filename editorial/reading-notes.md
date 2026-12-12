# A reading of *the master's tools?*

Manuscript `4046ceb` · [All 115 first impressions](first-impressions.md)

Each Sol reader had one numbered section and, where needed, a short account of earlier notation. Eighteen chose “clear”, 97 “effortful but readable”, and none “lost”. Two Astra coordinators checked the pauses against the surrounding pages. These are individual readings of the Markdown. A reader could follow the calculation and still give the result a wider scope than it has.

### Where the scope matters

**§44, after (50).** The reader could reproduce the bound and still could not see what it buys towards (49). The preceding page gives a useful test of the distinction. I would insert the following.

> Take $n=k^2$ and $m\ge m_0$ as in §43. For large $k$ choose $U$ with $w(U)>0$. In any accepting trace on $K_U$ choose a leaf $\neg x_e$. Inserting $e$ destroys that trace. Yet §43 gives $a_m(K_U+e)=1$, since $q(k-1)\le 2$. Thus every accepting trace can be destroyed by one insertion, although every one-edge enlargement is accepted.

**§22j.** The reader took completeness proved in $T$ to include actual completeness. Just before (30l) distinguish the two requirements on the self-referential enumeration.

> The first requirement is a proof in $T$ that each proof is eventually emitted. We shall also ask separately whether every standard proof is emitted after a standard number of steps.

In §22f the first “Apply §22e” can be made exact with “This is condition 2 of §22e for $D=\neg\sigma$, with the same $N$ for all $e$.” In §22k the trace may be nonstandard. Write “In $S$ the completed trace supplies a $G$-proof of the corresponding sign of $D$.”

**§§32s–t.** The §32s reader called the result an equivalence. The reverse implication requires a finer estimate. Begin that direction with “For the converse we use the relative error $\alpha=\varepsilon/(2n+2)$ on every prefix count.” The padding hypothesis in §32t then has a job. There, distinguish the traversal establishing $\mathsf P=\mathsf{NP}$ from the prefix searches which use it. Accept as soon as the width exceeds $p+1$. Otherwise finish the tree and round the padded count as in §32r.

**§41.** Replace “an error of the required kind” with the outstanding assertion. “Given a first-positive trace, we still have to prove in $T$ that every ordinary polynomially clocked SAT searcher misses some satisfiable formula.”

### Where a definition would suffice

* **§6.** “Each visit to 0 after departure gives a tick, including a visit on the last step of a payment. Each payment ends with an acknowledgement, home at 0 and away elsewhere. These are the only reports.”
* **§12c.** From *What a Return Remembers*, §§2–3, put $H_a(t)=(2-t)/2^a$ and compose in head order to obtain $H_h$. The stopped and appended integers are $2^{S+1}H_h(0)$ and $2^{S+1}H_h(1/2)$. Their difference now follows from the slope.
* **§§12i.4–7.** At the first use of $XPB=0$ write $(PB)_{i,*}=B_{t_i,*}$ for the far endpoint $t_i$ matched to $i$. An ordinary intermediate vertex equates its two neighbours’ rows. Three equal nonzero rows would give their common predecessor three outgoing arcs. In §12i.10 replace “the two sets” with “the vertex sets incident to $X$ and $B$”.
* **§28.** “At $r=-1,\ p=q=0$ put the two jacks at $-1,1$ and the queen at infinity. Keeping $p=q=0$, take $r=-e^{2\pi i v}$, $0\le v\le1$. The roots $\pm e^{\pi i v}$ exchange places while infinity remains fixed.” After the second exchange is defined, give the outcomes. The penny loop first leaves the queen in the middle slot. The reverse order leaves her in the first.
* **§38a.** Give the point $(1/2,\sec(\pi/n)-1)$ for odd $n$ before computing the intercept. The reader followed both Newton iterations and stumbled on the unnamed geometry of the strip.
* **§49.** Put the permission to query any subset of the original labels in the opening paragraph. A label discarded in one trial is available for an exchange. This is the change from §48 on which the recovery in §50 depends.

### What I would leave alone

The initial silence in §7 protects the examples used in §11. The two-exception proof in §12i.5 ends on the next page. The argument for disclosing the signal time in §32d follows in §32e. Keep those continuations. Separately, the game definition should specify Bob’s two legal extensions if those are his only moves. The reader of §50 recovered both the probabilistic result and the open question about a uniform construction.
