<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Development

You need Python 3.12 or newer, Git and Make. `make help` lists the tasks.

- `make test` runs what CI runs, except the Python style check. For that one, run `ruff check .` and `ruff format --check .`.
- `make publish-check` also asks for what the owner still has to decide.
- `make jpeg` makes the installed copies from the masters. It needs ImageMagick.
- `make measure` compares each copy with its master and writes the page of the sizes. Run it after `make jpeg`. It needs ImageMagick.
- `make sizes` writes `docs/BENCHMARKS.md` again without measuring.
- `make credits` writes `CREDITS.md` from `data/wallpapers.toml`.
- `make overview` draws the picture of the README. It needs ImageMagick.

There is no fuzzing, because no program here reads a file from outside. There are no proofs, because nothing here decides anything.
