# Data pack: one project run with many parallel AI coding agents

This folder holds aggregate measurements from one software project in which a queue of tasks was handed to AI coding agents working in parallel, each in its own work tree with an independent re-check before a task counted as done. It is a publishable aggregate pack: counts, rates, percentiles and ratios. There are no per-task rows, task identifiers, names, hashes or file paths.

Window: 2026-10-15 to 2026-12-06 (53 days, UTC). Weeks start on Monday; the first week is partial (4 days) and is marked wherever weeks appear.

## Contents

- `METRICS.md` - every metric with its definition, numerator and denominator, and its value.
- `metrics.json` - the same values in machine-readable form.
- `csv/` - the weekly, daily and distribution series behind the tables.
- `charts/` - eight SVG charts drawn from the CSV files.

## How the numbers were produced

All figures are aggregates computed once from read-only copies of four sources, taken at the end of the window:

- an event log of task state changes (one line per transition: created, started, verified, failed, blocked, stalled and so on),
- the final state of each task,
- a release ledger (one entry per release or rollback),
- a run ledger (one row per agent run, with its start and end) and the pull request list with created and merged times.

A script written for this purpose read the copies, applied the definitions in `METRICS.md`, and wrote `metrics.json`, `csv/`, `charts/` and the tables in `METRICS.md`, so no number was typed by hand. It uses only the standard library of its language and writes no per-task rows. The same input gave byte-identical output on a second run, and independent counts of verified tasks, releases and rollbacks agreed with the script. The script itself is not published; the definitions in `METRICS.md` are enough to recompute every figure from comparable logs.

**Edited after generation.** Some files here were edited by hand after the script ran, to remove series before publication. `metrics.json`, `METRICS.md` and some files in `csv/` had entries, columns, rows or sections deleted; the series removed are listed under "Deliberately not included". No remaining number was changed and none was added; a few labels and definitions were reworded to match what remains, and notes say what was removed. The charts were redrawn from the edited CSV files with the same drawing code; the charts whose inputs were not edited came out byte-identical to the originals, except `04_first_pass_by_week.svg`, where the removed series, their legend entries and one footnote sentence were deleted from the file by hand. The published files therefore no longer match the script's full output.

Method notes:

- Task classes (work, merge, release) come from a private mapping that is not published.
- Percentiles use linear interpolation between order statistics.
- Failure categories are assigned by rules over the log and the follow-up task briefs. One of the 12 categories is not published; shares are still of all failure events.
- The first-pass rate is strict: it counts every restart, blocked hold, stall and failed check.
- Pull request figures cover only pull requests created or merged inside the window.
- Concurrency is reported as the median and the 90th percentile over minutes with any run active, and as the share of minutes at a level, not as a single busiest minute.

## Deliberately not included

- Any cost figure, in currency, as an index or as a ratio, and any measure of processed text volume.
- Any breakdown of waiting time by cause, and any split of runs by model.
- A first-pass rate that excludes some restarts, and any count or share of relaunches, by week or in total.
- One failure category (249 events), the keyword split inside "agent ended blocked", and the busiest-minute and dispatcher-maximum concurrency figures.
- Repository identifiers, all-time repository history and anything dated outside the window.
- Names of people, companies, products or third-party services.

Only measurements are published here. The numbers describe one project over seven and a half weeks; they are not a benchmark and not a claim about any other setup.
