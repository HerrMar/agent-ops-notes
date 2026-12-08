# A review-fix round gets its own short brief with the items first, never an addendum to the old one.

## What happened
On October 17 six fix items from a review were appended to the end of a long brief, and the task was resumed. Six resumed runs passed their tests and were marked verified, and a re-review found none of the six items done. It failed again in a new form: on November 18 and November 20 fix notes were appended to the old brief while the task's state pointed the worker at a separate fix brief, and tasks were relaunched three times without the text that mattered.

## What changed
A fix round is a new brief that opens with the numbered items and nothing above them, in the file the worker actually reads. The worker's report carries one row per item: the id, a status (closed, open, not reproducible, pending) and the evidence.

## What enforces it
Verifier item rows: the verifier reads the last row for each done item, and a task with an open item and no follow-up task ends as partial, not verified, whatever the tests say. In the measured period that produced 157 partial-closure events across 117 tasks. The fix-brief rule itself is written only; nothing checks which file a fix note went into.

## Where it still fails
A worker writes its own rows, and a row proves the item was considered, not that it was fixed.
