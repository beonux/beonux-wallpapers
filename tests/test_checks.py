# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Each check finds the fault it is there for, on small pictures made here."""

import hashlib
import importlib.util
import runpy
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
FACTS = """width = 4
height = 2
our_licence = "{ours}"
[wallpapers.sea]
title = "Sea"
photo = "Waves (2)"
author = "{author}"
site = "Example"
published = "2016-05-01"
address = "https://example.org/"
original_sha1 = "ab"
licence = "{licence}"
evidence = "{evidence}"
[wallpapers.gold]
title = "Gold"
source = "ours"
author = "{maker}"
address = "https://example.org/gold"
licence = "CC0-1.0"
"""


def load(name):
    """A script by its file name."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def png(width=4, height=2, bits=8):
    """The head of a PNG; the check reads no further."""
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I4sIIBB", 13, b"IHDR", width, height, bits, 2)


def jpeg(width=4, height=2, colours=3):
    """The head of a JPEG: a comment, then the frame header."""
    frame = struct.pack(">BBHBHHB", 0xFF, 0xC0, 17, 8, height, width, colours)
    return b"\xff\xd8\xff\xfe\x00\x04hi" + frame


class Wallpapers(unittest.TestCase):
    """A small repository, right at first; every test spoils one thing."""

    def setUp(self):
        """Two wallpapers with both sides."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "data").mkdir()
        (self.root / "wallpapers").mkdir()
        (self.root / "jpeg").mkdir()
        self.facts()
        for name in ("sea-dark", "sea-light", "gold-dark", "gold-light"):
            (self.root / f"wallpapers/{name}.png").write_bytes(png())
            (self.root / f"jpeg/{name}.jpg").write_bytes(jpeg())
        self.sums()
        self.check = load("check")

    def facts(self, ours="CC0-1.0", licence="CC0-1.0", evidence="https://example.org/terms", author="Ada", maker="Eve"):
        """Write the list of wallpapers."""
        text = FACTS.format(ours=ours, licence=licence, evidence=evidence, author=author, maker=maker)
        (self.root / "data/wallpapers.toml").write_text(text)

    def sums(self):
        """Write the fingerprints of the files as they are."""
        for folder in ("wallpapers", "jpeg"):
            files = sorted((self.root / folder).glob("*.*"))
            lines = [f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}\n" for file in files]
            (self.root / folder / "SHA256SUMS").write_text("".join(lines))

    def faults(self, *args):
        """What the check says."""
        return self.check.main(args, self.root)

    def test_a_good_folder_passes(self):
        """Also before publishing."""
        self.assertIsNone(self.faults("--publish"))

    def test_a_changed_picture_is_named(self):
        """One byte more is another picture."""
        (self.root / "wallpapers/sea-dark.png").write_bytes(png() + b"x")
        self.assertEqual(self.faults(), "sea-dark.png: not the approved picture")

    def test_a_picture_of_another_shape_or_depth_is_refused(self):
        """A square, 16 bits, and a file that is no PNG."""
        for data in (png(4, 4), png(bits=16), b"GIF89a"):
            (self.root / "wallpapers/sea-dark.png").write_bytes(data)
            self.sums()
            self.assertEqual(self.faults(), "sea-dark.png: not a PNG of 4 by 2 with 8 bits for each colour")

    def test_a_copy_of_another_shape_or_kind_is_refused(self):
        """A square, one colour, a PNG under the wrong name, and a file that stops early."""
        for data in (jpeg(4, 4), jpeg(colours=1), png(), b"\xff\xd8\xff"):
            (self.root / "jpeg/sea-dark.jpg").write_bytes(data)
            self.sums()
            self.assertEqual(self.faults(), "sea-dark.jpg: not a JPG of 4 by 2 with 8 bits for each colour")

    def test_a_missing_side_and_an_extra_file_are_named(self):
        """Both are named."""
        (self.root / "wallpapers/sea-light.png").rename(self.root / "wallpapers/sea-noon.png")
        self.assertEqual([line.split(":")[0] for line in self.faults().splitlines()], ["sea-light.png", "sea-noon.png"])

    def test_a_photo_without_evidence_or_with_another_licence_is_refused(self):
        """A photo needs both."""
        self.facts(evidence="")
        self.assertIn("sea: name the photo, author", self.faults())
        self.facts(author="")
        self.assertIn("sea: name the photo, author", self.faults())
        self.facts(licence="CC-BY-4.0")
        self.assertIn("sea: only pictures under CC0-1.0", self.faults())

    def test_a_drawing_without_its_maker_is_refused(self):
        """Settings names the maker of every picture, also of our own."""
        self.facts(maker="")
        self.assertEqual(self.faults(), "gold: name the author, address, licence")

    def test_no_licence_of_our_own_stops_publishing_only(self):
        """Work goes on; sharing waits."""
        self.facts(ours="")
        self.assertIsNone(self.faults())
        self.assertIn("our_licence is empty", self.faults("--publish"))

    def test_the_real_wallpapers_pass_the_check(self):
        """The twelve approved files, by the program itself."""
        with mock.patch.object(sys, "argv", ["check.py"]), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(ROOT / "scripts/check.py"), run_name="__main__")
        self.assertIsNone(end.exception.code)


