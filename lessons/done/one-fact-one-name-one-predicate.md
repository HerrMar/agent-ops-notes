# Every reader of a stored fact or a signal goes through one declared name and one shared predicate.

## What happened
On one code path a proof record was written under one identifier name and looked up under another, so a plainly stored value was reported absent and the step failed closed. It happened several times in one day. Another part of the system had worked for months only because its two spellings happened to be the same string. Separately, one gate was taught that a certain status message was not an error, at the place the symptom appeared. Months later the same message stopped a larger run, because a second gate at a different level read the same signal and had never been told.

## What changed
When stored data cannot be found, the writer's key and the reader's key are compared before the value is doubted. Names resolve through the component that already declares which names are equivalent; no new translation table is added. When a signal is ruled harmless, every gate that reads it is found and made to call one shared predicate.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Finding every reader relies on searchable names. A key assembled from string pieces at run time escapes the search.
