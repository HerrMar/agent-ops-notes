<!--
Example instruction file for a repository worked on by many coding agents.
Most agent tools read a file like this at session start; name it whatever
yours expects. Replace the angle brackets. Keep it short: every agent reads
all of it, every time. Anything that can be a hook or a check should be one,
and this file should then say only where that check lives.
-->
# Instructions for agents working in this repository

This file is the contract for every agent session in this repository. Owner decisions are kept in `<registry path>`; when they conflict with this file, the registry wins, and safety rules win over both.

## Before you change anything

- Read `<memory dir>/INDEX.md`. It lists the lessons that should change what you do here.
- Search for the existing mechanism before creating a module, helper, table or config key. Say in your report what you searched for.
- Work in your own worktree (`git worktree add`), one session per tree. The scheduler creates task worktrees; do not reuse another task's.

## How to change things

- One concept, one implementation. Change the existing one, or replace it and delete the old entry points, call chain and config in the same change. No old-plus-new, no compatibility path without an end date.
- A cleanup must be net-negative. State added and removed line counts in the pull request.
- Code with no caller outside tests is dead or unwired: delete it or wire it in, in the same change.
- Move code with tooling, not by retyping it. Check every deleted line has a counterpart in the destination.
- Change only the paths your task declares. User-visible text and layout change only on request.
- Never fix one misclassification by editing a keyword list. Find the step that decided wrongly.

## Proof

- Run the narrowest checks that prove the change: one regression test that fails on the old code, a mutation check, and the module's own tests. The full suite runs at the release gate.
- A failure is pre-existing only if the same test ids are red on `main`. Re-run those ids, not the whole suite.
- Tests bind a temporary state directory before the app is built. Never edit a test to pass under a non-standard environment.
- Read results from the test tool's own exit status and failing-case lines, not from a wrapper or a summary line.

## Never

- Kill processes by name or pattern (`pkill`, `killall`, `kill 0`). Stop the saved process id you started.
- Use `git stash` (it is shared by every worktree), check out or restore a path in a tree with uncommitted work, or `git reset --hard`.
- Commit credentials, real data, personal information, logs with real content or screenshots of them.
- Take an action outside the project (send, publish, delete remote data, migrate a shared database) without a registry entry that covers it.

These are enforced by `<hooks path>`; the list here is for reading, the hook is the rule.

## State and reporting

- Scheduler state lives in `.wtq/`. Your progress log is `.wtq/tasks/<TASK-ID>/PROGRESS.log`; write a timestamped line at least every ten minutes and end with `DONE` or `BLOCKED <reason>`.
- Commit and push at every green slice.
- End your report with one row per done item (see `<templates path>/done-items-report.md`).
- Say done, merged or released only with the artifact that shows it.

## Project memory

`<memory dir>/` is the only project memory. A file there holds one lesson that should change a new agent's decisions, with a name and a one-line description in the index. Preferences, runtime state and machine details do not belong there. Run `<recall check command>` before and after restructuring it.
