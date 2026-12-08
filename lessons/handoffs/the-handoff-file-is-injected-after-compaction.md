# Keep a handoff file current at every milestone, and have a hook inject the newest one after every compaction.

## What happened
On November 20 a coordinating agent compacted while its handoff file had not been updated for five days. After the compaction it had only the summary, and the summary had lost the task ids it was tracking, the expiry times of the holds it was managing, and the order of the steps it was in the middle of.

## What changed
The handoff file is updated at every milestone. It is append-only, with dated sections, and records live state at a timestamp. The owner's open decisions are marked so the successor does not make them. After a compaction the session follows a short checklist: read the handoff, check background tasks, re-arm the waiter, renew any hold that is due, and read the standing answers before asking anything.

## What enforces it
The post-compaction hook: after every compaction it prints the checklist, then the opening of the newest handoff file, with a warning if that file is more than six hours old. The checklist is in templates/post-compaction-checklist.md.

## Where it still fails
It shows the file; it does not make the file current or correct, and the staleness warning is the only check on that. Handoffs also grow; one reached about 52 KB. Past a certain size only the injected opening gets read, so the most important state has to stay at the top.
