# Templates

Clean-room templates, written for this repository and free to copy. Each one exists because a lesson in `../lessons/` needed a mechanism; the lesson is named beside it.

| File | What it is | Lesson behind it |
|---|---|---|
| [task-brief.md](task-brief.md) | A task brief with the three required sections, a model tier line and optional sections | [state the result, not the route](../lessons/briefs/state-the-result-not-the-route.md), [choose the model tier](../lessons/briefs/choose-the-model-tier-by-what-a-mistake-would-cost.md) |
| [brief-preamble.md](brief-preamble.md) | Standing rules prepended to every brief | [the process has a budget](../lessons/rules-and-memory/the-process-has-a-budget.md) |
| [resume-header.md](resume-header.md) | Header the scheduler adds when it resumes a task | [commit every green slice](../lessons/handoffs/commit-every-green-slice-and-resume-from-the-log.md) |
| [done-items-report.md](done-items-report.md) | One row per done item, and how the verifier reads it | [fix rounds get their own brief](../lessons/briefs/fix-rounds-get-their-own-brief.md) |
| [handoff.md](handoff.md) | Handoff file for a coordinating session | [a handoff opens with the predecessor's failures](../lessons/handoffs/a-handoff-opens-with-the-predecessors-failures.md) |
| [order-ledger.example.json](order-ledger.example.json) | Order ledger rows with repeat counts, checks and due points | [count repeated orders](../lessons/oversight/count-repeated-orders.md) |
| [rule-registry-entry.md](rule-registry-entry.md) | Registry entry fields and writing procedure | [one registry of owner decisions](../lessons/rules-and-memory/one-registry-of-owner-decisions.md) |
| [post-compaction-checklist.md](post-compaction-checklist.md) | What a session does after its context is compacted | [the handoff file is injected after compaction](../lessons/handoffs/the-handoff-file-is-injected-after-compaction.md) |
| [hooks/deny_dangerous_shell.py](hooks/deny_dangerous_shell.py) | Pre-command hook refusing pattern kills, stash, path restores and similar | [a written ban is not a guard](../lessons/coordination/a-written-ban-is-not-a-guard.md) |
| [hooks/stop_guard.py](hooks/stop_guard.py) | Stop hook that refuses to end a coordinating turn while the waiter is down | [never end a turn idle](../lessons/handoffs/never-end-a-turn-idle.md) |
| [AGENTS.example.md](AGENTS.example.md) | Example instruction file for a repository | several |

## Hooks

Both hooks follow a common convention: the agent tool passes a JSON payload on stdin and treats exit status 2 as a refusal whose stderr is shown to the agent. Check your agent tool's hook documentation and adapt `command_from_payload` (deny hook) or the state paths (stop hook). Both are standard-library Python 3.9+ and read only local files.

```
python3 -m unittest discover -s templates/hooks
```

The deny hook parses commands with `shlex`. It narrows what a careless command can do; it does not stop an agent that builds a command inside a script or an interpreter. The stop hook lets a second consecutive stop attempt through, so a stale state file cannot trap a session.

## Conventions used in the templates

- `.wtq/` is the scheduler's state directory: task progress logs, state notes, and the waiter's process id.
- `<TASK-ID>` is a unique id checked against existing briefs before a brief is written.
- Times are UTC, from `date -u`.
