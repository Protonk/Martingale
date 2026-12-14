# The subject index

The [subject index](../paper/the-masters-tools.pdf#page=172) follows *The Holy Spirit*. Within each heading the references follow the order of the text. Each blue number takes you to a page of the same PDF, even offline. In the [separate copy](../output/pdf/the-masters-tools-index.pdf) the same numbers open the [book revision](revision) identified in its PDF title. PDF viewers vary in their handling of external page links.

**A wrong answer in the index can be evidence about the proof.** Start with the [inspection record](inspections.md). It includes checks on two answers before subtraction, several corrections to sources, a mistaken attribution in the first index draft and a pair of letters that change their jobs between consecutive pages.

## Where did this entry come from?

Run these from the repository root. The first four commands use only Python 3.

```sh
python3 index/verify_index.py --trace Receipt
python3 index/verify_index.py --trace r-stage
python3 index/verify_index.py --trace 31d.4
python3 index/verify_index.py --trace p.109
make check-index
```

A trace gives the file and line of the decision, its exact text fragment, the links in both directions and the questions that touch the passage. The trace remains available if the fragment has disappeared. To report an error, give the heading and subheading, the book page and what you were trying to recover. A similar passage that would have given a wrong answer is especially useful.

Each line in [cells](cells) makes one decision. Its five fields are a lasting ID, a section, the heading, the printed distinction and a literal fragment unique within the passage. A leading `!` on an ID excludes the heading at that section. The exact fragment anchors a reading. It can be true of two different claims on a page. Anyone checking a claim must still read the passage.

The files group decisions that can be worked on together. A heading can draw from several files. For instance [receipt.psv](cells/receipt.psv) follows one question across the book. [order.psv](cells/order.psv) holds the distinctions between proof systems, [covers.psv](cells/covers.psv) the graph constructions. Moving an intact record between files leaves the index unchanged.

[Links](links.psv) join individual IDs. A comparison may be worth preserving even if neither proof uses the other. The relation and its reason survive whether or not the link earns a printed *See also*. A link is never inferred from repeated words or propagated through a third entry.

[Reader questions](questions.psv) have their own answer key. Each gives a heading, a question, a right section, one or more competing sections separated by commas and words that should distinguish the answer. The check looks for those words under the printed heading. It requires exactly one destination, on the right page. It cannot judge the wording of a new question. The best time to enter a question and its destinations is before writing the subheading. The [three readers' first choices](inspections.md#where-three-readers-looked-first) record their own search terms and the alternatives they offered.

## What needs another reading?

[Reviewed passages](reviewed.psv) record the IDs examined and two SHA-256 prefixes for each passage. One covers its text. The other covers the local decisions, incident links and both sides of the question key. A new link reopens both ends. A new question also reopens the page it should exclude. A change in pagination alone leaves the decisions intact. The book and the index still have to agree on the new addresses.

1. Try to answer the question on the proposed page and on the nearest wrong page. If an implication is doing work, check each intermediate assertion and its hypotheses. For a borrowed result, locate the actual passage, write down what the source supplies and inspect each place we use it. Record doubts, including unresolved ones, in [inspections.md](inspections.md).
2. Edit the local record, links and question. Keep an existing ID when its meaning survives. On splitting a sense, inspect the incoming links as well as the outgoing ones. For the pilot heading *Receipt*, every section with the word or its plural must be classified, including ordinary speech. Other headings are selective.
3. Run `python3 index/verify_index.py --draft` to test entries and questions even before the next PDF exists. Run `make check-index` to see which readings have changed. Inspect the named differences with `--trace`. For each section actually reread, get its proposed line, for example with `python3 index/verify_index.py --review 12c 31d.4`. Replace just those lines in [reviewed.psv](reviewed.psv) after deciding the questions. There is no command that accepts all changes.
4. Run `make paper` after changing the manuscript or the printed index. It sets the index from the catalogue after the last manuscript page and checks the internal links. Inspect the pages and commit the book with its sources and edition checksum.
5. Set [revision](revision) to that commit with `git rev-parse HEAD > index/revision`. Run `make index`, inspect the separate copy and run `make check-index`. Commit the separate PDF and its revision together. This second step lets the external links name the exact book containing the index.

## Reproduction

`make check-index` uses SageMath, Python 3 and Poppler. It needs neither typesetting software nor the network. In a full checkout it also compares both book files byte for byte with the linked revision. Without the commit history it checks the included files and page destinations locally. The full public check uses the history.

Both copies use the book’s [Pandoc and XeLaTeX typesetter](../scripts/reading_copy.py) and [build tools](../README.md#reproduction). A change to the number of manuscript pages moves the printed folios automatically.

[The printer](print_index.py) lays out entries by heading. [The checker](verify_index.py) reads visible text and link positions back from the PDF using Poppler. It checks the headings, the association of each subheading with its number and link, the order, cross-references, bookmarks, folios and question key. It also looks for the section on the corresponding page of the book PDF. [Damage tests](test_index.py) alter copies, including an exchange of two page numbers and their links that preserves every marginal count. [Selected calculations](inspect_math.py) test the mathematics independently of the typography.

These checks can preserve a mistaken decision faithfully. If an error is found, add a test that fails on the old decision, search for its other uses, and state which conclusions change. The entry for a section records that it was read for indexing. It gives no assurance that all useful headings have been found or that the proof is correct.
