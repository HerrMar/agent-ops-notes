# The scheduler is plain code; a model is consulted only for a short list of typed exceptions and answers from a closed vocabulary.

## What happened
By early November the scheduler had been patched about one hundred and fifty times. Read together, the incidents behind the patches fell into a few classes, one running through all of them: a rule acting on what a task's state looked like rather than what it was. On November 2 the owner decided that the count itself was the finding: "Every fix means there is an inefficient hole behind it."

## What changed
The classes of hole were to be rebuilt once instead of patch 151 being written, keeping the split that had worked: the scheduler is a script, not an AI, and the only authority for the queue, the leases, verification, merging and releases. An AI arbiter is designed to be consulted only on five typed exceptions and to answer from a closed vocabulary. It is given no approve, merge or push action.

## What enforces it
The arbiter has been built and runs only in shadow mode: it records what it would decide and executes nothing. Its limits are a design, not yet a tested refusal.

## Where it still fails
A closed vocabulary cannot express a new kind of exception; those fall through to a coordinating agent, which is slower and less consistent than the code it backs up. Whether the arbiter earns its place is not yet known.
