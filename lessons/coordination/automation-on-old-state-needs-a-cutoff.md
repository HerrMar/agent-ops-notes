# A recovery, requeue or cleanup rule carries a time cutoff or an explicit id list, and is watched for ten minutes after it ships.

## What happened
On October 22 a new scheduler rule for recovering half-finished work went out with no time cutoff and matched every old item it could find: about seventy were re-verified and dead tasks were relaunched. On October 29 a different rule without a cutoff put 14 old tasks into a merge batch. On October 21 a cleanup sweep judged a branch merged if its head was already in the mainline; a freshly created worktree has no commits beyond its base, so it looked merged, and the sweep silently invalidated three top-priority tasks still waiting in the queue.

## What changed
Every rule that acts on existing state names its scope: a time cutoff or a list of task ids. The sweep now skips any worktree that an open queue item refers to. Whoever deploys a scheduler change watches it for ten minutes.

## What enforces it
Written rule only; nothing checks it. The ten-minute watch is a habit with nothing behind it.

## Where it still fails
A cutoff on one rule does not protect the next rule someone writes without one, and a rule that misbehaves only on the next day's data gets past a ten-minute watch. Each case is automation trusting a stand-in for the real state of a task.
