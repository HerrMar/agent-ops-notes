# A coordinating agent writes no code; every code change, merge, migration or deletion is a task for a worker, however small.

## What happened
Around September 8, handing a coordinating agent the release line, the owner told it to integrate and accept and to write no code itself. On October 17 and again on October 22 coordinating agents did execution work themselves. On October 22 the owner ruled that even a one-line threshold change in a tool is a task.

## What changed
Any code change, merge, migration or deletion goes into the queue for a worker, however small. Work the coordinating agent does itself has no task behind it, so nobody can later ask what it was for or who checked it, and it never passes the verification a task gets. One exception: a coordinating agent may edit the owner's own design sketches in place.

## What enforces it
Written rule only; nothing checks it. The coordinating agent works in the same repository as the workers, and nothing refuses its edits.

## Where it still fails
The rule came back twice after it existed. A small change looks cheaper to make than to brief, and the cost of skipping the task shows only later, when nobody can say who checked it.
