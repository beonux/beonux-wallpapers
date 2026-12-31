<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# What could go wrong, and what stops it

This repository gives away pictures. It has no server and no program that runs on a person's computer. So the question is one: is the picture that arrives the one that we approved, and may you use it?

| What could happen | What stops it | Where to see it |
| :--- | :--- | :--- |
| Someone changes a picture | Each file has its checksum in `SHA256SUMS`, and `make check` compares all of them | `scripts/check.py` |
| Someone changes the picture and the list together | The change is a signed commit that the owner reads. [Check who signed it](VERIFYING.md) shows how to do the same | `KEYS.asc` |
| A picture belongs to somebody else | Only CC0 is allowed, with the photographer, the address and the evidence. `make check` stops at a picture without them | `data/wallpapers.toml` |
| A picture tells something about a person | The owner looks at each one before it is approved. The copies carry no data about the camera or the place | `make jpeg` |
| A damaged file harms the program that reads it | Our check reads only the head of a file, and random files are tried against it | `fuzz/` |
| A tool of the build is replaced | Each action and each package is fixed to a commit or a checksum | `docs/DEPENDENCIES.md` |
| The files of a release are not those of the source | They are made twice from the packed source and compared, and GitHub signs who built them | `scripts/release.py` |

## What this does not cover

The program that shows a wallpaper reads the whole picture. A fault in that program is not ours, and it reaches you with the updates of your system. We have not asked anybody from outside to test this repository.

Something wrong? [SECURITY.md](../SECURITY.md) says how to tell us in private.
