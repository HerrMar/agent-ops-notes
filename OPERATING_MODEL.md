# Operating model

How the work behind the lessons was organised, written so that it can be copied. The setting: one owner, who is not an engineer, building a mid-sized Python/TypeScript product with AI coding agents. The shape below is where the setup ended up after about nine months; the last section says how it got there. Figures come from the measured period 2026-10-15 to 2026-12-06 (53 days, UTC) in [data/](data/), each with its definition.

## The shape

```mermaid
flowchart TD
    O[Owner] -->|order, in own words| L[Order ledger and rule registry]
    L --> C[Coordinating agent]
    C -->|brief: what happened, result wanted, done means| Q{Queue checks brief shape}
    Q -->|refused| C
    Q --> S[Scheduler: path leases, holds]
    S -->|one task, one worktree| W[Worker]
    W -->|exits| V{Scheduler runs declared checks}
    V -->|failed, under limit| W
    V -->|failed too often| B[Blocked: back to coordinating agent]
    V -->|open item, no follow-up| P[Partial]
    V -->|verified| A{Approval class}
    A -->|boundary class| X[Person or second-vendor reviewer]
    X -->|pass| M
    A -->|routine| M[Merge script: trial merge, checks on merged tree, receipt]
    M -->|conflict or red| W
    M --> I[Integration build]
    I -->|batch threshold, severity or age| RL[Release]
    RL --> F{First real results read}
    F -->|clearly worse| RB[Roll back]
    F --> D[Daily review: ledger rows judged from primary data]
    D -->|report| O
    WD[Watchdog] -.->|no progress: end run, requeue| S
    OPS[Ops script, no model] -.->|alerts| C
    AD[Periodic reviewer] -.->|ranked briefs| C
```

## Roles

**Owner.** Sets goals and gives orders, in their own words. Keeps a short list of reserved decisions: anything irreversible, anything touching identity, legal matters or money, approvals in the boundary classes below, and who coordinates. Rotates the coordinating agent every one to two days. Every limit, gate or hold traces to the owner's words, and a new one needs the owner's yes first. Accepts outcomes on real results. Does not write code, and is not asked to click or fix things an agent could fix.

**Coordinating agent.** One session at a time. Triages, writes briefs, reads reports and reviews, approves routine work, and reports to the owner. It writes no product code: every code, merge, migration or deletion step is a task, however small. It records every owner order the turn it is given, decides what it has been delegated to decide and logs that as its own decision, and brings the owner only reserved decisions.

**Workers.** Agent runs, each on one task in its own git worktree, changing only the paths the task declares. Cheap to replace, and they do not talk to each other; a need outside a worker's paths becomes a request to the task that owns them.

**Reviewers.** Independent of the work they review, and never the author. A periodic reviewer runs every four hours with a goal and no focus list and returns ranked recommendations as ready briefs. A boundary reviewer from a second model vendor gives a pass or fail verdict on boundary-class changes when the owner does not review them. A daily review runs in a fresh session and reports to the owner.

**Scheduler.** Deterministic code and the only authority for the queue, path leases, holds, verification, merge and release. It never takes instructions in free text. An arbiter that consults a model on five typed exceptions and accepts an answer from a closed vocabulary has been built; it runs only in shadow mode, recording what it would decide and executing nothing.

## Task lifecycle

1. **Order.** The owner's words go into the order ledger (a row with a check and a due point) or the rule registry (a standing decision) before the coordinating agent replies. The reply names the row.
2. **Brief.** The brief builder joins the generated preamble, a shared context block whose temporary entries carry expiry dates, and the task. The task has three required sections: what happened, result wanted, done means. It also declares `owns:` path globs, a `why:` source and its check commands. The queue's brief-shape check refuses a brief that lacks one of the three sections.
3. **Queue.** The scheduler holds a task whose paths overlap a running one, and honours holds only from the hold file, each with an expiry.
4. **Run.** The worker commits and pushes at every green slice and writes a timestamped progress line at least every ten minutes. A pre-command hook refuses broad kill commands and git stash. A watchdog ends a run that has stopped making progress and requeues it with its history.
5. **Verification.** After the worker exits, the scheduler runs a preflight and the declared checks, and parses one report row per done item. The outcomes are verified, partial (an open item with no follow-up), or failed, which resumes the worker with the failure output up to a limit and then blocks the task.
6. **Approval.** Each verified diff is classified by capability. Boundary-class diffs wait for a person or a reviewer from a second model vendor. Everything else is approved automatically.
7. **Merge.** A script builds a batch, trial-merges it, runs the checks on the merged tree and writes a receipt. Pushes to the integration branch without a receipt are refused. Conflicts and red results go back to the author task.
8. **Release.** A release is cut when a batch reaches a count threshold, a severity exception applies, or the oldest item reaches an age limit. After each release, the first real results are read and compared with the previous build; a release that is clearly worse is rolled back.
9. **Outcome.** The ledger row is measured again on the released build. The daily review marks it done, on time, late, not started or no effect, from primary data, never from task states.

