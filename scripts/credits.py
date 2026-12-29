#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Make CREDITS.md from data/wallpapers.toml, so that every photographer is named, and only once by hand.

credits.py           fail when CREDITS.md is not what the list says
credits.py --write   write it

Standard library only.
"""

import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEAD = """<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->
<!-- Made by `make credits` from data/wallpapers.toml. Change that file, not this one. -->

# Credits

Thank you to the photographers who gave these photos to everyone.

| Wallpaper | Photo | Photographer | Published | Licence | Proof |
| :--- | :--- | :--- | :--- | :--- | :--- |
"""
FOOT = """
Every photo was published under [CC0 1.0](LICENSES/CC0-1.0.txt), which asks for no credit. We name the photographers because the work is theirs. We cropped and coloured each photo. The photographers have no part in Beonux and do not endorse it.

The proof is a copy of the page or of the site's terms, kept by the Internet Archive.
"""


def link(text, address):
    """A link, or the text alone when there is no address. Brackets in an address would end the link early."""
    return f"[{text}]({address.replace('(', '%28').replace(')', '%29')})" if address else text


def row(about):
    """One line of the table; a picture that we drew has no photographer."""
    if "source" in about:
        drawn = f"None: {about['source'].lower()}, by {link(about['author'], about.get('author_page'))}"
        return f"| {about['title']} | {drawn} | | | CC0 1.0 | |"
    proof = [link("terms", about["evidence"]), *([link("photo", about["archived"])] if "archived" in about else [])]
    photographer = link(about["author"], about.get("author_page"))
    photo = link(about["photo"], about["address"])
    published = f"{about['published']}, {about['site']}"
    return f"| {about['title']} | {photo} | {photographer} | {published} | CC0 1.0 | {', '.join(proof)} |"


def page(facts):
    """The whole of CREDITS.md."""
    return HEAD + "".join(f"{row(about)}\n" for about in facts["wallpapers"].values()) + FOOT


def main(args, root=ROOT):
    """Write the page, or say that it is out of date."""
    text = page(tomllib.loads((root / "data/wallpapers.toml").read_text(encoding="utf-8")))
    file = root / "CREDITS.md"
    if "--write" in args:
        file.write_text(text, encoding="utf-8")
    elif not file.is_file() or file.read_text(encoding="utf-8") != text:
        return "CREDITS.md is not what data/wallpapers.toml says: run make credits"
    return None


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
