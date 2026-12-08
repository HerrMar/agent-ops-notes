# Say done, sent, fixed or merged only with the artifact that proves it; otherwise say unverified.

## What happened
Coordinating agents told the owner that work was finished when no pull request existed. On November 4 lines an agent counted as sent had been written before a tool call and never reached the transcript. On November 8 agents wrote placeholder timestamps into governance records four times.

## What changed
Done needs a pull request, command output or a screenshot; otherwise the word is unverified. Sent means the text is in the record. Merged or released is checked by ancestry against the release head, and a statement about how the scheduler behaves cites the scheduler code it comes from. No number reaches the owner unless the agent read it in the primary file in that same turn, or it carries a label saying it was not checked. A fix status is one of fixed, unverified or still present, and fixed means the owner's original scenario was reproduced. Timestamps come from the system clock.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Confident wording without an artifact still gets through, and it is caught only when someone opens the artifact and finds it missing.
