# A task is opened only if it names the goal it moves, the measured baseline and what was already tried.

## What happened
During a stretch of slow progress the coordinating agent opened tasks for whatever problem was visible at the moment. Each was reasonable on its own. Together they spread effort across many small fixes, several of which repeated earlier attempts, and the number the owner's goal depended on barely moved. Many of the tasks could not have said which goal they served. On November 20 the requirement below was written down.

## What changed
Before a task is opened, its brief states which goal it moves, the latest measured value of that goal and what has already been tried, with what result. A task that cannot name its goal is not opened as a fix; it becomes a research task whose output is the baseline.

## What enforces it
Written rule only; nothing checks it. The queue refuses a brief that lacks its three required sections, but goal, baseline and what was tried are not among them.

## Where it still fails
The reference to a goal can be nominal: a task linked to a broad goal looks complete and moves nothing. That shows only when someone measures the goal after the change.
