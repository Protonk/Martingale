# Working on Martingale

By default, work directly on `main` and build on the commits already there. After verifying and committing changes on `main`, push them with `git push origin main` unless the user asks to keep them local.

Read [STATUS.md](STATUS.md) before continuing the argument. Start with §§7–8a, 16, 22 and 22j–22k for proof order, §§32d–32g for the clock game, or §§43–44 for the distinction between a lost computation and a lost answer. Use [CHECKS.md](CHECKS.md) to see which claims have been checked and which are hypotheses.

The [Markdown manuscript](paper/the-masters-tools.md) is authoritative. Its PDF is generated. Each numbered section occupies a page. Keep the title, byline, author's lean, epigraphs and author’s own passages intact unless asked to change them. Write the mathematics for a colleague, with the calculation on the page. Keep the existing inline citations and give page or theorem numbers where useful. The sources under `paper/components/` preserve the supplied pieces and are not assembled at build time.

Distinguish a statement about all standard inputs from a proof in a specified theory. In arguments about search, fix the enumeration, its receiver and what counts as a step. In games specify which information is available before each choice and who imposed any obligation to act. Record the strongest conclusion actually obtained. The two directions of (25) are still separate problems.

Use `sage -python` for calculations. `make check` runs the main suite. Use `make paper` after editing the manuscript, inspect the affected pages, then commit the source, PDF and `paper/edition.sha256` together. Use `make lean` after formal edits. Keep the pinned dial modules unchanged unless intentionally updating their source. Record any change to the evidence revision as described in [SOURCES.md](SOURCES.md). All commands run here without other project checkouts.

The [115 first impressions](editorial/first-impressions.md) concern an earlier draft. The [editorial notes](editorial/reading-notes.md) predate the repairs. Treat the [search reports](references/calculations) as research records, including errors and superseded claims. Check a proposed extension against the current text. Update the status with the exact open step when pausing.
