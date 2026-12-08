# After a release or cutover, someone reads the first real results and compares them with the previous build.

## What happened
On October 13 work cut over from an old execution path to a new one that had passed its checks. Most of the first runs on the new path stopped right after starting, and nobody noticed for about five hours. On November 6 a change that made one check stricter, approved on a reading of its diff, took a count of one kind of completed step from six to zero. On November 21 a batch reported seven finished runs; opening them showed shared state, and some evidence belonged to another run. On November 30 a coordinating agent said there were no runs to read while 70 runs sat unread.

## What changed
After any cutover, someone checks within fifteen minutes that the first five to ten runs on the new path did real work. After every release, someone reads the first finished runs, about ninety minutes later. At least two finished runs of a new batch are opened before the batch is believed. A clearly worse release is rolled back first and diagnosed second.

## What enforces it
Written rule only; nothing checks it. By December 7 measurement briefs ended with a literal pending line for the release to be read, which is still a line in a report.

## Where it still fails
Reading depends on an agent choosing to read, which is how November 30 happened.
