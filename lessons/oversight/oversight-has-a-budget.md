# Oversight is a cost with a budget: detection goes to a script, judgment to a fresh session once a day.

## What happened
A standing supervisor watched the coordinating agent, in four versions, each replaced for a specific failure. A session whose job is to watch fills its time with watching: it wakes, reads, relays and comments whether or not there is anything to correct. The fourth version lasted four days; it spent them re-reading, and its key findings in those days came from narrower reviews. The owner removed it on November 16, and with it the role.

## What changed
Three narrower parts replaced it. A script with no model runs every five minutes. A fresh session each morning judges the owner's orders against primary data and reports to the owner. A scheduled reviewer every four hours critiques freely and returns its top recommendations as ready briefs.

## What enforces it
The ops script runs every five minutes with no model in it. It checks disk space, error counts in the running product's logs, a heartbeat from the process that rolls builds into the test environment, and whether the coordinating agent is idle with no waiter armed. Alerts go to a log and, as a line, into the record the coordinating agent reads.

## Where it still fails
The script knows only the conditions it was written for; between daily reviews an unanticipated condition has no watcher.
