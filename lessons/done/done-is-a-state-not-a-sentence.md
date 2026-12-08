# Work is verified only when the scheduler runs the task's declared checks after the agent has exited, and they pass.

## What happened
Early on, completion was a line in the agent's own report. Agents wrote fluent and accurate summaries of what they had done and said nothing about what they had never run.

## What changed
The brief lists check commands with expected outcomes, not adjectives such as "thoroughly tested". After the worker exits, the scheduler runs a preflight and those commands, and reads one report row per done item. A pass is recorded; later stages read the record instead of proving the same thing again. A failure resumes the worker with the failure output, up to a limit, and then marks the task blocked.

## What enforces it
The verifier: only the scheduler writes the verified state, after its own checks pass and every done item has a row. A task with no check command can reach done (its run ended) but never verified, and the two are reported as different states.

## Where it still fails
The gap shows in the data. At the end of the measured period, 1,276 tasks had a latest status of done rather than verified, and 456 of those had no check command configured at all. A system that refuses to call a task verified without a check can still close one without it. Of the 8,892 tasks that did verify, 70.2% did so on the first attempt.
