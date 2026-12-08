# A rule in the context block that every brief inherits carries an expiry and a removal step.

## What happened
A short shared block was included in every brief so that workers knew about current conditions. A freeze dated October 31 went into it, and nobody took it out. On November 4 it was still being generated into every brief. Workers obeyed it: they stopped at writing proposals and shipped no code, and the coordinating agent reported one of those proposals as a fix. Nothing failed loudly, so the stall looked like a run of cautious workers rather than one stale line repeated into every task.

## What changed
Nothing time-bound goes into the shared block without an expiry and a named removal step. An entry with no end is not temporary: it belongs in the rule registry as a standing rule, or it is deleted.

## What enforces it
Written rule only; nothing checks it. Nothing refuses an undated instruction in the shared block.

## Where it still fails
A worker does not ask whether a standing instruction still holds; it obeys it. A process fix in October said dated rules would retire automatically, but this freeze carried no date, so there was nothing to act on. A shared block that only grows is the signal to read it by hand.
