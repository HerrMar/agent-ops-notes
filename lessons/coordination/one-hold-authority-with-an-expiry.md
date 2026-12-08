# Holds are kept in one durable file that the scheduler reads and does not rewrite, and every hold has an expiry.

## What happened
On November 3 a coordinating agent held a task by writing the reason into its state. The next verification pass rewrote the state, the reason was erased, and the automatic approval step approved exactly the task the hold was meant to stop. On October 26 a release hold was set with no end time and never acknowledged, and releases stayed frozen for about nine hours. On November 26 a coordinating agent held work with its own script beside the scheduler; the scheduler treated a blocked planning task as closed and queued about ninety duplicates in one day.

## What changed
Durable holds live in one file the scheduler reads and does not rewrite, and a held task is refused at release. Each hold carries a reason, an until time and an acknowledgement; release holds end at most six hours ahead. A hold goes through the scheduler's own mechanism, never through a script beside it.

## What enforces it
The hold file: the scheduler reads it and refuses a held task at release. Whether anything refuses a hold with no end time, or one past the six-hour cap, is not established.

## Where it still fails
Long holds have to be renewed, and a hold renewed every time it falls due is a permanent rule nobody decided to make.
