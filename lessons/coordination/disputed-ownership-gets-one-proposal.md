# A disputed change gets one written proposal, and nobody acts on it until the other side acknowledges it.

## What happened
On October 22 two coordinating agents, one responsible for the whole product and one for a core subsystem, disagreed about which should make a code change. Messages between sessions arrived late, each acted on the other's previous message, ownership of the change went back and forth five times, and both ended up writing to the same files.

## What changed
A dispute produces one proposal, written where both sides read it. Neither side acts until the other acknowledges it. A cross-session message alone is not a basis for action.

## What enforces it
Written rule only; nothing checks it. It lives in the coordinating agents' instructions.

## Where it still fails
Waiting for an acknowledgement is slow, and while it is slow both sides wait. Two agents passing a change back and forth break no rule any checkpoint can read, so the failure shows only in the files they both wrote.
