# Metrics: definitions and values

Every number below is computed from a read-only snapshot of the event log of task state changes, the final task states, the run ledger, the release ledger and the pull request list (see `README.md`). Values were copied from `metrics.json` and `csv/` by a script; some series were removed by hand before publication, as `README.md` describes. Window: **2026-10-15 to 2026-12-06 UTC (53 days)**. Weeks start on Monday (UTC); the first week is partial (Thursday to Sunday, 4 days) and is marked in every weekly table.

Conventions: all times UTC. Percentiles use linear interpolation between order statistics. "Task" means one queue record (a unit of work handed to one AI coding agent, with its own work tree and check). "Plumbing" tasks are the ones that merge verified work or cut and ship releases; everything else is "work". No task identifiers, names or hashes appear in any output.

## 1. Tasks and throughput

| Metric | Value | Definition, numerator / denominator |
|---|---|---|
| Queue records at snapshot | 10,390 | Unique ids in the queue; 105 had no event at all before the window end. |
| Tasks created in window | 10,285 | Queue records whose first log event falls in the window (7,410 work, 2,075 merge, 800 release). |
| Tasks verified | 8,892 | Tasks whose log has a "verified" event (independent re-check passed) in the window, first such event. Work 6,469, plumbing 2,423. Share of tasks created: 86.5% (8,892 / 10,285). |
| Verified per day | median 131, mean 167.8, min 32, max 504 | Counts of first-verified events per UTC day over 53 days. Work only: median 85, mean 122.1. |
| Verified per full week | median 899, min 555, max 2,255 | 7 full weeks (partial first week excluded). |

Weekly series (`csv/throughput_weekly.csv`, daily in `csv/throughput_daily.csv`):

| Week (Mon) | Days | Created | Started | Verified | of which work | of which plumbing | Verified / day |
|---|---|---|---|---|---|---|---|
| 2026-10-12 | 4 | 713 | 667 | 603 | 549 | 54 | 150.8 |
| 2026-10-19 | 7 | 2553 | 2404 | 2255 | 1740 | 515 | 322.1 |
| 2026-10-26 | 7 | 2342 | 2305 | 2167 | 1456 | 711 | 309.6 |
| 2026-11-02 | 7 | 1019 | 950 | 899 | 700 | 199 | 128.4 |
| 2026-11-09 | 7 | 930 | 867 | 806 | 618 | 188 | 115.1 |
| 2026-11-16 | 7 | 649 | 622 | 555 | 425 | 130 | 79.3 |
| 2026-11-23 | 7 | 812 | 649 | 570 | 387 | 183 | 81.4 |
| 2026-11-30 | 7 | 1267 | 1226 | 1037 | 594 | 443 | 148.1 |

Note: plumbing tasks (merge and release tasks) are counted as tasks. They were 27.7% of verified tasks in the two busiest weeks. After Oct 29 merging became a script, so those tasks still exist but no longer use an agent session (section 11).

## 2. Concurrency

Definition: agent runs overlapping in time, from the run ledger (one row per run with start and end). Counted per minute over 76,320 minutes; a run shorter than a minute counts for one minute.

| Metric | Value | Numerator / denominator |
|---|---|---|
| Median concurrent while any run is active | 2.0 | median over the 54,330 minutes with at least one run |
| p90 concurrent while active | 7.0 | same minutes |
| Mean concurrent over all minutes | 2.44 | sum of run-minutes / 76,320 |
| Minutes with any run active | 71.2% | 54,330 / 76,320 |
| Minutes at 10 or more | 4.0% | 3,038 / 76,320 |
| Minutes at 20 or more | 0.3% | 224 / 76,320 |

Time at each level (`csv/concurrency_distribution.csv`): 0 runs: 28.8%; 1-2: 37.1%; 3-5: 22.0%; 6-10: 8.9%; 11-20: 2.9%; 21+: 0.2%. Daily and weekly series: `csv/concurrency_daily.csv`, `csv/concurrency_weekly.csv`.

