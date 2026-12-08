#!/usr/bin/env python3
"""Pre-command hook: refuse shell commands that have caused damage in a shared tree.

Many agent tools can call a hook before running a shell command, passing a
JSON payload on stdin and treating exit status 2 as "refuse, and show stderr
to the agent". This script follows that convention; adapt the payload lookup
in `command_from_payload` to your agent tool.

Refused, each with the safe alternative in the message:
  - pkill / killall, and kill aimed at every process (kill -1, kill 0)
  - git stash (the stash list is shared by every worktree); list/show allowed
  - git checkout of a path, or of "." (copies from the index over work)
  - git reset --hard, git clean -f
  - git push --force to a protected branch
  - rm -r on the filesystem root, the home directory, ".", "..", ".git"
    or the state directory ".wtq"

Exit status: 0 allow, 2 refuse. A payload that cannot be read is refused,
because a guard that fails open is not a guard.
"""
from __future__ import annotations

import json
import os
import re
import shlex
import sys

PROTECTED_BRANCHES = {"main", "master", "release"}
PROTECTED_RM_TARGETS = {"/", "~", "$HOME", "${HOME}", ".", "..", "./", ".git", ".wtq", ".wtq/"}
WRAPPERS = {"sudo", "env", "command", "nohup", "time", "exec", "xargs"}
SEPARATORS = re.compile(r"\|\||&&|[;|&\n]")


def command_from_payload(payload) -> str | None:
    if not isinstance(payload, dict):
        return None
    tool_input = payload.get("tool_input")
    if isinstance(tool_input, dict) and isinstance(tool_input.get("command"), str):
        return tool_input["command"]
    if isinstance(payload.get("command"), str):
        return payload["command"]
    return None


def segments(command: str) -> list[list[str]]:
    """Split a command line into simple commands, each as a list of words."""
    out = []
    for part in SEPARATORS.split(command):
        try:
            words = shlex.split(part, comments=True)
        except ValueError:  # unbalanced quotes: fall back to whitespace
            words = part.split()
        while words and (words[0] in WRAPPERS or re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0])):
            words = words[1:]
        if words:
            words[0] = os.path.basename(words[0])
            out.append(words)
    return out


def check_git(args: list[str]) -> str | None:
    # skip global options such as -C <dir> or -c key=value
    while args and args[0] in ("-C", "-c"):
        args = args[2:]
    if not args:
        return None
    sub, rest = args[0], args[1:]
    if sub == "stash" and (not rest or rest[0] not in ("list", "show")):
        return "git stash is shared by every worktree; commit to your own branch instead"
    if sub == "checkout" and ("--" in rest or "." in rest):
        return ("checking out a path overwrites uncommitted work; run git status --porcelain -- <path>, "
                "then git restore --source=HEAD -- <single file>")
    if sub == "restore" and "--staged" not in rest and (
            "." in rest or not any(a.startswith("--source") for a in rest)):
        return "restore single files from a commit: git restore --source=HEAD -- <file>"
    if sub == "reset" and "--hard" in rest:
        return "git reset --hard discards work; save a patch and reset specific files instead"
    if sub == "clean" and any(a.startswith("-") and "f" in a for a in rest):
        return "git clean -f deletes untracked work; remove named files instead"
    if sub == "push" and any(a in ("-f", "--force") or a.startswith("--force") for a in rest):
        if any(a.split(":")[-1] in PROTECTED_BRANCHES for a in rest if not a.startswith("-")):
            return "force-push to a protected branch is refused"
    return None


def check(words: list[str]) -> str | None:
    cmd, args = words[0], words[1:]
    if cmd in ("pkill", "killall"):
        return f"{cmd} matches by name and can stop other agents' services; kill the saved PID you started"
    if cmd == "kill":
        targets = [a for a in args if not a.startswith("-") or a in ("-1",)]
        if any(t in ("0", "-1") for t in targets) or ("--" in args and "-1" in args):
            return "kill 0 / kill -1 reach every process; kill the saved PID or process group you started"
    if cmd == "git":
        return check_git(args)
    recursive = any(a == "--recursive" or (a.startswith("-") and not a.startswith("--") and "r" in a.lower())
                    for a in args)
    if cmd == "rm" and recursive:
        for target in (a for a in args if not a.startswith("-")):
            if target in PROTECTED_RM_TARGETS or target.rstrip("/") in {t.rstrip("/") for t in PROTECTED_RM_TARGETS}:
                return f"rm -r {target} is refused; delete only directories you declared as disposable"
    return None


def decide(command: str) -> str | None:
    for words in segments(command):
        reason = check(words)
        if reason:
            return reason
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except (ValueError, OSError):
        print("refused: hook payload is not valid JSON", file=sys.stderr)
        return 2
    command = command_from_payload(payload)
    if command is None:
        return 0  # not a shell command
    reason = decide(command)
    if reason:
        print(f"refused: {reason}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
