# Where Adam Hyland’s papers meet in *the master’s tools?*

Borrow the tape from *The Watched Pot* and we can hear the search advance from one refuted candidate to the next. At the first correct candidate it falls silent. Borrow the two ends from *Which Way Is Out?* and we can ask whether one program can tell, for every candidate, if it will ever fail. The two routes meet at (25) in [§16, p. 50](../paper/the-masters-tools.md#16-the-order-of-the-two-proofs).

```mermaid
flowchart LR
    book(["the master's tools?"])
    book --- gap["What did the gates hide?"]
    gap --- alien["Would An Alien Count in Tens? · §3"]
    gap --- silent["One Silent Gate · §3"]
    book --- stop["Does the search stop?"]
    stop --- pot["The Watched Pot · §§3, 9–11"]
    stop --- way["Which Way Is Out? · §16"]
    book --- meet["Did both errors happen together?"]
    meet --- dial["Back Where? · §§6, 12b"]
    meet --- penny["It hath no bottom · §§29–30"]
    book --- act["Who chooses the next move?"]
    act --- repair["What Must Be Put Right · §19"]
    act --- time["Landfall · §32d"]
    book --- path["What does a return tell us?"]
    path --- remember["What a Return Remembers · §§12c, 35"]
    path --- back["There and Back Again · §35"]
    path --- far["How Far Must We Go to Report a Return? · §6"]
```

[Gates](#the-two-gate-papers) · [Proof order](#two-routes-to-25) · [Common errors](#the-dial-the-penny-and-the-common-error) · [The next move](#who-chooses-the-next-move) · [Returns](#three-papers-about-returns)

The [manuscript](../paper/the-masters-tools.md) has 81 PDF links. **Fourteen point to Adam’s work, across eight PDFs and eleven book pages.** The tables give those fourteen links and two more papers cited through Markdown. The passages below the tables trace other uses. Notes and calculation files are omitted.

Book pages refer to the [171-page edition at ef994b1](https://github.com/Protonk/Martingale/blob/ef994b1a3546d1f808787394dde7b87e82275128/paper/the-masters-tools.pdf). Section links open the manuscript. Source pages count from the first page of each PDF. The [edition list](../SOURCES.md) distinguishes *Landfall* the 99-page collection from *Landfall* the nine-page paper.

## The two gate papers

| Paper and source pages | Book | What the paper supplies |
|---|---|---|
| [*Would An Alien Count in Tens?*, p. 3](../references/papers/would-an-alien-count-in-tens.pdf#page=3) and [Appendix A, p. 12](../references/papers/would-an-alien-count-in-tens.pdf#page=12) | [§3 · p. 6](../paper/the-masters-tools.md#3-integer-addresses-and-triangular-gates) | **Given the gap, count the inputs.** Suppose the last two readings to merge differ by a power of an odd prime. The sharp maxima over powers of 3, of 5, and of any fixed larger prime are respectively 10, 8 and 6 inputs reaching one target. If the gap itself must be prime, the maximum over all odd primes is 8. |
| [*One Silent Gate*, pp. 3–5](../references/papers/one-silent-gate.pdf#page=3) | [§3 · p. 6](../paper/the-masters-tools.md#3-integer-addresses-and-triangular-gates) | **Given the record, recover the gap?** Insert a gate at which nobody merges. The same five frames, even with the order and ties in each, admit every gap $243t$ for odd $t\ge123$. |

**Open both papers to page 3.** The same ten slips end at 7381 in both. The last pair is $122,-121$. Four frames force the gap 243. Insert one quiet frame just before the merger and we lose that certainty. On the same book page, reading one more quantity, the sum of the distances after a gate, separates four settings of the ruler.

## Two routes to (25)

| Paper and source pages | Book | What the book does with it |
|---|---|---|
| [*The Watched Pot*, §§2–3 and 5, pp. 2–4](../references/papers/the-watched-pot.pdf#page=2) | [§9 · p. 15](../paper/the-masters-tools.md#9-one-tape-for-all-the-clocks) | In the paper one swap on a halt makes the units digit of $C+(1-C_P)$ test nonhalting in the expansion ending in zeros. In the book the first error of the candidate under test triggers a swap and advances the search. The difference $C_E-C$ is dyadic for finitely many refutations and transcendental for infinitely many. Rationality now tests membership in $\mathsf P$ in (12)–(13). |
| [*The Watched Pot*, §§3 and 5, pp. 3–4](../references/papers/the-watched-pot.pdf#page=3) | [§10 · p. 17](../paper/the-masters-tools.md#10-a-first-passage-on-a-normal-tape) | The spelling $1w10$ locates any word $w$, including its leading zeros. The book brings a distant atom forward on a halt at step $d$. The first prefix with at most a quarter ones then has length $(d+2)2^{d+1}+4$ in (15). The tape stays normal in base two. |
| [*The Watched Pot*, §4, pp. 3–4](../references/papers/the-watched-pot.pdf#page=3) | [§11 · p. 18](../paper/the-masters-tools.md#11-the-two-reductions) | A first passage on one of two tapes reports that its sign came first. Normality of a single real $\xi$ in the corresponding prime base says that this sign did not come first. The first reduction in (16) is equivalent to normality in the positive program’s base. |
| [*Which Way Is Out?*, collected in *Landfall*, pp. 85–86](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=85) | [§16 · p. 50](../paper/the-masters-tools.md#16-the-order-of-the-two-proofs) | Replace the paper’s test for a program halting on its own number with a search for an error against $A$. Every tape leaves $[-r,r]$ at tick $r+1$. Its eventual sign says whether the candidate is correct. By (24) a computable selector of signs for all candidates exists exactly when $L(A)\notin\mathsf P$. |

**Follow the digit.** The first use of *The Watched Pot* comes nine pages before the first link. [§3, p. 6](../paper/the-masters-tools.md#3-integer-addresses-and-triangular-gates) starts the [paper’s atom list, p. 1](../references/papers/the-watched-pot.pdf#page=1) at index zero, giving $a_2(j)=4j+2$ in (4). In [§9a, p. 16](../paper/the-masters-tools.md#9a-when-to-count-the-same-disagreement-again) the digit at $j_d+d$ tells us whether the swap happened. Comparing the signals for $K$ and $L_p$ gives a new real $R$. Its normality in base two says that the two searches both fall silent or both go on signalling. [§16d, p. 55](../paper/the-masters-tools.md#16d-a-proof-that-changes-the-order) reuses that test on two graph deciders built from proof scans.

**Follow the sign.** By [§8a, p. 13](../paper/the-masters-tools.md#8a-the-two-first-signs), if either proof appears, both eventually appear. The two programs in §11 watch the same race. Only the winner halts.

The real $R$ of (13a) and the comparison of selectors for $K$ and SAT in (24) both lead to $\theta\leftrightarrow\sigma$. Proving it in $T$ still requires the two separate directions of (25).

## The dial, the penny and the common error

| Paper and source pages | Book | What the book does with it |
|---|---|---|
| [*Back Where?*, sheets 6 and 8, PDF pp. 6 and 10](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf#page=6) | [§6 · p. 9](../paper/the-masters-tools.md#6-what-reaches-the-receiver) | Starts at marks 3 and 4 sound alike on lap $(6,4,2)$ and different on $(8,2,2)$. Each lap restores the start. A controller can keep ordering the first lap until a program halts. In (8) the records differ at some round exactly when the program halts. |
| [*Back Where?*, sheet 9, PDF p. 12](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf#page=12) | [§12b · p. 21](../paper/the-masters-tools.md#12b-the-weight-of-a-return) | Fix the Rim rule. Twelve steps right and twelve steps up both report a return. Only one walk turns the coin over. The same receipt has count two and signed weight zero. |
| [*It hath no bottom*, p. 2](../references/papers/it-hath-no-bottom.pdf#page=2) and [p. 5](../references/papers/it-hath-no-bottom.pdf#page=5) | [§29 · p. 96](../paper/the-masters-tools.md#29-transport-of-a-graph-error) | Squaring loses the penny’s face. Each advance flips the penny with probability $1/2$. Keeping the dial or drawing afresh changes the chance of finishing on the opposite face. In (36) the parity of two errors loses the common error. Ordinary addition retains it as $2e_0e_1$. |
| [*It hath no bottom*, p. 3](../references/papers/it-hath-no-bottom.pdf#page=3) | [§30 · p. 97](../paper/the-masters-tools.md#30-a-harmonic-payment-on-a-common-error) | The familiar ratio $e^2$ between crossings two integers apart can come entirely from alternating errors. Pay only when both programs err on the same graph. A first missed length $b$ now gives first payment at $2^b$, and positive payment density $\alpha_w$ gives ratio $e^{2/\alpha_w}$ in (37)–(38). |

**Follow the penny.** The foot of p. 2 of *It hath no bottom* sends us back to *Back Where?*, sheets 6a, 6b and 9. The penny we lose by squaring is the coin we could have kept in §12b.

**Two things to follow out of §30.** [§31a, p. 99](../paper/the-masters-tools.md#31a-a-window-that-can-start-anywhere) recovers the payment density even if we let the counting window start anywhere. [§31f, p. 119](../paper/the-masters-tools.md#31f-which-exit-did-they-use) repeats the dial experiment with exits. Sharing one exit gives the rounded joint probability $\lvert E\cap F\rvert/4$. Independent walks always give a rounded quarter. In [§31g, p. 120](../paper/the-masters-tools.md#31g-where-did-the-walker-start), after the change, the exact mean identifies the starting corner. Rounding each group first leaves just the quarter.

## Who chooses the next move?

| Paper and source pages | Book | What the book does with it |
|---|---|---|
| [*What Must Be Put Right*, collected in *Landfall*, pp. 75–76](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=75) | [§19 · p. 59](../paper/the-masters-tools.md#19-colourable-graphs-on-which-a-bounded-move-fails) | Specify the permitted repair. The graph admits a colouring. A player obliged to keep a perfect matching and change at most $k$ edges cannot even leave $M_0$ if $2g>k$. The minimum $2g$ comes from [§18, p. 58](../paper/the-masters-tools.md#18-the-first-change-of-perfect-matching), equation (27). |
| [*Landfall*, nine-page paper, §5, p. 6](../references/papers/landfall.pdf#page=6) | [§32d · p. 125](../paper/the-masters-tools.md#32d-the-time-of-the-first-answer) | A machine reading digits decides for itself when to declare its answer final. In the book that signal gives Bob his move. He never sees Alice’s first answer. How much can he learn from the tick she chose? |

**The price of the tick.** [§32e, p. 126](../paper/the-masters-tools.md#32e-one-reading-of-the-clock) and [§32f, p. 127](../paper/the-masters-tools.md#32f-reading-a-sign-first) finish the calculation. At $a=5$ the expected cost is $21d/4$ either way. At $a=7$ letting Bob see the time raises it from $5d$ to $21d/4$. [§32g, p. 128](../paper/the-masters-tools.md#32g-one-answer) keeps the graph and removes the signal and second question.

## Three papers about returns

The triangle has its own PDF. The book links the other two papers through Markdown. Their PDF page numbers below refer to the 99-page *Landfall*.

| Paper and source | Book | What the book does with it |
|---|---|---|
| [*How Far Must We Go to Report a Return?*, §§2–3, pp. 2–3](../references/papers/report-a-return.pdf#page=2) | [§6 · p. 9](../paper/the-masters-tools.md#6-what-reaches-the-receiver) | Sheet 6 of *Back Where?* gets $6,4,2$ from a harmonic walk. The sides $3,4,5$ give the same payments as excesses $d_a=P-2a$. Keep all three payments and change their order to $6,2,4$. The two starts now tick on different payments. |
| [*What a Return Remembers*, §§2–3](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md#3-stop-before-hearing-the-question) · [PDF pp. 52–54](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=52) | [§12c · p. 22](../paper/the-masters-tools.md#12c-the-closing-matching) | Allow heads ending in 1. Ask for a specified binary place of the continued value before erasure and one bit suffices. Allow the choice of any of $t$ independent positions afterwards and it takes $t$ bits. For a path cover, announcing the closing matching first costs one answer bit. Announcing it afterwards forces the record to distinguish all $m!$ permutations. |
| [*There and Back Again*, §10.3](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#103-a-scale-that-dido-can-miss) · [PDF p. 23, §10.3](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=23) and [*What a Return Remembers*, PDF p. 54](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf#page=54) | [§35 · p. 145](../paper/the-masters-tools.md#35-random-signs-with-a-fixed-return) | One payment short and one long give the right total. The parity of the number of completed divisions tells whether appending 2 raises or lowers the stopped value. Bring both ideas to a binary path. Every legal path closes, yet a transcript of rank $r$ leaves $2^{k-1-r}$ possible sign words. A printed assignment fits at most one of them, giving (42). |

**The same ledger, eight times larger.** In §12c the heads $(2)$ and $(1,1)$ stop at 4 and continue to 3 or 5. Divide the row by eight to get the ledger in *What Must Be Put Right*, p. 75, behind §19. If the stopped value is known, one parity bit tells us which continuation to write. If the order is to correct the magnitude of the change, $1/8$ works in both rows without the bit.

**The triangle becomes a SAT test.** [§38, p. 149](../paper/the-masters-tools.md#38-a-bit-forced-by-the-clauses) measures the three excesses on truth tables. Two stay at $1/2$. The third is the satisfying fraction, so after suppressing verified successes it detects a miss. [§38a, p. 150](../paper/the-masters-tools.md#38a-newtons-method-on-the-return-triangle) takes the triangle back into the plane to ask how precisely the receiver must read the crossing.
