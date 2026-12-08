# One concept keeps one active implementation: evolve the existing one, or cut over and delete the old one in the same change.

## What happened
On August 22 a cleanup came back 1,289 lines longer than it started. New implementations had been added beside old ones to be safe, with the old path left for deletion later, and later did not come. Agents searching for how the project did something found both, picked either, and sometimes rewired the retired one.

## What changed
Keep one implementation and delete the rest. A change either improves the existing implementation or replaces it, and a replacement removes the old code, its callers and its configuration in the same pull request. Nothing is kept for compatibility without a date when it goes. A cleanup states how many lines it added and removed, and a cleanup that grows the code has failed even when every test is green: passing tests are the condition for accepting it, not evidence that it simplified anything.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Line counts measure code, not concepts. A reduction that removes lines while adding a new configuration layer passes the count and fails the intent.