class Credits(unittest.TestCase):
    """The page that names the photographers."""

    def setUp(self):
        """A list with one photo and one drawing."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "data").mkdir()
        text = FACTS.format(ours="CC0-1.0", licence="CC0-1.0", evidence="https://example.org/terms", author="Ada",
                            maker="Eve")
        text = text.replace('site = "Example"', 'site = "Example"\nauthor_page = "https://example.org/@ada_(1)"')
        (self.root / "data/wallpapers.toml").write_text(text)
        self.credits = load("credits")

    def test_a_missing_or_old_page_is_refused_until_it_is_written(self):
        """Then it passes, and one changed word is seen."""
        file = self.root / "CREDITS.md"
        self.assertIn("make credits", self.credits.main([], self.root))
        self.assertIsNone(self.credits.main(["--write"], self.root))
        self.assertIsNone(self.credits.main([], self.root))
        file.write_text(file.read_text(encoding="utf-8").replace("Ada", "Bea"), encoding="utf-8")
        self.assertIn("make credits", self.credits.main([], self.root))

    def test_the_page_names_and_links_the_photographer(self):
        """Brackets in an address do not break the link; a drawing has no photographer."""
        self.credits.main(["--write"], self.root)
        text = (self.root / "CREDITS.md").read_text(encoding="utf-8")
        self.assertIn("[Ada](https://example.org/@ada_%281%29) | 2016-05-01, Example", text)
        self.assertIn("| Gold | None: ours, by Eve |", text)

    def test_the_real_page_is_up_to_date(self):
        """By the program itself."""
        with mock.patch.object(sys, "argv", ["credits.py"]), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(ROOT / "scripts/credits.py"), run_name="__main__")
        self.assertIsNone(end.exception.code)


class Pages(unittest.TestCase):
    """The checks of the documents."""

    def spoiled(self, script, old, new):
        """What a script says when README.md reads differently."""
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(old, text)
        return load(script).faults(text.replace(old, new, 1))

    def test_each_fault_of_a_readme_is_told(self):
        """Good as it stands; each fault is named."""
        self.assertEqual(self.spoiled("check-readme", "## Install", "## Install"), [])
        for old, new, told in (
            ("## Install", "## Set up", "order"),
            ("## Install", "{{INSTALL}}\n\n## Install", "template"),
            ("(SECURITY.md)", "(NOWHERE.md)", "NOWHERE.md"),
            ("(#install)", "(#instal)", "#instal"),
            ("https://cloudcdn.pro/", "https://example.org/", "cloudcdn.pro"),
        ):
            self.assertIn(told, " ".join(self.spoiled("check-readme", old, new)))

    def test_a_wrong_name_is_found_outside_code(self):
        """Beonux is written one way, and code keeps its own."""
        name = load("check-name")
        self.assertEqual([word[0] for word in name.wrong("Beonux beonux `beonux`")], ["beonux"])

    def test_each_fault_of_a_diagram_is_told(self):
        """A diagram of another kind, unfinished, dashed, or drawn with characters."""
        look = load("check-diagrams").faults
        self.assertEqual(len(list(look("```mermaid\npie\nstroke-dasharray\n```\n"))), 5)
        self.assertEqual(len(list(look("```mermaid\npie\n"))), 1)
        self.assertEqual(len(list(look("┌──┐"))), 1)

    def test_every_script_passes_here(self):
        """Run as the Makefile runs them."""
        for script in ("check-readme", "check-name", "check-diagrams"):
            with mock.patch.object(sys, "argv", [script]):
                try:
                    runpy.run_path(str(ROOT / f"scripts/{script}.py"), run_name="__main__")
                except SystemExit as end:
                    self.assertFalse(end.code, script)


class Folders(unittest.TestCase):
    """Programs that look at a whole folder, run on a small one."""

    def setUp(self):
        """An empty folder."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def run_here(self, script, *args):
        """Start a script in the small folder."""
        command = [sys.executable, str(ROOT / f"scripts/{script}.py"), *args]
        return subprocess.run(command, cwd=self.root, capture_output=True, text=True)

    def test_coverage_finds_a_line_that_never_runs(self):
        """A program that a test starts is measured, and one line that never runs is a fault."""
        (self.root / "tests").mkdir()
        (self.root / "tool.py").write_text("import sys\ndef more():\n    return 1\nprint(len(sys.argv))\n")
        (self.root / "tests/test_tool.py").write_text(
            "import subprocess, sys, unittest\nclass T(unittest.TestCase):\n"
            "    def test_it(self):\n        subprocess.run([sys.executable, 'tool.py'], check=True)\n"
        )
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "-C", str(self.root), "add", "."], check=True)
        for floor, status in (("100", 1), ("70", 0)):
            done = self.run_here("coverage", floor, str(self.root))
            self.assertEqual(done.returncode, status, done.stderr)
            self.assertIn("tool.py: 1 of 4 lines never run: [3]", done.stdout)

    def test_diagrams_need_the_standards_and_a_caption(self):
        """A wrong pin, then a page with a drawing made of characters."""
        (self.root / ".standards-version").write_text("latest\n")
        self.assertIn("needs a release", self.run_here("check-diagrams").stderr)
        (self.root / ".standards-version").write_text("v0.0.27\n" + "a" * 40 + "\n")
        (self.root / "page.md").write_text("┌──┐\n")
        self.assertIn("page.md: a box is drawn", self.run_here("check-diagrams").stderr)


if __name__ == "__main__":
    unittest.main()