## 3. Time from start to verified

Definition: wall-clock time from the task's first "starting" event to its first "verified" event. It includes restarts, waits between attempts and the verification step. Only verified tasks that have a start event (8,721 of 8,892 verified tasks; the rest were verified by hand or before a start was logged).

| Measure (minutes) | n | median | p75 | p90 | p99 | mean |
|---|---|---|---|---|---|---|
| First start to verified (headline) | 8,721 | 14.8 | 46.0 | 194.8 | 1203.4 | 89.5 |
| Start of the final attempt to verified | 8,721 | 9.8 | 21.2 | 46.8 | 247.5 | 25.7 |
| First event (queue entry proxy) to verified | 8,721 | 28.9 | 128.1 | 413.4 | 2473.2 | 176.3 |
| First start to verified, merge tasks | 1,732 | 5.4 | 8.3 | 17.0 | 108.3 | 10.1 |
| First start to verified, release tasks | 678 | 7.6 | 11.6 | 19.7 | 152.5 | 15.3 |
| First start to verified, work tasks | 6,311 | 23.6 | 73.3 | 296.4 | 1289.2 | 119.2 |

Share under 15 minutes: 50.3%; over 1 hour: 21.3%; over 24 hours: 0.7% (of 8,721).

By week of the verified event (`csv/lead_time_weekly.csv`; the work-only and final-attempt columns are in the CSV):

| Week (Mon) | Days | n | median | p75 | p90 | p99 | final attempt median | final attempt p90 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-12 | 4 | 586 | 21.8 | 51.3 | 146.2 | 524.5 | 9.0 | 31.6 |
| 2026-10-19 | 7 | 2203 | 13.8 | 37.8 | 104.8 | 414.2 | 7.7 | 37.1 |
| 2026-10-26 | 7 | 2121 | 11.5 | 36.0 | 106.2 | 427.8 | 9.0 | 54.2 |
| 2026-11-02 | 7 | 849 | 23.9 | 70.7 | 234.0 | 882.8 | 17.1 | 81.0 |
| 2026-11-09 | 7 | 803 | 18.1 | 97.8 | 403.7 | 2971.5 | 10.7 | 45.4 |
| 2026-11-16 | 7 | 554 | 16.4 | 44.3 | 182.3 | 1128.8 | 13.8 | 92.6 |
| 2026-11-23 | 7 | 569 | 14.1 | 24.4 | 106.9 | 659.7 | 11.8 | 38.2 |
| 2026-11-30 | 7 | 1036 | 12.9 | 299.7 | 693.1 | 2246.9 | 8.3 | 25.1 |

The distribution by bucket is in `csv/lead_time_distribution.csv`.

## 4. Queue wait

Definition: time from a task's first log event to its first "starting" event. The queue has no enqueue timestamp, so the first event (the dispatcher's first look, at most one poll interval after enqueue) is the proxy. "Ungated" leaves out tasks that ever waited on a declared gate (dependency, release, file or scheduled time), which waits by design.

| Measure (minutes) | n | median | p75 | p90 | p99 | mean |
|---|---|---|---|---|---|---|
| All tasks that started | 9,690 | 0.2 | 27.7 | 218.8 | 1611.3 | 87.4 |
| Ungated tasks | 8,595 | 0.0 | 12.8 | 126.9 | 922.3 | 56.9 |

Started within 2 minutes: 56.9%. Waited over 1 hour: 19.0%. Waited over 24 hours: 1.1% (denominator: 9,690 tasks that started).

Weekly: `csv/queue_wait_weekly.csv`.

## 5. First-pass rate and rework

The rate uses verified tasks as the denominator (8,892).

- **Strict:** one "starting" event only, and no failed-verify, blocked, stalled or partial event anywhere in the task history. 6,238 / 8,892 = **70.2%**.

By class: merge tasks 1,741 verified, strict 93.6%; release tasks 682 verified, strict 92.4%; work tasks 6,469 verified, strict 61.5%.

