# Before creating a module, helper or stored fact, search for the existing mechanism and say what was searched.

## What happened
Agents asked to fix a bug often built a new helper, a new table or a small framework for it. Each was reasonable alone. Together they produced parallel mechanisms for the same purpose, a third name for a fact that already had two, and new test machinery for single regressions. The next agent then had to choose among them, and usually chose whichever its search found first.

## What changed
A brief asks the worker to name the closest existing mechanism and the search terms it used. A bug gets a fix where the bug is and a regression test on the test setup that already exists. A new framework has to be justified by a problem that keeps recurring, argued in the pull request.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
An agent that searches with the wrong words honestly reports finding nothing. Naming the search makes the miss visible to a reviewer; it does not prevent it.
