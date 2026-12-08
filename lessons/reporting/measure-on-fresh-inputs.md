# Measure a change on fresh inputs; items that have been processed before carry state of their own and mislead.

## What happened
A failure that looked dominant was chased for hours. It appeared on three items that had been processed several times before and on none of fourteen fresh ones. Each re-run had left partial state behind, and the failure came from that accumulated state, not from the code under test. Separately, a test double was used as the measurement surface for a while; seven of the nine stops it reported were bugs in the double itself.

## What changed
Changes are measured on fresh inputs only. Re-run items are a separate population, reported separately if at all. A stop seen only on a test double is checked against a real case before it is counted.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Fresh inputs are a limited supply. When they run short, the pull toward re-run items returns, so the supply has to be treated as an input to planning, not discovered at measurement time.
