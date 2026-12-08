# Lessons

82 lessons. Each file is one rule, stated in its title, followed by four sections: what happened, what changed, what enforces it, and where it still fails. The folders are themes; any file can be read on its own.

## Briefs (10)

What goes into a task brief, and what the queue refuses.

1. [A brief states the problem and the result wanted, and leaves the route to the worker.](briefs/state-the-result-not-the-route.md)
2. [A task is opened only if it names the goal it moves, the measured baseline and what was already tried.](briefs/no-baseline-no-task.md)
3. [When the input behind a failure has not been captured, the first task captures it and fixes nothing.](briefs/capture-the-failure-before-the-fix.md)
4. [A review-fix round gets its own short brief with the items first, never an addendum to the old one.](briefs/fix-rounds-get-their-own-brief.md)
5. [A rule in the context block that every brief inherits carries an expiry and a removal step.](briefs/shared-context-rules-carry-an-expiry.md)
6. [Before sending a rewrite brief, check that its hard limits do not protect the thing being replaced.](briefs/a-rewrite-brief-must-not-protect-the-old-design.md)
7. [Reviewers, auditors and testers get a goal, never a focus list or a set of hypotheses.](briefs/reviewers-choose-their-own-scope.md)
8. [A brief asks for the narrowest proof that covers the change, using only commands that run unattended.](briefs/briefs-ask-for-proportionate-proof.md)
9. [A brief names its model tier, chosen by what a mistake would cost, and a weaker worker gets a more concrete done list.](briefs/choose-the-model-tier-by-what-a-mistake-would-cost.md)
10. [Explanatory text is never a required field or a tested property, because agents fill every slot they are given.](briefs/required-slots-get-filled.md)

## Authority (12)

Who may decide what, and how permission travels between agents.

