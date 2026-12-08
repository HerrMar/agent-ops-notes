# A guard decides on the state the program resolved, read at the moment of decision, not on an argument or a value captured at setup.

## What happened
Two guards failed in mirror-image ways. A cleanup step decided whether a run owned a shared resource by checking whether a particular argument had been passed. The one launcher the guard existed for never passes it, because it resolves the resource itself, so the guard was silent on exactly that path: some runs held the resource through a long wait, others released what they did not own. A second guard allowed an exception only with proof from an append-only ledger, but its caller looked the proof up during setup, before a later stage of the same attempt wrote it. The first attempt always failed and the retry always passed, which looked like flakiness.

## What changed
Guards ask the module's resolver for engine, mode or ownership, and take a lookup function for evidence, called at each decision.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
New routes to a capability appear without anyone listing them. "Fails the first time, passes on retry" should be read as this bug before anyone calls it flaky.
