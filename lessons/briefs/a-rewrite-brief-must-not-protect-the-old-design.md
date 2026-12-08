# Before sending a rewrite brief, check that its hard limits do not protect the thing being replaced.

## What happened
On November 12 a rewrite shipped. The order was to rebuild a core component so that the model would make the decisions and the old step-by-step logic would become tools it could call. The brief kept the old step-by-step control as a floor nobody was allowed to touch. The change was 39 lines added and 38 removed, and it reached none of the seventeen real cases it was aimed at. Afterwards the coordinating agent went back to opening about twenty narrow tasks, one per failure, and told the owner the larger decision was waiting on the owner. It was not.

## What changed
A rewrite brief states the inversion explicitly: the new component drives, the old pieces become tools it may call, and only genuine safety stops remain as a floor. A brief that claims to take over or rewrite something is read against its own hard limits before it is queued. The task is judged by how many target cases succeed, not by lines changed.

## What enforces it
Written rule only; nothing checks it. No checker compares a brief's limits with the change it asks for.

## Where it still fails
The limits that defeat a rewrite are not always in the brief. Some sit in the existing tests or in the order the worker reads things, and a review of the brief does not see them.
