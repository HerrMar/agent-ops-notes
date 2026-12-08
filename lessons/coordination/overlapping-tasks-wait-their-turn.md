# Every task declares the paths it will change, and tasks with overlapping paths run one after another.

## What happened
Two agents changing the same module can produce branches that git merges without complaint and that fail together. On October 23 two tasks each wrote a database migration with the same number, and one was silently dropped. After the first review round of one release, several fix tasks ran in parallel, and about a third of that release's second-round findings were caused by the fix tasks themselves.

## What changed
Each task declares owns (the paths it may change) and touches (the paths it will also come into contact with). Briefs that share a module are queued in sequence, and a fix batch has one writer. One reversal: on November 2 an efficiency audit found that chaining tasks on the busiest engine files had cost 680 task-hours in 36 hours, so those files stopped serialising; tasks on them run in parallel and one integration task merges them.

## What enforces it
Path-ownership leases: a new task whose paths overlap a running task's waits, and in the worktrees the scheduler creates a pre-commit hook rejects a staged file outside owns unless the worker sets an override and writes a justification.

## Where it still fails
Leases catch overlapping files, not overlapping meaning. Declared paths are a guess made before the work, and on November 14 an owns list edited without its touches quarantined two top-priority tasks.
