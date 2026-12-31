# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""A damaged picture is refused, and never stops the check. The kept files of the fuzzer run here again."""

import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "fuzz"), str(ROOT / "scripts")]
import check  # noqa: E402
import fuzz_pictures  # noqa: E402

KEPT = {path.name: path.read_bytes() for path in sorted((ROOT / "fuzz/corpus/pictures").iterdir())}


class FuzzTests(unittest.TestCase):
    """Files that nobody would call a picture."""

    def test_only_a_whole_head_has_a_shape(self) -> None:
        """The other kept files are cut, grey or full of empty parts."""
        shapes = {name: check.png_shape(data) or check.jpeg_shape(data) for name, data in KEPT.items()}
        wanted = {name: (6016, 3384, 8) if name in {"png", "jpeg"} else None for name in KEPT}
        self.assertEqual(shapes, wanted)

    def test_ten_thousand_damaged_files_do_not_stop_the_check(self) -> None:
        """Each is a kept file, cut and with some bytes changed. The numbers are the same on every run."""
        chance = random.Random(1)
        for _ in range(10_000):
            data = bytearray(chance.choice(list(KEPT.values()))[: chance.randrange(1, 40)])
            for _ in range(chance.randrange(4)):
                if data:
                    data[chance.randrange(len(data))] = chance.randrange(256)
            fuzz_pictures.check(bytes(data))
        fuzz_pictures.main()


if __name__ == "__main__":
    unittest.main()
