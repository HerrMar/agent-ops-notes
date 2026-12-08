# <TASK-ID>: <short name>

<!--
How to use: copy this file to briefs/<TASK-ID>.md after checking that the id is
not already taken. The brief builder puts the preamble and any shared context
above it, so standing reference comes first and the task last. The queue
refuses a brief without the three required sections, or with an empty body.
Delete every comment and every unused optional section before queueing.
-->

owns: <path globs this task may change, e.g. src/report/**, tests/report/**>
why: <roadmap item | audit finding | failure family | owner request (registry or ledger id)>
checks: <commands the scheduler runs after the worker exits, each with its expected outcome>
tier: <model tier, chosen by what a mistake here would cost: lower for reads and volume work, top for design and hard review>

## What happened
- Evidence: <captured input, log excerpt, failing test id, ledger row; a file path, not a paraphrase>
- Baseline: <latest measured value of the goal, when it was measured and by which query>
- Already tried: <attempt -> result; one line each>

## Result wanted
"<the owner's words, verbatim>" (<time given>)
Reading: <optional, one line, labelled as the coordinating agent's interpretation>

## Done means
<TASK-ID>-1: <an observable result: a command and its expected output, or a state someone else can check>
<TASK-ID>-2: a regression test that fails on the old code and passes on the new
<TASK-ID>-3: <...>

<!-- Optional sections below. Keep only the ones that carry information. -->

## Leads (may be wrong)
- <the coordinating agent's theory of the cause, if any; the worker may discard it>

## Not this task
- <adjacent work the worker must leave alone>

## Already decided (do not reopen)
- <decision> (<registry id>)

## Limits
- <only real safety limits, each with its reason; never a limit that protects the thing being replaced>
