"""Isolated regression checks. All files created here are synthetic."""
from pathlib import Path
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
review = runpy.run_path(str(ROOT / "review.py"))


class Review(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(ROOT / "connectors", self.root / "connectors")
        self.first = self.root / "connectors/north-demo"
        self.sample = self.first / "fixtures/sample.csv"

    def proposal(self):
        return review["data_review"](self.root, proposal=True)

    def test_never_executes_proposal_tools(self):
        for name in ("review.py", "build_catalog.py", "check.py", "sitecustomize.py"):
            (self.root / name).write_text('raise SystemExit(19)\n', encoding="utf-8")
        subprocess.run([sys.executable, "-ISB", str(ROOT / "review.py"), "proposal", "."],
                       cwd=self.root, check=True, capture_output=True)

    def test_unapproved_file_rejected(self):
        (self.first / "notes.log").write_text("synthetic")
        with self.assertRaises(ValueError):
            self.proposal()

    def test_no_sensitive_error_output(self):
        self.sample.write_bytes(b"fabricated-marker\n")
        reply = subprocess.run([sys.executable, "-ISB", str(ROOT / "review.py"), "proposal", "."],
                               cwd=self.root, capture_output=True)
        self.assertNotEqual(reply.returncode, 0)
        self.assertNotIn(b"fabricated-marker", reply.stdout + reply.stderr)
        self.assertNotIn(b"Traceback", reply.stderr)

    def test_consistent_but_unmarked_sample_rejected(self):
        for p in [self.sample, self.first / "fixtures/expected.json"]:
            p.write_bytes(p.read_bytes().replace(b"DEMO-N", b"INVENTED"))
        with self.assertRaises(ValueError):
            self.proposal()

    def test_revision_required_for_changed_bytes(self):
        mapping = self.first / "mapping.json"
        mapping.write_bytes(mapping.read_bytes() + b"\n")
        with self.assertRaises(ValueError):
            self.proposal()

    def test_aliases_rejected(self):
        target = self.root / "alternate.csv"
        self.sample.rename(target)
        os.link(target, self.sample)
        with self.assertRaises(ValueError):
            self.proposal()
        if os.name == "posix":
            self.sample.unlink()
            self.sample.symlink_to(target)
            with self.assertRaises(ValueError):
                self.proposal()

    def test_catalog_and_examples_cannot_disappear(self):
        shutil.rmtree(self.first)
        with self.assertRaises(ValueError):
            self.proposal()

    def test_payload_has_no_unlisted_paths(self):
        (self.root / "notes.log").write_text("synthetic")
        with self.assertRaises(ValueError):
            review["inventory"](self.root, {"notes.log"})


if __name__ == "__main__":
    unittest.main()
