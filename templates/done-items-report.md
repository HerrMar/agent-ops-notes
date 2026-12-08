# Done-items report format

Every worker ends its report with one row per item in the brief's "Done means"
section. The verifier parses the rows; when an item appears more than once, the
last row wins.

```
<TASK-ID>-<n> | <STATUS> | <evidence>
```

| Status | Meaning | Evidence required |
|---|---|---|
| CLOSED | The item is done and observable. | A command with its output, a test id that failed before and passes now, or a file path. |
| OPEN | Not done. | What is missing, plus `follow-up=<TASK-ID>` for the task that will finish it. |
| NOT-REPRODUCIBLE | The described problem could not be made to happen. | The exact steps tried and their output. |
| PENDING | Code is finished and proven; one step outside this task remains (usually after a release). | The remaining step, written as `PENDING <step>`. |

The first line of the report says whether the result wanted was reached, and on what evidence. Green tests with the result not reached is reported as not reached.

How the verifier decides:

- every item CLOSED, NOT-REPRODUCIBLE or PENDING, and the declared checks pass: **verified**
- any OPEN item with a follow-up task id: **verified** for this task, and the follow-up is queued
- any OPEN item without a follow-up task id: **partial**, whatever the tests say
- a missing row for an item, or a missing mutation-check marker for a fix: **process failure**; the worker is resumed with the reason

Example:

```
Result wanted: reached. The nightly export now writes one file per region; evidence below.
EXPORT7-1 | CLOSED | tests/export/test_split.py::test_one_file_per_region failed on base, passes on 3f2a9c1
EXPORT7-2 | CLOSED | mutation: reverted export/split.py, test failed with "expected 3 files, got 1"; restored, green
EXPORT7-3 | OPEN | retention of old files not handled; follow-up=EXPORT8
EXPORT7-4 | PENDING | PENDING compare first nightly run after release with the previous build
DONE EXPORT7-r1 PR=412
```
