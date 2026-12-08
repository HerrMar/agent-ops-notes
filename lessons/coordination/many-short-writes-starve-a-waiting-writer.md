# Measure how long writes hold the lock and how often they ask for it before choosing a lock theory, and fix starvation with backpressure.

## What happened
Interactive writes that shared no code failed with "database is locked". Fixes went out on the theory that a background process held a write transaction across a slow call. Measurement showed its transactions lasted milliseconds. The real cause was missing backpressure: the process refilled a slot the moment a call returned, so results arrived as a steady stream of short transactions, and the embedded database gives the lock to whoever asks next, not to whoever has waited longest. Raising the timeout turned quick failures into long hangs.

## What changed
Held duration and acquisitions per unit of work are measured before any decision. One unit of work covers both producing and writing, so pending writes never outnumber slots, and related writes share one transaction. A test that passes only when the foreground write happens to win is not accepted.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A genuinely long transaction can exist alongside starvation, as one did here, in a loop that never committed. The error text is the same for both, so each needs its own measurement before anyone picks a fix.