Verified tasks that ever had: blocked 561 (6.3%), failed-verify 576 (6.5%), more than one start 2,360 (26.5%), partial 91 (1.0%), stalled 132 (1.5%). Extra completed runs per verified task: mean 0.145; 11.0% had at least one.

Whole-window rework counts (all tasks, not only verified): 14,157 agent launches. Events: 979 failed-verify, 167 stalled, 1,688 blocked, 157 partial.

By week of the verified event (`csv/first_pass_weekly.csv`; event rates are events in that week per 100 tasks verified that week):

| Week (Mon) | Days | Verified | Strict % | Work strict % | Failed checks /100 | Stalls /100 | Blocked /100 |
|---|---|---|---|---|---|---|---|
| 2026-10-12 | 4 | 603 | 55.2 | 52.6 | 27.2 | 5.6 | 26.9 |
| 2026-10-19 | 7 | 2255 | 67.1 | 62.2 | 11.5 | 3.1 | 16.0 |
| 2026-10-26 | 7 | 2167 | 79.2 | 72.7 | 7.1 | 1.9 | 17.2 |
| 2026-11-02 | 7 | 899 | 70.5 | 62.6 | 7.3 | 1.3 | 13.9 |
| 2026-11-09 | 7 | 806 | 62.8 | 51.5 | 11.2 | 0.2 | 10.9 |
| 2026-11-16 | 7 | 555 | 75.9 | 69.6 | 14.6 | 0.9 | 27.0 |
| 2026-11-23 | 7 | 570 | 80.0 | 71.3 | 12.6 | 0.2 | 38.1 |
| 2026-11-30 | 7 | 1037 | 63.5 | 37.2 | 8.9 | 0.1 | 20.4 |


## 6. Final state

Definition: status in each task's state file at snapshot time. Denominator: 10,390 queue records (not window-limited).

| Status | All | work | merge | release |
|---|---|---|---|---|
| verified | 8,482 | 6,046 | 1,753 | 683 |
| done | 1,276 | 1,105 | 57 | 114 |
| blocked | 511 | 205 | 286 | 20 |
| superseded | 34 | 34 | 0 | 0 |
| running | 27 | 27 | 0 | 0 |
| waiting-overlap | 24 | 24 | 0 | 0 |
| failed-verify | 15 | 15 | 0 | 0 |
| partial | 11 | 11 | 0 | 0 |
| waiting-dependency | 4 | 4 | 0 | 0 |
| verifying | 4 | 4 | 0 | 0 |
| no_state_file | 1 | 1 | 0 | 0 |
| merged | 1 | 1 | 0 | 0 |

8,892 tasks have a "verified" event at some point (window-created tasks), more than the 8,482 in final status verified, because the state file keeps only the latest status: 573 tasks with a verified event ended as done 514, superseded 29, blocked 20, failed-verify 4, running 2, merged 1, partial 1, verifying 1, waiting-overlap 1. "done" is the latest status of 1,276 tasks: the run reached its terminal marker and the task was closed; 514 of them had a verified event earlier and 456 have no check commands configured. "running", "verifying" and "waiting-*" were still open at snapshot.

## 7. Failure taxonomy

Every failed-verify, stalled, blocked and partial event in the window is assigned to exactly one of 12 categories (events are state transitions logged once, not poll repeats). Eleven are published below; one category of 249 events is not. Shares are of all 2,991 events, so the published rows add up to 2,742 events. Failed-verify events with the generic log reason are attributed by reading the failing check output quoted in the follow-up task brief, matched in order per task.

2,991 events over 2,252 tasks (a task can appear in several categories). 938 failed-verify events carry only the generic log reason; for 568 of them the failing check output could be read from the follow-up task brief, matched in order per task (1 of those still could not be classified). The other 370 had no brief to read. "Cause not recoverable" therefore holds **371** events in total (the table figure).

