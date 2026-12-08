# One agent per working tree, and in a tree with uncommitted work every checkout or restore of a path is a destructive write.

## What happened
A second agent session started working in a checkout where another session was mid-edit. It changed the branch, and the first session lost the files it was editing. Later, an agent with uncommitted changes in its tree ran git checkout on a directory. That restored it from the index and discarded everything uncommitted in it: 17 test files.

## What changed
Work that runs in parallel gets its own git worktree, one per task, on a branch named after the task, created before the task is queued. Before any checkout, restore or reset of a path, the agent runs git status --porcelain on that path; any output means save first. Restores name single files and take them from a commit, not from the index.

## What enforces it
Path-ownership leases: for every task the scheduler launches, it creates the worktree and a lease, and a pre-commit hook in the worktree checks the paths. Tasks queued by hand without a worktree are refused; in early December three sat refused for 4.7 to 7.9 hours. One session per working tree, and the rule on restores, are written rules only; nothing checks them.

## Where it still fails
Nothing refuses a directory checkout in a dirty tree. What compensates is committing and pushing after every green slice, so there is little uncommitted work to lose.
