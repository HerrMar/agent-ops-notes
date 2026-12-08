# Agent ops notes

How one person, who is not an engineer, ran a software project with many AI coding agents: the operating model, 82 lessons from things that went wrong, and templates you can copy.

The project is OfferRoute, a personal workflow-automation product: a mid-sized Python/TypeScript codebase built over about nine months in 2026. The agents were Claude Code and Codex, with Gemini among the outside reviewers. By the end, a coordinating agent wrote task briefs, a deterministic scheduler ran workers in parallel git worktrees, every task was verified by checks the scheduler ran itself, and a small set of scripts and fresh review sessions watched the whole thing. Every rule here was added after a specific failure, and each lesson says where the rule still fails.

The same incidents are told at length in a series of five essays: [Leading AI agents is project management](https://charliema.website/writing/leading-ai-agents-is-project-management/), [The failures that cost me most stopped work quietly](https://charliema.website/writing/the-failures-that-stopped-work-quietly/), [Green tests did not mean my order was met](https://charliema.website/writing/green-tests-did-not-mean-my-order-was-met/), [I removed the standing supervisor and kept the independent read](https://charliema.website/writing/i-removed-the-standing-supervisor/) and [Two agents are enough to collide](https://charliema.website/writing/two-agents-are-enough-to-collide/). Where a lesson and an essay describe the same incident, they give the same facts.

## Who it is for

- People who direct coding agents and have started to see the same problems repeat: work reported as finished that nobody checked, instructions that drift as they pass between agents, oversight that costs more than it finds.
- Engineers who run several agents against one repository and want the mechanisms (path leases, verification records, hooks, holds with expiry) more than the advice.
- Anyone reviewing how this owner works: the lessons are the evidence.

## Reading it in two minutes

Each lesson's title is its rule. These ten carry most of the weight:

1. [Work is verified only when the scheduler runs the task's declared checks after the agent has exited, and they pass.](lessons/done/done-is-a-state-not-a-sentence.md)
2. [A verified task proves its checks passed, not that the owner's order was carried out.](lessons/done/verified-is-not-met.md)
3. [A relay carries the owner's exact words and adds no permission the owner did not give.](lessons/authority/relay-the-exact-words-and-add-no-permission.md)
4. [Merging is a deterministic script run in batches; no agent merges, and no worker merges its own work.](lessons/coordination/merging-is-a-script.md)
5. [Count how often the owner has to repeat an order, and treat every repeat as an oversight failure.](lessons/oversight/count-repeated-orders.md)
6. [Oversight is a cost with a budget: detection goes to a script, judgment to a fresh session once a day.](lessons/oversight/oversight-has-a-budget.md)
7. [A review-fix round gets its own short brief with the items first, never an addendum to the old one.](lessons/briefs/fix-rounds-get-their-own-brief.md)
8. [A ban that matters is enforced where the agent's commands run and inside the thing it protects, not in a document or in one caller.](lessons/coordination/a-written-ban-is-not-a-guard.md)
9. [The second time a failure happens, replace the sentence that forbids it with code that refuses it, and delete any described mechanism that does not exist.](lessons/rules-and-memory/rules-without-enforcers-rot.md)
10. [The test run that counts is the one on the merged tree, after the merge.](lessons/done/green-branches-red-union.md)

Then skim [OPERATING_MODEL.md](OPERATING_MODEL.md) for the roles, the task lifecycle and a diagram, and the [full list of lessons](lessons/README.md) by theme.

## What is here

| Path | Contents |
|---|---|
| [OPERATING_MODEL.md](OPERATING_MODEL.md) | Roles, task lifecycle from brief to release, the verification rule, approval classes, oversight layers, how the setup evolved |
| [lessons/](lessons/README.md) | 82 lessons in eight themes: briefs, authority, done, oversight, coordination, rules and memory, reporting, handoffs |
| [templates/](templates/README.md) | Task brief, brief preamble, resume header, done-items report, handoff file, order ledger, rule registry entry, post-compaction checklist, an example agent instruction file, and two hooks with tests |
| [data/](data/README.md) | Aggregate measurements from the project's logs, with definitions, CSV series and charts |
| [tools/](tools/notes_recall_check.py) | A recall check that tells you whether a set of notes is still findable after you reorganise it |

## The numbers behind it

All figures are from [data/METRICS.md](data/METRICS.md), computed by script from the project's event log, run ledger and release ledger over a measured period of 53 days (2026-10-15 to 2026-12-06, UTC). A task is one queue record: one unit of work handed to one agent, with its own worktree and checks.

| Measure | Value | Definition |
|---|---|---|
| Tasks created | 10,285 | Queue records whose first event falls in the period |
| Tasks verified | 8,892 | Tasks with a "verified" event: the scheduler's own checks passed after the agent exited. 6,469 work tasks, 2,423 merge and release tasks |
| Start to verified, median | 14.8 min | First start to first verified event, wall clock, including restarts and the check itself (p90: 194.8 min) |
| First-pass rate | 70.2% | Verified tasks with one start and no failed check, stall, block or partial result in their history. Work tasks alone: 61.5% |
| Concurrent agent runs | median 2, p90 7 | Overlapping runs counted per minute, over minutes with at least one run active. Ten or more ran in 4.0% of all minutes |
| Releases and rollbacks | 713 and 7 | Entries in the release ledger |
| Release batching | 23.2 a day before 2026-11-02, 8.5 after | The price: median time from a work task verifying to the next release went from 23.5 to 125.5 minutes |
| Merge and release share of agent launches | 17.0% before 2026-10-29, 6.0% after | The day merging moved from agent tasks to a script |
| Closed without verification | 1,276 tasks, 456 with no check command | Latest status "done" (the run ended) rather than "verified" at the end of the period |
| Largest failure category | 29.9% | Share of 2,991 failure events where the agent ended its own run reporting itself blocked. A further 12.4% were failed checks whose cause the logs could not recover. Red tests or builds at the check were 4.8% |

The unflattering rows are there on purpose. The period is seven and a half weeks of one project; none of this is a benchmark.

## Checks you can run

Standard-library Python 3.9 or later, no network.

```
python3 -m unittest discover -s tools             # recall check tests
python3 -m unittest discover -s templates/hooks   # hook tests
python3 tools/notes_recall_check.py --require-sections
```

The last command checks that every lesson has the four sections, that `lessons/README.md` links each lesson exactly once, and that each of the questions in `tools/evalset.json` still finds its lesson among the top three results of a simple term-overlap ranking. Run it with `--json > before.json` before reorganising notes and with `--compare before.json` afterwards; any question that passed before and fails after is reported as a regression. It also works on your own notes:

```
python3 tools/notes_recall_check.py --notes-dir my-notes --index my-notes/INDEX.md --eval-set my-evalset.json
```

The eval set is a JSON object with an `items` list. Each item has an `id`, a `question`, a `target` (a note's file name without `.md`) and optional `phrases` that must appear in the target note. A malformed eval set ends with a one-line `error:` and exit status 2.

## What is not here, and why

- **The product code.** It is private. The lessons describe incidents in the delivery system (build, test, merge, release, scheduling, logging, review), which is where the transferable part is.
- **The scheduler, the brief builder and the oversight scripts.** They are tied to the private repository. The templates and the two hooks are written fresh for this repository and show the same mechanisms. The companion repository, [worktree-queue](https://github.com/HerrMar/worktree-queue) (command `wtq`), is a worktree task queue built on the same ideas; the `.wtq/` paths in the templates refer to its state directory.
- **The raw incident notes and the owner's own instructions.** They contain private details. Every lesson is written fresh from them.
- **Per-task data.** The data pack holds only aggregates: counts, rates, percentiles and ratios.

## Contributing and licence

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to propose a lesson. Copyright (c) 2026 Charlie Ma. The code (the tools, the hooks and their tests) is licensed under the MIT licence, see [LICENSE](LICENSE). The prose (the lessons, the operating model, the templates' text and the data pack) is licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), see [LICENSE-docs](LICENSE-docs) and https://creativecommons.org/licenses/by/4.0/.
