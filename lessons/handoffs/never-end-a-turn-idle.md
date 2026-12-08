# A coordinating session may not end its turn while the waiter that wakes it is down.

## What happened
Coordinating agents go quiet rather than crash: they end their turn, and nothing wakes them. Between October 20 and October 23 the queue drained overnight after a heartbeat was not re-armed. On November 24 a coordinating agent ended its turn on a question box, and workers sat idle for about four and a half hours. On December 7 a successor session slept for 4.4 hours with nothing set to wake it.

## What changed
The waiter is a tracked background task that wakes the coordinating agent on new events, re-armed first after every wake. Having no tracked waiter counts as a stall.

## What enforces it
The stop hook: for the sessions it names, it refuses to let the coordinating agent end its turn while its waiter is not running, and lets a second attempt through so an agent with nothing to do can still stop. It was installed after November 24 and named one coordinating session. Its successors were not added, which is how December 7 happened, and the hook was then widened. A clean-room version with tests is in templates/hooks/stop_guard.py.

## Where it still fails
The hook checks that the waiter is alive, not that it listens for the right events. Its coverage has to follow the role, not a session name; the checkpoint held for the session it named, and the gap opened at a handover.