1. [A forwarded line is advice until the owner confirms it, and a hold built on a forward needs the owner's sentence before it takes effect.](authority/a-forward-is-not-an-order.md)
2. [A relay carries the owner's exact words and adds no permission the owner did not give.](authority/relay-the-exact-words-and-add-no-permission.md)
3. [Every limit, gate or hold traces to the owner's words; one that cannot is removed by default, and a new one needs the owner's yes first.](authority/every-limit-traces-to-the-owners-words.md)
4. [Before removing a limit or lifting a lock, find out what it actually limits and say what it will release at once.](authority/before-removing-a-limit-find-what-it-limits.md)
5. [A delegation covers what it names; a step beside it that cannot be undone goes back to the owner as a choice with a recommendation.](authority/read-a-delegation-narrowly.md)
6. [A pause keeps the end it was given; turning it into a retirement is a one-way step that goes back to the owner.](authority/a-pause-is-not-a-retirement.md)
7. [A question from the owner gets an answer; starting work, sessions or roles needs an explicit go.](authority/a-question-is-not-a-go.md)
8. [The owner keeps the irreversible and high-consequence decisions; everything else is decided, logged as the agent's own and not asked again.](authority/bring-the-owner-only-reserved-decisions.md)
9. [A coordinating agent writes no code; every code change, merge, migration or deletion is a task for a worker, however small.](authority/coordinating-agents-do-not-write-code.md)
10. [A task changes only the scope it was given, and user-visible changes nobody asked for are reverted.](authority/change-only-the-named-scope.md)
11. [A refused write means the action is not authorised, and the agent does not look for another way in.](authority/a-refused-write-means-no.md)
12. [Changes are routed to review by what they can do, not by which files they touch.](authority/approve-by-capability-not-by-path.md)

## Done (14)

What counts as finished, and the checks that make the word mean something.

1. [Work is verified only when the scheduler runs the task's declared checks after the agent has exited, and they pass.](done/done-is-a-state-not-a-sentence.md)
2. [A verified task proves its checks passed, not that the owner's order was carried out.](done/verified-is-not-met.md)
3. [After a release or cutover, someone reads the first real results and compares them with the previous build.](done/read-the-first-results-after-every-release.md)
4. [The test run that counts is the one on the merged tree, after the merge.](done/green-branches-red-union.md)
5. [Read a result from the run itself, on the real commit, never from a wrapper's summary or an agent's claim.](done/trust-the-run-not-the-report-of-it.md)
6. [A failure is pre-existing only if the same test ids are red on main, never because they are red again on the candidate.](done/pre-existing-means-red-on-main.md)
7. [An audit closes against its whole package, acceptance gates included, and after audit fixes the gate is a closure check only.](done/an-audit-closes-against-its-whole-package.md)
8. [A new function with no caller outside the tests is either deleted or wired in, in the same change.](done/no-caller-means-dead-or-unwired.md)
9. [When code moves between files, match every deleted line to the destination and explain each miss.](done/retyped-code-is-not-moved-code.md)
10. [Each test binds a fresh temporary state directory before the app is built, and red counts only if it reproduces in the baseline environment.](done/tests-must-not-read-the-checkout.md)
11. [An absent or empty configuration produces a loud unconfigured state, never a quietly uniform result.](done/missing-config-must-fail-loud.md)
12. [Guard a blocking call with a deadline on the thing it waits for; catching exceptions does nothing for a hang.](done/a-hang-is-not-an-exception.md)
13. [A guard decides on the state the program resolved, read at the moment of decision, not on an argument or a value captured at setup.](done/guards-read-resolved-state-at-decision-time.md)
14. [Every reader of a stored fact or a signal goes through one declared name and one shared predicate.](done/one-fact-one-name-one-predicate.md)

## Oversight (11)

How the coordinating agents are checked, and what that checking costs.

1. [Oversight judges the owner's outcome from primary data and says "off track" before anyone asks.](oversight/judge-the-outcome-not-the-pipeline.md)
2. [Count how often the owner has to repeat an order, and treat every repeat as an oversight failure.](oversight/count-repeated-orders.md)
3. [Oversight is a cost with a budget: detection goes to a script, judgment to a fresh session once a day.](oversight/oversight-has-a-budget.md)
4. [A supervisor that thinks an alarm is wrong says so in its report; it never edits the alarm itself.](oversight/a-supervisor-does-not-edit-its-own-alarm.md)
5. [An overseer reads the record itself, speaks only when the coordinating agent is actually wrong, and runs nothing it was not asked to run.](oversight/overseers-speak-only-when-wrong.md)
6. [When a role retires, each of its duties goes to a named heir, and the heir keeps independent checks separate from its own work.](oversight/a-retired-role-hands-each-duty-to-a-named-heir.md)
7. [Read every review report when it arrives and act on its top items within an hour, or write down why not.](oversight/act-on-reviews-within-the-hour.md)
8. [Run two independent reviewers from different model vendors one after the other, and give the second the first one's findings.](oversight/interleave-independent-reviewers.md)
9. [Every closeout re-derives each claim from primary evidence, and anything someone else finds later counts as a miss.](oversight/closeouts-carry-a-blind-self-check.md)
10. [A checker is trusted only after it catches a planted case, and it never borrows the predicate of the code it checks.](oversight/a-checker-must-catch-a-planted-case.md)
11. [A guard is proven by reverting its fix and watching its named test fail for the right reason.](oversight/mutation-test-every-guard.md)

## Coordination (13)

Many workers in one repository: trees, paths, holds, merges and the scheduler.

1. [One agent per working tree, and in a tree with uncommitted work every checkout or restore of a path is a destructive write.](coordination/one-agent-per-tree-and-restores-are-writes.md)
2. [A ban that matters is enforced where the agent's commands run and inside the thing it protects, not in a document or in one caller.](coordination/a-written-ban-is-not-a-guard.md)
3. [Every task declares the paths it will change, and tasks with overlapping paths run one after another.](coordination/overlapping-tasks-wait-their-turn.md)
4. [Before writing a brief, check that its task id is not already in use.](coordination/check-a-task-id-is-free-before-writing.md)
5. [A disputed change gets one written proposal, and nobody acts on it until the other side acknowledges it.](coordination/disputed-ownership-gets-one-proposal.md)
6. [Merging is a deterministic script run in batches; no agent merges, and no worker merges its own work.](coordination/merging-is-a-script.md)
7. [Holds are kept in one durable file that the scheduler reads and does not rewrite, and every hold has an expiry.](coordination/one-hold-authority-with-an-expiry.md)
8. [A recovery, requeue or cleanup rule carries a time cutoff or an explicit id list, and is watched for ten minutes after it ships.](coordination/automation-on-old-state-needs-a-cutoff.md)
9. [A watchdog, not the stalled agent, decides that a task is stuck, and it ends the run and requeues the task with its history.](coordination/stalls-are-detected-not-reported.md)
10. [The scheduler is plain code; a model is consulted only for a short list of typed exceptions and answers from a closed vocabulary.](coordination/a-deterministic-scheduler-calls-a-model-only-for-typed-exceptions.md)
11. [A failure class that repeats three times gets one tooling task with the counts attached, not one relay per instance.](coordination/repeated-waste-gets-one-tooling-task.md)
12. [A program has one interpreter, one state directory and one database path, each from one resolver, and it refuses to start under another.](coordination/pin-the-interpreter-home-and-database.md)
13. [Measure how long writes hold the lock and how often they ask for it before choosing a lock theory, and fix starvation with backpressure.](coordination/many-short-writes-starve-a-waiting-writer.md)

## Rules and memory (8)

Where decisions and lessons are stored, and how they stay few and enforced.

1. [Owner decisions are kept in one registry: the owner's words with a timestamp, the agent's interpretation on its own line, and what enforces each.](rules-and-memory/one-registry-of-owner-decisions.md)
2. [An owner's order is written down verbatim in the same turn it is given, and the reply names where.](rules-and-memory/record-the-order-in-the-same-turn.md)
3. [The second time a failure happens, replace the sentence that forbids it with code that refuses it, and delete any described mechanism that does not exist.](rules-and-memory/rules-without-enforcers-rot.md)
4. [The rule set only gets smaller: a new rule retires or merges an old one, and a permanent check must name the failure it uniquely prevents.](rules-and-memory/the-process-has-a-budget.md)
5. [Durable lessons are kept in one memory directory inside the repository; an agent's private memory is scratch.](rules-and-memory/project-memory-lives-in-the-repository.md)
6. [One concept keeps one active implementation: evolve the existing one, or cut over and delete the old one in the same change.](rules-and-memory/one-implementation-per-concept.md)
7. [Before creating a module, helper or stored fact, search for the existing mechanism and say what was searched.](rules-and-memory/reuse-before-invention.md)
8. [When a failure repeats, fix the mechanism that produced it, never the single case or the individual keyword.](rules-and-memory/fix-the-mechanism-not-the-single-case.md)

## Reporting (8)

What the owner is told, and the evidence a claim, a number or a date needs first.

1. [A report to the owner opens with what changed for the owner, in a few plain lines, from one sender.](reporting/open-with-what-changed-for-the-owner.md)
2. [Say done, sent, fixed or merged only with the artifact that proves it; otherwise say unverified.](reporting/claims-need-an-artifact.md)
3. [A date given to the owner states the rate it rests on, or says "no basis yet", and a missed date is reported when it falls due.](reporting/a-date-needs-a-measurement.md)
4. [When something only the owner can fix goes down, tell the owner at once and again at the promised time, and never end a turn on a question.](reporting/tell-the-owner-at-once.md)
5. [A count from a search or a pattern query is a guess until the matches are opened, and a relayed number is re-derived before it travels.](reporting/a-match-count-is-a-guess.md)
6. [When one kind of failure dominates a measurement, replay the exact call by hand and compare both sides' contract before forming a theory.](reporting/check-the-plumbing-before-the-theory.md)
7. [Before explaining behaviour from stored records, confirm the records could show the action at all, and if not, add the one missing reference.](reporting/ask-whether-the-log-could-show-it.md)
8. [Measure a change on fresh inputs; items that have been processed before carry state of their own and mislead.](reporting/measure-on-fresh-inputs.md)

## Handoffs (6)

Rotation, compaction and resuming work without losing state.

1. [Coordinating sessions rotate every day or two on the owner's schedule; a successor starts only on the owner's word, and the predecessor stops acting.](handoffs/rotate-coordinators-on-a-schedule.md)
2. [Keep a handoff file current at every milestone, and have a hook inject the newest one after every compaction.](handoffs/the-handoff-file-is-injected-after-compaction.md)
3. [A handoff starts with what the previous session got wrong and what the new one will do instead.](handoffs/a-handoff-opens-with-the-predecessors-failures.md)
4. [Workers commit and push at every green slice and keep a progress log, so any run can be resumed by a fresh one.](handoffs/commit-every-green-slice-and-resume-from-the-log.md)
5. [A coordinating session may not end its turn while the waiter that wakes it is down.](handoffs/never-end-a-turn-idle.md)
6. [A coordinating agent's tools and a resumed task's evidence are kept in durable directories, never in temp.](handoffs/coordinator-tools-stay-in-a-durable-place.md)
