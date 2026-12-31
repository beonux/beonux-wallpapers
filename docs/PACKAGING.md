<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Packaging beonux-wallpapers

Nothing is released yet. The names below are those that a release will have.

## What a release has

| File | What it is |
| :--- | :--- |
| `beonux-wallpapers-VERSION.tar.gz` | The source with the PNG masters, as Git has it at the tag |
| `beonux-wallpapers-VERSION-pictures.tar.gz` | The finished pictures with their licences and credits, in the folders of a Linux system |
| `beonux-wallpapers-VERSION.spdx.json`, `.cdx.json` | The list of parts, in the two usual forms |
| `SHA256SUMS` | The checksums of the files above |

[Check who signed it](VERIFYING.md) says how to compare the files with the tag and the signature.

## How it is made

`make release` rehearses the whole way on your computer, and sends nothing. It packs the last commit, unpacks it in an empty folder and runs `make install DESTDIR=result` there. It does this twice, and stops when one byte differs. So the source is complete, and the same commit gives the same files.

A signed tag starts the same program on GitHub. It makes a draft, and the owner publishes it. Two steps run only then, so a rehearsal cannot show them: the signature that says who built the files, and the draft itself.

## Taking it away

No target of the Makefile removes an installation. `/usr/share/beonux/wallpapers` also holds pictures of the system, so nothing may delete that folder. A package manager knows its own files. For a copy made with `make install`, [the manual](USER-MANUAL.md#remove-them) has a command that names each file.

## On Arch Linux

[PKGBUILD](../PKGBUILD) makes a package of this folder with `makepkg`. CI does that for every push in a clean Arch Linux: it installs the package, compares every picture, and takes it away again. `make check` holds its version. [Decision 4](adr/0004-one-recipe-and-an-archive.md) says why there is no recipe for another system.
