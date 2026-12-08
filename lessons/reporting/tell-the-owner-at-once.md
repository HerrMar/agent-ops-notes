# When something only the owner can fix goes down, tell the owner at once and again at the promised time, and never end a turn on a question.

## What happened
At the end of October a test host sat read-only for five hours and nobody told the owner, who was the only one able to fix it. On November 24 a coordinating agent ended its turn on a question box addressed to the owner, and workers sat idle for about four and a half hours. A written rule already forbade that.

## What changed
Failures that only the owner can fix are reported immediately, and again at the time promised for the fix. Questions for the owner go into the report as a list, and the agent keeps working on everything that does not depend on them.

## What enforces it
The stop hook, installed after that, refuses to let the coordinating agent end its turn while its waiter is not running; it does not look at question boxes. Reporting an outage at once and the question-box rule are written rules only; nothing checks them.

## Where it still fails
The hook named one coordinating session, and on December 7 a successor nobody had added slept for 4.4 hours, and the hook was then widened. Nothing tells the owner directly; if the agent itself is stalled, the owner hears nothing until the next daily review.
