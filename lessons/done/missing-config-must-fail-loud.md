# An absent or empty configuration produces a loud unconfigured state, never a quietly uniform result.

## What happened
A preferences file that a scoring step depended on went missing. The step did not fail. It treated every missing signal as neutral, and for days every record received the same score while every run looked healthy: no errors, normal volumes, normal durations. The uniform output was the only symptom, and nobody was looking at the distribution of scores, only at whether the runs finished.

## What changed
Loading configuration distinguishes three cases: present, present but empty, and absent. The last two produce an explicit unconfigured marker that downstream steps refuse to score through, and the run reports the marker at the top of its summary instead of in a log line. A constant result over many different inputs is treated as a signal in itself.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A configuration that is present and wrong still produces plausible, varied output. Only someone who knows what the scores should look like catches that case.