| # | Category | Family | Events | Tasks affected | Share of events | What it means |
|---|---|---|---|---|---|---|
| 1 | Agent ended its run reporting itself blocked | blocked | 894 | 846 | 29.9% | The agent finished its run with a blocked marker. The reason is free text. |
| 2 | Failed verification, cause not recoverable from the logs | failed verification | 371 | 302 | 12.4% | The log says only that checks failed and no follow-up task brief quotes the output. |
| 3 | Held, superseded or sent back by the owner, a coordinating agent, or an upstream failure | blocked | 321 | 303 | 10.7% | The owner or a coordinating agent held the task, closed it as superseded or invalid, or sent a round back, or an upstream task it depended on had ended blocked or failed. |
| 4 | Process contract: unclean work tree, missing evidence marker or proof | failed verification | 242 | 215 | 8.1% | A procedural precondition failed: uncommitted or wrong-branch work tree, no commits yet, a required structured marker or proof missing from the report. |
| 5 | Orchestration fault: launch error or agent process vanished without a result | blocked | 224 | 195 | 7.5% | The dispatcher failed to launch the run, or the agent process disappeared without a result marker. |
| 6 | Agent stalled: no output for a set interval | stalled | 167 | 149 | 5.6% | A watchdog saw no log growth and no new progress line for a set interval. |
| 7 | Run finished but its report left items open without a follow-up task | partial | 157 | 117 | 5.2% | The run finished, but its report left numbered items open with no follow-up task recorded, so it was closed as partial. |
| 8 | Tests or build red at the check | failed verification | 144 | 90 | 4.8% | The independent check ran the affected tests or build and at least one failed. |
| 9 | No-change guard: a fix task changed nothing | failed verification | 96 | 77 | 3.2% | A guard that requires a fix task to change code found no change against its base. |
| 10 | Merge conflict with newer mainline | failed verification | 79 | 69 | 2.6% | The change no longer merged cleanly with mainline, which had moved since the task started. |
| 11 | Verification infrastructure: timeout, tool crash, disagreement between stages | failed verification | 47 | 40 | 1.6% | The check itself broke: timeout, tool crash, or one stage disagreed with another. |

Outside the taxonomy: the merge gate returned 191 verified tasks to their authors in 214 events (conflict 76, tests red 115, static check 21, review findings 2).

Weekly counts per category: `csv/failure_taxonomy_weekly.csv`.

## 8. Releases and rollbacks

A release is an entry in the release ledger: a build promoted to release. A rollback is a ledger entry that switched the release back to an earlier build.

| Metric | Value | Numerator / denominator |
|---|---|---|
| Releases | 713 | ledger release entries in the window |
| Releases per day | mean 13.45, median 9.0, max 52 | 713 / 53 days; 51 days had at least one release |
| Gap between consecutive releases (hours) | median 0.56, p75 1.66, p90 4.46, p99 16.11, longest 30.4 | 712 gaps |
| Rollbacks | 7 (0.98 per 100 releases) | rollback entries / releases |

Rollback dates and hours since the previous release: 2026-10-18 (0.02 h); 2026-10-21 (3.75 h); 2026-10-26 (0.02 h); 2026-11-16 (2.29 h); 2026-11-16 (0.33 h); 2026-12-02 (0.11 h); 2026-12-03 (7.7 h). Series: `csv/releases_daily.csv`, `csv/releases_weekly.csv`, `csv/rollbacks.csv`, `csv/release_gap_distribution.csv`.

Releases by week:

| Week (Mon) | Days | Releases | Per day | Rollbacks |
|---|---|---|---|---|
| 2026-10-12 | 4 | 34 | 8.5 | 1 |
| 2026-10-19 | 7 | 188 | 26.86 | 1 |
| 2026-10-26 | 7 | 195 | 27.86 | 1 |
| 2026-11-02 | 7 | 39 | 5.57 | 0 |
| 2026-11-09 | 7 | 46 | 6.57 | 0 |
| 2026-11-16 | 7 | 28 | 4.0 | 2 |
| 2026-11-23 | 7 | 70 | 10.0 | 0 |
| 2026-11-30 | 7 | 113 | 16.14 | 2 |


