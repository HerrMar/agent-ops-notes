# A coordinating agent's tools and a resumed task's evidence are kept in durable directories, never in temp.

## What happened
A coordinating agent kept its helper scripts in the system temp directory. On November 5 a reboot emptied it, and every tool the session depended on disappeared at once. On November 19 a task's closeout cleaned its scratch directory without noticing that the directory had been reused across resumed runs; it deleted the outputs of four earlier runs along with its own.

## What changed
Coordinating tools are kept in a directory under version control. Scratch directories are per run and named with the run number, and a closeout lists a directory and saves anything from earlier runs before removing it. Lessons and decisions are written to the repository or the registry, because a chat is not a record.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Declared scratch directories still pile up. Cleanup is a separate chore, and when it lags behind, disk space becomes the next incident.