## The verification rule

Work is verified only when the scheduler, after the agent has exited, runs the task's declared checks and they pass. The agent's own statement is not an input. A task with no check command can end as done but never as verified, and the two states are reported separately. Later stages read the verification record for the commit; they do not prove the same thing again. Proof is proportional: one regression test that fails on the old code, a mutation check, the changed module's own tests, and checks on the merged tree after each merge. The full suite belongs to the release gate.

Measured over the period: 8,892 tasks reached verified (6,469 work tasks, 2,423 merge and release tasks). The median time from a task's first start to verified was 14.8 minutes, including restarts and the check itself. On the first attempt, with a single start and no failed check, stall, block or partial result anywhere in its history, 70.2% of verified tasks passed (61.5% of work tasks alone). At the end of the period 1,276 tasks had a latest status of done rather than verified, and 456 of those had no check command configured.

## Approval classes

A diff is routed by what it can do, not by where it lives.

| Class | Examples | Who approves |
|---|---|---|
| External action | sending, publishing, calling a third-party integration in a new way | a person, or a reviewer from a second model vendor |
| Migrating | database migrations | a person, or a reviewer from a second model vendor |
| Identity, consent and personal data | permission behaviour, consent handling, personal data fields | a person, or a reviewer from a second model vendor |
| Everything else | | automatic, once verified |

Verdicts are recorded as pass or fail, with findings as file and line. The merge script refuses a boundary-class diff without a pass.

## Oversight layers, as they ended up

| Layer | Runs | Model | Does | May not |
|---|---|---|---|---|
| Watchdog | inside the scheduler loop | no | marks stalls, ends the run's own process group, requeues with history | judge quality |
| Ops script | every five minutes | no | checks disk, log error counts, scheduler heartbeat and a coordinating agent with no waiter running; writes alerts | change anything |
| Stop and compaction hooks | when the coordinating agent ends a turn or is compacted | no | refuse to stop while the waiter is down; inject the handoff and checklist | decide work |
| Daily review | once a day, fresh session | yes | judges ledger rows from primary data, counts repeated orders and late rows, checks claims against artifacts, reports to the owner | edit product code, message retired sessions |
| Periodic reviewer | every four hours | yes | free critique of everything including the oversight layers and the rules; ranked recommendations as briefs | queue work itself, approve, hold |
| Boundary reviewer | per boundary-class diff | yes | pass or fail with findings | approve its own work |
| Owner | when asked for a reserved decision, and at will | | rotates the coordinating agent | |

What was retired: a standing supervisor whose only job was to watch the coordinating agent, in four versions between October 16 and November 16. Its duties went to the coordinating agent on November 30, each with a named heir, with the daily review and the periodic reviewer kept independent of it.

## Releases and rollbacks

Over the period there were 713 releases and 7 rollbacks. Batching started on 2026-11-02: before it, 23.2 releases a day; after it, 8.5. The cost was latency. The median time from a work task verifying to the next release grew from 23.5 to 125.5 minutes. Merging moved from agent tasks to a script on 2026-10-29. The merge-and-release share of agent launches fell from 17.0% to 6.0%.

## Concurrency, honestly

Counting overlapping agent runs minute by minute, the median over minutes with any run active was 2, and the 90th percentile was 7. Ten or more ran in 4.0% of all minutes. This is many agents over weeks, not a permanent swarm.

## How it got here

- **Spring.** Single questions to one agent, no roles. Then long structured prompts with a role, a reading order, prohibitions and a report format. Two independent agents answered the same question, with the disagreements treated as the valuable part.
- **Summer.** A coordinating agent and separate executing agents. Bulk authorisation with explicit red lines. An independent review at the end of each major stage. The first complaint that governance had grown too heavy.
- **August.** One implementation per concept: no old-plus-new. Rules moved from agents' private memories into the repository.
- **September.** The coordinating agent stopped writing code and only integrated and accepted. Heartbeats, so stalls were noticed.
- **October.** A task queue with a deterministic scheduler, worktrees and path leases. The owner's words collected into one rule registry. Sketch before building anything visible. Testing cut back to find-and-fix with one final acceptance pass. Merging moved to a script.
- **November.** Four successive standing supervisors were tried and retired, replaced by a script plus a daily fresh review. Briefs were reduced to the problem and the result wanted. Coordinating agents were rotated after independent reviews of their predecessors' failures.
- **December.** Every limit, gate or hold had to trace to the owner's words. A preference is tried on real output before it becomes a rule.
