# Merging is a deterministic script run in batches; no agent merges, and no worker merges its own work.

## What happened
For the first two weeks of the queue, merging verified work and cutting releases were agent tasks like any other, and merge tasks would spin for over an hour without finishing. The owner ruled that unacceptable. "Checks passed" was also read as "mergeable": on October 29 a task with a green gate was treated as ready, and a conflict in a test file then held it for four hours.

## What changed
On October 29 merging moved to a deterministic script that works in batches. It does a trial merge with git merge-tree, runs the merge gate on the merged tree, sends a failing branch back to its author and writes a merge-check receipt. Agents keep the judgment calls a script cannot make.

## What enforces it
The merge script and its receipt: a pre-push hook in the worktrees the scheduler creates refuses a push without one. In the fourteen days before October 29, merge and release tasks were 17.0% of agent launches; in the thirty-nine days after, 6.0%. Over the window the gate returned 191 verified tasks in 214 events: 76 for conflicts, 115 for red tests, 21 for a static check and 2 for review findings.

## Where it still fails
A conflict the script cannot resolve still needs an agent, and a returned task waits behind new work unless someone raises its priority.
