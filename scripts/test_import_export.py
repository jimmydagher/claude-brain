"""Tests for scripts/python/import_export.py (run: python -m unittest discover -s scripts -p "test_*.py")."""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "python"))
import import_export  # noqa: E402

GITIGNORE = "PREFRONTAL/*\n!PREFRONTAL/PREFRONTAL.md\nHIPPOCAMPUS/*\n!HIPPOCAMPUS/HIPPOCAMPUS.md\nNEOCORTEX/KNOWLEDGE/*\n!NEOCORTEX/KNOWLEDGE/KNOWLEDGE.md\n"


def make_zip(folder: Path, files: dict[str, str]) -> Path:
    path = folder / "export.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, text in files.items():
            archive.writestr(name, text)
    return path


class ImportExportTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        (self.repo / ".gitignore").write_text(GITIGNORE)
        for name, text in {"CORTEX.md": "old\n", "NEOCORTEX/INSTRUCTIONS/CODING.md": "old\n",
                           "NEOCORTEX/INSTRUCTIONS/GONE.md": "x\n", "README.md": "repo only\n"}.items():
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / name).write_text(text)
        subprocess.run(["git", "-C", str(self.repo), "add", "-A"], check=True)
        self.export = {"CORTEX.md": "new\n", "NEOCORTEX/INSTRUCTIONS/CODING.md": "new\n",
                       "NEOCORTEX/INSTRUCTIONS/NEW.md": "n\n", "PREFRONTAL/SENSITIVE.md": "secret\n",
                       "PREFRONTAL/PREFRONTAL.md": "guide\n", "HIPPOCAMPUS/SYNAPSE.md": "s\n",
                       "NEOCORTEX/KNOWLEDGE/NOTE.md": "k\n", "OTHER/x.md": "outside\n"}

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def apply(self, files: dict[str, str], **flags: bool) -> list[str]:
        return import_export.run(self.repo, make_zip(Path(self.tmp.name), files),
                                 flags.get("dry_run", False), flags.get("prune_ignored", False))

    def test_copies_guides_and_never_writes_ignored_notes(self) -> None:
        self.apply(self.export)
        self.assertEqual((self.repo / "CORTEX.md").read_text(), "new\n")
        self.assertTrue((self.repo / "NEOCORTEX/INSTRUCTIONS/NEW.md").exists())
        self.assertTrue((self.repo / "PREFRONTAL/PREFRONTAL.md").exists())
        for private in ("PREFRONTAL/SENSITIVE.md", "HIPPOCAMPUS/SYNAPSE.md", "NEOCORTEX/KNOWLEDGE/NOTE.md", "OTHER/x.md"):
            self.assertFalse((self.repo / private).exists(), private)

    def test_deletes_tracked_guides_missing_from_export_and_keeps_repo_files(self) -> None:
        self.apply(self.export)
        self.assertFalse((self.repo / "NEOCORTEX/INSTRUCTIONS/GONE.md").exists())
        self.assertTrue((self.repo / "README.md").exists())

    def test_dry_run_changes_nothing(self) -> None:
        report = self.apply(self.export, dry_run=True)
        self.assertIn("update  CORTEX.md".replace("  ", "    "), report)
        self.assertEqual((self.repo / "CORTEX.md").read_text(), "old\n")
        self.assertTrue((self.repo / "NEOCORTEX/INSTRUCTIONS/GONE.md").exists())

    def test_prune_ignored_removes_old_clear_copies_only_when_asked(self) -> None:
        old = self.repo / "PREFRONTAL/PERSONA.md"
        old.parent.mkdir(parents=True, exist_ok=True)
        old.write_text("clear copy\n")
        report = self.apply(self.export)
        self.assertTrue(old.exists())
        self.assertTrue(any(line.startswith("note") for line in report))
        self.apply(self.export, prune_ignored=True)
        self.assertFalse(old.exists())
        self.assertTrue((self.repo / "PREFRONTAL/PREFRONTAL.md").exists())

    def test_refuses_zip_that_is_not_a_brain_export(self) -> None:
        with self.assertRaises(import_export.Refused):
            self.apply({"NEOCORTEX/INSTRUCTIONS/CODING.md": "x\n"})
        self.assertEqual((self.repo / "CORTEX.md").read_text(), "old\n")

    def test_refuses_paths_that_leave_the_repo(self) -> None:
        with self.assertRaises(import_export.Refused):
            self.apply({**self.export, "NEOCORTEX/../../evil.md": "x\n"})
        self.assertEqual((self.repo / "CORTEX.md").read_text(), "old\n")

    def test_main_reports_refusal_with_exit_code(self) -> None:
        bad = Path(self.tmp.name) / "bad.zip"
        bad.write_bytes(b"not a zip")
        stderr = io.StringIO()
        with unittest.mock.patch("sys.stderr", stderr):
            code = import_export.main([str(bad), "--repo", str(self.repo)])
        self.assertEqual(code, import_export.EXIT_REFUSED)



if __name__ == "__main__":
    unittest.main()
