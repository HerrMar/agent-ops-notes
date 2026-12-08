"""Tests for the stop hook. Run: python3 -m unittest discover -s templates/hooks"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent / "stop_guard.py"
sys.path.insert(0, str(HOOK.parent))
from stop_guard import decide  # noqa: E402


class StopGuard(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, True)
        self.state = self.root / ".wtq"
        self.state.mkdir()
        self.waiter = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        self.addCleanup(self.waiter.wait)
        self.addCleanup(self.waiter.kill)

    def write(self, pid=None):
        (self.state / "waiter.pid").write_text(str(self.waiter.pid if pid is None else pid))

    def test_allows_when_waiter_alive(self):
        self.write()
        self.assertEqual(decide(self.state, 1000.0), (True, []))

    def test_refuses_dead_waiter_then_lets_second_attempt_through(self):
        self.write(pid=2**22 + 7)  # above any real pid limit
        allow, why = decide(self.state, 1000.0)
        self.assertFalse(allow)
        self.assertIn("no waiter", why[0])
        self.assertTrue(decide(self.state, 1030.0)[0])       # second attempt, inside the grace period
        self.assertFalse(decide(self.state, 1040.0)[0])      # the marker was cleared, so it refuses again

    def test_no_state_directory_allows(self):
        self.assertEqual(decide(self.root / "absent", 1000.0), (True, []))

    def test_protocol(self):
        self.write(pid=2**22 + 7)
        env = dict(os.environ, WTQ_STATE_DIR=str(self.state))
        res = subprocess.run([sys.executable, str(HOOK)], input="{}", capture_output=True, text=True, env=env)
        self.assertEqual(res.returncode, 2)
        self.assertIn("second stop attempt", res.stderr)


if __name__ == "__main__":
    unittest.main()
