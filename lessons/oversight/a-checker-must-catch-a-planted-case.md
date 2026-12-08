# A checker is trusted only after it catches a planted case, and it never borrows the predicate of the code it checks.

## What happened
The masking step for diagnostic files had a gap: some line shapes stayed unmasked. A sweep written to prove the stored files clean started from a copy of the masking code's own pattern, so it agreed with the masker everywhere, including where the masker failed, and reported clean. Separately, on December 7 a tool used to measure an ordering was found to read its values from a list the operating system does not keep in order. Every value it had reported was void, and it had never been tried on a case with a known answer.

## What changed
A check has to be built separately from the code it checks. The replacement sweep listed every distinct line shape actually present in the stored files and compared that list with the shapes the masker handled; several were unknown to it. Every measuring tool runs once on a positive-control case, one with a known answer, before its output is used.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A planted case proves the checker can see one thing, and nothing about failures nobody thought to plant.
