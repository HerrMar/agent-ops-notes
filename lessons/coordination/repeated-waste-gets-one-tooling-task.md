# A failure class that repeats three times gets one tooling task with the counts attached, not one relay per instance.

## What happened
On November 2 sixteen workers stalled on the same kind of report row in one evening. Each stall was relayed to the owner separately, and each was handled as its own small problem. Nobody counted them as one class until the owner said that the real job was operational waste.

## What changed
A repeating waste class is counted in the event log. At three occurrences it becomes one tooling fix, queued as an ordinary task with the counts attached, instead of the instances being handled and relayed one by one.

## What enforces it
Written rule only; nothing checks it. The count is a query an agent has to choose to run.

## Where it still fails
The class has to be noticed before it can be counted: sixteen stalls that each look different get no count at all. A tooling task also fixes the class only as far as its author understood it.
