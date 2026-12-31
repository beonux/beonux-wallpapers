<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Development

You need Python 3.12 or newer, Git and Make. `make help` lists the tasks.

- `make test` runs the checks, a trial installation and every test. CI runs three things more:
  - the Python style check: `ruff check .` and `ruff format --check .`;
  - `make licences`, which needs `reuse`;
  - the package in a clean Arch Linux, built and installed with Docker. `.github/workflows/ci.yml` has the command.
- `make publish-check` also asks for what the owner still has to decide.
- `make jpeg` makes the installed copies from the masters. It needs ImageMagick.
- `make measure` compares each copy with its master and writes the page of the sizes. Run it after `make jpeg`. It needs ImageMagick.
- `make sizes` writes `docs/BENCHMARKS.md` again without measuring.
- `make credits` writes `CREDITS.md` from `data/wallpapers.toml`.
- `make overview` draws the picture of the README. It needs ImageMagick.
- `make release` makes every file of a release twice and compares. It sends nothing.

The check reads the head of each picture, so `fuzz/` tries random files against it. `make test` plays the kept ones again. New random files are tried only after the first merge, when ClusterFuzzLite starts. There are no proofs, because nothing here decides anything.

## What the checks cover

The checks run on Ubuntu alone. The repository holds pictures, and Beonux, which installs them, is a Linux system. The pictures themselves are the same on every computer.

## In a container

An editor that knows dev containers opens this repository with everything that `make test` needs. The image is Ubuntu 26.04, held by its checksum, and CI builds and uses it.
