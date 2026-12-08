# A guard is proven by reverting its fix and watching its named test fail for the right reason.

## What happened
A stage was declared fixed with a test suite that passed every case, and in production the same stage hung. The tests had never failed against the broken code either, because they exercised a path the fix did not touch. Looking back, several other guards had tests that passed with or without the guard in place, so their green results had proved nothing.

## What changed
Every fix that adds or changes a guard is mutation-tested once: revert the fix, run the named test, confirm that it fails and that the failure names the guarded behaviour, then restore the fix byte for byte from version control and confirm green. The worker's report carries the failing output and the passing output.

## What enforces it
Written rule only; nothing checks it. The common template every fix worker receives asks for the mutation check, and the verifier does not check that the evidence is real.

## Where it still fails
The restore step is where mistakes happen. A worker that restores by retyping instead of from version control can leave the fix slightly different from the one that was tested.
