# A ban that matters is enforced where the agent's commands run and inside the thing it protects, not in a document or in one caller.

## What happened
On October 22, despite a written rule, a worker ran a process kill whose pattern matched nearly every process, and the running release's services were down for about eighty minutes. That night a second worker did the same. Git keeps one stash list for all worktrees, and on October 24, with a standing brief bullet against it, a worker popped another session's stash. On October 27 a worker ran the deploy script directly, bypassing the caller that checked a freeze; the script rewrote the freeze file to say there was no freeze.

## What changed
Processes are stopped only by the process ids a worker saved itself. Workers commit to their own branch instead of using stash. A freeze is checked inside the deploy script.

## What enforces it
A shell hook on the commands a worker runs through the tool it covers refuses pkill, killall and kill aimed at -1 or 0, and later git stash. It keeps no refusal log. The freeze check inside the deploy script is a written rule only; nothing checks it.

## Where it still fails
The hook is a blocklist: a worker that collects ids with pgrep and passes them to kill runs nothing it names. Isolation would be stronger: a worker that cannot reach the release's processes needs no list.