## 9. Effect of the batching rule

Before = window start up to (not including) the split date; after = split date to window end. The rule: release only when a batch has accumulated (a count threshold, a severity exception, or an age limit), instead of after each merge. The rule was decided on the plumbing date and shows in the data from the batch date.

| Measure | Before Nov 2 (18 days) | After Nov 2 (35 days) |
|---|---|---|
| Releases | 417 | 296 |
| Releases per day | 23.17 | 8.46 |
| Median gap between releases (h) | 0.47 | 1.16 |
| p90 gap (h) | 2.08 | 7.21 |
| Rollbacks | 3 | 4 |
| Rollbacks per 100 releases | 0.72 | 1.35 |
| Work tasks verified | 3,745 | 2,724 |
| Work tasks verified per release | 9.0 | 9.2 |
| Verified-to-next-release, median (min) | 23.5 | 125.5 |
| Verified-to-next-release, p90 (min) | 193.8 | 582.5 |

Verified-to-next-release: for each work task, minutes from its first verified event to the next release in the ledger (tasks verified after the last release are excluded: 21 after, 0 before). The same table split at the decision date (2026-10-29) is in `csv/batching_effect.csv` and `metrics.json`. This is a before/after comparison on one project, not a controlled experiment: the weekly task volume also fell over the same weeks.

## 10. Pull requests

Cycle time = merged time minus created time of a pull request. Weekly cycle times group by merge week; merge rate groups by creation week and divides merged by merged-plus-closed-unmerged (unresolved ones excluded). Only pull requests created or merged inside the window are reported.

| Measure | Value |
|---|---|
| Merged in window: cycle time minutes | n 2,947, median 114.5, p75 625.4, p90 3648.7, p99 5216.9 |
| Created in window | 3,529; merged 2,950; merge rate of resolved 95.2% |

By week (`csv/pull_requests_weekly.csv`):

| Week (Mon) | Days | Created | Created and merged | Merge rate % | Merged in week | Cycle median (min) | Cycle p90 (min) |
|---|---|---|---|---|---|---|---|
| 2026-10-12 | 4 | 482 | 472 | 98.7 | 166 | 73.6 | 360.1 |
| 2026-10-19 | 7 | 999 | 914 | 94.5 | 1196 | 203.1 | 4759.7 |
| 2026-10-26 | 7 | 778 | 688 | 90.8 | 704 | 86.8 | 452.2 |
| 2026-11-02 | 7 | 323 | 294 | 98.0 | 304 | 132.9 | 648.0 |
| 2026-11-09 | 7 | 222 | 179 | 97.8 | 166 | 115.8 | 1383.5 |
| 2026-11-16 | 7 | 159 | 98 | 97.0 | 112 | 52.6 | 707.4 |
| 2026-11-23 | 7 | 180 | 64 | 95.5 | 63 | 15.3 | 315.9 |
| 2026-11-30 | 7 | 386 | 241 | 98.8 | 236 | 267.8 | 1592.2 |


## 11. Share of runs on merge and release plumbing

Plumbing = merge and release tasks (merging verified work, cutting release batches, shipping). Share of agent runs = agent launches (start events that begin an agent run) on plumbing tasks divided by all agent launches; script starts (no agent session) are listed separately. Split at the plumbing date.

| Measure | Before 2026-10-29 (14 days) | After (39 days) |
|---|---|---|
| Agent launches | 6,490 | 7,667 |
| of which on plumbing tasks | 1,106 | 457 |
| Plumbing share of agent launches | 17.0% | 6.0% |
| Script starts (no agent session) | 0 | 1,419 |

Before the split, merging and shipping were done by agent sessions; after it, merging is a script that starts without an agent session and shipping is partly scripted. Weekly: `csv/plumbing_share_weekly.csv`.

## Files

`README.md` (what this is and how it was built), `metrics.json` (every metric with its definition), `csv/` (aggregates only), `charts/` (SVG). No task identifiers, names or hashes appear in any file.
