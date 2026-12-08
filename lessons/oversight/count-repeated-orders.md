# Count how often the owner has to repeat an order, and treat every repeat as an oversight failure.

## What happened
The owner kept giving the same instructions: across session changes, after compactions and after agents had acknowledged them. Each acknowledgement felt like progress to the agent that gave it and was invisible to the next session. When the orders were tabulated, the two the owner had repeated most had been asked 14 and 13 times. One was the product goal itself, a step change in capability. The other was "report the effect of each change".

## What changed
Each owner order becomes a ledger row in the turn it is given: what was asked, when it was first asked, how many times it has been asked, a measurable check, a due point, the status and the evidence. The reply to the owner names the row and its acceptance check. A repeat increments the counter on the existing row, and every repetition is logged as a failure of supervision, not of the worker who ignored the order.

## What enforces it
The order ledger: rows are graded from primary data, the repeat counter is a column, and a row late twice in a row goes to the owner.

## Where it still fails
Matching a new instruction to an old row is a judgment. An agent that files a repeat as a new row restarts the counter and hides the failure.
