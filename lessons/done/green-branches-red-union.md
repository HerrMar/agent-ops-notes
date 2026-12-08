# The test run that counts is the one on the merged tree, after the merge.

## What happened
On December 2 two branches each passed their own checks. Merged together, every run of one feature failed at start with an import error. The check at the merged state passed as well, because its smoke test imported only the main module and the modules that broke are loaded later. The release was rolled back within minutes. Separately, an agent was nearly blamed for 113 lines it never touched, because someone compared the branch with the current mainline instead of with the point it branched from.

## What changed
Checks run on the merged commit, not on each branch. Before anyone calls a branch mergeable, they run a trial merge with git merge-tree. To read what a branch did, diff from its merge base: git diff main...branch, with three dots.

## What enforces it
The merge script and its receipt: it trial-merges a batch, runs the merge gate on the merged tree, sends a failing branch back and writes a receipt, and a pre-push hook in the worktrees the scheduler creates refuses a push without one. Over the measured period it returned 191 verified tasks in 214 events, 115 of them for red tests.

## Where it still fails
The check is only as good as what it exercises. On December 2 it passed, and the breakage showed only in real runs.
