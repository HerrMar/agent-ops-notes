"""Small tests for the recall check.

Run from the repository root:  python3 -m unittest discover -s tools
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "tools" / "notes_recall_check.py"


def run(*args: str):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


class RecallCheck(unittest.TestCase):
    def tmpdir(self) -> Path:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        return tmp

    def copy_repo(self) -> Path:
        tmp = self.tmpdir()
        for name in ("lessons", "tools"):
            shutil.copytree(ROOT / name, tmp / name)
        return tmp

    def repo_args(self, repo: Path):
        return ["--notes-dir", str(repo / "lessons"), "--index", str(repo / "lessons" / "README.md"),
                "--eval-set", str(repo / "tools" / "evalset.json"), "--require-sections"]

    def test_this_repo_passes(self):
        repo = self.copy_repo()
        res = run(*self.repo_args(repo))
        self.assertEqual(res.returncode, 0, res.stdout)

    def test_deleting_a_note_is_a_regression(self):
        repo = self.copy_repo()
        before = repo / "before.json"
        before.write_text(run(*self.repo_args(repo), "--json").stdout)
        (repo / "lessons" / "done" / "green-branches-red-union.md").unlink()
        res = run(*self.repo_args(repo), "--compare", str(before))
        self.assertEqual(res.returncode, 1)
        self.assertIn("regression: passed before, fails now: merged-tree-broke", res.stdout)

    def test_duplicate_note_name_in_two_folders(self):
        repo = self.copy_repo()
        shutil.copy(repo / "lessons" / "done" / "green-branches-red-union.md",
                    repo / "lessons" / "briefs" / "green-branches-red-union.md")
        res = run(*self.repo_args(repo))
        self.assertEqual(res.returncode, 1)
        self.assertIn("duplicate note name", res.stdout)

    def test_own_notes_layout(self):
        # Index inside the notes folder, bare links, free-form notes without the fixed sections.
        notes = self.tmpdir() / "my-notes"
        notes.mkdir()
        (notes / "INDEX.md").write_text("# Index\n- [Flaky retries](flaky-retries.md)\n- [Cache keys](./cache-keys.md#why)\n")
        (notes / "flaky-retries.md").write_text("# Flaky retries\nA test that passes on retry often reads state too early.\n")
        (notes / "cache-keys.md").write_text("# Cache keys\nInclude the compiler version in every build cache key.\n")
        evalset = notes.parent / "evalset.json"
        evalset.write_text(json.dumps({"items": [
            {"id": "retry", "question": "why does my test pass on retry", "target": "flaky-retries", "phrases": ["state too early"]},
            {"id": "cache", "question": "stale build cache after compiler upgrade", "target": "cache-keys"}]}))
        args = ["--notes-dir", str(notes), "--index", str(notes / "INDEX.md"), "--eval-set", str(evalset)]
        res = run(*args)
        self.assertEqual(res.returncode, 0, res.stdout)
        self.assertIn("2 notes", res.stdout)  # INDEX.md is not scored as a note
        strict = run(*args, "--require-sections")
        self.assertEqual(strict.returncode, 1)
        self.assertIn("missing section", strict.stdout)

    def test_malformed_inputs_give_a_clear_error(self):
        repo = self.copy_repo()
        bad = repo / "bad.json"
        for content in ("{not json", "[]", '{"items": [{"id": "x", "question": "q"}]}',
                        '{"items": [{"id": "x", "question": "q", "target": "t", "phrases": "p"}]}'):
            bad.write_text(content)
            res = run(*self.repo_args(repo)[:4], "--eval-set", str(bad))
            self.assertEqual(res.returncode, 2, content)
            self.assertTrue(res.stderr.startswith("error:"), res.stderr)
            self.assertNotIn("Traceback", res.stderr)
        missing = run(*self.repo_args(repo)[:4], "--eval-set", str(repo / "nope.json"))
        self.assertEqual(missing.returncode, 2)
        self.assertNotIn("Traceback", missing.stderr)


if __name__ == "__main__":
    unittest.main()
