# When a failure repeats, fix the mechanism that produced it, never the single case or the individual keyword.

## What happened
Within two days seven tasks each changed one wording rule in the same text classifier to fix one misjudgment. Each passed its own test, and the next input, phrased slightly differently, failed the same way; the term lists grew until some entries contradicted others. On November 18 the owner applied the same rule to a class of stuck runs: fix the general mechanism, not the single stuck point. The scheduler showed the pattern at scale, with about one hundred and fifty patches by early November, each marking a hole in the design.

## What changed
A failure is traced to the step in the mechanism that decided wrongly, and the fix changes that step. Keywords are hints for the deciding mechanism, not the decision: the answer to seven wording rules is to fix how the classifier judges, not to write an eighth. The fix is checked against a varied set of inputs, not only the one that failed. An admission of a mistake fixes nothing, and neither does a reminder.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Sometimes a single case really is the cause. Telling that case from a patch is a judgment, and under time pressure the patch tends to win.
