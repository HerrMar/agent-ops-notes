"""Tests for the pre-command deny hook. Run: python3 -m unittest discover -s templates/hooks"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent / "deny_dangerous_shell.py"
sys.path.insert(0, str(HOOK.parent))
from deny_dangerous_shell import decide  # noqa: E402


class DenyHook(unittest.TestCase):
    def test_refused(self):
        for cmd in ("pkill -f worker", "sleep 1 && killall python3", "/usr/bin/pkill node",
                    "kill -9 -1", "kill 0", "sudo pkill x",
                    "git stash", "git stash pop", "git -C wt stash apply",
                    "git checkout -- src/app.py", "git checkout HEAD -- tests", "git checkout .",
                    "git restore tests/", "git reset --hard", "git clean -fd",
                    "git push --force origin main", "rm -rf /", "rm -rf ~", "rm -r .wtq", "rm -rf .git"):
            self.assertIsNotNone(decide(cmd), cmd)

    def test_allowed(self):
        for cmd in ("kill 4242", "kill -TERM -- -4242", "git stash list", "git checkout -b fix/x",
                    "git restore --source=HEAD -- src/app.py", "git restore --staged src/app.py",
                    "git push origin fix/x", "git push --force-with-lease origin fix/x",
                    "rm -rf .wtq/tasks/T1/scratch", "rm -f build.log", "pytest tests/test_x.py 2>&1 | tail -5",
                    "echo 'pkill is refused by the hook'"):
            self.assertIsNone(decide(cmd), cmd)

    def test_protocol(self):
        def run(stdin):
            return subprocess.run([sys.executable, str(HOOK)], input=stdin, capture_output=True, text=True)
        refused = run(json.dumps({"tool_input": {"command": "pkill -f x"}}))
        self.assertEqual(refused.returncode, 2)
        self.assertIn("saved PID", refused.stderr)
        self.assertEqual(run(json.dumps({"command": "ls"})).returncode, 0)
        self.assertEqual(run(json.dumps({"tool_input": {"path": "a.txt"}})).returncode, 0)
        self.assertEqual(run("not json").returncode, 2)


if __name__ == "__main__":
    unittest.main()
