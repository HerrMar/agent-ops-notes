<!--
Prepended by the scheduler when a task is resumed: after a failed check, a
watchdog stall or a crash. Fill the angle brackets
automatically; never by hand.
-->
RESUME <TASK-ID>-r<N>

This is run <N> of this task. Earlier runs may have left finished work in this worktree.

1. Read `.wtq/tasks/<TASK-ID>/PROGRESS.log` and `.wtq/tasks/<TASK-ID>/STATE.md`.
2. Read the commits already made on this branch (listed below).
3. Run `git status --porcelain`. If earlier work is uncommitted, commit it as `wip: adopted from r<N-1>` before changing anything.
4. Keep finished slices. Do not redo work the log marks done.
5. Your final line must carry this run name: `DONE <TASK-ID>-r<N> PR=<id>` or `BLOCKED <TASK-ID>-r<N> <reason>`. A DONE line from an earlier run does not count.

Why you were resumed: <failed check | stalled | process ended without a result>

Commits on this branch since the base:
<output of git log --oneline <base>..HEAD>

Last progress lines from run <N-1>:
<last ten lines of PROGRESS.log>

Failure output from the check, if any:
<trimmed output of the failing command>
