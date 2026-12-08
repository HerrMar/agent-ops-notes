# The owner keeps the irreversible and high-consequence decisions; everything else is decided, logged as the agent's own and not asked again.

## What happened
Agents kept bringing the owner questions they could have answered: values already stored in settings, choices already delegated, questions answered before. By November 28 the same question had reached the owner eleven times, and had been answered each time, because each new session asked instead of looking. On October 22 the owner told the coordinating agent to bring only what really mattered, and said it again on December 3.

## What changed
Before asking, an agent checks the stored settings, the rule registry and the standing answers. A stored answer closes the whole class of question it covers, and it is stored where its reader looks. A delegated decision is made, marked as the agent's own, logged and reported in one line; the owner can overrule it. A value the owner has set is not a finding to report back.

## What enforces it
The post-compaction hook prints a checklist whose last step is to read the standing answers before asking the owner anything. Outside that moment, it is a written rule only; nothing checks it.

## Where it still fails
Matching a new question to an old class is fuzzy, and a rephrased question slips past. The hook fires after a compaction, not before every question.
