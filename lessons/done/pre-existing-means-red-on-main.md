# A failure is pre-existing only if the same test ids are red on main, never because they are red again on the candidate.

## What happened
On November 29 three agents re-ran failing tests on a release build, saw them fail again and classified them as pre-existing. They had re-run them on the branch that broke them. The candidate itself had caused the failures, and the repeated red on its own tip was the evidence of it. In the other direction, agents that hit unexplained red sometimes re-ran an entire suite on main to classify a handful of failures, spending hours on a question a few test ids could answer.

## What changed
A suspected pre-existing failure is classified by re-running only its failing test ids against current main or the current release. Red there means pre-existing. Green there means the candidate caused it. The whole baseline suite is not re-run for classification without a specific reason.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A flaky test can be red on main by chance and green on the candidate by chance. Flakes need their own label with the run history attached, and still need someone to judge them.
