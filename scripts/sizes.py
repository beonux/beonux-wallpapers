#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Make docs/BENCHMARKS.md from the pictures, and hold each picture to a limit.

sizes.py            fail when the page is not what the files say, or a picture is over a limit
sizes.py --write    write the page
sizes.py --measure  compare each JPEG with its master (ImageMagick) and keep the result in data/closeness.toml

A result belongs to one JPEG, named by its fingerprint, so a changed picture has to be measured again.
Standard library only.
"""

import hashlib
import re
import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOOKS = ("dark", "light")
FOLDERS = (("wallpapers", "png"), ("jpeg", "jpg"))
# What a person waits for and keeps on the disk, and how much of the picture must be left.
LARGEST, LEAST = 4_500_000, 44.0
# REUSE-IgnoreStart: the two texts begin with the licence of the files that this program writes.
RECORD = "# SPDX-License-Identifier: MIT OR Apache-2.0\n# Made by `make measure`.\n"
PAGE = """<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->
<!-- Made by `make sizes` from the pictures. Do not change it by hand. -->

# Sizes

The PNG masters:

| File | Dark | Light |
| :--- | ---: | ---: |
{masters}
Together the masters take {all_masters}.

The JPEG copies, which are installed:

| File | Dark | Light | Closeness to the master, dark and light |
| :--- | ---: | ---: | ---: |
{copies}
Together the installed pictures take {total}. `make check` fails when a copy is over {largest}, or less than {least} dB close to its master.

Closeness is the peak signal-to-noise ratio, from `magick compare -metric PSNR`. Higher is closer. `make measure` takes it again.

One MB is a million bytes. An open picture takes {width} × {height} × 4 bytes, about {open_size}. How a desktop handles that is not measured yet.
"""
# REUSE-IgnoreEnd


def megabytes(size, places=1):
    """A size for people."""
    return f"{size / 1e6:.{places}f} MB"


def fingerprint(file):
    """The SHA-256 of a file."""
    return hashlib.sha256(file.read_bytes()).hexdigest()


def measure(root, name):
    """How close the JPEG is to its master, as one row for the record."""
    files = [root / f"wallpapers/{name}.png", root / f"jpeg/{name}.jpg"]
    said = subprocess.run(["magick", "compare", "-metric", "PSNR", *files, "null:"], capture_output=True, text=True, check=False)
    # It ends with 1 when the two differ, and with 2 when it could not compare them.
    if said.returncode > 1:
        raise SystemExit(f"{name}: {said.stderr.strip()}")
    return f'{name} = {{ decibels = {float(said.stderr.split()[0]):.1f}, jpeg = "{fingerprint(files[1])}" }}\n'


def page(root, facts, closeness):
    """The whole of docs/BENCHMARKS.md."""
    masters, copies, total, heavy = "", "", 0, 0
    for name, about in facts["wallpapers"].items():
        png, jpeg = ([(root / f"{folder}/{name}-{look}.{end}").stat().st_size for look in LOOKS] for folder, end in FOLDERS)
        close = " and ".join(str(closeness[f"{name}-{look}"]["decibels"]) for look in LOOKS)
        masters += f"| {about['title']} | {megabytes(png[0])} | {megabytes(png[1])} |\n"
        copies += f"| {about['title']} | {megabytes(jpeg[0])} | {megabytes(jpeg[1])} | {close} dB |\n"
        total += sum(jpeg)
        heavy += sum(png)
    width, height = facts["width"], facts["height"]
    return PAGE.format(
        masters=masters,
        copies=copies,
        total=megabytes(total),
        all_masters=megabytes(heavy),
        largest=megabytes(LARGEST),
        least=f"{LEAST:.0f}",
        width=width,
        height=height,
        open_size=megabytes(width * height * 4, 0),
    )


def faults(root, names, closeness):
    """Every picture that is over a limit, or was not measured since it changed."""
    found = []
    for name in names:
        file = root / f"jpeg/{name}.jpg"
        about = closeness.get(name)
        if about is None or about["jpeg"] != fingerprint(file):
            found.append(f"{name}: not compared with its master since it changed: run make measure")
        elif about["decibels"] < LEAST:
            found.append(f"{name}: {about['decibels']} dB, and at least {LEAST} are needed")
        if file.stat().st_size > LARGEST:
            found.append(f"{name}: {megabytes(file.stat().st_size)}, and at most {megabytes(LARGEST)} are allowed")
    return found


def readme_faults(root, text):
    """Each total that the README gives and docs/BENCHMARKS.md does not."""
    known = set(re.findall(r"take (\S+ MB)\.", text))
    said = re.findall(
        r"(?:take about|holds the PNG masters, about|(?:files|masters) \|) (\d\S* MB)", (root / "README.md").read_text(encoding="utf-8")
    )
    return [f"README.md says {size}, and the files take {' and '.join(sorted(known))}" for size in said if size not in known]


def main(args, root=ROOT):
    """Measure, write or compare. What is wrong comes back as text."""
    facts = tomllib.loads((root / "data/wallpapers.toml").read_text(encoding="utf-8"))
    names = [f"{name}-{look}" for name in facts["wallpapers"] for look in LOOKS]
    record, file = root / "data/closeness.toml", root / "docs/BENCHMARKS.md"
    if "--measure" in args:
        with ThreadPoolExecutor(2) as pool:
            rows = "".join(pool.map(lambda name: measure(root, name), names))
        record.write_text(RECORD + rows, encoding="utf-8")
    closeness = tomllib.loads(record.read_text(encoding="utf-8"))
    if found := faults(root, names, closeness):
        return "\n".join(found)
    text = page(root, facts, closeness)
    if args:
        file.write_text(text, encoding="utf-8")
    elif not file.is_file() or file.read_text(encoding="utf-8") != text:
        return "docs/BENCHMARKS.md is not what the pictures say: run make sizes"
    return "\n".join(readme_faults(root, text)) or None


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
