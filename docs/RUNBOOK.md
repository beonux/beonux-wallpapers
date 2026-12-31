<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# When something needs doing

## A new wallpaper

1. The owner approves the picture by eye, in both its forms.
2. Put the PNG masters into `wallpapers/`, and their checksums into `wallpapers/SHA256SUMS`.
3. Add the photographer, the address and the evidence to `data/wallpapers.toml`.
4. Run `make jpeg`, `make measure`, `make credits` and `make test`.

## A picture has to go

A photographer may object, or a picture may turn out not to be free.

1. Take its files, its lines in both `SHA256SUMS` and its entry in `data/wallpapers.toml` out in one commit.
2. Release the next version at once. A published release is never changed.
3. Open an issue in beonux-core and in beonux-settings: the system carries the pictures, and Settings names the photographers.

## `make check` says "not the approved picture"

The file and its checksum differ. Never write the new checksum down to get rid of the message. Bring the file back with `git checkout`, and find out what changed it.

## A release

1. `make release` makes every file twice and compares. It sends nothing.
2. `make publish-check` names what the owner still has to decide.
3. The owner signs the tag. GitHub makes a draft, and the owner publishes it.
