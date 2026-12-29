#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check that every wallpaper is the approved one, has its light and dark side, and names its source.

check.py             what must be true at any time
check.py --publish   also what must be decided before anyone else gets the files

Standard library only.
"""

import hashlib
import struct
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SIDES = ("dark", "light")
DRAWING = ("author", "address", "licence")
SOURCE = ("photo", "author", "site", "published", "address", "original_sha1", "licence", "evidence")


def png_shape(data):
    """Width, height and bits of a PNG in red, green and blue; nothing for any other file."""
    if len(data) < 26 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR" or data[25] != 2:
        return None
    return struct.unpack(">IIB", data[16:25])


def jpeg_shape(data):
    """Width, height and bits of a JPEG with three colours, from its frame header; nothing for any other file."""
    at = 2
    while data[:2] == b"\xff\xd8" and len(data) >= at + 10 and data[at] == 0xFF:
        if data[at + 1] in (0xC0, 0xC2):
            bits, height, width, colours = struct.unpack(">BHHB", data[at + 4 : at + 10])
            return (width, height, bits) if colours == 3 else None
        at += 2 + struct.unpack(">H", data[at + 2 : at + 4])[0]
    return None


# The folder of the masters and of the copies that are installed: how a file ends, and how its head is read.
KINDS = {"wallpapers": ("png", png_shape), "jpeg": ("jpg", jpeg_shape)}


def prints(text):
    """The fingerprint of each file in a SHA256SUMS list."""
    return {name: digest for digest, name in (line.split(maxsplit=1) for line in text.splitlines())}


def picture_faults(folder, facts):
    """Files that are missing, extra, changed or of another shape."""
    ending, shape = KINDS[folder.name]
    wanted = {f"{name}-{side}.{ending}" for name in facts["wallpapers"] for side in SIDES}
    listed = prints((folder / "SHA256SUMS").read_text(encoding="utf-8"))
    found = {path.name for path in folder.iterdir()} - {"SHA256SUMS"}
    for name in sorted(wanted ^ found | wanted ^ set(listed)):
        yield f"{name}: the files, SHA256SUMS and data/wallpapers.toml do not agree"
    for name in sorted(wanted & found & set(listed)):
        data = (folder / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != listed[name]:
            yield f"{name}: not the approved picture"
        if shape(data) != (facts["width"], facts["height"], 8):
            yield f"{name}: not a {ending.upper()} of {facts['width']} by {facts['height']} with 8 bits for each colour"


def source_faults(facts):
    """Every picture needs its author, address and licence; a photo also its fingerprint and the evidence."""
    for name, about in facts["wallpapers"].items():
        needed = DRAWING if about.get("source") else SOURCE  # we drew it, or it is a photo
        if not all(about.get(key) for key in needed):
            yield f"{name}: name the {', '.join(needed)}"
        elif about["licence"] != "CC0-1.0":
            yield f"{name}: only pictures under CC0-1.0 are free worldwide"


def main(args, root=ROOT):
    """Name every fault; an empty answer is a pass."""
    facts = tomllib.loads((root / "data/wallpapers.toml").read_text(encoding="utf-8"))
    found = [fault for folder in KINDS for fault in picture_faults(root / folder, facts)] + [*source_faults(facts)]
    if "--publish" in args and not facts["our_licence"]:
        found.append("our_licence is empty in data/wallpapers.toml: the owner chooses it before the files are shared")
    return "\n".join(found) or None


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
