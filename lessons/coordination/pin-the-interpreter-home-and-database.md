# A program has one interpreter, one state directory and one database path, each from one resolver, and it refuses to start under another.

## What happened
The same code ran under several interpreters at once: a shared integration environment plus a virtual environment per worktree, on more than one language version. State keyed to the running interpreter had to be set up again for each one and never stayed set, which presented as "my change did not take" rather than as a which-interpreter problem. Separately, inside one process two functions resolved the data directory: one honoured an environment variable and one ignored it. The reporting tools used the second, so their counts came from a different database than the one the test host was writing.

## What changed
There is one documented resolver each for the interpreter, the state directory and the database path, and any other is deleted. Resolved paths are printed at startup and next to every reported count. A preflight refuses to start under a second interpreter, home or database path, naming both.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Tools outside the repository, such as a one-off query typed by an agent, never pass through a preflight. Their numbers carry no resolved path, which is a reason to distrust them until checked.
