# A brief asks for the narrowest proof that covers the change, using only commands that run unattended.

## What happened
On November 2 a look back over twenty-four hours found forty-six briefs telling workers to run every test file that imports the changed module, sometimes with benchmarks of old code against new. Thirty-six workers ran between about one thousand and five and a half thousand tests each, about thirty-one machine-hours on the shared test host in one day. On November 5 a line asking for the whole frontend suite appeared in seventeen briefs; memory swap grew to about 20 GB and the release's readiness check failed. On October 9 an overnight delete prompt waited about seven hours for an approval nobody was awake to give.

## What changed
The common template every fix worker receives names the proof a fix owes: one regression test, a mutation check on it and the changed module's own test file. Anything broader needs a stated reason. No unattended step may wait on a person's click, so briefs name only commands that need no approval.

## What enforces it
Written rule only; nothing checks it. Nothing reads what a brief asks a worker to run.

## Where it still fails
The template line came back within three days of being written. A template line and a reader of briefs are both prose and attention, and a sentence that appears in many briefs at once behaves like a default for every worker.
