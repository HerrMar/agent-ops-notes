# Changes are routed to review by what they can do, not by which files they touch.

## What happened
Approval once had several owners at the same time: coordinating agents, a standing reviewer and rules keyed to file locations. Routine changes in listed files waited for a person, while a change to sensitive behaviour could pass on a green check if it lived in a file nobody had listed. Nobody could say who had approved what.

## What changed
Since October 29 there is one approval authority, and the scheduler classifies each change by the capability it affects rather than by the files it touches: acting outside the project, consent and permission behaviour, identity and personal data, database migrations. A change in one of these boundary classes waits for a person or for a reviewer from a second model vendor. Everything else is approved automatically once its checks pass. A verdict is pass or fail, with findings as file and line.

## What enforces it
The merge path: a change in a boundary class is held until a pass verdict is recorded, and the rest merges once its checks pass.

## Where it still fails
The classification reads the change, so a new capability that matches no known class is treated as routine, and new classes tend to be added after the first surprise. A judgement call that never becomes a code change, such as opening a new session or retiring a source, is outside the classification altogether.
