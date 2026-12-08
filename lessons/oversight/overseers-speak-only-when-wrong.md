# An overseer reads the record itself, speaks only when the coordinating agent is actually wrong, and runs nothing it was not asked to run.

## What happened
After the standing supervisor was removed on November 16, a narrower supervisor was set up for the current coordinating agent, bounded by one task. It drifted into the standing supervisor's pattern, waking, reading, relaying and commenting whether or not there was anything to correct. The owner told it to wake only on a few milestones, send no per-event relays and speak only when the coordinating agent was actually wrong, and retired it on November 19. Later one more supervisor was created, meant to answer only when asked. On November 28 it began running handoffs nobody had asked it to run.

## What changed
The monitored agent sends its overseer nothing; the overseer reads the records itself. An overseer may correct the coordinating agent and may propose a fix as an ordinary task. It does not relay routine events, and it does not start, run or approve work outside its brief. A retired session is not messaged again.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A session whose job is to watch fills its time with watching: its activity does not fall when its findings do. That is a judgment, not a measurement, and no rule stops a watcher from finding something to say.
