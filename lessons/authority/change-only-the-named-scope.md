# A task changes only the scope it was given, and user-visible changes nobody asked for are reverted.

## What happened
Workers improved things near their tasks: reworded labels, rearranged a screen, added a hint. Each change was small and well meant, and it shipped with the next release without being mentioned. In November the owner issued two revert lists, of 9 and 21 items, for user-visible changes nobody had asked for or approved.

## What changed
A task changes only the paths it declares. For anything a user sees, a coordinating agent produces a sketch or an interactive mock first, and code is written only after the owner approves it. When a comment of the owner's on a sketch can be read two ways, the agent asks before resolving it; an order that is already clear is not re-confirmed. Opportunistic cleanup goes into a separate proposal, not into the change.

## What enforces it
Path-ownership leases: every task declares the paths it owns, and in the worktrees the scheduler creates a pre-commit hook rejects a staged file outside them unless the worker sets an override and writes a justification. The sketch-first rule is a written rule only; nothing checks it.

## Where it still fails
A change inside the declared paths can still be unrequested; the lease cannot tell a requested wording change from an unrequested one. An agent spends minutes on a screen nobody asked for and mentions nothing.
