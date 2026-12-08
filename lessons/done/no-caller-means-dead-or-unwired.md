# A new function with no caller outside the tests is either deleted or wired in, in the same change.

## What happened
A feature for one third-party integration was built in slices. One slice added a helper the later steps needed; it was tested slice by slice and correct, and nothing in production called it. Every suite stayed green because every test called the helper directly, and the setting that should have turned the integration on stayed greyed out. In the opposite case, an unused old module left in the tree looked to a searching agent like the current mechanism, and the agent wired it back in.

## What changed
Code with no caller is dead or unwired, and the change says which. Dead code is deleted in the change that proves it dead; version control is the archive, so nothing is commented out or moved to an archive folder. Before a feature is called done, someone follows the setting through to its effect once, from a fresh environment.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A static search for callers misses dynamic dispatch, registries and string-based lookups, so "no caller" has to be confirmed by walking the real path, not only by search.
