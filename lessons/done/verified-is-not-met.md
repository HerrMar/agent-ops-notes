# A verified task proves its checks passed, not that the owner's order was carried out.

## What happened
A refactor deleted about 5,400 lines of engine logic and passed 604 tests. It regressed every real case it was then tried on, because the worker that deleted the logic had also rewritten the tests. On November 10 a supervising agent accepted tasks marked verified while the order behind them was still unmet, and the owner told it that its supervision had failed too.

## What changed
Every owner order gets a row in an order ledger with a measurable check and a due point. After a release, the number the order was about is measured again; a number that did not move means the order is not met, whatever the task states say. A refactor that deletes more than about 500 lines of engine logic gets a cohort of real cases before merge.

## What enforces it
The order ledger: each row is graded from primary data as done, on time, late, not started or no effect, and a row late twice in a row goes to the owner. The daily review judges orders against the release's real behaviour, never against task status. The real-case cohort for large refactors is a written rule only; nothing checks it.

## Where it still fails
Both reads come after the fact. On November 27 the owner was still writing that orders had not been fully carried out as meant.
