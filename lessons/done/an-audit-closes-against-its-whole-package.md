# An audit closes against its whole package, acceptance gates included, and after audit fixes the gate is a closure check only.

## What happened
On October 14 a point release closed an audit with all 13 findings in the report fixed. The agent had read the report without fetching the audit package, so the package's acceptance gates never ran, and one of them would have caught the first bug the owner hit afterwards. The opposite failure was audit rounds that did not end.

## What changed
An audit closes against its whole package: the report, its acceptance gates and anything else delivered with it. Anything missing is reported to the owner at once. On October 29 the owner ruled that after audit fixes the gate is a closure check only: each finding is marked closed, open or regressed, and the full audit belongs to the next release candidate.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
An agent that does not know a package exists cannot ask for it. A closure check confirms the listed findings and nothing else, so a regression outside them waits for the next full audit.
