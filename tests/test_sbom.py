# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
"""The list of parts names every file with its checksum, and is the same twice."""

import contextlib
import hashlib
import io
import json
import os
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sbom  # noqa: E402


class PartsTests(unittest.TestCase):
    """This repository, and a folder that Git does not know."""

    def test_the_list_names_each_picture_with_its_checksum(self) -> None:
        """Written to a file or to the screen, it is the same."""
        with tempfile.TemporaryDirectory() as name:
            self.assertEqual(sbom.main(["--output", f"{name}/new/parts.json"]), 0)
            written = Path(name, "new/parts.json").read_text(encoding="utf-8")
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            self.assertEqual(sbom.main([]), 0)
        self.assertEqual(said.getvalue(), written)
        parts = {part["fileName"]: part["checksums"][0]["checksumValue"] for part in json.loads(written)["files"]}
        picture = "jpeg/boat-dark.jpg"
        self.assertEqual(parts[picture], hashlib.sha256((ROOT / picture).read_bytes()).hexdigest())

    def test_a_folder_without_git_is_listed_as_well(self) -> None:
        """Without a commit, the time is the one that was asked for, or 1970."""
        with tempfile.TemporaryDirectory() as name:
            Path(name, "a").write_text("a", encoding="utf-8")
            with mock.patch.dict(os.environ):
                os.environ.pop("SOURCE_DATE_EPOCH", None)
                before = sbom.build_spdx_document(Path(name))
            with mock.patch.dict(os.environ, SOURCE_DATE_EPOCH="86400"):
                after = sbom.build_spdx_document(Path(name))
        times = [document["creationInfo"]["created"] for document in (before, after)]
        self.assertEqual(times, ["1970-01-01T00:00:00Z", "1970-01-02T00:00:00Z"])
        self.assertEqual(before["fileCount"], 1)

    def test_a_list_that_differs_is_refused(self) -> None:
        """The command says so, and ends with 1."""
        for same, status in ((True, 0), (False, 1)):
            said = mock.patch.object(sbom, "compared_builds", return_value=(same, 1, "abc"))
            with said, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(sbom.main(["--verify"]), status)
        with mock.patch("sys.argv", ["sbom.py", "--verify"]), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as end:
                runpy.run_path(str(ROOT / "scripts/sbom.py"), run_name="__main__")
        self.assertEqual(end.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
