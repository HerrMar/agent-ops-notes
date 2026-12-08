# Before writing a brief, check that its task id is not already in use.

## What happened
A task id names a task's brief, working tree, branch and log, and a coordinating agent picks it. Between October 20 and December 1, new briefs overwrote the records of closed tasks at least six times because the id was already in use. Each overwrite replaced the record of what the earlier task had been asked to do.

## What changed
Before writing anything, the coordinating agent checks that the id is free: no brief, queue entry or branch under that name. It also checks for an existing task with the same scope, so a new task does not duplicate one already queued.

## What enforces it
Written rule only; nothing checks it. It is a step a coordinating agent performs.

## Where it still fails
An agent in a hurry skips the check, and the overwrite is silent. Ids picked by hand will keep colliding; ids the queue assigned itself would not.
