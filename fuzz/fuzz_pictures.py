#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Read the head of any file as if it were a picture. ClusterFuzzLite makes the files, and a test plays the kept ones."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check as pictures

try:
    import atheris
except ImportError:
    atheris = None


def check(data: bytes) -> None:
    """A file has a shape that is possible, or none. It never stops the program."""
    for shape in (pictures.png_shape(data), pictures.jpeg_shape(data)):
        if shape is not None and (len(shape) != 3 or min(shape) < 0):
            raise ValueError(f"not a shape: {shape}")


def main() -> None:
    """Start the fuzzer, where there is one."""
    if atheris is not None:
        atheris.Setup(sys.argv, check)
        atheris.Fuzz()


if __name__ == "__main__":
    main()
