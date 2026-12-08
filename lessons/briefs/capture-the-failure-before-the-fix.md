# When the input behind a failure has not been captured, the first task captures it and fixes nothing.

## What happened
On October 11 one defect in handling output from a third-party integration took three merged rounds, each green against its fixture, before anyone captured what was actually happening. Each round was a worker fixing from a description of the failure or a guess about the input. The real input differed each time in a way the fixture did not show. The owner wrote: "No more rounds of fixing one problem and still not fixing it."

## What changed
A fix brief names the captured evidence it builds on. If there is none, the capture is the task: the real input, reduced and stripped of private data, saved as a fixture. The fix is a separate brief. A brief that lists "hypotheses (a), (b), (c)" for a fix is not allowed, because a list of hypotheses is what gets written before anyone has looked.

## What enforces it
Written rule only; nothing checks it. The queue refuses a brief with no "What happened" section, but not one whose evidence is a guess rather than a capture.

## Where it still fails
One capture can be unrepresentative. It becomes a fixture, the fix passes, and the next variant of the input still breaks. Capturing a few cases costs more and is usually worth it.
