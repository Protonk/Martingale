# Martingale

[**the master's tools?**](paper/the-masters-tools.pdf) · [Download the PDF](https://raw.githubusercontent.com/Protonk/Martingale/main/paper/the-masters-tools.pdf) · [Read the manuscript](paper/the-masters-tools.md)

A circuit writes a description of itself. Which choices of its settings can reproduce the description from which it was built? The paper begins with six marks on an integer ruler. It asks how much a calculation may forget about the order of its steps.

Under consistency of ZFC, §7 gives a program that decides three-colourability on every standard input while the polynomial-time decidability of its language is independent of ZFC. Whether this independence transfers to the ordinary statement $\mathsf P=\mathsf{NP}$ is open.

[Where the argument stands](STATUS.md) gives the two outstanding implications and the question about proof order. [Sources](SOURCES.md) identifies the editions used. [Checks](CHECKS.md) records what was verified for each calculation, the hypotheses supplied to Lean and the limits of the searches.

## Reproduction

Reading requires only the PDF. Run these commands from the repository root for the parts you want to check.

| Command | Result | Requirements |
|---|---|---|
| `make verify` | Check files, local links, PDF targets and pagination | SageMath and Poppler |
| `make check` | Run the finite calculations | SageMath |
| `make lean` | Build the formal development and replay its declarations | Git and Elan, network on first run |
| `make paper` | Typeset the Markdown and verify the edition | SageMath, Pandoc, XeLaTeX, DejaVu Sans Mono and Poppler |
| `make sources` | Retrieve and verify the external editions in the manifest | SageMath, curl and network |

`make test` combines verification, calculations and Lean. The independent graph censuses have [separate instructions](CHECKS.md#reproducing-the-calculations). The [public checks](https://github.com/Protonk/Martingale/actions) run on pushes and pull requests.

The manuscript and [author’s texts](paper/components) are by Adam Hyland. The paper credits the individual contributions and sources. See [provenance and reuse](SOURCES.md#provenance-and-reuse).
