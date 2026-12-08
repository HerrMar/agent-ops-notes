#!/usr/bin/env python3
"""Stop hook for a coordinating session: refuse to end the turn while nothing is set to wake it.

Many agent tools can call a hook when the agent tries to end its turn,
treating exit status 2 as "do not stop yet, and show stderr to the agent".
This script follows that convention and reads only local state files.

State it reads, in the state directory (default ".wtq", or $WTQ_STATE_DIR):
  waiter.pid   process id of the background waiter that wakes the session

It refuses the stop when the state directory exists but no waiter process
is alive. It checks that the waiter is alive, not which events it listens for.

A second stop attempt within GRACE_SECONDS of a refusal is allowed, so the
session can never be trapped by a stale state file. Without a state
directory the hook allows the stop: the session is not a coordinating one.

Exit status: 0 allow, 2 refuse.
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

GRACE_SECONDS = 120
MARKER = "stop_guard.last_refusal"


def waiter_alive(state: Path) -> bool:
    try:
        pid = int((state / "waiter.pid").read_text().strip())
    except (OSError, ValueError):
        return False
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True  # exists, owned by someone else
    except OverflowError:
        return False
    return True


def reasons(state: Path) -> list[str]:
    out = []
    if not waiter_alive(state):
        out.append("no waiter is running; re-arm it before ending the turn")
    return out


def decide(state: Path, now: float) -> tuple[bool, list[str]]:
    """Return (allow, reasons). Writes or clears the refusal marker."""
    if not state.is_dir():
        return True, []
    found = reasons(state)
    marker = state / MARKER
    if not found:
        marker.unlink(missing_ok=True)
        return True, []
    try:
        last = float(marker.read_text().strip())
    except (OSError, ValueError):
        last = None
    if last is not None and 0 <= now - last <= GRACE_SECONDS:
        marker.unlink(missing_ok=True)
        return True, found  # second attempt passes
    marker.write_text(f"{now}\n")
    return False, found


def main() -> int:
    try:
        sys.stdin.read()  # payload not needed; read it so the caller's pipe closes cleanly
    except OSError:
        pass
    state = Path(os.environ.get("WTQ_STATE_DIR", ".wtq"))
    allow, found = decide(state, time.time())
    if allow:
        return 0
    print("not stopping yet: " + "; ".join(found) + ". A second stop attempt will be allowed.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
