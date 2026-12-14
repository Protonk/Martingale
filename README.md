# Martingale

[**the master's tools?**](paper/the-masters-tools.pdf) · [Download the PDF](paper/the-masters-tools.pdf?raw=true) · [Read the manuscript](paper/the-masters-tools.md)

[Contents](paper/the-masters-tools.pdf#page=4) · [Subject index](paper/the-masters-tools.pdf#page=173) · [Inspect an entry or report an error](index/README.md)

> Build two machines on the same tape. One must describe itself; the other must certify the description. Let either go first. What can the first machine settle before the other gets a move?

The book begins with six marks on a ruler. You can know all fifteen distances between them and still have four ways to put the marks back. Which differences can the machine feel? Which ones can it afford to forget?

In [§7](paper/the-masters-tools.md#7-two-presentations-of-the-circuit-language) a program watches for a proof about its own language. The first proof it sees changes what it will do. Assuming ZFC is consistent, the program decides three-colourability on every standard input, yet ZFC can prove neither that its language belongs to $\mathsf P$ nor that it lies outside $\mathsf P$.

**Does that independence transfer to $\mathsf P=\mathsf{NP}$?** This remains open. [§16](paper/the-masters-tools.md#16-the-order-of-the-two-proofs) asks which of two proofs would have to come first. [§31d.6](paper/the-masters-tools.md#31d6-take-away-the-bell) returns to the opening question. If the machine must correct a description whenever it can, what do we learn when it writes back exactly what it received?

[Where the argument stands](STATUS.md) gives the two outstanding implications and the question about proof order. [Sources](SOURCES.md) identifies the editions used. [Checks](CHECKS.md) records what was verified for each calculation, the hypotheses supplied to Lean and the limits of the searches.

The [page readings](editorial/page-readings.md) record where readers got stuck and what changed. The [proof review](editorial/proof-review.md) gives counterexamples, the scope of the Lean proofs and the next formalization targets.

## Reproduction

Reading requires only the PDF. To check a calculation as you come to it, use the printed section number from the repository root.

| Task | Command |
|---|---|
| Locate the finite checks and their source lines | `make calculations` |
| Run just the pairing calculation in §12i.15 | `make check SECTION=12i.15` |
| Locate the Lean declarations and their source lines | `make proofs` |
| Ask Lean for the types, hypotheses and axiom dependencies in §32s | `make proofs SECTION=32s` after `make lean` |

The lists cover different parts of the argument. [Change one path length](CHECKS.md#changing-one-path-length) or [use a theorem in a new proof](CHECKS.md#using-a-lean-theorem) without editing the original.

For the whole edition, use the following commands.

| Command | Result | Requirements |
|---|---|---|
| `make verify` | Check files, local links, PDF targets and pagination | SageMath and Poppler |
| `make check-index` | Read the index back from the book and run the [inspections](index/README.md) | SageMath and Poppler |
| `make check` | Run the finite calculations | SageMath |
| `make lean` | Build the formal development and replay its declarations | Git and Elan, network on first run |
| `make paper` | Typeset the manuscript with its contents and subject index and verify the edition | SageMath, Pandoc, XeLaTeX, DejaVu Sans Mono and Poppler |
| `make sources` | Retrieve and verify the external editions in the manifest | SageMath, curl and network |

`make test` combines verification, the index checks, calculations and Lean. The independent graph censuses have [separate instructions](CHECKS.md#reproducing-the-calculations). The [check workflow](.github/workflows/check.yml) runs on pushes and pull requests.

The manuscript, published PDF and edition checksum live in [paper/](paper). The [index sources and checks](index/README.md) live in `index/`. To publish a fork, set [references/repository](references/repository) to your GitHub `owner/repository` and follow [Updating an edition](SOURCES.md#updating-an-edition).

The manuscript and [author’s texts](paper/components) are by Adam Hyland. The paper credits the individual contributions and sources. See [provenance and reuse](SOURCES.md#provenance-and-reuse).
