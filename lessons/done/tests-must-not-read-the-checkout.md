# Each test binds a fresh temporary state directory before the app is built, and red counts only if it reproduces in the baseline environment.

## What happened
The test setup pointed the app's state directory at the repository root so tests could read tracked fixtures. That worked only while the root held nothing but tracked files. A migration wrote records into the checkout's config directory, and a group of unrelated tests went red: the code under them correctly refused what it found. In a second case, a fixed set of retry tests failed whenever a test-mode variable was set, because they asserted the normal-mode contract, and agents began bisecting a tree that was not broken.

## What changed
A temporary state directory is bound per test before the app object exists. Before declaring the tree broken, an agent prints the environment variables that change behaviour and re-runs in the baseline environment. Tests are never edited to pass under a non-standard environment.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Code that computes a path at import time escapes a per-test binding. Those modules need the binding before import, which a fixture cannot always arrange.
