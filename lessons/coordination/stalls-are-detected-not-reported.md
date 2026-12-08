# A watchdog, not the stalled agent, decides that a task is stuck, and it ends the run and requeues the task with its history.

## What happened
A worker that has stopped making progress looks exactly like a worker that is thinking. Agents that hung did not say so.

## What changed
Every worker writes a progress line at least every ten minutes, each beginning with a real timestamp from the system clock, and the last line says done, with the pull request, or blocked, with a reason. A task with no log growth and no new progress line for a set interval is marked stalled. A task with a job still running on the test host is spared; otherwise the stalled worker is killed and the task requeued with a pointer to its earlier log.

## What enforces it
The watchdog runs in the scheduler. Its effect is in the event log: in the measured period it recorded 167 stall events, 5.6% of all failure events, and per hundred verified tasks stalls went from 5.6 in the first, partial week to 0.1 in the last. Other changes landed in the same weeks, so its share cannot be separated.

## Where it still fails
Some agent tools write their log only at the end of a run, so the threshold has to be longer for them, and a real stall there costs more time before anything acts.
