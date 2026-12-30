<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# beonux-wallpapers: instructions for agents

This repository holds the finished Beonux wallpapers. It exists so that every image, package and website uses the same approved files.

1. **Pictures change only with the owner's approval.** Never crop, recolour, compress or replace one to solve a problem elsewhere. A new picture needs a new version and a new line in `wallpapers/SHA256SUMS`; then `make jpeg` makes its copy and `make measure` compares the two. Its photographer goes into `data/wallpapers.toml`, and `make credits` writes the credits.
2. **Every photo is free worldwide.** Only CC0 photos, without logos. `data/wallpapers.toml` names the photographer, the address and the evidence.
3. **Work stays on `feat/v0.0.1`** until the owner says otherwise. Versions go up by `0.0.1`.
4. **One command checks a change:** `make test`. Run `make publish-check` before anything is shared.
