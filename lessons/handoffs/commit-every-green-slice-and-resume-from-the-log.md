# Workers commit and push at every green slice and keep a progress log, so any run can be resumed by a fresh one.

## What happened
A worker can end without warning: a crash, a restart, or the watchdog killing a stalled run and requeueing it. Work saved for one final commit was lost with the run, and a resumed run redid finished work because it could not tell what was already done.

## What changed
From August 31 briefs told workers to commit and push after every green slice, never once at the end, because a session can be cut off at any time; the watchdog's kill-and-requeue later made that rule load-bearing. A progress line with a real timestamp is written at least every ten minutes, and the last line says done or blocked with a reason. A resumed task starts with a resume header that gives the run a new name (the task id plus a run number), pastes the git log, and tells the worker to read the progress log and git log first and keep finished work.

## What enforces it
The verifier: a done line counts only if it carries the current run's name, so a stale done line from an earlier run cannot close a new one. Committing at every slice is a written rule; nothing checks it. The header is in templates/resume-header.md.

## Where it still fails
A green slice can still be wrong. Frequent commits make work recoverable, not correct.
