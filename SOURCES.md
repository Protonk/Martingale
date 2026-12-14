# Sources and editions

The paper cites results at their point of use. These are the editions needed to follow the author's earlier work or reproduce calculations. Each [manifest entry](references/manifest.json) gives the full SHA-256 digest. `make verify` checks the distributed copies offline. `make sources` also downloads every listed public edition without credentials, verifies it and keeps it under `build/sources/`. A changed file fails verification.

## Included papers by Adam Hyland

| Paper | Use in this manuscript | SHA-256 prefix |
|---|---|---|
| [The Watched Pot](references/papers/the-watched-pot.pdf) | §§3, 9–11 use the atom addresses, the sibling exchange and the choice of base. For the first passage in §10 the book exchanges atoms of different widths. | `9e9b2fe4a0a5` |
| [Would An Alien Count in Tens?](references/papers/would-an-alien-count-in-tens.pdf) | §3. Maximum number of inputs reaching one target over powers of a fixed odd prime, p. 3. For prime gaps see Appendix A, p. 12. | `207807eb18e4` |
| [One Silent Gate](references/papers/one-silent-gate.pdf) | Gaps giving the same within-frame order, pp. 3–5 | `3f20c9226ad6` |
| [How Far Must We Go to Report a Return?](references/papers/report-a-return.pdf) ([Markdown source](references/papers/report-a-return.md)) | §6 uses the three excesses and their inverse on pp. 2–3. §§38–38a use the same triangle to test for a miss and measure the resolution needed to see it. | PDF `a9842286735f`, source `3a2a2c43a256` |
| [It hath no bottom](references/papers/it-hath-no-bottom.pdf) | §§29–30. The coin, the repeated dial and harmonic crossings | `bc281a2901f1` |
| [Landfall](references/papers/landfall.pdf) | §32d. The nine-page paper, §5, p. 6, on the choice of when to signal | `529d77adc0a0` |

## Public editions

* [Back Where?](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf) and [What can Dido take home?](https://github.com/Protonk/swirl/blob/3c9f6105b74e753f82a7c1c23510ac1719b11fb7/NOTEBOOK.md) give the observations in §6. [Closing a walk and naming its phase](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/notes/closed-diagrams.md) supplies the signed returns in §12b.
* [What a Return Remembers](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md) and [There and Back Again](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md) supply the earlier choices and continuations in §§12c and 35.
* The [99-page collection](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf) also bears the title *Landfall*. For §16 see “Which Way Is Out?”, pp. 85–86. For §19 see “What Must Be Put Right”, pp. 75–76.
* The manifest also pins the arithmetic and geometry notes, the two November preprints on the permanent, the typesetter and the fourteen imported Lean files. The [turnpike formalization](https://github.com/raresbuhai/ai-papers-lean-turnpike/tree/000e53c01ba30f411022360252ab896b673ecb4a) is cited at its Git revision. Third-party articles remain with their publishers or authors. A DOI identifies a publication and may lead to restricted full text.

Two proofs take hypotheses from OpenAI's [*Schanuel's conjecture*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), December 11, 2026 edition, dated December 9 on the title page. [§16c.1](paper/the-masters-tools.md#16c1-half-past) uses the complete axiomatization in Corollary 1.4. [§38c.1](paper/the-masters-tools.md#38c1-which-goes-first) uses the real case of Theorem 1.1. The checks here do not establish either result of the preprint.

The clock in §26 is defined and evaluated there. Section 28 gives the formulas needed to check the three branches from the student draft *Find the lady*. Neither argument requires access to a separate draft.

## Rebuilding

The release was built with SageMath 10.9, Pandoc 3.12.1, XeTeX 0.999998 from TeX Live 2026, and the four DejaVu Sans Mono faces. Verification used Poppler 26.10.0. A TeX Live installation needs XeLaTeX, the standard Pandoc LaTeX packages and `float`. The Makefile finds `sage` on the path or in the macOS application. Set `SAGE` to override it. It also accepts a local TinyTeX tree under `.tools/TinyTeX/`. The [typesetter](scripts/reading_copy.py) is copied verbatim. [The wrapper](scripts/edition.py) resolves the fonts and the paper's relative links before typesetting.

[Lean 4.33.1](formal/lean-toolchain) uses [the locked package revisions](formal/lake-manifest.json). Elan selects the toolchain in `formal/`. Only the imported dial modules are included. After `make lean`, `./scripts/check-lean.sh --offline` repeats the build and replay with the local cache.

## Updating an edition

The PDF turns relative manuscript links into links to files at a specific GitHub commit. [references/repository](references/repository) supplies the GitHub `owner/repository` and [references/edition](references/edition) supplies the full commit ID. The build reads both from the checkout, even without a Git remote. Citations to external editions keep their original URLs.

To publish a fork, put its `owner/repository` in `references/repository`. Use the existing evidence commit if your fork contains it and the evidence is unchanged. Otherwise commit the evidence first and run `git rev-parse HEAD > references/edition`. Make sure readers can reach that commit in the named repository.

Run `make paper` and `make check-index`. Commit the settings with the manuscript, PDF and `paper/edition.sha256`. Ordinary prose revisions need no change of evidence. When changing an imported source, record the new revision and SHA-256 in the manifest and run `make sources`.

## Provenance and reuse

The manuscript, author’s texts, calculations and proof development were extracted from the author's working revision `46c652004073b6d53fc74ad1e406bb68db220571`. Martingale has its own history. The earlier revision is recorded for provenance. All required files are here or identified by public revision.

The original software [license](LICENSE) is retained. The paper credits quoted material and third-party works to their respective authors. [Fable’s calculations](references/calculations) preserve the exploratory reports with the limitations recorded in [CHECKS.md](CHECKS.md).
