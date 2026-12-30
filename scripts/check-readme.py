# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Check the README without the internet: headings of README-TEMPLATE.md, links, and pictures."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = """Contents
Install
Requirements
Quick Start
The beonux-wallpapers ecosystem
Capabilities at a glance
Ecosystem comparison
Benchmarks
Features
Configuration
Examples
When not to use beonux-wallpapers
Development
Security
Documentation
Stability guarantees
License""".splitlines()
PICTURES = ("https://cloudcdn.pro/", "https://img.shields.io/")


def lost(text):
    """Links that lead nowhere in this repository."""
    titles = re.findall(r"^#+ (.+)$", text, re.M)
    anchors = {"#" + re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-") for title in titles}
    for link in re.findall(r'(?:\]\(|href=")([^")]+)', text):
        if link.startswith("https://") or link in anchors:
            continue
        if link.startswith("#") or not (ROOT / link.partition("#")[0]).exists():
            yield f"README.md: no such target as {link}"


def faults(text):
    """Everything wrong with this README."""
    found = list(lost(text))
    if re.findall(r"^## (.+)$", text, re.M) != EXPECTED:
        found.append("README.md: headings are not in the order of README-TEMPLATE.md")
    if re.search(r"{{[A-Z0-9_]+}}", text):
        found.append("README.md: a field of the template is not filled in")
    pictures = re.findall(r'<img src="([^"]+)" alt="[^"]+"', text)
    if len(pictures) != text.count("<img ") or not all(address.startswith(PICTURES) for address in pictures):
        found.append("README.md: every picture has a description and comes from cloudcdn.pro")
    return found


if __name__ == "__main__":
    sys.exit("\n".join(faults((ROOT / "README.md").read_text(encoding="utf-8"))) or None)
