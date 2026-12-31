# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""The page of the sizes says what the files are, and a picture that is too big or too far from its master stops the check."""

import importlib.util
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("sizes", ROOT / "scripts/sizes.py")
sizes = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sizes)


def compared(code, said):
    """What ImageMagick gives back."""
    return mock.patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], code, "", said))


class Sizes(unittest.TestCase):
    """One wallpaper in two looks, measured and written down."""

    def setUp(self):
        """Every test begins with a page that is right."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for name in ("data", "docs", "wallpapers", "jpeg"):
            (self.root / name).mkdir()
        (self.root / "data/wallpapers.toml").write_text('width = 10\nheight = 100000\n[wallpapers.sea]\ntitle = "Sea"\n')
        for look, size in (("dark", 1_200_000), ("light", 2_340_000)):
            (self.root / f"wallpapers/sea-{look}.png").write_bytes(bytes(size * 5))
            (self.root / f"jpeg/sea-{look}.jpg").write_bytes(bytes(size))
        self.readme = self.root / "README.md"
        self.readme.write_text("The files take about 3.5 MB once installed.\n| Twelve masters | 17.7 MB |\n")
        with compared(1, "47.26 (0.47)"):
            self.assertIsNone(sizes.main(["--measure"], self.root))

    def test_the_page_says_the_sizes_the_closeness_and_the_sum(self):
        """All of it comes from the files and the record."""
        text = (self.root / "docs/BENCHMARKS.md").read_text()
        for row in (
            "| Sea | 6.0 MB | 11.7 MB |",
            "| Sea | 1.2 MB | 2.3 MB | 47.3 and 47.3 dB |",
            "take 3.5 MB.",
            "take 17.7 MB.",
            "about 4 MB.",
        ):
            self.assertIn(row, text)
        self.assertIsNone(sizes.main([], self.root))

    def test_a_page_that_somebody_changed_or_deleted_is_told(self):
        """It can be written again."""
        page = self.root / "docs/BENCHMARKS.md"
        page.write_text("4 MB")
        self.assertIn("make sizes", sizes.main([], self.root))
        page.unlink()
        self.assertIn("make sizes", sizes.main([], self.root))
        self.assertIsNone(sizes.main(["--write"], self.root))
        self.assertIsNone(sizes.main([], self.root))

    def test_a_changed_picture_must_be_measured_again(self):
        """The old result is about another file."""
        (self.root / "jpeg/sea-dark.jpg").write_bytes(b"new")
        self.assertRegex(sizes.main(["--write"], self.root), r"^sea-dark: not compared .* make measure$")

    def test_a_total_in_the_readme_that_the_files_do_not_have_is_named(self):
        """The README once said 30 MB on one line and 33.0 MB on another."""
        self.readme.write_text("The files take about 3 MB once installed.\n")
        self.assertEqual(sizes.main([], self.root), "README.md says 3 MB, and the files take 17.7 MB and 3.5 MB")

    def test_a_picture_that_is_too_big_or_too_coarse_is_named(self):
        """Both are told at once."""
        (self.root / "jpeg/sea-light.jpg").write_bytes(bytes(sizes.LARGEST + 1))
        with compared(1, "43.9 (0.43)"):
            said = sizes.main(["--measure"], self.root).splitlines()
        self.assertEqual([row.split(",")[0] for row in said], ["sea-dark: 43.9 dB", "sea-light: 43.9 dB", "sea-light: 4.5 MB"])

    def test_a_picture_that_cannot_be_compared_stops_the_measuring(self):
        """ImageMagick says why."""
        with compared(2, "no such file\n"), self.assertRaisesRegex(SystemExit, "sea-dark: no such file"):
            sizes.main(["--measure"], self.root)

    def test_the_real_pictures_match_their_page(self):
        """It runs as `make check` runs it."""
        with mock.patch.object(sys, "argv", ["sizes.py"]), self.assertRaises(SystemExit) as ended:
            runpy.run_path(str(ROOT / "scripts/sizes.py"), run_name="__main__")
        self.assertIsNone(ended.exception.code)


if __name__ == "__main__":
    unittest.main()
