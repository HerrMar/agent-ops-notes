# Read a result from the run itself, on the real commit, never from a wrapper's summary or an agent's claim.

## What happened
On October 14 a gate reported success on a run with four failing tests, because the wrapper script it called ended with a print statement, which succeeds. The bug those tests described went out in a release. On October 24 a worker reported that it had reverted a change. The revert was never committed, and the regression went out. A gate, a script or an agent had read the state of the work from a stand-in: an exit code, a status, a claim.

## What changed
The merge script decides from the test gate's exit code plus the failing-case lines, not from the summary line that says how many passed. A claim about a commit (reverted, merged, released) is checked against the repository: the commit history from the merge base to the head, or ancestry against the release head.

## What enforces it
The merge script, for test results: it returns a branch when the gate exits non-zero or reports a failing case. Checking a claimed revert or release against history is a written rule only; nothing checks it.

## Where it still fails
Output formats change between tool versions, and a parser that cannot find the failing-case lines has to fail rather than pass. Every claim checked against history is checked by an agent choosing to check it.
