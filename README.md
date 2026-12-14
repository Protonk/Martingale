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

Reading requires only the PDF. Run these commands from the repository root.

| Command | Result | Requirements |
|---|---|---|
| `make paper` | Rebuild and verify the book | SageMath, Poppler, Pandoc, XeLaTeX, DejaVu Sans Mono |
| `make verify` | Check files, local links, PDF targets and pagination | SageMath, Poppler |
| `make check-index` | Check the printed index and run the [inspections](index/README.md) | SageMath, Python 3, Poppler |
| `make calculations` | List finite calculations by section and source line | SageMath |
| `make check` | Run the finite calculations | SageMath |
| `make proofs` | List Lean declarations by section and source line | Python 3 |
| `make lean` | Build and replay the Lean proofs | Git, Elan, network on first run |
| `make test` | Run `verify`, `check-index`, `check` and `lean` | As for those four commands |
| `make sources` | Fetch and verify the external editions | SageMath, curl, network |

To check one section, use its printed number. `make check SECTION=12i.15` runs just the pairing calculation. After `make lean`, `make proofs SECTION=32s` prints the types, hypotheses and axiom dependencies for §32s.

See how to [change one path length](CHECKS.md#changing-one-path-length), [reuse a Lean theorem](CHECKS.md#using-a-lean-theorem) or [reproduce the independent graph censuses](CHECKS.md#reproducing-the-calculations). The [check workflow](.github/workflows/check.yml) runs on pushes and pull requests.

The manuscript, published PDF and edition checksum live in [paper/](paper). The [index sources and checks](index/README.md) live in `index/`. To publish a fork, set [references/repository](references/repository) to your GitHub `owner/repository` and follow [Updating an edition](SOURCES.md#updating-an-edition).

The manuscript and [author’s texts](paper/components) are by Adam Hyland. The paper credits the individual contributions and sources. See [provenance and reuse](SOURCES.md#provenance-and-reuse).
