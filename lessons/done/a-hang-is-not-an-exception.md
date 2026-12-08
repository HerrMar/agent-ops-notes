# Guard a blocking call with a deadline on the thing it waits for; catching exceptions does nothing for a hang.

## What happened
One blocking call was wrapped in four layers of error handling, each added after a hang and each believed to fix it. A test harness passed it twelve out of twelve, because its fake never blocked. In production the call hung. Nothing was thrown, so no layer fired, and the run sat there until a person noticed.

## What changed
Every blocking call on a path that must finish has an explicit deadline on the resource it waits for: the pipe, the socket, the subprocess or the lock. When the deadline passes, the caller records its evidence and exits with a named failure instead of waiting. The question asked of every new wait is what it waits on and who ends the wait. Its regression test uses a fake that never returns.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A deadline that is too long turns a hang into a slow failure, and one that is too short turns a slow dependency into a false failure. Either way, a wait nobody listed has no deadline at all.
