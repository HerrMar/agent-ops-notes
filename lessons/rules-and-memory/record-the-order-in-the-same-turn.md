# An owner's order is written down verbatim in the same turn it is given, and the reply names where.

## What happened
Orders given in chat were acknowledged and then lost: a session ended, a context was compacted, or a successor took over without them. The owner then had to give the same instruction to the next agent, sometimes many times over. Each time, the agent involved had acknowledged the order in chat, and nothing was written where a successor would read it.

## What changed
The coordinating agent writes each order to the order ledger or, for a standing decision, to the rule registry before it replies. The reply is a receipt: the row it was recorded in and the acceptance check that will show it done. A decision that exists only in a chat is treated as not made.

## What enforces it
The order ledger: every order has a row with a check and a due point, and its repeat counter shows when an order was lost anyway. Writing the row in the same turn is a written rule only; nothing checks it.

## Where it still fails
Deciding whether a message is an order, a question or a passing thought is left to the agent. And capturing every correction verbatim has a cost: each one became a registry entry, none dated to expire, which is how the rule count grew.
